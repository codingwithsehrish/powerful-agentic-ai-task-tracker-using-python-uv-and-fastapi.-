# from fastapi import FastAPI

# app = FastAPI()
# # three alag alag task define kre h,
# task1_completed = False
# task2_completed = False
# task3_completed = False


# @app.get("/")
# def read_root():
#     return {"message": "welcome to Agentic ai task Tracker! "}

# @app.get("/status")
# def get_status():
#     return{
#         "task1_completed" : task1_completed,
#         "task2_completed" : task2_completed,
#         "task3_completed" : task3_completed
#     }

# # task ko jab ppost krwana hoga tab hum ye krte h:
# @app.post("/complete_task/{task_id}")
# def complete_task(task_id: int):
# # global likh kr sare task ko call krege yahan global value k liye:
#     global task1_completed, task2_completed, task3_completed

#     if task_id == 1:
#         task1_completed = True
#         return{"message": "task 1 completed."}
#     elif task_id ==2:
#         if not task1_completed:
#             return{
#                 "error": " task 1 must be completed first"}
#         task2_completed = True
#         return("message", "Task 2 completed first")
#     task2_completed = True 
#     return{"message": "task 3 completed."}

# else:  
#     return {"error": "invalid task ID"}

from fastapi import FastAPI

app = FastAPI()

# three alag alag task define kre h,
task1_completed = False
task2_completed = False
task3_completed = False

@app.get("/")
def read_root():
    return {"message": "welcome to Agentic ai task Tracker!"}

@app.get("/status")
def get_status():
    return {
        "task1_completed": task1_completed,
        "task2_completed": task2_completed,
        "task3_completed": task3_completed
    }

# task ko jab post krwana hoga tab hum ye krte h:
@app.post("/complete_task/{task_id}")
def complete_task(task_id: int):
    global task1_completed, task2_completed, task3_completed

    if task_id == 1:
        task1_completed = True
        return {"message": "Task 1 completed."}

    elif task_id == 2:
        if not task1_completed:
            return {"error": "Task 1 must be completed first"}
        task2_completed = True
        return {"message": "Task 2 completed."}

    elif task_id == 3:
        if not task2_completed:
            return {"error": "Task 2 must be completed first"}
        task3_completed = True
        return {"message": "Task 3 completed."}

    # any other task_id
    return {"error": "Invalid task ID"}

   