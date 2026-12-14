

props = {

########################################################################################################################
# Material Properties for Basswood
########################################################################################################################

    "E": 1.46e6, #elastic modulus [psi]
    "sig_Y": 7700.0, #yield stress in grain direction [psi]
    "tau_Y": 1200.0, #shear yield stress in grain direction [psi]
    "gamma": .015, #weight density [lb/in^3]
    "nu": 0.3, #approx Poisson's ratio

########################################################################################################################
# Geometry Constraints
########################################################################################################################

    "b": 120.0, #total wingspan [in]
    "D_fuse": 14.0, #fuselage diameter [in]
    "L": 60, #length of half of the wing [in]
    "h_max": 4, #maximum spar depth [in]
    "b_max": 1.5, #maximum spar width [in]
    "t_min": 0.005, #min wall thickness [in]

########################################################################################################################
# Design Limits
########################################################################################################################

    "delta_max": 4.0, #max tip deflection [in]
    "W_spar_max": 2.44, #max spar weight [lb]
    "SF_target": 1.5    , #target factor of safety

########################################################################################################################
# Reference Constants
########################################################################################################################

    "W_max": 55.0, #max takeoff weight [lb]
    "W_wing": 3.0, #weight of the wing [lb]
    "c": 31.0, #chord length [in]
    "n": 2.0 #hard landing load factor

}

if __name__ == "__main__":
    print(props)