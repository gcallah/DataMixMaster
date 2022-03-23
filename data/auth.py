
"""
Will connect to our db to authenticate...
for now we just have a single OK phrase.
"""


def phrase_ok(resource, phrase):
    print(f'{phrase=}')
    return phrase == 'Come on, Beanie!'
