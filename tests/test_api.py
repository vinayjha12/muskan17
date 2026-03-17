import pytest
import requests

# ==================== GLOBAL CONFIGURATION ====================
BASE_URL = "https://ocapicep-internal-qa.netgear.com/api/v2"

COMMON_HEADERS = {
    "Content-Type": "application/json"
}

# ==================== TEST FUNCTIONS ====================
def test_tc001_successful_user_registration_with_required_and_optional_fields():
    """
    Test ID: TC001
    Name: Successful user registration with required and optional fields
    Expected behavior: The API should successfully register a new user and return a 200 status with a token, userId, and authCompleted status.
    """
    endpoint = "/ocRegister_MFA"
    url = f"{BASE_URL}{endpoint}"
    headers = {
        "Content-Type": "application/json",
        "x-dreamfactory-api-key": "175208f843081dc7d9addad1e372c51c04c4c3dd54834a500d85955f71742a34",
        "x-dreamfactory-session-token": "valid-session-token"
    }
    payload = {
      "email": "new.user.positive@yopmail.com",
      "password": "Password@123",
      "country": "US",
      "receiveCommunications": "1",
      "firstName": "John",
      "language": "en",
      "lastName": "Doe",
      "mailProgram": "1"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 200
    response_data = response.json()
    assert response_data["meta"]["code"] == 200
    assert isinstance(response_data["data"]["token"], str)
    assert isinstance(response_data["data"]["userId"], str)
    assert response_data["data"]["authCompleted"] is True

def test_tc002_attempt_to_register_with_an_existing_email():
    """
    Test ID: TC002
    Name: Attempt to register with an existing email
    Expected behavior: The API should return a 200 status but with a 400 error code in the meta object, indicating the account already exists.
    """
    endpoint = "/ocRegister_MFA"
    url = f"{BASE_URL}{endpoint}"
    headers = {
        "Content-Type": "application/json",
        "x-dreamfactory-api-key": "175208f843081dc7d9addad1e372c51c04c4c3dd54834a500d85955f71742a34",
        "x-dreamfactory-session-token": "valid-session-token"
    }
    payload = {
      "email": "existing.user@yopmail.com",
      "password": "Password@123",
      "country": "US",
      "firstName": "Jane",
      "lastName": "Doe"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 200
    expected_response = {
      "meta": {
        "code": 400,
        "error": 9013,
        "message": "Account already exists"
      }
    }
    assert response.json() == expected_response

def test_tc003_registration_attempt_without_api_key_header():
    """
    Test ID: TC003
    Name: Registration attempt without API key header
    Expected behavior: The API should reject the request with a 401 Unauthorized status due to the missing API key.
    """
    endpoint = "/ocRegister_MFA"
    url = f"{BASE_URL}{endpoint}"
    headers = {
        "Content-Type": "application/json",
        "x-dreamfactory-session-token": "valid-session-token"
    }
    payload = {
      "email": "test.user@yopmail.com",
      "password": "Password@123",
      "country": "CA",
      "firstName": "Test",
      "lastName": "User"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 401
    expected_response = {
      "meta": {
        "code": 401,
        "message": "Unauthorized"
      }
    }
    assert response.json() == expected_response

def test_tc004_registration_attempt_with_an_invalid_session_token():
    """
    Test ID: TC004
    Name: Registration attempt with an invalid session token
    Expected behavior: The API should return a 200 status but with a 400 error code in the meta object, indicating the session token is invalid.
    """
    endpoint = "/ocRegister_MFA"
    url = f"{BASE_URL}{endpoint}"
    headers = {
        "Content-Type": "application/json",
        "x-dreamfactory-api-key": "175208f843081dc7d9addad1e372c51c04c4c3dd54834a500d85955f71742a34",
        "x-dreamfactory-session-token": "invalid-token"
    }
    payload = {
      "email": "test.user@yopmail.com",
      "password": "Password@123",
      "country": "GB",
      "firstName": "Test",
      "lastName": "User"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 200
    expected_response = {
      "meta": {
        "code": 400,
        "error": 9414,
        "message": "X-Dreamfactory-Session-Token is Invalid"
      }
    }
    assert response.json() == expected_response

def test_tc005_registration_attempt_with_an_expired_session_token():
    """
    Test ID: TC005
    Name: Registration attempt with an expired session token
    Expected behavior: The API should return a 200 status but with a 400 error code in the meta object, indicating the session token is expired.
    """
    endpoint = "/ocRegister_MFA"
    url = f"{BASE_URL}{endpoint}"
    headers = {
        "Content-Type": "application/json",
        "x-dreamfactory-api-key": "175208f843081dc7d9addad1e372c51c04c4c3dd54834a500d85955f71742a34",
        "x-dreamfactory-session-token": "expired-session-token"
    }
    payload = {
      "email": "test.user@yopmail.com",
      "password": "Password@123",
      "country": "DE",
      "firstName": "Test",
      "lastName": "User"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 200
    expected_response = {
      "meta": {
        "code": 400,
        "error": 9413,
        "message": "X-Dreamfactory-Session-Token is expired"
      }
    }
    assert response.json() == expected_response

def test_tc006_registration_attempt_with_missing_required_body_field_firstname():
    """
    Test ID: TC006
    Name: Registration attempt with missing required body field (firstName)
    Expected behavior: The API should return a 200 status but with a 400 resource validation error in the meta object due to the missing required field.
    """
    endpoint = "/ocRegister_MFA"
    url = f"{BASE_URL}{endpoint}"
    headers = {
        "Content-Type": "application/json",
        "x-dreamfactory-api-key": "175208f843081dc7d9addad1e372c51c04c4c3dd54834a500d85955f71742a34",
        "x-dreamfactory-session-token": "valid-session-token"
    }
    payload = {
      "email": "missing.field@yopmail.com",
      "password": "Password@123",
      "country": "FR",
      "lastName": "User"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 200
    expected_response = {
      "meta": {
        "code": 400,
        "error": 9001,
        "message": "Resource validation error"
      }
    }
    assert response.json() == expected_response

def test_tc007_registration_attempt_with_invalid_email_format():
    """
    Test ID: TC007
    Name: Registration attempt with invalid email format
    Expected behavior: The API should return a 200 status but with a 400 resource validation error, specifically detailing the email format error.
    """
    endpoint = "/ocRegister_MFA"
    url = f"{BASE_URL}{endpoint}"
    headers = {
        "Content-Type": "application/json",
        "x-dreamfactory-api-key": "175208f843081dc7d9addad1e372c51c04c4c3dd54834a500d85955f71742a34",
        "x-dreamfactory-session-token": "valid-session-token"
    }
    payload = {
      "email": "invalid-email",
      "password": "Password@123",
      "country": "US",
      "firstName": "Invalid",
      "lastName": "Email"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 200
    expected_response = {
      "meta": {
        "code": 400,
        "error": 9001,
        "message": "Resource validation error",
        "validationErrors": {
          "_type": "_Collection",
          "items": [
            {
              "propertyPath": "email",
              "invalidValue": "invalid-email",
              "message": "Email must be between 6-190 symbols in public email format"
            }
          ]
        }
      }
    }
    assert response.json() == expected_response

def test_tc008_registration_attempt_with_a_weak_password():
    """
    Test ID: TC008
    Name: Registration attempt with a weak password
    Expected behavior: The API should return a 200 status but with a 400 resource validation error, specifically detailing the password complexity requirements.
    """
    endpoint = "/ocRegister_MFA"
    url = f"{BASE_URL}{endpoint}"
    headers = {
        "Content-Type": "application/json",
        "x-dreamfactory-api-key": "175208f843081dc7d9addad1e372c51c04c4c3dd54834a500d85955f71742a34",
        "x-dreamfactory-session-token": "valid-session-token"
    }
    payload = {
      "email": "weak.password@yopmail.com",
      "password": "weak",
      "country": "US",
      "firstName": "Weak",
      "lastName": "Password"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 200
    expected_response = {
      "meta": {
        "code": 400,
        "error": 9001,
        "message": "Resource validation error",
        "validationErrors": {
          "_type": "_Collection",
          "items": [
            {
              "propertyPath": "password",
              "invalidValue": "weak",
              "message": "Password must contain at least one [0-9] digit; password must contain at least one [A-Z] character; password must contain at least one [a-z] character; password must be between 6-128 characters"
            }
          ]
        }
      }
    }
    assert response.json() == expected_response

def test_tc009_registration_attempt_with_an_invalid_country_code():
    """
    Test ID: TC009
    Name: Registration attempt with an invalid country code
    Expected: The API should return a 200 status code with a 400 error code in the response body, indicating a validation error for the country field.
    """
    url = f"{BASE_URL}/ocRegister_MFA"
    headers = {
        "Content-Type": "application/json",
        "x-dreamfactory-api-key": "175208f843081dc7d9addad1e372c51c04c4c3dd54834a500d85955f71742a34",
        "x-dreamfactory-session-token": "valid-session-token",
        **COMMON_HEADERS
    }
    payload = {
        "email": "invalid.country@yopmail.com",
        "password": "Password@123",
        "country": "USA",
        "firstName": "Invalid",
        "lastName": "Country"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 200
    expected_response = {
        "meta": {
            "code": 400,
            "error": 9001,
            "message": "Resource validation error",
            "validationErrors": {
                "_type": "_Collection",
                "items": [
                    {
                        "propertyPath": "country",
                        "invalidValue": "USA",
                        "message": "two letter country code according to ISO 3166-2"
                    }
                ]
            }
        }
    }
    assert response.json() == expected_response