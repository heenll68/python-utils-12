# python-utils-12

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A lightweight, high-performance automation utility designed for precise mouse input simulation in Python. This tool provides a robust framework for automating repetitive clicking tasks with sub-millisecond accuracy and customizable timing patterns.

### Key Features
*   **Smart Interval Jitter:** Implements randomized micro-delays between clicks to simulate human-like behavior and bypass basic macro detection algorithms.
*   **Global Hotkey Binding:** Features responsive event listeners to start, stop, or terminate the clicking process instantly, even when the application is out of focus.
*   **Precision CPM Control:** Leverages high-resolution system timers to maintain consistent Clicks Per Minute (CPM) during heavy multitasking.
*   **Configurable Input Modes:** Native support for single-click, double-click, and sustained-hold simulations for all primary mouse buttons.

### Installation

Clone the repository and install the necessary low-level input libraries:

```bash
git clone https://github.com/Developer/python-utils-12.git
cd python-utils-12
pip install pynput
```

### Usage

The following example demonstrates how to initialize the clicker with a custom frequency and a designated toggle key.

```python
from utils.clicker import CoreClicker

# Initialize with 0.01s interval and 'F6' as the toggle key
clicker = CoreClicker(delay=0.01, button='left', toggle_key='f6')

# Start the background listener
clicker.begin_session()
```

Once the script is running, press **F6** to start clicking at the current cursor position, and press it again to pause the execution.

### License

This project is licensed under the MIT License. Feel free to use, modify, and distribute it as needed.