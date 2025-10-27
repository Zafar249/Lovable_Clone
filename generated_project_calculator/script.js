// Calculator script
// Scope variables
const displayEl = document.getElementById('display');
let currentExpression = '';
const MAX_LENGTH = 30; // safeguard against overly long input

/**
 * Updates the calculator display with the current expression or result.
 */
function updateDisplay() {
    displayEl.textContent = currentExpression || '0';
}

/**
 * Appends a character (digit, operator, or decimal point) to the expression.
 * Ensures the expression does not exceed MAX_LENGTH.
 * @param {string} char - Character to append.
 */
function appendCharacter(char) {
    if (currentExpression.length >= MAX_LENGTH) {
        return; // ignore input beyond max length
    }
    currentExpression += char;
    updateDisplay();
}

/**
 * Clears the entire expression.
 */
function clearAll() {
    currentExpression = '';
    updateDisplay();
}

/**
 * Removes the last character from the expression.
 */
function backspace() {
    currentExpression = currentExpression.slice(0, -1);
    updateDisplay();
}

/**
 * Safely evaluates the current arithmetic expression.
 * Supports +, -, *, / and decimal points.
 * Returns a string result or an error message.
 */
function evaluateExpression() {
    if (!currentExpression) {
        return '';
    }
    // Replace any visual operator symbols with JavaScript equivalents
    let sanitized = currentExpression.replace(/×/g, '*').replace(/÷/g, '/');
    // Prevent division by zero early
    if (/\/0(?!\d)/.test(sanitized)) {
        return 'Cannot divide by zero';
    }
    try {
        // Use Function constructor for safe evaluation (no external variables)
        const result = Function('return ' + sanitized)();
        // Handle undefined or NaN results
        if (result === undefined || Number.isNaN(result)) {
            return 'Error';
        }
        // Limit result length to avoid overflow in display
        const resultStr = String(result);
        return resultStr.length > MAX_LENGTH ? resultStr.slice(0, MAX_LENGTH) : resultStr;
    } catch (e) {
        return 'Error';
    }
}

/**
 * Handles button click events inside the .buttons container.
 * Delegates to appropriate utility functions based on data-action.
 * @param {Event} event
 */
function handleButtonClick(event) {
    const target = event.target;
    if (!target.matches('button')) return;
    const action = target.dataset.action;
    const value = target.dataset.value;

    switch (action) {
        case 'digit':
        case 'operator':
        case 'decimal':
            appendCharacter(value);
            break;
        case 'clear':
            clearAll();
            break;
        case 'backspace':
            backspace();
            break;
        case 'equals':
            const evalResult = evaluateExpression();
            currentExpression = evalResult;
            updateDisplay();
            break;
        default:
            // No action needed
            break;
    }
}

/**
 * Handles keyboard input for calculator functionality.
 * Maps keys to the same actions as button clicks.
 * @param {KeyboardEvent} event
 */
function handleKeyboard(event) {
    const key = event.key;
    // Digits and decimal point
    if (/^[0-9]$/.test(key)) {
        appendCharacter(key);
        event.preventDefault();
        return;
    }
    if (key === '.' ) {
        appendCharacter('.');
        event.preventDefault();
        return;
    }
    // Operators
    if (['+', '-', '*', '/'].includes(key)) {
        appendCharacter(key);
        event.preventDefault();
        return;
    }
    // Enter / = for evaluation
    if (key === 'Enter' || key === '=') {
        const evalResult = evaluateExpression();
        currentExpression = evalResult;
        updateDisplay();
        event.preventDefault();
        return;
    }
    // Backspace
    if (key === 'Backspace') {
        backspace();
        event.preventDefault();
        return;
    }
    // Escape to clear
    if (key === 'Escape') {
        clearAll();
        event.preventDefault();
        return;
    }
}

/**
 * Initializes calculator event listeners and sets initial state.
 */
function initCalculator() {
    const buttonsContainer = document.querySelector('.buttons');
    if (buttonsContainer) {
        buttonsContainer.addEventListener('click', handleButtonClick);
    }
    document.addEventListener('keydown', handleKeyboard);
    clearAll();
}

// Export for external invocation after DOM load
window.initCalculator = initCalculator;

// Automatically initialize when DOM is ready
document.addEventListener('DOMContentLoaded', initCalculator);
