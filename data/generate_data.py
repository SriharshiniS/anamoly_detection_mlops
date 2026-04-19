import numpy as np
import pandas as pd

def generate_data(n=1000):
    np.random.seed(42)
    data = np.random.normal(50, 10, n)

    # inject anomalies
    anomalies = np.random.uniform(100, 150, 20)
    data[:20] = anomalies

    df = pd.DataFrame({"value": data})
    df.to_csv("data/data.csv", index=False)

    print("Data generated!")

if __name__ == "__main__":
    generate_data()