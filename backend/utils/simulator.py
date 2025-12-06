import random

def generate_sensor_data():
    return {
        "moisture": random.uniform(20, 60),
        "temperature": random.uniform(20, 40),
        "humidity": random.uniform(40, 80),
    }



