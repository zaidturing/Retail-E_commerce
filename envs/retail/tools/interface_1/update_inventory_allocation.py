import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class UpdateInventoryAllocation(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        allocation_id: str,
        quantity_picked: Optional[int] = None,
        quantity_shipped: Optional[int] = None,
        status: Optional[str] = None
    ) -> str:
        """Update inventory allocation status and quantities."""
        timestamp = "2025-10-01T00:00:00"
        allocations = data.get("inventory_allocations", {})
        inventory = data.get("inventory", {})
        
        valid_statuses = ["allocated", "picked", "partially_shipped", "shipped", "cancelled"]
        
        # Validate required parameters
        if not allocation_id:
            return json.dumps({"error": "allocation_id is required"})
        
        if allocation_id not in allocations:
            return json.dumps({"error": f"Allocation with ID '{allocation_id}' not found"})
        
        allocation = allocations[allocation_id]
        
        if status and status not in valid_statuses:
            return json.dumps({"error": f"Invalid status. Must be one of: {', '.join(valid_statuses)}"})
        
        # Release allocated inventory if cancelled
        if status == "cancelled":
            product_id = allocation.get("product_id")
            warehouse_id = allocation.get("warehouse_id")
            qty_allocated = allocation.get("quantity_allocated", 0)
            
            # Find and update inventory
            for inv_id, inv in inventory.items():
                if inv.get("product_id") == product_id and inv.get("warehouse_id") == warehouse_id:
                    inventory[inv_id]["quantity_allocated"] = inventory[inv_id].get("quantity_allocated", 0) - qty_allocated
                    inventory[inv_id]["updated_at"] = timestamp
                    break
        
        if quantity_picked is not None:
            allocation["quantity_picked"] = quantity_picked
        if quantity_shipped is not None:
            allocation["quantity_shipped"] = quantity_shipped
            
            # Reduce quantity_on_hand when shipped
            product_id = allocation.get("product_id")
            warehouse_id = allocation.get("warehouse_id")
            prev_shipped = allocation.get("quantity_shipped", 0)
            shipped_diff = quantity_shipped - prev_shipped
            
            if shipped_diff > 0:
                for inv_id, inv in inventory.items():
                    if inv.get("product_id") == product_id and inv.get("warehouse_id") == warehouse_id:
                        inventory[inv_id]["quantity_on_hand"] = inventory[inv_id].get("quantity_on_hand", 0) - shipped_diff
                        inventory[inv_id]["quantity_allocated"] = inventory[inv_id].get("quantity_allocated", 0) - shipped_diff
                        inventory[inv_id]["updated_at"] = timestamp
                        break
        
        if status:
            allocation["status"] = status
        
        allocation["updated_at"] = timestamp
        return json.dumps(allocation)
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "update_inventory_allocation",
                "description": "Update inventory allocation status and quantities. Required: allocation_id. Optional: quantity_picked, quantity_shipped, status (enum: 'allocated', 'picked', 'partially_shipped', 'shipped', 'cancelled'). When cancelled, releases allocated inventory. When shipped, reduces inventory quantity_on_hand.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "allocation_id": {"type": "string"},
                        "quantity_picked": {"type": "integer"},
                        "quantity_shipped": {"type": "integer"},
                        "status": {"type": "string", "enum": ["allocated", "picked", "partially_shipped", "shipped", "cancelled"]}
                    },
                    "required": ["allocation_id"]
                }
            }
        }
