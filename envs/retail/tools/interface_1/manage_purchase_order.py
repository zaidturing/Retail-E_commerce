import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class ManagePurchaseOrder(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        action: str,
        purchase_order_id: Optional[str] = None,
        supplier_id: Optional[str] = None,
        order_number: Optional[str] = None,
        order_date: Optional[str] = None,
        expected_delivery_date: Optional[str] = None,
        total_amount: Optional[float] = None,
        currency: Optional[str] = None,
        status: Optional[str] = None,
        created_by: Optional[str] = None,
        approved_by: Optional[str] = None,
        approval_date: Optional[str] = None,
        notes: Optional[str] = None
    ) -> str:
        """Create or update purchase order records."""
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        timestamp = "2025-10-01T00:00:00"
        purchase_orders = data.get("purchase_orders", {})
        suppliers = data.get("suppliers", {})
        users = data.get("users", {})
        
        valid_statuses = ["pending", "approved", "rejected", "in_transit", "received", "cancelled"]
        
        if action == "create":
            if not all([supplier_id, order_number, order_date, expected_delivery_date, total_amount, currency, created_by]):
                return json.dumps({"error": "Missing required parameters. Required: supplier_id, order_number, order_date (YYYY-MM-DD), expected_delivery_date (YYYY-MM-DD), total_amount, currency, created_by"})
            
            if supplier_id not in suppliers:
                return json.dumps({"error": f"Supplier with ID '{supplier_id}' not found"})
            
            if created_by not in users:
                return json.dumps({"error": f"User with ID '{created_by}' not found"})
            
            if approved_by and approved_by not in users:
                return json.dumps({"error": f"Approver with ID '{approved_by}' not found"})
            
            if status and status not in valid_statuses:
                return json.dumps({"error": f"Invalid status. Must be one of: {', '.join(valid_statuses)}"})
            
            new_po_id = generate_id(purchase_orders)
            new_po = {
                "purchase_order_id": new_po_id,
                "supplier_id": supplier_id,
                "order_number": order_number,
                "order_date": order_date,
                "expected_delivery_date": expected_delivery_date,
                "total_amount": total_amount,
                "currency": currency,
                "status": status or "pending",
                "created_by": created_by,
                "approved_by": approved_by,
                "approval_date": approval_date,
                "notes": notes,
                "created_at": timestamp,
                "updated_at": timestamp
            }
            
            purchase_orders[new_po_id] = new_po
            return json.dumps(new_po)
        
        elif action == "update":
            if not purchase_order_id:
                return json.dumps({"error": "purchase_order_id is required for update"})
            
            if purchase_order_id not in purchase_orders:
                return json.dumps({"error": f"Purchase order with ID '{purchase_order_id}' not found"})
            
            po = purchase_orders[purchase_order_id]
            
            if supplier_id and supplier_id not in suppliers:
                return json.dumps({"error": f"Supplier with ID '{supplier_id}' not found"})
            
            if approved_by and approved_by not in users:
                return json.dumps({"error": f"Approver with ID '{approved_by}' not found"})
            
            if status and status not in valid_statuses:
                return json.dumps({"error": f"Invalid status. Must be one of: {', '.join(valid_statuses)}"})
            
            if supplier_id:
                po["supplier_id"] = supplier_id
            if order_number:
                po["order_number"] = order_number
            if order_date:
                po["order_date"] = order_date
            if expected_delivery_date:
                po["expected_delivery_date"] = expected_delivery_date
            if total_amount is not None:
                po["total_amount"] = total_amount
            if currency:
                po["currency"] = currency
            if status:
                po["status"] = status
            if approved_by is not None:
                po["approved_by"] = approved_by
            if approval_date is not None:
                po["approval_date"] = approval_date
            if notes is not None:
                po["notes"] = notes
            
            po["updated_at"] = timestamp
            return json.dumps(po)
        
        return json.dumps({"error": f"Invalid action '{action}'. Must be 'create' or 'update'"})
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "manage_purchase_order",
                "description": "Create or update purchase order records. For create: requires supplier_id, order_number, order_date (YYYY-MM-DD), expected_delivery_date (YYYY-MM-DD), total_amount, currency, created_by. Optional: status (enum: 'pending', 'approved', 'rejected', 'in_transit', 'received', 'cancelled'), approved_by, approval_date (YYYY-MM-DD), notes. For update: requires purchase_order_id and at least one field to update.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["create", "update"]},
                        "purchase_order_id": {"type": "string"},
                        "supplier_id": {"type": "string"},
                        "order_number": {"type": "string"},
                        "order_date": {"type": "string", "description": "Format: YYYY-MM-DD"},
                        "expected_delivery_date": {"type": "string", "description": "Format: YYYY-MM-DD"},
                        "total_amount": {"type": "number"},
                        "currency": {"type": "string"},
                        "status": {"type": "string", "enum": ["pending", "approved", "rejected", "in_transit", "received", "cancelled"]},
                        "created_by": {"type": "string"},
                        "approved_by": {"type": "string"},
                        "approval_date": {"type": "string", "description": "Format: YYYY-MM-DD"},
                        "notes": {"type": "string"}
                    },
                    "required": ["action"]
                }
            }
        }
