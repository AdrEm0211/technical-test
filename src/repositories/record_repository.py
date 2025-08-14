from src.utils.db import get_conn

class RecordRepository:
    def create(self, value:int, category:str) -> int:
        conn=get_conn(); cur=conn.cursor()
        cur.execute("INSERT INTO records(value, category) VALUES (?,?)",(value,category))
        conn.commit(); rid=cur.lastrowid; conn.close(); return rid

    def list(self):
        conn=get_conn(); cur=conn.cursor()
        rows=cur.execute("SELECT id,value,category,created_at FROM records ORDER BY id").fetchall()
        conn.close(); return rows

    def update(self, rid:int, value:int, category:str):
        conn=get_conn(); cur=conn.cursor()
        cur.execute("UPDATE records SET value=?, category=? WHERE id=?",(value,category,rid))
        conn.commit(); conn.close()

    def delete(self, rid:int):
        conn=get_conn(); cur=conn.cursor()
        cur.execute("DELETE FROM records WHERE id=?",(rid,))
        conn.commit(); conn.close()

    def delete_all(self):
        conn = get_conn(); cur = conn.cursor()
        cur.execute("DELETE FROM records")
        conn.commit(); conn.close()

    def list_bad(self):
        conn=get_conn(); cur=conn.cursor()
        rows=cur.execute("SELECT id,value,category FROM records WHERE category='bad'").fetchall()
        conn.close(); return rows
