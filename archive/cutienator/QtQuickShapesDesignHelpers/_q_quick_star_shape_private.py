"""
QQuickStarShapePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickShapesDesignHelpers/6.12.0/QtQuickShapesDesignHelpers/private/qquickstarshape_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickStarShapePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickStarShape

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickStarShapePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickStarShapePrivate: a plain Python object
  standing in front of one C++ QQuickStarShapePrivate.

  What exists
  -----------

  Every function of Qt's QQuickStarShapePrivate that has a ritual and that
  Python can call so far, 5 names in all: 'q_func', 'updatePath',
  'updatePoints', 'constructPolygonPath', 'constructRoundedPolygonPath'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickStarShapePrivate that Python can read are attributes, 4 in all:
  'cornerRadius', 'pointCount', 'ratio', 'path'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickStarShape *QQuickStarShapePrivate::q_func() const':
    takes in Python what 'QQuickStarShape *QQuickStarShapePrivate::q_func()'
    takes.
  - Qt's 'QQuickStarShapePrivate::~QQuickStarShapePrivate()': the destructor:
    Python never removes a C++ QQuickStarShapePrivate.

  What to expect
  --------------

  - The C++ QQuickStarShapePrivate is created at the first use, not by
    'QQuickStarShapePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickStarShapePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickStarShapePrivate'

  #  A C++ QQuickStarShapePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickStarShapePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickStarShapePrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  cornerRadius = Field()
  pointCount = Field()
  ratio = Field()
  path = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cornerRadius.GET
  def _getCornerRadius(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickStarShapePrivate::cornerRadius'.
    """
    #  reads the data member qreal QQuickStarShapePrivate::cornerRadius
    return self.uglySide.call(
        'ritual_get_22QQuickStarShapePrivate12cornerRadius',
    )

  @pointCount.GET
  def _getPointCount(self) -> int:
    """
    Reads Qt's data member 'int QQuickStarShapePrivate::pointCount'.
    """
    #  reads the data member int QQuickStarShapePrivate::pointCount
    return self.uglySide.call(
        'ritual_get_22QQuickStarShapePrivate10pointCount',
    )

  @ratio.GET
  def _getRatio(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickStarShapePrivate::ratio'.
    """
    #  reads the data member qreal QQuickStarShapePrivate::ratio
    return self.uglySide.call('ritual_get_22QQuickStarShapePrivate5ratio')

  @path.GET
  def _getPath(self) -> Optional[QQuickShapePath]:
    """
    Reads Qt's data member 'QQuickShapePath * QQuickStarShapePrivate::path'.
    """
    #  reads the data member QQuickShapePath * QQuickStarShapePrivate::path
    address = self.uglySide.call('ritual_get_22QQuickStarShapePrivate4path')
    from ..QtQuickShapes import QQuickShapePath
    return QQuickShapePath._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cornerRadius.SET
  def _setCornerRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickStarShapePrivate::cornerRadius'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('cornerRadius', value, int, float)
    #  writes the data member qreal QQuickStarShapePrivate::cornerRadius
    self.uglySide.call(
        'ritual_set_22QQuickStarShapePrivate12cornerRadius', value,
    )

  @pointCount.SET
  def _setPointCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickStarShapePrivate::pointCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pointCount', value, int)
    #  writes the data member int QQuickStarShapePrivate::pointCount
    self.uglySide.call(
        'ritual_set_22QQuickStarShapePrivate10pointCount', value,
    )

  @ratio.SET
  def _setRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickStarShapePrivate::ratio'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('ratio', value, int, float)
    #  writes the data member qreal QQuickStarShapePrivate::ratio
    self.uglySide.call('ritual_set_22QQuickStarShapePrivate5ratio', value)

  @path.SET
  def _setPath(self, value: QQuickShapePath) -> None:
    """
    Writes Qt's data member 'QQuickShapePath * QQuickStarShapePrivate::path'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuickShapes import QQuickShapePath
    if not isinstance(value, (QQuickShapePath, NoneType)):
      raise TypeException('path', value, QQuickShapePath, NoneType)
    #  writes the data member QQuickShapePath * QQuickStarShapePrivate::path
    self.uglySide.call(
        'ritual_set_22QQuickStarShapePrivate4path', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickStarShapePrivate::QQuickStarShapePrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstarshapeprivate.html#QQuickStarShapePrivate
    """
    #  QQuickStarShapePrivate::QQuickStarShapePrivate()
    self._noteCreation(QQuickStarShapePrivate, lambda: Rituals.callFrom(
        'QtQuickShapesDesignHelpers',
        'ritual_ZN22QQuickStarShapePrivateC1Ev',
    ))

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

  def q_func(self) -> Optional[QQuickStarShape]:
    """
    Calls Qt's 'QQuickStarShape *QQuickStarShapePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstarshapeprivate.html#q_func

    Returns
    -------

    Optional[QQuickStarShape]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickStarShape *QQuickStarShapePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QQuickStarShapePrivate6q_funcEv',
    )
    from . import QQuickStarShape
    return QQuickStarShape._cuteAt(address)

  def updatePath(self) -> None:
    """
    Calls Qt's 'void QQuickStarShapePrivate::updatePath()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstarshapeprivate.html#updatePath
    """
    #  void QQuickStarShapePrivate::updatePath()
    self.uglySide.call('ritual_ZN22QQuickStarShapePrivate10updatePathEv')

  def updatePoints(self) -> None:
    """
    Calls Qt's 'void QQuickStarShapePrivate::updatePoints()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstarshapeprivate.html#updatePoints
    """
    #  void QQuickStarShapePrivate::updatePoints()
    self.uglySide.call('ritual_ZN22QQuickStarShapePrivate12updatePointsEv')

  def constructPolygonPath(self) -> None:
    """
    Calls Qt's 'void QQuickStarShapePrivate::constructPolygonPath()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstarshapeprivate.html#constructPolygonPath
    """
    #  void QQuickStarShapePrivate::constructPolygonPath()
    self.uglySide.call(
        'ritual_ZN22QQuickStarShapePrivate20constructPolygonPathEv',
    )

  def constructRoundedPolygonPath(self) -> None:
    """
    Calls Qt's 'void QQuickStarShapePrivate::constructRoundedPolygonPath()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstarshapeprivate.html
    """
    #  void QQuickStarShapePrivate::constructRoundedPolygonPath()
    self.uglySide.call(
        'ritual_ZN22QQuickStarShapePrivate27constructRoundedPolygonPathEv',
    )
