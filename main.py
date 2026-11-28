"""VOLTIX application entry point and foundation smoke check."""

from voltix.config import load_config
from voltix.logging_config import configure_logging
from voltix.storage import initialize_database


def main() -> None:
    """Initialize safe local services without connecting to external systems."""
    config = load_config()
    logger = configure_logging(config.log_path)
    connection = initialize_database(config.database_path)
    connection.close()
    logger.info("VOLTIX foundation ready mode=%s live_enabled=%s", config.mode, config.live_enabled)


if __name__ == "__main__":
    main()
