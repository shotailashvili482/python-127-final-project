const chart = document.querySelector('#allocation-chart');
const rows = [...document.querySelectorAll('.holding-list [data-weight]')];
const positiveRows = rows.filter(row => Number(row.dataset.weight) > 0);
const colors = ['#126054', '#416bc4', '#a86424', '#7e5baf', '#3d8095', '#a84e68'];
const totalWeight = positiveRows.reduce((total, row) => total + Number(row.dataset.weight), 0);

if (totalWeight > 0) {
    let runningWeight = 0;
    const slices = [];

    positiveRows.forEach((row, index) => {
        const color = colors[index % colors.length];
        const start = runningWeight / totalWeight * 100;
        runningWeight += Number(row.dataset.weight);
        const end = runningWeight / totalWeight * 100;
        slices.push(`${color} ${start}% ${end}%`);
        row.querySelector('.ticker-icon').style.borderColor = color;
    });

    chart.querySelector('.allocation-pie').style.background = `conic-gradient(${slices.join(', ')})`;
    chart.hidden = false;
}
