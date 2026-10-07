"""Exercise every supported catalog action through HTTP with a recording SDK hop."""
import json
import pytest
from fastapi.testclient import TestClient
from app.config.settings import Settings
from app.main import create_app
from app.robots.booster_t2.motion_catalog import MOTION_CATALOG, T2Support
from tests.conftest import FakeRosFeed, LOCAL
from booster_t2_actions.catalog import APPROVED

class SdkFeed(FakeRosFeed):
    def __init__(self, rc=0):
        super().__init__()
        self.calls = []
        self.rc = rc
    def motion_rpc(self, api_id, body, timeout):
        self.calls.append((api_id, json.loads(body) if body else {}))
        return self.rc, ""

@pytest.mark.parametrize('action', [a for a in MOTION_CATALOG if a.support == T2Support.SUPPORTED], ids=lambda a: a.id)
def test_supported_button_reaches_sdk(action):
    feed = SdkFeed().robot_live()
    app = create_app(Settings(mock_mode=False), feed=feed, run_background=False)
    with TestClient(app, **LOCAL) as client:
        catalog = client.get('/api/robots/booster_t2/motions/catalog').json()
        item = next(a for a in catalog['actions'] if a['id'] == action.id)
        assert 'physical' in item['modes']
        body = {'mode': 'physical', 'request_id': 'sdk-test'}
        if action.param:
            body['closure'] = 0.5
        url = f'/api/robots/booster_t2/motions/{action.id}/request'
        response = client.post(url, json=body)
        assert response.status_code == 200, response.text
        assert response.json()['state'] == 'ACKNOWLEDGED'
        assert response.json()['physical'] is True
        assert response.json()['execution_mode'] == 'PHYSICAL'
        assert feed.calls[0][0] == APPROVED[action.id].api_id
        if action.param:
            assert all(f['angle'] == 675 for f in feed.calls[0][1]['finger_params'])
        else:
            assert feed.calls[0][1] == dict(APPROVED[action.id].body)
        assert client.post(url, json=body).json() == response.json()
        assert len(feed.calls) == 1

@pytest.mark.parametrize('rc,state', [(100,'UNCONFIRMED'), (501,'REJECTED'), (500,'FAILED')])
def test_robot_errors_are_not_reported_as_success(rc, state):
    feed = SdkFeed(rc).robot_live()
    with TestClient(create_app(Settings(mock_mode=False), feed=feed, run_background=False), **LOCAL) as client:
        r = client.post('/api/robots/booster_t2/motions/wave_hand/request', json={'mode':'physical'})
        assert r.status_code == 200, r.text
        assert r.json()['state'] == state
        assert len(feed.calls) == 1
