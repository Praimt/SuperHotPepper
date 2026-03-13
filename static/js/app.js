const toggle = document.getElementById('themeToggle');
if (toggle) {
  toggle.addEventListener('click', () => {
    const root = document.documentElement;
    root.dataset.theme = root.dataset.theme === 'light' ? 'dark' : 'light';
  });
}

const form = document.getElementById('varietyForm');
if (form) {
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const payload = Object.fromEntries(new FormData(form).entries());
    const res = await fetch('/catalog/add', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify(payload),
    });
    if (res.ok) location.reload();
  });
}

const chart = document.getElementById('harvestChart');
if (chart) {
  fetch('/api/stats').then(r => r.json()).then((data) => {
    const ctx = chart.getContext('2d');
    const value = data.total_harvest_grams;
    ctx.fillStyle = '#294437';
    ctx.fillRect(50, 20, 80, 150);
    ctx.fillStyle = '#ff8c00';
    ctx.fillRect(50, 170 - Math.min(150, value / 2), 80, Math.min(150, value / 2));
    ctx.fillStyle = '#e8f5e9';
    ctx.fillText(`${value.toFixed(0)} г`, 55, 190);
  });
}
