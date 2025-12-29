import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class CreateInventoryReservation(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        purchase_order_id: str,
        product_id: str,
        warehouse_id: str,
        quantity_reserved: int,
        reserved_by: str,
        expected_receipt_date: Optional[str] = None
    ) -> str:
        """Create inventory reservation for incoming purchase orders."""
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        timestamp = "2025-10-01T00:00:00"
        reservations = data.get("inventory_reservations", {})
        purchase_orders = data.get("purchase_orders", {})
        products = data.get("products", {})
        warehouses = data.get("warehouses", {})
        inventory = data.get("inventory", {})
        users = data.get("users", {})
        
        # Validate required parameters
        if not all([purchase_order_id, product_id, warehouse_id, reserved_by]):
            return json.dumps({"error": "Missing required parameters. Required: purchase_order_id, product_id, warehouse_id, quantity_reserved, reserved_by"})
        
        if purchase_order_id not in purchase_orders:
            return json.dumps({"error": f"Purchase order with ID '{purchase_order_id}' not found"})
        
        if product_id not in products:
            return json.dumps({"error": f"Product with ID '{product_id}' not found"})
        
        if warehouse_id not in warehouses:
            return json.dumps({"error": f"Warehouse with ID '{warehouse_id}' not found"})
        
        if reserved_by not in users:
            return json.dumps({"error": f"User with ID '{reserved_by}' not found"})
        
        # Find inventory record
        inv_id = None
        for iid, inv in inventory.items():
            if inv.get("product_id") == product_id and inv.get("warehouse_id") == warehouse_id:
                inv_id = iid
                break
        
        if not inv_id:
            return json.dumps({"error": f"No inventory record found for product '{product_id}' in warehouse '{warehouse_id}'"})
        
        new_res_id = generate_id(reservations)
        new_reservation = {
            "reservation_id": new_res_id,
            "purchase_order_id": purchase_order_id,
            "product_id": product_id,
            "warehouse_id": warehouse_id,
            "quantity_reserved": quantity_reserved,
            "quantity_received": 0,
            "status": "reserved",
            "reserved_by": reserved_by,
            "expected_receipt_date": expected_receipt_date,
            "created_at": timestamp,
            "updated_at": timestamp
        }
        
        # Update inventory quantity_reserved
        inventory[inv_id]["quantity_reserved"] = inventory[inv_id].get("quantity_reserved", 0) + quantity_reserved
        inventory[inv_id]["updated_at"] = timestamp
        
        reservations[new_res_id] = new_reservation
        return json.dumps(new_reservation)
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "create_inventory_reservation",
                "description": "Create inventory reservation for incoming purchase orders. Required: purchase_order_id, product_id, warehouse_id, quantity_reserved, reserved_by. Optional: expected_receipt_date (YYYY-MM-DD). Automatically updates inventory.quantity_reserved.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "purchase_order_id": {"type": "string"},
                        "product_id": {"type": "string"},
                        "warehouse_id": {"type": "string"},
                        "quantity_reserved": {"type": "integer"},
                        "reserved_by": {"type": "string"},
                        "expected_receipt_date": {"type": "string", "description": "Format: YYYY-MM-DD"}
                    },
                    "required": ["purchase_order_id", "product_id", "warehouse_id", "quantity_reserved", "reserved_by"]
                }
            }
        }
