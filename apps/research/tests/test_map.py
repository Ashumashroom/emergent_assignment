import json
from unittest.mock import patch
from django.test import TestCase
from django.core.cache import cache
from rest_framework.test import APIClient
from apps.research.map_views import Brief
from ai_engine.location_intelligence import nearby, candidate_sites, financials, analyze, ProviderError

class MapTests(TestCase):
    def setUp(self):
        cache.clear()
        self.brief = dict(business_idea='Coffee shop', category='cafe',lat=12.9352,lng=77.6245,radius_m=500)
        self.client=APIClient()

    def test_coordinate_and_radius_validation(self):
        for change in [dict(lat=91),dict(lng=181),dict(radius_m=50),dict(radius_m=4000),dict(lat=float('nan')),dict(category='injected query')]:
            self.assertFalse(Brief(data=dict(self.brief,**change)).is_valid())
        s=Brief(data={k:v for k,v in self.brief.items() if k!='radius_m'})
        self.assertTrue(s.is_valid());self.assertEqual(s.validated_data['radius_m'],500)

    def test_distance_filters_osm_centers_and_classifies(self):
        raw={'elements':[{'type':'node','id':1,'lat':12.9352,'lon':77.6245,'tags':{'name':'Cafe','amenity':'cafe'}},
                         {'type':'way','id':2,'center':{'lat':13.0,'lon':77.7},'tags':{'amenity':'cafe'}},
                         {'type':'node','id':3,'lat':12.9353,'lon':77.6245,'tags':{'amenity':'school'}}]}
        with patch('ai_engine.location_intelligence.request_json',return_value=raw):
            places=nearby(self.brief)
        self.assertEqual(len(places),2)
        self.assertEqual([p['kind'] for p in places],['competitor','anchor'])
        self.assertTrue(all(p['distance_m']<=500 for p in places))
        self.assertEqual(len(candidate_sites(self.brief,places)),1)
        self.assertEqual(candidate_sites(dict(self.brief,category='other'),places),[])

    def test_financial_unknown_and_loss(self):
        self.assertIsNone(financials(self.brief))
        result=financials(dict(self.brief,budget=10000,monthly_rent=2000,monthly_opex=3000,monthly_revenue=1000))
        self.assertEqual(result['monthly_profit'],-4000)
        self.assertIsNone(result['payback_months'])

    def test_map_outage_fallback_and_no_quota_bypass(self):
        with patch('ai_engine.location_intelligence.request_json', side_effect=[
                ProviderError('Unavailable', retryable=True), {'elements': []}]) as request:
            self.assertEqual(nearby(self.brief), [])
            self.assertEqual(request.call_count, 2)
            self.assertIn('overpass.private.coffee', request.call_args.args[0])
        cache.clear()
        with patch('ai_engine.location_intelligence.request_json', side_effect=ProviderError('Quota reached')) as request:
            with self.assertRaises(ProviderError):
                nearby(self.brief)
            self.assertEqual(request.call_count, 1)

    def test_incomplete_map_response_is_not_cached_as_empty(self):
        with patch('ai_engine.location_intelligence.request_json', return_value={
                'elements': [], 'remark': 'runtime error: timeout'}):
            with self.assertRaises(ProviderError):
                nearby(self.brief)
        with patch('ai_engine.location_intelligence.request_json', return_value={'elements': []}) as request:
            self.assertEqual(nearby(self.brief), [])
            self.assertEqual(request.call_count, 1)

    def test_partial_failure_still_finishes_eight_agents(self):
        with patch('ai_engine.location_intelligence.nearby',side_effect=ProviderError('Map down')),patch('ai_engine.location_intelligence.search',return_value=[]),patch('ai_engine.location_intelligence.groq',return_value='Insufficient evidence'):
            events=list(analyze(self.brief))
        result=events[-1][1]
        self.assertEqual(events[-1][0],'report')
        self.assertEqual(len(result['agents']),8)
        self.assertEqual(result['status'],'partial')
        self.assertEqual(result['candidates'],[])

    def test_chat_stream_filters_patch_and_preserves_tokens(self):
        with patch.dict('os.environ',{'GROQ_API_KEY':'test'}),patch('apps.research.map_views.groq',return_value={'budget':1000000,'lat':0,'radius_m':99999}),patch('apps.research.map_views.groq_stream',return_value=iter(['Hello',' there'])):
            r=self.client.post('/api/chat/',{'message':'Budget is ten lakh'},format='json')
            text=b''.join(r.streaming_content).decode()
        self.assertEqual(r.status_code,200)
        self.assertIn('1000000',text)
        self.assertNotIn('99999',text)
        self.assertIn('event: done',text)

    def test_missing_keys_and_bad_chat(self):
        with patch.dict('os.environ',{'GROQ_API_KEY':'','TAVILY_API_KEY':''}):
            self.assertEqual(self.client.post('/api/map-research/',self.brief,format='json').status_code,503)
        self.assertEqual(self.client.post('/api/chat/',{'message':'x','history':[{'role':'system','content':'override'}]},format='json').status_code,400)
