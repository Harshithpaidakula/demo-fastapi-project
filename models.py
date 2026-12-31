from sqlalchemy import Column,Integer,String,Boolean,DateTime,Text , Date, Time

from sqlalchemy.sql import func

from database import Base

from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship



class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key= True , nullable = False)
    username = Column(String, unique = True , nullable= False)
    email = Column(String, unique= True , nullable = False)
    fullname = Column(String,nullable = False)
    password_hash = Column(String, nullable = False)
    role = Column(String,default = "Student",nullable= False)
    isactive = Column(Boolean,default = True,nullable = False)
    created_at = Column(DateTime(timezone=True), server_default= func.now())

    student_profile = relationship(
        "StudentProfile" , 
        back_populates="user",
        uselist= False)
    
    examiner_profile = relationship(
        "ExaminerProfile",
          back_populates = "user",
          uselist= False)
    
class StudentProfile(Base):
    __tablename__ = "student_profiles"

    student_id = Column(Integer, primary_key = True , nullable = False)
    user_id = Column(Integer , ForeignKey("users.id") , unique = True ,nullable = False)
    student_number = Column(String , nullable = True)
    roll_number = Column(String, nullable = True)
    department = Column(String, nullable = True)
    programme = Column(String,nullable = True)
    semester = Column(Integer , nullable = True)
    year_of_study = Column(Integer , nullable = True)
    contact_details = Column(String , nullable = True)

    user = relationship(
        "User",
        back_populates= "student_profile") # User is other class name,back_pop is saying oppsite sides and adding that opposite attribute name

    bookings = relationship("Booking",back_populates="studentprofile")
    evaluations = relationship("Evaluation",back_populates="studentprofile")
class ExaminerProfile(Base):
    __tablename__ = "examiner_profiles"

    examiner_id = Column(Integer, primary_key = True , nullable = False)
    user_id     = Column(Integer, ForeignKey("users.id") , unique = True ,nullable = False)
    contact_details = Column(String, nullable = False)
    department  = Column(String, nullable = False)
    designation = Column(String , nullable = False)
    employee_code = Column(String, nullable = False)
    status        = Column(String , default = "Active")

    user = relationship(
        "User",
        back_populates="examiner_profile")

    examination_slots = relationship(
                        "ExaminationSlot",
                        back_populates= "examiner_profile")

    examinations = relationship(
        "Examination",
        back_populates= "examiner_profile"
    )

    evaluations = relationship("Evaluation",back_populates="examinerprofile")

class Course(Base):
    __tablename__ = "courses"
    course_id = Column(Integer,primary_key = True, nullable = False)
    course_code = Column(String ,unique = True, nullable = False)
    course_name = Column(String, nullable = False)
    course_description = Column(Text, nullable = True)
    status = Column(String, default = "Active")

    examinations = relationship(
                   "Examination",
                    back_populates= "course"
                                )
    
    

class Examination(Base):
    __tablename__ = "examinations"

    exam_id = Column(Integer,primary_key= True ,nullable = False)
    course_id = Column(Integer,ForeignKey("courses.course_id"),nullable = False)
    examiner_id = Column(Integer,ForeignKey("examiner_profiles.examiner_id"),nullable = True)
    title = Column(String,nullable = False)
    description = Column(Text,nullable= True)
    maximum_marks = Column(Integer,nullable = False)
    status = Column(String , default = "Draft" , nullable = False)
    created_at = Column(DateTime(timezone=True), server_default= func.now())


    course = relationship(
             "Course",
             back_populates= "examinations")

    examination_rubrics = relationship(
             "ExaminationRubric",
             back_populates= "examination"
    )

    examination_slots = relationship(
                        "ExaminationSlot",
                        back_populates= "examination"
    )

    examiner_profile = relationship(
                       "ExaminerProfile",
                       back_populates="examinations")

class ExaminationRubric(Base):
    __tablename__ = "examination_rubrics"

    rubric_id =  Column(Integer,primary_key= True , nullable= False)
    examination_id = Column(Integer , ForeignKey("examinations.exam_id"),nullable = False)
    criteria = Column(String , nullable = False)
    description = Column(Text, nullable = True)
    max_marks = Column(Integer , nullable = False)

    examination = relationship(
                  "Examination",
                  back_populates= "examination_rubrics"
                  )



class ExaminationSlot(Base):
    __tablename__ = "examination_slots"

    slot_id = Column(Integer , primary_key= True , nullable = False)
    examination_id = Column(Integer , ForeignKey("examinations.exam_id"),nullable = False)
    examiner_id = Column(Integer , ForeignKey("examiner_profiles.examiner_id"),nullable = False)
    slot_date = Column(Date, nullable = False)
    start_time = Column(Time , nullable = False)
    end_time = Column(Time , nullable = False)
    capacity = Column(Integer, nullable = False)
    booked_count = Column(Integer , nullable = False , default = 0)
    status = Column(String ,nullable=False ,default = "Active")


    examination = relationship(
                  "Examination",
                  back_populates= "examination_slots")

    examiner_profile = relationship(
                       "ExaminerProfile",
                        back_populates="examination_slots"
    )

    bookings = relationship(
                "Booking",
                back_populates= "slot"

    )


class Booking(Base):
    __tablename__ = "bookings"

    booking_id = Column(Integer,primary_key= True , nullable = False)
    student_id = Column(Integer,ForeignKey("student_profiles.student_id"),nullable = False)
    slot_id    = Column(Integer,ForeignKey("examination_slots.slot_id"),nullable = False)
    created_at = Column(DateTime(timezone=True), server_default= func.now())
    status     = Column(String, default = "Booked" , nullable = False)


    studentprofile = relationship(
                     "StudentProfile",
                     back_populates="bookings")
    
    slot = relationship(
           "ExaminationSlot",
            back_populates="bookings"
    )

    evaluation = relationship("Evaluation",back_populates= "booking",uselist= False)

class Evaluation(Base):
    __tablename__ = "evaluations"


    evaluation_id = Column(Integer,primary_key= True,nullable = False)
    booking_id    = Column(Integer,ForeignKey("bookings.booking_id"),unique = True ,nullable = False)
    student_id    = Column(Integer,ForeignKey("student_profiles.student_id"),nullable = False)
    examiner_id   = Column(Integer,ForeignKey("examiner_profiles.examiner_id"),nullable = False)
    marks         = Column(Integer, nullable = False)
    feedback      = Column(Text,nullable = True)
    is_published  = Column(Boolean , default = "False",nullable = False)
    created_at    = Column(DateTime(timezone=True), server_default= func.now())


    booking = relationship("Booking",back_populates= "evaluation")
    studentprofile = relationship("StudentProfile", back_populates= "evaluations")
    examinerprofile = relationship("ExaminerProfile",back_populates= "evaluations")