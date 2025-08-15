
document.addEventListener("DOMContentLoaded", () => {
  const loadTodayBtn = document.getElementById("loadToday");
  const todayTable = document.getElementById("todayTable")?.querySelector("tbody");
  const monthInput = document.getElementById("monthInput");
  const runPreviewBtn = document.getElementById("runPreview");
  const payrollTable = document.getElementById("payrollTable")?.querySelector("tbody");
  const loadLeavesBtn = document.getElementById("loadLeaves");
  const leavesOut = document.getElementById("leavesOut");

  if (loadTodayBtn && todayTable) {
    loadTodayBtn.onclick = async () => {
      const today = document.getElementById("todayInput").value || new Date().toISOString().slice(0,10);
      const res = await fetch(`/admin/today?date=${encodeURIComponent(today)}`);
      const out = await res.json();
      todayTable.innerHTML = "";
      out.rows.forEach(r => {
        const tr = document.createElement("tr");
        tr.innerHTML = `<td>${r.employee_id}</td><td>${r.date}</td><td>${r.clock_in || "-"}</td><td>${r.clock_out || "-"}</td>`;
        todayTable.appendChild(tr);
      });
    };
  }

  if (runPreviewBtn && payrollTable) {
    runPreviewBtn.onclick = async () => {
      const m = monthInput.value || new Date().toISOString().slice(0,7);
      const res = await fetch(`/api/payroll/preview?month=${encodeURIComponent(m)}`);
      const out = await res.json();
      payrollTable.innerHTML = "";
      (out.results || []).forEach(r => {
        const tr = document.createElement("tr");
        tr.innerHTML = `<td>${r.employee_id}</td><td>${r.worked_days}</td><td>${r.overtime_hours?.toFixed(2) || 0}</td><td>${r.undertime_hours?.toFixed(2) || 0}</td><td>${r.adjustment_total?.toFixed(2) || 0}</td>`;
        payrollTable.appendChild(tr);
      });
    };
  }

  if (loadLeavesBtn && leavesOut) {
    loadLeavesBtn.onclick = async () => {
      const res = await fetch("/admin/leaves");
      const out = await res.json();
      leavesOut.textContent = JSON.stringify(out.rows, null, 2);
    };
  }
});
