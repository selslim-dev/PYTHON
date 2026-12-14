from modules.analyzer import count_failed_attempts
def detect_brute_force(logs):
    suspicious_ips = []
    failed_attempts = count_failed_attempts(logs)
    for key, value in failed_attempts.items():
        if value >= 3:
            suspicious_ips.append(key)
    return suspicious_ips

def detect_anomalies(logs):
    pass