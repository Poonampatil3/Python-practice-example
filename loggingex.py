from logging import *

LOG_FORMAT = '{lineno} | {asctime} // {message}'

basicConfig(filename = 'E://PYTHON PRACTICE LEARN/logfile.log', level = DEBUG, filemode='w', style = '{',format = LOG_FORMAT)

logger = getLogger('Geek')

logger.debug("this is debug")
logger.info("this is info")
logger.warning("this is warning")
logger.error("this is error")
logger.critical("this is critical")