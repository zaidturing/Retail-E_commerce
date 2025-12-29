import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class CreatePaymentTransaction(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        sales_order_id: str,
        payment_method: str,
        amount: float,
        currency: str,
        processed_by: str,
        transaction_reference: Optional[str] = None,
        status: Optional[str] = None
    ) -> str:
        """Process payment transactions for sales orders."""
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        timestamp = "2025-10-01T00:00:00"
        payment_transactions = data.get("payment_transactions", {})
        sales_orders = data.get("sales_orders", {})
        users = data.get("users", {})
        
        valid_payment_methods = ["credit_card", "debit_card", "bank_transfer", "paypal", "cash", "check", "other"]
        valid_statuses = ["pending", "completed", "failed", "refunded"]
        
        # Validate required parameters
        if not all([sales_order_id, payment_method, amount, currency, processed_by]):
            return json.dumps({"error": "Missing required parameters. Required: sales_order_id, payment_method, amount, currency, processed_by"})
        
        if sales_order_id not in sales_orders:
            return json.dumps({"error": f"Sales order with ID '{sales_order_id}' not found"})
        
        if processed_by not in users:
            return json.dumps({"error": f"User with ID '{processed_by}' not found"})
        
        if payment_method not in valid_payment_methods:
            return json.dumps({"error": f"Invalid payment_method. Must be one of: {', '.join(valid_payment_methods)}"})
        
        if status and status not in valid_statuses:
            return json.dumps({"error": f"Invalid status. Must be one of: {', '.join(valid_statuses)}"})
        
        new_payment_id = generate_id(payment_transactions)
        new_payment = {
            "payment_transaction_id": new_payment_id,
            "sales_order_id": sales_order_id,
            "payment_method": payment_method,
            "amount": amount,
            "currency": currency,
            "transaction_reference": transaction_reference,
            "status": status or "completed",
            "processed_by": processed_by,
            "payment_date": timestamp,
            "created_at": timestamp
        }
        
        payment_transactions[new_payment_id] = new_payment
        return json.dumps(new_payment)
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "create_payment_transaction",
                "description": "Process payment transactions for sales orders. Required: sales_order_id, payment_method (enum: 'credit_card', 'debit_card', 'bank_transfer', 'paypal', 'cash', 'check', 'other'), amount, currency, processed_by. Optional: transaction_reference, status (enum: 'pending', 'completed', 'failed', 'refunded').",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "sales_order_id": {"type": "string"},
                        "payment_method": {"type": "string", "enum": ["credit_card", "debit_card", "bank_transfer", "paypal", "cash", "check", "other"]},
                        "amount": {"type": "number"},
                        "currency": {"type": "string"},
                        "transaction_reference": {"type": "string"},
                        "status": {"type": "string", "enum": ["pending", "completed", "failed", "refunded"]},
                        "processed_by": {"type": "string"}
                    },
                    "required": ["sales_order_id", "payment_method", "amount", "currency", "processed_by"]
                }
            }
        }
