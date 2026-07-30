import requests

url = "http://localhost:8000"

def test_flow():
    # 1. Signup
    print("Testing signup...")
    res = requests.post(f"{url}/auth/signup", json={"username": "testuser_debug", "password": "password123"})
    print("Signup response:", res.status_code, res.text)
    
    # 2. Login
    print("Testing login...")
    res = requests.post(f"{url}/auth/login", json={"username": "testuser_debug", "password": "password123"})
    print("Login response:", res.status_code, res.text)

if __name__ == "__main__":
    test_flow()
