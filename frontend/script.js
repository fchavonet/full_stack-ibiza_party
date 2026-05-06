/**********************
* COUNTDOWN BEHAVIOR *
**********************/

const eventDate = new Date("2027-07-24T20:00:00").getTime();

const daysElement = document.getElementById("days-element");
const hoursElement = document.getElementById("hours-element");
const minutesElement = document.getElementById("minutes-element");
const secondsElement = document.getElementById("seconds-element");

function updateCountdown() {
  const currentDate = new Date().getTime();
  const timeLeft = eventDate - currentDate;

  if (timeLeft <= 0) {
    daysElement.textContent = "000";
    hoursElement.textContent = "00";
    minutesElement.textContent = "00";
    secondsElement.textContent = "00";
    return;
  }

  const days = Math.floor(timeLeft / (1000 * 60 * 60 * 24));
  const hours = Math.floor((timeLeft / (1000 * 60 * 60)) % 24);
  const minutes = Math.floor((timeLeft / (1000 * 60)) % 60);
  const seconds = Math.floor((timeLeft / 1000) % 60);

  daysElement.textContent = String(days).padStart(3, "0");
  hoursElement.textContent = String(hours).padStart(2, "0");
  minutesElement.textContent = String(minutes).padStart(2, "0");
  secondsElement.textContent = String(seconds).padStart(2, "0");
}

updateCountdown();
setInterval(updateCountdown, 1000);


/*****************
* VIDEO BEHAVIOR *
*****************/

const backgroundVideo = document.getElementById("background-video");

backgroundVideo.preload = "auto";
backgroundVideo.load();

backgroundVideo.addEventListener("loadedmetadata", function () {
  backgroundVideo.currentTime = 2;

  backgroundVideo.play().catch(function () {
    // Autoplay silently blocked if browser refuses it.
  });
});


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


/***********************
* FOOTER DATE BEHAVIOR *
***********************/

document.getElementById("year").textContent = new Date().getFullYear();