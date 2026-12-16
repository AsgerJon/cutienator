"""
QQuickShapeGradient binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QQuickShapeGradient in
#  'QtQuickShapes/private/qquickshape_p.h', a header ClassGenerator writes no
#  class file for.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteNum
from ..QtQuick import QQuickGradient


class QQuickShapeGradient(QQuickGradient):
  """
  The cute side of Qt's QQuickShapeGradient: a gradient a shape of Qt Quick
  is filled with. A QAreaSeries of QtGraphs fills the area under its line
  with one, which 'QAreaSeries.gradient()' gives:

    gradient = series.gradient()
    gradient.setSpread(gradient.SpreadMode.ReflectSpread)
    gradient.stops()[0].setColor(QColor('tomato'))

  It is built on the cute 'QQuickGradient', as Qt's QQuickShapeGradient is
  built on Qt's QQuickGradient, and has everything that class has, its stops
  first of all.

  An eldritch class: a program cannot make one by its name, and Qt hands them
  out, by its public 'QAreaSeries.gradient()' and
  'QAreaSeries.selectedGradient()'. What they give is always of one of the
  three classes built on this one: QQuickShapeLinearGradient,
  QQuickShapeRadialGradient or QQuickShapeConicalGradient. QML makes those,
  and through it a program gets a new one:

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

  Every function Qt's QQuickShapeGradient offers a program, 2 in all:
  'spread' and 'setSpread'; the signal 'spreadChanged'; and the enumerating
  class 'SpreadMode'.

  What to expect
  --------------

  - A change of a gradient in use is drawn with the next frame.
  - Two series may share one, 'other.setGradient(series.gradient())'. It
    goes with the one it was made in, and the other has none then.
  - Qt removes it together with what it was made in, as the QAreaSeries it
    is written inside of in QML. Every call on the cute object, and every
    use of it as an argument, then raises 'RuntimeError', and nothing
    reaches C++. A program does not remove it: 'deleteLater' raises
    'RuntimeError'. Given another parent by 'setParent' it goes with that.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  #  The enumerating class Qt writes inside QQuickShapeGradient.

  class SpreadMode(CuteNum):
    """
    The enum 'QQuickShapeGradient::SpreadMode' of Qt, with the 3 names Qt
    gives in it.
    """

    PadSpread = Kee[int](0)
    ReflectSpread = Kee[int](1)
    RepeatSpread = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickShapeGradient'
  #  The signals Qt declares in QQuickShapeGradient, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('spreadChanged',)

  #  A program may use a QQuickShapeGradient and may not make one by its
  #  name: QML makes objects of the three classes built on it. So calling the
  #  class raises 'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Qt goes on using the C++ object and removes it itself: 'deleteLater'
  #  is refused. See 'CuteMixin.__removed_with__'.
  __removed_with__ = 'what it was made in, as a QAreaSeries'
  #  What has it lets go of it as it goes, so 'setParent' is taken.
  __takes_other_parent__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def spread(self) -> QQuickShapeGradient.SpreadMode:
    """
    Calls Qt's 'SpreadMode QQuickShapeGradient::spread() const': what is
    drawn before the first color and past the last one.

    Returns
    -------

    QQuickShapeGradient.SpreadMode
      The member standing for the number Qt gave back.
    """
    #  SpreadMode QQuickShapeGradient::spread() const
    number = self.uglySide.call('ritual_cute_quick_shape_gradient_spread')
    return QQuickShapeGradient.SpreadMode(number)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(SpreadMode)
  def setSpread(self, mode: QQuickShapeGradient.SpreadMode) -> None:
    """
    Calls Qt's 'void QQuickShapeGradient::setSpread(SpreadMode mode)'. The
    signals 'spreadChanged' and 'updated' are sent where it is another one
    than before.

    Parameters
    ----------

    mode : QQuickShapeGradient.SpreadMode
      Passed on as its number.
    """
    #  void QQuickShapeGradient::setSpread(SpreadMode mode)
    self.uglySide.call(
        'ritual_cute_quick_shape_gradient_set_spread', mode.value)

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

  def spreadChanged(self) -> None:
    """
    Calls Qt's 'void QQuickShapeGradient::spreadChanged()': the signal sent
    as another one is set.
    """
    #  void QQuickShapeGradient::spreadChanged()
    self.uglySide.call(
        'ritual_cute_quick_shape_gradient_spread_changed')
