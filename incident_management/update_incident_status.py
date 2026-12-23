from search_incident import SearchIncident 

class UpdateIncident(SearchIncident):
    def update_status(self):
        inc_id = input("Enter Incident ID to update:").strip()
        found = False
        valid_status = [
            "Pending",
            "In Progress",
            "Dispatched",
            "Resolved",
            "Cancelled"
        ]
        for incident in self.incidents:
            if inc_id == incident["Incident ID"]:
                while True:
                    status = input("Enter New Status: ").strip().title()
                    if status in valid_status:
                        incident["Status"] = status
                        print("\nIncident Status Updated Successfully!")
                        print(f"Incident ID: {inc_id}")
                        print(f"Updated Status: {status}")
                        found = True
                        break
                    print("Invalid Status!")
                    print("Valid Statuses:",",".join(valid_status))
                break
        if not found:
            print(f"Incident {inc_id} not found!")