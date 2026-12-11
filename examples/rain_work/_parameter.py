"""Parameter is a free name of the lines of RainWork, as 'a' in
'y == a*sin(x)': a value set by a slider, and played as an animation."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict


class Parameter:
  """
  A parameter: its name, its value, the range its slider spans, and how
  it plays.

  Playing
  -------

  A parameter that plays moves through its range in 'period' seconds.
  At the end it starts again from the beginning, or, where it bounces,
  turns and goes back. Any parameter can play, so 'y == sin(x - t)'
  with 't' playing is a wave running along.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  What a new parameter starts with.
  DEFAULTS = {'value': 1.0, 'low': -5.0, 'high': 5.0, 'period': 5.0,
              'bounce': False}

  #  Fallback Variables

  #  Private Variables
  __parameter_name__ = None
  __parameter_value__ = 1.0
  __parameter_low__ = -5.0
  __parameter_high__ = 5.0
  #  The seconds a sweep of the range takes.
  __parameter_period__ = 5.0
  __parameter_bounce__ = False
  __parameter_playing__ = False
  #  Which way it plays: 1 up, -1 down, while it bounces.
  __parameter_heading__ = 1.0

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getName(self) -> str:
    """Gives the name, as 'a'."""
    return self.__parameter_name__

  def getValue(self) -> float:
    """Gives the value."""
    return self.__parameter_value__

  def getLow(self) -> float:
    """Gives the lower end of the range."""
    return self.__parameter_low__

  def getHigh(self) -> float:
    """Gives the upper end of the range."""
    return self.__parameter_high__

  def getPeriod(self) -> float:
    """Gives the seconds a sweep of the range takes, playing."""
    return self.__parameter_period__

  def isBouncing(self) -> bool:
    """Tells whether it turns at the ends, instead of starting again."""
    return self.__parameter_bounce__

  def isPlaying(self) -> bool:
    """Tells whether it plays."""
    return self.__parameter_playing__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setValue(self, value: float) -> None:
    """
    Sets the value; the range grows to hold it.

    Raises
    ------

    ValueError
      The value is not finite.
    """
    value = float(value)
    if not math.isfinite(value):
      infoSpec = """The value of '%s' must be finite, not %r."""
      raise ValueError(infoSpec % (self.getName(), value))
    self.__parameter_value__ = value
    self.__parameter_low__ = min(self.__parameter_low__, value)
    self.__parameter_high__ = max(self.__parameter_high__, value)

  def setRange(self, low: float, high: float) -> None:
    """
    Sets the range; the value is kept inside it.

    Raises
    ------

    ValueError
      The ends are not finite, or the lower is not below the upper.
    """
    low, high = float(low), float(high)
    if not (math.isfinite(low) and math.isfinite(high) and low < high):
      infoSpec = """The range of '%s' must go up, from %r to %r."""
      raise ValueError(infoSpec % (self.getName(), low, high))
    self.__parameter_low__ = low
    self.__parameter_high__ = high
    self.__parameter_value__ = min(high, max(low, self.getValue()))

  def setPeriod(self, seconds: float) -> None:
    """
    Sets the seconds a sweep of the range takes.

    Raises
    ------

    ValueError
      It is not a positive finite number.
    """
    seconds = float(seconds)
    if not (math.isfinite(seconds) and seconds > 0.0):
      infoSpec = """A sweep takes a positive time, not %r seconds."""
      raise ValueError(infoSpec % seconds)
    self.__parameter_period__ = seconds

  def setBouncing(self, bounce: bool) -> None:
    """Sets whether it turns at the ends."""
    self.__parameter_bounce__ = bool(bounce)

  def setPlaying(self, playing: bool) -> None:
    """Sets whether it plays."""
    self.__parameter_playing__ = bool(playing)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __repr__(self) -> str:
    """Names the parameter and its value."""
    return '<Parameter %s = %g in [%g, %g]>' % (
        self.getName(), self.getValue(), self.getLow(), self.getHigh())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, name: str) -> None:
    """
    A parameter of a name, with the values of 'DEFAULTS'.

    Raises
    ------

    ValueError
      The name is no name of Python.
    """
    if not name.isidentifier():
      infoSpec = """A parameter is named as Python names, not %r."""
      raise ValueError(infoSpec % (name,))
    self.__parameter_name__ = name

  @classmethod
  def fromData(cls, data: Dict[str, Any]) -> Parameter:
    """
    Gives a parameter as 'toData' gave it.

    Raises
    ------

    KeyError
      The data has no name.
    ValueError
      A value of the data is not allowed.
    """
    parameter = cls(str(data['name']))
    parameter.setRange(data.get('low', cls.DEFAULTS['low']),
                       data.get('high', cls.DEFAULTS['high']))
    parameter.setValue(data.get('value', cls.DEFAULTS['value']))
    parameter.setPeriod(data.get('period', cls.DEFAULTS['period']))
    parameter.setBouncing(data.get('bounce', cls.DEFAULTS['bounce']))
    return parameter

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def step(self, seconds: float) -> None:
    """Plays on for a time: moves the value as far as a sweep in
    'period' seconds goes."""
    low, high = self.getLow(), self.getHigh()
    span = high - low
    moved = span * seconds / self.getPeriod()
    if not self.isBouncing():
      self.__parameter_value__ = low + (
          self.getValue() - low + moved) % span
      return
    value = self.getValue() + self.__parameter_heading__ * moved
    while value > high or value < low:
      if value > high:
        value = 2.0 * high - value
      else:
        value = 2.0 * low - value
      self.__parameter_heading__ = -self.__parameter_heading__
    self.__parameter_value__ = value

  def toData(self) -> Dict[str, Any]:
    """Gives the parameter as a '.rain' file keeps it."""
    return {'name': self.getName(), 'value': self.getValue(),
            'low': self.getLow(), 'high': self.getHigh(),
            'period': self.getPeriod(), 'bounce': self.isBouncing()}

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
