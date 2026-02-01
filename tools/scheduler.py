
import time
import subprocess
import sys
import datetime

def run_scheduler(interval=60):
    print(f"[*] System Pilot Scheduler Active. Running pipeline every {interval} seconds.")
    print("[*] Press Ctrl+C to stop.")
    
    try:
        while True:
            timestamp = datetime.datetime.now().isoformat()
            print(f"\n[+] Triggering Pipeline at {timestamp}")
            
            # Run main.py
            # Using same python interpreter
            result = subprocess.run([sys.executable, "main.py"], capture_output=True, text=True)
            
            if result.returncode == 0:
                print(result.stdout)
                print("[+] Pipeline Success.")
            else:
                print("[-] Pipeline Error:")
                print(result.stderr)
            
            print(f"[*] Sleeping for {interval} seconds...")
            time.sleep(interval)
            
    except KeyboardInterrupt:
        print("\n[*] Scheduler Stopped by User.")
        sys.exit(0)

if __name__ == "__main__":
    run_scheduler()
