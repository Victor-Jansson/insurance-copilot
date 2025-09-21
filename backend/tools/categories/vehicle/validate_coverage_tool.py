import hashlib
import random
import json
from typing import Dict, Any, List
from ...base.tool import BaseTool

class ValidateCoverageTool(BaseTool):
    def __init__(self):
        super().__init__()
        self.config = {
            "name": "validateCoverageTool",
            "description": "Validate if an accident is covered by the insurance policy by checking policy documents",
            "shortDescription": "Validating insurance coverage",
            "schema": {
                "type": "object",
                "properties": {
                    "clientId": {
                        "type": "string",
                        "description": "Client ID or policy number"
                    },
                    "accidentType": {
                        "type": "string",
                        "description": "Type of accident (collision, weather damage, theft, vandalism, etc.)"
                    },
                    "vehicleAge": {
                        "type": "number",
                        "description": "Age of the vehicle in years"
                    },
                    "policyType": {
                        "type": "string",
                        "enum": ["basic", "standard", "premium"],
                        "description": "Type of insurance policy"
                    },
                    "driverFault": {
                        "type": "boolean",
                        "description": "Whether the driver was at fault in the accident"
                    },
                    "location": {
                        "type": "string",
                        "description": "Location where the accident occurred"
                    },
                    "damageDescription": {
                        "type": "string",
                        "description": "Detailed description of the damage"
                    },
                    "injuriesReported": {
                        "type": "boolean",
                        "description": "Whether any injuries were reported"
                    }
                },
                "required": ["accidentType"]
            }
        }
        
        # Simulated policy document database
        self.policy_documents = {
            "basic": self._load_policy_document("basic"),
            "standard": self._load_policy_document("standard"),
            "premium": self._load_policy_document("premium")
        }
        
        # Client policy database (in a real app, this would be fetched from a database)
        self.client_policies = {
            "POL-123456": {
                "policyType": "premium",
                "startDate": "2023-01-15",
                "endDate": "2024-01-14",
                "vehicleAge": 3,
                "additionalCoverage": ["roadside assistance", "rental car", "glass coverage"],
                "deductible": 500,
                "status": "active"
            },
            "POL-234567": {
                "policyType": "standard",
                "startDate": "2023-03-22",
                "endDate": "2024-03-21",
                "vehicleAge": 5,
                "additionalCoverage": ["roadside assistance"],
                "deductible": 1000,
                "status": "active"
            },
            "POL-345678": {
                "policyType": "basic",
                "startDate": "2023-06-10",
                "endDate": "2024-06-09",
                "vehicleAge": 8,
                "additionalCoverage": [],
                "deductible": 1500,
                "status": "active"
            }
        }
        
    def _load_policy_document(self, policy_type: str) -> Dict[str, Any]:
        """Load simulated policy document data"""
        # In a real application, this would load from a database or file system
        if policy_type == "basic":
            return {
                "name": "Basic Auto Insurance Policy",
                "version": "v2.1",
                "sections": [
                    {
                        "title": "Coverage Summary",
                        "content": "This Basic policy provides essential coverage for collision damage only. It does not cover weather damage, theft, vandalism, or mechanical failures."
                    },
                    {
                        "title": "Eligibility Requirements",
                        "content": "Vehicles must be less than 10 years old to qualify for this policy. Driver must have a valid license and be at least 21 years old."
                    },
                    {
                        "title": "At-Fault Accidents",
                        "content": "This policy does NOT provide coverage for accidents where the policyholder is determined to be at fault."
                    },
                    {
                        "title": "Roadside Assistance",
                        "content": "Roadside assistance is not included in the Basic policy but can be purchased as an add-on."
                    },
                    {
                        "title": "Deductibles",
                        "content": "Standard deductible of $1,500 applies to all claims."
                    }
                ],
                "rules": {
                    "covered": ["collision"],
                    "excluded": ["weather damage", "theft", "vandalism", "mechanical failure"],
                    "max_vehicle_age": 10,
                    "covers_at_fault": False,
                    "roadside_assistance": False,
                    "rental_car": False
                }
            }
        elif policy_type == "standard":
            return {
                "name": "Standard Auto Insurance Policy",
                "version": "v3.2",
                "sections": [
                    {
                        "title": "Coverage Summary",
                        "content": "This Standard policy provides coverage for collision damage, weather-related damage, and theft. It does not cover vandalism or mechanical failures."
                    },
                    {
                        "title": "Eligibility Requirements",
                        "content": "Vehicles must be less than 15 years old to qualify for this policy. Driver must have a valid license and be at least 18 years old."
                    },
                    {
                        "title": "At-Fault Accidents",
                        "content": "This policy provides coverage for accidents where the policyholder is determined to be at fault, subject to applicable deductibles."
                    },
                    {
                        "title": "Roadside Assistance",
                        "content": "Basic roadside assistance is included in this policy, covering towing up to 50 miles."
                    },
                    {
                        "title": "Deductibles",
                        "content": "Standard deductible of $1,000 applies to all claims."
                    }
                ],
                "rules": {
                    "covered": ["collision", "weather damage", "theft"],
                    "excluded": ["vandalism", "mechanical failure"],
                    "max_vehicle_age": 15,
                    "covers_at_fault": True,
                    "roadside_assistance": True,
                    "rental_car": False
                }
            }
        else:  # premium
            return {
                "name": "Premium Auto Insurance Policy",
                "version": "v4.0",
                "sections": [
                    {
                        "title": "Coverage Summary",
                        "content": "This Premium policy provides comprehensive coverage for collision damage, weather-related damage, theft, vandalism, and mechanical failures."
                    },
                    {
                        "title": "Eligibility Requirements",
                        "content": "Vehicles must be less than 20 years old to qualify for this policy. Driver must have a valid license."
                    },
                    {
                        "title": "At-Fault Accidents",
                        "content": "This policy provides coverage for accidents where the policyholder is determined to be at fault, subject to applicable deductibles."
                    },
                    {
                        "title": "Roadside Assistance",
                        "content": "Premium roadside assistance is included in this policy, covering towing with unlimited distance, fuel delivery, and lockout services."
                    },
                    {
                        "title": "Rental Car Coverage",
                        "content": "This policy includes rental car coverage up to $50 per day for a maximum of 30 days."
                    },
                    {
                        "title": "Deductibles",
                        "content": "Standard deductible of $500 applies to all claims."
                    }
                ],
                "rules": {
                    "covered": ["collision", "weather damage", "theft", "vandalism", "mechanical failure"],
                    "excluded": [],
                    "max_vehicle_age": 20,
                    "covers_at_fault": True,
                    "roadside_assistance": True,
                    "rental_car": True
                }
            }

    async def execute(self, content: Dict[str, Any]) -> Dict[str, Any]:
        client_id = content.get("clientId", "")
        accident_type = content.get("accidentType", "").lower()
        vehicle_age = content.get("vehicleAge", 0)
        policy_type = content.get("policyType", "").lower()
        driver_fault = content.get("driverFault", False)
        location = content.get("location", "")
        damage_description = content.get("damageDescription", "")
        injuries_reported = content.get("injuriesReported", False)
        
        # If client ID is provided, get policy details from client database
        client_policy = None
        if client_id and client_id in self.client_policies:
            client_policy = self.client_policies[client_id]
            policy_type = client_policy["policyType"]
            if not vehicle_age:
                vehicle_age = client_policy["vehicleAge"]
        
        # If policy type is still not determined, default to basic
        if not policy_type:
            policy_type = "basic"
            
        # Create deterministic randomness based on inputs for edge cases
        seed_str = f"{accident_type}:{policy_type}:{location}:{damage_description}"
        seed = int(hashlib.md5(seed_str.encode(), usedforsecurity=False).hexdigest(), 16) % 10000
        random.seed(seed)
        
        # Get policy document
        policy_document = self.policy_documents.get(policy_type, self.policy_documents["basic"])
        policy_rules = policy_document["rules"]
        
        # Determine if the accident is covered
        is_covered = True
        denial_reasons = []
        coverage_notes = []
        
        # Check if policy is active (if client ID provided)
        if client_policy and client_policy["status"] != "active":
            is_covered = False
            denial_reasons.append(f"Policy {client_id} is not active")
        
        # Check accident type coverage
        if accident_type in policy_rules["excluded"]:
            is_covered = False
            denial_reasons.append(f"{accident_type.capitalize()} is not covered under your {policy_type} policy")
        elif accident_type not in policy_rules["covered"]:
            # For undefined accident types, analyze damage description
            if damage_description:
                # Check if damage description contains keywords related to covered incidents
                covered_keywords = []
                for covered_type in policy_rules["covered"]:
                    covered_keywords.extend(self._get_keywords_for_type(covered_type))
                
                # Check if any covered keywords are in the damage description
                found_covered = False
                for keyword in covered_keywords:
                    if keyword in damage_description.lower():
                        found_covered = True
                        coverage_notes.append(f"Based on your description mentioning '{keyword}', this may be classified as {self._get_type_for_keyword(keyword)}")
                        break
                
                if not found_covered:
                    is_covered = False
                    denial_reasons.append(f"Based on your description, this incident does not appear to be covered under your {policy_type} policy")
            else:
                # Without a description, apply conservative judgment
                is_covered = False
                denial_reasons.append(f"{accident_type.capitalize()} is not explicitly covered under your {policy_type} policy")
        
        # Check vehicle age
        if vehicle_age > policy_rules["max_vehicle_age"]:
            is_covered = False
            denial_reasons.append(f"Vehicle exceeds the maximum age of {policy_rules['max_vehicle_age']} years covered by your {policy_type} policy")
        
        # Check at-fault status
        if driver_fault and not policy_rules["covers_at_fault"]:
            is_covered = False
            denial_reasons.append(f"Your {policy_type} policy does not cover at-fault accidents")
        
        # Check for injuries - premium policies cover injuries, others may not
        if injuries_reported and policy_type != "premium":
            coverage_notes.append("Note: Medical expenses may require separate health insurance claims")
        
        # Generate a claim ID
        claim_id = f"CLM-{random.randint(100000, 999999)}"
        
        # Determine next steps and additional services
        next_steps = []
        if is_covered:
            next_steps.append("Dispatch tow truck")
            
            # Check for rental car coverage
            if policy_rules.get("rental_car", False):
                next_steps.append("Arrange rental car")
                
            # Check for roadside assistance
            if policy_rules.get("roadside_assistance", False):
                next_steps.append("Provide roadside assistance")
        else:
            next_steps.append("Claim denied")
            
        # Get deductible information
        deductible = 0
        if client_policy:
            deductible = client_policy.get("deductible", 0)
        
        # Extract relevant policy sections
        relevant_sections = self._extract_relevant_policy_sections(policy_document, accident_type)
        
        # Model result - detailed data for the model to use
        model_result = {
            "claimId": claim_id,
            "clientId": client_id,
            "isCovered": is_covered,
            "policyType": policy_type,
            "accidentType": accident_type,
            "denialReasons": denial_reasons,
            "coverageNotes": coverage_notes,
            "nextSteps": next_steps,
            "deductible": deductible,
            "policyDocument": {
                "name": policy_document["name"],
                "version": policy_document["version"],
                "relevantSections": relevant_sections
            }
        }
        
        # UI result - formatted as a card for better presentation
        ui_result = {
            "type": "card",
            "content": {
                "title": f"Coverage Validation - Claim #{claim_id}",
                "description": "Insurance Coverage Validation Results",
                "details": {
                    "Policy Type": policy_type.capitalize(),
                    "Accident Type": accident_type.capitalize(),
                    "Coverage Status": "Covered" if is_covered else "Not Covered",
                    "Next Steps": ", ".join(next_steps)
                },
                "footer": {
                    "text": denial_reasons[0] if denial_reasons else "Your claim has been approved",
                    "action": {
                        "text": "View Policy Details",
                        "url": "#"
                    }
                }
            }
        }
        
        # Add client ID if provided
        if client_id:
            ui_result["content"]["details"]["Client ID"] = client_id
        
        # Add vehicle age info if provided
        if vehicle_age > 0:
            ui_result["content"]["details"]["Vehicle Age"] = f"{vehicle_age} years"
        
        # Add location if provided
        if location:
            ui_result["content"]["details"]["Location"] = location
            
        # Add deductible if available
        if deductible > 0 and is_covered:
            ui_result["content"]["details"]["Deductible"] = f"${deductible}"
            
        # Add policy document reference
        ui_result["content"]["policyReference"] = {
            "name": policy_document["name"],
            "version": policy_document["version"],
            "sections": relevant_sections
        }
        
        return self.format_response(model_result, ui_result)
    
    def _extract_relevant_policy_sections(self, policy_document: Dict[str, Any], accident_type: str) -> List[Dict[str, str]]:
        """Extract sections from the policy document that are relevant to the claim"""
        relevant_sections = []
        
        # Always include coverage summary
        for section in policy_document["sections"]:
            if section["title"] == "Coverage Summary":
                relevant_sections.append(section)
                break
                
        # Include sections relevant to the accident type
        keywords_map = {
            "collision": ["collision", "accident", "crash"],
            "weather damage": ["weather", "hail", "flood", "storm"],
            "theft": ["theft", "stolen"],
            "vandalism": ["vandalism", "damage"],
            "mechanical failure": ["mechanical", "breakdown", "engine"]
        }
        
        # Get keywords for the accident type
        accident_keywords = []
        if accident_type in keywords_map:
            accident_keywords = keywords_map[accident_type]
        
        # Find relevant sections based on keywords
        for section in policy_document["sections"]:
            for keyword in accident_keywords:
                if keyword.lower() in section["content"].lower():
                    if section not in relevant_sections:
                        relevant_sections.append(section)
                    break
        
        # Always include deductibles section
        for section in policy_document["sections"]:
            if "deductible" in section["title"].lower():
                if section not in relevant_sections:
                    relevant_sections.append(section)
        
        return relevant_sections
    
    def _get_keywords_for_type(self, incident_type: str) -> List[str]:
        """Get keywords associated with an incident type"""
        keywords_map = {
            "collision": ["collision", "accident", "crash", "hit", "impact"],
            "weather damage": ["weather", "hail", "flood", "storm", "rain", "snow", "ice"],
            "theft": ["theft", "stolen", "break-in", "burglary"],
            "vandalism": ["vandalism", "graffiti", "keyed", "smashed", "broken"],
            "mechanical failure": ["mechanical", "breakdown", "engine", "transmission", "failure"]
        }
        
        return keywords_map.get(incident_type, [])
    
    def _get_type_for_keyword(self, keyword: str) -> str:
        """Get the incident type associated with a keyword"""
        keyword_to_type = {
            "collision": "collision",
            "accident": "collision",
            "crash": "collision",
            "hit": "collision",
            "impact": "collision",
            "weather": "weather damage",
            "hail": "weather damage",
            "flood": "weather damage",
            "storm": "weather damage",
            "rain": "weather damage",
            "snow": "weather damage",
            "ice": "weather damage",
            "theft": "theft",
            "stolen": "theft",
            "break-in": "theft",
            "burglary": "theft",
            "vandalism": "vandalism",
            "graffiti": "vandalism",
            "keyed": "vandalism",
            "smashed": "vandalism",
            "broken": "vandalism",
            "mechanical": "mechanical failure",
            "breakdown": "mechanical failure",
            "engine": "mechanical failure",
            "transmission": "mechanical failure",
            "failure": "mechanical failure"
        }
        
        return keyword_to_type.get(keyword, "unknown incident")
