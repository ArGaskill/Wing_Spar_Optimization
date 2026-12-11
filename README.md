# EMA 442 Wing Spar Optimization

Python sizing and optimization framework for a hollow rectangular basswood wing spar (120 in wingspan, Eppler E216 envelope). Uses `scipy.optimize.minimize` (`SLSQP`) to minimize spar weight subject to biaxial bending, transverse and torsional shear, local plate buckling, and tip deflection constraints.

## File Structure

* `Constants.py` — Material properties (basswood), geometric envelope bounds, and design limits.
* `Section_props.py` — Cross-sectional area, weight, moments of inertia ($I_x, I_y$), first moments of area ($Q_{\max,x}, Q_{\max,y}$), and enclosed area ($A_m$).
* `Evaluate.py` — Stress, local buckling, Factor of Safety, and tip deflection calculations across all load cases.
* `Dummy_cases.py` — Placeholder load cases (Liftoff, Hard Landing, Rolling, Pitching) for testing prior to final hand-calc inputs.
* `Optimize.py` — `SLSQP` optimization driver that sizes outer dimensions ($b_o, h_o$) and wall thicknesses ($t_f, t_w$).

## Usage

1. Install dependencies:
   ```bash
   pip install scipy
   ```

2. Run the optimizer:
   ```bash
   python Optimize.py
   ```