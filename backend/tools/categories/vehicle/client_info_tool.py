import hashlib
import random
from typing import Dict, Any
from ...base.tool import BaseTool

class ClientInfoTool(BaseTool):
    def __init__(self):
        super().__init__()
        self.config = {
            "name": "clientInfoTool",
            "description": "Store and retrieve client information for roadside assistance",
            "shortDescription": "Managing client information",
            "schema": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["store", "retrieve", "update"],
                        "description": "Action to perform with client information"
                    },
                    "clientName": {
                        "type": "string",
                        "description": "Full name of the client"
                    },
                    "clientId": {
                        "type": "string",
                        "description": "Client ID or policy number (required for retrieve/update)"
                    },
                    "phoneNumber": {
                        "type": "string",
                        "description": "Client's contact phone number"
                    },
                    "vehicleInfo": {
                        "type": "object",
                        "description": "Information about the client's vehicle",
                        "properties": {
                            "make": {
                                "type": "string",
                                "description": "Vehicle make"
                            },
                            "model": {
                                "type": "string",
                                "description": "Vehicle model"
                            },
                            "year": {
                                "type": "integer",
                                "description": "Vehicle year"
                            },
                            "color": {
                                "type": "string",
                                "description": "Vehicle color"
                            },
                            "licensePlate": {
                                "type": "string",
                                "description": "Vehicle license plate"
                            }
                        }
                    },
                    "location": {
                        "type": "string",
                        "description": "Current location of the client"
                    },
                    "situationDetails": {
                        "type": "string",
                        "description": "Details about the client's current situation"
                    }
                },
                "required": ["action"]
            }
        }
        
        # In-memory client database (in a real app, this would be a persistent database)
        self.clients = {
            "POL-123456": {
                "clientName": "John Smith",
                "phoneNumber": "555-123-4567",
                "policyType": "premium",
                "vehicleInfo": {
                    "make": "Toyota",
                    "model": "Camry",
                    "year": 2018,
                    "color": "Silver",
                    "licensePlate": "ABC123"
                }
            },
            "POL-234567": {
                "clientName": "Sarah Johnson",
                "phoneNumber": "555-234-5678",
                "policyType": "standard",
                "vehicleInfo": {
                    "make": "Honda",
                    "model": "Civic",
                    "year": 2020,
                    "color": "Blue",
                    "licensePlate": "XYZ789"
                }
            },
            "POL-345678": {
                "clientName": "Michael Brown",
                "phoneNumber": "555-345-6789",
                "policyType": "basic",
                "vehicleInfo": {
                    "make": "Ford",
                    "model": "F-150",
                    "year": 2015,
                    "color": "Red",
                    "licensePlate": "DEF456"
                }
            }
        }

    async def execute(self, content: Dict[str, Any]) -> Dict[str, Any]:
        action = content.get("action", "")
        client_name = content.get("clientName", "")
        client_id = content.get("clientId", "")
        phone_number = content.get("phoneNumber", "")
        vehicle_info = content.get("vehicleInfo", {})
        location = content.get("location", "")
        situation_details = content.get("situationDetails", "")
        
        if action == "store":
            return await self._store_client_info(client_name, phone_number, vehicle_info, location, situation_details)
        elif action == "retrieve":
            return await self._retrieve_client_info(client_id)
        elif action == "update":
            return await self._update_client_info(client_id, client_name, phone_number, vehicle_info, location, situation_details)
        else:
            return self.format_response(
                {"error": "Invalid action specified"},
                {"type": "error", "content": {"title": "Error", "description": "Invalid action specified"}}
            )
    
    async def _store_client_info(self, client_name: str, phone_number: str, vehicle_info: Dict[str, Any], 
                                location: str, situation_details: str) -> Dict[str, Any]:
        """Store new client information and generate a client ID"""
        if not client_name:
            return self.format_response(
                {"error": "Client name is required"},
                {"type": "error", "content": {"title": "Error", "description": "Client name is required"}}
            )
        
        # Generate a deterministic client ID based on name and phone
        seed_str = f"{client_name}:{phone_number}"
        seed = int(hashlib.md5(seed_str.encode(), usedforsecurity=False).hexdigest(), 16) % 10000
        random.seed(seed)
        
        # Generate client ID
        client_id = f"POL-{random.randint(100000, 999999)}"
        
        # Determine a random policy type for new clients
        policy_types = ["basic", "standard", "premium"]
        policy_weights = [0.3, 0.5, 0.2]  # 30% basic, 50% standard, 20% premium
        policy_type = random.choices(policy_types, weights=policy_weights, k=1)[0]
        
        # Store client info
        self.clients[client_id] = {
            "clientName": client_name,
            "phoneNumber": phone_number,
            "policyType": policy_type,
            "vehicleInfo": vehicle_info,
            "currentIncident": {
                "location": location,
                "situationDetails": situation_details,
                "timestamp": "current_time"  # In a real app, use actual timestamp
            }
        }
        
        # Model result
        model_result = {
            "clientId": client_id,
            "clientName": client_name,
            "phoneNumber": phone_number,
            "policyType": policy_type,
            "vehicleInfo": vehicle_info,
            "currentLocation": location,
            "situationDetails": situation_details,
            "message": "Client information stored successfully"
        }
        
        # UI result
        ui_result = {
            "type": "card",
            "content": {
                "title": "Client Information Stored",
                "description": f"Client profile created for {client_name}",
                "details": {
                    "Client ID": client_id,
                    "Policy Type": policy_type.capitalize(),
                    "Phone": phone_number
                },
                "footer": {
                    "text": "Use this Client ID for future reference",
                    "action": {
                        "text": "View Client Profile",
                        "url": "#"
                    }
                }
            }
        }
        
        # Add vehicle info if provided
        if vehicle_info:
            vehicle_str = []
            if "year" in vehicle_info and "make" in vehicle_info and "model" in vehicle_info:
                vehicle_str.append(f"{vehicle_info.get('year')} {vehicle_info.get('make')} {vehicle_info.get('model')}")
            if "color" in vehicle_info:
                vehicle_str.append(f"Color: {vehicle_info.get('color')}")
            if "licensePlate" in vehicle_info:
                vehicle_str.append(f"Plate: {vehicle_info.get('licensePlate')}")
            
            if vehicle_str:
                ui_result["content"]["details"]["Vehicle"] = ", ".join(vehicle_str)
        
        return self.format_response(model_result, ui_result)
    
    async def _retrieve_client_info(self, client_id: str) -> Dict[str, Any]:
        """Retrieve client information by client ID"""
        if not client_id:
            return self.format_response(
                {"error": "Client ID is required"},
                {"type": "error", "content": {"title": "Error", "description": "Client ID is required"}}
            )
        
        # Check if client exists
        if client_id not in self.clients:
            return self.format_response(
                {"error": f"Client with ID {client_id} not found"},
                {"type": "error", "content": {"title": "Client Not Found", "description": f"No client found with ID {client_id}"}}
            )
        
        client_data = self.clients[client_id]
        
        # Model result
        model_result = {
            "clientId": client_id,
            "clientData": client_data,
            "message": "Client information retrieved successfully"
        }
        
        # UI result
        ui_result = {
            "type": "card",
            "content": {
                "title": "Client Information",
                "description": f"Profile for {client_data.get('clientName')}",
                "details": {
                    "Client ID": client_id,
                    "Name": client_data.get("clientName", ""),
                    "Phone": client_data.get("phoneNumber", ""),
                    "Policy Type": client_data.get("policyType", "").capitalize()
                },
                "footer": {
                    "text": "Client information retrieved successfully",
                    "action": {
                        "text": "Update Information",
                        "url": "#"
                    }
                }
            }
        }
        
        # Add vehicle info if available
        vehicle_info = client_data.get("vehicleInfo", {})
        if vehicle_info:
            vehicle_str = []
            if "year" in vehicle_info and "make" in vehicle_info and "model" in vehicle_info:
                vehicle_str.append(f"{vehicle_info.get('year')} {vehicle_info.get('make')} {vehicle_info.get('model')}")
            if "color" in vehicle_info:
                vehicle_str.append(f"Color: {vehicle_info.get('color')}")
            if "licensePlate" in vehicle_info:
                vehicle_str.append(f"Plate: {vehicle_info.get('licensePlate')}")
            
            if vehicle_str:
                ui_result["content"]["details"]["Vehicle"] = ", ".join(vehicle_str)
        
        # Add current incident info if available
        current_incident = client_data.get("currentIncident", {})
        if current_incident:
            if "location" in current_incident:
                ui_result["content"]["details"]["Current Location"] = current_incident.get("location", "")
            if "situationDetails" in current_incident:
                ui_result["content"]["details"]["Situation"] = current_incident.get("situationDetails", "")
        
        return self.format_response(model_result, ui_result)
    
    async def _update_client_info(self, client_id: str, client_name: str, phone_number: str, 
                                 vehicle_info: Dict[str, Any], location: str, situation_details: str) -> Dict[str, Any]:
        """Update existing client information"""
        if not client_id:
            return self.format_response(
                {"error": "Client ID is required"},
                {"type": "error", "content": {"title": "Error", "description": "Client ID is required"}}
            )
        
        # Check if client exists
        if client_id not in self.clients:
            return self.format_response(
                {"error": f"Client with ID {client_id} not found"},
                {"type": "error", "content": {"title": "Client Not Found", "description": f"No client found with ID {client_id}"}}
            )
        
        # Update client info
        if client_name:
            self.clients[client_id]["clientName"] = client_name
        
        if phone_number:
            self.clients[client_id]["phoneNumber"] = phone_number
        
        if vehicle_info:
            # Update only provided vehicle fields
            if "vehicleInfo" not in self.clients[client_id]:
                self.clients[client_id]["vehicleInfo"] = {}
            
            for key, value in vehicle_info.items():
                self.clients[client_id]["vehicleInfo"][key] = value
        
        # Update current incident info
        if location or situation_details:
            if "currentIncident" not in self.clients[client_id]:
                self.clients[client_id]["currentIncident"] = {}
            
            if location:
                self.clients[client_id]["currentIncident"]["location"] = location
            
            if situation_details:
                self.clients[client_id]["currentIncident"]["situationDetails"] = situation_details
            
            self.clients[client_id]["currentIncident"]["timestamp"] = "updated_time"  # In a real app, use actual timestamp
        
        # Model result
        model_result = {
            "clientId": client_id,
            "updatedData": self.clients[client_id],
            "message": "Client information updated successfully"
        }
        
        # UI result
        ui_result = {
            "type": "card",
            "content": {
                "title": "Client Information Updated",
                "description": f"Profile updated for {self.clients[client_id].get('clientName')}",
                "details": {
                    "Client ID": client_id,
                    "Policy Type": self.clients[client_id].get("policyType", "").capitalize()
                },
                "footer": {
                    "text": "Client information updated successfully",
                    "action": {
                        "text": "View Updated Profile",
                        "url": "#"
                    }
                }
            }
        }
        
        # Add updated fields to UI
        updated_fields = []
        if client_name:
            updated_fields.append("Name")
            ui_result["content"]["details"]["Name"] = client_name
        
        if phone_number:
            updated_fields.append("Phone")
            ui_result["content"]["details"]["Phone"] = phone_number
        
        if vehicle_info:
            updated_fields.append("Vehicle Information")
            vehicle_str = []
            vehicle_data = self.clients[client_id].get("vehicleInfo", {})
            if "year" in vehicle_data and "make" in vehicle_data and "model" in vehicle_data:
                vehicle_str.append(f"{vehicle_data.get('year')} {vehicle_data.get('make')} {vehicle_data.get('model')}")
            if "color" in vehicle_data:
                vehicle_str.append(f"Color: {vehicle_data.get('color')}")
            if "licensePlate" in vehicle_data:
                vehicle_str.append(f"Plate: {vehicle_data.get('licensePlate')}")
            
            if vehicle_str:
                ui_result["content"]["details"]["Vehicle"] = ", ".join(vehicle_str)
        
        if location:
            updated_fields.append("Location")
            ui_result["content"]["details"]["Current Location"] = location
        
        if situation_details:
            updated_fields.append("Situation Details")
            ui_result["content"]["details"]["Situation"] = situation_details
        
        ui_result["content"]["details"]["Updated Fields"] = ", ".join(updated_fields)
        
        return self.format_response(model_result, ui_result)
