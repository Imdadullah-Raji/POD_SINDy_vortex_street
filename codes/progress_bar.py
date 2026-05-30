import time
num_timesteps = 300
for i in range(num_timesteps):
    # Print progress as a percentage
    print(f"Processing: [{i+1}/{num_timesteps}] ({(i+1)/num_timesteps*100:.1f}%)", end="\r")
    time.sleep(0.2)