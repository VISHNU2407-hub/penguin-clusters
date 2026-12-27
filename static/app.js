const COLUMNS = [
  "bill_length_mm",
  "bill_depth_mm",
  "flipper_length_mm",
  "body_mass_g",
];

const SAMPLE = {
  bill_length_mm: 46.1,
  bill_depth_mm: 13.2,
  flipper_length_mm: 211,
  body_mass_g: 4500,
};

document.getElementById("sample-btn").addEventListener("click", () => {
  COLUMNS.forEach((col) => (document.getElementById(col).value = SAMPLE[col]));
});

const resultBox = document.getElementById("result");
const errorBox = document.getElementById("error");

document.getElementById("predict-form").addEventListener("submit", async (e) => {
  e.preventDefault();
  errorBox.classList.add("hidden");
  resultBox.classList.add("hidden");

  const payload = {};
  for (const col of COLUMNS) {
    const v = parseFloat(document.getElementById(col).value);
    if (Number.isNaN(v)) {
      errorBox.textContent = `Please enter a valid number for ${col}.`;
      errorBox.classList.remove("hidden");
      return;
    }
    payload[col] = v;
  }

  try {
    const res = await fetch("/api/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || `Request failed (${res.status})`);
    document.getElementById("pred-value").textContent = `Cluster ${data.cluster} — ${data.label}`;
    resultBox.classList.remove("hidden");
  } catch (err) {
    errorBox.textContent = err.message;
    errorBox.classList.remove("hidden");
  }
});
