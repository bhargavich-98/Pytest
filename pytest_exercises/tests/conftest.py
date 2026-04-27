import pytest

class DummyDB:
    def __init__(self):
        self.connected = True

    def query(self, sql):
        return f"Results for '{sql}'"
    
    def close(self):
        self.connected = False

@pytest.fixture(scope="module")
def db():
    db = DummyDB()
    print("\n[Setup] Database connection established.")
    yield db
    db.close()
    print("\n[Teardown] Database connection closed.")

