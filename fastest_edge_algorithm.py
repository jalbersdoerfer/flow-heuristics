import numpy as np
from calculate_v_for_stepfunction import get_v_of_stepfunction
from calculate_tau import get_tau

class FastestEdgeAlgorithm:

    def __init__(self, alphas, betas, serve_rate, time_horizon, calc_steps):
        # List of the edge alphas
        self.LIST_OF_ALPHAS = alphas
        # List of the edge betas
        self.LIST_OF_BETAS = betas
        # Constant service rate
        self.SERVICE_RATE = serve_rate
        # Time horizon T
        self.TIME_HORIZON = time_horizon
        # Number of calculation of tau(t) in [0,T]
        self.CALC_STEPS = calc_steps
        # Create the list with the time values where the travel time functions get evaluated
        # e.g. time_horizon = 6, calculation_steps = 3 -> evaluation_points = [0.0, 2.0, 4.0, 6.0]
        self.EVALUATION_POINTS = np.linspace(0, self.TIME_HORIZON, self.CALC_STEPS + 1).tolist()
        # number of edges in the model
        self.NUMBER_OF_EDGES = len(alphas)
        # Intervals in which the inflows are constant. E.g. u_intervals = [[intervals edge 1], [intervals edge 2], ...]
        self.u_intervals = [[] for i in range(self.NUMBER_OF_EDGES)]
        # Inflow values for the intervals. E.g. u_values = [[values edge 1], [values edge 2], ...]
        self.u_values = [[] for i in range(self.NUMBER_OF_EDGES)]
        # Intervals in which the outflows are constant
        self.v_intervals = [[] for i in range(self.NUMBER_OF_EDGES)]
        # Outflow values for the intervals
        self.v_values = [[] for i in range(self.NUMBER_OF_EDGES)]
        # The current travel time at time t of each edge is stored in this variable initially these are the
        # free flow times of the edges
        self.current_travel_times = [alpha for alpha in alphas]
        # travel times for each evaluation point are stored in this list. At t=0 these are the free flow times
        self.list_of_travel_times = [[alpha for alpha in alphas]]

    def get_best_edge_index(self):
        """Returns the index of the fastest edge. The variable travel_time contains the travel time of each
        edge at this moment. The variable betas contains the edge betas. If there are multiple fastest edges then the
        one with the smallest beta gets returned. If these are also the same then the first one will be picked.
        Before that it could make sense to choose the one with the smallest alpha but this has not yet
        been investigated."""

        # get the minimal value in travel times
        min_value = min(self.current_travel_times)

        # get all the indexes of the edges with the minimal value (for the case that there are more than one)
        minimal_value_indexes = [index for index, value in enumerate(self.current_travel_times) if value == min_value]

        # if there is only one index then return the index. If there are more than one return the one with the smallest
        # corresponding beta
        if len(minimal_value_indexes) == 1:
            return minimal_value_indexes[0]
        else:
            # get the corresponding betas to the fastest edges
            corresponding_betas = [self.LIST_OF_BETAS[val] for val in minimal_value_indexes]
            # find the minimal value
            minimal_beta_value = min(corresponding_betas)
            # Get the index of the minimal value in the corresponding_betas list
            min_index = corresponding_betas.index(minimal_beta_value)
            # Return the corresponding index in the minimal_value_indexes list
            return minimal_value_indexes[min_index]

    def update_edge_flows_and_traveltimes(self, t_index, t, best_edge_index):
        """Updates the lists of the inflow/outflow intervals and values and returns the updated lists. Also returns the
        list with the updated travel times for each edge."""
        for edge_index, val in enumerate(self.LIST_OF_ALPHAS):
            # add the time interval (t, t+timedelta) to the u_intervals list. This is the same for each edge
            self.u_intervals[edge_index] = self.u_intervals[edge_index] + [(t, self.EVALUATION_POINTS[t_index + 1])]

            # add the corresponding inflow of the edges to the u_values list where the inflow for the fastest
            # edge is the service rate and the inflow for the other edges is 0.
            if edge_index == best_edge_index:
                self.u_values[edge_index] = self.u_values[edge_index] + [self.SERVICE_RATE]
            else:
                self.u_values[edge_index] = self.u_values[edge_index] + [0]

            # update the v_intervals and v_values
            self.v_intervals[edge_index], self.v_values[edge_index] = get_v_of_stepfunction(
                self.u_intervals[edge_index],
                self.u_values[edge_index],
                self.LIST_OF_ALPHAS[edge_index],
                self.LIST_OF_BETAS[edge_index])

            # update the new travel time for the next evaluation time
            self.current_travel_times[edge_index] = get_tau(self.EVALUATION_POINTS[t_index + 1],
                                                            self.u_intervals[edge_index],
                                                            self.u_values[edge_index],
                                                            self.v_intervals[edge_index],
                                                            self.v_values[edge_index],
                                                            self.LIST_OF_ALPHAS[edge_index],
                                                            self.LIST_OF_BETAS[edge_index])

    def run_model(self):
        """Run the model with the given parameters. If plot_data is True then plot the model data,
        return the v_intervals and v_values otherwise.
        The initialization returns empty lists of the form: u_intervals = [[intervals edge 0], [intervals edge 1], ... ]
        where u_intervals contains the intervals in which the inflows are constant and u_values contains
        the corresponding values in the same list format. v_intervals and v_values contain the corresponding data for
        the outflows. The travel_times list contains the travel times at the current evaluation point which are the free
        flow times at the beginning. The list_of_traveltimes list contains the edge travel times for each evaluation point
        for plotting."""

        ##### Model Main Loop #####
        ### Generates the data of the fastest-edge algorithm ###
        for t_index, t in enumerate(self.EVALUATION_POINTS):

            # get the index of the fastest edge at time t
            best_edge_index = self.get_best_edge_index()

            # check if there is still an edge where flows can reach the target before T
            if min(self.current_travel_times) < self.TIME_HORIZON - t:
                # update the inflows and outflows for the interval (t, t+delta) and the travel times of each edge
                self.update_edge_flows_and_traveltimes(t_index, t, best_edge_index)
                # update the list of traveltimes for plotting
            else:
                # set the inflow of all edges in the remaining interval (t,T) to zero and calculate and update v
                for edge_index, value in enumerate(self.LIST_OF_ALPHAS):
                    self.u_intervals[edge_index] = self.u_intervals[edge_index] + [(t, self.TIME_HORIZON)]
                    self.u_values[edge_index] = self.u_values[edge_index] + [0]
                    self.v_intervals[edge_index], self.v_values[edge_index] = get_v_of_stepfunction(
                        self.u_intervals[edge_index],
                        self.u_values[edge_index],
                        self.LIST_OF_ALPHAS[edge_index],
                        self.LIST_OF_BETAS[edge_index])

            self.list_of_travel_times.append(self.current_travel_times.copy())