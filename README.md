# Product Inventory Management System

A web-based **Product Inventory Management System** built using Python and Django. This application helps manage products, brands, categories, prices, stock quantities, and product images through a simple and user-friendly interface.

## Features

### Dashboard
- View total product count.
- View total category count.
- View total brand count.
- View total stock quantity.

### Product Management
- Add new products.
- View all products.
- View individual product details.
- Update existing products.
- Delete products with a confirmation page.
- Upload product images.
- Search products by name.

### Category Management
- Add, view, edit, and delete categories.
- Prevent duplicate category names.
- Prevent deletion of categories associated with products.

### Brand Management
- Add, view, edit, and delete brands.
- Prevent duplicate brand names.
- Prevent deletion of brands associated with products.

### Form Validation
- Required-field validation.
- Price validation.
- Stock quantity validation.
- Case-insensitive duplicate name validation.
- Preserve entered values when form validation fails.

### Additional Features
- Responsive user interface.
- Sidebar navigation.
- Mobile-friendly menu.
- Django messages for success and error notifications.
- Django Admin integration for administrative data management.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| SQLite | Database |
| HTML5 | Webpage structure |
| CSS3 | Styling |
| Bootstrap 5 | Responsive UI |
| JavaScript | Frontend interactions |
| Pillow | Image handling |

## Project Structure

```text
inventory_project_root/
│
├── inventory/
│   ├── migrations/
│   ├── static/
│   │   └── inventory/
│   │       ├── css/
│   │       │   └── style.css
│   │       └── js/
│   │           └── main.js
│   │
│   ├── templates/
│   │   └── inventory/
│   │       ├── base.html
│   │       ├── dashboard.html
│   │       ├── product_list.html
│   │       ├── product_detail.html
│   │       ├── product_form.html
│   │       ├── category_list.html
│   │       ├── brand_list.html
│   │       ├── simple_form.html
│   │       └── confirm_delete.html
│   │
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── inventory_project/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── media/
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## Database Models

The application contains three main models.

### 1. Product
Stores product information.

- Product name
- Description
- Price
- Brand
- Category
- Stock quantity
- Product image
- Created date

### 2. Brand
Stores brand information.

- Brand name
- Description
- Created date

### 3. Category
Stores product category information.

- Category name
- Description
- Created date

### Database Relationships

- One brand can have multiple products.
- One category can have multiple products.
- Each product belongs to one brand and one category.

## Installation and Setup

Follow these steps to run the project on Windows.

### Prerequisites

Install the following:

- Python
- Visual Studio Code
- Git (optional, for version control)

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Django-Inventory-Management-System.git
```

Navigate into the project folder:

```bash
cd Django-Inventory-Management-System
```

Alternatively, download and extract the project ZIP file.

### Step 2: Create a Virtual Environment

```powershell
python -m venv venv
```

### Step 3: Activate the Virtual Environment

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

Then activate the environment again.

### Step 4: Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### Step 5: Apply Database Migrations

```powershell
python manage.py migrate
```

### Step 6: Create an Admin Account (Optional)

```powershell
python manage.py createsuperuser
```

Follow the instructions to create your administrator account.

### Step 7: Start the Development Server

```powershell
python manage.py runserver
```

Open the application in your browser:

**http://127.0.0.1:8000/**

## Django Admin

The project includes Django's built-in administration interface.

To access it:

1. Create a superuser using `python manage.py createsuperuser`.
2. Start the development server.
3. Open the admin URL:

```text
http://127.0.0.1:8000/admin/
```

4. Log in using your superuser credentials.

The admin interface can be used to manage registered database models.

## Running Tests

Run the following command to execute the application's automated tests:

```powershell
python manage.py test
```

The tests cover application pages, CRUD operations, form validation, duplicate records, product search, and related functionality.

## Manual Testing Checklist

Use this checklist to verify the application.

- [ ] Dashboard displays all four counts.
- [ ] Add a category successfully.
- [ ] Add a brand successfully.
- [ ] Duplicate brand and category names are rejected.
- [ ] Add a product with an image.
- [ ] Invalid price and negative stock values are rejected.
- [ ] Previously entered values are preserved after validation errors.
- [ ] Product list displays product details and available actions.
- [ ] View individual product details.
- [ ] Edit product information.
- [ ] Update a product without uploading a new image.
- [ ] Delete a product after confirmation.
- [ ] Deleting a brand or category used by a product displays an error.
- [ ] Search products by name.
- [ ] Sidebar navigation works correctly.
- [ ] Mobile navigation menu works correctly.

## Media and Static Files

- Uploaded product images are stored in `media/products/`.
- CSS files are stored in `inventory/static/inventory/css/`.
- JavaScript files are stored in `inventory/static/inventory/js/`.

**Note:** Bootstrap 5 is loaded through a CDN. An internet connection is required to load Bootstrap styling.

## Important Notes

- SQLite is used as the default database.
- The local database file is not included in the Git repository if it is excluded through `.gitignore`.
- Uploaded media files are stored locally.
- The project is designed to demonstrate Django CRUD operations and inventory management.
- The development server is intended for local development, not production deployment.

## Future Improvements

Possible enhancements for future versions:

- User registration and login.
- Role-based access control.
- Stock update history.
- Low-stock notifications.
- Product filtering and pagination.
- REST API integration.
- Reports and inventory analytics.

## Author

**Pavani Mada**

GitHub: https://github.com/Pavani-2116

---

**Project:** Product Inventory Management System  
**Framework:** Django  
**Language:** Python