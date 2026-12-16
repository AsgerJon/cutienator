"""
QQuickGradientStop binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QQuickGradientStop in
#  'QtQuick/private/qquickrectangle_p.h', a header ClassGenerator writes no
#  class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtGui import QColor
else:
  #  The cute class the signatures below name, brought in by the program
  #  that uses it; see 'WAIT'.
  QColor = WAIT['QColor']


class QQuickGradientStop(QObject):
  """
  The cute side of Qt's QQuickGradientStop: one color of a gradient and where
  it is, what QML calls a 'GradientStop'. 'QQuickGradient.stops()' gives
  them:

    for stop in series.gradient().stops():
      stop.setColor(stop.color().darker())

  It is built on the cute 'QObject', as Qt's QQuickGradientStop is built on
  Qt's QObject, and has everything that class has.

  An eldritch class: a program cannot make one by its name. QML makes them,
  and Qt hands them out.

  What exists
  -----------

  Every function Qt's QQuickGradientStop offers a program, 4 in all:
  'position', 'setPosition', 'color' and 'setColor'.

  What to expect
  --------------

  - A change of a stop is drawn where the gradient is its 'parent()', as it
    is for a stop written inside the gradient in QML.
  - Qt removes it together with its gradient. Every call on the cute object,
    and every use of it as an argument, then raises 'RuntimeError', and
    nothing reaches C++. A program does not remove it: 'deleteLater' raises
    'RuntimeError'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickGradientStop'

  #  A program may use a QQuickGradientStop and may not make one by its name:
  #  QML makes them. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Qt goes on using the C++ object and removes it itself: 'deleteLater'
  #  is refused. See 'CuteMixin.__removed_with__'.
  __removed_with__ = 'its gradient'
  #  Its gradient lets go of it as it goes, so 'setParent' is taken.
  __takes_other_parent__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def position(self) -> float:
    """
    Calls Qt's 'qreal QQuickGradientStop::position() const': where the color
    is, from 0 at the beginning of the gradient to 1 at its end.
    """
    #  qreal QQuickGradientStop::position() const
    return self.uglySide.call('ritual_cute_quick_gradient_stop_position')

  def color(self) -> QColor:
    """
    Calls Qt's 'QColor QQuickGradientStop::color() const'.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QQuickGradientStop::color() const
    address = self.uglySide.call('ritual_cute_quick_gradient_stop_color')
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(float)
  def setPosition(self, position: float) -> None:
    """
    Calls Qt's 'void QQuickGradientStop::setPosition(qreal position)'. The
    gradient it belongs to sends 'updated'.

    Parameters
    ----------

    position : float
      From 0 at the beginning of the gradient to 1 at its end.
    """
    #  void QQuickGradientStop::setPosition(qreal position)
    self.uglySide.call(
        'ritual_cute_quick_gradient_stop_set_position', position)

  @overload(QColor)
  def setColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QQuickGradientStop::setColor(const QColor &color)'. The
    gradient it belongs to sends 'updated'.

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays
      Python's own.
    """
    #  void QQuickGradientStop::setColor(const QColor &color)
    self.uglySide.call(
        'ritual_cute_quick_gradient_stop_set_color', self._valueOf(color))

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
