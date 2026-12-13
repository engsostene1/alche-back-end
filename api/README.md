# ��� API & ALX Project README

A simple guide to understanding APIs and how to use the `0-gather_data_from_an_API.py` project.

---

## 🌐 What is an API?

**API** stands for **Application Programming Interface**.

Think of it like a **waiter in a restaurant** 🍽️:

- **You** (the client) want food (data).
- **The kitchen** (the server/database) has the food.
- But you **can't walk into the kitchen** yourself.
- So you tell the **waiter** (the API) what you want, and the waiter brings it back to you.

That's exactly what an API does — it's a **messenger** that lets your program request data from another system and get a response back, without needing to know how that system works internally.

---

## 🔗 What is a REST API?

**REST** (Representational State Transfer) is a **style** of building APIs that uses **HTTP** — the same protocol your browser uses to load websites.

A REST API exposes **URLs (endpoints)** that return data, usually in **JSON** format.

### Example endpoints (from JSONPlaceholder):

| Endpoint | What it returns |
|---|---|
| `https://jsonplaceholder.typicode.com/users/2` | Info about user with ID 2 |
| `https://jsonplaceholder.typicode.com/todos` | List of ALL todos |
| `https://jsonplaceholder.typicode.com/todos?userId=2` | Only todos belonging to user 2 |

### Common HTTP methods:

| Method | Meaning | Analogy |
|---|---|---|
| `GET` | Read data | "Show me the menu" |
| `POST` | Create data | "I'd like to order this" |
| `PUT` | Update data | "Change my order" |
| `DELETE` | Remove data | "Cancel my order" |

For this project, we only use **GET** — we're just *reading* data.

---

## 🧩 How this project fits in

This project asks you to:

1. **Ask the API** for a specific employee's info.
2. **Ask the API** for that employee's TODO list.
3. **Format and print** the result in a very specific way.

So the flow is:

