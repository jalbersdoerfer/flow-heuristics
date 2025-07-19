from http.cookiejar import cut_port_re

import numpy as np
from calculate_v_for_stepfunction import get_v_of_stepfunction
from calculate_tau import get_tau
import plot_model_data as pmd

def get_best_edge_index(travel_times, betas):
    """Returns the index of the fastest edge. The variable travel_time contains the travel time of each
    edge at this moment. The variable betas contains the edge betas. If there are multiple fastest edges then the
    one with the smallest beta gets returned. If these are also the same then the first one will be picked.
    Before that it could make sense to choose the one with the smallest alpha but this has not yet
    been investigated."""

    # get the minimal value in travel times
    min_value = min(travel_times)

    # get all the indexes of the edges with the minimal value (for the case that there are more than one)
    minimal_value_indexes = [index for index, value in enumerate(travel_times) if value == min_value]

    # if there is only one index then return the index. If there are more than one return the one with the smallest
    # corresponding beta
    if len(minimal_value_indexes) == 1:
        return minimal_value_indexes[0]
    else:
        # get the corresponding betas to the fastest edges
        corresponding_betas = [betas[val] for val in minimal_value_indexes]
        # find the minimal value
        minimal_beta_value = min(corresponding_betas)
        # Get the index of the minimal value in the corresponding_betas list
        min_index = corresponding_betas.index(minimal_beta_value)
        # Return the corresponding index in the minimal_value_indexes list
        return minimal_value_indexes[min_index]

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

    # The current travel_time at time t of each edge is stored in this variable
    # the edge travel times at the beginning are the free flow times of the edges
    current_travel_times = [alpha for alpha in alphas]

    # travel times for each evaluation point are saved in this list for plotting
    list_of_travel_times = [[i for i in alphas]]

    return u_intervals, u_values, v_intervals, v_values, current_travel_times, list_of_travel_times

def update_edge_flows(alphas, u_intervals, u_values, v_intervals, v_values, t_index, t, evaluation_points,
                      current_travel_times, service_rate, best_edge_index, beta):
    """Updates the lists of the inflow/outflow intervals and values and returns the updated lists. Also returns the
    list with the updated travel times for each edge."""
    for edge_index, val in enumerate(alphas):
        # add the time interval (t, t+timedelta) to the u_intervals list. This is the same for each edge
        u_intervals[edge_index] = u_intervals[edge_index] + [(t, evaluation_points[t_index + 1])]

        # add the corresponding inflow of the edges to the u_values list where the inflow for the fastest
        # edge is the service rate and the inflow for the other edges is 0.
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
        current_travel_times[edge_index] = get_tau(evaluation_points[t_index + 1], u_intervals[edge_index],
                                                   u_values[edge_index], v_intervals[edge_index], v_values[edge_index],
                                                   alphas[edge_index], beta[edge_index])

    return u_intervals, u_values, v_intervals, v_values, current_travel_times


def run_model(alphas, beta, time_horizon, service_rate, evaluation_points, plot_data=False):
    """Run the model with the given parameters. If plot_data is True then plot the model data,
    return the v_intervals and v_values otherwise.
    The initialization returns empty lists of the form: u_intervals = [[intervals edge 0], [intervals edge 1], ... ]
    where u_intervals contains the intervals in which the inflows are constant and u_values contains
    the corresponding values in the same list format. v_intervals and v_values contain the corresponding data for
    the outflows. The travel_times list contains the travel times at the current evaluation point which are the free
    flow times at the beginning. The list_of_traveltimes list contains the edge travel times for each evaluation point
    for plotting."""

    u_intervals, u_values, v_intervals, v_values, current_travel_times, list_of_travel_times = initialize_model(alphas)

    ##### Model Main Loop #####
    ### Generates the data of the fastest-edge algorithm ###
    for t_index, t in enumerate(evaluation_points):

        # get the index of the fastest edge at time t
        best_edge_index = get_best_edge_index(current_travel_times, beta)

        # check if there is still an edge where flows can reach the target before T
        if min(current_travel_times) < time_horizon - t:

            # update the inflow  and  outflow function  and the travel times of each edge where the whole service rate
            # goes to the best edge

            u_intervals, u_values , v_intervals, v_values, current_travel_times = update_edge_flows(alphas,
                                                                                                    u_intervals,
                                                                                                    u_values,
                                                                                                    v_intervals,
                                                                                                    v_values,
                                                                                                    t_index, t,
                                                                                                    evaluation_points,
                                                                                                    current_travel_times,
                                                                                                    service_rate,
                                                                                                    best_edge_index,
                                                                                                    beta)
        else:
            # set the inflow of all edges in the remaining interval (t,T) to zero and calculate and update v
            for edge_index, value in enumerate(alphas):
                u_intervals[edge_index] = u_intervals[edge_index] + [(t, time_horizon)]
                u_values[edge_index] = u_values[edge_index] + [0]
                v_intervals[edge_index], v_values[edge_index] = get_v_of_stepfunction(u_intervals[edge_index],
                                                                                      u_values[edge_index],
                                                                                      alphas[edge_index],
                                                                                      beta[edge_index])

        # update the list of traveltimes for plotting
        list_of_travel_times.append(current_travel_times.copy())
    if plot_data:
        ####### Plot the data #######
        pmd.plot_edge_traveltimes(evaluation_points, list_of_travel_times[:-1])
        pmd.plot_edge_flows(u_intervals, u_values, v_intervals, v_values)
        pmd.plot_inflow_distribution(u_intervals, u_values)
        pmd.plot_sum_of_outflow_over_t(time_horizon, v_intervals, v_values)
    else:
        return v_intervals, v_values