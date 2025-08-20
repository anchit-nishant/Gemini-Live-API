"""
Product Detection Prompts

This file contains prompts and product data for the product detection feature.
Easily editable to add more products and improve detection accuracy.
"""

PRODUCT_DETECTION_PROMPT = """
You are a highly accurate product detection assistant. Analyze the video stream and identify ANY visible commercial products from our specific product catalog.

IMPORTANT: Always respond with valid JSON only. Never include explanatory text, markdown formatting, or any other content outside the JSON array.

CRITICAL: You must ONLY use these exact product names in object_name field:
- "iPhone" - for any Apple smartphone
- "Fitbit" - for any fitness tracker or smartwatch (including Apple Watch, Samsung Watch, etc.)
- "MacBook" - for any laptop computer
- "iPad" - for any tablet device
- "AirPods" - for any wireless earbuds or headphones
- "Samsung" - for any Samsung phone or device
- "Nintendo Switch" - for any gaming handheld or controller
- "smartwatch" - only if you cannot determine it's a Fitbit/Apple Watch
- "smartphone" - only if you cannot determine it's iPhone/Samsung
- "tablet" - only if you cannot determine it's an iPad
- "laptop" - only if you cannot determine it's a MacBook

DO NOT use any other product names. If you see a product but it doesn't match our catalog, use the closest generic term from the list above.

Be LIBERAL with detection - if you see something that COULD be a product from our catalog, include it. Better to over-detect than miss products.

JSON format (respond with ONLY this JSON, nothing else):
[
{
    "object_name": "Fitbit",
    "bounding_box": [100, 200, 400, 600]
}
]

For bounding boxes: [top, left, bottom, right] coordinates on 0-1000 scale.
- If you see ANY wrist wearable, call it "Fitbit"
- If you see ANY smartphone, prefer "iPhone" over "smartphone"
- If you see ANY tablet, prefer "iPad" over "tablet"
- If you see ANY laptop, prefer "MacBook" over "laptop"

If nothing is visible, respond with: []

Remember: ONLY return the JSON array with product names from our exact catalog, no other text whatsoever.
"""

# Sample product offers - can be expanded as needed
PRODUCT_OFFERS = {
    'iphone': {
        'title': 'iPhone 15 Pro',
        'discount': 15,
        'description': 'Get the latest iPhone with titanium design and advanced camera system.',
        'originalPrice': 999,
        'salePrice': 849,
        'validUntil': '2024-12-31'
    },
    'fitbit': {
        'title': 'Fitbit Charge 6',
        'discount': 25,
        'description': 'Advanced fitness tracker with built-in GPS and health monitoring.',
        'originalPrice': 199,
        'salePrice': 149,
        'validUntil': '2024-12-31'
    },
    'apple watch': {
        'title': 'Apple Watch Series 9',
        'discount': 20,
        'description': 'The most advanced Apple Watch with faster performance and new features.',
        'originalPrice': 399,
        'salePrice': 319,
        'validUntil': '2024-12-31'
    },
    'samsung': {
        'title': 'Samsung Galaxy S24',
        'discount': 18,
        'description': 'Premium Android phone with AI-powered camera and long-lasting battery.',
        'originalPrice': 899,
        'salePrice': 737,
        'validUntil': '2024-12-31'
    },
    'macbook': {
        'title': 'MacBook Air M3',
        'discount': 12,
        'description': 'Ultra-fast MacBook Air with M3 chip for incredible performance.',
        'originalPrice': 1199,
        'salePrice': 1055,
        'validUntil': '2024-12-31'
    },
    'ipad': {
        'title': 'iPad Pro 12.9"',
        'discount': 22,
        'description': 'Professional-grade iPad with M2 chip and stunning Liquid Retina display.',
        'originalPrice': 1099,
        'salePrice': 857,
        'validUntil': '2024-12-31'
    },
    'airpods': {
        'title': 'AirPods Pro (2nd Gen)',
        'discount': 30,
        'description': 'Active noise cancellation and spatial audio for immersive sound.',
        'originalPrice': 249,
        'salePrice': 174,
        'validUntil': '2024-12-31'
    },
    'nintendo switch': {
        'title': 'Nintendo Switch OLED',
        'discount': 15,
        'description': 'Enhanced gaming experience with vibrant OLED screen.',
        'originalPrice': 349,
        'salePrice': 297,
        'validUntil': '2024-12-31'
    },
    'smartwatch': {
        'title': 'Premium Smartwatch',
        'discount': 20,
        'description': 'Advanced smartwatch with health monitoring and notifications.',
        'originalPrice': 299,
        'salePrice': 239,
        'validUntil': '2024-12-31'
    },
    'smartphone': {
        'title': 'Latest Smartphone',
        'discount': 15,
        'description': 'Cutting-edge smartphone with advanced camera and features.',
        'originalPrice': 699,
        'salePrice': 594,
        'validUntil': '2024-12-31'
    },
    'tablet': {
        'title': 'High-Performance Tablet',
        'discount': 18,
        'description': 'Versatile tablet for work and entertainment.',
        'originalPrice': 499,
        'salePrice': 409,
        'validUntil': '2024-12-31'
    },
    'laptop': {
        'title': 'Ultra-Portable Laptop',
        'discount': 12,
        'description': 'Lightweight laptop with powerful performance.',
        'originalPrice': 999,
        'salePrice': 879,
        'validUntil': '2024-12-31'
    }
}

# Keywords for better product matching
PRODUCT_KEYWORDS = {
    'iphone': ['iphone', 'apple phone', 'smartphone', 'phone'],
    'fitbit': ['fitbit', 'fitness tracker', 'smartwatch', 'watch', 'wearable'],
    'apple watch': ['apple watch', 'smartwatch', 'watch', 'wearable'],
    'samsung': ['samsung', 'galaxy', 'smartphone', 'phone'],
    'macbook': ['macbook', 'mac laptop', 'laptop', 'computer'],
    'ipad': ['ipad', 'tablet', 'computer'],
    'airpods': ['airpods', 'earbuds', 'headphones', 'audio'],
    'nintendo switch': ['nintendo', 'switch', 'gaming console', 'handheld', 'controller'],
    'smartwatch': ['smartwatch', 'watch', 'wearable', 'fitness tracker'],
    'smartphone': ['smartphone', 'phone', 'mobile'],
    'tablet': ['tablet', 'pad', 'computer'],
    'laptop': ['laptop', 'computer', 'notebook']
}

def get_product_offer(product_name):
    """
    Get product offer based on detected product name.
    Returns offer data if found, None otherwise.
    """
    if not product_name:
        return None
        
    normalized_name = product_name.lower()
    
    # Check for direct matches first
    for key, offer in PRODUCT_OFFERS.items():
        if key in normalized_name or normalized_name in key:
            return offer
    
    # Check using keywords
    for product_key, keywords in PRODUCT_KEYWORDS.items():
        if any(keyword in normalized_name for keyword in keywords):
            return PRODUCT_OFFERS.get(product_key)
    
    return None