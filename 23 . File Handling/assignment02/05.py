import json

profile = {"name": "Ravi", "skills": ["Python", "Git"], "active": True}
with open('./student.json','r') as file:
    data = json.load(file)
data=profile
with open('./student.json','w') as file:
    json.dump(data,file,indent=4)