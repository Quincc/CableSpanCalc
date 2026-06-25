const form = document.querySelector("#calcForm");
const statusText = document.querySelector("#statusText");
const runState = document.querySelector("#runState");
const metricGrid = document.querySelector("#metricGrid");
const plotImage = document.querySelector("#plotImage");
const exportButton = document.querySelector("#exportButton");
const resetButton = document.querySelector("#resetButton");

let lastCalculation = null;

const metricDefinitions = [
  ["elastic_modulus", "Elastic modulus", "MPa"],
  ["cable_cross_section", "Cable cross-section", "mm2"],
  ["max_tensile_load", "MDRN", "N"],
  ["max_permissible_elongation", "Max elongation", ""],
  ["sag", "Sag", "m"],
  ["suspended_length", "Suspended cable length", "m"],
  ["cable_weight", "Cable weight", "N/m"],
  ["ice_weight", "Ice load weight", "N/m"],
  ["wind_load", "Wind load with ice", "N/m"],
  ["ice_wall_thickness", "Ice wall thickness", "mm"],
];

function setStatus(message, state = "idle") {
  statusText.textContent = message;
  statusText.classList.toggle("error", state === "error");
  statusText.classList.toggle("success", state === "success");
}

function numberValue(formData, name) {
  return Number(formData.get(name));
}

function readPayload() {
  const formData = new FormData(form);
  return {
    weight: numberValue(formData, "weight"),
    diameter: numberValue(formData, "diameter"),
    height: numberValue(formData, "height"),
    radius_sqr: numberValue(formData, "radius_sqr"),
    step_sqr: numberValue(formData, "step_sqr"),
    r_delta: numberValue(formData, "r_delta"),
    e_izb: numberValue(formData, "e_izb"),
    e_ov: numberValue(formData, "e_ov"),
    d_scr: numberValue(formData, "d_scr"),
    h_int: numberValue(formData, "h_int"),
    h_out: numberValue(formData, "h_out"),
    h_th: numberValue(formData, "h_th"),
    e_ost: numberValue(formData, "e_ost"),
    length: numberValue(formData, "length"),
    area_wind: numberValue(formData, "area_wind"),
    area_ice: numberValue(formData, "area_ice"),
    type_area: numberValue(formData, "type_area"),
  };
}

function formatNumber(value) {
  return new Intl.NumberFormat("en-US", {
    maximumFractionDigits: Math.abs(value) >= 100 ? 2 : 5,
  }).format(value);
}

function renderMetrics(results) {
  metricGrid.replaceChildren();

  for (const [key, label, unit] of metricDefinitions) {
    const metric = document.createElement("article");
    metric.className = "metric";

    const caption = document.createElement("span");
    caption.textContent = label;

    const value = document.createElement("strong");
    value.textContent = formatNumber(results[key]);

    const unitLabel = document.createElement("small");
    unitLabel.textContent = unit || "dimensionless";

    metric.append(caption, value, unitLabel);
    metricGrid.append(metric);
  }
}

function renderCalculation(calculation) {
  lastCalculation = calculation;
  renderMetrics(calculation.results);
  plotImage.src = calculation.plot_data_url;
  runState.textContent = "Calculated";
  exportButton.disabled = false;
}

async function calculate() {
  setStatus("Calculating...");

  const response = await fetch("/api/calculate", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(readPayload()),
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || "Calculation failed");
  }

  const calculation = await response.json();
  renderCalculation(calculation);
  setStatus("Calculation complete", "success");
}

function exportJson() {
  if (!lastCalculation) {
    return;
  }

  const blob = new Blob([JSON.stringify(lastCalculation, null, 2)], {
    type: "application/json",
  });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = "cable-span-calculation.json";
  link.click();
  URL.revokeObjectURL(url);
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();

  try {
    await calculate();
  } catch (error) {
    setStatus(error.message, "error");
  }
});

resetButton.addEventListener("click", () => {
  form.reset();
  setStatus("Ready");
});

exportButton.addEventListener("click", exportJson);

calculate().catch((error) => setStatus(error.message, "error"));
