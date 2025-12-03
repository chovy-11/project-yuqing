# API Documentation

## Overview

This document describes the RESTful API endpoints provided by the Flask application.

## Base URL

All API endpoints are prefixed with `/api/v1/`. For example, the healthcheck endpoint is accessible at `http://localhost:5000/api/v1/healthcheck`.

## Response Format

All API responses are in JSON format with the following structure:

```json
{
  "status": "success",
  "data": { /* response data */ }
}
```

Error responses will have a similar structure with an error message:

```json
{
  "status": "error",
  "message": "Error description"
}
```

## Endpoints

### Health Check

**GET /api/v1/healthcheck**

Check if the API is running.

**Response:**

```json
{
  "status": "ok",
  "message": "API is running successfully"
}
```

### Users

#### Get All Users

**GET /api/v1/users**

Retrieve a list of all users.

**Response:**

```json
[
  {
    "id": 1,
    "username": "admin",
    "email": "admin@example.com",
    "created_at": "2023-10-01T10:00:00",
    "updated_at": "2023-10-01T10:00:00"
  },
  {
    "id": 2,
    "username": "user1",
    "email": "user1@example.com",
    "created_at": "2023-10-01T11:00:00",
    "updated_at": "2023-10-01T11:00:00"
  }
]
```

#### Get a Single User

**GET /api/v1/users/{id}**

Retrieve a single user by ID.

**Response:**

```json
{
  "id": 1,
  "username": "admin",
  "email": "admin@example.com",
  "created_at": "2023-10-01T10:00:00",
  "updated_at": "2023-10-01T10:00:00"
}
```

#### Create a New User

**POST /api/v1/users**

Create a new user.

**Request Body:**

```json
{
  "username": "newuser",
  "email": "newuser@example.com",
  "password": "password123"
}
```

**Response:**

```json
{
  "id": 3,
  "username": "newuser",
  "email": "newuser@example.com",
  "created_at": "2023-10-01T12:00:00",
  "updated_at": "2023-10-01T12:00:00"
}
```

#### Update a User

**PUT /api/v1/users/{id}**

Update an existing user.

**Request Body:**

```json
{
  "username": "updateduser",
  "email": "updateduser@example.com"
}
```

**Response:**

```json
{
  "id": 3,
  "username": "updateduser",
  "email": "updateduser@example.com",
  "created_at": "2023-10-01T12:00:00",
  "updated_at": "2023-10-01T13:00:00"
}
```

#### Delete a User

**DELETE /api/v1/users/{id}**

Delete a user by ID.

**Response:**

```json
{
  "message": "User deleted successfully"
}
```

## Authentication

Currently, the API does not implement authentication. In a production environment, you would typically add JWT authentication or another authentication mechanism.

## Error Handling

The API uses standard HTTP status codes to indicate the success or failure of requests:

- `200 OK`: Request was successful
- `201 Created`: Resource was created successfully
- `400 Bad Request`: Invalid request parameters
- `404 Not Found`: Resource not found
- `500 Internal Server Error`: Server error

## Rate Limiting

Rate limiting is not implemented in the current version. Consider adding it for production deployments.

## Versioning

The API is versioned using the URL prefix `/api/v1/`. Future versions will use different prefixes (e.g., `/api/v2/`).
