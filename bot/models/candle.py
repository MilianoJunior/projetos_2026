from dataclasses import dataclass

@dataclass
class Candle:
    timestamp: float
    open: float
    high: float
    low: float
    close: float

    @property
    def is_bullish(self):
        return self.close > self.open

    @property
    def is_bearish(self):
        return self.close < self.open

    @property
    def body_size(self):
        return abs(self.close - self.open)

    @property
    def upper_shadow(self):
        return self.high - max(self.open, self.close)

    @property
    def lower_shadow(self):
        return min(self.open, self.close) - self.low

    @property
    def total_range(self):
        return self.high - self.low
