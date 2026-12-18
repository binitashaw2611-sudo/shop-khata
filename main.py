# main.py: the web endpoints. Memory is recalled and saved through memory.py; balances come from db.py.
from fastapi import FastAPI
from pydantic import BaseModel

import db
import memory

app = FastAPI()


class Order(BaseModel):
    shop_id: str
    customer: str
    amount: float
    note: str = ""


class Payment(BaseModel):
    shop_id: str
    customer: str
    amount: float


@app.post("/order")
def create_order(o: Order):
    db.add_entry(o.shop_id, o.customer, "order", o.amount, o.note)
    memory.remember(o.shop_id, f"{o.customer} ordered Rs {o.amount:g}. {o.note}".strip())
    return {"customer": o.customer, "dues": db.dues(o.shop_id, o.customer)}


@app.post("/payment")
def record_payment(p: Payment):
    db.add_entry(p.shop_id, p.customer, "payment", p.amount)
    memory.remember(p.shop_id, f"{p.customer} paid Rs {p.amount:g}.")
    return {"customer": p.customer, "dues": db.dues(p.shop_id, p.customer)}


@app.get("/dues/{shop_id}/{customer}")
def get_dues(shop_id: str, customer: str):
    return {"customer": customer, "dues": db.dues(shop_id, customer)}


@app.get("/collections/{shop_id}")
def collections(shop_id: str):
    return db.customers_with_dues(shop_id)


@app.get("/recall/{shop_id}")
def recall(shop_id: str, cue: str):
    return {"notes": memory.recall(shop_id, cue)}


@app.get("/draft/{shop_id}/{customer}")
def draft(shop_id: str, customer: str, message: str):
    notes = memory.recall(shop_id, message)   # memory supplies context
    last = db.last_order(shop_id, customer)   # the ledger supplies the facts
    due = db.dues(shop_id, customer)
    if "same as last" in message.lower() and last:
        text = f"Repeat last order for {customer}: Rs {last['amount']:g}. {last['note']}".strip()
    else:
        text = f"No saved order rule matched. Ask {customer} what they want."
    return {"draft": text, "dues": due, "notes": notes}