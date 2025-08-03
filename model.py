import edge
import numpy as np
import math
import plot_model_data as pmd

class NetworkFlowModel:
    """This class represents a network model with parallel edges between two nodes. The time a flow particle needs
    to travel through an edge depends linear on the current volume of flow on the edge. After initializing
    the edges do not contain flow (inflow and outflow functions)."""

    def __init__(self, alphas, betas, service_rate, time_horizon):
        self.edges = [edge.Edge(alpha, beta) for alpha, beta in zip(alphas, betas)]
        self.service_rate = service_rate
        self.time_horizon = time_horizon
        # if an algorithm was run on the model the edges are filled with values and this resolves to True
        self.model_filled = False

    def get_fastest_edge(self, t):
        """Returns the edge with the lowest travel time at time t. If there are no values for the given time
        then the edge with the lowest free flow time gets returned. If two or more edges have the same lowest
        travel time, the one with the lowest congestion time beta gets returned"""

        # Set the initial fastest_travel_time to infinity since every traveltime has to be lower.
        # Set the initial fastest edge to the first edge in the model
        fastest_travel_time = math.inf
        fastest_edge = self.edges[0]

        for e in self.edges:
                # get travel time of edge at time t
                travel_time = e.get_travel_time(t)

                # if the travel_time of edge e is equal and has lower beta than the current fastest edge then
                # update the fastest edge. also update when the travel_time of e is lower than the current fastest
                # edge
                if (travel_time == fastest_travel_time) and (e.beta < fastest_edge.beta):
                        fastest_edge = e
                elif travel_time < fastest_travel_time:
                    fastest_edge = e
                    fastest_travel_time = travel_time

        return fastest_edge



    def run_fea(self, time_delta, calculation_horizon):
        """Runs the fastest edge algorithm on the model with the given calculation steps.
        After the running the method the 'state' of the algorithm changes. The edges have flows that describe the
        network flow over time through the model."""

        # Generate the list with the evaluation points
        evaluation_points = np.arange(0, calculation_horizon, time_delta).tolist()

        ### Generates the data of the fastest-edge algorithm ###
        for index, t in enumerate(evaluation_points):
            # only enter the loop if t is smaller than the last evaluation point
            if t < evaluation_points[-1]:
                # get the fastest edge of the model at time t
                fastest_edge = self.get_fastest_edge(t)
                # check if the flow on the fastest edge can reach the target before T
                remaining_time = self.time_horizon - t
                # get the time interval for which the flow is constant
                current_interval = (evaluation_points[index], evaluation_points[index + 1])

                if fastest_edge.get_travel_time(t) < remaining_time:
                    # send the service rate for the current interval into the fastest edge
                    # and send 0 flow into the other edges
                    for e in self.edges:
                        if e == fastest_edge:
                            e.add_flow(current_interval, self.service_rate)
                        else:
                            e.add_flow(current_interval, 0)
                # if new flow can't reach the target node stop sending flow for the remaining evaluation points
                else:
                    for e in self.edges:
                        e.add_flow(current_interval, 0)

        # Set the model_filled parameter to true since the model edges have values now
        self.model_filled = True

    def plot_edge_traveltimes(self, calculation_horizon, time_delta, block_plot):
        """Plots the edge traveltimes at different times depending on the calculation_horizon and the time_delta.
        If block_plot is True then every following plot after this doesn't show up before this plot is closed."""
        if self.model_filled:
            evaluation_points = np.arange(0, calculation_horizon, time_delta).tolist()
            pmd.plot_edge_traveltimes(evaluation_points, self.edges, block_plot)
        else:
            print("Model is empty! Run algorith first to fill edges")

    def plot_inflow_dist(self, block_plot):
        """Plots the inflow distribution over time. If block_plot is True then every following plot after this
        doesn't show up before this plot is closed."""
        if self.model_filled:
            pmd.plot_inflow_distribution(self.edges, block_plot)
        else:
            print("Model is empty! Run algorith first to fill edges")

    def plot_edge_flows(self, block_plot):
        """Plots the inflow and outflow distribution for every edge over time. If block_plot is True then every
        following plot after this doesn't show up before this plot is closed."""
        if self.model_filled:
            pmd.plot_edge_flows(self.edges, block_plot)
        else:
            print("Model is empty! Run algorith first to fill edges")

    def plot_sum_of_outflow_until_time_horizon(self, time_horizon, block_plot):
        """Plots the cumulated flow that reached the target until time t. If block_plot is True then every
        following plot after this doesn't show up before this plot is closed."""
        if self.model_filled:
            pmd.plot_sum_of_outflow_until_time_horizon(time_horizon, self.edges, block_plot)
        else:
            print("Model is empty! Run algorith first to fill edges")
