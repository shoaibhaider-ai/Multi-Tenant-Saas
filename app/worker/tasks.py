from app.worker.celery_app import celery_app
import time

@celery_app.task
def send_welcome_email(email: str):
    # Simulate sending email
    time.sleep(2)
    print(f"Successfully sent welcome email to {email}")
    return True

@celery_app.task
def process_data_for_tenant(tenant_id: int):
    # Simulate processing data
    time.sleep(5)
    print(f"Data processed successfully for tenant {tenant_id}")
    return True
