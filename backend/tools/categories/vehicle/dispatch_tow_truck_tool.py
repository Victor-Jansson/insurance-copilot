import datetime
import hashlib
import random
from typing import Dict, Any
from ...base.tool import BaseTool

class DispatchTowTruckTool(BaseTool):
    def __init__(self):
        super().__init__()
        self.config = {
            "name": "dispatchTowTruckTool",
            "description": "Dispatch a tow truck to a specified location",
            "shortDescription": "Dispatching a tow truck",
            "schema": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The location where the tow truck is needed"
                    },
                    "vehicleDescription": {
                        "type": "string",
                        "description": "Description of the vehicle (make, model, color)"
                    },
                    "emergencyLevel": {
                        "type": "string",
                        "enum": ["low", "medium", "high"],
                        "description": "The urgency of the tow truck request"
                    },
                    "contactPhone": {
                        "type": "string",
                        "description": "Contact phone number for the tow truck driver"
                    }
                },
                "required": ["location"]
            }
        }

    async def execute(self, content: Dict[str, Any]) -> Dict[str, Any]:
        location = content.get("location", "")
        vehicle_description = content.get("vehicleDescription", "Vehicle")
        emergency_level = content.get("emergencyLevel", "medium")
        contact_phone = content.get("contactPhone", "")
        
        # Create deterministic randomness based on location
        seed = int(hashlib.md5(str(location).encode(), usedforsecurity=False).hexdigest(), 16) % 10000
        random.seed(seed)
        
        # Generate a dispatch ID
        dispatch_id = f"TOW-{random.randint(10000, 99999)}"
        
        # Calculate ETA based on emergency level
        now = datetime.datetime.now()
        if emergency_level == "high":
            eta_minutes = random.randint(10, 30)
        elif emergency_level == "medium":
            eta_minutes = random.randint(30, 60)
        else:  # low
            eta_minutes = random.randint(60, 120)
            
        eta_time = (now + datetime.timedelta(minutes=eta_minutes)).strftime("%H:%M")
        
        # Select a tow truck company
        companies = [
            "Rapid Rescue Towing", 
            "City Tow Services", 
            "Highway Heroes Towing",
            "Quick Lift Towing", 
            "Reliable Road Assistance"
        ]
        company = random.choice(companies)
        
        # Generate driver name
        first_names = ["John", "Sarah", "Michael", "Emma", "David", "Lisa", "Robert", "Maria"]
        last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis"]
        driver_name = f"{random.choice(first_names)} {random.choice(last_names)}"
        
        # Model result - detailed data for the model to use
        model_result = {
            "dispatchId": dispatch_id,
            "location": location,
            "vehicleDescription": vehicle_description,
            "estimatedArrival": eta_time,
            "estimatedMinutes": eta_minutes,
            "towCompany": company,
            "driverName": driver_name,
            "emergencyLevel": emergency_level
        }
        
        if contact_phone:
            model_result["contactPhone"] = contact_phone
            model_result["contactMessage"] = f"The driver will contact you at {contact_phone} upon arrival."

        # UI result - formatted as a card for better presentation
        ui_result = {
            "type": "card",
            "content": {
                "title": f"Tow Truck Dispatched - #{dispatch_id}",
                "description": f"A tow truck has been dispatched to your location.",
                "details": {
                    "Location": location,
                    "Vehicle": vehicle_description,
                    "Estimated Arrival": f"{eta_time} (in approximately {eta_minutes} minutes)",
                    "Tow Company": company,
                    "Driver": driver_name
                },
                "footer": {
                    "text": f"Emergency Level: {emergency_level.capitalize()}",
                    "action": {
                        "text": "Track Tow Truck",
                        "url": "#"
                    }
                }
            }
        }
        
        # Add contact info if provided
        if contact_phone:
            ui_result["content"]["details"]["Contact"] = contact_phone
            ui_result["content"]["details"]["Note"] = "The driver will contact you upon arrival."
        
        return self.format_response(model_result, ui_result)
