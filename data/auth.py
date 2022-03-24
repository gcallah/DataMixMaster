"""
Authorize user to update a resource.
Will connect to our db to authenticate...
for now we just have a single OK phrase,
since we just have a single use case.
"""
TEST_RESOURCE = 'Test'
TEST_GOOD_PHRASE = 'Demo for this class!'


def phrase_ok(resource, phrase):
    print(f'{phrase=}')
    return phrase == TEST_GOOD_PHRASE
