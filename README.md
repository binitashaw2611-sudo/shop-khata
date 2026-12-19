<p align="center">
  <img src="https://www.buildathon.studio1hq.com/brand-kit/readme-banner.jpg" alt="Buildathon 2026 by Studio1" width="100%" />
</p>

<h1 align="center">Digital Khata for Neighbourhood Retail</h1>

<p align="center">An intelligent digital ledger that helps neighbourhood shopkeepers manage customer orders, payments and repeat purchases using persistent memory.</p>

<p align="center">
  <img src="https://img.shields.io/badge/Buildathon-2026-2f8cff?style=flat-square" />
  <img src="https://img.shields.io/badge/Problem%20Statement-PS--02-f26a1b?style=flat-square" />
  <img src="https://img.shields.io/badge/Memory-Geniffy-17b26a?style=flat-square" />
</p>

<p align="center">
  <a href="#demo">Demo</a> ·
  <a href="#the-problem">Problem</a> ·
  <a href="#how-geniffy-is-used">Geniffy</a> ·
  <a href="#run-it-locally">Run it</a> ·
  <a href="#team">Team</a>
</p>

---

## Demo

| | |
| --- | --- |
| Video (3 minutes) | https://drive.google.com/file/d/1uxUl7ZDQl1xYY2ourhXdiARJBcWjOVEI/view?usp=sharing |
| Live app | https://shop-khata-v9du.onrender.com/docs |
| Slides (PDF) | [View Presentation](slides.pdf) |
| Problem statement | PS-02 · Digital Khata for Neighbourhood Retail ([All statements](https://www.buildathon.studio1hq.com/problem-statements)) |

## The problem

Neighbourhood shops in Kolkata commonly receive orders through WhatsApp and phone calls while maintaining customer credit records in traditional paper khatas. This makes tracking orders, payments and outstanding dues difficult, especially when multiple customers and repeat purchases are involved.

Shopkeepers need a simple digital solution that reduces manual work without changing their familiar way of doing business.

## What we built

Shop Khata is a digital ledger designed for neighbourhood retailers.

Users can:
- Record customer orders and payments digitally.
- Track individual customer balances and outstanding dues.
- Generate repeat-order drafts when customers say "same as last time".

It combines a structured SQLite ledger with Geniffy-powered persistent memory to make customer interactions easier and more organised.

## How Geniffy is used

Geniffy acts as the persistent memory layer of Shop Khata. It remembers customer order context across sessions, while financial calculations remain in the SQLite database.

| Step | What happens | Code |
| --- | --- | --- |
| Save | Customer order context is saved to Geniffy after recording an order or payment. | [memory.py](memory.py) |
| Return | The server can restart while previously saved context remains available in Geniffy. | [main.py](main.py) |
| Retrieve | The draft endpoint recalls the customer's previous order context. | [memory.py](memory.py) |
| Continue | A repeat-order draft is generated using the recalled information. | [main.py](main.py) |

- **Spaces:** One separate memory space per shop.
- **Data:** Test data only. Each shop's memory is isolated from other shops.
- **Financial accuracy:** Orders, payments and dues are maintained in SQLite, not Geniffy memory.

## Impact

Shop Khata aims to make everyday retail management easier by:

- Reducing dependence on handwritten credit records.
- Making customer dues easier to track.
- Reducing repetitive order-taking work.
- Helping shopkeepers recall previous customer purchases.
- Bringing digital convenience to small neighbourhood retailers.

## How it works

Shop Khata follows a simple architecture:

1. **Order/Payment:** The customer order or payment is received through the FastAPI backend.
2. **Database:** SQLite stores the transaction and maintains the financial ledger.
3. **Memory:** Geniffy stores relevant customer order context through `memory.py`.
4. **Recall:** When a customer requests a repeat order, Geniffy retrieves the previous context.
5. **Draft:** The backend generates a repeat-order draft while retrieving the actual dues from SQLite.

## Project structure

```text
shop-khata/
│
├── README.md
├── .env.example
├── .gitignore
├── db.py
├── main.py
├── memory.py
└── slides.pdf
```

## Run it locally

```bash
git clone https://github.com/binitashaw2611-sudo/shop-khata.git

cd shop-khata

python -m venv venv

venv\Scripts\activate

python -m pip install geniffy python-dotenv fastapi uvicorn
```

1. Copy `.env.example` to `.env`.
2. Add your Geniffy API key after `GENIFFY_API_KEY=`.
3. Start the server:

```bash
python -m uvicorn main:app --reload
```

4. Open `http://127.0.0.1:8000/docs` to explore and test the API endpoints.

Never commit `.env` or expose your API keys publicly.

## Tech stack

| Layer | Choice |
| --- | --- |
| Frontend | FastAPI Swagger UI |
| Backend | Python, FastAPI |
| AI / Memory | Geniffy |
| Database | SQLite |
| API Testing | Swagger UI |

## Team

| Name | Role | GitHub |
| --- | --- | --- |
| Binita Shaw | Lead | [GitHub](https://github.com/binitashaw2611-sudo) |
| Dhriti Ghosh | Member | [GitHub](https://github.com/ghoshdhriti84-pixel) |

**Team Name:** Bug-off

## Submission checklist

- [x] Project problem statement selected.
- [x] Geniffy integrated into the core project workflow.
- [x] Source code uploaded to GitHub.
- [x] Presentation PDF linked.
- [x] Three-minute demo video linked.
- [x] Developer feedback form submitted.

---

<p align="center">
Built at <a href="https://www.buildathon.studio1hq.com">Buildathon 2026</a> by Studio1 · Memory by <a href="https://geniffy.com">Geniffy</a>
</p>
