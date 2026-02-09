import psutil

def get_pc_stats():
    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory().percent
    return f"CPU usage is {cpu}% and RAM usage is {ram}%"
