
from gui import *


def main() -> None:
    """Initialize and run the cipher GUI application.
    
    Creates the QApplication instance, instantiates the main GUI window,
    displays it, and enters the application event loop.
    """
    # Create the QApplication instance
    app: QApplication = QApplication([])
    
    # Create and show the main GUI window
    window: MyGui = MyGui()
    window.show()
    
    # Enter the application event loop
    app.exec()


if __name__ == '__main__':
    main()
