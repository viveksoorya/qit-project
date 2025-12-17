import numpy as np
phi = [1,0,0,0,0,0,0,0]

def get_prob_dist(psi, eigen_states):
    probs = np.zeros(8) 
    prob_dist = np.column_stack([eigen_states, probs])
    for eigen_state in eigen_states:
        prob_dist[eigen_state] = innerproduct(psi, eigen_state)
    return prob_dist


def innerproduct(psi, eigen_state):
    return np.transpose(psi) @ eigen_state

def measure_zzz(psi):
    """
    Measures
        input state :  3 qubit, arbitray state
        observable  :  Z each on 1st, 2nd and 3rd qubits
    """
    eigenstates = np.array([[1, 0, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 0, 0, 1]])
    prob_dist = get_prob_dist(psi, eigenstates)
    values = prob_dist[:0]
    probs  = prob_dist[:1]
    post_measurement_state = np.random.choice(values, size=1, p=probs)[0]
    return post_measurement_state

def measure_zzz_ntimes(psi, n):
    """
    Runs the measurement on n equal qubits and returns the measurement statistics.
    """
    result = np.zeros(n)
    for iteration in range(0,n):
        result[iteration] = measure_zzz(psi)
    display_freq_chart(result)
    return result

def display_freq_chart(result):
    """
    Displays a frequency chart of the given array
    """
    import matplotlib.pyplot as plt
    plt.hist(result)
    return result

measure_zzz_ntimes(phi, 1000)
