import pytest
import allure
import requests


@allure.title("TC#1 - To verify the get request with correct input")
@allure.description("Verify that the GET request is basically successful and gives you 200 OK as a status.")
@pytest.mark.positive
def test_get_request():
    url = "https://restful-booker.herokuapp.com/booking/1"
    response_data = requests.get(url=url)
    assert response_data.status_code == 200


@allure.title("TC#2 - To verify the GET Request of Restful Booker with invalid ID.")
@allure.description("This Testcase check Booking -1 and verify the response.")
@pytest.mark.negative
def test_get_request():
    url_inv = "https://restful-booker.herokuapp.com/booking/-1"
    response_data = requests.get(url=url_inv)
    assert response_data.status_code == 404
