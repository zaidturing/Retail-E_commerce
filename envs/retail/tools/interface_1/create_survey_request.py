import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class CreateSurveyRequest(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        customer_id: str,
        sales_order_id: str,
        survey_type: str,
        sent_by: str,
        sent_date: Optional[str] = None
    ) -> str:
        """Create survey requests for customer feedback."""
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        timestamp = "2025-10-01T00:00:00"
        survey_requests = data.get("survey_requests", {})
        customers = data.get("customers", {})
        sales_orders = data.get("sales_orders", {})
        users = data.get("users", {})
        
        valid_survey_types = ["product_satisfaction", "delivery_experience", "customer_service", "nps", "general_feedback"]
        
        # Validate required parameters
        if not all([customer_id, sales_order_id, survey_type, sent_by]):
            return json.dumps({"error": "Missing required parameters. Required: customer_id, sales_order_id, survey_type, sent_by"})
        
        if customer_id not in customers:
            return json.dumps({"error": f"Customer with ID '{customer_id}' not found"})
        
        if sales_order_id not in sales_orders:
            return json.dumps({"error": f"Sales order with ID '{sales_order_id}' not found"})
        
        if sent_by not in users:
            return json.dumps({"error": f"User with ID '{sent_by}' not found"})
        
        if survey_type not in valid_survey_types:
            return json.dumps({"error": f"Invalid survey_type. Must be one of: {', '.join(valid_survey_types)}"})
        
        new_survey_id = generate_id(survey_requests)
        new_survey = {
            "survey_request_id": new_survey_id,
            "customer_id": customer_id,
            "sales_order_id": sales_order_id,
            "survey_type": survey_type,
            "sent_date": sent_date or timestamp[:10],
            "response_date": None,
            "status": "sent",
            "sent_by": sent_by,
            "created_at": timestamp
        }
        
        survey_requests[new_survey_id] = new_survey
        return json.dumps(new_survey)
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "create_survey_request",
                "description": "Create survey requests for customer feedback. Required: customer_id, sales_order_id, survey_type (enum: 'product_satisfaction', 'delivery_experience', 'customer_service', 'nps', 'general_feedback'), sent_by. Optional: sent_date (YYYY-MM-DD). Automatically sets status to 'sent'.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "customer_id": {"type": "string"},
                        "sales_order_id": {"type": "string"},
                        "survey_type": {"type": "string", "enum": ["product_satisfaction", "delivery_experience", "customer_service", "nps", "general_feedback"]},
                        "sent_date": {"type": "string", "description": "Format: YYYY-MM-DD"},
                        "sent_by": {"type": "string"}
                    },
                    "required": ["customer_id", "sales_order_id", "survey_type", "sent_by"]
                }
            }
        }
