import data.email_notify_db as en


def test_get_user_info_recipients():
    assert len(en.get_user_info_recipients()) > 0
