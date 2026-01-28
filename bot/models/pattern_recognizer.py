from typing import List, Optional
from .candle import Candle

class PatternRecognizer:
    def __init__(self):
        pass

    def identify_patterns(self, candles: List[Candle]) -> List[str]:
        """
        Identifies patterns present at the end of the candle list.
        Returns a list of pattern names found.
        """
        if not candles:
            return []

        found_patterns = []
        
        # We need at least the current candle
        current = candles[-1]
        
        # Single Candle Patterns
        if self._is_doji(current):
            found_patterns.append("Doji")
        
        if self._is_hammer(current):
            found_patterns.append("Hammer")
        
        if self._is_inverted_hammer(current):
            found_patterns.append("Inverted Hammer")
            
        if self._is_spinning_top(current):
            found_patterns.append("Spinning Top")
        
        # Two Candle Patterns
        if len(candles) >= 2:
            prev = candles[-2]
            
            if self._is_engulfing_bullish(prev, current):
                found_patterns.append("Engulfing Bullish")
            elif self._is_engulfing_bearish(prev, current):
                found_patterns.append("Engulfing Bearish")
                
            if self._is_harami_bullish(prev, current):
                found_patterns.append("Harami Bullish")
            elif self._is_harami_bearish(prev, current):
                found_patterns.append("Harami Bearish")
                
            if self._is_piercing_line(prev, current):
                found_patterns.append("Piercing Line")
                
            if self._is_dark_cloud_cover(prev, current):
                found_patterns.append("Dark Cloud Cover")

        # Three Candle Patterns
        if len(candles) >= 3:
            prev_2 = candles[-3]
            prev = candles[-2]
            
            if self._is_morning_star(prev_2, prev, current):
                found_patterns.append("Morning Star")
            
            if self._is_evening_star(prev_2, prev, current):
                found_patterns.append("Evening Star")
                
            if self._is_three_white_soldiers(prev_2, prev, current):
                found_patterns.append("Three White Soldiers")
                
            if self._is_three_black_crows(prev_2, prev, current):
                found_patterns.append("Three Black Crows")

        return found_patterns

    # --- Helper Methods for specific logic ---

    def _is_doji(self, candle: Candle) -> bool:
        # Body is very small relative to range
        return candle.body_size <= (candle.total_range * 0.1)

    def _is_spinning_top(self, candle: Candle) -> bool:
        # Body is small, shadows are present
        small_body = candle.body_size <= (candle.total_range * 0.3)
        has_upper = candle.upper_shadow > candle.body_size
        has_lower = candle.lower_shadow > candle.body_size
        return small_body and has_upper and has_lower

    def _is_hammer(self, candle: Candle) -> bool:
        # Small body at top, long lower shadow, little/no upper shadow
        # Usually requires a downtrend context, but strictly structural here
        small_body = candle.body_size <= (candle.total_range * 0.3)
        long_lower = candle.lower_shadow >= (candle.body_size * 2)
        small_upper = candle.upper_shadow <= (candle.body_size * 0.5)
        return small_body and long_lower and small_upper

    def _is_inverted_hammer(self, candle: Candle) -> bool:
        # Small body at bottom, long upper shadow, little/no lower shadow
        small_body = candle.body_size <= (candle.total_range * 0.3)
        long_upper = candle.upper_shadow >= (candle.body_size * 2)
        small_lower = candle.lower_shadow <= (candle.body_size * 0.5)
        return small_body and long_upper and small_lower

    def _is_engulfing_bullish(self, prev: Candle, curr: Candle) -> bool:
        # Previous bearish, current bullish and engulfs previous body
        if not (prev.is_bearish and curr.is_bullish):
            return False
        return curr.open <= prev.close and curr.close >= prev.open

    def _is_engulfing_bearish(self, prev: Candle, curr: Candle) -> bool:
        # Previous bullish, current bearish and engulfs previous body
        if not (prev.is_bullish and curr.is_bearish):
            return False
        return curr.open >= prev.close and curr.close <= prev.open

    def _is_harami_bullish(self, prev: Candle, curr: Candle) -> bool:
        # Previous bearish (long), current bullish (small) inside previous body
        if not (prev.is_bearish and curr.is_bullish):
            return False
        is_inside = curr.open > prev.close and curr.close < prev.open
        return is_inside

    def _is_harami_bearish(self, prev: Candle, curr: Candle) -> bool:
        # Previous bullish (long), current bearish (small) inside previous body
        if not (prev.is_bullish and curr.is_bearish):
            return False
        is_inside = curr.open < prev.close and curr.close > prev.open
        return is_inside

    def _is_piercing_line(self, prev: Candle, curr: Candle) -> bool:
        # Previous bearish, current bullish. 
        # Open below prev low (or close), close above midpoint of prev body
        if not (prev.is_bearish and curr.is_bullish):
            return False
        midpoint = prev.close + (prev.body_size / 2)
        # Often defined as opening below the low, but sometimes just creating a gap down
        gapped_down = curr.open < prev.close 
        closed_above_midpoint = curr.close > midpoint
        return gapped_down and closed_above_midpoint

    def _is_dark_cloud_cover(self, prev: Candle, curr: Candle) -> bool:
        # Previous bullish, current bearish.
        # Open above prev high (or close), close below midpoint of prev body
        if not (prev.is_bullish and curr.is_bearish):
            return False
        midpoint = prev.open + (prev.body_size / 2)
        gapped_up = curr.open > prev.close
        closed_below_midpoint = curr.close < midpoint
        return gapped_up and closed_below_midpoint

    def _is_morning_star(self, c1: Candle, c2: Candle, c3: Candle) -> bool:
        # Bearish, Small Body (gap down), Bullish (closes well into c1 body)
        if not (c1.is_bearish and c3.is_bullish):
            return False
        
        # c2 is the star (small body)
        is_star = c2.body_size <= (c2.total_range * 0.4)
        
        # Gap logic (simplified)
        gap_down_1 = c2.high < c1.low or (max(c2.open, c2.close) < c1.close) # Strict or loose gap
        
        # c3 closes inside c1 body (above midpoint usually)
        c1_midpoint = c1.close + (c1.body_size / 2)
        closes_high_enough = c3.close > c1_midpoint
        
        return is_star and closes_high_enough # Gap check can be strict or loose, often omitted in forex

    def _is_evening_star(self, c1: Candle, c2: Candle, c3: Candle) -> bool:
        # Bullish, Small Body (gap up), Bearish (closes well into c1 body)
        if not (c1.is_bullish and c3.is_bearish):
            return False
            
        is_star = c2.body_size <= (c2.total_range * 0.4)
        
        c1_midpoint = c1.open + (c1.body_size / 2)
        closes_low_enough = c3.close < c1_midpoint
        
        return is_star and closes_low_enough

    def _is_three_white_soldiers(self, c1: Candle, c2: Candle, c3: Candle) -> bool:
        # Three bullish candles, closing higher each time
        return (c1.is_bullish and c2.is_bullish and c3.is_bullish and
                c2.close > c1.close and c3.close > c2.close)

    def _is_three_black_crows(self, c1: Candle, c2: Candle, c3: Candle) -> bool:
        # Three bearish candles, closing lower each time
        return (c1.is_bearish and c2.is_bearish and c3.is_bearish and
                c2.close < c1.close and c3.close < c2.close)
