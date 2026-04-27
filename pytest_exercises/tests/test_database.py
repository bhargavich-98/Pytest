def test_db_read(db):
    result = db.query("SELECT * FROM users")
    assert "users" in result
    assert db.connected is True

def test_db_write(db):
    result = db.query("INSERT INTO users (name) VALUES ('Alice')")
    assert "INSERT" in result
    assert db.connected is True
