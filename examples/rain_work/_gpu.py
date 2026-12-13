"""Gpu is the graphics card as RainWork computes on it, through torch,
where torch and a card of CUDA are there: complex maps and fractals
then compute there instead of with numpy."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
import threading
from typing import TYPE_CHECKING

import numpy as np

from ._zeta import Zeta

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, Optional


class Gpu:
  """
  The graphics card, through torch. torch is optional: RainWork needs
  only numpy, and where torch is not installed, or finds no card of
  CUDA, 'isAvailable' is false and everything computes with numpy as
  before.

  What computes on the card
  -------------------------

  The pictures of colors: the counts of a fractal, see
  'FractalPlot.countEscapes', hundreds of steps for every pixel, and
  the values of a complex map, see 'ComplexPlot.computeMap', as zeta,
  a sum of up to hundreds of powers at every pixel. Each pixel is
  computed alike and apart from the rest, which is what a card is made
  for. The curves stay with numpy: they are few points, and their time
  goes to drawing.

  How a formula computes on it
  ----------------------------

  'Formula.evaluate' takes a table of functions and constants: numpy's,
  or the one 'getSpace' gives, of torch's functions by the same names.
  On the card, the variables are tensors of the pixels, and the
  parameters and the constants tensors of one element, see 'toTensor'.
  A function of torch takes tensors only, so each function of
  'getSpace' makes a plain number it is given a tensor first, as the
  '2' of 'atan2(y, 2)'; so 'exp(t*pi*1j)' computes as with numpy.
  Numbers written out stay plain numbers otherwise: torch squares
  'z**2' as fast and as exactly as numpy only where the '2' is plain.
  Numbers are complex of two 64-bit parts, as with numpy, so a deep
  zoom keeps its digits.

  A few functions torch does not have for complex numbers ('floor',
  'ceil', 'round', and 'sign', which is written with 'sgn' there);
  'getSpace' writes them as numpy does, so a line computes the same on
  either.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _loadTorch() -> Any:
    """Gives the module torch, or None where it cannot be imported."""
    try:
      import torch
    except ImportError:
      return None
    return torch

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The most numbers 'toTensor' keeps.
  MOST_KEPT = 4096

  #  Fallback Variables

  #  Private Variables
  #  The module torch, once looked for, or False where it is missing.
  __torch_module__ = None
  #  Whether the user lets pictures compute on the card.
  __gpu_enabled__ = True
  __gpu_space__ = None
  #  The numbers made tensors, by type and value; see 'toTensor'.
  __number_tensors__ = {}

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def getTorch(cls) -> Any:
    """Gives the module torch, or None where it is not installed."""
    if cls.__torch_module__ is None:
      cls.__torch_module__ = cls._loadTorch() or False
    return cls.__torch_module__ or None

  @classmethod
  def isAvailable(cls) -> bool:
    """Tells whether torch is installed and finds a card of CUDA."""
    torch = cls.getTorch()
    return torch is not None and torch.cuda.is_available()

  @classmethod
  def isEnabled(cls) -> bool:
    """Tells whether pictures compute on the card: where it is there
    and the user has not turned it off."""
    return cls.__gpu_enabled__ and cls.isAvailable()

  @classmethod
  def getName(cls) -> Optional[str]:
    """Gives the name of the card, or None where there is none."""
    if not cls.isAvailable():
      return None
    return cls.getTorch().cuda.get_device_name(0)

  @classmethod
  def getSpace(cls) -> Dict[str, Callable]:
    """Gives the functions of 'Formula.FUNCTIONS' as torch computes
    them on tensors, by the same names, and the constants as tensors of
    one element on the card; made once."""
    if cls.__gpu_space__ is not None:
      return cls.__gpu_space__
    torch = cls.getTorch()

    def isComplex(value: Any) -> bool:
      """Tells whether a value is a complex tensor or number."""
      if isinstance(value, complex):
        return True
      return torch.is_tensor(value) and value.is_complex()

    def onParts(job: Callable) -> Callable:
      """Gives a function of torch that, for complex values, does its
      job to the real and the imaginary part apart, as numpy does."""

      def run(value: Any) -> Any:
        """Does the job, part by part where the value is complex."""
        if isComplex(value):
          return torch.complex(job(value.real), job(value.imag))
        return job(value)

      return run

    def sign(value: Any) -> Any:
      """Gives the sign, for complex values the direction, as numpy."""
      return torch.sgn(value) if isComplex(value) else torch.sign(value)

    def imag(value: Any) -> Any:
      """Gives the imaginary part, 0 for a real value, as numpy."""
      return torch.imag(value) if isComplex(value) else value * 0.0

    def cbrt(value: Any) -> Any:
      """Gives the real cube root, of the sign of the value."""
      return torch.sign(value) * torch.abs(value) ** (1.0 / 3.0)

    space = {
        'sin': torch.sin, 'cos': torch.cos, 'tan': torch.tan,
        'sec': lambda value: 1.0 / torch.cos(value),
        'csc': lambda value: 1.0 / torch.sin(value),
        'cot': lambda value: torch.cos(value) / torch.sin(value),
        'asin': torch.asin, 'acos': torch.acos, 'atan': torch.atan,
        'arcsin': torch.asin, 'arccos': torch.acos,
        'arctan': torch.atan, 'atan2': torch.atan2,
        'sinh': torch.sinh, 'cosh': torch.cosh, 'tanh': torch.tanh,
        'asinh': torch.asinh, 'acosh': torch.acosh,
        'atanh': torch.atanh, 'exp': torch.exp, 'log': torch.log,
        'ln': torch.log, 'log2': torch.log2, 'log10': torch.log10,
        'sqrt': torch.sqrt, 'cbrt': cbrt, 'abs': torch.abs,
        'sign': sign, 'floor': onParts(torch.floor),
        'ceil': onParts(torch.ceil), 'round': onParts(torch.round),
        'hypot': torch.hypot, 'min': torch.minimum,
        'max': torch.maximum, 're': torch.real, 'im': imag,
        'conj': torch.conj_physical, 'arg': torch.angle,
        'zeta': Zeta.computeOnCard,
    }
    def takeFloats(job: Callable) -> Callable:
      """Gives a function of torch that takes plain numbers, as tensors
      of one element, and whole numbers as floats, as numpy's functions
      do; torch's take tensors only, and some no whole numbers."""

      def run(*values: Any) -> Any:
        """Computes, the values made tensors of floats first."""
        made = []
        for value in values:
          if not torch.is_tensor(value):
            value = cls.toTensor(value)
          if not (value.is_floating_point() or value.is_complex()):
            value = value.to(torch.float64)
          made.append(value)
        return job(*made)

      return run

    space = {name: takeFloats(job) for name, job in space.items()}
    for name, value in (('pi', math.pi), ('e', math.e),
                        ('tau', 2.0 * math.pi), ('i', 1j)):
      space[name] = cls.toTensor(value)
    cls.__gpu_space__ = space
    return space

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setEnabled(cls, enabled: bool) -> None:
    """Lets pictures compute on the card, or keeps them to numpy."""
    cls.__gpu_enabled__ = bool(enabled)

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

  @classmethod
  def startWarming(cls) -> None:
    """Starts the card on a thread of its own, where it is there and
    enabled: the first work of torch on a card in a session takes a
    second or two, which is then spent while the window opens, not on
    the first fractal."""
    if not cls.isEnabled():
      return
    torch = cls.getTorch()

    def warm() -> None:
      """Squares a few complex numbers on the card, and waits."""
      tensor = cls.toCard(np.ones(4096, dtype=np.complex128))
      (tensor ** 2 + tensor * tensor).sum().item()
      torch.cuda.synchronize()

    threading.Thread(target=warm, name='RainWorkWarming',
                     daemon=True).start()

  @classmethod
  def toTensor(cls, value: Any) -> Any:
    """
    Gives a number as a tensor of one element on the card: complex of
    two 64-bit parts, a float of 64 bits, or a whole number of 64 bits.
    Each number is made a tensor once and kept, as a formula computes
    anew at every step.

    Raises
    ------

    TypeError
      The value is no number.
    """
    torch = cls.getTorch()
    if torch.is_tensor(value):
      return value
    if isinstance(value, bool) or not isinstance(
        value, (int, float, complex, np.number)):
      infoSpec = """Only numbers are made tensors, not %r."""
      raise TypeError(infoSpec % (value,))
    key = (type(value), value)
    kept = cls.__number_tensors__.get(key)
    if kept is not None:
      return kept
    if isinstance(value, (complex, np.complexfloating)):
      dtype = torch.complex128
    elif isinstance(value, (int, np.integer)):
      dtype = torch.int64
    else:
      dtype = torch.float64
    made = torch.tensor(value, dtype=dtype, device='cuda')
    if len(cls.__number_tensors__) < cls.MOST_KEPT:
      cls.__number_tensors__[key] = made
    return made

  @classmethod
  def toCard(cls, values: Any) -> Any:
    """Gives a numpy array as a complex tensor on the card."""
    torch = cls.getTorch()
    found = np.ascontiguousarray(values, dtype=np.complex128)
    return torch.from_numpy(found).to('cuda')

  @classmethod
  def toArray(cls, tensor: Any) -> Any:
    """Gives a tensor on the card as a numpy array."""
    return tensor.detach().cpu().numpy()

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
