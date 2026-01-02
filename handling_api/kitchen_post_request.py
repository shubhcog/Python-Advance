import requests

def hit_post_request():
    url = "https://api.freeapi.app/api/v1/kitchen-sink/http-methods/post"
    response = requests.post(url, verify=False)
    data = response.json()
    if data["success"] and data["statusCode"] == 200:
        print(data["message"])

def main():
    hit_post_request()

if __name__=="__main__":
    main()