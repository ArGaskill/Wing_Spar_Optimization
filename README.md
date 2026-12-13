# EMA 442 Wing Spar Optimization

Python sizing and optimization framework for a hollow rectangular basswood spar inside a Eppler E216 wing. Uses `scipy.optimize.minimize` (`SLSQP`) to minimize spar weight subject to biaxial bending, transverse and torsional shear, local plate buckling, and tip deflection constraints.

## File Structure

* `Constants.py` — Material properties (basswood), geometric envelope bounds, and design limits.
* `Section_props.py` — Cross-sectional area, weight, moments of inertia ($I_x, I_y$), first moments of area ($Q_{\max,x}, Q_{\max,y}$), and enclosed area ($A_m$).
* `Evaluate.py` — Stress, local buckling, Factor of Safety, and tip deflection calculations across all load cases.
* `Load_cases.py` — Load cases (Liftoff, Hard Landing, Rolling, Pitching) from the hand calculated values.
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