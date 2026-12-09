from django.shortcuts import render
from django.http import Http404

# In-memory product catalogue (8 items)
PRODUCTS = [
    {'id': 1, 'name': 'Samsung Galaxy S24', 'price': 74999.0, 'category': 'mobile', 'stock': 12},
    {'id': 2, 'name': 'Apple iPhone 15', 'price': 69900.5, 'category': 'mobile', 'stock': 0},
    {'id': 3, 'name': 'MacBook Air M2', 'price': 99900.0, 'category': 'laptop', 'stock': 5},
    {'id': 4, 'name': 'Dell XPS 13', 'price': 115000.0, 'category': 'laptop', 'stock': 3},
    {'id': 5, 'name': 'Sony WH-1000XM5', 'price': 29990.0, 'category': 'audio', 'stock': 15},
    {'id': 6, 'name': 'Samsung Galaxy Buds 2', 'price': 8999.0, 'category': 'audio', 'stock': 0},
    {'id': 7, 'name': 'iPad Air 5th Gen', 'price': 54900.0, 'category': 'tablet', 'stock': 7},
    {'id': 8, 'name': 'Samsung Galaxy Tab S9', 'price': 72999.0, 'category': 'tablet', 'stock': 4},
]

def product_list(request):
    filtered_products = PRODUCTS
    
    # Get query parameters (?category=... and ?q=...)
    category_query = request.GET.get('category')
    search_query = request.GET.get('q')

    # Filter by category (case-insensitive)
    if category_query:
        filtered_products = [
            p for p in filtered_products 
            if p['category'].lower() == category_query.lower()
        ]

    # Filter by search keyword in product name (case-insensitive)
    if search_query:
        filtered_products = [
            p for p in filtered_products 
            if search_query.lower() in p['name'].lower()
        ]

    # Extract unique categories for filter buttons
    categories = sorted(list(set(p['category'] for p in PRODUCTS)))

    context = {
        'products': filtered_products,
        'categories': categories,
        'selected_category': category_query,
        'search_query': search_query or '',
    }
    return render(request, 'products/product_list.html', context)

def product_detail(request, product_id):
    # Find product by ID, or return None if not found
    product = next((p for p in PRODUCTS if p['id'] == product_id), None)
    
    # Handle non-existent product IDs
    if product is None:
        raise Http404("Product does not exist")

    return render(request, 'products/product_detail.html', {'product': product})