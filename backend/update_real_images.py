import sqlite3

def main():
    conn = sqlite3.connect('c:/Users/shaba/OneDrive/Desktop/multimodal-ai-recommender-main/backend/data/database.sqlite')
    c = conn.cursor()

    # 1. Jacket
    c.execute("UPDATE products SET image_url = 'https://images.unsplash.com/photo-1551028719-00167b16eac5?w=400&h=400&fit=crop' WHERE id = 1")
    # 2. Hoodie
    c.execute("UPDATE products SET image_url = 'https://images.unsplash.com/photo-1556821840-3a63f95609a7?w=400&h=400&fit=crop' WHERE id = 2")
    # 3. Jeans
    c.execute("UPDATE products SET image_url = 'https://images.unsplash.com/photo-1542272604-787c3835535d?w=400&h=400&fit=crop' WHERE id = 3")
    # 4. Chair 1 (Teal)
    c.execute("UPDATE products SET image_url = 'https://images.unsplash.com/photo-1598300042247-d088f8ab3a91?w=400&h=400&fit=crop' WHERE id = 4")
    # 5. Chair 2 (Gray)
    c.execute("UPDATE products SET image_url = 'https://images.unsplash.com/photo-1505843490538-5133c6c7d0e1?w=400&h=400&fit=crop' WHERE id = 5")
    # 6. Tablet
    c.execute("UPDATE products SET image_url = 'https://images.unsplash.com/photo-1544244015-0df4b3ffc6b0?w=400&h=400&fit=crop' WHERE id = 6")

    # Add a beautiful Laptop
    c.execute("SELECT id FROM products WHERE title LIKE '%Laptop%' LIMIT 1")
    row = c.fetchone()
    if row:
        c.execute("UPDATE products SET image_url = 'https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=400&h=400&fit=crop' WHERE id = ?", (row[0],))
        
    # Add a beautiful Smartphone
    c.execute("SELECT id FROM products WHERE title LIKE '%Smartphone%' LIMIT 1")
    row = c.fetchone()
    if row:
        c.execute("UPDATE products SET image_url = 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=400&h=400&fit=crop' WHERE id = ?", (row[0],))

    # Add a beautiful Smartwatch
    c.execute("SELECT id FROM products WHERE title LIKE '%Smartwatch%' LIMIT 1")
    row = c.fetchone()
    if row:
        c.execute("UPDATE products SET image_url = 'https://images.unsplash.com/photo-1546868871-7041f2a55e12?w=400&h=400&fit=crop' WHERE id = ?", (row[0],))

    # Add a nice Sofa
    c.execute("SELECT id FROM products WHERE title LIKE '%Sofa%' LIMIT 1")
    row = c.fetchone()
    if row:
        c.execute("UPDATE products SET image_url = 'https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=400&h=400&fit=crop' WHERE id = ?", (row[0],))


    conn.commit()
    conn.close()
    print("Added 10 beautiful real Unsplash studio photos to select products!")

if __name__ == '__main__':
    main()
