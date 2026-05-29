import pandas as pd
import random
from datetime import datetime, timedelta

locations = ["Andheri", "Bandra", "Dadar", "Thane", "Airport", "Borivali", "Powai"]

data = []

start_date = datetime(2024, 1, 1)

for i in range(50000):
    booking_id = i + 1
    customer_id = random.randint(100, 5000)
    
    pickup = random.choice(locations)
    drop = random.choice(locations)
    
    distance = round(random.uniform(2, 25), 2)
    fare = round(distance * random.uniform(15, 25), 2)
    
    time = start_date + timedelta(minutes=random.randint(0, 60*24*30))
    
    status = random.choices(
        ["Completed", "Cancelled"],
        weights=[80, 20]
    )[0]
    
    payment = random.choice(["Cash", "Online"])
    
    data.append([
        booking_id, customer_id, pickup, drop,
        distance, fare, time, status, payment
    ])

df = pd.DataFrame(data, columns=[
    "booking_id","customer_id","pickup_location","drop_location",
    "trip_distance","fare_amount","booking_time","ride_status","payment_type"
])

df.to_csv("data/cab_data.csv", index=False)

print("Dataset created successfully!")