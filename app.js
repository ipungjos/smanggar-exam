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

// Count departures while the exam page is open.
// First and second departures show warnings. The third locks the exam portal.
// A normal website cannot force-close the Android browser or other apps.
let awayCount = 0;
let examLocked = false;

document.addEventListener("visibilitychange", () => {
  if (examSection.hidden || examLocked) return;

  if (document.visibilityState === "hidden") {
    awayCount += 1;
    return;
  }

  if (document.visibilityState === "visible" && awayCount > 0) {
    warningBanner.hidden = false;

    if (awayCount >= 3) {
      examLocked = true;
      warningBanner.innerHTML =
        "<strong>Akses ujian dikunci</strong>" +
        "<span>Anda telah meninggalkan halaman ujian sebanyak 3 kali. " +
        "Lembar ujian pada portal ini ditutup. Segera hubungi pengawas untuk pemeriksaan. " +
        "Jangan mencoba mengirim ulang jawaban.</span>";
      examFrame.hidden = true;
      startButton.disabled = true;
      startButton.textContent = "AKSES UJIAN DIKUNCI";
      warningBanner.scrollIntoView({ behavior: "smooth", block: "center" });
      return;
    }

    warningMessage.textContent =
      "Peringatan " + awayCount + " dari 2. Anda telah meninggalkan halaman ujian. " +
      "Jangan berpindah aplikasi lagi. Pelanggaran ketiga akan mengunci akses ujian pada portal ini.";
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
