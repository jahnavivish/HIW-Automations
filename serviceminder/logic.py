from datetime import datetime, timedelta  # For working with dates
from dateutil import parser  # Robust parsing of ISO date strings

CUTOFF_DAYS = 60  # Number of days after which a paid invoice should trigger removal

def find_jobs_to_remove(invoices):
    """
    Determines which jobs should be removed from the JobFlow board.
    
    Args:
      invoices: list of dicts, each representing a paid invoice with JobId and PaidDate

    Returns:
      List of JobIds whose invoices were paid more than 60 days ago
    """
    # Calculate the cutoff date: current UTC date minus 60 days
    cutoff_date = datetime.utcnow() - timedelta(days=CUTOFF_DAYS)
    
    # List to store jobs eligible for removal
    jobs = []

    # Iterate through each invoice
    for invoice in invoices:
        # Convert PaidDate string into a datetime object
        paid_date = parser.parse(invoice["PaidDate"])

        # Compare the paid date to cutoff
        # If the invoice was paid before cutoff, mark job for removal
        if paid_date < cutoff_date:
            jobs.append(invoice["JobId"])

    # Return the list of jobs that should be removed from JobFlow
    return jobs
