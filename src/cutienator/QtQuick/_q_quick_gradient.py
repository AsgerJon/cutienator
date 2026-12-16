"""
QQuickGradient binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QQuickGradient in
#  'QtQuick/private/qquickrectangle_p.h', a header ClassGenerator writes no
#  class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum
from ..QtCore import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Tuple

  from ..QtGui import QColor
  from ..QtQml import QQmlListProperty


class QQuickGradient(QObject):
  """
  The cute side of Qt's QQuickGradient: the colors a 'Rectangle' of QML is
  filled with, what QML calls a 'Gradient'. The gradients of QtQuickShapes
  are built on it, so it is what every gradient of Qt Quick has: its stops,
  each a color and a position.

    for position, color in series.gradient().gradientStops():
      print(position, color.name())

  It is built on the cute 'QObject', as Qt's QQuickGradient is built on Qt's
  QObject, and has everything that class has.

  An eldritch class: a program cannot make one by its name. QML makes them,
  and Qt hands them out, as 'QAreaSeries.gradient()' does one built on it.

  What exists
  -----------

  Every function Qt's QQuickGradient offers a program, 4 in all: 'stops',
  'gradientStops', 'orientation' and 'setOrientation'; the signals 'updated'
  and 'orientationChanged'; and the enumerating class 'Orientation'.

  What to expect
  --------------

  - Qt removes it together with what it was made in, as the Rectangle or the
    QAreaSeries it is written inside of in QML. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++. A program does not remove it: 'deleteLater'
    raises 'RuntimeError'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  #  The enumerating class Qt writes inside QQuickGradient.

  class Orientation(CuteNum):
    """
    The enum 'QQuickGradient::Orientation' of Qt, with the 2 names Qt gives
    in it and the numbers of 'Qt.Orientation'.
    """

    Vertical = Kee[int](2)
    Horizontal = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickGradient'
  #  The signals Qt declares in QQuickGradient, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('updated', 'orientationChanged')

  #  A program may use a QQuickGradient and may not make one by its name: QML
  #  makes them. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Qt goes on using the C++ object and removes it itself: 'deleteLater'
  #  is refused. See 'CuteMixin.__removed_with__'.
  __removed_with__ = 'what it was made in, as a QAreaSeries'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def stops(self) -> QQmlListProperty:
    """
    Calls Qt's 'QQmlListProperty<QQuickGradientStop>
    QQuickGradient::stops()': the colors of the gradient, in the order they
    were put in. The list is the gradient's own, and a program changes it:
    'append', 'clear' and the others of 'QQmlListProperty'. Qt does not send
    'updated' for a change of the list: a program that changes the list of a
    gradient in use emits it.

    Returns
    -------

    QQmlListProperty
      A new cute QQmlListProperty of QQuickGradientStop around the copy
      Qt gave back, which Python owns. It holds this gradient. It
      refuses None for a stop with 'TypeException'. A stop of another
      gradient stands in both lists, goes with the gradient it was made
      in, and is taken out of this one then.
    """
    #  QQmlListProperty<QQuickGradientStop> QQuickGradient::stops()
    from ..QtQml import QQmlListProperty
    from . import QQuickGradientStop
    address = self.uglySide.call('ritual_cute_quick_gradient_stops')
    return QQmlListProperty._cuteListOf(
        address, self, QQuickGradientStop, 'QtQuick',
        'ritual_cute_quick_gradient_drop_stops', self._guardStops)

  def gradientStops(self) -> List[Tuple[float, QColor]]:
    """
    Calls Qt's 'QGradientStops QQuickGradient::gradientStops() const': where
    each color is and which one it is, as 'QGradient.setStops' takes them.

    Returns
    -------

    List[Tuple[float, QColor]]
      A list of Python of a tuple for each stop, the lowest position
      first: the position and a new cute QColor around a copy of the
      color, which Python owns. Changing it changes nothing in the
      gradient.
    """
    from ..QtGui import QColor
    #  Held by a name until the ritual has run, and read after.
    positions = QList[float]()
    colors = QList[QColor]()
    #  QGradientStops QQuickGradient::gradientStops() const
    self.uglySide.call(
        'ritual_cute_quick_gradient_gradient_stops',
        self._valueOf(positions), self._valueOf(colors))
    return [*zip(positions, colors)]

  def orientation(self) -> QQuickGradient.Orientation:
    """
    Calls Qt's 'Orientation QQuickGradient::orientation() const': which way
    the colors go across a 'Rectangle' of QML. The gradients of QtQuickShapes
    have it and do not read it.

    Returns
    -------

    QQuickGradient.Orientation
      The member standing for the number Qt gave back.
    """
    #  Orientation QQuickGradient::orientation() const
    number = self.uglySide.call('ritual_cute_quick_gradient_orientation')
    return QQuickGradient.Orientation(number)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Orientation)
  def setOrientation(
      self,
      orientation: QQuickGradient.Orientation,
  ) -> None:
    """
    Calls Qt's 'void QQuickGradient::setOrientation(Orientation
    orientation)'. The signals 'orientationChanged' and 'updated' are sent
    where it is another one than before.

    Parameters
    ----------

    orientation : QQuickGradient.Orientation
      Passed on as its number.
    """
    #  void QQuickGradient::setOrientation(Orientation orientation)
    self.uglySide.call(
        'ritual_cute_quick_gradient_set_orientation', orientation.value)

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

  def _guardStops(self, name: str, value: Any) -> None:
    """
    What is done before Qt's 'append' or 'replace' puts a stop into the list;
    see 'QQmlListProperty._cuteListOf'. Qt reads the position of every stop
    without looking whether it is there: None is refused, and a stop that
    goes is taken out of the list as it goes, where it goes with another
    gradient than this one. Both ended the program.

    Raises
    ------

    TypeException
      'value' is None, and 'name' is 'append' or 'replace'.
    """
    if name not in ('append', 'replace'):
      return
    if value is None:
      from . import QQuickGradientStop
      raise TypeException('value', value, QQuickGradientStop)
    self.uglySide.call(
        'ritual_cute_quick_gradient_note_stop',
        self._lentAddressOf(value))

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

  def updated(self) -> None:
    """
    Calls Qt's 'void QQuickGradient::updated()': the signal sent as the
    gradient is to be drawn anew, for a change of a color, of a position or
    of the gradient itself.
    """
    #  void QQuickGradient::updated()
    self.uglySide.call('ritual_cute_quick_gradient_updated')

  def orientationChanged(self) -> None:
    """
    Calls Qt's 'void QQuickGradient::orientationChanged()': the signal sent
    as another orientation is set.
    """
    #  void QQuickGradient::orientationChanged()
    self.uglySide.call(
        'ritual_cute_quick_gradient_orientation_changed')
