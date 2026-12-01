from data import *
from show import *

if __name__ == "__main__":
    dataframe = delete_extremes_distances()
    sorted_distance = sort_distance()
    plot_average_km_cost(5, 30, 8)
