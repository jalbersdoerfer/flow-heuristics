import edge
import numpy as np
import math
import random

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

    def random_float_sample(self, random_seed=0):
        """Returns a random inflow value for every edge so that the sum of the edges is the service rate of the
        model."""
        # Set the random seed for reproduction of the results. If seed is 0 just use random numbers every time
        if random_seed !=0:
            random.seed(random_seed)
        # Generate a list with random numbers in [0,1]
        random_numbers = [random.random() for _ in self.edges]
        # Normalize the numbers so that their sum is the service_rate
        total_sum = sum(random_numbers)
        normalized_numbers = [(num/total_sum) * self.service_rate for num in random_numbers]

        return normalized_numbers

    def run_fea(self, calculation_steps, calculation_horizon):
        """Runs the fastest edge algorithm on the model with the given calculation steps.
        After the running the method the 'state' of the algorithm changes. The edges have flows that describe the
        network flow over time through the model."""

        # Clear the model (inflow and outflow function) before running the algorithm
        for e in self.edges:
            e.clear_edge()

        if calculation_steps == 1:
            # get the fastest edge of the model at time t
            fastest_edge = self.get_fastest_edge(0)
            # fill the edges
            for e in self.edges:
                if e == fastest_edge:
                    e.add_flow((0, calculation_horizon), self.service_rate)
                else:
                    e.add_flow((0, calculation_horizon), 0)
        else:
            # Generate the list with the evaluation points
            time_delta = calculation_horizon / calculation_steps
            evaluation_points = np.arange(0, calculation_horizon+1, time_delta).tolist()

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

    def run_rsa(self, num_samples):
        """Runs the random search algorithm on the model and sends the best distribution of flow that
        generated the highest cumulated outflow until the time horizon into the edges.
        The num_samples variable decides how many random samples are made until the best sample gets returned.
        After the running the method the 'state' of the algorithm changes. The edges have flows that describe
        the network flow over time through the model."""

        # Clear the model (inflow and outflow function) before running the algorithm
        for e in self.edges:
            e.clear_edge()

        best_outflow = 0
        best_sample = []

        for i in range(num_samples):
            # generate a random inflow for every edge
            edge_inflows = self.random_float_sample()
            # fill the edge inflows with the given numbers
            for e, flow in zip(self.edges, edge_inflows):
                e.add_flow((0,self.time_horizon), flow)
            # Calculate the cumulated outflow for the given distribution
            outflow = sum([e.outflow.get_sum_of_flow(self.time_horizon) for e in self.edges])
            # update the best outflow and best sample if necessary
            if outflow > best_outflow:
                best_outflow = outflow
                best_sample = edge_inflows
            # clear the edges to start with empty edges again in the next loop
            for e in self.edges:
                e.clear_edge()
        # After all experiments are done send the best flow distribution into the edges
        for e, flow in zip(self.edges, best_sample):
            e.add_flow((0,self.time_horizon), flow)

        # Set the model_filled parameter to true since the model edges have values now
        self.model_filled = True