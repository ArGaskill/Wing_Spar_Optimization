
def get_dummy_loads():

    loads = {}

    #Liftoff
    V_lx = 8.54
    V_ly = 23.72 #liftoff shear [lbf]
    M_lx = 729.07 #liftoff root moment [lbf*in]
    M_ly = 83.86
    T_l = 5.58  #liftoff root torsion [lbf*in]
    w_l = 0.4582  #distributed load [lbf/in]
    loads["Liftoff"] = [V_lx, V_ly, M_lx, M_ly, T_l, w_l]

    #Hard Landing
    V_hlx = 3.125
    V_hly = 22.94
    M_hlx = 713.96
    M_hly = 93.75
    T_hl = 17.01
    w_hl = 0.4582
    loads["Hard Landing"] = [V_hlx, V_hly, M_hlx, M_hly, T_hl, w_hl]

    #Rolling
    V_rx = 1.84
    V_ry = 12.26
    M_rx = 969.55
    M_ry = 12.44
    T_r = 5.13
    w_r = .21616
    loads["Rolling"] = [V_rx, V_ry, M_rx, M_ry, T_r, w_r]

    #Pitching
    V_px = 1.84
    V_py = 14.53
    M_px = 879.56
    M_py = 4.74
    T_p = 269.38
    w_P = .21616
    loads["Pitching"] = [V_px, V_py, M_px, M_py, T_p, w_P]

    return loads









