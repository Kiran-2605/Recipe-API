# Recipe API

## Overview
The Recipe API is a production-ready backend application built using Django and Django REST Framework. It provides a robust API for managing recipes, including features for user authentication, recipe management, and image uploads.

## Features
- JWT authentication for secure access
- User registration and login
- CRUD operations for recipes
- Image upload support for recipes
- Pagination and search functionality
- Admin access to all recipes
- User-specific recipe access

## Project Structure
```
recipe_api
├── accounts
│   ├── migrations
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
├── recipes
│   ├── migrations
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
├── recipe_api
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── media
├── static
├── manage.py
├── requirements.txt
├── Procfile
├── README.md
└── .env.example
```

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   cd recipe_api
   ```

2. Create a virtual environment and activate it:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

4. Set up the database:
   ```
   python manage.py migrate
   ```

5. Create a superuser for admin access:
   ```
   python manage.py createsuperuser
   ```

6. Run the development server:
   ```
   python manage.py runserver
   ```

## API Endpoints
- **Authentication**
  - POST `/api/auth/register/` - Register a new user
  - POST `/api/auth/login/` - Login and receive JWT token
  - POST `/api/auth/token/refresh/` - Refresh JWT token

- **Recipes**
  - GET `/api/recipes/` - List all recipes (authenticated users only)
  - POST `/api/recipes/` - Create a new recipe (authenticated users only)
  - GET `/api/recipes/{id}/` - Retrieve a specific recipe
  - PUT `/api/recipes/{id}/` - Update a specific recipe (authenticated users only)
  - DELETE `/api/recipes/{id}/` - Delete a specific recipe (authenticated users only)

## Deployment
To deploy the application, follow these steps:
1. Ensure all environment variables are set in a `.env` file.
2. Use Gunicorn to serve the application:
   ```
   gunicorn recipe_api.wsgi:application --bind 0.0.0.0:8000
   ```
3. Configure your web server (e.g., Nginx) to serve static files and proxy requests to Gunicorn.

## CORS
CORS is enabled for frontend applications to access the API. Adjust the settings in `settings.py` as needed.

## License
This project is licensed under the MIT License. See the LICENSE file for details.