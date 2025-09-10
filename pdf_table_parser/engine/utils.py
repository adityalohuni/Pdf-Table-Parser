import os
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

def validate_pdf(pdf_path: str) -> bool:
    """
    Checks if the provided file exists and has a PDF extension.
    """
    if os.path.exists(pdf_path) and pdf_path.lower().endswith(".pdf"):
        return True
    return False


def log_operation(message: str, level: str = "INFO"):
    """
    Logs an operation using the logging module.
    """
    if level.upper() == "ERROR":
        logging.error(message)
    elif level.upper() == "DEBUG":
        logging.debug(message)
    elif level.upper() == "WARNING":
        logging.warning(message)
    else:
        logging.info(message)
