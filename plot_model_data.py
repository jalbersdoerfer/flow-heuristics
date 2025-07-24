import matplotlib.pyplot as plt
import numpy as np

def transpose_traveltime_list(list_of_traveltimes):
    """Transpose and return the list from this: traveltimes = [[1,4,3,4], [3,4,5,2]] where the first list are
    the traveltimes of the edges at time 0 and the second list are the traveltimes at time 1,
    to this: traveltimes = [[1,3], [4,4], [3,5], [4,2]] where the first list are all the traveltimes for edge 1 the
    second one are all the traveltimes for edge 2 and so on."""
    y_values_transposed = [list(col) for col in zip(*list_of_traveltimes)]
    return y_values_transposed

def plot_edge_traveltimes(evaluation_times, list_of_traveltimes):
    """Plots the edge traveltimes of all edges over time. The evaluation_times are the time points in which
    the fastest edge algorithm chooses the fastest edge and list_of_traveltimes contains the traveltimes of all
    the edges for each of these evaluation points."""

    y_values_transposed = transpose_traveltime_list(list_of_traveltimes)

    plt.figure(figsize=(10, 6))

    for i, y in enumerate(y_values_transposed):
        plt.plot(evaluation_times, y, label=f'Edge {i + 1}')
        # Add black points at each (x, y) pair
        plt.scatter(evaluation_times, y, color='black', s=20, zorder=5)

    plt.xlabel('Time')
    plt.ylabel('Traveltime')
    plt.title('Edge-traveltimes at evaluation times t')
    plt.legend()
    plt.grid()

    plt.show(block=True)

# Returns the sum of outflow of all the edges until time x
def get_sum_of_outflow_until_x(x, v_intervals, v_values):
    cummulated_outflow = 0
    for edge_intervals, values in zip(v_intervals, v_values):
        for interval, value in zip(edge_intervals, values):
            start, end = interval
            if x >= end:
                cummulated_outflow = cummulated_outflow + (end - start) * value
            elif x > start:
                cummulated_outflow = cummulated_outflow + (x - start) * value
    return cummulated_outflow


# plots the distribution of the service rate from
def plot_inflow_distribution(u_intervals, u_values):
    # die intervalle sind fuer jede kante gleich
    intervals = u_intervals[0]
    num_edges = len(u_values)

    plt.figure(figsize=(10, 6))

    for edge_index in range(num_edges):
        for i, interval in enumerate(intervals):
            if u_values[edge_index][i] != 0:
                plt.plot(interval, [edge_index + 1] * 2, color='black', lw=2)

    plt.xlabel('Time t')
    plt.ylabel('Edges')
    plt.xticks(range(0, intervals[-1][1] + 1))
    plt.yticks(range(1, num_edges + 1), [f'Edge {i + 1}' for i in range(num_edges)])
    plt.title('Flow distribution in [0,T]')
    plt.grid(True)

    plt.show(block=False)


# plots the flows on every edge. u_intervals = [[intervals edge 1], [intervals edge 2], ...]
def plot_edge_flows(u_intervals, u_values, v_intervals, v_values):
    fig, axs = plt.subplots(2, 2, figsize=(15, 15))
    axs = axs.flatten()

    for i in range(len(u_intervals)):
        ax = axs[i]

        x_coords_u = []
        x_coords_v = []

        y_coords_u = []
        y_coords_v = []

        for interval, y in zip(u_intervals[i], u_values[i]):
            x_start, x_end = interval
            x_coords_u.extend([x_start, x_end])
            y_coords_u.extend([y, y])

        for interval, y in zip(v_intervals[i], v_values[i]):
            x_start, x_end = interval
            x_coords_v.extend([x_start, x_end])
            y_coords_v.extend([y, y])

        # Plot u function as a step function
        ax.step(x_coords_u, y_coords_u, where='post', color='blue')

        # Plot v function as a step function
        ax.step(x_coords_v, y_coords_v, where='post', color='red')

        ax.set_xlabel('Time')
        ax.set_ylabel('Flow')
        ax.set_title(f'Edge {i + 1}')
        ax.grid()

    # Create a single legend for the entire figure
    lines = [plt.Line2D([0], [0], color='blue', lw=2), plt.Line2D([0], [0], color='red', lw=2)]
    labels = ['inflow', 'outflow']
    fig.legend(lines, labels, loc='upper center', ncol=2)

    # prevent overlap and leave space at the top for the legend
    plt.tight_layout(rect=[0, 0, 1, 0.95])

    plt.show(block=False)



def plot_sum_of_outflow_over_t(T, v_intervals, v_values):
    x_values = np.linspace(0, T, 100)

    y_values = []

    # generate y_values
    for x in x_values:
        y_values.append(get_sum_of_outflow_until_x(x, v_intervals, v_values))

    plt.figure(figsize=(10, 6))

    plt.plot(x_values, y_values)
    plt.xlabel('Time')
    plt.ylabel('Sum of outflow')
    plt.title('Sum of flow reaching target until t')
    plt.grid()

    plt.show()


def plot_compare_calc_steps(time_horizon, calculation_steps_list, v_intervals_list, v_values_list):
    plt.figure(figsize=(10, 6))
    x_values = np.linspace(0, time_horizon, 100)

    for i, (model_ints, model_vals) in enumerate(zip(v_intervals_list, v_values_list)):
        y_values = []
        for x in x_values:
            y_values.append(get_sum_of_outflow_until_x(x, model_ints, model_vals))
        plt.plot(x_values, y_values, label=f'Calc_steps: {calculation_steps_list[i]}')

    plt.xlabel('Time')
    plt.ylabel('Sum of outflow')
    plt.title('Sum of flow reaching target until t')
    plt.legend()
    plt.grid()

    plt.show()


# plots the edge volume of a single edge over time for a given inflow step-function
def plot_single_edge_volume_over_time(u_intervals, u_values, v_intervals, v_values):
    plt.figure(figsize=(10, 6))
    x_values = np.linspace(0, 20, 400)
    y_values = []

    # calculate y_values
    for x in x_values:
        y_values.append(calculate_x_over_t(x, u_intervals, u_values, v_intervals, v_values))

    plt.plot(x_values, y_values, label='x(t)')

    plt.xlabel('Time')
    plt.ylabel('Edge Volume')
    plt.title('Edge Volume over t')
    plt.legend()
    plt.grid()

    plt.show()


# test_u_ints = [[(0, 8), (8, 9), (9, 20)]]
# test_u_vals = [[10, 0, 10]]
# test_v_ints, test_v_vals = get_v_of_stepfunction(test_u_ints[0], test_u_vals[0], 4, 0.05)
#
# print(test_v_ints)
# print(test_v_vals)
# plot_edge_flows(test_u_ints, test_u_vals, [test_v_ints], [test_v_vals])
# plot_single_edge_volume_over_time(test_u_ints[0], test_u_vals[0], test_v_ints, test_v_vals)
