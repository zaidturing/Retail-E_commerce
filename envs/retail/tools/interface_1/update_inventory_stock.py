import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class UpdateInventoryStock(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        inventory_id: str,
        quantity_adjustment: int,
        adjustment_type: str,
        reason: str,
        adjusted_by: str
    ) -> str:
        """Adjust inventory stock levels (restock, damage, loss, correction)."""
        timestamp = "2025-10-01T00:00:00"
        inventory = data.get("inventory", {})
        users = data.get("users", {})
        
        valid_adjustment_types = ["restock", "damage", "loss", "correction", "return"]
        
        # Validate required parameters
        if not all([inventory_id, reason, adjusted_by]):
            return json.dumps({"error": "Missing required parameters. Required: inventory_id, quantity_adjustment, adjustment_type, reason, adjusted_by"})
        
        if inventory_id not in inventory:
            return json.dumps({"error": f"Inventory record with ID '{inventory_id}' not found"})
        
        if adjusted_by not in users:
            return json.dumps({"error": f"User with ID '{adjusted_by}' not found"})
        
        if adjustment_type not in valid_adjustment_types:
            return json.dumps({"error": f"Invalid adjustment_type. Must be one of: {', '.join(valid_adjustment_types)}"})
        
        inv_record = inventory[inventory_id]
        current_qty = inv_record.get("quantity_on_hand", 0)
        new_qty = current_qty + quantity_adjustment
        
        if new_qty < 0:
            return json.dumps({"error": f"Adjustment would result in negative inventory. Current: {current_qty}, Adjustment: {quantity_adjustment}"})
        
        # Update inventory
        inventory[inventory_id]["quantity_on_hand"] = new_qty
        if adjustment_type == "restock":
            inventory[inventory_id]["last_restocked_date"] = timestamp[:10]  # YYYY-MM-DD
        inventory[inventory_id]["updated_at"] = timestamp
        
        return json.dumps(inventory[inventory_id])
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "update_inventory_stock",
                "description": "Adjust inventory stock levels for various reasons. Required: inventory_id, quantity_adjustment (positive for increases, negative for decreases), adjustment_type (enum: 'restock', 'damage', 'loss', 'correction', 'return'), reason, adjusted_by. Updates quantity_on_hand and last_restocked_date (if restock).",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "inventory_id": {"type": "string"},
                        "quantity_adjustment": {"type": "integer", "description": "Positive for increases, negative for decreases"},
                        "adjustment_type": {"type": "string", "enum": ["restock", "damage", "loss", "correction", "return"]},
                        "reason": {"type": "string"},
                        "adjusted_by": {"type": "string"}
                    },
                    "required": ["inventory_id", "quantity_adjustment", "adjustment_type", "reason", "adjusted_by"]
                }
            }
        }
