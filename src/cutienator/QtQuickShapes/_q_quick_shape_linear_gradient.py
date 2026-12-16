"""
QQuickShapeLinearGradient binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QQuickShapeLinearGradient in
#  'QtQuickShapes/private/qquickshape_p.h', a header ClassGenerator writes no
#  class file for.
from __future__ import annotations

from worktoy.dispatch import overload

from . import QQuickShapeGradient


class QQuickShapeLinearGradient(QQuickShapeGradient):
  """
  The cute side of Qt's QQuickShapeLinearGradient: a gradient whose colors go
  along a line, what QML calls a 'LinearGradient'. The line goes from 'x1',
  'y1' to 'x2', 'y2':

    gradient = series.gradient()
    gradient.setY1(0)
    gradient.setY2(graph.height())

  It is built on the cute 'QQuickShapeGradient', as Qt's
  QQuickShapeLinearGradient is built on Qt's QQuickShapeGradient, and has
  everything that class has.

  An eldritch class: a program cannot make one by its name. QML makes them,
  and Qt hands them out, by its public 'QAreaSeries.gradient()' and
  'QAreaSeries.selectedGradient()'. A program gets a new one through QML:

    component = QQmlComponent(engine)
    component.setData(b'''
      import QtQuick
      import QtQuick.Shapes
      LinearGradient {
        y2: 300
        GradientStop { position: 0; color: 'gold' }
        GradientStop { position: 1; color: 'navy' }
      }
    ''', QUrl())
    series.setGradient(component.create())

  What exists
  -----------

  Every function Qt's QQuickShapeLinearGradient offers a program, 8 in all:
  'x1', 'setX1', 'y1', 'setY1', 'x2', 'setX2', 'y2' and 'setY2'; and the 4
  signals 'x1Changed', 'y1Changed', 'x2Changed' and 'y2Changed'.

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
  __qt_class__ = 'QQuickShapeLinearGradient'
  #  The signals Qt declares in QQuickShapeLinearGradient, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('x1Changed', 'y1Changed', 'x2Changed', 'y2Changed')

  #  A program may use a QQuickShapeLinearGradient and may not make one by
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

  def x1(self) -> float:
    """
    Calls Qt's 'qreal QQuickShapeLinearGradient::x1() const': where the
    gradient begins, from the left.
    """
    #  qreal QQuickShapeLinearGradient::x1() const
    return self.uglySide.call('ritual_cute_quick_shape_linear_gradient_x1')

  def y1(self) -> float:
    """
    Calls Qt's 'qreal QQuickShapeLinearGradient::y1() const': where the
    gradient begins, from the top.
    """
    #  qreal QQuickShapeLinearGradient::y1() const
    return self.uglySide.call('ritual_cute_quick_shape_linear_gradient_y1')

  def x2(self) -> float:
    """
    Calls Qt's 'qreal QQuickShapeLinearGradient::x2() const': where the
    gradient ends, from the left.
    """
    #  qreal QQuickShapeLinearGradient::x2() const
    return self.uglySide.call('ritual_cute_quick_shape_linear_gradient_x2')

  def y2(self) -> float:
    """
    Calls Qt's 'qreal QQuickShapeLinearGradient::y2() const': where the
    gradient ends, from the top.
    """
    #  qreal QQuickShapeLinearGradient::y2() const
    return self.uglySide.call('ritual_cute_quick_shape_linear_gradient_y2')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(float)
  def setX1(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickShapeLinearGradient::setX1(qreal v)'. The signals
    'x1Changed' and 'updated' are sent where it is another number than
    before.

    Parameters
    ----------

    value : float
      Where the gradient begins, from the left.
    """
    #  void QQuickShapeLinearGradient::setX1(qreal v)
    self.uglySide.call(
        'ritual_cute_quick_shape_linear_gradient_set_x1', value)

  @overload(float)
  def setY1(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickShapeLinearGradient::setY1(qreal v)'. The signals
    'y1Changed' and 'updated' are sent where it is another number than
    before.

    Parameters
    ----------

    value : float
      Where the gradient begins, from the top.
    """
    #  void QQuickShapeLinearGradient::setY1(qreal v)
    self.uglySide.call(
        'ritual_cute_quick_shape_linear_gradient_set_y1', value)

  @overload(float)
  def setX2(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickShapeLinearGradient::setX2(qreal v)'. The signals
    'x2Changed' and 'updated' are sent where it is another number than
    before.

    Parameters
    ----------

    value : float
      Where the gradient ends, from the left.
    """
    #  void QQuickShapeLinearGradient::setX2(qreal v)
    self.uglySide.call(
        'ritual_cute_quick_shape_linear_gradient_set_x2', value)

  @overload(float)
  def setY2(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickShapeLinearGradient::setY2(qreal v)'. The signals
    'y2Changed' and 'updated' are sent where it is another number than
    before.

    Parameters
    ----------

    value : float
      Where the gradient ends, from the top.
    """
    #  void QQuickShapeLinearGradient::setY2(qreal v)
    self.uglySide.call(
        'ritual_cute_quick_shape_linear_gradient_set_y2', value)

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

  def x1Changed(self) -> None:
    """
    Calls Qt's 'void QQuickShapeLinearGradient::x1Changed()': the signal sent
    as 'setX1' sets another number.
    """
    #  void QQuickShapeLinearGradient::x1Changed()
    self.uglySide.call(
        'ritual_cute_quick_shape_linear_gradient_x1_changed')

  def y1Changed(self) -> None:
    """
    Calls Qt's 'void QQuickShapeLinearGradient::y1Changed()': the signal sent
    as 'setY1' sets another number.
    """
    #  void QQuickShapeLinearGradient::y1Changed()
    self.uglySide.call(
        'ritual_cute_quick_shape_linear_gradient_y1_changed')

  def x2Changed(self) -> None:
    """
    Calls Qt's 'void QQuickShapeLinearGradient::x2Changed()': the signal sent
    as 'setX2' sets another number.
    """
    #  void QQuickShapeLinearGradient::x2Changed()
    self.uglySide.call(
        'ritual_cute_quick_shape_linear_gradient_x2_changed')

  def y2Changed(self) -> None:
    """
    Calls Qt's 'void QQuickShapeLinearGradient::y2Changed()': the signal sent
    as 'setY2' sets another number.
    """
    #  void QQuickShapeLinearGradient::y2Changed()
    self.uglySide.call(
        'ritual_cute_quick_shape_linear_gradient_y2_changed')
