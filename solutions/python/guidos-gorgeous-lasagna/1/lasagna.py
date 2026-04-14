EXPECTED_BAKE_TIME = 40  #the expected bake time in minutes for the lasagna (pre-defined const)
PREPARATION_TIME = 2    #the preparation time in minutes for each layer of the lasagna (pre-defined const)

def bake_time_remaining(elapsed_bake_time):
    return EXPECTED_BAKE_TIME - elapsed_bake_time  # calculation to determine the remaining bake time by subtracting the elapsed bake time from the expected bake time

def preparation_time_in_minutes(number_of_layers):
    return PREPARATION_TIME * number_of_layers # calculation to determine the preparation time by multiplying the number of layers by the preparation time per layer

def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    return preparation_time_in_minutes(number_of_layers) + elapsed_bake_time # calculation to determine the total elapsed time by adding the preparation time (calculated using the number of layers) and the elapsed bake time