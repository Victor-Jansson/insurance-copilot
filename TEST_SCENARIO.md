# Roadside Assistance AI Agent - Test Scenario

## Scenario: Premium Policy Holder with Vehicle Collision

This test scenario demonstrates the complete workflow of the roadside assistance AI agent handling a collision incident for a premium policy holder.

## Test Script

### 1. Initial Client Contact

**Client**: "Hello, I've been in an accident. My car hit a guardrail and won't start now."

**Expected Agent Response**:
- Greeting and empathetic acknowledgment
- Begin information gathering process

### 2. Client Information Gathering

**Agent asks for client information**

**Client Responses**:
- Name: "John Smith"
- Policy Number: "POL-123456" (Premium policy)
- Vehicle: "2020 Tesla Model 3, blue, license plate ABC123"
- Location: "Highway 101, near exit 42, San Francisco"
- Incident Details: "I swerved to avoid debris on the road and hit the guardrail. The front is damaged and the car won't start."

**Expected Agent Action**:
- Use `clientInfoTool` to store this information
- Confirm information has been recorded

### 3. Coverage Validation

**Expected Agent Action**:
- Use `validateCoverageTool` with parameters:
  - clientId: "POL-123456"
  - accidentType: "collision"
  - damageDescription: "Hit guardrail, front damage, won't start"
  - location: "Highway 101, San Francisco"

**Expected Result**:
- Coverage validated (Premium policy covers collision)
- Claim approved
- Claim ID generated

### 4. Garage Finding

**Expected Agent Action**:
- Use `garageFinderTool` with parameters:
  - location: "Highway 101, exit 42, San Francisco"
  - vehicleType: "Tesla Model 3"
  - damageType: "collision, front damage, won't start"
  - serviceType: "tow"
  - urgencyLevel: "high"

**Expected Result**:
- Nearest appropriate garage identified
- ETA calculated
- Service recommendation: "tow truck"

### 5. Tow Truck Dispatch

**Expected Agent Action**:
- Use `dispatchTowTruckTool` with parameters:
  - location: "Highway 101, exit 42, San Francisco"
  - vehicleDescription: "2020 Tesla Model 3, blue, license plate ABC123"
  - emergencyLevel: "high"
  - contactPhone: [Client's phone number]

**Expected Result**:
- Tow truck dispatched
- Dispatch ID generated
- ETA provided

### 6. Client Notification

**Expected Agent Action**:
- Use `notificationTool` with parameters:
  - clientId: "POL-123456"
  - phoneNumber: [Client's phone number]
  - notificationType: "service_dispatch"
  - serviceId: [Dispatch ID from previous step]
  - serviceType: "tow truck"
  - eta: [ETA from previous step]

**Expected Result**:
- SMS notification sent to client
- Confirmation message provided to client

### 7. Final Summary

**Expected Agent Action**:
- Summarize actions taken:
  - Claim approved and ID provided
  - Garage selected and details provided
  - Tow truck dispatched with ETA
  - SMS notification sent
- Provide next steps for client
- Ask if client needs anything else

## Verification Checklist

- [ ] Client information correctly stored
- [ ] Coverage correctly validated
- [ ] Appropriate garage selected
- [ ] Tow truck successfully dispatched
- [ ] Notification successfully sent
- [ ] Complete workflow executed in logical order
- [ ] Agent maintained empathetic, professional tone throughout

## Additional Test Cases

1. **Standard Policy with Weather Damage**: Test coverage validation for weather damage with a standard policy
2. **Basic Policy with Theft**: Test denial of coverage for theft with a basic policy
3. **Invalid Policy Number**: Test error handling for non-existent policy
4. **Mechanical Failure**: Test service recommendation for non-collision incident
