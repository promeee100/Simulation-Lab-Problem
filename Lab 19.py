import random

# Number of patients
patients = 30
arrival_time = 0

# Resource availability times
triage_free = 0
doctors = [0, 0]   # 2 doctors
discharge_free = 0

# Statistics
total_wait = 0
max_wait = 0

for i in range(patients):
    # Patient arrival (1-4 minutes interval)
    arrival_time += random.randint(1, 4)

    # ---------------- Triage ----------------
    triage_time = random.randint(2, 5)
    triage_start = max(arrival_time, triage_free)

    wait = triage_start - arrival_time
    total_wait += wait
    max_wait = max(max_wait, wait)

    triage_end = triage_start + triage_time
    triage_free = triage_end

    # ---------------- Treatment ----------------
    # Select doctor who becomes free earliest
    doctor_index = doctors.index(min(doctors))

    treatment_time = random.randint(5, 10)
    treatment_start = max(triage_end, doctors[doctor_index])

    wait = treatment_start - triage_end
    total_wait += wait
    max_wait = max(max_wait, wait)

    treatment_end = treatment_start + treatment_time
    doctors[doctor_index] = treatment_end

    # ---------------- Discharge ----------------
    discharge_time = random.randint(1, 3)
    discharge_start = max(treatment_end, discharge_free)
    discharge_end = discharge_start + discharge_time

    discharge_free = discharge_end

# Final calculations
avg_wait = total_wait / patients

# Output
print(" Emergency Room Simulation ")
print("Total Patients:", patients)
print("Average Waiting Time:", round(avg_wait, 2), "minutes")
print("Maximum Waiting Time:", max_wait, "minutes")