import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class CreateFinancialRecord(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        transaction_type: str,
        amount: float,
        currency: str,
        entity_type: str,
        entity_id: str,
        recorded_by: str,
        description: Optional[str] = None,
        account_code: Optional[str] = None
    ) -> str:
        """Create financial records for transactions."""
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        timestamp = "2025-10-01T00:00:00"
        financial_records = data.get("financial_records", {})
        users = data.get("users", {})
        
        valid_transaction_types = ["revenue", "expense", "refund", "payment", "receivable", "payable"]
        valid_entity_types = ["supplier", "customer", "purchase_order", "sales_order"]
        
        # Validate required parameters
        if not all([transaction_type, amount, currency, entity_type, entity_id, recorded_by]):
            return json.dumps({"error": "Missing required parameters. Required: transaction_type, amount, currency, entity_type, entity_id, recorded_by"})
        
        if transaction_type not in valid_transaction_types:
            return json.dumps({"error": f"Invalid transaction_type. Must be one of: {', '.join(valid_transaction_types)}"})
        
        if entity_type not in valid_entity_types:
            return json.dumps({"error": f"Invalid entity_type. Must be one of: {', '.join(valid_entity_types)}"})
        
        if recorded_by not in users:
            return json.dumps({"error": f"User with ID '{recorded_by}' not found"})
        
        # Validate entity exists
        if entity_type == "supplier" and entity_id not in data.get("suppliers", {}):
            return json.dumps({"error": f"Supplier with ID '{entity_id}' not found"})
        elif entity_type == "customer" and entity_id not in data.get("customers", {}):
            return json.dumps({"error": f"Customer with ID '{entity_id}' not found"})
        elif entity_type == "purchase_order" and entity_id not in data.get("purchase_orders", {}):
            return json.dumps({"error": f"Purchase order with ID '{entity_id}' not found"})
        elif entity_type == "sales_order" and entity_id not in data.get("sales_orders", {}):
            return json.dumps({"error": f"Sales order with ID '{entity_id}' not found"})
        
        new_fin_id = generate_id(financial_records)
        new_financial = {
            "financial_record_id": new_fin_id,
            "transaction_type": transaction_type,
            "amount": amount,
            "currency": currency,
            "entity_type": entity_type,
            "entity_id": entity_id,
            "description": description,
            "account_code": account_code,
            "recorded_by": recorded_by,
            "created_at": timestamp
        }
        
        financial_records[new_fin_id] = new_financial
        return json.dumps(new_financial)
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "create_financial_record",
                "description": "Create financial records for tracking transactions. Required: transaction_type (enum: 'revenue', 'expense', 'refund', 'payment', 'receivable', 'payable'), amount, currency, entity_type (enum: 'supplier', 'customer', 'purchase_order', 'sales_order'), entity_id, recorded_by. Optional: description, account_code.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "transaction_type": {"type": "string", "enum": ["revenue", "expense", "refund", "payment", "receivable", "payable"]},
                        "amount": {"type": "number"},
                        "currency": {"type": "string"},
                        "entity_type": {"type": "string", "enum": ["supplier", "customer", "purchase_order", "sales_order"]},
                        "entity_id": {"type": "string"},
                        "description": {"type": "string"},
                        "account_code": {"type": "string"},
                        "recorded_by": {"type": "string"}
                    },
                    "required": ["transaction_type", "amount", "currency", "entity_type", "entity_id", "recorded_by"]
                }
            }
        }
