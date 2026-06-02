from app.main import create_app


def test_health():
    app = create_app()
    client = app.test_client()
    r = client.get('/health')
    assert r.status_code == 200
    assert r.get_json()['status'] == 'ok'


def test_workspace():
    app = create_app()
    client = app.test_client()
    r = client.get('/workspace')
    assert r.status_code == 200
    assert b'AI Architecture Workspace' in r.data
