from datetime import datetime 

def get_current_date() : 
    today = datetime.now()
    current_date = today.strftime("%d %B %Y")
    return current_date

def get_current_time() : 
    now = datetime.now()
    current_time = now.strftime("%I : %M %p")
    return current_time
