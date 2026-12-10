from airflow.sdk import dag,task 

@dag(
    dag_id="versioning_dag",
)
def versioning_dag():
    @task.python
    def first_task():
        print("This is a first Task")

    @task.python
    def second_task():
        print("This is a Second Task")

    @task.python
    def third_task():
        print("This is a Third Task")
        
    @task.python
    def version_task():
        print("This is a Version Task version 2.0")
    
    
    #defining the tasks
    first = first_task()
    second = second_task()
    third = third_task()
    version = version_task()
    first>>second>>third>>version
    #initializing Dags
    