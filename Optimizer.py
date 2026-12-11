from scipy.optimize import minimize
from Constants import props
from Section_props import calc_section
from Evaluate import evaluate
from Dummy_cases import get_dummy_loads

# x = [b_o, h_o, t_f, t_w]
x0 = [1.5, 4.0, 0.25, 0.15]
loads = get_dummy_loads()

bounds = [
    (0.1, props["b_max"]),
    (0.1, props["h_max"]),
    (props["t_min"], 0.6),
    (props["t_min"], 0.4)]


def objective(x):
    b_o, h_o, t_f, t_w = x
    calcs = calc_section(b_o, h_o, (t_f, t_w), props)
    return calcs["weight"]


def ineq_constraints(x):
    b_o, h_o, t_f, t_w = x
    calcs = calc_section(b_o, h_o, (t_f, t_w), props)
    stress_results = evaluate(b_o, h_o, (t_f, t_w), loads, props)

    c = []

    # avoid beam being stuck at solid
    for case in stress_results.values():
        for key, val in case.items():
            if key.startswith("SF_") and key not in ("SF_min", "SF_min_name"):
                c.append(val - props["SF_target"])

    # Deflection, weight cap, and strictly-hollow constraints
    c.append(props["delta_max"] - stress_results["Liftoff"]["delta"])
    c.append(props["W_spar_max"] - calcs["weight"])
    c.append(b_o - 2 * t_w - 0.01)
    c.append(h_o - 2 * t_f - 0.01)

    return c


constraints = {"type": "ineq", "fun": ineq_constraints}
result = minimize(objective, x0, method="SLSQP", bounds=bounds, constraints=constraints)

print("Success:", result.success, "|", result.message)
if result.success:
    b_o, h_o, t_f, t_w = result.x
    calcs = calc_section(b_o, h_o, (t_f, t_w), props)
    res = evaluate(b_o, h_o, (t_f, t_w), loads, props)

    print(f"b_o = {b_o:.4f} in, h_o = {h_o:.4f} in, t_f = {t_f:.4f} in, t_w = {t_w:.4f} in")
    print(f"Weight = {calcs['weight']:.4f} lb | Liftoff Deflection = {res['Liftoff']['delta']:.4f} in")
    for name, case in res.items():
        print(f"  {name:14s}: SF_min = {case['SF_min']:.3f} ({case['SF_min_name']})")