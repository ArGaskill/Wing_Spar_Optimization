from Constants import props
from Section_props import calc_section
from scipy.integrate import quad
import math

def evaluate(b_o, h_o, t, loads, properties = props):

    calcs = calc_section(b_o, h_o, t, properties)
    t_f, t_w = t

    stress_results = {}

    for name, data in loads.items():

        #Results from case studies
        case_results = {}
        Vx = abs(data[0])
        Vy = abs(data[1])
        Mx = abs(data[2])
        My = abs(data[3])
        T = abs(data[4])
        w = data[5]

        y = h_o/2
        I_x = calcs["I_x"]
        I_y = calcs["I_y"]
        sig_max = (abs(Mx)*(h_o/2))/I_x + (abs(My)*(b_o/2))/I_y

        #Solid beam case for shear stress
        if calcs["is_solid"] == True:
            b = min(b_o, h_o)
            a = max(b_o, h_o)
            c_1 = 1/(3+1.8*(b/a))
            A = b_o*h_o
            V = math.sqrt(Vx**2 + Vy**2)
            tau_trans = (3*V)/(2*A)
            tau_tors = T/(c_1*a*b**2)
            tau = tau_trans + tau_tors
            tau_web = tau
            tau_flange = tau
            case_results["tau_solid"] = tau

        else:
            #Hollow beam case for shear stress
            Qx = calcs["Q_max_x"]
            Qy = calcs["Q_max_y"]
            A_m = calcs["A_m"]

            tau_trans_flange = (Vx*Qy)/(I_y*2*t_f)
            tau_tors_flange = T/(2*A_m*t_f)
            tau_flange = tau_trans_flange + tau_tors_flange

            tau_trans_web = (Vy*Qx)/(I_x*2*t_w)
            tau_tors_web = T/(2*A_m*t_w)
            tau_web = tau_trans_web + tau_tors_web

        E = properties["E"]
        nu = properties["nu"]
        b_i = calcs["b_i"]
        h_i = calcs["h_i"]

        if h_i == 0 or b_i ==0:
            sig_cr_flange = float("inf")
            tau_cr_web = float("inf")
            sig_cr_web = float("inf")

        else:
            #Hollow beam case for buckling stresses
            sig_cr_flange = ((4*(math.pi**2)*E)/(12*(1-nu**2)))*(t_f/b_i)**2
            tau_cr_web = ((5.34*math.pi**2*E)/(12*(1-nu**2)))*(t_w/h_i)**2
            sig_cr_web = ((4*(math.pi**2)*E)/(12*(1-nu**2)))*(t_w/h_i)**2

        sig_Y = properties["sig_Y"]
        tau_Y = properties["tau_Y"]

        #Factors of safety
        SF_bend = sig_Y/sig_max
        SF_shear_web = tau_Y/tau_web
        SF_shear_flange = tau_Y/tau_flange
        SF_buckle_flange = sig_cr_flange/sig_max
        SF_buckle_web = tau_cr_web/tau_web
        SF_buckle_web_comp = sig_cr_web/sig_max

        sfs = {"bend":SF_bend,
               "shear_web":SF_shear_web,
               "shear_flange": SF_shear_flange,
               "buckle_flange": SF_buckle_flange,
               "buckle_web": SF_buckle_web,
               "buckle_web_comp": SF_buckle_web_comp}

        #Gives lowest SF and which stress caused it
        SF_min = min(sfs.values())
        SF_min_name = min(sfs, key=sfs.get)

        L = properties["L"]

        if w is None:
            delta = None

        elif callable(w):
            K_def, _ = quad(lambda z: w(z) * (z ** 2 * (3 * L - z) / 6), 0, L)
            delta = K_def / (E * I_x)

        else:
            delta = (w*L**4)/(8*E*I_x)

        case_results["sig_max"] = sig_max
        case_results["tau_flange"]= tau_flange
        case_results["tau_web"]= tau_web
        case_results["sig_cr_flange"] = sig_cr_flange
        case_results["tau_cr_web"] = tau_cr_web
        case_results["SF_bend"] = SF_bend
        case_results["SF_shear_web"] = SF_shear_web
        case_results["SF_shear_flange"] = SF_shear_flange
        case_results["SF_buckle_flange"] = SF_buckle_flange
        case_results["SF_buckle_web"] = SF_buckle_web
        case_results["delta"] = delta
        case_results["SF_min"] = SF_min
        case_results["SF_min_name"] = SF_min_name
        case_results["sig_cr_web"] = sig_cr_web
        case_results["SF_buckle_web_comp"] = SF_buckle_web_comp

        stress_results[name] = case_results

    return stress_results



















