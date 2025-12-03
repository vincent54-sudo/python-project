from PyQt5 import uic
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
import pyodbc, sys

# ================= Database Connection =================
class Database:
    def __init__(self):
        self.conn = pyodbc.connect(
            "DRIVER={ODBC Driver 17 for SQL Server};"
            "SERVER=DESKTOP-9UFMAPQ;"       # Your server
            "DATABASE=Hospital;"             # Your actual database
            "Trusted_Connection=yes;"
        )
        self.cursor = self.conn.cursor()

    def fetch_all(self):
        self.cursor.execute("SELECT * FROM Patients ORDER BY PatientID")
        return self.cursor.fetchall()

    def insert(self, data):
        self.cursor.execute("""
            INSERT INTO Patients
            (FirstName, SecondName, Gender, Age, BloodGroup, Phone, Email, Disease, DoctorAssigned, AdmissionDate)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, data)
        self.conn.commit()

    def update(self, data):
        self.cursor.execute("""
            UPDATE Patients
            SET FirstName=?, SecondName=?, Gender=?, Age=?, BloodGroup=?, Phone=?, Email=?, Disease=?, DoctorAssigned=?, AdmissionDate=?
            WHERE PatientID=?
        """, data)
        self.conn.commit()

    def delete(self, pid):
        self.cursor.execute("DELETE FROM Patients WHERE PatientID=?", pid)
        self.conn.commit()

    def search(self, keyword):
        self.cursor.execute("SELECT * FROM Patients WHERE FirstName LIKE ?", ('%' + keyword + '%',))
        return self.cursor.fetchall()


# ================= GUI Application =================
class HospitalApp(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("mainwindow.ui", self)

        self.db = Database()
        self.records = []
        self.index = 0

        # Connect buttons
        self.btnAdd.clicked.connect(self.add)
        self.btnSave.clicked.connect(self.save)
        self.btnUpdate.clicked.connect(self.update)
        self.btnDelete.clicked.connect(self.delete)
        self.btnSearch.clicked.connect(self.search)
        self.btnNext.clicked.connect(self.next)
        self.btnPrevious.clicked.connect(self.prev)
        self.btnCancel.clicked.connect(self.refresh)

        # Load initial data
        self.refresh()

    def display(self):
        if not self.records:
            self.clear()
            return
        r = self.records[self.index]
        self.txtPatientID.setText(str(r[0]))
        self.txtFirstName.setText(r[1])
        self.txtSecondName.setText(r[2])
        self.txtGender.setText(r[3])
        self.txtAge.setText(str(r[4]))
        self.txtBloodGroup.setText(r[5])
        self.txtPhone.setText(r[6])
        self.txtEmail.setText(r[7])
        self.txtDisease.setText(r[8])
        self.txtDoctorAssigned.setText(r[9])
        self.txtAdmissionDate.setText(str(r[10]))

    def clear(self):
        self.txtPatientID.clear()
        self.txtFirstName.clear()
        self.txtSecondName.clear()
        self.txtGender.clear()
        self.txtAge.clear()
        self.txtBloodGroup.clear()
        self.txtPhone.clear()
        self.txtEmail.clear()
        self.txtDisease.clear()
        self.txtDoctorAssigned.clear()
        self.txtAdmissionDate.clear()

    def refresh(self):
        self.records = self.db.fetch_all()
        self.index = 0
        self.display()

    def add(self):
        self.clear()

    def save(self):
        try:
            data = (
                self.txtFirstName.text(), self.txtSecondName.text(), self.txtGender.text(),
                int(self.txtAge.text()), self.txtBloodGroup.text(), self.txtPhone.text(),
                self.txtEmail.text(), self.txtDisease.text(), self.txtDoctorAssigned.text(),
                self.txtAdmissionDate.text()
            )
            self.db.insert(data)
            QMessageBox.information(self, "Success", "Record Saved")
            self.refresh()
        except Exception as e:
            QMessageBox.warning(self, "Error", f"{e}")

    def update(self):
        try:
            data = (
                self.txtFirstName.text(), self.txtSecondName.text(), self.txtGender.text(),
                int(self.txtAge.text()), self.txtBloodGroup.text(), self.txtPhone.text(),
                self.txtEmail.text(), self.txtDisease.text(), self.txtDoctorAssigned.text(),
                self.txtAdmissionDate.text(), int(self.txtPatientID.text())
            )
            self.db.update(data)
            QMessageBox.information(self, "Updated", "Record Updated")
            self.refresh()
        except Exception as e:
            QMessageBox.warning(self, "Error", f"{e}")

    def delete(self):
        try:
            self.db.delete((int(self.txtPatientID.text()),))
            QMessageBox.information(self, "Deleted", "Record Deleted")
            self.refresh()
        except Exception as e:
            QMessageBox.warning(self, "Error", f"{e}")

    def search(self):
        self.records = self.db.search(self.txtFirstName.text())
        self.index = 0
        self.display()

    def next(self):
        if self.index < len(self.records) - 1:
            self.index += 1
            self.display()

    def prev(self):
        if self.index > 0:
            self.index -= 1
            self.display()


# ================= Run Application =================
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HospitalApp()
    window.show()
    sys.exit(app.exec_())