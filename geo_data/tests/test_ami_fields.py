import geo_data.ami_fields as flds


def test_get_fld_names():
    names = flds.get_fld_names()
    assert isinstance(names, list)
    assert len(names) > 0


def test_get_disp_name():
    assert flds.get_disp_name(flds.YEAR) == flds.YEAR_DISP_NM


def test_get_full_choices_dict():
    choices = flds.get_full_choices_dict(flds.YEAR)
    assert isinstance(choices, dict)
    assert flds.SAMPLE_YEAR in choices


def test_get_choices():
    choices = flds.get_choices(flds.YEAR)
    assert isinstance(choices, dict)
    assert flds.SAMPLE_YEAR in choices


def test_get_choice():
    assert isinstance(flds.get_choice(flds.YEAR, flds.SAMPLE_YEAR), dict)


def test_get_non_choice():
    assert flds.get_choice(flds.YEAR, 8585) is None
