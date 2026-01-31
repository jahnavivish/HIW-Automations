# Import the ServiceMinder client (mock or real) and business logic
from serviceminder.client import ServiceMinderClient
from serviceminder.logic import find_jobs_to_remove

def main():
    """
    Main automation workflow:
    1. Fetch paid invoices
    2. Determine which jobs are older than 60 days
    3. Remove them from JobFlow/TaskBoard
    """

    # Create a client instance; handles API or mock data
    client = ServiceMinderClient()

    # Step 1: Get all paid invoices
    # In mock mode, returns fake data for testing
    invoices = client.get_paid_invoices()

    # Step 2: Use business logic to find jobs to remove
    jobs_to_remove = find_jobs_to_remove(invoices)

    # Print jobs for visibility/debugging
    print(f"Jobs to remove from JobFlow board: {jobs_to_remove}")

    # Step 3: Iterate through jobs and remove/archive them
    for job_id in jobs_to_remove:
        client.remove_job_from_board(job_id)
        # In mock mode, prints action; real mode would call API

if __name__ == "__main__":
    main()
