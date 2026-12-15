# Source Generated with Decompyle++
# File: ea76163641580df1b25ac018.pyc (Python 3.12)

'''
طبقة التخزين (Infrastructure - Storage).

نؤجل تحميل SQLAlchemy حتى أول استخدام فعلي حتى تبقى الوحدات الخفيفة
مثل `secret_store` قابلة للاستيراد في بيئات الاختبار الجزئية.
'''
__all__ = [
    'Database',
    'SqlAlchemyUnitOfWork']

def __getattr__(name = None):
    if name == 'Database':
        Database = Database
        import mkcards.infra.storage.db
        return Database
    if None == 'SqlAlchemyUnitOfWork':
        SqlAlchemyUnitOfWork = SqlAlchemyUnitOfWork
        import mkcards.infra.storage.uow
        return SqlAlchemyUnitOfWork
    raise None(name)

