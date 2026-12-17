import requests


def test_create_pet(base_url, pet_data, delete_pet):
    post_response = requests.post(url=f"{base_url}/pet", json=pet_data)
    print(post_response.status_code)
    print(post_response.json())
    pet_id = post_response.json()["id"]
    delete_pet(pet_id)
    assert post_response.status_code == 200
    assert post_response.json().get("id") == pet_data.get("id")


def test_get_pet(base_url, create_delete_pet):
    pet_id = create_delete_pet
    get_response = requests.get(url=f"{base_url}/pet/{pet_id}")
    print(get_response.status_code)
    print(get_response.json())
    assert get_response.status_code == 200
    assert get_response.json().get("id") == pet_id


def test_update_pet(base_url, create_delete_pet, pet_data):
    pet_id = create_delete_pet
    pet_data["id"] = pet_id
    pet_data["name"] = "Carl"
    put_response = requests.put(url=f"{base_url}/pet", json=pet_data)
    print(put_response.status_code)
    print(put_response.json())
    assert put_response.status_code == 200
    assert put_response.json().get("id") == pet_id
    assert put_response.json().get("name") == "Carl"


def test_delete_pet(base_url, create_pet):
    pet_id = create_pet
    delete_response = requests.delete(url=f"{base_url}/pet/{pet_id}")
    print(delete_response.status_code)
    print(delete_response.json())
    assert delete_response.status_code == 200
    get_response = requests.get(url=f"{base_url}/pet/{pet_id}")
    assert get_response.status_code == 404
