## Team

| Name | Role |
| --- | --- |
| Binita Shaw | Lead |
| Dhriti Ghosh | Member |

# Digital Khata for Neighbourhood Retail (PS-02)

Studio1 Buildathon 2026, Team Bug-off.

## The problem

Para shops in Kolkata take orders on WhatsApp and phone calls. Credit is kept in a paper khata that only the owner understands. Orders get missed and dues go uncollected.

## Who it helps

Shop owners, their staff, and their regular customers.

## What it does

- Records each order and payment for a customer.
- Shows each customer's current dues from a ledger.
- Drafts a repeat order from the customer's last order when they send "same as last time."

## How Geniffy is used

Geniffy is the memory layer. Balances never come from memory.

- `memory.py`: the only file that talks to Geniffy. It creates one memory space per shop (`space_for`), saves notes (`remember`), and recalls context before a draft (`recall`).
- `main.py`: the `/order` and `/payment` endpoints call `remember()` after saving. The `/draft` endpoint calls `recall()` before it builds the draft.
- `db.py`: the SQLite ledger. Orders and payments are stored here, and dues are calculated here.

Each shop's memory is kept in its own space, so one shop's notes never appear in another's.

## Demo flow

1. Save an order and a payment for a customer (`POST /order`, `POST /payment`).
2. Restart the server, so the memory is read back from Geniffy.
3. Recall with "same as last time" (`GET /draft/{shop_id}/{customer}`). The draft repeats the last order, and the dues show the balance.

## Run it locally

```bash
python -m venv venv
venv\Scripts\activate          # Windows
python -m pip install geniffy python-dotenv fastapi uvicorn
```

1. Copy `.env.example` to `.env` and add your Geniffy key after `GENIFFY_API_KEY=`. Never commit `.env`.
2. Start the server:
   ```bash
   python -m uvicorn main:app --reload
   ```
3. Open http://127.0.0.1:8000/docs and try the endpoints.

## Limitations

- Only the "same as last time" phrase is recognised. Parsing "plus 2 kg atta" needs an AI model step, which is not built yet.
- Reminders, the daily delivery list, and `correct()` are not built yet.
- Test data only.

## Demo

| | |
| --- | --- |
| Video (3 minutes) | Link added at submission |
| Slides (PDF) | [docs/slides.pdf](docs/slides.pdf) |