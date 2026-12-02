document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('wordle-form');
    if (!form) return;

    const guessInput = document.getElementById('wordle-guess');
    const keys = document.querySelectorAll('.key');
    let currentGuess = "";

    // Find the first empty row in the board
    const rows = document.querySelectorAll('.wordle-row');
    let currentRowIndex = -1;
    
    for (let i = 0; i < rows.length; i++) {
        const cells = rows[i].children;
        let isEmpty = true;
        for (let j = 0; j < cells.length; j++) {
            if (cells[j].textContent.trim() !== "") {
                isEmpty = false;
                break;
            }
        }
        if (isEmpty) {
            currentRowIndex = i;
            break;
        }
    }

    if (currentRowIndex === -1) return; // All rows filled or game over

    const currentRow = rows[currentRowIndex];
    const cells = currentRow.children;

    function updateBoard() {
        for (let i = 0; i < 5; i++) {
            cells[i].textContent = currentGuess[i] || "";
            if (currentGuess[i]) {
                cells[i].classList.add('pop');
            } else {
                cells[i].classList.remove('pop');
            }
        }
    }

    function addLetter(letter) {
        if (currentGuess.length < 5) {
            currentGuess += letter.toLowerCase();
            updateBoard();
        }
    }

    function removeLetter() {
        if (currentGuess.length > 0) {
            currentGuess = currentGuess.slice(0, -1);
            updateBoard();
        }
    }

    function submitGuess() {
        if (currentGuess.length === 5) {
            guessInput.value = currentGuess;
            form.submit();
        }
    }

    // Physical keyboard
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') {
            submitGuess();
        } else if (e.key === 'Backspace') {
            removeLetter();
        } else if (/^[a-zA-Z]$/.test(e.key)) {
            addLetter(e.key);
        }
    });

    // Screen keyboard
    keys.forEach(key => {
        key.addEventListener('click', () => {
            const letter = key.dataset.key;
            if (letter === 'ENTER') {
                submitGuess();
            } else if (letter === 'BACKSPACE') {
                removeLetter();
            } else {
                addLetter(letter);
            }
        });
    });
});
