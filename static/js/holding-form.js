const addHolding = document.querySelector('#add-holding');
const holdingRows = document.querySelector('#holding-rows');
const emptyHolding = document.querySelector('#empty-holding-row');
const totalForms = document.querySelector('#id_holdings-TOTAL_FORMS');

addHolding.hidden = false;
addHolding.addEventListener('click', () => {
    // Django uses each row's index to read its submitted fields.
    const nextIndex = Number(totalForms.value);
    const row = emptyHolding.innerHTML.replaceAll('__prefix__', nextIndex);
    holdingRows.insertAdjacentHTML('beforeend', row);
    totalForms.value = nextIndex + 1;
    holdingRows.lastElementChild.querySelector('input').focus();
});
