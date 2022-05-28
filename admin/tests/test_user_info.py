
import reports.user_info as ui


def test_get_report():
    assert isinstance(ui._get_report(), str)

