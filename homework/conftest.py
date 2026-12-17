import pytest
import random
import requests


@pytest.fixture
def base_url():
    return "https://petstore.swagger.io/v2"


@pytest.fixture
def pet_data():
    return {
        "id": random.randint(1000, 9999),
        "name": "mike",
        "photoUrls": [],
        "status": "available"
    }


@pytest.fixture
def create_delete_pet(base_url, pet_data):
    post_response = requests.post(url=f"{base_url}/pet", json=pet_data)
    pet_id = post_response.json()["id"]
    yield pet_id
    delete_response = requests.delete(f"{base_url}/pet/{pet_id}")
    assert delete_response.status_code == 200


@pytest.fixture
def delete_pet(base_url, request):
    def _delete(pet_id):
        def cleanup():
            delete_response = requests.delete(
                f"{base_url}/pet/{pet_id}"
            )
            assert delete_response.status_code == 200

        request.addfinalizer(cleanup)

    return _delete

# фикстуру delete_pet написала с помощью ИИшки,
# потому что не знала как по другому если честно


@pytest.fixture
def create_pet(base_url, pet_data):
    post_response = requests.post(url=f"{base_url}/pet", json=pet_data)
    pet_id = post_response.json()["id"]
    yield pet_id
