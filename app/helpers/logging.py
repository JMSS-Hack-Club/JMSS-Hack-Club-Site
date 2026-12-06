

import logging
import logging.config
from pathlib import Path

_LOG_PATH = Path(__file__).resolve().parent.parent.parent / "data/logs"
_LOG_FMT = (
    "%(asctime)s | %(levelname)-8s | %(name)s | %(funcName)-15s:%(lineno)d | %(message)s"
)
_DATE_FMT = "%Y-%m-%d %H:%M:%S"


def _rotating_handler(name: str) -> dict:
    return {
        "class": "logging.handlers.RotatingFileHandler",
        "level": "DEBUG",
        "formatter": "standard",
        "filename": str(_LOG_PATH / f"{name}.log"),
        "mode": "a",
        "maxBytes": 2000000,  # 2 MiB
        "backupCount": 5,
        "encoding": "utf-8",
    }


def initialise_logging():
    _LOG_PATH.mkdir(parents=True, exist_ok=True)
    print("Activating Loggers")


    logging.config.dictConfig(
        {
            "version": 1,
            "disable_existing_loggers": False,
            "formatters": {
                "default": {
                    "format": "[%(asctime)s] %(levelname)s in %(module)s: %(message)s",
                },
                "standard": {"format": _LOG_FMT, "datefmt": _DATE_FMT},
            },
            "handlers": {
                "wsgi":
                    {
                        "class": "logging.handlers.RotatingFileHandler",
                        "level": "DEBUG",
                        "formatter": "standard",
                        "filename": str(_LOG_PATH / "wsgi.log"),
                        "mode": "a",
                        "maxBytes": 8000000,  # 2 MiB
                        "backupCount": 5,
                        "encoding": "utf-8",
                        "delay":True,
                    },
                # {
                #     "class": "logging.StreamHandler",
                #     "stream": "ext://flask.logging.wsgi_errors_stream",
                #     "formatter": "default",
                # },
                "app_file" : {
                                "class": "logging.handlers.RotatingFileHandler",
                                "level": "DEBUG",
                                "formatter": "standard",
                                "filename": str(_LOG_PATH / "app.log"),
                                "mode": "a",
                                "maxBytes": 8000000,  # 2 MiB
                                "backupCount": 5,
                                "encoding": "utf-8",
                                "delay":True,
                            },
            },
            "loggers": {
                "app": {
                    "level": "DEBUG",
                    "handlers": ["app_file"],
                    "propagate": False,
                }
            },
            "root": {"level": "INFO", "handlers": ["wsgi"]},
        }
    )
