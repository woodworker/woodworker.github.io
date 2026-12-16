// Synchron im <head> laden, sonst blitzt nachts kurz der Tag auf.
const root = document.documentElement;
let saved = null;
try { saved = localStorage.getItem("theme"); } catch {}
root.dataset.theme = saved ?? (matchMedia("(prefers-color-scheme: dark)").matches ? "nacht" : "tag");

document.addEventListener("DOMContentLoaded", () => {
  const button = document.querySelector(".daylight");
  const label = () => {
    button.ariaLabel = button.title = root.dataset.theme === "nacht" ? "Switch to day" : "Switch to night";
  };
  button.hidden = false;
  label();
  button.addEventListener("click", () => {
    root.dataset.theme = root.dataset.theme === "nacht" ? "tag" : "nacht";
    try { localStorage.setItem("theme", root.dataset.theme); } catch {}
    label();
  });
});
