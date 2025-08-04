import flow_function

class Edge:
    """This class represents an edge in a network. The travel time through the edge at a certain time t depends
    linear on the volume of the edge at time t."""
    def __init__(self, alpha, beta):
        self.alpha = alpha
        self.beta = beta
        self.inflow = flow_function.FlowFunction()
        self.outflow = flow_function.FlowFunction()

    def get_edge_volume(self, t):
        """Returns the volume of flow on the edge at time t."""
        return self.inflow.get_sum_of_flow(t) - self.outflow.get_sum_of_flow(t)

    def get_travel_time(self, t):
        """Return the travel time of the edge at time t. If t=0 return the free flow time alpha."""
        if t == 0:
            return self.alpha
        else:
            return self.alpha + self.beta * self.get_edge_volume(t)

    def get_interval_border(self, t):
        """Calculate t + tau(t) for a given t"""
        return t + self.get_travel_time(t)

    def calculate_constant_outflow(self, constant_inflow, constant_outflow):
        """Calculate the constant outflow value for a given constant inflow and constant outflow"""
        return constant_inflow / (self.beta * (constant_inflow - constant_outflow) + 1)

    # def alt_gen_outflow(self):
    #     # Set the initial outflow from [0,alpha] to 0.
    #     self.outflow.time_intervals = [(0, self.alpha)]
    #     self.outflow.flow_values = [0]
    #     # set the left border of the next outflow interval to the right border of the one before
    #     t_left = self.outflow.time_intervals[-1][1]
    #     # calculate the right interval border which is t_left + tau(t_left)
    #     t_right = self.get_interval_border(t_left)


    def generate_outflow_from_inflow(self, alpha, beta):
        """Generate the outflow function depending on the current inflow function of the edge."""
        # Set the outflow to 0 for (0, alpha) if outflow is empty
        if not self.outflow.time_intervals:
            self.outflow.time_intervals = [(0, alpha)]
            self.outflow.flow_values = [0]
        # get the intervals where the inflow and the outflow are constant and the corresponding
        # inflow and outflow values to calculate the next parts of the outflow function
        combined_intervals, inflow_values, outflow_values = self.outflow.get_combined_structure(self.inflow)

        # Reset outflow of the edge since this gets calculated again in the next for loop and the data is
        # still stored in the combined intervals
        self.outflow.time_intervals = [(0, alpha)]
        self.outflow.flow_values = [0]

        # calculate the new outflow function
        for interval, inf_val, out_val in zip(combined_intervals, inflow_values, outflow_values):
            # Stop if inflow_values are unknown (if the value equals -100)
            if not (inf_val == -100):
                # calculate t_left and t_right
                t_left = self.get_interval_border(interval[0])
                t_right = self.get_interval_border(interval[1])
                # create the new interval
                new_outflow_interval = (t_left, t_right)
                # calculate the constant outflow value in this interval
                new_outflow_value = self.calculate_constant_outflow(inf_val, out_val)
                # update the flow function
                self.outflow.time_intervals.append(new_outflow_interval)
                self.outflow.flow_values.append(new_outflow_value)

        # Run again as long as the outflow function is known for a shorter period than the inflow function.
        # If the maximum of the definition space of the inflow function is used terminate the loop
        if self.inflow.time_intervals[-1][1] >= self.outflow.time_intervals[-1][1]:
            self.generate_outflow_from_inflow(alpha, beta)

    def add_flow(self, interval, flow_value):
        """Adds the flow for the current interval to the edge and updates the resulting outflow function"""
        # Extend the function
        self.inflow.update_flow_function(interval, flow_value)
        # Update the outflow depending on the new inflow
        self.generate_outflow_from_inflow(self.alpha, self.beta)

    def clear_edge(self):
        """Clears the current inflow and outflow of the edge."""
        self.inflow = flow_function.FlowFunction()
        self.outflow = flow_function.FlowFunction()
