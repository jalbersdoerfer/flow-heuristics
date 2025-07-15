import numpy as np
from calculate_v_for_stepfunction import get_v_of_stepfunction
from calculate_tau import get_tau
import plot_model_data as pmd

# returns the index of the edge with minimal travel_time. if there are more with the same minimal travel_time ->
# choose the one with the best beta
def get_best_edge_index(travel_times, beta):
    # get the minimal value in travel times
    min_value = min(travel_times)

    # get all the indexes of the edges with minimal values
    minimal_value_indexes = []
    for index in range(len(travel_times)):
        if travel_times[index] == min_value:
            minimal_value_indexes.append(index)

    # get all the beta values for the minimal travel time edges
    beta_subset = [beta[index] for index in minimal_value_indexes]

    # get the minimal beta
    minimal_beta = min(beta_subset)

    # get the best overall index
    for index in minimal_value_indexes:
        if beta[index] == minimal_beta:
            return index

def initialize_model(alphas):
    """Returns the empty lists for the data generated in the run_model method."""
    # Intervals in which the inflows are constant
    u_intervals = [[] for i in range(len(alphas))]

    # Inflow values for the intervals
    u_values = [[] for i in range(len(alphas))]

    # Intervals in which the outflows are constant
    v_intervals = [[] for i in range(len(alphas))]

    # Outflow values for the intervals
    v_values = [[] for i in range(len(alphas))]

    # the edge travel times at the beginning are the free flow times of the edges
    travel_times = [alpha for alpha in alphas]

    # travel times for each evaluation point are saved in this list for plotting
    list_of_travel_times = [[i for i in alphas]]

    return u_intervals, u_values, v_intervals, v_values, travel_times, list_of_travel_times


def run_model(alphas, beta, time_horizon, service_rate, evaluation_points, plot_data=False):
    """Run the model with the given parameters. If plot_data is True then plot the model data,
    return the v_intervals and v_values otherwise.
    The initialization returns empty lists of the form: u_intervals = [[intervals edge 0], [intervals edge 1], ... ]
    where u_intervals contains the intervals in which the inflows are constant and u_values contains
    the corresponding values. v_intervals and v_values contain the corresponding data for the outflows.
    The travel_times list contains the travel times at the current evaluation point which are the free flow times
    at the beginning. The list_of_traveltimes list contains the edge travel times for each evaluation point
    for plotting. """

    u_intervals, u_values, v_intervals, v_values, travel_times, list_of_travel_times = initialize_model(alphas)

    ##### Model Main Loop #####
    ### fills the edge inflows and outflows #####

    for t in evaluation_points:

        # get the index of the best edge
        best_edge_index = get_best_edge_index(travel_times, beta)

        # check if there is still an edge where flows can reach the target before T
        if min(travel_times) < time_horizon - t:

            # get the index of t in evaluation times to get the next evaluation time to set the inflowfunktion
            # interval from t to next t
            t_index = evaluation_points.index(t)

            # update the inflow  and  outflow function  and the travel times of each edge where the whole service rate
            # goes to the best edge
            for edge_index in range(len(alphas)):  # range(len(alphas)) represents the number of edges
                # update the u_intervals which is the same for each edge
                u_intervals[edge_index] = u_intervals[edge_index] + [(t, evaluation_points[t_index + 1])]
                # update the u_values where all the flow goes to the best edge
                if edge_index == best_edge_index:
                    u_values[edge_index] = u_values[edge_index] + [service_rate]
                else:
                    u_values[edge_index] = u_values[edge_index] + [0]

                # update the v_intervals and v_values
                v_intervals[edge_index], v_values[edge_index] = get_v_of_stepfunction(u_intervals[edge_index],
                                                                                      u_values[edge_index],
                                                                                      alphas[edge_index],
                                                                                      beta[edge_index])

                # update the new travel time for the next evaluation time
                travel_times[edge_index] = get_tau(evaluation_points[t_index + 1], u_intervals[edge_index],
                                                   u_values[edge_index], v_intervals[edge_index], v_values[edge_index],
                                                   alphas[edge_index], beta[edge_index])

        else:
            # set the flow in the remaining interval (t,T) to zero and calculate and update v
            for edge_index in range(len(alphas)):
                u_intervals[edge_index] = u_intervals[edge_index] + [(t, time_horizon)]
                u_values[edge_index] = u_values[edge_index] + [0]
                v_intervals[edge_index], v_values[edge_index] = get_v_of_stepfunction(u_intervals[edge_index],
                                                                                      u_values[edge_index],
                                                                                      alphas[edge_index],
                                                                                      beta[edge_index])

        # update the list of traveltimes for plotting
        list_of_travel_times.append(travel_times.copy())
    if plot_data:
        ####### Plot the data #######
        pmd.plot_edge_traveltimes(evaluation_points, list_of_travel_times[:-1])
        pmd.plot_edge_flows(u_intervals, u_values, v_intervals, v_values)
        pmd.plot_inflow_distribution(u_intervals, u_values)
        pmd.plot_sum_of_outflow_over_t(time_horizon, v_intervals, v_values)
    else:
        return v_intervals, v_values


##### Modellparameter #####

# list of the edge alphas
LIST_OF_ALPHAS = [4, 8, 6, 2]

# list of the edge betas
LIST_OF_BETAS = [0.05, 0.2, 0.01, 0.3]

# constant service rate
SERVICE_RATE = 10

# Time horizon T
TIME_HORIZON = 30

# number of calculation of tau(t) in [0,T]
CALC_STEPS = 30

# Create the list with the time values where the travel time functions get evaluated
# e.g. time_horizon = 6, calculation_steps = 3 -> evaluation_points = [0.0, 2.0, 4.0, 6.0]
EVALUATION_POINTS = np.linspace(0, TIME_HORIZON, CALC_STEPS + 1).tolist()

run_model(LIST_OF_ALPHAS, LIST_OF_BETAS, TIME_HORIZON, SERVICE_RATE, EVALUATION_POINTS, True)

# ### comparing if smaller intervals make a grater outflow
# v_intervals_list = []
# v_values_list = []
# calculation_steps_list = [1,2,3,4,5,6,7,100]
# for steps in calculation_steps_list:
#     v_ints, v_vals = run_model(list_of_alphas, list_of_betas, time_horizon, steps, serve_rate, False)
#     v_intervals_list.append(v_ints)
#     v_values_list.append(v_vals)
#
# pmd.plot_compare_calc_steps(time_horizon, calculation_steps_list, v_intervals_list, v_values_list)
