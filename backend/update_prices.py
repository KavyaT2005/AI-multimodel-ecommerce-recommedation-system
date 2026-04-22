import sqlite3

def main():
    conn = sqlite3.connect('c:/Users/shaba/OneDrive/Desktop/multimodal-ai-recommender-main/backend/data/database.sqlite')
    c = conn.cursor()
    
    c.execute('UPDATE products SET price = price * 80')
    conn.commit()
    conn.close()
    print("Database prices updated successfully.")

if __name__ == '__main__':
    main()
