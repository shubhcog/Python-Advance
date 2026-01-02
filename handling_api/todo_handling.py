import requests
import json
def create_todo(description, title):
    url = "https://api.freeapi.app/api/v1/todos/"
    response = requests.post(url, json={
        "description":description,
        "title":title
    }, verify=False)
    data = response.json()
    if data["success"] and data["statusCode"] == 201:
        print("Data uploaded")
        return data["data"]["_id"]

def get_todo(id):
    url = f"https://api.freeapi.app/api/v1/todos/{id}"
    response = requests.get(url, verify=False)
    data = response.json()
    if data["success"] and data["statusCode"] == 200:
        return data["data"]

def main():
    title = input("Please enter the title: ")
    description = input("Please write the description: ")
    assigned_id = create_todo(title=title, description=description)
    generated_task = get_todo(assigned_id)
    print(json.dumps(generated_task))


if __name__ == "__main__":
    main()
    