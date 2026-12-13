from modules.log_manager import load_logs
from modules.analyzer import analyze_ip, count_failed_attempts
from modules.detector import detect_brute_force
# from modules.reporter import generate_report

logs = load_logs()

print(count_failed_attempts(logs))
print(analyze_ip(logs, "192.168.1.10"))
print(detect_brute_force(logs))