"""Teste l'enregistrement du journal d'activité."""

import os
from pathlib import Path

from palm_tracer.Tools import Logger

OUTPUT_DIR = Path(__file__).parent / "output"
os.makedirs(OUTPUT_DIR, exist_ok=True)  # Créer le dossier de sorties (la première fois, il n'existe pas)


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
