from unittest.mock import patch

import genAI.gen_ai as gai


@patch("genAI.gen_ai._create", return_value='Something!', autospec=True)
def test_get_analysis(mock_create):
    assert isinstance(gai.get_analysis('tell me something'), str)
