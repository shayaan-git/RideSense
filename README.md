# RideSense

A full-stack pre-owned car marketplace built with Django. Buyers can browse, search, filter, and save cars. Sellers can post listings and receive enquiries — all without middlemen.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-4.2-092E20?style=flat&logo=django&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-7952B3?style=flat&logo=bootstrap&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-dev-003B57?style=flat&logo=sqlite&logoColor=white)

---

## Features

- **Auth** — Register, login, logout with role selection (buyer / seller)
- **Browse** — Responsive card grid with fuel-type badges, heart button, quick details
- **Search & Filter** — By keyword, brand, fuel type, transmission, price range, and city
- **Listing Detail** — Full specs, seller info, contact form, related cars
- **Sell a Car** — Sectioned form to post a listing with image URL
- **Dashboard** — View your listings, track enquiries received
- **Favorites** — Save and manage cars you are interested in
- **Admin panel** — Full Django admin at `/admin/`

---

## Tech Stack

| Layer       | Technology                          |
|-------------|-------------------------------------|
| Backend     | Python 3.10+, Django 4.2            |
| Frontend    | Django Templates, Bootstrap 5, CSS  |
| Database    | SQLite (dev) / PostgreSQL (prod)    |
| Auth        | Django built-in session auth        |
| Fonts       | Manrope + Inter (Google Fonts)      |

---

## Getting Started

### Prerequisites

- Python 3.10 or higher
- pip

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/your-username/ridesense.git
cd ridesense

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up environment variables
cp .env.example .env
# Edit .env and set your SECRET_KEY

# 5. Apply database migrations
python manage.py migrate

# 6. Load demo data (optional — adds 8 sample listings + 2 users)
python manage.py seed_data

# 7. Create a superuser for the admin panel
python manage.py createsuperuser

# 8. Start the development server
python manage.py runserver
```

Open **http://127.0.0.1:8000** in your browser.

---

## Demo Accounts

Created automatically by `python manage.py seed_data`:

| Role   | Username      | Password   |
|--------|---------------|------------|
| Seller | `demo_seller` | `demo1234` |
| Buyer  | `demo_buyer`  | `demo1234` |

---

## Project Structure

```
ridesense/
├── ridesense/                  # Project configuration
│   ├── settings.py
│   └── urls.py
│
├── users/                      # Authentication & user model
│   ├── models.py               # Custom User (AbstractUser + phone, role)
│   ├── views.py                # register, login, logout
│   ├── forms.py
│   └── urls.py
│
├── listings/                   # Car listing CRUD
│   ├── models.py               # Listing model
│   ├── views.py                # home, detail, create, edit, delete, dashboard, favorites
│   ├── forms.py
│   ├── urls.py
│   └── management/
│       └── commands/
│           └── seed_data.py    # Demo data loader
│
├── enquiries/                  # Enquiries & Favorites
│   ├── models.py               # Enquiry, Favorite
│   ├── views.py                # send_enquiry, toggle_favorite
│   └── urls.py
│
├── templates/
│   ├── base.html               # Navbar, flash messages, footer
│   ├── home.html               # Hero, search, listing grid
│   ├── users/
│   │   ├── login.html
│   │   └── register.html
│   └── listings/
│       ├── dashboard.html
│       ├── listing_form.html
│       ├── listing_detail.html
│       ├── favorites.html
│       └── listing_confirm_delete.html
│
├── static/
│   └── css/
│       └── style.css           # Full custom design system
│
├── .env.example                # Environment variable template
├── .gitignore
├── manage.py
└── requirements.txt
```

---

## Data Models

### User — extends Django AbstractUser

| Field    | Type       | Notes                  |
|----------|------------|------------------------|
| phone    | CharField  | Optional, max 15 chars |
| role     | CharField  | `buyer` or `seller`    |

### Listing

| Field        | Type          | Notes                                     |
|--------------|---------------|-------------------------------------------|
| seller       | FK → User     |                                           |
| title        | CharField     |                                           |
| brand        | CharField     |                                           |
| model        | CharField     |                                           |
| year         | IntegerField  |                                           |
| mileage      | IntegerField  | In km                                     |
| fuel_type    | CharField     | Petrol / Diesel / Electric / CNG / Hybrid |
| transmission | CharField     | Manual / Automatic                        |
| price        | DecimalField  | In INR                                    |
| location     | CharField     | City name                                 |
| description  | TextField     | Optional                                  |
| image_url    | URLField      | Optional direct image link                |
| status       | CharField     | active / sold / inactive                  |
| created_at   | DateTimeField | Auto                                      |

### Enquiry

| Field      | Type          |
|------------|---------------|
| user       | FK → User     |
| listing    | FK → Listing  |
| message    | TextField     |
| created_at | DateTimeField |

### Favorite

| Field   | Type         | Notes                           |
|---------|--------------|---------------------------------|
| user    | FK → User    | unique_together (user, listing) |
| listing | FK → Listing |                                 |

---

## Environment Variables

Copy `.env.example` to `.env` before running.

| Variable        | Required | Description                           |
|-----------------|----------|---------------------------------------|
| `SECRET_KEY`    | Yes      | Django secret key — keep this private |
| `DEBUG`         | Yes      | `True` for dev, `False` for prod      |
| `ALLOWED_HOSTS` | Yes      | Comma-separated hostnames             |

---

## Deployment Notes

Before going to production:

1. Set `DEBUG = False` in `.env`
2. Set a strong, unique `SECRET_KEY`
3. Switch to PostgreSQL — update `DATABASES` in `settings.py`
4. Run `python manage.py collectstatic`
5. Serve with **gunicorn** behind **nginx**
6. Store media files on **AWS S3** or equivalent
7. Use HTTPS — configure SSL with Let's Encrypt

---

## Contributing

1. Fork the repository
2. Create a feature branch — `git checkout -b feature/your-feature`
3. Commit your changes — `git commit -m 'Add your feature'`
4. Push to the branch — `git push origin feature/your-feature`
5. Open a Pull Request

---

## License

MIT License — see [LICENSE](LICENSE) for details.
