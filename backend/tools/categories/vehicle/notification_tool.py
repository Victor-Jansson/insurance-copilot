import hashlib
import random
import datetime
from typing import Dict, Any, List
from ...base.tool import BaseTool

class NotificationTool(BaseTool):
    def __init__(self):
        super().__init__()
        self.config = {
            "name": "notificationTool",
            "description": "Send notifications to clients about their roadside assistance status",
            "shortDescription": "Sending client notifications",
            "schema": {
                "type": "object",
                "properties": {
                    "clientId": {
                        "type": "string",
                        "description": "Client ID or policy number"
                    },
                    "phoneNumber": {
                        "type": "string",
                        "description": "Client's phone number for notifications"
                    },
                    "notificationType": {
                        "type": "string",
                        "enum": ["claim_status", "service_dispatch", "eta_update", "arrival_confirmation", "custom"],
                        "description": "Type of notification to send"
                    },
                    "serviceId": {
                        "type": "string",
                        "description": "ID of the service or claim being referenced"
                    },
                    "customMessage": {
                        "type": "string",
                        "description": "Custom message content (for custom notification type)"
                    },
                    "eta": {
                        "type": "string",
                        "description": "Estimated time of arrival (for service_dispatch and eta_update types)"
                    },
                    "serviceType": {
                        "type": "string",
                        "description": "Type of service being provided (tow truck, repair, etc.)"
                    },
                    "providerName": {
                        "type": "string",
                        "description": "Name of the service provider"
                    },
                    "claimStatus": {
                        "type": "string",
                        "enum": ["approved", "pending", "denied"],
                        "description": "Status of the claim (for claim_status type)"
                    }
                },
                "required": ["notificationType"]
            }
        }
        
        # Store sent notifications (in a real app, this would be in a database)
        self.notifications = {}

    async def execute(self, content: Dict[str, Any]) -> Dict[str, Any]:
        notification_type = content.get("notificationType", "")
        client_id = content.get("clientId", "")
        phone_number = content.get("phoneNumber", "")
        service_id = content.get("serviceId", "")
        custom_message = content.get("customMessage", "")
        eta = content.get("eta", "")
        service_type = content.get("serviceType", "")
        provider_name = content.get("providerName", "")
        claim_status = content.get("claimStatus", "")
        
        # Generate a notification ID
        notification_id = f"NOTIF-{random.randint(100000, 999999)}"
        
        # Get current timestamp
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Generate message based on notification type
        message = self._generate_message(
            notification_type, 
            client_id, 
            service_id, 
            custom_message, 
            eta, 
            service_type, 
            provider_name, 
            claim_status
        )
        
        # Store the notification
        self.notifications[notification_id] = {
            "clientId": client_id,
            "phoneNumber": phone_number,
            "message": message,
            "timestamp": timestamp,
            "type": notification_type,
            "serviceId": service_id
        }
        
        # Model result
        model_result = {
            "notificationId": notification_id,
            "clientId": client_id,
            "phoneNumber": phone_number,
            "message": message,
            "timestamp": timestamp,
            "status": "sent"
        }
        
        # UI result - formatted as a card for better presentation
        ui_result = {
            "type": "card",
            "content": {
                "title": "Client Notification Sent",
                "description": "SMS notification has been sent to the client",
                "details": {
                    "Notification ID": notification_id,
                    "Client ID": client_id or "Not specified",
                    "Phone": phone_number or "Not specified",
                    "Time": timestamp
                },
                "footer": {
                    "text": "Message delivered successfully",
                    "action": {
                        "text": "View Notification History",
                        "url": "#"
                    }
                }
            }
        }
        
        # Add SMS preview to UI
        ui_result["content"]["smsPreview"] = {
            "phoneNumber": phone_number or "555-123-4567",
            "message": message,
            "timestamp": timestamp
        }
        
        return self.format_response(model_result, ui_result)
    
    def _generate_message(self, notification_type: str, client_id: str, service_id: str, 
                         custom_message: str, eta: str, service_type: str, 
                         provider_name: str, claim_status: str) -> str:
        """Generate notification message based on type and parameters"""
        if notification_type == "custom" and custom_message:
            return custom_message
        
        # Use templates for standard notification types
        if notification_type == "claim_status":
            status_messages = {
                "approved": f"Your claim #{service_id} has been APPROVED. A {service_type or 'service vehicle'} is being dispatched to your location.",
                "pending": f"Your claim #{service_id} is being reviewed. We'll update you shortly.",
                "denied": f"Your claim #{service_id} could not be approved. Please call customer service at 1-800-555-1234 for assistance."
            }
            return status_messages.get(claim_status, f"Your claim #{service_id} status has been updated. Please check your account for details.")
        
        elif notification_type == "service_dispatch":
            provider_info = f" from {provider_name}" if provider_name else ""
            eta_info = f" and will arrive in approximately {eta}" if eta else ""
            return f"A {service_type or 'service vehicle'}{provider_info} has been dispatched to your location{eta_info}. Service ID: {service_id}"
        
        elif notification_type == "eta_update":
            return f"UPDATE: Your {service_type or 'service'} is now expected to arrive in {eta}. Service ID: {service_id}"
        
        elif notification_type == "arrival_confirmation":
            return f"Your {service_type or 'service provider'} has arrived at your location. Service ID: {service_id}"
        
        else:
            return f"Notification regarding your roadside assistance service. Reference ID: {service_id}"
