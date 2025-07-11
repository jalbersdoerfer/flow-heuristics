from combined_intervals import get_combined_intervals_and_values


# calculates tau of a given value
def tau(value, alpha, beta, x):
    if value == 0:
        return alpha
    else:
        return alpha + beta * (x[value])


def get_x(intervals, values):
    # calculate the list of the edge points of the intervals
    points = sorted(set([point for interval in intervals for point in interval]))

    # initialise dictionary
    x = {0: 0}

    for point in points:
        if point != 0:
            sum_inflows = 0
            sum_outflows = 0
            for interval, (inflow, outflow) in zip(intervals, values):
                start, end = interval
                if end <= point:
                    sum_inflows += (end - start) * inflow
                    sum_outflows += (end - start) * outflow

            x[point] = sum_inflows - sum_outflows

    return x


# returns the new interval, for which the calculated outflow applys
def get_new_interval_and_value(interval, values, alpha, beta, x):
    left_value_of_interval = interval[0] + tau(interval[0], alpha, beta, x)
    right_value_of_interval = interval[1] + tau(interval[1], alpha, beta, x)

    new_value = values[0] / (beta * (values[0] - values[1]) + 1)

    return (left_value_of_interval, right_value_of_interval), new_value


# returns the new intervals and values of the v-function
def get_v_intervals_and_values(combined_ints, combined_vals, alpha, beta):
    new_v_intervals = []
    new_v_values = []

    # calculate x(t) for every interval in combined intervals for the later calculation in tau
    # calculate one value for each bound of the intervals: combined_intervals = [(0,3), (3,4)] -> x(t) = {0: x(0), 3: x(3), 4: x(4)}
    x = get_x(combined_ints, combined_vals)

    for i in range(len(combined_ints)):
        # calculate the interval, for which the outlfows apply
        new_interval, new_value = get_new_interval_and_value(combined_ints[i], combined_vals[i], alpha, beta, x)
        new_v_intervals.append(new_interval)
        new_v_values.append(new_value)

    return new_v_intervals, new_v_values


# returns the intervals and the values for the v-function
def get_v_of_stepfunction(u_intervals, u_values, alpha, beta):
    # the outflow is always 0 for the interval [0,alpha]
    v_intervals = [(0, alpha)]
    v_values = [0]

    # calculate the outflows v so long until we have the outflows for the same interval range as the inflow
    while v_intervals[-1][1] < u_intervals[-1][1]:
        # calculate the combined_intervals and values to calculate the next outflow constant and interval
        combined_intervals, combined_values = get_combined_intervals_and_values(u_intervals, u_values, v_intervals,
                                                                                v_values)

        # get the next v_intervals and v_values and append them to the v_intervals and v_values lists
        next_v_intervals, next_v_values = get_v_intervals_and_values(combined_intervals, combined_values, alpha, beta)

        # update the v-function which is the new intervals plus the interval in the beginning
        v_intervals = [(0, alpha)] + next_v_intervals
        v_values = [0] + next_v_values

    # return the resulting v-function
    return v_intervals, v_values




