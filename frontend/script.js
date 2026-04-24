/***********************
* TICKET FORM BEHAVIOR *
***********************/

const ticketForm = document.getElementById("ticket-form");
const formMessage = document.getElementById("form-message");
const API_URL = "http://127.0.0.1:5000/tickets";

let messageTimeout;

function showMessage(message, type) {
  formMessage.textContent = message;

  formMessage.classList.remove("success", "error");
  formMessage.classList.add(type);

  clearTimeout(messageTimeout);

  messageTimeout = setTimeout(function () {
    formMessage.textContent = "";
    formMessage.classList.remove("success", "error");
  }, 3000);
}

ticketForm.addEventListener("submit", async function (event) {
  event.preventDefault();

  formMessage.textContent = "";
  formMessage.classList.remove("success", "error");

  const formData = new FormData(ticketForm);

  const ticketData = {
    firstName: formData.get("first-name").trim(),
    lastName: formData.get("last-name").trim(),
    email: formData.get("email").trim(),
    ticketType: formData.get("ticket-type"),
  };

  try {
    const response = await fetch(API_URL, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(ticketData),
    });

    const data = await response.json();

    if (!response.ok) {
      showMessage(data.message || "Une erreur est survenue.", "error");
      return;
    }

    showMessage("Votre réservation a bien été prise en compte.", "success");

    ticketForm.reset();
  } catch (error) {
    showMessage("Impossible de contacter le serveur.", "error");
  }
});