import requests
import json
def fetch_random_user():
    url = "https://api.freeapi.app/api/v1/public/randomusers/user/random"
    response = requests.get(url, verify=False)
    
    # print(parsedResponse)
    data = response.json()
    
    if data['success'] and "data" in data:
        user_data = data["data"]
        print("User_data:", json.dumps(user_data))
        username = user_data["login"]["username"]
        country = user_data["location"]["country"]
        return username, country
    else:
        raise Exception("Failed to fetch user data")
        

def main():
    try:
        username, country = fetch_random_user()
        print(f"Username: {username} \n Country: {country}")
    except Exception as e:
        print("Error❌ :", str(e))


if __name__ == "__main__":
    main()