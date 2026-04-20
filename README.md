# 🛒 Django eCart Website

A simple **eCommerce (eCart) web application** built using **Django**.  
This project demonstrates core eCommerce functionality like product listing, cart management, and order placement.

---

## 🚀 Features

- 📦 Product listing
- 🛒 Add to cart
- 🔢 Quantity management
- ❌ Remove items from cart
- 💰 Total price calculation
- 🧾 Checkout system
- 📁 Order storage
- 🔐 Admin panel for managing products

---

## 🛠️ Tech Stack

- **Backend:** Django (Python)
- **Database:** SQLite (default)
- **Frontend:** HTML (Django Templates)
- **Other:** Django ORM, Sessions

---

## 📂 Project Structure
ecart/
│
├── ecart/ # Project settings
│ ├── init.py
│ ├── settings.py
│ ├── urls.py
│ ├── asgi.py
│ └── wsgi.py
│
├── store/ # Main app
│ ├── migrations/
│ ├── templates/
│ │ └── store/
│ │ ├── products.html
│ │ ├── cart.html
│ │ └── checkout.html
│ ├── models.py
│ ├── views.py
│ ├── urls.py
│ ├── admin.py
│ └── apps.py
│
├── db.sqlite3
├── manage.py
└── requirements.txt

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository


git clone https://github.com/your-username/ecart-django.git

cd ecart-django


---

### 2️⃣ Create Virtual Environment


python -m venv env


Activate it:

**Windows:**

env\Scripts\activate


**Mac/Linux:**

source env/bin/activate


---

### 3️⃣ Install Dependencies


pip install django


(Optional for image handling):

pip install pillow


---

### 4️⃣ Apply Migrations


python manage.py makemigrations
python manage.py migrate


---

### 5️⃣ Create Superuser


python manage.py createsuperuser


---

### 6️⃣ Run Development Server


python manage.py runserver


Open in browser:

http://127.0.0.1:8000/


Admin panel:

http://127.0.0.1:8000/admin


---

## 🧪 How It Works

- Admin adds products through Django admin panel
- Users can:
  - Browse products
  - Add items to cart
  - Increase quantity automatically
  - Remove items from cart
  - Checkout with name and address
- Cart is stored using **session-based storage**
- Orders are saved in the database

---

## 🔮 Future Improvements

- 🔐 User authentication (Login / Signup)
- 💳 Payment integration (Razorpay / Stripe)
- 🌐 REST API using Django REST Framework
- ⚛️ React frontend
- 📦 Order tracking system
- 📧 Email confirmation on order

---

## 🐞 Common Issues

- **TemplateDoesNotExist**
  - Ensure templates are inside:
    ```
    store/templates/store/
    ```

- **Static files not loading**
  - Configure `STATIC_URL` and `STATICFILES_DIRS`

- **Cart not working**
  - Check session configuration in `settings.py`

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository  
2. Create a new branch  
3. Make your changes  
4. Submit a pull request  

---

## 📄 License

This project is for **educational purposes only**.

---

## 👨‍💻 Author

**Febin K S**  
- GitHub: https://github.com/febinjhon0  

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!
