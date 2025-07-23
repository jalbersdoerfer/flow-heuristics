import model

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

# create the model with the given parameters
model = model.NetworkFlowModel(LIST_OF_ALPHAS, LIST_OF_BETAS, SERVICE_RATE, TIME_HORIZON)

# run the fastest edge algorithm with the given calculation steps (CAUTION: AFTER RUNNING, THE STATE OF THE ALGORITHM
#  IS DIFFERENT (THE EDGES HAVE FLOWS NOW))
model.run_fea(CALC_STEPS)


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
