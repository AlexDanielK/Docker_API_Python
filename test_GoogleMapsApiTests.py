import pytest
import requests


class TestGoogleMapsAPI:
    base_url = "https://rahulshettyacademy.com"
    api_key = "qaclick123"
    place_id = None  # To share place_id across tests

    def test_add_place(self):
        """Priority 1: Add a new place"""
        url = f"{self.base_url}/maps/api/place/add/json"
        payload = {
            "location": {"lat": -38.383494, "lng": 33.427362},
            "accuracy": 50,
            "name": "Frontline house",
            "phone_number": "(+91) 983 893 3937",
            "address": "29, side layout, cohen 09",
            "types": ["shoe park", "shop"],
            "website": "http://google.com",
            "language": "French-IN"
        }
        params = {"key": self.api_key}

        response = requests.post(url, params=params, json=payload)

        assert response.status_code == 200
        json_data = response.json()
        assert json_data["status"] == "OK"

        # Store place_id in the class variable for subsequent tests
        TestGoogleMapsAPI.place_id = json_data.get("place_id")
        print(f"Generated Place ID: {TestGoogleMapsAPI.place_id}")

    def test_get_place(self):
        """Priority 2: Retrieve the added place"""
        assert TestGoogleMapsAPI.place_id is not None
        url = f"{self.base_url}/maps/api/place/get/json"
        params = {"key": self.api_key, "place_id": self.place_id}

        response = requests.get(url, params=params)

        assert response.status_code == 200
        json_data = response.json()
        assert json_data["name"] == "Frontline house"
        assert json_data["address"] == "29, side layout, cohen 09"

    def test_update_place(self):
        """Priority 3: Update and verify address"""
        assert TestGoogleMapsAPI.place_id is not None
        new_address = "70 Summer walk, USA"

        # 1. Update Request
        update_url = f"{self.base_url}/maps/api/place/update/json"
        update_payload = {
            "place_id": self.place_id,
            "address": new_address,
            "key": self.api_key
        }
        update_res = requests.put(update_url, params={"key": self.api_key}, json=update_payload)
        assert update_res.status_code == 200
        assert update_res.json()["msg"] == "Address successfully updated"

        # 2. Verify Update with GET
        get_url = f"{self.base_url}/maps/api/place/get/json"
        get_res = requests.get(get_url, params={"key": self.api_key, "place_id": self.place_id})
        assert get_res.json()["address"] == new_address

    def test_delete_place(self):
        """Priority 4: Delete the place"""
        assert TestGoogleMapsAPI.place_id is not None
        url = f"{self.base_url}/maps/api/place/delete/json"
        payload = {"place_id": self.place_id}

        response = requests.post(url, params={"key": self.api_key}, json=payload)

        assert response.status_code == 200
        assert response.json()["status"] == "OK"
