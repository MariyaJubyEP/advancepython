class Hospital():
    def __init__(self):
        self.hosname=input("enter the hospital name")
        self.location=input("enter the hospital location")
        self.phone=int(input("enter the phone no"))
    def show_hosinfo(self):
        print("Hospital info:")
        print("Hospital name:", self.hosname)
        print("Hospital location :", self.location)
        print("Hospital phone number:",self.phone)
class Department():
    def __init__(self):
        self.department=input("enter the department name")
        self.doctorname=input("enter the doctor name")
    def show__deptinfo(self):
        print("Department info:")
        print("Department name:", self.department)
        print("Doctor name:", self.doctorname)
class Patient(Hospital,Department):
    def __init__(self):
        Hospital.__init__(self)
        Department.__init__(self)
        # super().Hospital()
        self.name=input("enter the patient name")
        self.age=int(input("enter the patient age"))
        self.gender=input("enter the gender")
        self.admissiondate=input("enter the patient admission date(yyyy-MM-DD):")
        self.bedno=int(input("enter the patient bedno"))
        self.discharge_date=""
        #self.dischargedate=input("enter the patient discharge date(YYYY-MM-DD):")
    # def set_discharge(self,date):
    #     print("Discharge info:")
    #     if(self.dischargedate==date):
    #         print("Patient discharged")
    #     else:
    #         print("patient not discharged")
    def set_discharge(self):
        self.discharge_date=input("enter the discharge date")
    def get_summary(self):
        print("patient summary")
        self.show_hosinfo()
        self.show__deptinfo()
        print("Patient info:")
        print("Patient name:",self.name)
        print("Patient age:",self.age)
        print("Patient gender:",self.gender)
        print("Admission date:",self.admissiondate)
        print("Bed no:",self.bedno)
        if(self.discharge_date!=""):
            print("discharge date:",self.discharge_date)
        else:
            print("not discahrged")
        #("Discharge date:",self.dischargedate)
p1=Patient()
p1.get_summary()
p1.set_discharge()
p1.get_summary()