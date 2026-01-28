from controllers.bot_controller import BotController

def main():
    controller = BotController()
    
    # Sample Data: Should trigger 'Engulfing Bullish' pattern
    sample_data = [
        {'time': 1, 'open': 100, 'high': 105, 'low': 95, 'close': 102}, # Noise
        {'time': 2, 'open': 102, 'high': 103, 'low': 98, 'close': 99},  # Bearish
        {'time': 3, 'open': 98,  'high': 104, 'low': 97, 'close': 103}, # Bullish Engulfing
    ]
    
    print("Test 1: Engulfing Bullish Scenario")
    controller.load_data(sample_data)
    controller.run_analysis()
    
    print("\n" + "="*30 + "\n")

    # Sample Data: Doji and maybe Hammer
    sample_data_2 = [
         {'time': 1, 'open': 50, 'high': 55, 'low': 45, 'close': 48},
         {'time': 2, 'open': 48, 'high': 48.5, 'low': 47.5, 'close': 48.1}, # Doji-ish
    ]

    print("Test 2: Doji Scenario")
    controller.load_data(sample_data_2)
    controller.run_analysis()

    print("\n" + "="*30 + "\n")
    
    # Sample Data: Morning Star
    # Bearish, Small/Doji Gap Down, Bullish Gap Up (or close high)
    sample_data_3 = [
        {'time': 1, 'open': 100, 'high': 100, 'low': 80, 'close': 85},   # Strong Bearish
        {'time': 2, 'open': 80, 'high': 82, 'low': 78, 'close': 81},     # Small body / Gap downish
        {'time': 3, 'open': 82, 'high': 95, 'low': 82, 'close': 94},     # Strong Bullish
    ]
    
    print("Test 3: Morning Star Scenario")
    controller.load_data(sample_data_3)
    controller.run_analysis()

if __name__ == "__main__":
    main()
