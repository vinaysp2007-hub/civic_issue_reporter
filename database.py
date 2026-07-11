import psycopg2

def get_db():
    conn = psycopg2.connect(
        
        # host="db.zhxgqyslwqqamaoxiowr.supabase.co",
        host="aws-1-ap-northeast-2.pooler.supabase.com",
        port=6543,
        database="postgres",
        user="postgres.zhxgqyslwqqamaoxiowr",
        password="vinaydeva0107",
        # sslmode="require"
    )
    return conn
 


def init_db():
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100),
        email VARCHAR(100) UNIQUE,
        password VARCHAR(100),
        role VARCHAR(20)
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS complaints(
        id INT AUTO_INCREMENT PRIMARY KEY,
        title VARCHAR(255),
        description TEXT,
        category VARCHAR(100),
        image VARCHAR(255),
        location VARCHAR(255),
        status VARCHAR(50),
        user_id INT,
        worker_id INT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
    """)

    conn.commit()
    cur.close()
    conn.close()