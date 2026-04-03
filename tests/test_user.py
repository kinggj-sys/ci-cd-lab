from fastapi.testclient import TestClient

from src.main import app

client = TestClient(app)

users = [
    {
        'id': 1,
        'name': 'Ivan Ivanov',
        'email': 'i.i.ivanov@mail.com',
    },
    {
        'id': 2,
        'name': 'Petr Petrov',
        'email': 'p.p.petrov@mail.com',
    }
]

def test_get_existed_user():
    response = client.get("/api/v1/user", params={'email': users[0]['email']})
    assert response.status_code == 200
    assert response.json() == users[0]

def test_get_unexisted_user():
    response = client.get("/api/v1/user", params={'email': 'missing@mail.com'})
    assert response.status_code == 404
    assert response.json() == {'detail': 'User not found'}

def test_create_user_with_valid_email():
    payload = {
        'name': 'Alex New',
        'email': 'alex.new@mail.com'
    }

    response = client.post('/api/v1/user', json=payload)
    assert response.status_code == 201
    assert isinstance(response.json(), int)

    check = client.get('/api/v1/user', params={'email': payload['email']})
    assert check.status_code == 200
    assert check.json()['name'] == payload['name']
    assert check.json()['email'] == payload['email']

def test_create_user_with_invalid_email():
    payload = {
        'name': 'Copy User',
        'email': users[0]['email']
    }

    response = client.post('/api/v1/user', json=payload)
    assert response.status_code == 409
    assert response.json() == {'detail': 'User with this email already exists'}

def test_delete_user():
    payload = {
        'name': 'Delete User',
        'email': 'delete.user@mail.com'
    }

    create = client.post('/api/v1/user', json=payload)
    assert create.status_code == 201

    response = client.delete('/api/v1/user', params={'email': payload['email']})
    assert response.status_code == 204

    check = client.get('/api/v1/user', params={'email': payload['email']})
    assert check.status_code == 404
