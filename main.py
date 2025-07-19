import numpy as np
import fastest_edge_algo as fea

##### Model parameters #####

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

# plotting the fastest edge model behaviour with the given parameters
fea.run_model(LIST_OF_ALPHAS, LIST_OF_BETAS, TIME_HORIZON, SERVICE_RATE, EVALUATION_POINTS, True)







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
