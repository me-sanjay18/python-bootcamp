from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

# 1. GET /events -> all 4 events
res_all = client.get("/events/")
print("GET /events:", res_all.status_code, res_all.json())

# 2. GET /events/monday -> ignoring case (Welcome Day, Quiz)
res_mon = client.get("/events/monday")
print("GET /events/monday:", res_mon.status_code, res_mon.json())

# 3. GET /events/WEDNESDAY -> ignoring case (SQL Workshop)
res_wed = client.get("/events/WEDNESDAY")
print("GET /events/WEDNESDAY:", res_wed.status_code, res_wed.json())

# 4. GET /events/Friday -> (API Demo)
res_fri = client.get("/events/Friday")
print("GET /events/Friday:", res_fri.status_code, res_fri.json())
