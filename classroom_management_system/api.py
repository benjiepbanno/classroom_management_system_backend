from ninja import NinjaAPI
from students.api import router as students_router
from instructors.api import router as instructors_router

api = NinjaAPI()

api.add_router("/classroom/students", students_router, tags=["Students"])
# api.add_router("/classroom/instructors", instructors_router, tags=["Instructors"])