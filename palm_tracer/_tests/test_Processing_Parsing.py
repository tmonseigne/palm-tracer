"""Fichier des tests pour l'utilisation des DLL."""
import pytest

from palm_tracer.Processing.Parsing import *


# ==================================================
# region Manipulation de DataFrame
# ==================================================
##################################################
def test_rearrange_dataframe_columns():
	"""Vérifie la fonction rearrange_DataFrame_columns."""
	df = pd.DataFrame({"X": [1, 2, 3], "Y": [4, 5, 6], "Z": [7, 8, 9]})
	res = rearrange_dataframe_columns(df, ["Y"], True)
	assert res.columns.tolist() == ["Y", "X", "Z"], "Erreur dans la fonction rearrange_dataframe_columns."
	res = rearrange_dataframe_columns(res, ["Y"], True)
	assert res.columns.tolist() == ["Y", "X", "Z"], "Erreur dans la fonction rearrange_dataframe_columns."
	res = rearrange_dataframe_columns(df, ["Y"], False)
	assert res.columns.tolist() == ["Y"], "Erreur dans la fonction rearrange_dataframe_columns."
	assert pytest.raises(ValueError, rearrange_dataframe_columns, df, ["Alpha"], True)


# ==================================================
# endregion Manipulation de DataFrame
# ==================================================

##################################################
def test_parse_irregular_array():
	"""Vérifie la fonction parse_irregular_array."""
	data = np.array([2, 1, 2, 2, 3, 4])
	print(parse_irregular_array(data))
	data = np.array([[2, 1, 2, 2, 3, 4]])
	assert pytest.raises(ValueError, parse_irregular_array, data)
	data = np.array(["hey", 1, 2, 2, 3, 4])
	assert pytest.raises(ValueError, parse_irregular_array, data)
	data = np.array([2, 1, 2, 2, 3])
	assert pytest.raises(ValueError, parse_irregular_array, data)
	data = np.array([])
	print(parse_irregular_array(data))
	data = np.array([0])
	print(parse_irregular_array(data))
