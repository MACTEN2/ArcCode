const API_URL = "http://localhost:8000";

async function parseErrorDetail(response) {
  const body = await response.json().catch(() => ({}));
  return body.detail || `Request failed (${response.status})`;
}

async function authGet(path, token) {
  const response = await fetch(`${API_URL}${path}`, {
    headers: { Authorization: `Bearer ${token}` },
  });

  if (!response.ok) {
    throw new Error(await parseErrorDetail(response));
  }

  return response.json();
}

export async function registerUser(username, email, password) {
  const response = await fetch(`${API_URL}/api/auth/register`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username, email, password }),
  });

  if (!response.ok) {
    throw new Error(await parseErrorDetail(response));
  }

  return response.json();
}

export async function loginUser(username, password) {
  const response = await fetch(`${API_URL}/api/auth/login`, {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ username, password }),
  });

  if (!response.ok) {
    throw new Error(await parseErrorDetail(response));
  }

  return response.json();
}

export async function fetchCurrentUser(token) {
  return authGet("/api/auth/me", token);
}

export async function submitToArena(token, submission) {
  const response = await fetch(`${API_URL}/api/arena/submit`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify(submission),
  });

  if (!response.ok) {
    throw new Error(await parseErrorDetail(response));
  }

  return response.json();
}

export async function fetchArenaProblems(token) {
  return authGet("/api/arena/problems", token);
}

export async function fetchMyProgress(token) {
  return authGet("/api/arena/progress", token);
}

export async function fetchStudyModules(token) {
  return authGet("/api/study/modules", token);
}

export async function fetchProgressByCategory(token) {
  return authGet("/api/study/progress-by-category", token);
}
