// Click an image of the manual to see it full screen: wheel to zoom, drag to pan, click or Escape to close.
document.addEventListener("DOMContentLoaded", () => {
  const overlay = document.createElement("div");
  overlay.className = "image-zoom";
  overlay.title = "Wheel: zoom. Drag: move. Click or Escape: close.";
  const img = document.createElement("img");
  overlay.appendChild(img);
  document.body.appendChild(overlay);

  let scale = 1, x = 0, y = 0, drag = null, moved = false;
  const apply = () => { img.style.transform = `translate(${x}px, ${y}px) scale(${scale})`; };
  const close = () => { overlay.classList.remove("open"); };

  document.querySelectorAll("article img").forEach((source) => {
    if (source.classList.contains("hero")) return;
    source.classList.add("zoomable");
    source.addEventListener("click", (event) => {
      event.preventDefault();
      img.src = source.currentSrc || source.src;
      img.alt = source.alt;
      scale = 1; x = 0; y = 0; apply();
      overlay.classList.add("open");
    });
  });

  overlay.addEventListener("wheel", (event) => {
    event.preventDefault();
    const factor = event.deltaY < 0 ? 1.2 : 1 / 1.2;
    const newScale = Math.min(Math.max(scale * factor, 0.5), 20);
    // Zoom around the mouse: the point under the cursor stays in place.
    const rect = overlay.getBoundingClientRect();
    const mx = event.clientX - rect.left - rect.width / 2;
    const my = event.clientY - rect.top - rect.height / 2;
    x = mx - (mx - x) * (newScale / scale);
    y = my - (my - y) * (newScale / scale);
    scale = newScale;
    apply();
  }, { passive: false });

  overlay.addEventListener("mousedown", (event) => {
    event.preventDefault();
    drag = { x: event.clientX - x, y: event.clientY - y };
    moved = false;
  });
  window.addEventListener("mousemove", (event) => {
    if (!drag) return;
    x = event.clientX - drag.x;
    y = event.clientY - drag.y;
    moved = true;
    apply();
  });
  window.addEventListener("mouseup", () => {
    if (drag && !moved) close();
    drag = null;
  });
  document.addEventListener("keydown", (event) => { if (event.key === "Escape") close(); });
});
