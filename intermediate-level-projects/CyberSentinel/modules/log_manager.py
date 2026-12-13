def load_logs():
    with open("data/logs.txt", "r") as file:
        logs = []

        for line in file:
            event = tuple(line.strip().split(","))
            logs.append(event)
    return logs

def display_logs(logs):
    if not logs:
        print("Empty log")
        return  
    
    number_events = 0

    for log in logs:
        ip, username, status, time = log
        print(f"IP: {ip} | Username: {username} | Status: {status} | Time: {time}")
        number_events += 1

    print(f"Total events: {number_events}")
   
