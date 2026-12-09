const API_URL = "REPLACE_WITH_YOUR_FUNCTION_URL";
 
async function loadVisitorCount() {
  const el = document.getElementById("visitor-count");
  try {
    const res = await fetch(API_URL, { method: "POST" });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    el.textContent = data.count;
  } catch (err) {
    console.error("Counter error:", err);
    el.textContent = "Unavailable";
  }
}
 
window.addEventListener("DOMContentLoaded", loadVisitorCount);
