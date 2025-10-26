import matplotlib.pyplot as plt

from random_walk import RandomWalk

# Keep making new walks, as long as the program is active.
while True:
    rw = RandomWalk(10000)
    rw.fill_walk()


    #set the size of the plotting window
    plt.figure(figsize=(10,6))


    point_numbers = list(range(rw.num_points))
    plt.scatter(rw.x_values, rw.y_values, c=point_numbers, cmap=plt.cm.Blues, s=1)

    # Emphasize the first and last points.
    plt.scatter(x=rw.x_values[0], y=rw.y_values[0], c='green', s=10)
    plt.scatter(x=rw.x_values[-1],y=rw.y_values[-1], c='red', s=10)

    #remove axes
    plt.axis('off')

    
    plt.show()
    
    keep_running = input('Make another walk? (y/n) \n')
    if keep_running == 'n':
        break        