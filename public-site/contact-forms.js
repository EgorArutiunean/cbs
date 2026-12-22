// Public Formspree form ID. Configure the recipient in the Formspree dashboard.
window.CBS_FORM_ID = "";
let cbsSubmissionPending = false;
document.addEventListener("cancel", event => {
  if (cbsSubmissionPending) event.preventDefault();
}, true);
document.addEventListener("click", event => {
  if (!cbsSubmissionPending) return;
  const dialog = document.getElementById("dialog");
  if (dialog && (event.target === dialog || event.target.closest(".close, [data-form], [data-article]"))) {
    event.preventDefault();
    event.stopImmediatePropagation();
  }
}, true);
window.submitCbsForm = async function(form, type, language) {
  const messages = {
    en: ["Please complete required fields.", "Sending…", "Your request was sent.", "Unable to send. Please try again.", "Contact form is temporarily unavailable."],
    ru: ["Заполните обязательные поля.", "Отправка…", "Заявка отправлена.", "Не удалось отправить. Попробуйте снова.", "Форма временно недоступна."],
    zh: ["请填写必填字段。", "正在发送…", "申请已发送。", "发送失败，请重试。", "表单暂时不可用。"]
  }[language];
  const result = form.querySelector("#formResult");
  const button = form.querySelector('[type="submit"]');
  if (button.disabled || cbsSubmissionPending) return;
  const data = Object.fromEntries(new FormData(form));
  for (const field of form.querySelectorAll("input, textarea")) {
    field.value = field.value.trim();
    if (field.required && !field.value) {
      result.textContent = messages[0];
      field.focus();
      return;
    }
    data[field.name] = field.value;
  }
  if (!form.reportValidity()) return;
  if (!/^[a-zA-Z0-9]+$/.test(window.CBS_FORM_ID)) {
    result.textContent = messages[4];
    return;
  }
  cbsSubmissionPending = true;
  button.disabled = true;
  result.textContent = messages[1];
  try {
    const response = await fetch(`https://formspree.io/f/${window.CBS_FORM_ID}`, {
      method: "POST",
      headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify({ ...data, form_type: type, language })
    });
    const body = await response.json();
    if (!response.ok || body.ok === false || body.errors || body.error) throw new Error("Submission failed");
    form.reset();
    result.textContent = messages[2];
  } catch {
    result.textContent = messages[3];
  } finally {
    cbsSubmissionPending = false;
    button.disabled = false;
  }
};
