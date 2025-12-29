import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class ManageShipping(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        action: str,
        shipping_id: Optional[str] = None,
        sales_order_id: Optional[str] = None,
        tracking_number: Optional[str] = None,
        carrier: Optional[str] = None,
        shipping_method: Optional[str] = None,
        shipping_address: Optional[str] = None,
        city: Optional[str] = None,
        state: Optional[str] = None,
        country: Optional[str] = None,
        postal_code: Optional[str] = None,
        shipped_date: Optional[str] = None,
        estimated_delivery_date: Optional[str] = None,
        actual_delivery_date: Optional[str] = None,
        status: Optional[str] = None,
        shipping_cost: Optional[float] = None,
        created_by: Optional[str] = None
    ) -> str:
        """Create or update shipping records."""
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        timestamp = "2025-10-01T00:00:00"
        shipping = data.get("shipping", {})
        sales_orders = data.get("sales_orders", {})
        users = data.get("users", {})
        
        valid_carriers = ["fedex", "ups", "dhl", "usps", "local_courier", "other"]
        valid_shipping_methods = ["standard", "express", "overnight", "two_day"]
        valid_statuses = ["pending", "picked", "packed", "in_transit", "out_for_delivery", "delivered", "failed", "returned"]
        
        if action == "create":
            if not all([sales_order_id, tracking_number, carrier, shipping_method, shipping_address, city, country, postal_code, created_by]):
                return json.dumps({"error": "Missing required parameters. Required: sales_order_id, tracking_number, carrier, shipping_method, shipping_address, city, country, postal_code, created_by"})
            
            if sales_order_id not in sales_orders:
                return json.dumps({"error": f"Sales order with ID '{sales_order_id}' not found"})
            
            if created_by not in users:
                return json.dumps({"error": f"User with ID '{created_by}' not found"})
            
            if carrier not in valid_carriers:
                return json.dumps({"error": f"Invalid carrier. Must be one of: {', '.join(valid_carriers)}"})
            
            if shipping_method not in valid_shipping_methods:
                return json.dumps({"error": f"Invalid shipping_method. Must be one of: {', '.join(valid_shipping_methods)}"})
            
            if status and status not in valid_statuses:
                return json.dumps({"error": f"Invalid status. Must be one of: {', '.join(valid_statuses)}"})
            
            new_shipping_id = generate_id(shipping)
            new_shipping = {
                "shipping_id": new_shipping_id,
                "sales_order_id": sales_order_id,
                "tracking_number": tracking_number,
                "carrier": carrier,
                "shipping_method": shipping_method,
                "shipping_address": shipping_address,
                "city": city,
                "state": state,
                "country": country,
                "postal_code": postal_code,
                "shipped_date": shipped_date,
                "estimated_delivery_date": estimated_delivery_date,
                "actual_delivery_date": actual_delivery_date,
                "status": status or "pending",
                "shipping_cost": shipping_cost,
                "created_by": created_by,
                "created_at": timestamp,
                "updated_at": timestamp
            }
            
            shipping[new_shipping_id] = new_shipping
            return json.dumps(new_shipping)
        
        elif action == "update":
            if not shipping_id:
                return json.dumps({"error": "shipping_id is required for update"})
            
            if shipping_id not in shipping:
                return json.dumps({"error": f"Shipping record with ID '{shipping_id}' not found"})
            
            ship = shipping[shipping_id]
            
            if sales_order_id and sales_order_id not in sales_orders:
                return json.dumps({"error": f"Sales order with ID '{sales_order_id}' not found"})
            
            if carrier and carrier not in valid_carriers:
                return json.dumps({"error": f"Invalid carrier. Must be one of: {', '.join(valid_carriers)}"})
            
            if shipping_method and shipping_method not in valid_shipping_methods:
                return json.dumps({"error": f"Invalid shipping_method. Must be one of: {', '.join(valid_shipping_methods)}"})
            
            if status and status not in valid_statuses:
                return json.dumps({"error": f"Invalid status. Must be one of: {', '.join(valid_statuses)}"})
            
            if sales_order_id:
                ship["sales_order_id"] = sales_order_id
            if tracking_number:
                ship["tracking_number"] = tracking_number
            if carrier:
                ship["carrier"] = carrier
            if shipping_method:
                ship["shipping_method"] = shipping_method
            if shipping_address:
                ship["shipping_address"] = shipping_address
            if city:
                ship["city"] = city
            if state is not None:
                ship["state"] = state
            if country:
                ship["country"] = country
            if postal_code:
                ship["postal_code"] = postal_code
            if shipped_date is not None:
                ship["shipped_date"] = shipped_date
            if estimated_delivery_date is not None:
                ship["estimated_delivery_date"] = estimated_delivery_date
            if actual_delivery_date is not None:
                ship["actual_delivery_date"] = actual_delivery_date
            if status:
                ship["status"] = status
            if shipping_cost is not None:
                ship["shipping_cost"] = shipping_cost
            
            ship["updated_at"] = timestamp
            return json.dumps(ship)
        
        return json.dumps({"error": f"Invalid action '{action}'. Must be 'create' or 'update'"})
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "manage_shipping",
                "description": "Create or update shipping records. For create: requires sales_order_id, tracking_number, carrier (enum: 'fedex', 'ups', 'dhl', 'usps', 'local_courier', 'other'), shipping_method (enum: 'standard', 'express', 'overnight', 'two_day'), shipping_address, city, country, postal_code, created_by. Optional: state, shipped_date (YYYY-MM-DD), estimated_delivery_date (YYYY-MM-DD), actual_delivery_date (YYYY-MM-DD), status (enum: 'pending', 'picked', 'packed', 'in_transit', 'out_for_delivery', 'delivered', 'failed', 'returned'), shipping_cost. For update: requires shipping_id and at least one field to update.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["create", "update"]},
                        "shipping_id": {"type": "string"},
                        "sales_order_id": {"type": "string"},
                        "tracking_number": {"type": "string"},
                        "carrier": {"type": "string", "enum": ["fedex", "ups", "dhl", "usps", "local_courier", "other"]},
                        "shipping_method": {"type": "string", "enum": ["standard", "express", "overnight", "two_day"]},
                        "shipping_address": {"type": "string"},
                        "city": {"type": "string"},
                        "state": {"type": "string"},
                        "country": {"type": "string"},
                        "postal_code": {"type": "string"},
                        "shipped_date": {"type": "string", "description": "Format: YYYY-MM-DD"},
                        "estimated_delivery_date": {"type": "string", "description": "Format: YYYY-MM-DD"},
                        "actual_delivery_date": {"type": "string", "description": "Format: YYYY-MM-DD"},
                        "status": {"type": "string", "enum": ["pending", "picked", "packed", "in_transit", "out_for_delivery", "delivered", "failed", "returned"]},
                        "shipping_cost": {"type": "number"},
                        "created_by": {"type": "string"}
                    },
                    "required": ["action"]
                }
            }
        }
