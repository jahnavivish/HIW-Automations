import os  # Allows access to environment variables 
from datetime import datetime, timedelta  # For date calculations

# Flag to toggle mock mode vs real API
# True: we’re running without API access (testing)
# False: later you’ll implement real API calls

# Really an api wrapper + now also a mock.
USE_MOCK = os.getenv("SERVICEMINDER_MOCK", "true") == "true"

class ServiceMinderClient:
    """Handles all interactions with ServiceMinder — API or mock"""

    def __init__(self):
        # Fetch API key from environment variable
        self.api_key = os.getenv("SERVICEMINDER_API_KEY")

    def get_paid_invoices(self):
        """
        Retrieves paid invoices from ServiceMinder.
        Right now returns mock data if USE_MOCK=True.
        Later, replace this with real API calls.
        """
        if USE_MOCK:
            # Return sample data for testing logic
            return self._mock_invoices()

        # TODO: Put real API call here when access is available
        raise NotImplementedError("API access not enabled yet")

    def remove_job_from_board(self, job_id):
        """
        Removes (or archives) a job from the JobFlow/TaskBoard.
        Mock mode prints an action; real mode will call API.
        """
        if USE_MOCK:
            # Simulate job removal in mock mode for now.
            print(f"[MOCK] Removing job {job_id} from JobFlow board")
            return

        # Placeholder for real API call to remove/archive job when we get afccess. 
        raise NotImplementedError("API access not enabled yet")

    def _mock_invoices(self):
        """
        Returns fake paid invoices for testing the logic.
        Each invoice has:
          - InvoiceId: unique invoice number
          - JobId: ID of the associated job on TaskBoard
          - PaidDate: ISO date string of payment
        """
        return [
            {
                "InvoiceId": 101,
                "JobId": 5001,
                "PaidDate": "2023-10-01T00:00:00Z"
            },
            {
                "InvoiceId": 102,
                "JobId": 5002,
                "PaidDate": "2025-01-01T00:00:00Z"
            }
        ]
