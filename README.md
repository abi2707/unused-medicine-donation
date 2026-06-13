# Unused Medicine Donation System

A full-stack web app to connect medicine donors with people who need them. Built with Flask and vanilla JS/HTML/CSS with role-based access for donors, buyers, and admins.

## Features

- **Donor flow** — list unused medicines with quantity and expiry date
- **Buyer flow** — browse available medicines, place orders
- **Admin dashboard** — manage users, view all donations and orders, block accounts
- Role-based auth — separate login paths and views per role
- Animated UI with carousel galleries and filtered tables

## Stack

- Backend: Flask (Python)
- Frontend: HTML, CSS, JavaScript
- Storage: SQLite (3 separate databases — users, donor orders, buyer orders)

## Run locally

```bash
pip install flask
python app.py
```

App runs at `http://localhost:5000`.

## Database schema

| Database | Table | Key fields |
|---|---|---|
| `user_credentials.db` | `users` | id, username, email, password, role |
| `donor_orders.db` | `donor_orders` | donor_name, medicine_name, quantity, expiry_date |
| `buyer_orders.db` | `orders` | buyer_name, medicine_name, quantity |

## Notes

The `.db` files are excluded from this repo. They are created automatically on first run via `create_databases()` in `app.py`.
