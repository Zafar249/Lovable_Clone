# SimpleCalculatorApp

![License](https://img.shields.io/badge/license-MIT-blue.svg) ![Status](https://img.shields.io/badge/status-stable-brightgreen.svg)

## Description
A lightweight, responsive web calculator built with plain **HTML**, **CSS**, and **JavaScript**. It supports basic arithmetic, clear/backspace functionality, keyboard shortcuts, and graceful error handling – all without any build steps or external dependencies.

## Tech Stack
- **HTML5** – structure and accessibility
- **CSS3** – styling and responsive layout
- **JavaScript (ES6)** – interactive logic and evaluation

## Features
- **Intuitive UI** – buttons for digits, operators, decimal point, clear, backspace, and equals.
- **Basic Operations** – addition, subtraction, multiplication, division.
- **Clear & Backspace** – `C` (or `Esc`) clears the whole expression, `⌫` (or `Backspace`) deletes the last character.
- **Responsive Design** – works on desktop, tablet, and mobile browsers.
- **Keyboard Support** – type numbers, `+ - * /`, `Enter` for `=`, `Esc` to clear, `Backspace` to delete.
- **Error Handling** – division‑by‑zero and malformed expressions show user‑friendly messages.
- **No Build Step** – just open `index.html` in a modern browser.

## Installation / Setup
1. **Clone the repository**
   ```bash
   git clone https://github.com/your‑username/simple‑calculator‑app.git
   cd simple‑calculator‑app
   ```
2. **Open the app**
   Open `index.html` in any modern browser (Chrome, Firefox, Edge, Safari, etc.). No additional tooling is required.

## Usage
### UI Layout
- **Display** – shows the current expression or result.
- **Buttons** – arranged in a grid:
  - Digits `0‑9`
  - Decimal point `.`
  - Operators `+ – * /`
  - `C` (clear), `⌫` (backspace), `=` (evaluate)

### Keyboard Shortcuts
| Key | Action |
|-----|--------|
| `0‑9` | Append digit |
| `.` | Decimal point |
| `+ - * /` | Append operator |
| `Enter` or `=` | Evaluate expression |
| `Esc` | Clear all |
| `Backspace` | Delete last character |

## Development
- **HTML** – edit `index.html` to modify the markup or add new UI elements.
- **CSS** – edit `style.css` for visual tweaks, theming, or responsive adjustments.
- **JavaScript** – edit `script.js` for logic changes. The main entry point is the **`initCalculator`** function, which sets up event listeners and initializes the display.

### Exposed Function
```js
function initCalculator()
```
The function is attached to `window` for potential external calls and is automatically invoked when the DOM content is loaded.

## Contributing
1. Fork the repository.
2. Create a feature branch (`git checkout -b feature/awesome‑feature`).
3. Commit your changes with clear messages.
4. Push to your fork and open a Pull Request.
5. Ensure the app still works by opening `index.html` in a browser.

## License
This project is licensed under the **MIT License** – see the `LICENSE` file for details.

## Acknowledgements
- Inspired by classic desktop calculators.
- Thanks to MDN Web Docs for JavaScript evaluation best practices.
- Badge images provided by [shields.io](https://shields.io/).
