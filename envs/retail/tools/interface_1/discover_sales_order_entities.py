import json
from typing import Any, Dict
from tau_bench.envs.tool import Tool

class DiscoverSalesOrderEntities(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], filters: Dict[str, Any] = None) -> str:
        """Discover sales order entities with optional filtering."""
        if not isinstance(data, dict):
            return json.dumps({"success": False, "error": "Invalid data format"})
        
        results = []
        sales_orders = data.get("sales_orders", {})
        
        for so_id, so_data in sales_orders.items():
            if filters:
                match = all(so_data.get(k) == v for k, v in filters.items())
                if match:
                    results.append({**so_data, "sales_order_id": so_id})
            else:
                results.append({**so_data, "sales_order_id": so_id})
        
        return json.dumps({"success": True, "count": len(results), "results": results})
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "discover_sales_order_entities",
                "description": "Discover sales order entities. Filterable by: sales_order_id, customer_id, order_number, order_date (YYYY-MM-DD), required_delivery_date (YYYY-MM-DD), total_amount, currency, payment_status (enum: 'pending', 'partial', 'paid', 'refunded'), status (enum: 'pending', 'confirmed', 'processing', 'shipped', 'delivered', 'completed', 'cancelled'), created_by, notes, created_at, updated_at.",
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
