import json
from typing import Any, Dict
from tau_bench.envs.tool import Tool

class CreateInventoryRecord(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        product_id: str,
        warehouse_id: str,
        quantity_on_hand: int,
        reorder_level: int,
        reorder_quantity: int
    ) -> str:
        """Initialize inventory records for products in warehouses."""
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        timestamp = "2025-10-01T00:00:00"
        inventory = data.get("inventory", {})
        products = data.get("products", {})
        warehouses = data.get("warehouses", {})
        
        # Validate required parameters
        if not all([product_id, warehouse_id]):
            return json.dumps({"error": "Missing required parameters. Required: product_id, warehouse_id, quantity_on_hand, reorder_level, reorder_quantity"})
        
        if product_id not in products:
            return json.dumps({"error": f"Product with ID '{product_id}' not found"})
        
        if warehouse_id not in warehouses:
            return json.dumps({"error": f"Warehouse with ID '{warehouse_id}' not found"})
        
        # Check for duplicate
        for inv in inventory.values():
            if inv.get("product_id") == product_id and inv.get("warehouse_id") == warehouse_id:
                return json.dumps({"error": f"Inventory record already exists for product '{product_id}' in warehouse '{warehouse_id}'"})
        
        new_inv_id = generate_id(inventory)
        new_inventory = {
            "inventory_id": new_inv_id,
            "product_id": product_id,
            "warehouse_id": warehouse_id,
            "quantity_on_hand": quantity_on_hand,
            "quantity_reserved": 0,
            "quantity_allocated": 0,
            "reorder_level": reorder_level,
            "reorder_quantity": reorder_quantity,
            "last_restocked_date": None,
            "created_at": timestamp,
            "updated_at": timestamp
        }
        
        inventory[new_inv_id] = new_inventory
        return json.dumps(new_inventory)
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "create_inventory_record",
                "description": "Initialize inventory records for products in warehouses. Required: product_id, warehouse_id, quantity_on_hand, reorder_level, reorder_quantity. Automatically initializes quantity_reserved and quantity_allocated to 0.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "product_id": {"type": "string"},
                        "warehouse_id": {"type": "string"},
                        "quantity_on_hand": {"type": "integer"},
                        "reorder_level": {"type": "integer"},
                        "reorder_quantity": {"type": "integer"}
                    },
                    "required": ["product_id", "warehouse_id", "quantity_on_hand", "reorder_level", "reorder_quantity"]
                }
            }
        }
