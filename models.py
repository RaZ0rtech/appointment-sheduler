import json
class Client:
    def __init__(self,name):
        self.name= name.strip()
    
    def is_valid(self):
        return len(self.name) >0     


class Appointment:
    def __init__(self, id, client, day, slot):
        self.id= id.strip()
        self.client = client
        self.day = day.strip()
        self.slot = slot

    def to_dict(self):
      return  {"id": self.id, "client": self.client.name, "day": self.day, "slot":self.slot}

class Day:
    def __init__(self,name):
       self.name= name.strip()
       self.slots = [None]*8

    def is_free(self,slot):
        return self.slots[slot-1] is None

    def free_slots(self):
        free = []
        for i in range(8):
            if self.slots[i] is None:
                free.append(i + 1)
        return free

    def longest_free_run(self):
        best = 0
        current = 0
        for slot in self.slots:
            if slot is None:
                current = current + 1
                if current > best:
                    best = current
            else:
                current = 0
        return best

class Scheduler:
    def __init__(self):
        self.days={
            "Monday": Day("Monday"),
            "Tuesday": Day("Tuesday"),
            "Wednesday": Day("Wednesday"),
            "Thursday": Day("Thursday"),
            "Friday": Day("Friday")
        }
        self.appointments= {}

    def book(self, id, name, day_name, slot):
        if id in self.appointments:
            return False
        if day_name not in self.days:
            return False
        if slot<1 or slot>8:
            return False
        day=self.days[day_name]
        if not day.is_free(slot):
            return False
        client=Client(name)
        if not client.is_valid():
            return False
        appt=Appointment(id, client, day_name, slot)
        self.appointments[id]= appt
        day.slots[slot-1]= id
        return True     

    def cancel(self,appt_id):
        if appt_id not in self.appointments:
            return False
        appt = self.appointments[appt_id]
        day= self.days[appt.day]
        day.slots[appt.slot-1] = None
        del self.appointments[appt_id]
        return True

    def move(self, appt_id, new_day, new_slot):
        if appt_id not in self.appointments:
            return False
        if new_day not in self.days:
            return False
        if new_slot< 1 or new_slot> 8:
            return False
        target= self.days[new_day]
        if not target.is_free(new_slot):
            return False                    
        appt =self.appointments[appt_id]
        old_day =self.days[appt.day]
        old_day.slots[appt.slot -1] =None    
        target.slots[new_slot -1] =appt_id   
        appt.day =new_day                     
        appt.slot =new_slot
        return True
    
    def save(self,filename):
        data =[]
        for appt in self.appointments.values():
            data.append(appt.to_dict())
        with open(filename, "w") as f:
            json.dump(data, f)
        return True

    def load(self, filename):
        try:
            with open(filename, "r") as f:
                data =json.load(f)
        except FileNotFoundError:
            return False
        self.__init__()
        for item in data:
            self.book(item["id"], item["client"], item["day"], item["slot"])
        return True
           



                    
