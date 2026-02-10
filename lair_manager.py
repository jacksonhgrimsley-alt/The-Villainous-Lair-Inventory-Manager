import mysql.connector
from mysql.connector import Error

def create_connection():
    """Create database connection"""
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="evilpassword",
            database="villain_lair_db"
        )
        return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

def init_database():
    """Initialize database and table"""
    connection = None
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="evilpassword"
        )
        
        if connection.is_connected():
            cursor = connection.cursor()
            
            # Create database if not exists
            cursor.execute("CREATE DATABASE IF NOT EXISTS villain_lair_db")
            cursor.execute("USE villain_lair_db")
            
            # Create minions table (not villains)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS minions (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    specialty VARCHAR(100),
                    salary INT
                )
            """)
            
            connection.commit()
            print("Database initialized successfully!")
            
    except Error as e:
        print(f"Error initializing database: {e}")
    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()

def add_minion():  # Fixed spelling: minion, not mimion
    """Add a new minion to the database"""
    print("\n=== Add New Minion ===")
    
    # Get input directly from user, not from file
    name = input("Enter Minion Name: ").strip()
    specialty = input("Enter Minion Specialty: ").strip()
    
    while True:
        try:
            salary = int(input("Enter Salary (Evil Credits): "))
            if salary > 0:
                break
            else:
                print("Salary must be positive!")
        except ValueError:
            print("Please enter a valid number!")
    
    connection = create_connection()
    if connection:
        try:
            cursor = connection.cursor()
            # Parameterized query
            query = "INSERT INTO minions (name, specialty, salary) VALUES (%s, %s, %s)"
            cursor.execute(query, (name, specialty, salary))
            connection.commit()
            print(f"✓ Minion '{name}' added successfully!")
        except Error as e:
            print(f"Error adding minion: {e}")
        finally:
            cursor.close()
            connection.close()

# To test the functions
if __name__ == "__main__":
    init_database()
    add_minion()