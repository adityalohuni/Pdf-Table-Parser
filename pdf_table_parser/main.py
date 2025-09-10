import sys
from pdf_table_parser.cli import cli_main
from pdf_table_parser.gui.ui import Ui_PDFTableParserApp
#from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine
from PySide6.QtCore import QUrl
from PySide6.QtGui import QMainWindow, QGuiApplication

def main():
    """
    Main function to run the PDF Table Parser application.
    It checks if command-line arguments are provided. If so, it runs the CLI version.
    Otherwise, it runs the GUI version.
    """
    if len(sys.argv) > 1:
        cli_main()
    else:
        # Run the graphical user interface
        app = QGuiApplication(sys.argv)
        widget = Ui_PDFTableParserApp()
        appWindow = QMainWindow()
        widget.setupUi(appWindow)
        appWindow.show()
        sys.exit(app.exec_())

if __name__ == "__main__":
    main()
