from datetime import date

def get_message():
    day_name, dt = get_today_dayname ()
    #message = "Wonderful" + day_name + ", this "+ str(dt)
    message = "Wonderful " + day_name 
    return message

def get_today_dayname():
    today = date.today()
    day_name = today.strftime("%A")  # Full name of the weekday
    dt = today.strftime("%d-%m-%Y")  # Day-Month-Year
    return day_name, date