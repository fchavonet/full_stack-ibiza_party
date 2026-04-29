/***********************
* TICKET FORM BEHAVIOR *
***********************/

const ticketForm = document.getElementById("ticket-form");
const API_URL = "http://127.0.0.1:5000/tickets";

ticketForm.addEventListener("submit", async function (event) {
  // Prevent page reload.
  event.preventDefault();

  // Extract form data.
  const formData = new FormData(ticketForm);

  // Build payload object.
  const ticketData = {
    firstName: formData.get("first-name").trim(),
    lastName: formData.get("last-name").trim(),
    email: formData.get("email").trim(),
    ticketType: formData.get("ticket-type"),
  };

  try {
    // Send POST request to backend.
    const response = await fetch(API_URL, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(ticketData),
    });

    // Handle error response.
    if (!response.ok) {
      alert("Une erreur est survenue.");
      return;
    }

    // Success feedback.
    alert("Votre réservation a bien été prise en compte.");

    // Reset form fields.
    ticketForm.reset();
  } catch (error) {
    // Network or server error.
    alert("Impossible de contacter le serveur.");
  }
});