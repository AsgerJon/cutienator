"""Zeta computes Riemann's zeta function over the whole complex plane,
for the function 'zeta' of the lines of RainWork, with numpy or with
torch on the graphics card."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
from typing import TYPE_CHECKING

import numpy as np

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict


class Zeta:
  """
  Riemann's zeta function, zeta(s) = 1 + 1/2**s + 1/3**s + ..., as
  continued to every complex 's' but the pole at 1. Both 'compute', of
  numpy arrays and numbers, and 'computeOnCard', of tensors of torch,
  compute it the same way.

  Right of the critical line
  --------------------------

  Where the real part of 's' is at least 1/2, by the method of Peter
  Borwein: the alternating series of the eta function, whose terms are
  weighted so the sum converges fast, divided by '1 - 2**(1 - s)':

    zeta(s) = -1 / (1 - 2**(1 - s)) * sum over k below n of
              (-1)**k * (d_k / d_n - 1) / (k + 1)**s

  with 'd_k' the sums 'n * sum over i up to k of (n + i - 1)! * 4**i
  / ((n - i)! * (2i)!)'. The error falls as '(3 + sqrt 8)**-n' and
  grows as 'exp(pi |t| / 2)' with the imaginary part 't', so 'n' is
  chosen for the largest 't' computed, for some 15 true digits; see
  'countTerms'.

  Left of it
  ----------

  By the functional equation,

    zeta(s) = 2**s * pi**(s - 1) * sin(pi s / 2) * Gamma(1 - s)
              * zeta(1 - s)

  where '1 - s' is right of the line, and Gamma by the approximation of
  Lanczos, see 'gammaOf'. At 0 itself the equation is 0 times the pole
  of zeta at 1, and zeta is its limit, -1/2. Far left, the factors
  outgrow the numbers of a computer, and zeta is infinite there, as a
  picture shows white.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def countTerms(height: float) -> int:
    """Gives how many terms the series needs for some 15 true digits
    where the imaginary part is at most a height, from 20 to
    'MOST_TERMS'."""
    needed = (math.log(3.0 * (1.0 + 2.0 * height))
              + math.pi * height / 2.0 + 36.0) / math.log(3.0 + 8 ** 0.5)
    return int(min(Zeta.MOST_TERMS, max(20, math.ceil(needed))))

  @staticmethod
  def findWeights(count: int) -> Any:
    """Gives the weights of the series of a number of terms,
    '(-1)**k * (d_k / d_n - 1)' for k from 0 to n - 1; made once for
    each number."""
    kept = Zeta.__made_weights__.get(count)
    if kept is not None:
      return kept
    terms = [1.0 / count]
    for i in range(1, count + 1):
      terms.append(terms[-1] * 4.0 * (count + i - 1) * (count - i + 1)
                   / ((2 * i) * (2 * i - 1)))
    sums = np.cumsum(np.array(terms) * count)
    shares = sums[:count] / sums[count]
    signs = np.where(np.arange(count) % 2 == 0, 1.0, -1.0)
    weights = signs * (shares - 1.0)
    Zeta.__made_weights__[count] = weights
    return weights

  @staticmethod
  def gammaOf(z: Any, space: Dict[str, Any]) -> Any:
    """Gives Gamma of values whose real part is at least 1/2, by the
    approximation of Lanczos of 'GAMMA_SHIFT' and 'LANCZOS', in the
    functions of a space: numpy's or torch's."""
    exp, log = space['exp'], space['log']
    z = z - 1.0
    total = Zeta.LANCZOS[0]
    for index, weight in enumerate(Zeta.LANCZOS[1:], start=1):
      total = total + weight / (z + index)
    shifted = z + Zeta.GAMMA_SHIFT + 0.5
    return (math.sqrt(2.0 * math.pi)
            * exp((z + 0.5) * log(shifted) - shifted) * total)

  @staticmethod
  def _computeIn(s: Any, space: Dict[str, Any]) -> Any:
    """Gives zeta of complex values, in the functions of a space, as
    the class tells."""
    exp, log, sin = space['exp'], space['log'], space['sin']
    where = space['where']
    left = space['real'](s) < 0.5
    w = where(left, 1.0 - s, s)
    height = space['highest'](w)
    weights = Zeta.findWeights(Zeta.countTerms(height))
    total = 0.0 * w
    for k, weight in enumerate(weights.tolist()):
      total = total + weight * exp(-w * math.log(k + 1.0))
    right = -total / (1.0 - exp((1.0 - w) * math.log(2.0)))
    factor = (exp(s * math.log(2.0)) * exp((s - 1.0) * math.log(math.pi))
              * sin(math.pi * s / 2.0) * Zeta.gammaOf(1.0 - s, space))
    found = where(left, factor * right, right)
    return where(s == 0.0, -0.5 + 0.0 * s, found)

  @staticmethod
  def compute(value: Any) -> Any:
    """Gives zeta of a number or a numpy array, as complex numbers."""
    s = np.asarray(value, dtype=np.complex128)
    space = {'exp': np.exp, 'log': np.log, 'sin': np.sin,
             'where': np.where, 'real': np.real,
             'highest': lambda w: float(np.max(np.abs(np.imag(w)),
                                               initial=0.0))}
    with np.errstate(all='ignore'):
      found = Zeta._computeIn(np.atleast_1d(s), space)
    return found[0] if s.ndim == 0 else found.reshape(s.shape)

  @staticmethod
  def computeOnCard(value: Any) -> Any:
    """Gives zeta of a tensor of torch, as complex numbers, computed on
    the card it is on."""
    import torch
    s = value.to(torch.complex128)
    if s.numel() == 0:
      return s
    space = {'exp': torch.exp, 'log': torch.log, 'sin': torch.sin,
             'where': torch.where, 'real': torch.real,
             'highest': lambda w: float(w.imag.abs().max().item())}
    return Zeta._computeIn(s, space)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The most terms of the series, as for a height of some 200.
  MOST_TERMS = 300
  #  The approximation of Gamma by Lanczos: its shift and its weights.
  GAMMA_SHIFT = 7.0
  LANCZOS = (0.99999999999980993, 676.5203681218851, -1259.1392167224028,
             771.32342877765313, -176.61502916214059, 12.507343278686905,
             -0.13857109526572012, 9.9843695780195716e-6,
             1.5056327351493116e-7)

  #  Fallback Variables

  #  Private Variables
  #  The weights of the series made, by the number of terms.
  __made_weights__ = {}

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
