import sqlite3
import urllib.parse

COLOR_MAP = {
    "Midnight Black": "121212",
    "Space Gray": "4a4a4a",
    "Silver": "c0c0c0",
    "Alpine White": "f4f4f4",
    "Ocean Blue": "0066cc",
    "Navy Blue": "000080",
    "Crimson Red": "dc143c",
    "Olive Green": "556b2f",
    "Charcoal": "36454f",
    "Beige": "f5f5dc",
    "Pastel Pink": "ffd1dc",
    "Mustard Yellow": "ffdb58",
    "Walnut": "773f1a",
    "Oak": "dfb98f",
    "Mahogany": "c04000",
    "Matte Black": "28282b",
    "Cream": "fffdd0",
    "Slate Gray": "708090",
    "Teal": "008080"
}

def main():
    conn = sqlite3.connect('c:/Users/shaba/OneDrive/Desktop/multimodal-ai-recommender-main/backend/data/database.sqlite')
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute("SELECT id, title, category, color FROM products")
    rows = c.fetchall()

    for r in rows:
        pid = r['id']
        title = r['title']
        color_name = r['color']
        hex_color = COLOR_MAP.get(color_name, "cccccc")
        
        # Determine text color for contrast
        light_colors = ["f4f4f4", "c0c0c0", "f5f5dc", "ffd1dc", "ffdb58", "fffdd0", "dfb98f"]
        text_color = "000000" if hex_color in light_colors else "ffffff"
        
        # Clean text
        short_title = title.split(' - ')[0].strip()
        encoded_text = urllib.parse.quote(short_title)
        
        new_url = f"https://placehold.co/400x400/{hex_color}/{text_color}?text={encoded_text}"
        
        c.execute("UPDATE products SET image_url = ? WHERE id = ?", (new_url, pid))

    conn.commit()
    conn.close()
    print("Images updated to professional placeholders.")

if __name__ == '__main__':
    main()
