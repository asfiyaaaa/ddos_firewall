"""Test MySQL connection for DDoS Firewall."""
from backend.database.connection import engine
from sqlalchemy import text

def test_connection():
    """Test database connection."""
    if engine is None:
        print("❌ Database engine not available")
        print("Please check your .env file configuration")
        return False
    
    try:
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1"))
            print("✅ MySQL connection successful!")
            print(f"✅ Connected to database: {engine.url.database}")
            print(f"✅ Host: {engine.url.host}:{engine.url.port}")
            return True
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        print("\nTroubleshooting:")
        print("1. Make sure MySQL server is running")
        print("2. Check your .env file has correct credentials")
        print("3. Verify the database 'ddos_firewall' exists")
        print("4. Check username and password are correct")
        return False

if __name__ == "__main__":
    test_connection()



