def N_ratio(n, all_ratios=False):## N = The kind of series defined 
    """
    Computes the ratio F(n)/F(n-1) for the N sequence.

    Parameters:
    n (int): The position in the N sequence (n >= 2)
    all_ratios (bool): If True, returns a list of ratios from 2 to n.
                       If False, returns only the ratio F(n)/F(n-1)

    Returns:
    float or list: The ratio(s) as specified by all_ratios
    """
    if n < 2:
        raise ValueError("n must be at least 2")

    F = [0, 1]  # Initial N numbers
    ratios = []

    for i in range(2, n + 1):
        F_next = F[-1] + F[-2]
        ratio = F_next / F[-1]
        ratios.append(ratio)
        F.append(F_next)
    if all_ratios:
        return ratios
    else:
        return ratios[-1]

# Example usage:
print(N_ratio(5))          # Returns only F(10)/F(9)
print(N_ratio(5, True))    # Returns ratios from F(2)/F(1) to F(10)/F(9)
