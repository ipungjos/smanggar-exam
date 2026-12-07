const startButton = document.getElementById("start-button");
const examSection = document.getElementById("exam-section");
const examFrame = document.getElementById("exam-frame");

startButton.addEventListener("click", () => {
  examSection.hidden = false;
  startButton.textContent = "LANJUTKAN UJIAN";
  examSection.scrollIntoView({ behavior: "smooth", block: "start" });
});

document.getElementById("year").textContent = new Date().getFullYear();

// The official Google Forms URL is intentionally kept in index.html.
// No student identity or answer data is collected by this website.
