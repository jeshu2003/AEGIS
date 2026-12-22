class AEGIS:
    def __init__(self):
        self.incidents = []
    def store_incident(self,inc_id,inc_type,location,severity,descript,status="Pending"):
        incident = {
            "Incident ID":inc_id,
            "Incident Type":inc_type,
            "Location":location,
            "Severity":severity,
            "Description":descript,
            "Status":status
        }
        self.incidents.append(incident)
    def registered(self):
        print("INCIDENT REGISTERED SUCCESSFULLY")
        print()
        for incident in self.incidents:
            for key,value in incident.items():
                print(f"{key}:{value}")
def register_incident(prompt):
    while True:
        value=input(prompt).strip()
        if value:
            return value
        print("Enter a valid value")

inc_id = register_incident("Enter Incident ID: ")
inc_type = register_incident("Enter Incident Type: ")
location = register_incident("Enter Location: ")
severities = ["Low","Medium","High","Critical"]
while True:
    severity = register_incident("Enter Severity (Low/Medium/High/Critical): ").strip().capitalize()
    if severity in severities:
        break
    print("Invalid severity!")
descript = register_incident("Enter Description: ")
i1 = AEGIS()
i1.store_incident(inc_id,inc_type,location,severity,descript)
i1.registered()