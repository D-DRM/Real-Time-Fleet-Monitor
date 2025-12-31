# Real-Time Fleet Monitoring Simulator 

### Overview
A data streaming simulator that mimics a live telemetry feed from a vehicle. It monitors driver behavior every second and triggers alerts based on persistent patterns rather than single data points.

### Key Features
* **Live Stream Simulation:** Uses the `time` and `random` libraries to generate a continuous flow of speed data.
* **Pattern-Based Alerting:** Specifically flags **"Reckless Driving"** only if a vehicle stays over the speed limit for 3 or more consecutive seconds.

### The Challenges faced
* **State Management:** The hardest part was the logic for the "3-second alert." I had to ensure the **speeding counter resets to zero** the moment the driver slows down. If I didn't reset it, a driver could be flagged as "reckless" just for speeding three times in one day, which would be a false positive in a real fleet system.
* **Infinite Loops:** Learning to manage a `while True` loop that runs indefinitely without crashing or consuming 100% of the CPU.