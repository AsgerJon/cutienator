"""Samples are the sheets of the menu 'Examples' of RainWork: one for
each kind of plot, each showing what its form can do."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Tuple


class Samples:
  """
  The sheets of the menu 'Examples', by title, each as a '.rain' file
  holds it; see 'RainFile'. 'getTitles' gives the titles in the order
  of the menu, 'getData' the sheet of a title.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _line(text: str, color: str = '', seeds: Tuple = ()) -> Dict:
    """Gives a line as a file holds it; the color is chosen by order
    where none is given."""
    line = {'text': text, 'seeds': [list(seed) for seed in seeds]}
    if color:
      line['color'] = color
    return line

  @staticmethod
  def _parameter(name: str, value: float, low: float, high: float,
                 period: float = 5.0, bounce: bool = False) -> Dict:
    """Gives a parameter as a file holds it."""
    return {'name': name, 'value': value, 'low': low, 'high': high,
            'period': period, 'bounce': bounce}

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def getTitles(cls) -> List[str]:
    """Gives the titles of the samples, in the order of the menu."""
    return [title for title, _ in cls._getSamples()]

  @classmethod
  def getData(cls, title: str) -> Dict[str, Any]:
    """
    Gives the sheet of a sample, as a file holds it.

    Raises
    ------

    KeyError
      There is no sample of that title.
    """
    for found, data in cls._getSamples():
      if found == title:
        return data
    infoSpec = """There is no sample '%s'."""
    raise KeyError(infoSpec % title)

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

  @classmethod
  def _getSamples(cls) -> List[Tuple[str, Dict[str, Any]]]:
    """Gives every sample, by title."""
    line, parameter = cls._line, cls._parameter
    blue, red, green = '#70a2f0', '#ee6262', '#88c878'
    orange, violet = '#eca256', '#b288e8'
    return [
        ('Curves and a Running Wave', {
            'lines': [line('y = sin(x - t)', blue),
                      line('y = a*exp(-x^2/4)*cos(3*x)', red),
                      line('x = 0.5*y^2 - 4', green),
                      line('y = tan(x)/4', orange)],
            'parameters': [parameter('t', 0.0, 0.0, 6.283185307, 4.0),
                           parameter('a', 2.0, -3.0, 3.0, 3.0, True)],
            'view': {'x': 0.0, 'y': 0.0, 'unit': 60.0}}),
        ('Implicit Curves', {
            'lines': [line('x^2 + y^2 = r^2', blue),
                      line('(x^2 + y^2)^2 = 8*(x^2 - y^2)', violet),
                      line('y^2 = x^3 - 2*x + c', red)],
            'parameters': [parameter('r', 3.0, 0.5, 6.0, 4.0, True),
                           parameter('c', 1.0, -2.0, 2.0, 6.0, True)],
            'view': {'x': 0.0, 'y': 0.0, 'unit': 55.0}}),
        ('Regions', {
            'lines': [line('y < sin(x) + 1', blue),
                      line('x^2 + y^2 <= r^2', red),
                      line('abs(x) + abs(y) > 5', green)],
            'parameters': [parameter('r', 2.5, 0.5, 5.0, 4.0, True)],
            'view': {'x': 0.0, 'y': 0.0, 'unit': 50.0}}),
        ('Areas and Integrals', {
            'lines': [line('§ x*sin(x) dx | x in [0, b]', blue),
                      line('§ exp(-x^2) dx | x in [-3, -1]', red),
                      line('§ (cos(x) - x/4) dx | x in [-6, -3]',
                           green)],
            'parameters': [parameter('b', 3.0, 0.0, 9.42, 6.0, True)],
            'view': {'x': 0.0, 'y': 0.0, 'unit': 55.0}}),
        ('Direction Fields', {
            'lines': [line('dy/dx = x - y', blue,
                           ((0.0, 2.0), (0.0, -2.0), (-3.0, 0.0))),
                      line("y'^2 = x", red, ((4.0, 0.0),))],
            'parameters': [],
            'view': {'x': 0.0, 'y': 0.0, 'unit': 55.0}}),
        ('Direction Field, Pendulum', {
            'lines': [line('y*dy/dx = -k*sin(x)', violet,
                           ((0.0, 1.0), (0.0, 2.0), (0.0, 3.0)))],
            'parameters': [parameter('k', 1.0, 0.2, 3.0, 5.0, True)],
            'view': {'x': 0.0, 'y': 0.0, 'unit': 50.0}}),
        ('Complex Map', {
            'lines': [line('z = (s^2 - 1)*(s - 2 - i)^2/(s^2 + 2 + 2*i)')],
            'parameters': [],
            'view': {'x': 0.0, 'y': 0.0, 'unit': 90.0}}),
        ('Complex Map, Moving Pole', {
            'lines': [line('z = (s^3 - 1)/(s - p*exp(i*t))')],
            'parameters': [parameter('t', 0.0, 0.0, 6.283185307, 6.0),
                           parameter('p', 1.5, 0.0, 2.5)],
            'view': {'x': 0.0, 'y': 0.0, 'unit': 110.0}}),
    ]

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
