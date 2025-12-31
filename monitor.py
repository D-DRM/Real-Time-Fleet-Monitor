import time
import random

def start_monitoring(v_id, speed_limit):
    print(f"Starting Live Monitor for {v_id}")
    print(f"Speed Limit: {speed_limit} km/h\n")
    
    speeding_duration = 0  # To 'count' the seconds
    
    try:
        while True:
            # 1. Simulate a live speed update (randomly between 40 and 100)
            current_speed = random.randint(40, 100)
            
            # 2. Logic to check the speed
            if current_speed > speed_limit:
                speeding_duration += 1
                status = "SPEEDING"
            else:
                speeding_duration = 0 # Reset if they slow down
                status = "OK"
            
            print(f"Vehicle: {v_id} | Speed: {current_speed} km/h | Status: {status} | Duration: {speeding_duration}s")

            # 3. Alert logic: Only trigger if speeding for 3+ seconds
            if speeding_duration >= 3:
                print(f"\n RECKLESS DRIVING ALERT: {v_id} is speeding for {speeding_duration} seconds \n")
            
            # 4. Waiting for 1 second before the next 'ping'
            time.sleep(1) 
            
    except KeyboardInterrupt:
        print("\nMonitoring stopped. Closing stream")

if __name__ == "__main__":
    # Testing the  monitoring for one vehicle with an 80km/h limit
    start_monitoring("TRUCK-7721", 80)