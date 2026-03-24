const API = "http://127.0.0.1:5000/api/items";

async function loadItems() {
  const res = await fetch(API);
  const data = await res.json();

  const container = document.getElementById("items");
  container.innerHTML = "";

  data.forEach(item => {
    const div = document.createElement("div");
    div.innerHTML = `
      <b>${item.title}</b> (${item.type}) <br>
      ${item.description} <br>
      📍 ${item.location} <br>
      ${item.image ? `<img src="${item.image}" width="150">` : ""}
      <br><br>
      <button onclick="deleteItem(${item.id})">Delete</button>
    `;
    container.appendChild(div);
  });
}

async function deleteItem(id) {
  await fetch(`${API}/${id}`, {
    method: "DELETE"
  });
  loadItems();
}

loadItems();