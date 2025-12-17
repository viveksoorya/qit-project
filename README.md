Tasks
------------------------------------------------------------------
- [x] Find the Matrix representation of Sz: [[1,0],[0,-1]] 
- [x] Eigenvalues for Sz tensor 3 is {1,1,1,1,-1,-1,-1,-1}, with eigenvectors: {[1, 0, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 0, 0, 1]}
------------------------------------------------------------------
- [x] a function get_prob_dist() that returns a probability distribution [an 8 by 2 array, with the first column as states and the second column as probabilities], given the set of eigenstates and the input state: 
def get_prob_dist(psi, eigen_states):
    prob_dist = np.zeroes((8,2))
    prob_dist[:,0] = eigen_states
    for eigen_state in eigen_states:
        prob_dist[eigen_state] = innerproduct(psi, eigen_state)
    return prob_dist
------------------------------------------------------------------
- [x] a funciton that returns inner product of two given states
def innerproduct(psi, eigen_state):
    return numpy.transpose(psi) @ eigen_state
------------------------------------------------------------------
- [x] Implement measure_zzz(psi)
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
------------------------------------------------------------------
- [ ] Run the function 1000 times and store the results as an array: call 
measure_zzz_ntimes(psi, 1000)
------------------------------------------------------------------
- [x] Implement measure_zzz_ntimes(psi, n)
def measure_zzz_ntimes(psi, n):
    """
    Runs the measurement on n equal qubits and returns the measurement statistics.
    """
    result = np.zeros(n)
    for iteration in range(0,n):
        result[iteration] = measure_zzz(psi)
    display_freq_chart(result)
    return result
------------------------------------------------------------------
- [x] Implement display_freq_chart(result)
def display_freq_chart(array):
    """
    Displays a frequency chart of the given array
    """
    import matplotlib.pyplot as plt
    plt.hist(result)
    return result
------------------------------------------------------------------


- [ ] Display the frequency bar chart for the eigenstates.
- [ ] parameterize input state of 3 qubits
- [ ] implement a main

