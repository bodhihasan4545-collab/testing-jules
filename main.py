from optimizer import optimize_cuts
import json

def main():
    """
    Main function to run the aluminum cutting optimizer.
    """
    # Sample data
    required_cuts = {
        138: 4,
        83: 2,
        74: 2,
        60: 3,
        45: 6,
        32: 2,
    }
    new_rod_lengths = [600]  # Standard new rod length
    leftover_rods = [150, 210, 80]

    print("--- Aluminum Cutting Optimizer ---")
    print("\nRequired Cuts:")
    print(json.dumps(required_cuts, indent=4))
    print("\nAvailable New Rod Lengths:")
    print(new_rod_lengths)
    print("\nAvailable Leftover Rods:")
    print(leftover_rods)
    print("\n--- Optimizing... ---\n")

    # Run the optimizer
    cutting_plan, total_waste = optimize_cuts(required_cuts, new_rod_lengths, leftover_rods)

    # Display the results
    print("--- Cutting Plan ---")
    for rod in cutting_plan:
        print(f"Rod ID: {rod['rod_id']} (Original Length: {rod['original_length']})")
        print(f"  Cuts: {rod['cuts']}")
        print(f"  Remaining Length: {rod['remaining_length']}\n")

    print("--- Summary ---")
    print(f"Total waste from new rods: {total_waste}")

if __name__ == "__main__":
    main()
