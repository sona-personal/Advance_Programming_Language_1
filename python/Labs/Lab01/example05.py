# Arithmetic operators

'''Convert video duration from seconds to minutes and seconds'''

total_seconds = int(input("Enter video duration in secounds : "))
minutes = total_seconds // 60


seconds = total_seconds % 60
print(f"Duration : {minutes} minutes and {seconds} seconds")