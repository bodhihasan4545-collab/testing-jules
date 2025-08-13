import collections

def optimize_cuts(required_cuts, new_rod_lengths, leftover_rods):
    """
    Optimizes cutting of rods to minimize waste using a First Fit Decreasing algorithm.

    Args:
        required_cuts (dict): A dictionary where keys are the lengths of cuts
                              and values are the quantities required.
                              e.g., {120: 2, 80: 5}
        new_rod_lengths (list): A list of available lengths for new rods.
                                e.g., [600, 300]
        leftover_rods (list): A list of lengths of available leftover rods.
                              e.g., [150, 200]

    Returns:
        tuple: A tuple containing:
            - A list of dictionaries, where each dictionary represents a used
              rod and contains its original length, the cuts made from it,
              and the remaining length.
            - The total waste produced.
    """
    # Create a flat list of all required cuts and sort in descending order
    cuts_to_make = []
    for length, quantity in required_cuts.items():
        cuts_to_make.extend([length] * quantity)
    cuts_to_make.sort(reverse=True)

    # Sort new rod lengths once to find the best fit efficiently
    new_rod_lengths.sort()

    # Rods in use for cutting
    # used_rods_info stores the plan for each rod: {rod_id: {"original_length": length, "cuts": [...]}}
    used_rods_info = {}
    # rods_in_use is a list for quick searching: [(rod_id, remaining_length)]
    rods_in_use = []

    # Initialize with leftover rods
    for i, length in enumerate(leftover_rods):
        rod_id = f"leftover_{i+1}"
        used_rods_info[rod_id] = {"original_length": length, "cuts": []}
        rods_in_use.append((rod_id, length))

    new_rod_count = 0

    for cut in cuts_to_make:
        placed = False
        # Try to place the cut on an existing rod
        for i, (rod_id, remaining_length) in enumerate(rods_in_use):
            if remaining_length >= cut:
                # Place the cut
                used_rods_info[rod_id]["cuts"].append(cut)
                rods_in_use[i] = (rod_id, remaining_length - cut)
                placed = True
                break

        # If the cut could not be placed on any existing rod, use a new one
        if not placed:
            # Find the smallest new rod that can fit the cut
            best_rod_length = None
            for length in new_rod_lengths:
                if length >= cut:
                    best_rod_length = length
                    break

            if best_rod_length is None:
                raise ValueError(f"No new rod available that can fit a cut of length {cut}")

            new_rod_count += 1
            rod_id = f"new_{new_rod_count}"
            used_rods_info[rod_id] = {"original_length": best_rod_length, "cuts": [cut]}
            rods_in_use.append((rod_id, best_rod_length - cut))

    # Format the output and calculate waste
    final_plan = []
    total_waste = 0

    for rod_id, info in used_rods_info.items():
        if not info["cuts"]: # Don't include unused leftovers in the plan
            continue

        original_length = info["original_length"]
        cuts = info["cuts"]
        remaining = original_length - sum(cuts)

        final_plan.append({
            "rod_id": rod_id,
            "original_length": original_length,
            "cuts": cuts,
            "remaining_length": remaining
        })

        # Only count waste from new rods that were actually used
        if "new" in rod_id:
            total_waste += remaining

    return final_plan, total_waste
