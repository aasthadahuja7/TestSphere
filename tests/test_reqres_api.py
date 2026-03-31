import requests
from config import BASE_URL

# Common headers
HEADERS = {"User-Agent": "Mozilla/5.0"}

def test_fetch_posts():
    # GET request to fetch a list of posts
    response = requests.get(f"{BASE_URL}/posts", headers=HEADERS)
    
    # Assert status code is 200 OK
    assert response.status_code == 200
    
    # Check if we got a list and it's not empty
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0

def test_create_post():
    # POST request to create a new resource
    payload = {
        "title": "foo",
        "body": "bar",
        "userId": 1
    }
    
    response = requests.post(f"{BASE_URL}/posts", json=payload, headers=HEADERS)
    
    # Assert status code is 201 Created
    assert response.status_code == 201
    
    # Assert the returned data matches our input
    data = response.json()
    assert data["title"] == "foo"
    assert "id" in data

def test_fetch_single_user():
    # GET request for a specific user
    response = requests.get(f"{BASE_URL}/users/1", headers=HEADERS)
    
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert "email" in data

def test_not_found_endpoint():
    # Requesting an endpoint that doesn't exist
    response = requests.get(f"{BASE_URL}/invalid_endpoint_xyz", headers=HEADERS)
    
    # Assert status code is 404 Not Found
    assert response.status_code == 404
