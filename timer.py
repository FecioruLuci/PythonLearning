import time

q = int(input("Cat vrei sa fie timerul??\n"))

for counter in range(q,0, -1):
    seconds = counter % 60
    minutes = int(counter / 60) % 60
    ora = int(counter / 3600)
    print(f"{ora:02}:{minutes:02}:{seconds:02}")
    time.sleep(1)
