import hashlib
import random
import math
from typing import Dict, Any, List, Tuple
from ...base.tool import BaseTool

class GarageFinderTool(BaseTool):
    def __init__(self):
        super().__init__()
        self.config = {
            "name": "garageFinderTool",
            "description": "Find the closest garage or repair facility based on location",
            "shortDescription": "Finding nearby garages",
            "schema": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "Current location of the vehicle (city, address, or coordinates)"
                    },
                    "vehicleType": {
                        "type": "string",
                        "description": "Type of vehicle (car, truck, motorcycle, etc.)"
                    },
                    "damageType": {
                        "type": "string",
                        "description": "Type of damage or issue with the vehicle"
                    },
                    "serviceType": {
                        "type": "string",
                        "enum": ["tow", "repair", "both"],
                        "description": "Type of service needed"
                    },
                    "urgencyLevel": {
                        "type": "string",
                        "enum": ["low", "medium", "high"],
                        "description": "Urgency level of the request"
                    }
                },
                "required": ["location"]
            }
        }
        
        # Pre-defined list of garages with specialties and capabilities
        self.garages = [
            {
                "name": "QuickFix Auto Center",
                "specialties": ["general repairs", "electrical", "diagnostics"],
                "services": ["repair", "tow"],
                "rating": 4.7,
                "city": "San Francisco"
            },
            {
                "name": "Premium Auto Care",
                "specialties": ["luxury vehicles", "electronics", "engine repair"],
                "services": ["repair"],
                "rating": 4.9,
                "city": "San Francisco"
            },
            {
                "name": "Rapid Response Towing",
                "specialties": ["towing", "roadside assistance", "jump starts"],
                "services": ["tow"],
                "rating": 4.5,
                "city": "San Francisco"
            },
            {
                "name": "Bay Area Mechanics",
                "specialties": ["general repairs", "transmission", "brakes"],
                "services": ["repair", "tow"],
                "rating": 4.2,
                "city": "Oakland"
            },
            {
                "name": "Silicon Valley Auto",
                "specialties": ["electric vehicles", "hybrid", "computer systems"],
                "services": ["repair"],
                "rating": 4.8,
                "city": "Palo Alto"
            },
            {
                "name": "Golden Gate Garage",
                "specialties": ["classic cars", "engine rebuilds", "custom work"],
                "services": ["repair", "tow"],
                "rating": 4.6,
                "city": "San Francisco"
            },
            {
                "name": "Emergency Roadside Heroes",
                "specialties": ["towing", "tire changes", "fuel delivery"],
                "services": ["tow"],
                "rating": 4.4,
                "city": "San Jose"
            },
            {
                "name": "Truck & Heavy Duty Repair",
                "specialties": ["trucks", "commercial vehicles", "diesel"],
                "services": ["repair", "tow"],
                "rating": 4.3,
                "city": "Oakland"
            }
        ]

    async def execute(self, content: Dict[str, Any]) -> Dict[str, Any]:
        location = content.get("location", "")
        vehicle_type = content.get("vehicleType", "car")
        damage_type = content.get("damageType", "")
        service_type = content.get("serviceType", "both")
        urgency_level = content.get("urgencyLevel", "medium")
        
        # Create deterministic randomness based on inputs
        seed_str = f"{location}:{vehicle_type}:{damage_type}"
        seed = int(hashlib.md5(seed_str.encode(), usedforsecurity=False).hexdigest(), 16) % 10000
        random.seed(seed)
        
        # Filter garages based on service type
        filtered_garages = self.garages
        if service_type != "both":
            filtered_garages = [g for g in filtered_garages if service_type in g["services"]]
        
        # Calculate "distance" and sort garages (simulated)
        garages_with_distance = []
        for garage in filtered_garages:
            # Simulate distance calculation - in real app would use geocoding
            base_distance = self._simulate_distance(location, garage["city"])
            
            # Adjust for specialty match
            specialty_match = False
            if damage_type:
                for specialty in garage["specialties"]:
                    if damage_type.lower() in specialty.lower():
                        specialty_match = True
                        break
            
            # Adjust distance based on specialty match (closer if matches)
            adjusted_distance = base_distance * 0.7 if specialty_match else base_distance
            
            garages_with_distance.append((garage, adjusted_distance))
        
        # Sort by adjusted distance
        garages_with_distance.sort(key=lambda x: x[1])
        
        # Take top 3 closest garages
        closest_garages = garages_with_distance[:3]
        
        # Calculate ETA based on distance and urgency
        for garage_info in closest_garages:
            garage, distance = garage_info
            eta_minutes = self._calculate_eta(distance, urgency_level)
            garage["eta"] = eta_minutes
            garage["distance"] = round(distance, 1)
        
        # Select best garage based on combination of distance, rating, and specialty match
        selected_garage = closest_garages[0][0]
        
        # Generate a service ID
        service_id = f"SRV-{random.randint(10000, 99999)}"
        
        # Determine if tow truck or repair truck should be sent
        needs_tow = "tow" in selected_garage["services"]
        if damage_type and any(x in damage_type.lower() for x in ["engine", "won't start", "transmission", "accident", "crash", "collision"]):
            needs_tow = True
            
        service_type_recommendation = "tow truck" if needs_tow else "repair truck"
        
        # Model result - detailed data for the model to use
        model_result = {
            "serviceId": service_id,
            "selectedGarage": selected_garage["name"],
            "garageSpecialties": selected_garage["specialties"],
            "estimatedArrival": f"{selected_garage['eta']} minutes",
            "distance": f"{selected_garage['distance']} miles",
            "serviceRecommendation": service_type_recommendation,
            "allOptions": [
                {
                    "name": g[0]["name"],
                    "distance": f"{round(g[1], 1)} miles",
                    "eta": f"{g[0]['eta']} minutes",
                    "rating": g[0]["rating"]
                }
                for g in closest_garages
            ]
        }
        
        # UI result - formatted as a card for better presentation
        ui_result = {
            "type": "card",
            "content": {
                "title": f"Garage Finder - Service #{service_id}",
                "description": f"We've found the best garage for your {vehicle_type}",
                "details": {
                    "Selected Garage": selected_garage["name"],
                    "Distance": f"{selected_garage['distance']} miles",
                    "ETA": f"{selected_garage['eta']} minutes",
                    "Rating": f"{selected_garage['rating']}/5.0",
                    "Recommended Service": service_type_recommendation.capitalize()
                },
                "footer": {
                    "text": f"Specialties: {', '.join(selected_garage['specialties'])}",
                    "action": {
                        "text": "View All Options",
                        "url": "#"
                    }
                }
            }
        }
        
        return self.format_response(model_result, ui_result)
    
    def _simulate_distance(self, user_location: str, garage_city: str) -> float:
        """Simulate distance calculation between user location and garage city"""
        # In a real app, this would use geocoding and actual distance calculation
        # For demo purposes, we'll use a deterministic random distance
        
        # Create a hash of the two locations to get a consistent distance
        location_hash = f"{user_location.lower()}:{garage_city.lower()}"
        distance_seed = int(hashlib.md5(location_hash.encode(), usedforsecurity=False).hexdigest(), 16) % 10000
        random.seed(distance_seed)
        
        # If the locations seem to be in the same city, make distance shorter
        if user_location.lower() in garage_city.lower() or garage_city.lower() in user_location.lower():
            return random.uniform(0.5, 5.0)
        else:
            return random.uniform(5.0, 25.0)
    
    def _calculate_eta(self, distance: float, urgency: str) -> int:
        """Calculate ETA based on distance and urgency level"""
        # Base calculation: ~2 minutes per mile
        base_eta = int(distance * 2)
        
        # Adjust for urgency
        if urgency == "high":
            # 30% faster for high urgency
            return max(5, int(base_eta * 0.7))
        elif urgency == "low":
            # 20% slower for low urgency
            return int(base_eta * 1.2)
        else:
            # Medium urgency - base calculation
            return base_eta
