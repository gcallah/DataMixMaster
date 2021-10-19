
import os

# safe to put the public key in code; solely used to identify us with Stripe
_STRIPE_TEST_PUB_KEY = 'pk_test_51Jcxu6Lvefq2QYR0eUOFI0XvMa3DbcT1KVTP7A4J7HOFnEAzGybUanl0Bh1ucm2u9yc9ChXAtYYV9vuhXahS6se000GcAfLIkn'  # noqa
STRIPE_PUB_KEY = os.getenv('KOUKOU_STRIPE_PUB_KEY', _STRIPE_TEST_PUB_KEY)

# the secret key must be treated like a password, and should never be logged
# put in version control, or anywhere else that might be visible
STRIPE_SECRET_KEY = os.getenv('KOUKOU_STRIPE_SECRET_KEY')
