const colors = ['#BE5A38', '#efba78', '#91bdb4', '#c39ccc', '#e28c73', '#94a4c7'];

// Each card and the details page have their own chart and list of weights.
for (const layout of document.querySelectorAll('.allocation-layout')) {
    const pie = layout.querySelector('.allocation-pie');
    const rows = [...layout.querySelectorAll('[data-weight]')];
    const positiveRows = rows.filter(row => Number(row.dataset.weight) > 0);
    const total = positiveRows.reduce((sum, row) => sum + Number(row.dataset.weight), 0);
    if (!total) continue;

    let runningWeight = 0;
    const slices = [];
    positiveRows.forEach((row, index) => {
        const color = colors[index % colors.length];
        row.style.setProperty('--slice', color);
        const start = runningWeight / total * 100;
        runningWeight += Number(row.dataset.weight);
        const end = runningWeight / total * 100;
        slices.push(`${color} ${start}% ${end}%`);
    });

    if (slices.length === 1) {
        pie.style.background = colors[0];
    } else {
        pie.style.background = `conic-gradient(${slices.join(', ')})`;
    }
    pie.hidden = false;

    if (Math.abs(total - 100) > 0.001 || rows.some(row => Number(row.dataset.weight) < 0)) {
        const note = document.createElement('small');
        note.textContent = 'Chart shows each share of the positive weights.';
        layout.after(note);
    }
}
