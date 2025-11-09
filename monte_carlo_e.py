import random

def estimate_e_forever(print_interval=100000000):
    """
    Estimate the value of e using Monte Carlo simulation in a forever loop.
    Uses the uniform sums method: the expected number of random [0,1) values
    needed for their sum to exceed 1 is exactly e.

    Prints the current estimation every 'print_interval' iterations.

    Args:
    print_interval: The interval at which to print the current estimation of e
    """

    # Initialize counters
    # These numbers are from previous run (allows for saving progress)
    # TODO: incorporate reduction
    sum_of_counts = 0
    trial_count = 0

    # Start an infinite loop for running trials
    while True:
        # Single trial: add random numbers until sum exceeds 1
        current_sum = 0
        count = 0

        while current_sum <= 1:
            current_sum += random.random()  # Random value between [0,1)
            count += 1

        # Update totals
        sum_of_counts += count
        trial_count += 1

        # Print current estimate every 'print_interval' iterations
        if trial_count % print_interval == 0:
            e_estimate = sum_of_counts / trial_count
            print(f"Estimation of e after {trial_count:,} trials: {e_estimate}")
            print(f"sum_of_counts: {sum_of_counts:,};  trial_count: {trial_count:,}")
            print("---")

# Example usage:
estimate_e_forever()
