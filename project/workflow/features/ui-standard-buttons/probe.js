// The probe of ui-standard-buttons. Use the whole arrow function below as the function of ONE browser_evaluate call.
// It reads the page as it is drawn now and returns what breaks the standard:
//   corners: controls whose largest corner is over 4 px (the avatar is skipped: it stays round)
//   shadows: controls and floating pieces that cast a shadow (a control holding the focus is skipped)
//   buttons: every standard button on the page with its variant, size, width, height, corner and border
() => {
  const CONTROL = 'button,[role="button"],a[data-slot="button"],input,textarea,select,[role="tab"],[role="menuitem"],[role="option"],[role="checkbox"],[role="switch"],[role="menu"],[role="listbox"],[role="dialog"],[role="alertdialog"],[role="tooltip"],[data-slot="composer-box"]';
  const label = (el) => `${el.tagName.toLowerCase()}[${el.getAttribute("data-slot") ?? ""}] "${(el.getAttribute("aria-label") ?? el.textContent ?? "").trim().slice(0, 40)}"`;
  const corner = (s) => Math.max(...["borderTopLeftRadius", "borderTopRightRadius", "borderBottomLeftRadius", "borderBottomRightRadius"].map((k) => parseFloat(s[k]) || 0));
  const corners = [], shadows = [], buttons = [];
  for (const el of document.querySelectorAll("body *")) {
    const r = el.getBoundingClientRect();
    if (!r.width || !r.height || el.closest('[data-slot*="avatar"]')) continue;
    const s = getComputedStyle(el);
    const control = el.matches(CONTROL);
    const floats = (s.position === "fixed" || s.position === "absolute") && el.hasAttribute("data-slot");
    if (control && corner(s) > 4) corners.push(`${label(el)} ${corner(s)}px`);
    if ((control || floats) && s.boxShadow !== "none" && !el.matches(":focus")) shadows.push(`${label(el)} ${s.boxShadow}`);
    if (el.getAttribute("data-slot") === "button")
      buttons.push({ name: label(el), variant: el.getAttribute("data-variant"), size: el.getAttribute("data-size"), width: Math.round(r.width), height: Math.round(r.height), corner: corner(s), border: s.borderTopWidth });
  }
  return { corners, shadows, buttons };
}
