import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class ManageProduct(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        action: str,
        product_id: Optional[str] = None,
        supplier_id: Optional[str] = None,
        sku: Optional[str] = None,
        name: Optional[str] = None,
        description: Optional[str] = None,
        category: Optional[str] = None,
        unit_price: Optional[float] = None,
        currency: Optional[str] = None,
        weight_kg: Optional[float] = None,
        dimensions_cm: Optional[str] = None,
        status: Optional[str] = None,
        created_by: Optional[str] = None
    ) -> str:
        """Create or update product records."""
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        timestamp = "2025-10-01T00:00:00"
        products = data.get("products", {})
        suppliers = data.get("suppliers", {})
        users = data.get("users", {})
        
        valid_categories = ["electronics", "clothing", "food_beverage", "home_garden",
                          "sports_outdoors", "books_media", "toys_games", "health_beauty",
                          "automotive", "office_supplies"]
        valid_statuses = ["active", "discontinued", "out_of_stock", "pending"]
        
        if action == "create":
            if not all([supplier_id, sku, name, category, unit_price, currency]):
                return json.dumps({"error": "Missing required parameters. Required: supplier_id, sku, name, category, unit_price, currency"})
            
            if supplier_id not in suppliers:
                return json.dumps({"error": f"Supplier with ID '{supplier_id}' not found"})
            
            if created_by and created_by not in users:
                return json.dumps({"error": f"User with ID '{created_by}' not found"})
            
            for product in products.values():
                if product.get("sku") == sku:
                    return json.dumps({"error": f"Product with SKU '{sku}' already exists"})
            
            if category not in valid_categories:
                return json.dumps({"error": f"Invalid category. Must be one of: {', '.join(valid_categories)}"})
            
            if status and status not in valid_statuses:
                return json.dumps({"error": f"Invalid status. Must be one of: {', '.join(valid_statuses)}"})
            
            new_product_id = generate_id(products)
            new_product = {
                "product_id": new_product_id,
                "supplier_id": supplier_id,
                "sku": sku,
                "name": name,
                "description": description,
                "category": category,
                "unit_price": unit_price,
                "currency": currency,
                "weight_kg": weight_kg,
                "dimensions_cm": dimensions_cm,
                "status": status or "pending",
                "created_by": created_by,
                "created_at": timestamp,
                "updated_at": timestamp
            }
            
            products[new_product_id] = new_product
            return json.dumps(new_product)
        
        elif action == "update":
            if not product_id:
                return json.dumps({"error": "product_id is required for update"})
            
            if product_id not in products:
                return json.dumps({"error": f"Product with ID '{product_id}' not found"})
            
            product = products[product_id]
            
            if supplier_id and supplier_id not in suppliers:
                return json.dumps({"error": f"Supplier with ID '{supplier_id}' not found"})
            
            if sku and sku != product.get("sku"):
                for pid, p in products.items():
                    if pid != product_id and p.get("sku") == sku:
                        return json.dumps({"error": f"Product with SKU '{sku}' already exists"})
            
            if category and category not in valid_categories:
                return json.dumps({"error": f"Invalid category. Must be one of: {', '.join(valid_categories)}"})
            
            if status and status not in valid_statuses:
                return json.dumps({"error": f"Invalid status. Must be one of: {', '.join(valid_statuses)}"})
            
            if supplier_id:
                product["supplier_id"] = supplier_id
            if sku:
                product["sku"] = sku
            if name:
                product["name"] = name
            if description is not None:
                product["description"] = description
            if category:
                product["category"] = category
            if unit_price is not None:
                product["unit_price"] = unit_price
            if currency:
                product["currency"] = currency
            if weight_kg is not None:
                product["weight_kg"] = weight_kg
            if dimensions_cm is not None:
                product["dimensions_cm"] = dimensions_cm
            if status:
                product["status"] = status
            
            product["updated_at"] = timestamp
            return json.dumps(product)
        
        return json.dumps({"error": f"Invalid action '{action}'. Must be 'create' or 'update'"})
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "manage_product",
                "description": "Create or update product records. For create: requires supplier_id, sku, name, category (enum: 'electronics', 'clothing', 'food_beverage', 'home_garden', 'sports_outdoors', 'books_media', 'toys_games', 'health_beauty', 'automotive', 'office_supplies'), unit_price, currency. Optional: description, weight_kg, dimensions_cm, status (enum: 'active', 'discontinued', 'out_of_stock', 'pending'), created_by. For update: requires product_id and at least one field to update.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["create", "update"]},
                        "product_id": {"type": "string"},
                        "supplier_id": {"type": "string"},
                        "sku": {"type": "string"},
                        "name": {"type": "string"},
                        "description": {"type": "string"},
                        "category": {"type": "string", "enum": ["electronics", "clothing", "food_beverage", "home_garden", "sports_outdoors", "books_media", "toys_games", "health_beauty", "automotive", "office_supplies"]},
                        "unit_price": {"type": "number"},
                        "currency": {"type": "string"},
                        "weight_kg": {"type": "number"},
                        "dimensions_cm": {"type": "string"},
                        "status": {"type": "string", "enum": ["active", "discontinued", "out_of_stock", "pending"]},
                        "created_by": {"type": "string"}
                    },
                    "required": ["action"]
                }
            }
        }
