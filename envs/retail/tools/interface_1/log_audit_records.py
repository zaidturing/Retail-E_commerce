import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class LogAuditRecords(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        table_name: str,
        record_id: str,
        action: str,
        performed_by: str,
        changes: Optional[str] = None,
        reason: Optional[str] = None
    ) -> str:
        """Create audit trail records for data changes."""
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        timestamp = "2025-10-01T00:00:00"
        audit_records = data.get("audit_records", {})
        users = data.get("users", {})
        
        valid_actions = ["create", "update", "delete", "approve", "reject", "cancel"]
        
        # Validate required parameters
        if not all([table_name, record_id, action, performed_by]):
            return json.dumps({"error": "Missing required parameters. Required: table_name, record_id, action, performed_by"})
        
        if action not in valid_actions:
            return json.dumps({"error": f"Invalid action. Must be one of: {', '.join(valid_actions)}"})
        
        if performed_by not in users:
            return json.dumps({"error": f"User with ID '{performed_by}' not found"})
        
        new_audit_id = generate_id(audit_records)
        new_audit = {
            "audit_record_id": new_audit_id,
            "table_name": table_name,
            "record_id": record_id,
            "action": action,
            "performed_by": performed_by,
            "changes": changes,
            "reason": reason,
            "created_at": timestamp
        }
        
        audit_records[new_audit_id] = new_audit
        return json.dumps(new_audit)
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "log_audit_records",
                "description": "Create audit trail records to track all data changes in the system. Required: table_name, record_id, action (enum: 'create', 'update', 'delete', 'approve', 'reject', 'cancel'), performed_by. Optional: changes (JSON string describing changes), reason.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "table_name": {"type": "string"},
                        "record_id": {"type": "string"},
                        "action": {"type": "string", "enum": ["create", "update", "delete", "approve", "reject", "cancel"]},
                        "performed_by": {"type": "string"},
                        "changes": {"type": "string"},
                        "reason": {"type": "string"}
                    },
                    "required": ["table_name", "record_id", "action", "performed_by"]
                }
            }
        }
