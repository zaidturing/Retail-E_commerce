import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class CreateCommunicationLog(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        entity_type: str,
        entity_id: str,
        communication_type: str,
        subject: str,
        created_by: str,
        message: Optional[str] = None,
        response: Optional[str] = None,
        status: Optional[str] = None
    ) -> str:
        """Create communication log entries."""
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        timestamp = "2025-10-01T00:00:00"
        comm_logs = data.get("communication_logs", {})
        users = data.get("users", {})
        
        valid_entity_types = ["supplier", "customer"]
        valid_comm_types = ["email", "phone", "in_person", "chat", "other"]
        valid_statuses = ["open", "pending", "resolved", "closed"]
        
        # Validate required parameters
        if not all([entity_type, entity_id, communication_type, subject, created_by]):
            return json.dumps({"error": "Missing required parameters. Required: entity_type, entity_id, communication_type, subject, created_by"})
        
        if entity_type not in valid_entity_types:
            return json.dumps({"error": f"Invalid entity_type. Must be one of: {', '.join(valid_entity_types)}"})
        
        if communication_type not in valid_comm_types:
            return json.dumps({"error": f"Invalid communication_type. Must be one of: {', '.join(valid_comm_types)}"})
        
        if status and status not in valid_statuses:
            return json.dumps({"error": f"Invalid status. Must be one of: {', '.join(valid_statuses)}"})
        
        if created_by not in users:
            return json.dumps({"error": f"User with ID '{created_by}' not found"})
        
        # Validate entity exists
        if entity_type == "supplier" and entity_id not in data.get("suppliers", {}):
            return json.dumps({"error": f"Supplier with ID '{entity_id}' not found"})
        elif entity_type == "customer" and entity_id not in data.get("customers", {}):
            return json.dumps({"error": f"Customer with ID '{entity_id}' not found"})
        
        new_log_id = generate_id(comm_logs)
        new_log = {
            "communication_log_id": new_log_id,
            "entity_type": entity_type,
            "entity_id": entity_id,
            "communication_type": communication_type,
            "subject": subject,
            "message": message,
            "response": response,
            "status": status or "open",
            "created_by": created_by,
            "created_at": timestamp,
            "updated_at": timestamp
        }
        
        comm_logs[new_log_id] = new_log
        return json.dumps(new_log)
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "create_communication_log",
                "description": "Create communication log entries to track interactions with suppliers or customers. Required: entity_type (enum: 'supplier', 'customer'), entity_id, communication_type (enum: 'email', 'phone', 'in_person', 'chat', 'other'), subject, created_by. Optional: message, response, status (enum: 'open', 'pending', 'resolved', 'closed').",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "entity_type": {"type": "string", "enum": ["supplier", "customer"]},
                        "entity_id": {"type": "string"},
                        "communication_type": {"type": "string", "enum": ["email", "phone", "in_person", "chat", "other"]},
                        "subject": {"type": "string"},
                        "message": {"type": "string"},
                        "response": {"type": "string"},
                        "status": {"type": "string", "enum": ["open", "pending", "resolved", "closed"]},
                        "created_by": {"type": "string"}
                    },
                    "required": ["entity_type", "entity_id", "communication_type", "subject", "created_by"]
                }
            }
        }
