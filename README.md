# Megano — Django  Project

Backend for an e-commerce store with authentication, catalog, basket, orders, and payment logic.  
Project implements full REST API according to the OpenAPI 3.0 specification located in `swagger/swagger.yaml`.

---

## 🚀 Installation

### 1. Clone the project
git clone <repository-url>

cd python_django_diploma



### 2. Create virtual environment
python -m venv venv

venv\Scripts\activate # Windows

source venv/bin/activate # Linux/macOS



### 3. Install dependencies
pip install -r requirements.txt



### 4. Run migrations
python manage.py migrate



### 5. Create superuser
python manage.py createsuperuser



### 6. Start the server
python manage.py runserver



---

## 📘 API Documentation (Swagger)

Swagger UI:
http://127.0.0.1:8000/api/schema/swagger/


OpenAPI spec:
swagger/swagger.yaml


---

## 📂 Project Structure

    python_django_diploma/                    # Frontend part (HTML templates, assets)                       
    │   ├── diploma-frontend/                 # Compiled/optimized frontend files               
    │      ├── dist/                          # Source frontend project (JS/CSS)      
    │      ├── frontend/                      # Swagger UI static files          
    │      ├── swagger/                       # HTML templates for frontend pages         
    │      ├── templates/                     # OpenAPI Specification           
    │       ├── swagger/                      # API schema used by Swagger UI          
    │           └── swagger.yaml              # Main Django backend project                  
    │                                  
    ├── megano/                               # Main Django backend project  
    │   ├── accounts/                        # Authentication: login, signup, logout
    │   ├── basket/                          # Shopping cart (session + DB)
    │   ├── catalog/                         # Catalog pages, categories, filters  
    │   ├── products/                        # Product logic: tags, images, reviews     
    │   ├── orders/                          # Order creation, order details, payment    
    │   ├── uploads/                         # Media uploads (product images, avatars)
    │   ├── db.sqlite3                       # Local SQLite database
    │   └── manage.py                        # Django main management script
                                  


---

## 🔐 Authentication

Session-based authentication.

**Endpoints:**
- `POST /sign-in`
- `POST /sign-up`
- `POST /sign-out`

After sign-in, the user receives a session cookie (`sessionid`).

---

## 🛒 Basket

Works for both authenticated and anonymous users.

Anonymous → stored in session  
Authorized → stored in `Cart` + `CartItem` tables

**Endpoints:**
- `GET /basket`
- `POST /basket`
- `DELETE /basket`

---

## 🧾 Orders

Only for authenticated users.

**Endpoints:**
- `GET /orders` — list of user orders  
- `POST /orders` — create order from basket  
- `GET /orders/{id}` — order details  
- `POST /orders/{id}` — update/confirm order  

---

## 💳 Payment

Mock payment — marks order as paid.

**Endpoint:**
- `POST /payment/{id}`

---

## 👤 Profile

**Endpoints:**
- `GET /profile`
- `POST /profile`
- `POST /profile/password`
- `POST /profile/avatar`

---

## 📦 Catalog

**Endpoints:**
- `GET /categories`
- `GET /catalog`
- `GET /products/popular`
- `GET /products/limited`
- `GET /sales`
- `GET /banners`
- `GET /product/{id}`
- `POST /product/{id}/review`
- `GET /tags`

---

## 🛠 Technologies

- Python 3.13  
- Django & Django REST Framework  
- SQLite  
- Swagger / OpenAPI  
- Session Authentication  

---

## 👑 Admin Panel

http://127.0.0.1:8000/admin/


Manage products, categories, orders, tags, users.

---

## 📄 License

This project  is intended for educational use.