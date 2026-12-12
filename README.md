# Django Task Manager API

🚀 **Live Demo:** [https://django-task-manager-api-lm43.onrender.com/](https://django-task-manager-api-lm43.onrender.com/)

A full-featured Task Management application built using **Python, Django, Django REST Framework, and SQLite**. It provides JWT-based authentication, role-based access control, task management, filtering, searching, sorting, pagination, and a simple web dashboard.

## Features

### 1. Authentication and Authorization
- User registration.
- User login using JWT authentication.
- JWT access and refresh tokens.
- Secure password hashing using Django.
- Protected API endpoints.
- Role-based access control using Django Groups.

### 2. Task Management
- Create new tasks.
- Retrieve task details.
- Update existing tasks.
- Delete tasks.
- Assign tasks automatically to the logged-in user.
- Store task title and description.
- Track task completion status.
- Set optional due dates.
- Track task creation and update timestamps.

### 3. Role-Based Access Control (RBAC)

The application supports two roles:

**Admin**
- View all tasks.
- Create, update, and delete tasks.
- Filter tasks by owner.
- View registered users.
- Assign roles to users.
- Access administrative functionality.

**User**
- Create tasks.
- View their own tasks.
- Update their own tasks.
- Delete their own tasks.
- Cannot access other users' tasks.
- Cannot access admin-only endpoints.

Roles are managed through Django Groups named `Admin` and `User`.

### 4. Search, Filtering and Sorting
- Filter tasks by completion status.
- Search tasks by title and description.
- Sort tasks by title.
- Sort by creation date.
- Sort by updated date.
- Sort by due date.
- Filter tasks by owner (Admin only).

### 5. Pagination
- API pagination using Django REST Framework.
- Default page size: 5 tasks.

### 6. Frontend Dashboard
- Login and registration pages.
- Task dashboard.
- Create, edit, and delete tasks.
- View task status and due dates.
- Search and filter tasks.
- Sorting and pagination.
- Admin user management interface.
- Display the username of the task creator.

### 7. Docker Support
- Dockerfile included.
- Docker Compose configuration included.
- Containerized application setup.

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| Django REST Framework | REST API development |
| Simple JWT | Authentication |
| SQLite | Database |
| HTML | Frontend structure |
| Tailwind CSS | Frontend styling |
| JavaScript | Frontend functionality |
| Postman | API testing |
| Git & GitHub | Version control |
| Docker | Containerization |

---

## Project Structure

```text
TaskManagerAPI/
│
├── accounts/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── permissions.py
│   └── urls.py
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── tasks/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── permissions.py
│   └── urls.py
│
├── frontend/
│   ├── templates/
│   ├── views.py
│   └── urls.py
│
├── manage.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
└── README.md
```

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/piyushsurve/django-task-manager-api.git
```

### 2. Navigate to the Project

```bash
cd django-task-manager-api
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create a Django Superuser

```bash
python manage.py createsuperuser
```

Enter your own username, email, and password when prompted.

### 7. Run the Development Server

```bash
python manage.py runserver
```

Open the application:

- Frontend: http://127.0.0.1:8000/
- Django Admin: http://127.0.0.1:8000/admin/

---

## Django Admin Setup

Django Admin allows administrators to manage application users, groups, and other registered models.

### Step 1: Access Django Admin

Open:

http://127.0.0.1:8000/admin/

### Step 2: Login

Use the username and password you created with:

```bash
python manage.py createsuperuser
```

**Security:** Admin credentials are not included in this public repository. Each developer should create their own local superuser.

### Step 3: Create User Groups

After logging in:

1. Open **Groups**.
2. Click **Add Group**.
3. Create a group named `Admin`.
4. Create another group named `User`.
5. Save both groups.

### Step 4: Assign Roles to Users

1. Open **Users** in Django Admin.
2. Select the user you want to manage.
3. Find the Groups section.
4. Assign either `Admin` or `User`.
5. Save the changes.

**Important:** The application's role-based permissions depend on these exact group names. A superuser should also be assigned to the `Admin` group if you want that account to pass the application's group-based API permission checks.

---

## API Documentation

**Base URL:**

```text
http://127.0.0.1:8000/
```

All API endpoints are available through the `/auth/` and `/api/` routes.

### 1. Authentication Endpoints

| Method | Endpoint | Description | Access |
|---|---|---|---|
| POST | `/auth/register/` | Register a new user | Public |
| POST | `/auth/login/` | Login and obtain JWT tokens | Public |
| POST | `/auth/refresh/` | Refresh access token | Public |

#### Register User

**Endpoint:**

```http
POST /auth/register/
```

**Request Body:**

```json
{
    "username": "piyush",
    "email": "piyush@example.com",
    "password": "your-password"
}
```

#### Login

**Endpoint:**

```http
POST /auth/login/
```

**Request Body:**

```json
{
    "username": "piyush",
    "password": "your-password"
}
```

The response provides an access token and a refresh token.

#### Refresh Token

**Endpoint:**

```http
POST /auth/refresh/
```

**Request Body:**

```json
{
    "refresh": "your-refresh-token"
}
```

---

### 2. Task Management Endpoints

All task endpoints require JWT authentication.

Use this header in Postman:

```http
Authorization: Bearer YOUR_ACCESS_TOKEN
```

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/tasks/` | Get tasks |
| POST | `/api/tasks/` | Create a task |
| GET | `/api/tasks/{id}/` | Get a specific task |
| PUT | `/api/tasks/{id}/` | Update a task |
| PATCH | `/api/tasks/{id}/` | Partially update a task |
| DELETE | `/api/tasks/{id}/` | Delete a task |

#### Create Task

**Endpoint:**

```http
POST /api/tasks/
```

**Request Body:**

```json
{
    "title": "Complete Django Project",
    "description": "Finish the Task Manager API assessment.",
    "status": false,
    "due_date": "2026-12-20"
}
```

The task owner is assigned automatically using the authenticated user.

#### Update Task

**Endpoint:**

```http
PATCH /api/tasks/1/
```

**Request Body:**

```json
{
    "status": true,
    "due_date": "2026-12-25"
}
```

The `due_date` field is optional and accepts `YYYY-MM-DD` format or `null`.

---

### 3. Filtering, Searching, Sorting and Pagination

These features are available through query parameters.

| Feature | Example Endpoint |
|---|---|
| Filter completed tasks | `/api/tasks/?status=true` |
| Filter pending tasks | `/api/tasks/?status=false` |
| Search by title or description | `/api/tasks/?search=Django` |
| Sort by title | `/api/tasks/?ordering=title` |
| Sort by newest | `/api/tasks/?ordering=-created_at` |
| Sort by oldest | `/api/tasks/?ordering=created_at` |
| Sort by updated date | `/api/tasks/?ordering=-updated_at` |
| Sort by earliest due date | `/api/tasks/?ordering=due_date` |
| Sort by latest due date | `/api/tasks/?ordering=-due_date` |
| Get page 2 | `/api/tasks/?page=2` |
| Admin filter by owner | `/api/tasks/?owner=2` |

You can combine query parameters:

```http
/api/tasks/?status=false&search=Django&ordering=-created_at&page=1
```

**Note:** The owner filter is intended for Admin users. Regular users only receive their own tasks.

---

### 4. Admin User Management Endpoints

These endpoints require Admin access.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/auth/users/` | View registered users |
| POST | `/auth/users/{user_id}/assign-role/` | Assign a role to a user |

#### View Users

```http
GET /auth/users/
```

#### Assign a Role

```http
POST /auth/users/2/assign-role/
```

**Request Body:**

```json
{
    "role": "User"
}
```

To assign the Admin role:

```json
{
    "role": "Admin"
}
```

---

## Testing with Postman

You can test the APIs using Postman.

Recommended testing sequence:

1. Register a new user.
2. Login and obtain JWT tokens.
3. Copy the access token.
4. Add the token to the Authorization header as a Bearer Token.
5. Create a task.
6. Retrieve all accessible tasks.
7. Update a task.
8. Test task deletion.
9. Test filtering and searching.
10. Test pagination and sorting.
11. Test role-based access using Admin and User accounts.

---

## Docker Setup

Make sure Docker Desktop is installed and running.

Build and start the application:

```bash
docker compose up --build
```

Open:

```text
http://localhost:8000/
```

Create a superuser inside the running container:

```bash
docker compose exec web python manage.py createsuperuser
```

Stop the containers:

```bash
docker compose down
```

---

## Security Notes

- Never commit passwords, secret keys, or `.env` files to GitHub.
- Create your own Django superuser for local development.
- Use JWT access tokens to access protected API endpoints.
- Admin-only operations are protected by role-based permissions.
- Regular users can only manage their own tasks.
- The included Django development server is intended for development and demonstration, not production deployment.

---

## Future Improvements

- Unit tests for models, authentication, and permissions.
- Email notifications for upcoming task deadlines.
- Password reset functionality.
- Production deployment.
- Improved dashboard analytics.

---

## Author

**Piyush Surve**

- GitHub: https://github.com/piyushsurve
- LinkedIn: https://www.linkedin.com/in/piyush-surve/
- Portfolio: https://piyush-surve-portfolio.netlify.app/

---

## License

This project is available for learning and educational purposes.
