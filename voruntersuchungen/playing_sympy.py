from sympy.abc import s, t
import sympy as sp
from sympy.physics.control.lti import TransferFunction
from sympy.physics.control.control_plots import impulse_response_plot, step_response_plot
from sympy.plotting import plot

tf1 = TransferFunction(8*s**2 + 18*s + 32, s* (s**3 + 6*s**2 + 14*s + 24), s)

F = tf1.num / tf1.den

# Inverse Laplace-Transformation berechnen, um die Impulsantwort g(t) zu erhalten
g = sp.inverse_laplace_transform(F, s, t)
print(g)

plot(g)