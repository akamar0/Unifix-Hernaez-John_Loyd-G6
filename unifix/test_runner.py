from django.test.runner import DiscoverRunner


class PersistentPostgreSQLTestRunner(DiscoverRunner):
    """Retain the isolated test database on hosted Postgres providers.

    Some PostgreSQL poolers keep a session attached after the test connection
    closes, so a normal test teardown can fail when it tries to drop the test
    database. Keeping the clearly named test database lets `manage.py test`
    finish cleanly without dropping any database.
    """

    def __init__(self, *args, **kwargs):
        kwargs["keepdb"] = True
        super().__init__(*args, **kwargs)
