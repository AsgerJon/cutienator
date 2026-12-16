"""
QQuickShapeConicalGradient binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QQuickShapeConicalGradient in
#  'QtQuickShapes/private/qquickshape_p.h', a header ClassGenerator writes no
#  class file for.
from __future__ import annotations

from worktoy.dispatch import overload

from . import QQuickShapeGradient


class QQuickShapeConicalGradient(QQuickShapeGradient):
  """
  The cute side of Qt's QQuickShapeConicalGradient: a gradient whose colors
  go around a point, what QML calls a 'ConicalGradient'. The point is
  'centerX', 'centerY':

    gradient = series.gradient()
    gradient.setAngle(gradient.angle() + 90)

  It is built on the cute 'QQuickShapeGradient', as Qt's
  QQuickShapeConicalGradient is built on Qt's QQuickShapeGradient, and has
  everything that class has.

  An eldritch class: a program cannot make one by its name. QML makes them,
  and Qt hands them out, by its public 'QAreaSeries.gradient()' and
  'QAreaSeries.selectedGradient()'. A program gets a new one through QML:

    component = QQmlComponent(engine)
    component.setData(b'''
      import QtQuick
      import QtQuick.Shapes
      ConicalGradient {
        centerX: 200; centerY: 150; angle: 45
        GradientStop { position: 0; color: 'gold' }
        GradientStop { position: 1; color: 'navy' }
      }
    ''', QUrl())
    series.setGradient(component.create())

  What exists
  -----------

  Every function Qt's QQuickShapeConicalGradient offers a program, 6 in all:
  'centerX', 'setCenterX', 'centerY', 'setCenterY', 'angle' and 'setAngle';
  and the 3 signals 'centerXChanged', 'centerYChanged' and 'angleChanged'.

  What to expect
  --------------

  - The numbers are in the units of Qt Quick, counted from the left and from
    the top of the drawing the gradient fills: for a QAreaSeries, the part
    of the graph inside its axes. 'spread' has no effect on a gradient of
    this class.
  - Qt removes it together with what it was made in, as the QAreaSeries it
    is written inside of in QML. Every call on the cute object, and every
    use of it as an argument, then raises 'RuntimeError', and nothing
    reaches C++. A program does not remove it: 'deleteLater' raises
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
  __qt_class__ = 'QQuickShapeConicalGradient'
  #  The signals Qt declares in QQuickShapeConicalGradient, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('centerXChanged', 'centerYChanged', 'angleChanged')

  #  A program may use a QQuickShapeConicalGradient and may not make one by
  #  its name: QML makes them. So calling the class raises 'EldritchError';
  #  see 'MetaCute.isEldritch'.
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

  def centerX(self) -> float:
    """
    Calls Qt's 'qreal QQuickShapeConicalGradient::centerX() const': the
    middle the colors go around, from the left.
    """
    #  qreal QQuickShapeConicalGradient::centerX() const
    return self.uglySide.call(
        'ritual_cute_quick_shape_conical_gradient_center_x')

  def centerY(self) -> float:
    """
    Calls Qt's 'qreal QQuickShapeConicalGradient::centerY() const': the
    middle the colors go around, from the top.
    """
    #  qreal QQuickShapeConicalGradient::centerY() const
    return self.uglySide.call(
        'ritual_cute_quick_shape_conical_gradient_center_y')

  def angle(self) -> float:
    """
    Calls Qt's 'qreal QQuickShapeConicalGradient::angle() const': where the
    first color is, in degrees, counted against the clock from the right.
    """
    #  qreal QQuickShapeConicalGradient::angle() const
    return self.uglySide.call(
        'ritual_cute_quick_shape_conical_gradient_angle')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(float)
  def setCenterX(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickShapeConicalGradient::setCenterX(qreal v)'. The
    signals 'centerXChanged' and 'updated' are sent where it is another
    number than before.

    Parameters
    ----------

    value : float
      The middle the colors go around, from the left.
    """
    #  void QQuickShapeConicalGradient::setCenterX(qreal v)
    self.uglySide.call(
        'ritual_cute_quick_shape_conical_gradient_set_center_x', value)

  @overload(float)
  def setCenterY(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickShapeConicalGradient::setCenterY(qreal v)'. The
    signals 'centerYChanged' and 'updated' are sent where it is another
    number than before.

    Parameters
    ----------

    value : float
      The middle the colors go around, from the top.
    """
    #  void QQuickShapeConicalGradient::setCenterY(qreal v)
    self.uglySide.call(
        'ritual_cute_quick_shape_conical_gradient_set_center_y', value)

  @overload(float)
  def setAngle(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickShapeConicalGradient::setAngle(qreal v)'. The
    signals 'angleChanged' and 'updated' are sent where it is another number
    than before.

    Parameters
    ----------

    value : float
      Where the first color is, in degrees, counted against the clock from
      the right.
    """
    #  void QQuickShapeConicalGradient::setAngle(qreal v)
    self.uglySide.call(
        'ritual_cute_quick_shape_conical_gradient_set_angle', value)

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

  def centerXChanged(self) -> None:
    """
    Calls Qt's 'void QQuickShapeConicalGradient::centerXChanged()': the
    signal sent as 'setCenterX' sets another number.
    """
    #  void QQuickShapeConicalGradient::centerXChanged()
    self.uglySide.call(
        'ritual_cute_quick_shape_conical_gradient_center_x_changed')

  def centerYChanged(self) -> None:
    """
    Calls Qt's 'void QQuickShapeConicalGradient::centerYChanged()': the
    signal sent as 'setCenterY' sets another number.
    """
    #  void QQuickShapeConicalGradient::centerYChanged()
    self.uglySide.call(
        'ritual_cute_quick_shape_conical_gradient_center_y_changed')

  def angleChanged(self) -> None:
    """
    Calls Qt's 'void QQuickShapeConicalGradient::angleChanged()': the signal
    sent as 'setAngle' sets another number.
    """
    #  void QQuickShapeConicalGradient::angleChanged()
    self.uglySide.call(
        'ritual_cute_quick_shape_conical_gradient_angle_changed')
