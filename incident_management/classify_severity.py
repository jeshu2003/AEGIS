from register_incident import AEGIS,register_incident
class Classify_Sev(AEGIS):
    priority = {
        "Critical":1,
        "High":2,
        "Medium":3,
        "Low":4
    }
    def classify_severity(self):
        for incident in self.incidents:
            sev = incident.get("Severity")
            priority = self.priority.get(sev)
            if priority is None:
                print(f"Invalid severity for {incident['Incident ID']}")
                continue 
            incident["Priority"] = priority 
