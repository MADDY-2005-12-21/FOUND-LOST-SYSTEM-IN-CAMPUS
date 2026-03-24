const API = "http://127.0.0.1:5000/api/register";

async function register() {
  const email = document.getElementById("email").value;
  const password = document.getElementById("password").value;

  await fetch(API, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({ email, password })
  });

  alert("Registered successfully");
  window.location.href = "login.html";
}