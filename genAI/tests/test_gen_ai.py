
import genAI.gen_ai as gai


def test_get_report():
    assert isinstance(gai.get_report(), str)
