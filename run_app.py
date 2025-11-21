import os
import sys

# Suppress Tk deprecation warning
os.environ['TK_SILENCE_DEPRECATION'] = '1'

# Run the main application
if __name__ == "__main__":
    try:
        from email_automation import main
        main()
    except Exception as e:
        print(f"Error running application: {e}")
        print("Please check that all dependencies are installed:")
        print("pip install pandas openpyxl")
        sys.exit(1)