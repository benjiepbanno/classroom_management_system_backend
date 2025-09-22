from ninja import Router

router = Router()

from .schemas import PostStudentRequest, PatchStudentRequest
from .utils import get_students, get_student, post_student, patch_student, delete_student


# TODO: Implement the following API routes:
# 1. GET /api/students/        → Calls get_students() and returns {"body": ..., "error": ...}
# 2. GET /api/students/{id}    → Calls get_student(id) and returns {"body": ..., "error": ...}
# 3. POST /api/students/       → Calls post_student(payload) with PostStudentRequest
# 4. PATCH /api/students/{id}  → Calls patch_student(id, payload) with PatchStudentRequest
# 5. DELETE /api/students/{id} → Calls delete_student(id)

# Hints:
# - Each function must be decorated with @router.<method>
# - Each must return a dict with "body" and "error" keys
# - Pass parameters correctly (request, id, payload, etc.)
