import model
import numpy as np
import plot_model_data as pmd

##### Model parameters #####

# list of the edge alphas
LIST_OF_ALPHAS = [4, 8, 6, 2]

# list of the edge betas
LIST_OF_BETAS = [0.05, 0.2, 0.01, 0.3]

# constant service rate
SERVICE_RATE = 10

# Time horizon T
TIME_HORIZON = 30

# The size of the interval for which the inflow stays constant before it switches in the fastest edge algo
TIME_DELTA = 1

# The calculation horizon for the model for the fastest edge algorithm
CALCULATION_HORIZON = 40

# create the model with the given parameters
model = model.NetworkFlowModel(LIST_OF_ALPHAS, LIST_OF_BETAS, SERVICE_RATE, TIME_HORIZON)

# run the fastest edge algorithm with the given calculation steps (CAUTION: AFTER RUNNING, THE STATE OF THE ALGORITHM
#  IS DIFFERENT (THE EDGES HAVE FLOWS NOW))
model.run_fea(TIME_DELTA, CALCULATION_HORIZON)


####### Plot Model Data #######
# Plot Edge traveltime over time
evaluation_points = np.arange(0, CALCULATION_HORIZON, TIME_DELTA).tolist()
list_of_traveltimes = [[edge.get_travel_time(t) for edge in model.edges] for t in evaluation_points]

pmd.plot_edge_traveltimes(evaluation_points, list_of_traveltimes)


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
