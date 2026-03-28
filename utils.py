import random

# 🎨 Generate random color for rooms
def get_random_color():
    return (
        random.random(),
        random.random(),
        random.random()
    )

# 🛋️ Furniture suggestions
def get_furniture(room):
    furniture_map = {
        "Bedroom": ["Bed", "Wardrobe", "Side Table"],
        "Hall": ["Sofa", "TV Unit", "Center Table"],
        "Kitchen": ["Stove", "Sink", "Cabinets"],
        "Bathroom": ["Shower", "Sink", "Toilet"],
        "Dining": ["Dining Table", "Chairs"],
        "Office": ["Desk", "Chair", "Bookshelf"]
    }
    return furniture_map.get(room, ["Basic Furniture"])

# 💰 Cost estimation
def estimate_cost(width, height, cost_per_sqft=1500):
    area = width * height
    return area * cost_per_sqft

# ✅ Validate rooms
def validate_rooms(rooms):
    if not rooms:
        return False, "❌ Please select at least one room"
    
    if len(rooms) > 10:
        return False, "❌ Too many rooms selected"
    
    return True, "✅ Valid"

# 📐 Normalize layout positions
def normalize_layout(layout, max_width, max_height):
    normalized = []
    
    for room, x, y, w, h in layout:
        nx = x / max_width
        ny = y / max_height
        nw = w / max_width
        nh = h / max_height
        
        normalized.append((room, nx, ny, nw, nh))
    
    return normalized