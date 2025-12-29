import json
from typing import Any, Dict
from tau_bench.envs.tool import Tool

class DiscoverUserEntities(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], filters: Dict[str, Any] = None) -> str:
        """Discover user entities with optional filtering."""
        if not isinstance(data, dict):
            return json.dumps({"success": False, "error": "Invalid data format"})
        
        results = []
        users = data.get("users", {})
        
        for user_id, user_data in users.items():
            if filters:
                match = all(user_data.get(k) == v for k, v in filters.items())
                if match:
                    results.append({**user_data, "user_id": user_id})
            else:
                results.append({**user_data, "user_id": user_id})
        
        return json.dumps({"success": True, "count": len(results), "results": results})
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "discover_user_entities",
                "description": "Discover user entities. Filterable by: user_id, first_name, last_name, email, role (enum: 'system_administrator', 'procurement_manager', 'inventory_manager', 'sales_manager', 'warehouse_staff', 'customer_service', 'finance_officer', 'logistics_coordinator'), phone_number, status (enum: 'active', 'inactive', 'suspended'), created_at, updated_at.",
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
