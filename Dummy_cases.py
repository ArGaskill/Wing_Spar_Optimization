
def get_dummy_loads():

    loads = {}

    #Liftoff
    V_lx = 6.2
    V_ly = 27.5 #liftoff shear [lbf]
    M_lx = 825.0 #liftoff root moment [lbf*in]
    M_ly = 85.0
    T_l = 15.0  #liftoff root torsion [lbf*in]
    w_l = 0.46  #distributed load [lbf/in]
    loads["Liftoff"] = [V_lx, V_ly, M_lx, M_ly, T_l, w_l]

    #Hard Landing
    V_hlx = 3.1
    V_hly = 55.0
    M_hlx = 1400.0
    M_hly = 95
    T_hl = 15.0
    w_hl = None
    loads["Hard Landing"] = [V_hlx, V_hly, M_hlx, M_hly, T_hl, w_hl]

    #Rolling
    V_rx = 2.0
    V_ry = 32.5
    M_rx = 1050.0
    M_ry = 45.0
    T_r = 120.0
    w_r = None
    loads["Rolling"] = [V_rx, V_ry, M_rx, M_ry, T_r, w_r]

    #Pitching
    V_px = 2.5
    V_py = 44.0
    M_px = 1150.0
    M_py = 60.0
    T_p = 50.0
    w_P = None
    loads["Pitching"] = [V_px, V_py, M_px, M_py, T_p, w_P]

    return loads









