CREATE DATABASE Hospital;
GO

USE Hospital;
GO


CREATE TABLE Patients(PatientID INT IDENTITY(1,1) PRIMARY KEY, FirstName varchar(50), SecondName varchar(50), Gender varchar(15), Age int, BloodGroup varchar(10), Phone varchar(26), Email varchar(100), Disease varchar(70), DoctorAssigned varchar(100), AdmissionDate DATE);
GO



SELECT * FROM Patients;
