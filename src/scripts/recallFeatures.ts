document.querySelectorAll<HTMLDetailsElement>(".recall-feature").forEach((card) => {
  const summary = card.querySelector<HTMLElement>("summary");
  if (!summary || typeof card.animate !== "function") return;

  let animation: Animation | undefined;
  let expanded = card.open;
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  summary.addEventListener("click", (event) => {
    event.preventDefault();
    expanded = !expanded;

    // Measure the rendered height before interrupting an earlier transition.
    const start = card.getBoundingClientRect().height;
    animation?.cancel();
    animation = undefined;

    if (reducedMotion.matches) {
      card.open = expanded;
      return;
    }

    card.open = true;
    const end = expanded
      ? card.getBoundingClientRect().height
      : summary.getBoundingClientRect().height + 2;

    const current = card.animate(
      [{ height: start + "px" }, { height: end + "px" }],
      { duration: 280, easing: "cubic-bezier(0.22, 1, 0.36, 1)", fill: "both" },
    );
    animation = current;
    current.onfinish = () => {
      if (animation !== current) return;
      card.open = expanded;
      current.cancel();
      animation = undefined;
    };
  });
});
