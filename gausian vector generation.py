import math
import random as rand
import matplotlib.pyplot as plt


N = 1000
R_matrix = [[1, 0.9, 0,0,0],
            [0.9, 1, 0,0,0],
            [0,0, 1,0,0],
            [0,0,0,1,0.2],
            [0,0,0,0.2,1]]
mu_vector = [1,1,1,1,1]
D = len(mu_vector)

def calculate_matrix_A(R, dimention):
    A = [[0.0 for _ in range(dimention)] for _ in range(dimention)]

    for j in range(dimention):
        sum_diag = 0
        for k in range(j):
            sum_diag += A[j][k] ** 2
        A[j][j] = math.sqrt(R[j][j] - sum_diag)
        for i in range(j + 1, dimention):
            sum_val = 0
            for k in range(j):
                sum_val += A[i][k] * A[j][k]
            A[i][j] = (R[i][j] - sum_val) / A[j][j]

    return A

def generate_xi_vector(dimention):
    xi = []
    for i in range(dimention):
        xi.append(rand.normalvariate(0,1))
    return xi   

def generate_random_vector(A_matrix, dimention):
    nu_vector = []
    xi_vector = generate_xi_vector(dimention)
    for i in range(dimention):
        nu_i = 0
        for j in range(dimention):
            nu_i += xi_vector[j]*A_matrix[i][j]
        nu_vector.append(nu_i + mu_vector[i])
    return nu_vector
    
def draw_graph(data, dimention):
    match dimention:
        case 2:
            for i in range(N):
                plt.scatter(data[i][0], data[i][1], c="blue", s=5)
            plt.grid(True)
            plt.show()
        case 3:
            fig = plt.figure(figsize=(10, 10))
            ax = fig.add_subplot(projection='3d') # or fig.add_subplot(111, projection='3d')
            for i in range(N):
                ax.scatter(data[i][0], data[i][1], data[i][2], c="blue", s=5)
            plt.grid(True)
            plt.show()

def draw_hist(data, dimention):
    fig, axes = plt.subplots(1, dimention, figsize=(5*dimention, 4))

    if dimention == 1:
        axes = [axes]

    for i in range(dimention):
        temp = []
        for j in range(N):
            temp.append(data[j][i])

        axes[i].hist(temp, bins=40)
        axes[i].set_title(f"x{i+1}")
        axes[i].grid(True)

    plt.tight_layout()
    plt.show()

def draw_hist_2d(data):

    x = [v[0] for v in data]
    y = [v[1] for v in data]
    z = [v[2] for v in data]

    fig, axes = plt.subplots(1, 3, figsize=(15,5))

    axes[0].hist2d(x, y, bins=40)
    axes[0].set_title("Гістограма X та Y")
    axes[0].set_xlabel("X")
    axes[0].set_ylabel("Y")

    axes[1].hist2d(x, z, bins=40)
    axes[1].set_title("Гістограма X та Z")
    axes[1].set_xlabel("X")
    axes[1].set_ylabel("Z")

    axes[2].hist2d(y, z, bins=40)
    axes[2].set_title("Гістограма Y та Z")
    axes[2].set_xlabel("Y")
    axes[2].set_ylabel("Z")

    plt.tight_layout()
    plt.show()

def draw_heatmaps(data, dimension):

    columns = []
    for i in range(dimension):
        temp = []
        for j in range(len(data)):
            temp.append(data[j][i])
        columns.append(temp)

    for i in range(dimension):
        for j in range(i+1, dimension):

            plt.figure(figsize=(6,6))

            plt.hist2d(columns[i], columns[j], bins=40)

            plt.title(f"Heatmap X{i+1} vs X{j+1}")
            plt.xlabel(f"X{i+1}")
            plt.ylabel(f"X{j+1}")

            plt.colorbar(label="Density")

            plt.grid(True)
            plt.show()

def main():
    A_matrix = calculate_matrix_A(R_matrix, dimention = D)
    Vectors = []
    for i in range(N):
        Vectors.append(generate_random_vector(A_matrix, D))
    draw_graph(Vectors,D)
    draw_hist(Vectors, D)
    if D ==3:
        draw_hist_2d(Vectors)
    if D == 5:
        draw_heatmaps(Vectors, D)
        for i in range(10):
            print(Vectors[i])

main()