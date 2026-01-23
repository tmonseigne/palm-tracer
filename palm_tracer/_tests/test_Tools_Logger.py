"""Teste l'enregistrement du journal d'activité."""

from palm_tracer._tests.Utils import *
from palm_tracer.Tools import Logger


##################################################
def test_logger():
	"""Vérifie le logger."""
	logger = Logger()
	logger.open(f"{OUTPUT_DIR}/test_logger.log")
	logger.add("First message")
	logger.add("")
	logger.add("after blank")
	logger.close()


##################################################
def test_logger_bad_use():
	"""Vérifie l'une mauvaise utilisation du Logger."""
	logger = Logger()
	logger.close()
	logger.add("Message without logger open")
