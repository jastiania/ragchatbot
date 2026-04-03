import boto3
from datetime import datetime

# PHASE 1: DynamoDB Skeleton
# Task: Write a function named 'create_support_ticket'
def create_support_ticket(user_query):
    """
    This function catches unanswered questions and 
    prepares them for the DynamoDB database. 
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    print(f"\n--- SUPPORT TICKET CREATED ---")
    print(f"User Query: {user_query}")
    print(f"Logged at: {timestamp}")
    print(f"Status: Pending DynamoDB Upload")
    print(f"------------------------------\n")

# TESTING THE TASK
# This simulates a student asking something the AI doesn't know
create_support_ticket("Where is the physical office of the Faculty of Education?") 