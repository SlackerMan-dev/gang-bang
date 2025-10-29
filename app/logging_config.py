from copy import deepcopy


BASE_LOGGING_CONFIG = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'default': {
            'format': '%(asctime)s | %(levelname)s | %(name)s | %(message)s'
        }
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'default',
        }
    },
    'root': {
        'handlers': ['console'],
        'level': 'INFO',
    },
}


def get_logging_config(level='INFO'):
    config = deepcopy(BASE_LOGGING_CONFIG)
    config['root']['level'] = level
    return config
