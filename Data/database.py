import psycopg2

def get_connection():
    con=psycopg2.connect(
        host="localhost",
        database="E-Commerce",
        user="postgres",
        password="Himank@04",
        port="5432"
    )
    return con

class DBConnectionProxy:
    def __init__(self):
        self._conn = None
        self._connect()
        
    def _connect(self):
        try:
            self._conn = get_connection()
            print(">>>> Connection Established")
        except Exception as e:
            print(">>>> Connection Failed:", e)
            
    def _ensure_connection(self):
        if self._conn is None or self._conn.closed != 0:
            print(">>>> Reconnecting to database...")
            self._connect()
            
    def cursor(self, *args, **kwargs):
        self._ensure_connection()
        return self._conn.cursor(*args, **kwargs)
        
    def commit(self):
        if self._conn is not None and self._conn.closed == 0:
            self._conn.commit()
            
    def rollback(self):
        if self._conn is not None and self._conn.closed == 0:
            self._conn.rollback()
            
    @property
    def closed(self):
        if self._conn is None:
            return 1
        return self._conn.closed

conn = DBConnectionProxy()
