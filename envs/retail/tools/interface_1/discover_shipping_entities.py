import json
from typing import Any, Dict
from tau_bench.envs.tool import Tool

class DiscoverShippingEntities(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], filters: Dict[str, Any] = None) -> str:
        """Discover shipping entities with optional filtering."""
        if not isinstance(data, dict):
            return json.dumps({"success": False, "error": "Invalid data format"})
        
        results = []
        shipping = data.get("shipping", {})
        
        for shipping_id, shipping_data in shipping.items():
            if filters:
                match = all(shipping_data.get(k) == v for k, v in filters.items())
                if match:
                    results.append({**shipping_data, "shipping_id": shipping_id})
            else:
                results.append({**shipping_data, "shipping_id": shipping_id})
        
        return json.dumps({"success": True, "count": len(results), "results": results})
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "discover_shipping_entities",
                "description": "Discover shipping entities. Filterable by: shipping_id, sales_order_id, tracking_number, carrier (enum: 'fedex', 'ups', 'dhl', 'usps', 'local_courier', 'other'), shipping_method (enum: 'standard', 'express', 'overnight', 'two_day'), shipping_address, city, state, country, postal_code, shipped_date (YYYY-MM-DD), estimated_delivery_date (YYYY-MM-DD), actual_delivery_date (YYYY-MM-DD), status (enum: 'pending', 'picked', 'packed', 'in_transit', 'out_for_delivery', 'delivered', 'failed', 'returned'), shipping_cost, created_by, created_at, updated_at.",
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
