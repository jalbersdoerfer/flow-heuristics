# Get the values for the new intervals
def get_value_at(t, intervals, values):
    for (start, end), value in zip(intervals, values):
        if start <= t < end:
            return value
    return None


# returns the combined intervals where u(t) and v(t) have constant values
# the result values list is a list of tuples where the first value ist the u-value and the second one is the v-value
def get_combined_intervals_and_values(u_intervals, u_values, v_intervals, v_values):
    # first combine the intervals of the u and v functions
    combined_intervals = []
    points = sorted(set([p for interval in u_intervals + v_intervals for p in interval]))

    for i in range(len(points) - 1):
        combined_intervals.append((points[i], points[i + 1]))

    # get the new intervals and the values for the new intervals
    result_intervals = []
    result_values = []

    for start, end in combined_intervals:
        u_value = get_value_at(start, u_intervals, u_values)
        v_value = get_value_at(start, v_intervals, v_values)
        if u_value is not None and v_value is not None:
            result_intervals.append((start, end))
            result_values.append((u_value, v_value))

    return result_intervals, result_values
