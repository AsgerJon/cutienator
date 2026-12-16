"""
QQuickShapeRadialGradient binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QQuickShapeRadialGradient in
#  'QtQuickShapes/private/qquickshape_p.h', a header ClassGenerator writes no
#  class file for.
from __future__ import annotations

from worktoy.dispatch import overload

from . import QQuickShapeGradient


class QQuickShapeRadialGradient(QQuickShapeGradient):
  """
  The cute side of Qt's QQuickShapeRadialGradient: a gradient whose colors go
  from one circle out to another, what QML calls a 'RadialGradient'. The
  first color is at the inner circle, around 'focalX', 'focalY', and the last
  at the outer one, around 'centerX', 'centerY':

    gradient = series.gradient()
    gradient.setCenterRadius(graph.width() / 2)

  It is built on the cute 'QQuickShapeGradient', as Qt's
  QQuickShapeRadialGradient is built on Qt's QQuickShapeGradient, and has
  everything that class has.

  An eldritch class: a program cannot make one by its name. QML makes them,
  and Qt hands them out, by its public 'QAreaSeries.gradient()' and
  'QAreaSeries.selectedGradient()'. A program gets a new one through QML:

    component = QQmlComponent(engine)
    component.setData(b'''
      import QtQuick
      import QtQuick.Shapes
      RadialGradient {
        centerX: 200; centerY: 150; centerRadius: 200
        focalX: centerX; focalY: centerY
        GradientStop { position: 0; color: 'gold' }
        GradientStop { position: 1; color: 'navy' }
      }
    ''', QUrl())
    series.setGradient(component.create())

  What exists
  -----------

  Every function Qt's QQuickShapeRadialGradient offers a program, 12 in all:
  'centerX', 'setCenterX', 'centerY', 'setCenterY', 'centerRadius',
  'setCenterRadius', 'focalX', 'setFocalX', 'focalY', 'setFocalY',
  'focalRadius' and 'setFocalRadius'; and the 6 signals 'centerXChanged',
  'centerYChanged', 'centerRadiusChanged', 'focalXChanged', 'focalYChanged'
  and 'focalRadiusChanged'.

  What to expect
  --------------

  - The numbers are in the units of Qt Quick, counted from the left and from
    the top of the drawing the gradient fills: for a QAreaSeries, the part
    of the graph inside its axes.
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
  __qt_class__ = 'QQuickShapeRadialGradient'
  #  The signals Qt declares in QQuickShapeRadialGradient, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'centerXChanged', 'centerYChanged', 'centerRadiusChanged',
      'focalXChanged', 'focalYChanged', 'focalRadiusChanged',
  )

  #  A program may use a QQuickShapeRadialGradient and may not make one by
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
    Calls Qt's 'qreal QQuickShapeRadialGradient::centerX() const': the middle
    of the outer circle, from the left.
    """
    #  qreal QQuickShapeRadialGradient::centerX() const
    return self.uglySide.call(
        'ritual_cute_quick_shape_radial_gradient_center_x')

  def centerY(self) -> float:
    """
    Calls Qt's 'qreal QQuickShapeRadialGradient::centerY() const': the middle
    of the outer circle, from the top.
    """
    #  qreal QQuickShapeRadialGradient::centerY() const
    return self.uglySide.call(
        'ritual_cute_quick_shape_radial_gradient_center_y')

  def centerRadius(self) -> float:
    """
    Calls Qt's 'qreal QQuickShapeRadialGradient::centerRadius() const': how
    far the outer circle reaches, where the last color is.
    """
    #  qreal QQuickShapeRadialGradient::centerRadius() const
    return self.uglySide.call(
        'ritual_cute_quick_shape_radial_gradient_center_radius')

  def focalX(self) -> float:
    """
    Calls Qt's 'qreal QQuickShapeRadialGradient::focalX() const': the middle
    of the inner circle, from the left.
    """
    #  qreal QQuickShapeRadialGradient::focalX() const
    return self.uglySide.call(
        'ritual_cute_quick_shape_radial_gradient_focal_x')

  def focalY(self) -> float:
    """
    Calls Qt's 'qreal QQuickShapeRadialGradient::focalY() const': the middle
    of the inner circle, from the top.
    """
    #  qreal QQuickShapeRadialGradient::focalY() const
    return self.uglySide.call(
        'ritual_cute_quick_shape_radial_gradient_focal_y')

  def focalRadius(self) -> float:
    """
    Calls Qt's 'qreal QQuickShapeRadialGradient::focalRadius() const': how
    far the inner circle reaches, where the first color is; 0 for a point.
    """
    #  qreal QQuickShapeRadialGradient::focalRadius() const
    return self.uglySide.call(
        'ritual_cute_quick_shape_radial_gradient_focal_radius')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(float)
  def setCenterX(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickShapeRadialGradient::setCenterX(qreal v)'. The
    signals 'centerXChanged' and 'updated' are sent where it is another
    number than before.

    Parameters
    ----------

    value : float
      The middle of the outer circle, from the left.
    """
    #  void QQuickShapeRadialGradient::setCenterX(qreal v)
    self.uglySide.call(
        'ritual_cute_quick_shape_radial_gradient_set_center_x', value)

  @overload(float)
  def setCenterY(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickShapeRadialGradient::setCenterY(qreal v)'. The
    signals 'centerYChanged' and 'updated' are sent where it is another
    number than before.

    Parameters
    ----------

    value : float
      The middle of the outer circle, from the top.
    """
    #  void QQuickShapeRadialGradient::setCenterY(qreal v)
    self.uglySide.call(
        'ritual_cute_quick_shape_radial_gradient_set_center_y', value)

  @overload(float)
  def setCenterRadius(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickShapeRadialGradient::setCenterRadius(qreal v)'.
    The signals 'centerRadiusChanged' and 'updated' are sent where it is
    another number than before.

    Parameters
    ----------

    value : float
      How far the outer circle reaches, where the last color is.
    """
    #  void QQuickShapeRadialGradient::setCenterRadius(qreal v)
    self.uglySide.call(
        'ritual_cute_quick_shape_radial_gradient_set_center_radius', value)

  @overload(float)
  def setFocalX(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickShapeRadialGradient::setFocalX(qreal v)'. The
    signals 'focalXChanged' and 'updated' are sent where it is another number
    than before.

    Parameters
    ----------

    value : float
      The middle of the inner circle, from the left.
    """
    #  void QQuickShapeRadialGradient::setFocalX(qreal v)
    self.uglySide.call(
        'ritual_cute_quick_shape_radial_gradient_set_focal_x', value)

  @overload(float)
  def setFocalY(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickShapeRadialGradient::setFocalY(qreal v)'. The
    signals 'focalYChanged' and 'updated' are sent where it is another number
    than before.

    Parameters
    ----------

    value : float
      The middle of the inner circle, from the top.
    """
    #  void QQuickShapeRadialGradient::setFocalY(qreal v)
    self.uglySide.call(
        'ritual_cute_quick_shape_radial_gradient_set_focal_y', value)

  @overload(float)
  def setFocalRadius(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickShapeRadialGradient::setFocalRadius(qreal v)'. The
    signals 'focalRadiusChanged' and 'updated' are sent where it is another
    number than before.

    Parameters
    ----------

    value : float
      How far the inner circle reaches, where the first color is; 0 for a
      point.
    """
    #  void QQuickShapeRadialGradient::setFocalRadius(qreal v)
    self.uglySide.call(
        'ritual_cute_quick_shape_radial_gradient_set_focal_radius', value)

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
    Calls Qt's 'void QQuickShapeRadialGradient::centerXChanged()': the signal
    sent as 'setCenterX' sets another number.
    """
    #  void QQuickShapeRadialGradient::centerXChanged()
    self.uglySide.call(
        'ritual_cute_quick_shape_radial_gradient_center_x_changed')

  def centerYChanged(self) -> None:
    """
    Calls Qt's 'void QQuickShapeRadialGradient::centerYChanged()': the signal
    sent as 'setCenterY' sets another number.
    """
    #  void QQuickShapeRadialGradient::centerYChanged()
    self.uglySide.call(
        'ritual_cute_quick_shape_radial_gradient_center_y_changed')

  def centerRadiusChanged(self) -> None:
    """
    Calls Qt's 'void QQuickShapeRadialGradient::centerRadiusChanged()': the
    signal sent as 'setCenterRadius' sets another number.
    """
    #  void QQuickShapeRadialGradient::centerRadiusChanged()
    self.uglySide.call(
        'ritual_cute_quick_shape_radial_gradient_center_radius_changed')

  def focalXChanged(self) -> None:
    """
    Calls Qt's 'void QQuickShapeRadialGradient::focalXChanged()': the signal
    sent as 'setFocalX' sets another number.
    """
    #  void QQuickShapeRadialGradient::focalXChanged()
    self.uglySide.call(
        'ritual_cute_quick_shape_radial_gradient_focal_x_changed')

  def focalYChanged(self) -> None:
    """
    Calls Qt's 'void QQuickShapeRadialGradient::focalYChanged()': the signal
    sent as 'setFocalY' sets another number.
    """
    #  void QQuickShapeRadialGradient::focalYChanged()
    self.uglySide.call(
        'ritual_cute_quick_shape_radial_gradient_focal_y_changed')

  def focalRadiusChanged(self) -> None:
    """
    Calls Qt's 'void QQuickShapeRadialGradient::focalRadiusChanged()': the
    signal sent as 'setFocalRadius' sets another number.
    """
    #  void QQuickShapeRadialGradient::focalRadiusChanged()
    self.uglySide.call(
        'ritual_cute_quick_shape_radial_gradient_focal_radius_changed')
