import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class ManageSalesOrder(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        action: str,
        sales_order_id: Optional[str] = None,
        customer_id: Optional[str] = None,
        order_number: Optional[str] = None,
        order_date: Optional[str] = None,
        required_delivery_date: Optional[str] = None,
        total_amount: Optional[float] = None,
        currency: Optional[str] = None,
        payment_status: Optional[str] = None,
        status: Optional[str] = None,
        created_by: Optional[str] = None,
        notes: Optional[str] = None
    ) -> str:
        """Create or update sales order records."""
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        timestamp = "2025-10-01T00:00:00"
        sales_orders = data.get("sales_orders", {})
        customers = data.get("customers", {})
        users = data.get("users", {})
        
        valid_payment_statuses = ["pending", "partial", "paid", "refunded"]
        valid_statuses = ["pending", "confirmed", "processing", "shipped", "delivered", "completed", "cancelled"]
        
        if action == "create":
            if not all([customer_id, order_number, order_date, required_delivery_date, total_amount, currency, created_by]):
                return json.dumps({"error": "Missing required parameters. Required: customer_id, order_number, order_date (YYYY-MM-DD), required_delivery_date (YYYY-MM-DD), total_amount, currency, created_by"})
            
            if customer_id not in customers:
                return json.dumps({"error": f"Customer with ID '{customer_id}' not found"})
            
            if created_by not in users:
                return json.dumps({"error": f"User with ID '{created_by}' not found"})
            
            if payment_status and payment_status not in valid_payment_statuses:
                return json.dumps({"error": f"Invalid payment_status. Must be one of: {', '.join(valid_payment_statuses)}"})
            
            if status and status not in valid_statuses:
                return json.dumps({"error": f"Invalid status. Must be one of: {', '.join(valid_statuses)}"})
            
            new_so_id = generate_id(sales_orders)
            new_so = {
                "sales_order_id": new_so_id,
                "customer_id": customer_id,
                "order_number": order_number,
                "order_date": order_date,
                "required_delivery_date": required_delivery_date,
                "total_amount": total_amount,
                "currency": currency,
                "payment_status": payment_status or "pending",
                "status": status or "pending",
                "created_by": created_by,
                "notes": notes,
                "created_at": timestamp,
                "updated_at": timestamp
            }
            
            sales_orders[new_so_id] = new_so
            return json.dumps(new_so)
        
        elif action == "update":
            if not sales_order_id:
                return json.dumps({"error": "sales_order_id is required for update"})
            
            if sales_order_id not in sales_orders:
                return json.dumps({"error": f"Sales order with ID '{sales_order_id}' not found"})
            
            so = sales_orders[sales_order_id]
            
            if customer_id and customer_id not in customers:
                return json.dumps({"error": f"Customer with ID '{customer_id}' not found"})
            
            if payment_status and payment_status not in valid_payment_statuses:
                return json.dumps({"error": f"Invalid payment_status. Must be one of: {', '.join(valid_payment_statuses)}"})
            
            if status and status not in valid_statuses:
                return json.dumps({"error": f"Invalid status. Must be one of: {', '.join(valid_statuses)}"})
            
            if customer_id:
                so["customer_id"] = customer_id
            if order_number:
                so["order_number"] = order_number
            if order_date:
                so["order_date"] = order_date
            if required_delivery_date:
                so["required_delivery_date"] = required_delivery_date
            if total_amount is not None:
                so["total_amount"] = total_amount
            if currency:
                so["currency"] = currency
            if payment_status:
                so["payment_status"] = payment_status
            if status:
                so["status"] = status
            if notes is not None:
                so["notes"] = notes
            
            so["updated_at"] = timestamp
            return json.dumps(so)
        
        return json.dumps({"error": f"Invalid action '{action}'. Must be 'create' or 'update'"})
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "manage_sales_order",
                "description": "Create or update sales order records. For create: requires customer_id, order_number, order_date (YYYY-MM-DD), required_delivery_date (YYYY-MM-DD), total_amount, currency, created_by. Optional: payment_status (enum: 'pending', 'partial', 'paid', 'refunded'), status (enum: 'pending', 'confirmed', 'processing', 'shipped', 'delivered', 'completed', 'cancelled'), notes. For update: requires sales_order_id and at least one field to update.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["create", "update"]},
                        "sales_order_id": {"type": "string"},
                        "customer_id": {"type": "string"},
                        "order_number": {"type": "string"},
                        "order_date": {"type": "string", "description": "Format: YYYY-MM-DD"},
                        "required_delivery_date": {"type": "string", "description": "Format: YYYY-MM-DD"},
                        "total_amount": {"type": "number"},
                        "currency": {"type": "string"},
                        "payment_status": {"type": "string", "enum": ["pending", "partial", "paid", "refunded"]},
                        "status": {"type": "string", "enum": ["pending", "confirmed", "processing", "shipped", "delivered", "completed", "cancelled"]},
                        "created_by": {"type": "string"},
                        "notes": {"type": "string"}
                    },
                    "required": ["action"]
                }
            }
        }
