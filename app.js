const startButton = document.getElementById("start-button");
const examSection = document.getElementById("exam-section");
const examFrame = document.getElementById("exam-frame");
const consentOverlay = document.getElementById("consent-overlay");
const consentCheckbox = document.getElementById("consent-checkbox");
const confirmStart = document.getElementById("confirm-start");
const warningBanner = document.getElementById("warning-banner");
const warningMessage = document.getElementById("warning-message");

document.getElementById("year").textContent = new Date().getFullYear();

// Confirmation before showing the exam form.
startButton.addEventListener("click", () => {
  consentOverlay.hidden = false;
  consentCheckbox.checked = false;
  confirmStart.disabled = true;
  consentCheckbox.focus();
});

consentCheckbox.addEventListener("change", () => {
  confirmStart.disabled = !consentCheckbox.checked;
});

document.getElementById("cancel-start").addEventListener("click", () => {
  consentOverlay.hidden = true;
  startButton.focus();
});

confirmStart.addEventListener("click", () => {
  if (!consentCheckbox.checked) return;
  consentOverlay.hidden = true;
  examSection.hidden = false;
  startButton.textContent = "LANJUTKAN UJIAN";
  examSection.scrollIntoView({ behavior: "smooth", block: "start" });
});

// Count times the browser page becomes hidden while the exam is open.
// This is a reminder only; it cannot identify which app was opened or lock the phone.
let awayCount = 0;
document.addEventListener("visibilitychange", () => {
  if (!examSection.hidden && document.visibilityState === "visible" && awayCount > 0) {
    warningBanner.hidden = false;
    warningMessage.textContent =
      "Halaman ujian sempat ditinggalkan " + awayCount +
      " kali. Tetap kerjakan secara mandiri dan ikuti arahan pengawas.";
  } else if (!examSection.hidden && document.visibilityState === "hidden") {
    awayCount += 1;
  }
});

// Deter copying only on the portal page itself.
// Google Forms is hosted in a separate, cross-origin iframe; this cannot block copying inside the form.
document.addEventListener("contextmenu", (event) => {
  if (!event.target.closest("#exam-frame")) event.preventDefault();
});

document.addEventListener("copy", (event) => {
  if (!event.target.closest("#exam-frame")) event.preventDefault();
});

document.addEventListener("cut", (event) => {
  if (!event.target.closest("#exam-frame")) event.preventDefault();
});

document.addEventListener("keydown", (event) => {
  const key = event.key.toLowerCase();
  if ((event.ctrlKey || event.metaKey) && ["c", "x", "u", "s", "p"].includes(key)) {
    event.preventDefault();
  }
});

// The official Google Forms URL is intentionally kept in index.html.
// No student identity or answer data is collected by this website.
