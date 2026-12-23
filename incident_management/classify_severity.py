from register_incident import AEGIS
class Classify_Sev(AEGIS):
    priority = {
        "Critical":1,
        "High":2,
        "Medium":3,
        "Low":4
    }
    response_category = {
        "Critical":"Immediate action",
        "High":"Requires Urgency",
        "Medium":"Standard issue",
        "Low":"Scheduled"
    }
    def classify_severity(self):
        for incident in self.incidents:
            sev = incident.get("Severity")
            if isinstance(sev,str):
                sev = sev.strip().capitalize()
            priority = self.priority.get(sev)
            if priority is None:
                print(f"Invalid severity for {incident['Incident ID']}")
                continue 
            incident["Severity"] = sev
            incident["Priority"] = priority 
            incident["Response Category"] = self.response_category[sev]