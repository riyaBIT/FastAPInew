from fastapi import FastAPI

app= FastAPI()

customer_risk_profile = {
    101:{"name":"Ravi Kumar", "risk":"low","score":0.12},
    102:{"name":"Riya Kumari", "risk":"righ","score":0.56},
    103:{"name":"Akash Kumar", "risk":"medium","score":0.92}
}

@app.get("/customer/{customer_id}")
def get_customer_risk(customer_id:int):
    if customer_id not in customer_risk_profile:
        return {"error" : f"customer {customer_id} not found"}

    profile = customer_risk_profile[customer_id]
    return {"customer_id" : customer_id,
            "name" : profile["name"],
            "risk_level" : profile["risk"],
            "score" : profile["score"]}


@app.get("/model/{model_name}/customer/{customer_id}")
def get_model_predicion(model_name:str, customer_id:int):
    return{"model":model_name,
           "customer_id":customer_id,
           "prediction":"high risk"}