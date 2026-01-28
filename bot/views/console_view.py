from typing import List

class ConsoleView:
    def show_candles(self, candles):
        print("--- Candle Data ---")
        for i, c in enumerate(candles):
            type_str = "Bull" if c.is_bullish else "Bear"
            print(f"[{i}] {type_str} | O:{c.open} H:{c.high} L:{c.low} C:{c.close}")
    
    def show_patterns(self, patterns: List[str]):
        print("\n--- Identified Patterns ---")
        if patterns:
            for p in patterns:
                print(f"FOUND: {p}")
        else:
            print("No patterns found.")
