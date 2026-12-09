import time
import threading
from typing import Callable

class ClickerCore:
    """High-performance click simulation with optimized loop cycles."""
    
    def __init__(self, interval: float = 0.01):
        self.interval = interval
        self.running = False
        self._lock = threading.Lock()

    def start_loop(self, action_func: Callable[[], None]) -> None:
        """Executes click actions using a high-precision timed loop."""
        self.running = True
        last_time = time.perf_counter()
        
        while self.running:
            current_time = time.perf_counter()
            elapsed = current_time - last_time
            
            if elapsed >= self.interval:
                action_func()
                last_time = current_time
            else:
                # Yield CPU slightly to prevent thermal throttling
                time.sleep(max(0, self.interval - elapsed) * 0.5)

    def stop(self) -> None:
        """Graceful shutdown of the simulation thread."""
        with self._lock:
            self.running = False

if __name__ == '__main__':
    # Example usage for performance validation
    def dummy_click():
        pass

    engine = ClickerCore(interval=0.005)
    thread = threading.Thread(target=engine.start_loop, args=(dummy_click,))
    thread.daemon = True
    thread.start()