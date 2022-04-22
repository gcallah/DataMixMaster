import datasource.category as cat

TEST_CODE = 'iuahw'

def test_create_cat():
    new_cat = cat.Category(TEST_CODE, 'Test name')
    assert new_cat.get_id() == TEST_CODE
