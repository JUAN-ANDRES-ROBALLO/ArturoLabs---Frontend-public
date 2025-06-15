const API_URL = "http://localhost:8000/api"; // Ajusta la URL según sea necesario

export async function login(ci, password) {
  console.log("➡️ login() llamado con", ci, password);
  try {
    const response = await fetch(`${API_URL}/token/`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ ci, password })
    });

    const data = await response.json();
    console.log("Login response:", data);

    if (response.ok && data.access && data.refresh) {
      localStorage.setItem("access", data.access);
      localStorage.setItem("refresh", data.refresh);
      return { success: true, message: data.message };
    } else {
      return { success: false, message: data.message || "Error en login" };
    }
  } catch (error) {
    console.error("Error durante login:", error);
    return { success: false, message: "Fallo en la conexión" };
  }
}


export function getAccessToken() {
  return localStorage.getItem("access");
}

export async function refreshToken() {
  try {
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
  } catch (error) {
    console.error("Error al refrescar token:", error);
    return false;
  }
}

export function logout() {
  localStorage.removeItem("access");
  localStorage.removeItem("refresh");
}

// Nuevo: fetchConToken que renueva el access token si expira
export async function fetchConToken(url, options = {}) {
  const accessToken = getAccessToken();

  const headers = {
    ...options.headers,
    Authorization: `Bearer ${accessToken}`,
    "Content-Type": "application/json",
  };

  const response = await fetch(url, {
    ...options,
    headers,
  });

  if (response.status === 401) {
    const refreshed = await refreshToken();
    if (refreshed) {
      const newAccessToken = getAccessToken();
      const retryHeaders = {
        ...options.headers,
        Authorization: `Bearer ${newAccessToken}`,
        "Content-Type": "application/json",
      };

      return fetch(url, {
        ...options,
        headers: retryHeaders,
      });
    } else {
      logout();
      throw new Error("Sesión expirada. Por favor, iniciá sesión nuevamente.");
    }
  }

  return response;
}