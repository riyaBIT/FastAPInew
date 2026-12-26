from fastapi import FastAPI

app = FastAPI()

all_customer = [
    {"id":101, "name":"Riya", "city":"Ranchi", "risk":"low"},
    {"id":102, "name":"Ravi", "city":"Delhi", "risk":"medium"},
    {"id":103, "name":"Ramesh", "city":"Mumbai", "risk":"medium"},
    {"id":104, "name":"Shyam", "city":"Indore", "risk":"low"},
    {"id":105, "name":"Rahul", "city":"Lucknow", "risk":"high"
    "3"}
]

@app.get("/customer")
def get_customers(city:str, risk:str):
    filtered = [
        c for c in all_customer
        if c["city"] == city and c["risk"] == risk
    ]

    return {
        "city":city,
        "risk":risk,
        "count":len(filtered),
        "result":filtered
    }