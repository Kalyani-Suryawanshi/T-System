import logging

logging.basicConfig(filename="newfile.log",
                    format='%(asctime)s %(levelname)s: %(message)s',
                    filemode='w')

logger = logging.getLogger()
#logger.setLevel(logging.DEBUG)

#logger = logging.getLogger(__name__)