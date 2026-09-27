# FastAPI Authentication & User Management API

A RESTful API built with **FastAPI** that provides user registration, authentication, and authenticated user account management.

The project also uses FastAPI's built-in **OpenAPI integration** to automatically generate interactive API documentation with Swagger UI and ReDoc.

---

## Features

- User registration
- User login
- Authentication and protected routes
- Get authenticated user's information
- Update authenticated user's information
- Delete authenticated user's account
- Request validation with Pydantic
- Automatic OpenAPI schema generation
- Interactive Swagger UI
- ReDoc API documentation
- RESTful API architecture

---

## API Endpoints

### Authentication

| Method | Endpoint | Description | Authentication |
|--------|----------|-------------|----------------|
| `POST` | `/auth/register` | Register a new user | Not Required |
| `POST` | `/auth/login` | Login an existing user | Not Required |

### User

| Method | Endpoint | Description | Authentication |
|--------|----------|-------------|----------------|
| `GET` | `/users/me` | Get current authenticated user | Required |
| `PUT` | `/users/me` | Update current authenticated user | Required |
| `DELETE` | `/users/me` | Delete current authenticated user | Required |

---
## Swagger UI
![Swagger API Documentation](docs/swaggerUI.png)

## API Documentation

FastAPI automatically generates API documentation using the OpenAPI specification.

### Swagger UI

After starting the application, open:

```text
http://127.0.0.1:8000/docs