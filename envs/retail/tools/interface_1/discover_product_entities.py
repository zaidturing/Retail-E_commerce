import json
from typing import Any, Dict
from tau_bench.envs.tool import Tool

class DiscoverProductEntities(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], filters: Dict[str, Any] = None) -> str:
        """Discover product entities with optional filtering."""
        if not isinstance(data, dict):
            return json.dumps({"success": False, "error": "Invalid data format"})
        
        results = []
        products = data.get("products", {})
        
        for product_id, product_data in products.items():
            if filters:
                match = all(product_data.get(k) == v for k, v in filters.items())
                if match:
                    results.append({**product_data, "product_id": product_id})
            else:
                results.append({**product_data, "product_id": product_id})
        
        return json.dumps({"success": True, "count": len(results), "results": results})
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "discover_product_entities",
                "description": "Discover product entities. Filterable by: product_id, supplier_id, sku, name, description, category (enum: 'electronics', 'clothing', 'food_beverage', 'home_garden', 'sports_outdoors', 'books_media', 'toys_games', 'health_beauty', 'automotive', 'office_supplies'), unit_price, currency, weight_kg, dimensions_cm, status (enum: 'active', 'discontinued', 'out_of_stock', 'pending'), created_by, created_at, updated_at.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "filters": {
                            "type": "object",
                            "description": "Optional filters. SYNTAX: {\"key\": \"value\"}. Dates as YYYY-MM-DD."
                        }
                    }
                }
            }
        }
