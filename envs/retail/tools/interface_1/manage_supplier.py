import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class ManageSupplier(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        action: str,
        supplier_id: Optional[str] = None,
        name: Optional[str] = None,
        contact_email: Optional[str] = None,
        phone_number: Optional[str] = None,
        address: Optional[str] = None,
        city: Optional[str] = None,
        state: Optional[str] = None,
        country: Optional[str] = None,
        postal_code: Optional[str] = None,
        tax_id: Optional[str] = None,
        payment_terms: Optional[str] = None,
        rating: Optional[float] = None,
        status: Optional[str] = None,
        created_by: Optional[str] = None
    ) -> str:
        """Create or update supplier records."""
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        timestamp = "2025-10-01T00:00:00"
        suppliers = data.get("suppliers", {})
        users = data.get("users", {})
        
        valid_payment_terms = ["net_30", "net_60", "net_90", "immediate", "prepayment"]
        valid_statuses = ["active", "inactive", "pending_approval", "blacklisted"]
        
        if action == "create":
            if not all([name, contact_email, country]):
                return json.dumps({"error": "Missing required parameters. Required: name, contact_email, country"})
            
            if created_by and created_by not in users:
                return json.dumps({"error": f"User with ID '{created_by}' not found"})
            
            if payment_terms and payment_terms not in valid_payment_terms:
                return json.dumps({"error": f"Invalid payment_terms. Must be one of: {', '.join(valid_payment_terms)}"})
            
            if status and status not in valid_statuses:
                return json.dumps({"error": f"Invalid status. Must be one of: {', '.join(valid_statuses)}"})
            
            if rating is not None and (rating < 0.0 or rating > 5.0):
                return json.dumps({"error": "Rating must be between 0.00 and 5.00"})
            
            new_supplier_id = generate_id(suppliers)
            new_supplier = {
                "supplier_id": new_supplier_id,
                "name": name,
                "contact_email": contact_email,
                "phone_number": phone_number,
                "address": address,
                "city": city,
                "state": state,
                "country": country,
                "postal_code": postal_code,
                "tax_id": tax_id,
                "payment_terms": payment_terms or "net_30",
                "rating": rating or 0.0,
                "status": status or "pending_approval",
                "created_by": created_by,
                "created_at": timestamp,
                "updated_at": timestamp
            }
            
            suppliers[new_supplier_id] = new_supplier
            return json.dumps(new_supplier)
        
        elif action == "update":
            if not supplier_id:
                return json.dumps({"error": "supplier_id is required for update"})
            
            if supplier_id not in suppliers:
                return json.dumps({"error": f"Supplier with ID '{supplier_id}' not found"})
            
            supplier = suppliers[supplier_id]
            
            if payment_terms and payment_terms not in valid_payment_terms:
                return json.dumps({"error": f"Invalid payment_terms. Must be one of: {', '.join(valid_payment_terms)}"})
            
            if status and status not in valid_statuses:
                return json.dumps({"error": f"Invalid status. Must be one of: {', '.join(valid_statuses)}"})
            
            if rating is not None and (rating < 0.0 or rating > 5.0):
                return json.dumps({"error": "Rating must be between 0.00 and 5.00"})
            
            if name:
                supplier["name"] = name
            if contact_email:
                supplier["contact_email"] = contact_email
            if phone_number is not None:
                supplier["phone_number"] = phone_number
            if address is not None:
                supplier["address"] = address
            if city is not None:
                supplier["city"] = city
            if state is not None:
                supplier["state"] = state
            if country:
                supplier["country"] = country
            if postal_code is not None:
                supplier["postal_code"] = postal_code
            if tax_id is not None:
                supplier["tax_id"] = tax_id
            if payment_terms:
                supplier["payment_terms"] = payment_terms
            if rating is not None:
                supplier["rating"] = rating
            if status:
                supplier["status"] = status
            
            supplier["updated_at"] = timestamp
            return json.dumps(supplier)
        
        return json.dumps({"error": f"Invalid action '{action}'. Must be 'create' or 'update'"})
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "manage_supplier",
                "description": "Create or update supplier records. For create: requires name, contact_email, country. Optional: phone_number, address, city, state, postal_code, tax_id, payment_terms (enum: 'net_30', 'net_60', 'net_90', 'immediate', 'prepayment'), rating (0.00-5.00), status (enum: 'active', 'inactive', 'pending_approval', 'blacklisted'), created_by. For update: requires supplier_id and at least one field to update.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["create", "update"]},
                        "supplier_id": {"type": "string"},
                        "name": {"type": "string"},
                        "contact_email": {"type": "string"},
                        "phone_number": {"type": "string"},
                        "address": {"type": "string"},
                        "city": {"type": "string"},
                        "state": {"type": "string"},
                        "country": {"type": "string"},
                        "postal_code": {"type": "string"},
                        "tax_id": {"type": "string"},
                        "payment_terms": {"type": "string", "enum": ["net_30", "net_60", "net_90", "immediate", "prepayment"]},
                        "rating": {"type": "number"},
                        "status": {"type": "string", "enum": ["active", "inactive", "pending_approval", "blacklisted"]},
                        "created_by": {"type": "string"}
                    },
                    "required": ["action"]
                }
            }
        }
