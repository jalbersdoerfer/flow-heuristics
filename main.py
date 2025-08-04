import copy
import model
import plot_model_data as pmd

#################################### Model  ####################################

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

#################################### Fastest Edge Algorithm ####################################
# run the fastest edge algorithm with the given parameters (CAUTION: AFTER RUNNING, THE STATE OF THE ALGORITHM
#  IS DIFFERENT (THE EDGES HAVE FLOWS NOW))
model.run_fea(calculation_steps=30, calculation_horizon=TIME_HORIZON)

####### Plot Model Data #######
# Plot Edge traveltime over time
pmd.plot_edge_traveltimes(model, CALCULATION_HORIZON, TIME_DELTA, block_plot=False)
# Plot inflow distribution over time
pmd.plot_inflow_distribution(model, TIME_HORIZON, block_plot=False)
# Plot edge flows over time
pmd.plot_edge_flows(model, block_plot=False)
# Plot the cumulated sum of flow that has reached the target until time t
pmd.plot_sum_of_outflow_until_time_horizon(model, TIME_HORIZON, block_plot=False)

# comparing if more calculation steps leat to a grater outflow
calculation_steps = [1,2,3,4,5,6,7,30,100]
# Plot the cumulated sum of outflow that has reached the target until t for the algorithm with different numbers of
# calculation steps
# use a copy of the model for this plot
model2 = copy.deepcopy(model)
pmd.plot_calc_steps_comp(model2, TIME_HORIZON, calculation_steps, block_plot=True)

# ################################### Random Search Algorithm ####################################
# # Set the maximal number of experiments the rsa should do
# max_num_samples = 200
# pmd.plot_compare_rsa_samples(model, max_num_samples)