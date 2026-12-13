"""Samples are the sheets of the menu 'Examples' of RainWork: one for
each kind of plot, each showing what its form can do."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple


class Samples:
  """
  The sheets of the menu 'Examples', by title, each as a '.rain' file
  holds it; see 'RainFile'. 'getTitles' gives the titles in the order
  of the menu, 'getData' the sheet of a title. The menu holds a
  submenu for each category of 'CATEGORIES', which 'getCategories'
  gives, every sample in one of them.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _line(text: str, color: str = '', seeds: Tuple = (),
            style: Optional[Dict] = None) -> Dict:
    """Gives a line as a file holds it; the color is chosen by order
    where none is given."""
    line = {'text': text, 'seeds': [list(seed) for seed in seeds],
            'style': dict(style or {})}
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
  #  The submenus of the menu 'Examples', and the titles in each.
  CATEGORIES = (
      ('Curves and Areas', ('Curves and a Running Wave',
                            'Implicit Curves', 'Regions',
                            'Areas and Integrals')),
      ('Differential Equations', ('Direction Fields',
                                  'Direction Field, Pendulum')),
      ('Complex Maps', ('Complex Map', 'Complex Map, Moving Pole',
                        'Complex Map, Tiles and Rays')),
      ('Riemann Zeta', ('Riemann Zeta Function',
                        'Riemann Zeta, Up the Critical Strip',
                        'Riemann Zeta on the Real Line',
                        "Riemann's Drain")),
      ('Fractals', ('Mandelbrot Set', 'Mandelbrot Zoom', 'Julia Sets')),
  )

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
  def getCategories(cls) -> List[Tuple[str, List[str]]]:
    """
    Gives each category of the menu with the titles of its samples, as
    'CATEGORIES' orders them.

    Raises
    ------

    ValueError
      A sample is in no category, or in more than one, or a category
      names a sample there is not.
    """
    titles = cls.getTitles()
    placed = [title for _, held in cls.CATEGORIES for title in held]
    for title in titles:
      if placed.count(title) != 1:
        infoSpec = """The sample '%s' is in %d categories of the menu,
        not 1."""
        raise ValueError(' '.join((infoSpec % (
            title, placed.count(title))).split()))
    for title in placed:
      if title not in titles:
        infoSpec = """A category of the menu names '%s', which is no
        sample."""
        raise ValueError(' '.join((infoSpec % title).split()))
    return [(name, list(held)) for name, held in cls.CATEGORIES]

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
    #  Riemann's Drain: the point of the plane of zeta that 's' shows,
    #  by a Moebius map sending 'i' to infinity and the critical line to
    #  a circle, moved up by 't', then pulled in to within 120 of 0,
    #  where the series of zeta stays true and nothing overflows.
    folded = '(-8 + 10*(1 - i*s)/(1 + i*s) + i*t)'
    drained = '(%s/(1 + (abs(%s)/120)**4)**0.25)' % (folded, folded)
    return [
        ('Curves and a Running Wave', {
            'lines': [line('y = sin(x - t)', blue),
                      line('y = a*exp(-x**2/4)*cos(3*x)', red),
                      line('x = 0.5*y**2 - 4', green),
                      line('y = tan(x)/4', orange)],
            'parameters': [parameter('t', 0.0, 0.0, 6.283185307, 4.0),
                           parameter('a', 2.0, -3.0, 3.0, 3.0, True)],
            'look': {'numbers': 'Multiples of \u03c0', 'arrows': True,
                     'legend': 'Top right'},
            'view': {'x': 0.0, 'y': 0.0, 'unit': 60.0}}),
        ('Implicit Curves', {
            'lines': [line('x**2 + y**2 = r**2', blue),
                      line('(x**2 + y**2)**2 = 8*(x**2 - y**2)',
                           violet),
                      line('y**2 = x**3 - 2*x + c', red)],
            'parameters': [parameter('r', 3.0, 0.5, 6.0, 4.0, True),
                           parameter('c', 1.0, -2.0, 2.0, 6.0, True)],
            'view': {'x': 0.0, 'y': 0.0, 'unit': 55.0}}),
        ('Regions', {
            'lines': [line('y < sin(x) + 1', blue),
                      line('x**2 + y**2 <= r**2', red),
                      line('abs(x) + abs(y) > 5', green)],
            'parameters': [parameter('r', 2.5, 0.5, 5.0, 4.0, True)],
            'view': {'x': 0.0, 'y': 0.0, 'unit': 50.0}}),
        ('Areas and Integrals', {
            'lines': [line('§ x*sin(x) dx | x in [0, b]', blue),
                      line('§ exp(-x**2) dx | x in [-3, -1]', red),
                      line('§ (cos(x) - x/4) dx | x in [-6, -3]',
                           green)],
            'parameters': [parameter('b', 3.0, 0.0, 9.42, 6.0, True)],
            'look': {'paper': 'Light', 'title': 'Areas under curves',
                     'axes': 'Frame at the edges', 'legend': 'Top left',
                     'grid': 'Grid'},
            'view': {'x': 0.0, 'y': 0.0, 'unit': 55.0}}),
        ('Direction Fields', {
            'lines': [line('dy/dx = x - y', blue,
                           ((0.0, 2.0), (0.0, -2.0), (-3.0, 0.0))),
                      line("y'**2 = x", red, ((4.0, 0.0),))],
            'parameters': [],
            'view': {'x': 0.0, 'y': 0.0, 'unit': 55.0}}),
        ('Direction Field, Pendulum', {
            'lines': [line('y*dy/dx = -k*sin(x)', violet,
                           ((0.0, 1.0), (0.0, 2.0), (0.0, 3.0)))],
            'parameters': [parameter('k', 1.0, 0.2, 3.0, 5.0, True)],
            'view': {'x': 0.0, 'y': 0.0, 'unit': 50.0}}),
        ('Complex Map', {
            'lines': [line(
                'z = (s**2 - 1)*(s - 2 - i)**2/(s**2 + 2 + 2*i)')],
            'parameters': [],
            'view': {'x': 0.0, 'y': 0.0, 'unit': 90.0}}),
        ('Complex Map, Moving Pole', {
            'lines': [line('z = (s**3 - 1)/(s - p*exp(i*t))')],
            'parameters': [parameter('t', 0.0, 0.0, 6.283185307, 6.0),
                           parameter('p', 1.5, 0.0, 2.5)],
            'view': {'x': 0.0, 'y': 0.0, 'unit': 110.0}}),
        ('Complex Map, Tiles and Rays', {
            'lines': [line('z = exp(s) + 1/s', '', (), {
                'scheme': 'Tiles of Re z and Im z', 'rays': '12',
                'bands': 'None', 'tile': 0.5})],
            'parameters': [],
            'view': {'x': 0.0, 'y': 0.0, 'unit': 120.0}}),
        ('Riemann Zeta Function', {
            'lines': [line('z = zeta(s)'),
                      line('x = 0.5', '#e6cc6e')],
            'parameters': [],
            'look': {'title': "Riemann's zeta function and its critical "
                              "line",
                     'xName': 'Re s', 'yName': 'Im s',
                     'legend': 'Top right'},
            'view': {'x': 0.5, 'y': 15.0, 'unit': 30.0}}),
        ('Riemann Zeta, Up the Critical Strip', {
            'lines': [line('z = zeta(s + 1j*t)'),
                      line('x = 0.5', '#e6cc6e')],
            'parameters': [parameter('t', 0.0, 0.0, 60.0, 30.0, True)],
            'look': {'title': 'zeta(s + it): the zeros pass by on the '
                              'critical line',
                     'xName': 'Re s', 'yName': 'Im s - t'},
            'view': {'x': 0.5, 'y': 0.0, 'unit': 40.0}}),
        ('Riemann Zeta on the Real Line', {
            'lines': [line('y = zeta(x)', blue),
                      line('y = 1/(x - 1) + 0.5772156649', orange)],
            'parameters': [],
            'look': {'legend': 'Top left', 'arrows': True},
            'view': {'x': 0.0, 'y': 0.0, 'unit': 45.0}}),
        ('Mandelbrot Set', {
            'lines': [line('z = z**2 + s', '', (), {'iterations': 300})],
            'parameters': [],
            'view': {'x': -0.6, 'y': 0.0, 'unit': 260.0}}),
        ('Mandelbrot Zoom', {
            'lines': [line(
                'z = z**2 + (-0.10109636384562 + 0.95628651080914*i)'
                ' + s/2**t', '', (), {'iterations': 500,
                                      'stripes': 60.0})],
            'parameters': [parameter('t', 0.0, 0.0, 22.0, 45.0, True)],
            'view': {'x': 0.0, 'y': 0.0, 'unit': 220.0}}),
        ('Julia Sets', {
            'lines': [line('z = z**2 + (a + b*i)', '', (), {
                'palette': 'Fire', 'iterations': 200,
                'stripes': 24.0})],
            'parameters': [parameter('a', -0.8, -0.9, -0.7, 8.0, True),
                           parameter('b', 0.156, 0.1, 0.2, 11.0, True)],
            'view': {'x': 0.0, 'y': 0.0, 'unit': 260.0}}),
        ("Riemann's Drain", {
            'lines': [
                line('# The whole plane of the zeta function, folded so '
                     'its point at'),
                line('# infinity is the black drain at the top. The '
                     'critical line is'),
                line('# the circle; the zeros below -1 lie on the line '
                     'under it. As t'),
                line('# moves, every zero flows around and into the '
                     'drain.'),
                line('z = zeta(' + drained + ')/(1 + abs(zeta('
                     + drained + '))) * exp(-(0.3/abs(s - i))**4)',
                     '', (), {'softness': 1.0, 'bands': 'Doubling',
                              'rays': '12', 'saturation': 1.0})],
            'parameters': [parameter('t', 0.0, 0.0, 60.0, 20.0, True)],
            'look': {'grid': 'None', 'axes': 'None', 'numbers': 'None'},
            'view': {'x': 0.0, 'y': 0.0, 'unit': 330.0}}),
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
