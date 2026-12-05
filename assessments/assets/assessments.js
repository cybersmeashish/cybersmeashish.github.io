"use strict";
(() => {
  const timing = document.querySelector("#timing");
  const request = document.querySelector("#assessment-request");
  if (!timing || !request) return;
  const base = request.href;
  const update = () => {
    const url = new URL(base);
    url.searchParams.set("timing", timing.value);
    request.href = url.toString();
  };
  timing.addEventListener("change", update);
  update();
})();
