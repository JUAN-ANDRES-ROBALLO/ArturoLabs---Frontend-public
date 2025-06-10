// auth.js

const API_URL = "http://localhost:8000/api"; // Ajusta la URL

export async function login(ci, password) {
  const response = await fetch(`${API_URL}/token/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username: ci, password })  // Django espera "username"
  });

  const data = await response.json();

  if (response.ok && data.access && data.refresh) {
    localStorage.setItem("access", data.access);
    localStorage.setItem("refresh", data.refresh);
    return true;
  } else {
    return false;
  }
}

export function getAccessToken() {
    return localStorage.getItem("access");
}

export async function refreshToken() {
    const response = await fetch(`${API_URL}/token/refresh/`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ refresh: localStorage.getItem("refresh") }),
    });

    if (response.ok) {
        const data = await response.json();
        localStorage.setItem("access", data.access);
        return true;
    } else {
        return false;
    }
}

export function logout() {
    localStorage.removeItem("access");
    localStorage.removeItem("refresh");
}
