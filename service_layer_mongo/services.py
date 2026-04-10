from django.conf import settings


def _dependency_status(configured, reachable=None, detail=''):
    return {
        'configured': configured,
        'reachable': reachable,
        'detail': detail,
    }


def _check_mongodb():
    if not settings.MONGO_URI:
        return _dependency_status(False, None, 'MONGO_URI is not configured')

    try:
        from pymongo import MongoClient

        client = MongoClient(settings.MONGO_URI, serverSelectionTimeoutMS=1000)
        client.admin.command('ping')
        client.close()
        return _dependency_status(True, True, 'MongoDB ping succeeded')
    except Exception as exc:
        return _dependency_status(True, False, str(exc))


def _check_redis():
    if not settings.REDIS_URL:
        return _dependency_status(False, None, 'REDIS_URL is not configured')

    try:
        import redis

        client = redis.from_url(settings.REDIS_URL)
        client.ping()
        return _dependency_status(True, True, 'Redis ping succeeded')
    except Exception as exc:
        return _dependency_status(True, False, str(exc))


def get_service_health():
    dependencies = {
        'mongodb': _check_mongodb(),
        'redis': _check_redis(),
    }
    status = 'ok'
    if any(
        dependency['configured'] and dependency['reachable'] is False
        for dependency in dependencies.values()
    ):
        status = 'degraded'

    return {
        'status': status,
        'service': 'service_be_python',
        'environment': 'development' if settings.DEBUG else 'production',
        'api_version': 'v1',
        'dependencies': dependencies,
    }