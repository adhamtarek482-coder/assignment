import threading
import time

receptionist = threading.Semaphore(1)

def enter_examinationroom(n):
    print(f"Patient {n} is waiting for his turn")
    receptionist.acquire()
    print(f"Patient {n} is in the examinationroom")
    time.sleep(5)
    print(f"Patient {n} is out of the examinationroom")
    receptionist.release()

Patients = []
for i in range(10):
    Patient = threading.Thread(target=enter_examinationroom, args=(i,))
    Patients.append(Patient)
    Patient.start()