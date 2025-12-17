from random import randint
import numpy as np
from numpy import numpy.tensordot as tp

def measure_zzz(psi_3):
    z = np.array()
    zzz = np.tp(z,z,z)
    return zzz @ psi_3
