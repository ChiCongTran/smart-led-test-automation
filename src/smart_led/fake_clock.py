"""A clock for tests: time moves only when the test says so."""

class FakeClock:
    """Replaces time.monotonic, so tests never have to wait."""

    def __init__(self):
        """start at 0 seconds."""
        self._time = 0.0

    def now(self):
        """Return the current fake time in seconds."""
        return self._time   

    def advance(self, seconds):
        """Move the clock forward by the given number of seconds."""
        self._time += seconds   