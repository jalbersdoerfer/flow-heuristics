
class FlowFunction:
    """This class describes a network flow function, where the type of the function is a step function. The
    time_intervals describe the time intervals in which the flow is constant.
    The corresponding values are the flow_values."""

    def __init__(self):
        # The flow function is a step function where the intervals are stored in the time intervals list
        # and the corresponding values in the intervals are stored in the flow_values list
        # e.g. time_intervals = [(0,5), (5,0), (8,11)] , flow_values = [3, 4.5, 8]
        self.time_intervals = []
        self.flow_values = []

    def get_sum_of_flow(self, t):
        """Returns the cumulated flow until time t."""
        sum_of_flow = 0
        for interval, flow_value in zip(self.time_intervals, self.flow_values):
            # check if b <= t for the interval (a,b). If so the flow_value counts for the whole interval range
            if interval[1] <= t:
                sum_of_flow = sum_of_flow + (interval[1] - interval[0]) * flow_value
            # check if a < t < b for the interval (a,b). If so the flow_value counts for the range (a,t)
            elif interval[0] < t < interval[1]:
                sum_of_flow = sum_of_flow + (t - interval[0]) * flow_value
        return sum_of_flow

    def check_extension(self, interval):
        """Returns true if the interval is an extension to the already existing definition space of the function."""
        # if the definition space is empty and the interval begins at t=0 return true
        if not self.time_intervals and interval[0] == 0:
            return True
        # if the definition space is not empty then check if the interval extends the definition space
        else:
            if self.time_intervals[-1][1] == interval[0]:
                return True
            else:
                return False

    def update_flow_function(self, interval, flow_value):
        """Extends the flow function."""
        # check if the interval extends the time axis of the function without conflicting the existing function
        if self.check_extension(interval):
            self.time_intervals.append(interval)
            self.flow_values.append(flow_value)
        else:
            raise RuntimeError("Flow function update conflicts with existing flow function definition")

    def get_value_at(self, t):
        """Returns the value of the flow at a given time t if the flow is defined for t."""
        for index, interval in enumerate(self.time_intervals):
            if interval[0] < t <= interval[1]:
                return self.flow_values[index]
        # If flow is not defined for that t return -100
        return -100


    def get_combined_structure(self, inflow):
        """Returns the combined intervals in which the
        outflow and the given inflow have constant values. It also returns the corresponding inflow and
        outflow values in these intervals."""
        # first get all the endpoints of the intervals of both flows
        end_points = [interval[1] for interval in self.time_intervals]
        for interval in inflow.time_intervals:
            end_points.append(interval[1])

        # add the 0 to the list
        end_points.append(0)
        # make sure that every endpoint is only once in the list
        end_points = list(set(end_points))
        end_points.sort()
        # cut the endpoints list at the last point where both the inflow and the outflow are known
        last_point = min(self.time_intervals[-1][1], inflow.time_intervals[-1][1])
        end_points = end_points[:end_points.index(last_point)+1]

        # build the structure
        # the combined intervals are the intervals between the endpoints
        combined_intervals = []
        inflow_values = []
        outflow_values = []

        for i, point in enumerate(end_points):
            # only go into this loop when point is not the last point
            if not (i == len(end_points)-1):
                # Create the interval
                combined_intervals.append((point, end_points[i + 1]))
                # Get the middle of the interval
                interval_middle = (end_points[i + 1] - point) / 2 + point
                # Get and append the value of the inflow and the outflow function at the interval middle
                inflow_values.append(inflow.get_value_at(interval_middle))
                outflow_values.append(self.get_value_at(interval_middle))
        # return the structure
        return combined_intervals, inflow_values, outflow_values










