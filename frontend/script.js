const get_information_button = document.querySelector(".button1");
const encrypt_button = document.querySelector(".button2");
const api_response_div = document.querySelector(".api_response");
const input_field = document.querySelector("input");

get_information_button.addEventListener("click", async () => {
  if (api_response_div.textContent !== "") {
    api_response_div.textContent = "";
  }
  api_response_div.textContent;
  api_data = await fetch_api_data("http://localhost:5000/get-info");
  api_response_div.textContent = JSON.stringify(api_data);
});

encrypt_button.addEventListener("click", async () => {
  if (api_response_div.textContent !== "") {
    api_response_div.textContent = "";
  }
  const text_to_encrypt = input_field.value;
  encrypt_response = await fetch(`http://localhost:5000/encrypt`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ data: text_to_encrypt }),
  });
  encrypt_data = await encrypt_response.json();
  api_response_div.textContent = encrypt_data.ciphertext;
});

async function fetch_api_data(api_url) {
  api_fetch = await fetch(api_url);
  api_data = await api_fetch.json();
  return api_data;
}
