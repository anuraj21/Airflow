from airflow.sdk import dag,task 

@dag(
    dag_id="first_dag",
)
def first_dag():
    @task.python
    def first_task():
        print("This is a first Task")

    @task.python
    def second_task():
        print("This is a Second Task")

    @task.python
    def third_task():
        print("This is a Third Task")
    
    
    #defining the tasks
    first = first_task()
    second = second_task()    
    third = third_task()
    first >> second >> third
first_dag = first_dag()