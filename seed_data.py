"""
Foodie Hub - Database Seeder
Run with: python seed_data.py
(from the project root, after running migrations)
"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodiehub.settings')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
django.setup()

from django.contrib.auth.models import User
from core.models import Restaurant, MenuItem

print("🌱 Seeding Foodie Hub database...")

# Create superuser
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@foodiehub.com', 'admin123')
    print("✅ Admin user created (admin / admin123)")

# ── RESTAURANT DATA ─────────────────────────────────────────────────────────
restaurants_data = [
    {
        "name": "Spice Garden",
        "cuisine": "Indian",
        "address": "12 MG Road, Indore, MP",
        "rating": 4.5,
        "delivery_time": 30,
        "image_emoji": "🍛",
        "min_order": 150,
        "menu": [
            {"name": "Butter Chicken", "desc": "Creamy tomato-based chicken curry", "price": 280, "cat": "Main Course", "veg": False, "emoji": "🍗"},
            {"name": "Dal Makhani", "desc": "Slow-cooked black lentils with butter", "price": 180, "cat": "Main Course", "veg": True, "emoji": "🍲"},
            {"name": "Paneer Tikka", "desc": "Grilled cottage cheese with spices", "price": 220, "cat": "Starters", "veg": True, "emoji": "🧀"},
            {"name": "Samosa (2 pcs)", "desc": "Crispy fried pastry with potato filling", "price": 60, "cat": "Starters", "veg": True, "emoji": "🥟"},
            {"name": "Garlic Naan", "desc": "Soft leavened bread with garlic butter", "price": 50, "cat": "Breads", "veg": True, "emoji": "🫓"},
            {"name": "Gulab Jamun", "desc": "Soft milk-solid dumplings in sugar syrup", "price": 80, "cat": "Desserts", "veg": True, "emoji": "🟤"},
            {"name": "Lassi", "desc": "Traditional yogurt-based drink", "price": 70, "cat": "Beverages", "veg": True, "emoji": "🥛"},
            {"name": "Veg Biryani", "desc": "Fragrant basmati rice with vegetables", "price": 200, "cat": "Rice & Biryani", "veg": True, "emoji": "🍚"},
            {"name": "Chicken Biryani", "desc": "Aromatic rice with tender chicken", "price": 260, "cat": "Rice & Biryani", "veg": False, "emoji": "🍗"},
        ]
    },
    {
        "name": "Dragon Palace",
        "cuisine": "Chinese",
        "address": "45 Vijay Nagar, Indore, MP",
        "rating": 4.2,
        "delivery_time": 25,
        "image_emoji": "🥡",
        "min_order": 200,
        "menu": [
            {"name": "Veg Fried Rice", "desc": "Stir-fried rice with fresh vegetables", "price": 150, "cat": "Main Course", "veg": True, "emoji": "🍳"},
            {"name": "Chicken Manchurian", "desc": "Crispy chicken in spicy Chinese sauce", "price": 250, "cat": "Main Course", "veg": False, "emoji": "🍗"},
            {"name": "Spring Rolls (4 pcs)", "desc": "Crispy rolls with vegetable filling", "price": 120, "cat": "Starters", "veg": True, "emoji": "🥢"},
            {"name": "Hot & Sour Soup", "desc": "Tangy soup with mushrooms and tofu", "price": 130, "cat": "Starters", "veg": True, "emoji": "🍜"},
            {"name": "Hakka Noodles", "desc": "Stir-fried noodles with veggies", "price": 160, "cat": "Main Course", "veg": True, "emoji": "🍝"},
            {"name": "Chilli Paneer", "desc": "Cottage cheese tossed in chilli sauce", "price": 210, "cat": "Main Course", "veg": True, "emoji": "🌶️"},
            {"name": "Green Tea", "desc": "Refreshing hot green tea", "price": 60, "cat": "Beverages", "veg": True, "emoji": "🍵"},
            {"name": "Honey Noodles (Dessert)", "desc": "Crispy noodles with honey and ice cream", "price": 110, "cat": "Desserts", "veg": True, "emoji": "🍯"},
        ]
    },
    {
        "name": "Bella Italia",
        "cuisine": "Italian",
        "address": "7 Palasia Square, Indore, MP",
        "rating": 4.7,
        "delivery_time": 40,
        "image_emoji": "🍕",
        "min_order": 250,
        "menu": [
            {"name": "Margherita Pizza", "desc": "Classic tomato, mozzarella & basil", "price": 320, "cat": "Main Course", "veg": True, "emoji": "🍕"},
            {"name": "Pepperoni Pizza", "desc": "Loaded with spicy pepperoni & cheese", "price": 380, "cat": "Main Course", "veg": False, "emoji": "🍕"},
            {"name": "Spaghetti Carbonara", "desc": "Creamy pasta with bacon and parmesan", "price": 300, "cat": "Main Course", "veg": False, "emoji": "🍝"},
            {"name": "Penne Arrabbiata", "desc": "Penne in spicy tomato sauce", "price": 260, "cat": "Main Course", "veg": True, "emoji": "🍝"},
            {"name": "Bruschetta", "desc": "Toasted bread with tomato and herbs", "price": 160, "cat": "Starters", "veg": True, "emoji": "🍞"},
            {"name": "Garlic Bread", "desc": "Toasted baguette with garlic butter", "price": 120, "cat": "Breads", "veg": True, "emoji": "🥖"},
            {"name": "Tiramisu", "desc": "Classic Italian coffee dessert", "price": 180, "cat": "Desserts", "veg": True, "emoji": "☕"},
            {"name": "Cold Coffee", "desc": "Blended iced coffee with milk", "price": 130, "cat": "Beverages", "veg": True, "emoji": "🧋"},
        ]
    },
    {
        "name": "Burger Nation",
        "cuisine": "American",
        "address": "23 AB Road, Indore, MP",
        "rating": 4.3,
        "delivery_time": 20,
        "image_emoji": "🍔",
        "min_order": 120,
        "menu": [
            {"name": "Classic Beef Burger", "desc": "Juicy beef patty with lettuce & cheese", "price": 220, "cat": "Main Course", "veg": False, "emoji": "🍔"},
            {"name": "Veg Burger", "desc": "Crispy veggie patty with fresh veggies", "price": 160, "cat": "Main Course", "veg": True, "emoji": "🥗"},
            {"name": "Chicken Sandwich", "desc": "Grilled chicken fillet in a brioche bun", "price": 190, "cat": "Main Course", "veg": False, "emoji": "🥪"},
            {"name": "French Fries", "desc": "Golden crispy fries with ketchup", "price": 100, "cat": "Snacks", "veg": True, "emoji": "🍟"},
            {"name": "Onion Rings", "desc": "Beer-battered crispy onion rings", "price": 110, "cat": "Starters", "veg": True, "emoji": "⭕"},
            {"name": "Vanilla Milkshake", "desc": "Thick creamy milkshake", "price": 140, "cat": "Beverages", "veg": True, "emoji": "🥤"},
            {"name": "Chocolate Brownie", "desc": "Warm fudge brownie with vanilla ice cream", "price": 150, "cat": "Desserts", "veg": True, "emoji": "🍫"},
            {"name": "Hot Dog", "desc": "Classic frankfurter in a soft bun", "price": 130, "cat": "Snacks", "veg": False, "emoji": "🌭"},
        ]
    },
    {
        "name": "Sushi Zen",
        "cuisine": "Japanese",
        "address": "56 Scheme 54, Indore, MP",
        "rating": 4.6,
        "delivery_time": 45,
        "image_emoji": "🍣",
        "min_order": 300,
        "menu": [
            {"name": "Salmon Nigiri (2 pcs)", "desc": "Fresh salmon on seasoned rice", "price": 280, "cat": "Main Course", "veg": False, "emoji": "🐟"},
            {"name": "Vegetable Maki Roll (6 pcs)", "desc": "Cucumber, avocado & carrot roll", "price": 220, "cat": "Main Course", "veg": True, "emoji": "🥑"},
            {"name": "Tuna Roll (6 pcs)", "desc": "Fresh tuna with seasoned rice", "price": 300, "cat": "Main Course", "veg": False, "emoji": "🍣"},
            {"name": "Edamame", "desc": "Steamed young soybeans with sea salt", "price": 150, "cat": "Starters", "veg": True, "emoji": "🫛"},
            {"name": "Miso Soup", "desc": "Traditional Japanese soybean soup", "price": 120, "cat": "Starters", "veg": True, "emoji": "🍜"},
            {"name": "Green Tea Ice Cream", "desc": "Matcha flavored ice cream", "price": 160, "cat": "Desserts", "veg": True, "emoji": "🍦"},
            {"name": "Sake (Non-Alcoholic)", "desc": "Traditional Japanese rice drink", "price": 130, "cat": "Beverages", "veg": True, "emoji": "🍶"},
        ]
    },
    {
        "name": "Tandoor Express",
        "cuisine": "Indian",
        "address": "89 Rajwada Area, Ujjain, MP",
        "rating": 4.4,
        "delivery_time": 35,
        "image_emoji": "🍢",
        "min_order": 100,
        "menu": [
            {"name": "Seekh Kebab (4 pcs)", "desc": "Minced meat kebabs cooked in tandoor", "price": 220, "cat": "Starters", "veg": False, "emoji": "🍡"},
            {"name": "Hara Bhara Kebab (4 pcs)", "desc": "Spinach and potato kebabs", "price": 160, "cat": "Starters", "veg": True, "emoji": "🟢"},
            {"name": "Tandoori Roti", "desc": "Whole wheat bread from tandoor", "price": 30, "cat": "Breads", "veg": True, "emoji": "🫓"},
            {"name": "Butter Naan", "desc": "Fluffy leavened bread with butter", "price": 45, "cat": "Breads", "veg": True, "emoji": "🫓"},
            {"name": "Shahi Paneer", "desc": "Cottage cheese in rich cream sauce", "price": 240, "cat": "Main Course", "veg": True, "emoji": "🧀"},
            {"name": "Rogan Josh", "desc": "Kashmiri lamb curry with aromatic spices", "price": 300, "cat": "Main Course", "veg": False, "emoji": "🍖"},
            {"name": "Kheer", "desc": "Creamy rice pudding with cardamom", "price": 90, "cat": "Desserts", "veg": True, "emoji": "🍮"},
            {"name": "Mango Lassi", "desc": "Yogurt drink blended with fresh mango", "price": 80, "cat": "Beverages", "veg": True, "emoji": "🥭"},
        ]
    },
]

# ── SEED DATA ────────────────────────────────────────────────────────────────
for r_data in restaurants_data:
    rest, created = Restaurant.objects.get_or_create(
        name=r_data["name"],
        defaults={
            "cuisine": r_data["cuisine"],
            "address": r_data["address"],
            "rating": r_data["rating"],
            "delivery_time": r_data["delivery_time"],
            "image_emoji": r_data["image_emoji"],
            "min_order": r_data["min_order"],
        }
    )
    if created:
        print(f"  🏪 Created restaurant: {rest.name}")
        for item in r_data["menu"]:
            MenuItem.objects.create(
                restaurant=rest,
                name=item["name"],
                description=item["desc"],
                price=item["price"],
                category=item["cat"],
                is_veg=item["veg"],
                image_emoji=item["emoji"],
            )
        print(f"     ✅ Added {len(r_data['menu'])} menu items")
    else:
        print(f"  ⏭️  Skipped (already exists): {rest.name}")

print("\n🎉 Database seeding complete!")
print("━" * 40)
print(f"  Restaurants: {Restaurant.objects.count()}")
print(f"  Menu Items:  {MenuItem.objects.count()}")
print(f"  Admin login: admin / admin123")
print("━" * 40)
