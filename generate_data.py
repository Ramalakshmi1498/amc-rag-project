from faker import Faker
import pandas as pd
import random

fake = Faker()

customers = ["IOCL", "HPCL", "Reliance", "BPCL", "Shell"]
locations = ["Chennai", "Madurai", "Trichy", "Salem", "Coimbatore"]
generators = ["125kVA", "250kVA", "500kVA"]

faults = ["Overheating", "Battery failure", "Fuel leakage", "Low oil pressure", "Engine not starting"]
actions = ["Coolant replaced", "Battery replaced", "Pipe fixed", "Oil refilled", "Starter checked"]
engineers = ["Antony", "Naveen", "Gomathi", "Karthik"]

data = []

for i in range(100):
    row = {
        "Customer": random.choice(customers),
        "Location": random.choice(locations),
        "Generator": random.choice(generators),
        "Fault": random.choice(faults),
        "Service_Date": fake.date_between(start_date='-1y', end_date='today'),
        "Action_Taken": random.choice(actions),
        "Engineer": random.choice(engineers)
    }
    data.append(row)

df = pd.DataFrame(data)

df.to_excel("data/amc_service_data.xlsx", index=False)

print("Excel file created successfully!")