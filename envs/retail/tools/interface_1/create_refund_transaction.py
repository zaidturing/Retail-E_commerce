import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class CreateRefundTransaction(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        sales_order_id: str,
        refund_amount: float,
        currency: str,
        refund_method: str,
        processed_by: str,
        reason: Optional[str] = None,
        transaction_reference: Optional[str] = None
    ) -> str:
        """Process refund transactions."""
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        timestamp = "2025-10-01T00:00:00"
        payment_transactions = data.get("payment_transactions", {})
        sales_orders = data.get("sales_orders", {})
        users = data.get("users", {})
        
        valid_refund_methods = ["credit_card", "debit_card", "bank_transfer", "paypal", "cash", "check", "store_credit", "other"]
        
        # Validate required parameters
        if not all([sales_order_id, refund_amount, currency, refund_method, processed_by]):
            return json.dumps({"error": "Missing required parameters. Required: sales_order_id, refund_amount, currency, refund_method, processed_by"})
        
        if sales_order_id not in sales_orders:
            return json.dumps({"error": f"Sales order with ID '{sales_order_id}' not found"})
        
        if processed_by not in users:
            return json.dumps({"error": f"User with ID '{processed_by}' not found"})
        
        if refund_method not in valid_refund_methods:
            return json.dumps({"error": f"Invalid refund_method. Must be one of: {', '.join(valid_refund_methods)}"})
        
        new_refund_id = generate_id(payment_transactions)
        new_refund = {
            "payment_transaction_id": new_refund_id,
            "sales_order_id": sales_order_id,
            "payment_method": refund_method,
            "amount": -refund_amount,  # Negative amount for refund
            "currency": currency,
            "transaction_reference": transaction_reference,
            "status": "refunded",
            "processed_by": processed_by,
            "payment_date": timestamp,
            "created_at": timestamp,
            "refund_reason": reason
        }
        
        payment_transactions[new_refund_id] = new_refund
        return json.dumps(new_refund)
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "create_refund_transaction",
                "description": "Process refund transactions for sales orders. Required: sales_order_id, refund_amount, currency, refund_method (enum: 'credit_card', 'debit_card', 'bank_transfer', 'paypal', 'cash', 'check', 'store_credit', 'other'), processed_by. Optional: reason, transaction_reference.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "sales_order_id": {"type": "string"},
                        "refund_amount": {"type": "number"},
                        "currency": {"type": "string"},
                        "refund_method": {"type": "string", "enum": ["credit_card", "debit_card", "bank_transfer", "paypal", "cash", "check", "store_credit", "other"]},
                        "reason": {"type": "string"},
                        "transaction_reference": {"type": "string"},
                        "processed_by": {"type": "string"}
                    },
                    "required": ["sales_order_id", "refund_amount", "currency", "refund_method", "processed_by"]
                }
            }
        }
