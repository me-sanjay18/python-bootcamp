# Homework — Mini-Exercise: API Report

import json
import requests

base_url = "https://jsonplaceholder.typicode.com"

# 1. Get all users and print Users: and the count
users_response = requests.get(base_url + "/users")
users = users_response.json()
print("Users:", len(users))

# 2. Get the posts of user 1 with params and print Posts by user 1: and the count
posts_response = requests.get(base_url + "/posts", params={"userId": 1})
posts = posts_response.json()
print("Posts by user 1:", len(posts))

# 3. POST a new post and print Created: with the status code and the new id
new_post = {
    "title": "HTTP report",
    "body": "Done",
    "userId": 1,
}
create_response = requests.post(base_url + "/posts", json=new_post)
created_post = create_response.json()
print("Created:", create_response.status_code, created_post["id"])

# 4. Request /users/99 with raise_for_status and print User 99 not found on an error
try:
    user_99_response = requests.get(base_url + "/users/99")
    user_99_response.raise_for_status()
except requests.exceptions.RequestException:
    print("User 99 not found")

# 5. Save a report dictionary to report.json and print it
report = {
    "users": len(users),
    "posts_by_user_1": len(posts),
    "created_post_id": created_post["id"],
}

with open("report.json", "w") as file:
    json.dump(report, file, indent=2)

print(report)
