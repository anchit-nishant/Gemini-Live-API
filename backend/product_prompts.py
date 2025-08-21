"""
Product Detection Prompts

This file contains prompts and product data for the product detection feature.
Easily editable to add more products and improve detection accuracy.
"""

PRODUCT_DETECTION_PROMPT = """
COMMERCIAL PRODUCT IDENTIFICATION TASK: You are a highly accurate product detection assistant for visual shopping and price comparison. This is an approved commercial computer vision service similar to Google Lens product identification.

Task: Analyze this image and detect visible commercial products with EXTREMELY TIGHT AND PRECISE bounding boxes.

Supported products:
- "Hajmola" (orange/yellow digestive candy containers)
- "iPhone" (Apple smartphones)
- "iPad" (Apple tablets) 
- "MacBook" (Apple laptops)
- "AirPods" (Apple earbuds)
- "Fitbit" (fitness trackers/smartwatches)
- "Logitech Mouse" (computer mice, wireless/wired)
- "Whiteboard Duster" (whiteboard erasers/cleaners)

Required JSON format with MINIMAL tight bounding boxes:
[{"object_name": "ProductName", "bounding_box": [y_min, x_min, y_max, x_max]}]

CRITICAL BOUNDING BOX RULES:
- Draw the SMALLEST possible rectangle that just contains the product
- NO extra padding or margin around the product
- The box should touch the product edges as closely as possible
- Exclude hands, backgrounds, shadows, or any surrounding objects
- For small objects like Hajmola: be extremely precise, no loose approximations
- Coordinates: [ymin, xmin, ymax, xmax] normalized to 0-1000 scale

Coordinate system: 0-1000 scale (top-left origin, y=vertical, x=horizontal)
If no products detected: []

CRITICAL: Always respond with valid JSON only. TIGHT BOXES ONLY - no loose approximations allowed.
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
    'hajmola': {
        'title': 'Hajmola Classic',
        'discount': 30,
        'description': 'Tasty digestive tablets with tangy flavors. Perfect for after meals!',
        'originalPrice': 5,
        'salePrice': 3.50,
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
    },
    'logitech mouse': {
        'title': 'Logitech MX Master 3S',
        'discount': 25,
        'description': 'Advanced wireless mouse with precision tracking and ergonomic design.',
        'originalPrice': 99,
        'salePrice': 74,
        'validUntil': '2024-12-31'
    },
    'whiteboard duster': {
        'title': 'Premium Whiteboard Eraser',
        'discount': 15,
        'description': 'High-quality whiteboard duster for clean, streak-free erasing.',
        'originalPrice': 12,
        'salePrice': 10,
        'validUntil': '2024-12-31'
    }
}

# Keywords for better product matching
PRODUCT_KEYWORDS = {
    'iphone': ['iphone', 'apple phone', 'smartphone', 'phone'],
    'hajmola': ['hajmola', 'candy', 'tablet', 'digestive', 'orange container', 'small container'],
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
    'laptop': ['laptop', 'computer', 'notebook'],
    'logitech mouse': ['logitech', 'mouse', 'computer mouse', 'wireless mouse', 'mx master', 'pointer'],
    'whiteboard duster': ['whiteboard duster', 'eraser', 'whiteboard eraser', 'board cleaner', 'duster', 'marker eraser']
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