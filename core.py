import time
import threading
from typing import Callable

class ClickProcessor:
    """Optimized click engine using low-latency timing loops."""
    
    def __init__(self, interval_ms: int = 10):
        self.interval = interval_ms / 1000.0
        self._running = False
        self._thread = None

    def _run_loop(self, action: Callable):
        """High-precision timing loop with drift compensation."""
        next_time = time.perf_counter()
        while self._running:
            action()
            next_time += self.interval
            sleep_duration = next_time - time.perf_counter()
            if sleep_duration > 0:
                time.sleep(sleep_duration)

    def start(self, action: Callable):
        """Initializes the execution thread."""
        if not self._running:
            self._running = True
            self._thread = threading.Thread(target=self._run_loop, args=(action,), daemon=True)
            self._thread.start()

    def stop(self):
        """Gracefully halts execution."""
        self._running = False
        if self._thread:
            self._thread.join()

if __name__ == '__main__':
    processor = ClickProcessor(interval_ms=50)
    processor.start(lambda: print("click"))
    time.sleep(1)
    processor.stop()