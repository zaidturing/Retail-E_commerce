import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class ManageUser(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        action: str,
        user_id: Optional[str] = None,
        first_name: Optional[str] = None,
        last_name: Optional[str] = None,
        email: Optional[str] = None,
        role: Optional[str] = None,
        phone_number: Optional[str] = None,
        status: Optional[str] = None,
    ) -> str:
        """Create or update user records."""
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        timestamp = "2025-10-01T00:00:00"
        users = data.get("users", {})
        
        valid_roles = ["system_administrator", "procurement_manager", "inventory_manager",
                      "sales_manager", "warehouse_staff", "customer_service", 
                      "finance_officer", "logistics_coordinator"]
        valid_statuses = ["active", "inactive", "suspended"]
        
        if action == "create":
            if not all([first_name, last_name, email, role]):
                return json.dumps({"error": "Missing required parameters. Required: first_name, last_name, email, role"})
            
            for user in users.values():
                if user.get("email") == email:
                    return json.dumps({"error": f"User with email '{email}' already exists"})
            
            if role not in valid_roles:
                return json.dumps({"error": f"Invalid role. Must be one of: {', '.join(valid_roles)}"})
            
            if status and status not in valid_statuses:
                return json.dumps({"error": f"Invalid status. Must be one of: {', '.join(valid_statuses)}"})
            
            new_user_id = generate_id(users)
            new_user = {
                "user_id": new_user_id,
                "first_name": first_name,
                "last_name": last_name,
                "email": email,
                "role": role,
                "phone_number": phone_number,
                "status": status or "active",
                "created_at": timestamp,
                "updated_at": timestamp
            }
            
            users[new_user_id] = new_user
            return json.dumps(new_user)
        
        elif action == "update":
            if not user_id:
                return json.dumps({"error": "user_id is required for update"})
            
            if user_id not in users:
                return json.dumps({"error": f"User with ID '{user_id}' not found"})
            
            user = users[user_id]
            
            if email and email != user.get("email"):
                for uid, u in users.items():
                    if uid != user_id and u.get("email") == email:
                        return json.dumps({"error": f"User with email '{email}' already exists"})
            
            if role and role not in valid_roles:
                return json.dumps({"error": f"Invalid role. Must be one of: {', '.join(valid_roles)}"})
            
            if status and status not in valid_statuses:
                return json.dumps({"error": f"Invalid status. Must be one of: {', '.join(valid_statuses)}"})
            
            if first_name:
                user["first_name"] = first_name
            if last_name:
                user["last_name"] = last_name
            if email:
                user["email"] = email
            if role:
                user["role"] = role
            if phone_number is not None:
                user["phone_number"] = phone_number
            if status:
                user["status"] = status
            
            user["updated_at"] = timestamp
            return json.dumps(user)
        
        return json.dumps({"error": f"Invalid action '{action}'. Must be 'create' or 'update'"})
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "manage_user",
                "description": "Create or update user records. For create: requires first_name, last_name, email, role. Optional: phone_number, status (enum: 'active', 'inactive', 'suspended'). For update: requires user_id and at least one field to update.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["create", "update"]},
                        "user_id": {"type": "string"},
                        "first_name": {"type": "string"},
                        "last_name": {"type": "string"},
                        "email": {"type": "string"},
                        "role": {"type": "string", "enum": ["system_administrator", "procurement_manager", "inventory_manager", "sales_manager", "warehouse_staff", "customer_service", "finance_officer", "logistics_coordinator"]},
                        "phone_number": {"type": "string"},
                        "status": {"type": "string", "enum": ["active", "inactive", "suspended"]}
                    },
                    "required": ["action"]
                }
            }
        }
