from models import StudentModel, ClassroomModel, ClassroomStatus
from sqlalchemy.orm import Session, joinedload
from schemas import StudentBase
from collections.abc import Callable


def query_all(db:Session):
    return db.query(StudentModel).all()

duplicate_student_code:Callable[[Session, str], StudentModel | None] = lambda the_data, student_code: the_data.query(StudentModel).filter(StudentModel.student_code == student_code).first()
duplicate_student_email:Callable[[Session, str], StudentModel | None] = lambda the_data, email: the_data.query(StudentModel).filter(StudentModel.email == email).first()
find_classroom: Callable[[Session, int], ClassroomModel | None] = lambda the_data, classroom_id: the_data.query(ClassroomModel).filter(ClassroomModel.id == classroom_id).first()

count_the_student_in_the_class_by_id: Callable[[Session, int], int] = lambda the_data, class_id: the_data.query(StudentModel).filter(StudentModel.class_id == class_id).count()

def post_new_student(new_student: StudentBase, db: Session):
    check_dup_student = duplicate_student_code(db, new_student.student_code)
    check_dup_email = duplicate_student_email(db, new_student.email)
    
    if check_dup_student:
        return "DUPLICATE STUDENT CODE"
    if check_dup_email:
        return "DUPLICATE STUDENT EMAIL"
    check_found_class = find_classroom(db, new_student.class_id)
    if not check_found_class:
        return "NOT FOUND CLASS"
    if check_found_class.status != ClassroomStatus.ACTIVE:
        return "THIS CLASS IS NOT ACTIVATE"
    
    current_count = count_the_student_in_the_class_by_id(db, new_student.class_id)
    # print(current_count)
    if current_count >= check_found_class.max_students:
        return "THIS CLASS IS HAVE ENOUGH STUDENT !"
    
    
    new_data = StudentModel(
        student_code = new_student.student_code,
        full_name = new_student.full_name,
        email = new_student.email,
        class_id = new_student.class_id,
        age = new_student.age,
        gender = new_student.gender
    )
    db.add(new_data)
    db.commit()
    db.refresh(new_data)
    the_student_just_add = db.query(StudentModel).options(joinedload(StudentModel.classroom)).filter(StudentModel.id == new_data.id).first()
    return the_student_just_add

duplicate_student_code_but_for_update:Callable[[Session, str, int], StudentModel | None] = lambda the_data, student_code, student_id: the_data.query(StudentModel).filter(StudentModel.student_code == student_code, StudentModel.id != student_id).first()
duplicate_student_email_but_for_update: Callable[[Session, str, int], StudentModel | None] = lambda the_data, student_email, student_id: the_data.query(StudentModel).filter(StudentModel.email == student_email, StudentModel.id != student_id).first()
count_the_student_in_the_class_by_id_but_for_update: Callable[[Session, int, int], int] = lambda the_data, class_id, student_id: the_data.query(StudentModel).filter(StudentModel.class_id == class_id, StudentModel.id != student_id).count()
def update_student(student_id: int,update_student: StudentBase, db:Session):
    student = find_student_by_id(student_id,db)
    check_dup_student = duplicate_student_code_but_for_update(db, update_student.student_code, student_id)
    check_dup_email = duplicate_student_email_but_for_update(db, update_student.email, student_id)
    check_found_class = find_classroom(db, update_student.class_id)
    
    if student is None: 
        return "NOT FOUND STUDENT ID"
    if check_dup_student:
        return "DUPLICATE STUDENT CODE"
    if check_dup_email:
        return "DUPLICATE STUDENT EMAIL"
    if not check_found_class:
        return "NOT FOUND CLASS"
    if check_found_class.status != ClassroomStatus.ACTIVE:
        return "THIS CLASS IS NOT ACTIVATE"
    
    current_count = count_the_student_in_the_class_by_id_but_for_update(db, update_student.class_id, student_id)
    # print(current_count)
    if current_count >= check_found_class.max_students:
        return "THIS CLASS IS HAVE ENOUGH STUDENT !"
    for key, value in update_student.model_dump(exclude_unset=True).items():
        setattr(student, key, value)
        
    db.commit()
    db.refresh(student)
    return student
def find_student_by_id(student_id: int, db: Session):
    return db.query(StudentModel).filter(StudentModel.id == student_id).first()
