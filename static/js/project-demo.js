// SPDX-License-Identifier: Apache-2.0 OR MIT
const projectName = document.getElementById("project");
const layout = document.getElementById("layout");
const previewName = document.getElementById("project-preview-name");
const previewGrid = document.getElementById("project-preview-grid");

function updatePreview() {
  previewName.textContent = projectName.value.trim() || projectName.placeholder;
  previewGrid.dataset.columns = layout.value;
}

projectName.addEventListener("input", updatePreview);
layout.addEventListener("change", updatePreview);
updatePreview();
document.getElementById("project-demo").hidden = false;
