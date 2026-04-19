import numpy as np

def detect_drift(old_data, new_data):
    old_mean = np.mean(old_data)
    new_mean = np.mean(new_data)

    drift = abs(old_mean - new_mean)

    if drift > 5:
        return True
    return False