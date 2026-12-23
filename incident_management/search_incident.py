from classify_severity import Classify_Sev
class SearchIncident(Classify_Sev):
    def search_incident(self):
        search = input("Enter Incident ID to search: ")
        found = False
        for incident in self.incidents:
                if search == incident["Incident ID"]:
                    print("Incident Found")
                    print("-" * 45)
                    for key,value in incident.items():
                        print(f"{key:<20}: {value}")
                    found = True
                    break
        if not found:
            print(f"Incident {search} not found!")