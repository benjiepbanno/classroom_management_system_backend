students: list[dict] = []

from .schemas import PostStudentRequest, PatchStudentRequest


# TODO: Implement the following utility functions:
#
# get_students()
#   - Returns all students in the list
#   - Follow return convention: (result, None)
#
# get_student(id)
#   - Searches for a student with matching id
#   - On success: return (student, None)
#   - On failure: return (None, "Student not found.")
#
# post_student(payload)
#   - Creates a new student dictionary from the payload
#   - If a student with the same id exists, return (None, "Student ID already exists.")
#   - Otherwise append to the list and return (student, None)
#
# patch_student(id, payload)
#   - Finds a student by id and updates the fields provided
#   - On success: return (student, None)
#   - On failure: return (None, "Student not found.")
#
# delete_student(id)
#   - Finds and removes a student by id
#   - On success: return (student, None)
#   - On failure: return (None, "Student not found.")
