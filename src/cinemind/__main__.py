import logging

from cinemind.config import load_config

logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)


def main() -> None:
    config = load_config()

    logger.info("App Name: %s", config.app_name)
    logger.info("Version: %s", config.version)
    logger.info("Debug: %s", config.debug)


if __name__ == "__main__":
    main()
