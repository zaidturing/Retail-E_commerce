import json
from typing import Any, Dict
from tau_bench.envs.tool import Tool

class DiscoverPurchaseOrderEntities(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], filters: Dict[str, Any] = None) -> str:
        """Discover purchase order entities with optional filtering."""
        if not isinstance(data, dict):
            return json.dumps({"success": False, "error": "Invalid data format"})
        
        results = []
        purchase_orders = data.get("purchase_orders", {})
        
        for po_id, po_data in purchase_orders.items():
            if filters:
                match = all(po_data.get(k) == v for k, v in filters.items())
                if match:
                    results.append({**po_data, "purchase_order_id": po_id})
            else:
                results.append({**po_data, "purchase_order_id": po_id})
        
        return json.dumps({"success": True, "count": len(results), "results": results})
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "discover_purchase_order_entities",
                "description": "Discover purchase order entities. Filterable by: purchase_order_id, supplier_id, order_number, order_date (YYYY-MM-DD), expected_delivery_date (YYYY-MM-DD), total_amount, currency, status (enum: 'pending', 'approved', 'rejected', 'in_transit', 'received', 'cancelled'), created_by, approved_by, approval_date (YYYY-MM-DD), notes, created_at, updated_at.",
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
