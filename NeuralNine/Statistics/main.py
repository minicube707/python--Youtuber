import math
import statistics


# ============================================================
# DATASETS
# ============================================================

# Dataset 1: A relatively balanced dataset
numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

# Dataset 2: A dataset containing an outlier (extreme value)
numbers_with_outlier = [10, 12, 12, 14, 15, 16, 18, 20, 22, 100]

# Dataset 3: Mean around 55 with high dispersion
numbers_high_dispersion = [5, 10, 15, 20, 25, 85, 90, 95, 100, 105]

# ============================================================
# MEAN (ARITHMETIC AVERAGE)
# ============================================================

def explain_mean(data):
    print("\n--- MEAN ---")

    # Mathematical formula:
    # Mean = Sum of all values / Number of values
    # μ = (Σxᵢ) / N
    #
    # Where:
    # xᵢ = Each individual value
    # N  = Total number of values

    manual_mean = sum(data) / len(data)

    # Calculate the mean using Python's statistics module
    python_mean = statistics.mean(data)

    print("Manual mean:", manual_mean)
    print("statistics.mean():", python_mean)


# ============================================================
# MEDIAN
# ============================================================

def explain_median(data):
    print("\n--- MEDIAN ---")

    # First, sort the values in ascending order
    sorted_data = sorted(data)
    n = len(sorted_data)

    # Mathematical formula:
    # If N is odd:
    # Median = x[(N + 1) / 2]
    #
    # If N is even:
    # Median = (x[N/2] + x[(N/2) + 1]) / 2
    #
    # Note: Mathematical positions start at 1.
    # Python indexes start at 0.

    if n % 2 == 1:
        manual_median = sorted_data[n // 2]
    else:
        middle_right = sorted_data[n // 2]
        middle_left = sorted_data[n // 2 - 1]
        manual_median = (middle_left + middle_right) / 2

    print("Sorted data:", sorted_data)
    print("Manual median:", manual_median)

    # Python median: Average of the two middle values
    print("statistics.median():", statistics.median(data))

    # Returns the lower middle value
    print("statistics.median_low():", statistics.median_low(data))

    # Returns the higher middle value
    print("statistics.median_high():", statistics.median_high(data))


# ============================================================
# MODE
# ============================================================

def explain_mode(data):
    print("\n--- MODE ---")

    # Mathematical definition:
    # Mode = Value with the highest frequency
    #
    # Mode = argmax(f(x))
    #
    # Where:
    # f(x) = Number of occurrences of value x

    try:
        python_mode = statistics.mode(data)
        print("statistics.mode():", python_mode)
    except statistics.StatisticsError:
        print("No mode available.")

    # Count how often each value appears
    frequencies = {value: data.count(value) for value in set(data)}

    print("Value frequencies:", frequencies)


# ============================================================
# VARIANCE AND STANDARD DEVIATION
# ============================================================

def explain_variance(data):
    print("\n--- VARIANCE AND STANDARD DEVIATION ---")

    mean = statistics.mean(data)
    n = len(data)

    # --------------------------------------------------------
    # POPULATION VARIANCE
    # --------------------------------------------------------

    # Mathematical formula:
    # σ² = Σ(xᵢ - μ)² / N
    #
    # Where:
    # σ² = Population variance
    # xᵢ = Individual value
    # μ  = Population mean
    # N  = Total number of values
    #
    # Measures how far values are spread around the mean.

    squared_deviations = [(x - mean) ** 2 for x in data]
    population_variance = sum(squared_deviations) / n

    print("\nPopulation variance:", population_variance)
    print("statistics.pvariance():", statistics.pvariance(data))

    # --------------------------------------------------------
    # SAMPLE VARIANCE
    # --------------------------------------------------------

    # Mathematical formula:
    # s² = Σ(xᵢ - x̄)² / (n - 1)
    #
    # Where:
    # s² = Sample variance
    # x̄ = Sample mean
    # n  = Sample size
    #
    # Uses n - 1 instead of n (Bessel's correction).
    # This helps estimate population variance from a sample.

    sample_variance = statistics.variance(data)

    print("\nSample variance:", sample_variance)
    print("statistics.variance():", statistics.variance(data))

    # --------------------------------------------------------
    # POPULATION STANDARD DEVIATION
    # --------------------------------------------------------

    # Mathematical formula:
    # σ = √σ²
    #
    # Standard deviation is the square root of variance.
    # It measures dispersion in the original unit of the data.

    population_std = math.sqrt(population_variance)

    print("\nPopulation standard deviation:", population_std)
    print("statistics.pstdev():", statistics.pstdev(data))

    # --------------------------------------------------------
    # SAMPLE STANDARD DEVIATION
    # --------------------------------------------------------

    # Mathematical formula:
    # s = √s²
    #
    # Sample standard deviation is the square root
    # of sample variance.

    sample_std = math.sqrt(sample_variance)

    print("\nSample standard deviation:", sample_std)
    print("statistics.stdev():", statistics.stdev(data))


# ============================================================
# RANGE
# ============================================================

def explain_range(data):
    print("\n--- RANGE ---")

    # Mathematical formula:
    # Range = Maximum value - Minimum value
    # R = x_max - x_min
    #
    # Measures the total spread of the dataset.

    data_range = max(data) - min(data)

    print("Minimum:", min(data))
    print("Maximum:", max(data))
    print("Range:", data_range)


# ============================================================
# HARMONIC MEAN
# ============================================================

def explain_harmonic_mean(data):
    print("\n--- HARMONIC MEAN ---")

    # Mathematical formula:
    # H = N / Σ(1 / xᵢ)
    #
    # Where:
    # H = Harmonic mean
    # N = Number of values
    # xᵢ = Individual value
    #
    # Particularly useful for calculating average rates
    # when the underlying quantities are equally weighted.

    manual_harmonic_mean = len(data) / sum(1 / x for x in data)
    python_harmonic_mean = statistics.harmonic_mean(data)

    print("Manual harmonic mean:", manual_harmonic_mean)
    print("statistics.harmonic_mean():", python_harmonic_mean)


# ============================================================
# DATASET ANALYSIS
# ============================================================

def analyze_dataset(data, name):

    print("\n" + "=" * 60)
    print("ANALYZING:", name)
    print("=" * 60)

    print("Dataset:", data)
    print("Number of values:", len(data))

    # Execute all statistical calculations
    explain_mean(data)
    explain_median(data)
    explain_mode(data)
    explain_range(data)
    explain_variance(data)
    explain_harmonic_mean(data)


# ============================================================
# MAIN PROGRAM
# ============================================================

analyze_dataset(numbers, "DATASET 1 - BALANCED DATA")
analyze_dataset(numbers_with_outlier,"DATASET 2 - WITH OUTLIER")
analyze_dataset(numbers_high_dispersion, "DATASET 3 - HIGH DISPERSION")