from register_incident import register_incident
from update_incident_status import UpdateIncident
while True:
    try:
        incidents = int(input("Enter number of incidents:"))
        if incidents > 0:
            break
        print("Numbers must be greater than 0!")
    except ValueError:
        print("Invalid! Please enter valid number of incidents")

i1 = UpdateIncident()

print(f"Number of incidents:{incidents}")
severities = ["Low","Medium","High","Critical"]
inc_ids = []

for i in range(incidents):
    while True:
        inc_id = register_incident("Enter Incident ID: ")
        if inc_id in inc_ids:
            print(f"Error:{inc_id} already exists!")
        else:
            inc_ids.append(inc_id)
            break
    inc_type = register_incident("Enter Incident Type: ")
    location = register_incident("Enter Location: ")
    while True:
        severity = register_incident("Enter Severity (Low/Medium/High/Critical): ").strip().capitalize()
        if severity in severities:
            break
        print("Invalid severity!")
    descript = register_incident("Enter Description: ")
    i1.store_incident(inc_id,inc_type,location,severity,descript)
i1.classify_severity()
i1.registered()
i1.search_incident()
i1.update_status()
print("\nUpdated Incident Record:")
i1.search_incident()