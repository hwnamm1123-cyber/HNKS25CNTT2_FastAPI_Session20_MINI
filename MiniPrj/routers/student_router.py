from fastapi import APIRouter, status, HTTPException
from fastapi.requests import Request
from database import database
from respond import StandardResponse
from schemas import StudentOutput, StudentBase, StudentOutputForAdding
from services import query_all, post_new_student, find_student_by_id, update_student

router = APIRouter(
    prefix="/students",
    tags=["Student"]
)

@router.get("/", response_model=StandardResponse[list[StudentOutput]], status_code=status.HTTP_200_OK)
def get_all_student(request:Request, db: database):
    return StandardResponse(
        statusCode=status.HTTP_200_OK,
        message= "Lấy danh sách sinh viên thành công!",
        data = query_all(db),
        error=None,
        path= request.url.path
    )
@router.get("/{student_id}", response_model=StandardResponse[StudentOutput],status_code=status.HTTP_200_OK)
def get_detail_student(request: Request,student_id: int , db:database):
    check = find_student_by_id(student_id, db)
    if check is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"KHông tìm thấy sinh viên có mã {student_id}"
        )
    return StandardResponse(
        statusCode=status.HTTP_200_OK,
        message="Chi tiết học sinh !",
        data=check,
        error=None,
        path=request.url.path
    )
@router.post("/", response_model=StandardResponse[StudentOutputForAdding], status_code=status.HTTP_201_CREATED)
def create_student(request: Request, student_new: StudentBase, db: database):
    check = post_new_student(student_new, db)
    if check == "DUPLICATE STUDENT CODE":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã sinh viên đã tồn tại"
        )
    if check == "DUPLICATE STUDENT EMAIL":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email sinh viên đã tồn tại"
        )
    if check == "THIS CLASS IS NOT ACTIVATE":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Lớp này đã khóa !"
        )
    if check == "THIS CLASS IS HAVE ENOUGH STUDENT !":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Lớp này đã đủ sinh viên !"
        )
    
    if check == "NOT FOUND CLASS":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy lớp học"
        )
    return StandardResponse(
        statusCode=status.HTTP_201_CREATED,
        message="Thêm mới sinh viên thành công!",
        error=None,
        data=check,
        path= request.url.path
    )
@router.put("/{student_id}", response_model=StandardResponse[StudentOutput], status_code=status.HTTP_202_ACCEPTED)
def put_student(request: Request, student_id: int, student_up: StudentBase, db: database):
    check = update_student(student_id, student_up, db)
    if check == "NOT FOUND STUDENT ID":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sinh viên không tồn tại"
        )
    if check == "DUPLICATE STUDENT CODE":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã sinh viên đã tồn tại"
        )
    if check == "DUPLICATE STUDENT EMAIL":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email sinh viên đã tồn tại"
        )
    if check == "THIS CLASS IS NOT ACTIVATE":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Lớp này đã khóa !"
        )
    if check == "THIS CLASS IS HAVE ENOUGH STUDENT !":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Lớp này đã đủ sinh viên !"
        )
    
    if check == "NOT FOUND CLASS":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy lớp học"
        )
    return StandardResponse(
        statusCode=status.HTTP_202_ACCEPTED,
        message="Cập nhật thành công !",
        error= None,
        data=check,
        path = request.url.path
    )