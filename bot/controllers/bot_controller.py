from models.candle import Candle
from models.pattern_recognizer import PatternRecognizer
from views.console_view import ConsoleView
from typing import List

class BotController:
    def __init__(self):
        self.recognizer = PatternRecognizer()
        self.view = ConsoleView()
        self.candles: List[Candle] = []

    def load_data(self, raw_data_list):
        """
        Loads raw data (list of dicts or tuples) into Candle objects.
        Expected format: {'time': ..., 'open': ..., 'high': ..., 'low': ..., 'close': ...}
        """
        self.candles = []
        for d in raw_data_list:
            c = Candle(
                timestamp=d.get('time', 0),
                open=d['open'],
                high=d['high'],
                low=d['low'],
                close=d['close']
            )
            self.candles.append(c)

    def run_analysis(self):
        self.view.show_candles(self.candles)
        patterns = self.recognizer.identify_patterns(self.candles)
        self.view.show_patterns(patterns)
