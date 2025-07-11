def get_tau(t, u_intervals, u_values, v_intervals, v_values, alpha, beta):
    # calculate tau(t)
    return alpha + beta * calculate_x_over_t(t, u_intervals, u_values, v_intervals, v_values)


def calculate_x_over_t(t, u_intervals, u_values, v_intervals, v_values):
    # calculate x(t)
    sum_inflows = 0
    sum_outflows = 0

    # calculate the sum of the inflows until time t
    for interval, value in zip(u_intervals, u_values):
        if interval[1] <= t:
            sum_inflows = sum_inflows + (interval[1] - interval[0]) * value
        elif (interval[0] < t) and (t < interval[1]):
            sum_inflows = sum_inflows + (t - interval[0]) * value

    # calculate the sum of the outflows until time t
    for interval, value in zip(v_intervals, v_values):
        if interval[1] <= t:
            sum_outflows = sum_outflows + (interval[1] - interval[0]) * value
        elif (interval[0] < t) and (t < interval[1]):
            sum_outflows = sum_outflows + (t - interval[0]) * value

    x = sum_inflows - sum_outflows
    return x
