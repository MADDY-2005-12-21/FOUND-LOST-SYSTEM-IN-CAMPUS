const API = "http://127.0.0.1:5000/api/items";

async function addItem() {
  const title = document.getElementById("title").value;
  const description = document.getElementById("desc").value;
  const location = document.getElementById("location").value;
  const type = document.getElementById("type").value;
  const file = document.getElementById("image").files[0];

  if (!title || !description || !location) {
    alert("Fill all fields");
    return;
  }

  let imageBase64 = "";

  if (file) {
    const reader = new FileReader();
    reader.readAsDataURL(file);

    reader.onload = async () => {
      imageBase64 = reader.result;

      const res = await fetch(API, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
          title, description, location, type, image: imageBase64
        })
      });

      const data = await res.json();
      alert(data.message);
      loadItems();
    };
  } else {
    const res = await fetch(API, {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({ title, description, location, type })
    });

    const data = await res.json();
    alert(data.message);
    loadItems();
  }
}

async function deleteItem(id) {
  await fetch(`${API}/${id}`, { method: "DELETE" });
  loadItems();
}

async function loadItems() {
  const res = await fetch(API);
  const data = await res.json();

  const container = document.getElementById("items");
  container.innerHTML = "";

  data.forEach(item => {
    const div = document.createElement("div");
    div.innerHTML = `
      <b>${item.title}</b> (${item.type})<br>
      ${item.description}<br>
      📍 ${item.location}<br>
      ${item.image ? `<img src="${item.image}" width="150">` : ""}
      <br><button onclick="deleteItem(${item.id})">Delete</button>
    `;
    container.appendChild(div);
  });
}

loadItems();