# Setup Guide

## Prerequisites

- Docker Engine and the Docker Compose plugin
- A free host port `8080` for WordPress and port `3307` for MySQL
- Java and Apache JMeter 5.6 or newer for the test runs
- Python 3.9 or newer and Matplotlib for the result charts

## 1. Configure private local credentials

Copy the example file, then set unique, long passwords for the MySQL root and application users. Do this before the database volume is initialized.

```bash
cp .env.example .env
```

Keep `.env` private. It is ignored by Git. Do not change the database passwords after MySQL has created its persistent volume unless you also rotate the database users.

The default local addresses are WordPress at `http://localhost:8080` and MySQL at `localhost:3307`. Change `WORDPRESS_HOST_PORT` or `MYSQL_HOST_PORT` in `.env` if those ports are occupied.

## 2. Start WordPress and MySQL

```bash
docker compose up -d
docker compose ps
```

Open `http://localhost:8080` and complete the WordPress installer. Choose the site name `Graana.com` and create an administrator account. Use the administrator credentials selected during this step; they are separate from the database credentials in `.env`.

## 3. Install WooCommerce

In WordPress Admin:

1. Open **Plugins → Add New Plugin**.
2. Search for **WooCommerce**, install it, and activate it.
3. Complete or skip the store setup wizard. The catalog setup script sets the local currency to PKR and turns off the WooCommerce coming-soon screen.

The Docker stack does not install third-party plugins automatically. WooCommerce remains an ordinary WordPress plugin and can be updated from the dashboard.

## 4. Populate the property catalog

Run the idempotent catalog setup script from the mounted project folder:

```bash
docker compose exec wordpress php /opt/graana-scripts/setup-catalog.php
```

The script creates or updates 30 published WooCommerce products through WooCommerce’s product API, assigns categories, sets PKR prices and property details, activates the local theme, and sets the search keyword to `Lahore` in the project configuration. It is safe to run again after changing the sample catalog.

The catalog includes:

| Category | Listings |
|---|---:|
| Houses | 10 |
| Apartments | 8 |
| Residential Plots | 5 |
| Commercial Properties | 7 |
| **Total** | **30** |

15 product names contain `Lahore`. The two assignment test products are exactly **Test BSSE23004** and **Test BSSE23027**. Their direct product pages are linked from the search and property listings.

## 5. Check the visitor pages

- Homepage: `http://localhost:8080/`
- All properties: `http://localhost:8080/shop/`
- Search: `http://localhost:8080/?s=Lahore&post_type=product`
- Test product: `http://localhost:8080/product/test-bsse23004/`
- Product categories: `http://localhost:8080/product-category/houses/` and the other category slugs

Search as a visitor and confirm that the results contain `Lahore`; open the test product and confirm its title is visible. Capture screenshots from these pages for the report.

## Theme and data notes

The theme source is in `wordpress-theme/graana/` and is mounted read-only into the WordPress container. The read-only mount keeps theme edits in Git while avoiding changes to the container image. Demo property images are stored locally in the theme. The product data is illustrative; no payment or listing inquiry is sent to Graana.
