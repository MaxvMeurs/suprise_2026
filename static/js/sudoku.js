document.addEventListener('DOMContentLoaded', () => {
    const inputs = document.querySelectorAll('.sudoku-cell');

    inputs.forEach(input => {
        input.addEventListener('keydown', (e) => {
            const index = parseInt(input.name.split('_')[1]);
            let nextIndex;

            switch(e.key) {
                case 'ArrowRight':
                    nextIndex = index + 1;
                    break;
                case 'ArrowLeft':
                    nextIndex = index - 1;
                    break;
                case 'ArrowDown':
                    nextIndex = index + 9;
                    break;
                case 'ArrowUp':
                    nextIndex = index - 9;
                    break;
                case 'Backspace':
                case 'Delete':
                    return;
                case 'Tab':
                    return;
                default:
                    if (!/^[1-9]$/.test(e.key)) {
                        e.preventDefault();
                    } else {
                        // Allow typing a new number over an old one if not fixed
                        if (!input.readOnly) {
                            input.value = '';
                        }
                    }
                    return;
            }

            if (nextIndex !== undefined && nextIndex >= 0 && nextIndex < 81) {
                e.preventDefault();
                const nextInput = document.querySelector(`input[name="cell_${nextIndex}"]`);
                if (nextInput) nextInput.focus();
            }
        });

        input.addEventListener('input', () => {
            validateSudoku();
        });
    });

    function validateSudoku() {
        // Reset colors
        inputs.forEach(input => input.classList.remove('duplicate'));

        const grid = Array.from(inputs).map(input => ({
            value: input.value.trim(),
            row: parseInt(input.dataset.row),
            col: parseInt(input.dataset.col),
            block: Math.floor((parseInt(input.dataset.row) - 1) / 3) * 3 + Math.floor((parseInt(input.dataset.col) - 1) / 3),
            input: input
        }));

        grid.forEach((cell, i) => {
            if (!cell.value || cell.value === '0') return;

            grid.forEach((other, j) => {
                if (i === j) return;
                if (cell.value === other.value) {
                    if (cell.row === other.row || cell.col === other.col || cell.block === other.block) {
                        cell.input.classList.add('duplicate');
                        other.input.classList.add('duplicate');
                    }
                }
            });
        });
    }

    validateSudoku();
});
