import matplotlib.pyplot as plt
import numpy as np
import math

def plot_edge_traveltimes(model, calculation_horizon, time_delta, block_plot):
    """Plots the edge traveltimes of all edges over time. The evaluation_times are the time points in which
    the fastest edge algorithm chooses the fastest edge. If block_plot is True then every following plot after
    this doesn't show up before this plot is closed."""

    if model.model_filled:
        evaluation_times = np.arange(0, calculation_horizon, time_delta).tolist()
        y_values_for_edges = [[e.get_travel_time(t) for t in evaluation_times] for e in model.edges]

        plt.figure(figsize=(10, 6))

        for i, y in enumerate(y_values_for_edges):
            plt.plot(evaluation_times, y, label=f'Edge {i + 1}')
            # Add black points at each (x, y) pair
            plt.scatter(evaluation_times, y, color='black', s=20, zorder=5)

        plt.xlabel('Time')
        plt.ylabel('Traveltime')
        plt.title('Edge-traveltimes at evaluation times t')
        plt.legend()
        plt.grid()

        plt.show(block=block_plot)
    else:
        print("Model is empty! Run algorith first to fill edges")

def plot_inflow_distribution(model, block_plot):
    """Plots the inflow distribution over time for the whole system. If block_plot is True then
    every following plot after this doesn't show up before this plot is closed."""

    if model.model_filled:
        num_edges = len(model.edges)

        plt.figure(figsize=(10, 6))

        # Iterate over the edges and then over the inflow intervals and plot the data
        for edge_index, edge in enumerate(model.edges):
            for i, interval in enumerate(edge.inflow.time_intervals):
                if edge.inflow.flow_values[i] != 0:
                    plt.plot(interval, [edge_index + 1] * 2, color='black', lw=2)

        plt.xlabel('Time t')
        plt.ylabel('Edges')
        plt.xticks(range(0, model.edges[0].inflow.time_intervals[-1][1] + 1))
        plt.yticks(range(1, num_edges + 1), [f'Edge {i + 1}' for i in range(num_edges)])
        plt.title('Flow distribution in [0,T]')
        plt.grid(True)

        plt.show(block=block_plot)
    else:
        print("Model is empty! Run algorith first to fill edges")

def get_figure_matrix(num_edges):
    """Returns the matrix of figures for a given number of edges. If num_edges is quadratic then return
    the square numbers. E.g. num_edges = 9 -> return 3x3. If this is not the case then return the next
    higher square. E.g. num_edges = 10 -> return 4x4."""

    # The integer part of the root of num_edges
    sq_root = math.isqrt(num_edges)

    if sq_root**2 == num_edges:
        return sq_root, sq_root
    else:
        return sq_root+1, sq_root+1

def plot_edge_flows(model, block_plot):
    """Plots the inflow and outflow distribution for every edge over time. If block_plot is True then every
        following plot after this doesn't show up before this plot is closed."""

    if model.model_filled:
        # Determine how much edges to plot each edge and row depending on the number of edges
        number_rows, number_cols = get_figure_matrix(len(model.edges))

        fig, axs = plt.subplots(number_rows, number_cols, figsize=(15, 15))
        # flatten Converts the 2D array into a 1D array to easily iterate over the different plots
        axs = axs.flatten()

        for edge_index, edge in enumerate(model.edges):
            # fill the lists with the data
            ax = axs[edge_index]

            x_data_inflow = []
            x_data_outflow = []

            y_data_inflow = []
            y_data_outflow = []

            for interval, y_value in zip(edge.inflow.time_intervals, edge.inflow.flow_values):
                x_start, x_end = interval
                x_data_inflow.extend([x_start, x_end])
                y_data_inflow.extend([y_value, y_value])

            for interval, y_value in zip(edge.outflow.time_intervals, edge.outflow.flow_values):
                x_start, x_end = interval
                x_data_outflow.extend([x_start, x_end])
                y_data_outflow.extend([y_value, y_value])

            # Plot inflow function as a step function
            ax.step(x_data_inflow, y_data_inflow, where='post', color='blue')

            # Plot outflow function as a step function
            ax.step(x_data_outflow, y_data_outflow, where='post', color='red')

            ax.set_xlabel('Time')
            ax.set_ylabel('Flow')
            ax.set_title(f'Edge {edge_index + 1}')
            ax.grid()

        # Create a single legend for the entire figure
        lines = [plt.Line2D([0], [0], color='blue', lw=2), plt.Line2D([0], [0], color='red', lw=2)]
        labels = ['inflow', 'outflow']
        fig.legend(lines, labels, loc='upper center', ncol=2)

        # prevent overlap and leave space at the top for the legend
        plt.tight_layout(rect=(0, 0, 1, 0.95))

        plt.show(block=block_plot)
    else:
        print("Model is empty! Run algorith first to fill edges")

def get_sum_of_outflow_until_t(t, edges):
    """Returns the cumulated sum of all outflows at the target until time t"""

    cumulated_outflow = 0
    for edge in edges:
        cumulated_outflow = cumulated_outflow + edge.outflow.get_sum_of_flow(t)
    return cumulated_outflow

def plot_sum_of_outflow_until_time_horizon(model, time_horizon, block_plot):
    """Plots the cumulated outflow that reached the target until time t"""

    """Plots the cumulated outflow that reached the target until time t. If block_plot is True then every
            following plot after this doesn't show up before this plot is closed."""
    if model.model_filled:
        t_values = np.linspace(0, time_horizon, 100)

        y_values = [get_sum_of_outflow_until_t(t, model.edges) for t in t_values]

        plt.figure(figsize=(10, 6))

        plt.plot(t_values, y_values)
        plt.xlabel('Time')
        plt.ylabel('Sum of outflow')
        plt.title('Sum of flow reaching target until t')
        plt.grid()

        plt.show(block=block_plot)
    else:
        print("Model is empty! Run algorith first to fill edges")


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

# test_u_ints = [[(0, 8), (8, 9), (9, 20)]]
# test_u_vals = [[10, 0, 10]]
# test_v_ints, test_v_vals = get_v_of_stepfunction(test_u_ints[0], test_u_vals[0], 4, 0.05)
#
# print(test_v_ints)
# print(test_v_vals)
# plot_edge_flows(test_u_ints, test_u_vals, [test_v_ints], [test_v_vals])
# plot_single_edge_volume_over_time(test_u_ints[0], test_u_vals[0], test_v_ints, test_v_vals)
