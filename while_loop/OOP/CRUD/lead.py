# lead_crud {id,name,contact_info,course,status,source}
class Lead:
    def __init__(self):
        self.leads = []
    def post(self, **kwargs):
        self.leads.append(kwargs)
        print("Lead has been added")
    def get(self):
        print(self.leads)
    def retrieve(self, id=None):
        data = [l for l in self.leads if l["id"] == id]
        print(data)
    def put(self, id=None, **kwargs):
        lead = [l for l in self.leads if l["id"] == id][0]
        lead.update(kwargs)
        print("Lead has been updated")
    def delete(self, id=None):
        lead = [l for l in self.leads if l["id"] == id][0]
        self.leads.remove(lead)
        print("Lead has been deleted")
Lead_instance = Lead()
Lead_instance.post(id=1,name="Sreya",contact_info="9876543210",course="Python Full Stack Development",status="Interested",source="Website")
Lead_instance.post(id=2,name="Anu",contact_info="9876543211",course="Data Science",status="New",source="Instagram")
Lead_instance.post(id=3,name="Rahul",contact_info="9876543212",course="Python Development",status="Follow Up",source="Facebook")
Lead_instance.put(id=3,status="Enrolled")
Lead_instance.delete(id=2)
Lead_instance.get()
Lead_instance.retrieve(1)