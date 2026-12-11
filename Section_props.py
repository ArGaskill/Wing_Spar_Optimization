
from Constants import props

def calc_section(b_o, h_o, t, properties = props):

    calcs = {}

    t_f, t_w = t

    if 2*t_w >= b_o or 2*t_f >= h_o:
        b_i = 0
        h_i = 0

    else:
        b_i = b_o - 2*t_w
        h_i = h_o - 2*t_f

    is_solid = (b_i ==0 or h_i == 0)

    A = b_o*h_o - b_i*h_i
    V = A*properties["b"]
    weight = properties["gamma"]*V

    I_x = (b_o*(h_o**3) - b_i*(h_i**3))/12
    I_y = (h_o*(b_o**3) - h_i*(b_i**3))/12
    Q_max_x = (b_o*(h_o**2) - b_i*(h_i**2))/8
    Q_max_y = (h_o*(b_o**2) - h_i*(b_i**2))/8
    A_m = (b_o - t_w)*(h_o - t_f)

    calcs["b_i"] = b_i
    calcs["h_i"] = h_i
    calcs["A"] = A
    calcs["weight"] = weight #total spar weight
    calcs["I_x"] = I_x #vertical bending inertia
    calcs["I_y"] = I_y #horizontal bending inertia
    calcs["Q_max_x"] = Q_max_x #Max first moment of area abt x
    calcs["Q_max_y"] = Q_max_y #Max dirst moment of area bt y
    calcs["A_m"] = A_m #centerline area
    calcs["is_solid"] = is_solid #tells you if spar is solid (True) or hollow (False)

    return calcs










