def count_failed_attempts(logs):
    failed_attempts = dict()
    for log in logs:
        ip, username, status, time = log
        if status == "FAILED":
          if ip in failed_attempts:
             failed_attempts[ip] += 1
          else:
             failed_attempts[ip] = 1
    return failed_attempts

def analyze_ip(logs, target_ip):
    total_events = 0
    successful_logins = 0
    failed_logins = 0
    unique_usernames = []

    for log in logs:
        ip, username, status, time = log
        if ip == target_ip:
           if username not in unique_usernames:
               unique_usernames.append(username)
           total_events += 1
           if status == "SUCCESS":
              successful_logins += 1
           elif status == "FAILED":
              failed_logins += 1

    if total_events == 0:
       return {}
    else:
        return {
            "ip": target_ip,
            "total_events": total_events,
            "successful_logins": successful_logins,
            "failed_logins": failed_logins,
            "unique_usernames": unique_usernames
        }
