import json
from typing import Any, Dict
from tau_bench.envs.tool import Tool

class CreateInventoryAllocation(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        sales_order_id: str,
        product_id: str,
        warehouse_id: str,
        quantity_allocated: int,
        allocated_by: str
    ) -> str:
        """Allocate inventory for sales orders."""
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        timestamp = "2025-10-01T00:00:00"
        allocations = data.get("inventory_allocations", {})
        sales_orders = data.get("sales_orders", {})
        products = data.get("products", {})
        warehouses = data.get("warehouses", {})
        inventory = data.get("inventory", {})
        users = data.get("users", {})
        
        # Validate required parameters
        if not all([sales_order_id, product_id, warehouse_id, allocated_by]):
            return json.dumps({"error": "Missing required parameters. Required: sales_order_id, product_id, warehouse_id, quantity_allocated, allocated_by"})
        
        if sales_order_id not in sales_orders:
            return json.dumps({"error": f"Sales order with ID '{sales_order_id}' not found"})
        
        if product_id not in products:
            return json.dumps({"error": f"Product with ID '{product_id}' not found"})
        
        if warehouse_id not in warehouses:
            return json.dumps({"error": f"Warehouse with ID '{warehouse_id}' not found"})
        
        if allocated_by not in users:
            return json.dumps({"error": f"User with ID '{allocated_by}' not found"})
        
        # Find inventory record
        inv_id = None
        for iid, inv in inventory.items():
            if inv.get("product_id") == product_id and inv.get("warehouse_id") == warehouse_id:
                inv_id = iid
                break
        
        if not inv_id:
            return json.dumps({"error": f"No inventory record found for product '{product_id}' in warehouse '{warehouse_id}'"})
        
        # Check available quantity
        inv_record = inventory[inv_id]
        available = inv_record.get("quantity_on_hand", 0) - inv_record.get("quantity_allocated", 0)
        if available < quantity_allocated:
            return json.dumps({"error": f"Insufficient inventory. Available: {available}, Requested: {quantity_allocated}"})
        
        new_alloc_id = generate_id(allocations)
        new_allocation = {
            "allocation_id": new_alloc_id,
            "sales_order_id": sales_order_id,
            "product_id": product_id,
            "warehouse_id": warehouse_id,
            "quantity_allocated": quantity_allocated,
            "quantity_picked": 0,
            "quantity_shipped": 0,
            "status": "allocated",
            "allocated_by": allocated_by,
            "created_at": timestamp,
            "updated_at": timestamp
        }
        
        # Update inventory quantity_allocated
        inventory[inv_id]["quantity_allocated"] = inventory[inv_id].get("quantity_allocated", 0) + quantity_allocated
        inventory[inv_id]["updated_at"] = timestamp
        
        allocations[new_alloc_id] = new_allocation
        return json.dumps(new_allocation)
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "create_inventory_allocation",
                "description": "Allocate inventory for sales orders. Required: sales_order_id, product_id, warehouse_id, quantity_allocated, allocated_by. Validates sufficient available inventory and automatically updates inventory.quantity_allocated.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "sales_order_id": {"type": "string"},
                        "product_id": {"type": "string"},
                        "warehouse_id": {"type": "string"},
                        "quantity_allocated": {"type": "integer"},
                        "allocated_by": {"type": "string"}
                    },
                    "required": ["sales_order_id", "product_id", "warehouse_id", "quantity_allocated", "allocated_by"]
                }
            }
        }
