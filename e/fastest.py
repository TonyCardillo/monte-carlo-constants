import random

def estimate_e_forever(print_interval=100000000):
    """
    Estimate the value of e using Monte Carlo simulation in a forever loop.

    Method: Generate random numbers from [0,1) and sum them until the sum exceeds 1.
    The expected number of random numbers needed equals e.

    This is based on the theorem: If you sum uniform [0,1) random variables until
    the sum exceeds 1, the expected count of variables equals e exactly.

    Args:
        print_interval: The interval at which to print the current estimation of e
    """

    # Initialize total count and total trials
    # These numbers are from previous run (allows for saving progress)
    total_count = 0
    total_trials = 0

    # Start an infinite loop for running trials
    while True:
        # Run one trial: sum random numbers until exceeding 1
        current_sum = 0
        count = 0
        while current_sum <= 1:
            current_sum += random.random()
            count += 1

        total_count += count
        total_trials += 1

        # Print current estimate every 'print_interval' iterations
        if total_trials % print_interval == 0:
            e_estimate = total_count / total_trials
            print(f"Estimation of e after {total_trials:,} trials: {e_estimate}")
            print(f"total_count: {total_count:,};  total_trials: {total_trials:,}")
            print("---")

# Example usage:
estimate_e_forever()
