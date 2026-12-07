# Product Inventory Management System (Django)

## Setup (Windows PowerShell, run inside this folder in VS Code terminal)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser   # optional, for /admin/
python manage.py runserver
```
If activation is blocked, run once: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

Open http://127.0.0.1:8000/

Run tests: `python manage.py test`

Note: Bootstrap 5 is loaded from a CDN, so an internet connection is needed for styling.
Uploaded images are stored in `media/products/`.

## Manual testing checklist
- [ ] Dashboard shows 4 counts
- [ ] Add category, add brand (duplicate names rejected, case-insensitive)
- [ ] Add product with image; price 0 and negative stock rejected; entered values kept on error
- [ ] Product list shows image, name, brand, category, price, stock, View/Edit/Delete
- [ ] View product details; Edit product (image optional on edit)
- [ ] Delete shows confirmation page; only POST deletes
- [ ] Deleting a brand/category used by a product shows an error message
- [ ] Search by product name; sidebar links all work; mobile menu works
