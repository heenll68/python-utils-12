# python-utils-12: Advanced Python Autoclicker

`python-utils-12` is a lightweight, high-performance automation tool designed to simulate precise mouse clicks for repetitive tasks. It leverages low-level input hooks to ensure reliable performance across both desktop applications and web interfaces.

### Features

*   **Configurable Intervals:** Set precise click delays in milliseconds to mimic human behavior or maximize speed.
*   **Dynamic Targeting:** Utilize real-time cursor tracking to automate actions at specific screen coordinates.
*   **Safety Trigger:** Includes an instant-stop "kill switch" (F9) to terminate execution immediately in emergency scenarios.
*   **Multi-Button Support:** Toggle between left, right, and middle mouse click emulation via simple configuration.

### Installation

Ensure you have Python 3.8+ installed. Clone the repository and install the required dependencies:

```bash
git clone https://github.com/Developer/python-utils-12.git
cd python-utils-12
pip install -r requirements.txt
```

### Usage

To start the autoclicker with default settings, execute the primary script from your terminal:

```bash
python main.py --interval 0.5 --button left
```

You can customize the execution behavior using command-line arguments:

```python
# Example: Infinite clicking at 100ms intervals
from utils import AutoClicker

bot = AutoClicker(interval=0.1, button='left')
bot.start()
```

Press **F9** at any time during execution to stop the automation safely.

### License

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Distributed under the MIT License. See `LICENSE` for more information.