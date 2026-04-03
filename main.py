import message_manager

def main():
    # Requirement #1: Create table if not exists
    global msg 
    msg = message_manager.get_message()

if __name__ == "__main__":
    main()

print ("Have a " + msg)