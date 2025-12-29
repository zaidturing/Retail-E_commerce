import json
from typing import Any, Dict
from tau_bench.envs.tool import Tool

class DiscoverSupplierEntities(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], filters: Dict[str, Any] = None) -> str:
        """Discover supplier entities with optional filtering."""
        if not isinstance(data, dict):
            return json.dumps({"success": False, "error": "Invalid data format"})
        
        results = []
        suppliers = data.get("suppliers", {})
        
        for supplier_id, supplier_data in suppliers.items():
            if filters:
                match = all(supplier_data.get(k) == v for k, v in filters.items())
                if match:
                    results.append({**supplier_data, "supplier_id": supplier_id})
            else:
                results.append({**supplier_data, "supplier_id": supplier_id})
        
        return json.dumps({"success": True, "count": len(results), "results": results})
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "discover_supplier_entities",
                "description": "Discover supplier entities. Filterable by: supplier_id, name, contact_email, phone_number, address, country, tax_id, payment_terms (enum: 'net_30', 'net_60', 'net_90', 'immediate', 'prepayment'), rating (0.00-5.00), status (enum: 'active', 'inactive', 'pending_approval', 'blacklisted'), created_by, created_at, updated_at.",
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
