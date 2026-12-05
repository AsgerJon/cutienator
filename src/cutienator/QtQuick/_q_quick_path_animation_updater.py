"""
QQuickPathAnimationUpdater binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickitemanimation_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickPathAnimationUpdater to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList
from . import QQuickBulkValueUpdater, QQuickPath, QQuickPathAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickPathAnimationUpdater(QQuickBulkValueUpdater):
  """
  The cute side of Qt's QQuickPathAnimationUpdater: a plain Python object
  standing in front of one C++ QQuickPathAnimationUpdater.

  It is built on the cute 'QQuickBulkValueUpdater', as Qt's
  QQuickPathAnimationUpdater is built on Qt's QQuickBulkValueUpdater, and has
  everything that class has.

  C++ hands a QQuickPathAnimationUpdater around as a copy, so every C++
  QQuickPathAnimationUpdater behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQuickPathAnimationUpdater that has a ritual and
  that Python can call so far, 1 name in all: 'setValue'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQuickPathAnimationUpdater that Python can read are attributes, 17 in all:
  'path', 'painterPath', 'prevBez', 'pathLength', 'attributePoints',
  'target', 'reverse', 'fromIsSourced', 'fromIsDefined', 'toIsDefined',
  'toX', 'toY', 'currentV', 'orientation', 'anchorPoint', 'entryInterval',
  'exitInterval'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickPathAnimationUpdater::~QQuickPathAnimationUpdater()': the
    destructor: Python removes its C++ QQuickPathAnimationUpdater by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQuickPathAnimationUpdater is created at the first use, not by
    'QQuickPathAnimationUpdater(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickPathAnimationUpdater back gives a copy the
    ritual made for Python, in a new cute QQuickPathAnimationUpdater.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPathAnimationUpdater'

  #  A C++ QQuickPathAnimationUpdater Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickPathAnimationUpdater'

  #  Qt's '~QQuickPathAnimationUpdater()'. Naming it makes this a value
  #  class: Python owns every C++ QQuickPathAnimationUpdater behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QQuickPathAnimationUpdaterD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickPathAnimationUpdater, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  path = Field()
  painterPath = Field()
  prevBez = Field()
  pathLength = Field()
  attributePoints = Field()
  target = Field()
  reverse = Field()
  fromIsSourced = Field()
  fromIsDefined = Field()
  toIsDefined = Field()
  toX = Field()
  toY = Field()
  currentV = Field()
  orientation = Field()
  anchorPoint = Field()
  entryInterval = Field()
  exitInterval = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @path.GET
  def _getPath(self) -> Optional[QQuickPath]:
    """
    Reads Qt's data member 'QQuickPath * QQuickPathAnimationUpdater::path'.
    """
    #  reads the data member QQuickPath * QQuickPathAnimationUpdater::path
    address = self.uglySide.call(
        'ritual_get_26QQuickPathAnimationUpdater4path',
    )
    return QQuickPath._cuteAt(address)

  @painterPath.GET
  def _getPainterPath(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath
    QQuickPathAnimationUpdater::painterPath' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickPathAnimationUpdater. It keeps this object alive while it is held.
    """
    #  reads the data member QPainterPath
    #      QQuickPathAnimationUpdater::painterPath
    address = self.uglySide.call(
        'ritual_get_26QQuickPathAnimationUpdater11painterPath',
    )
    from ..QtGui import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @prevBez.GET
  def _getPrevBez(self) -> QQuickCachedBezier:
    """
    Reads Qt's data member 'QQuickCachedBezier
    QQuickPathAnimationUpdater::prevBez' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickPathAnimationUpdater. It keeps this object alive while it is held.
    """
    #  reads the data member QQuickCachedBezier
    #      QQuickPathAnimationUpdater::prevBez
    address = self.uglySide.call(
        'ritual_get_26QQuickPathAnimationUpdater7prevBez',
    )
    from . import QQuickCachedBezier
    return QQuickCachedBezier._cuteInside(address, self)

  @pathLength.GET
  def _getPathLength(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathAnimationUpdater::pathLength'.
    """
    #  reads the data member qreal QQuickPathAnimationUpdater::pathLength
    return self.uglySide.call(
        'ritual_get_26QQuickPathAnimationUpdater10pathLength',
    )

  @attributePoints.GET
  def _getAttributePoints(self) -> QList[QQuickPath.AttributePoint]:
    """
    Reads Qt's data member 'QList<QQuickPath::AttributePoint>
    QQuickPathAnimationUpdater::attributePoints' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickPathAnimationUpdater. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickPath::AttributePoint>
    #      QQuickPathAnimationUpdater::attributePoints
    address = self.uglySide.call(
        'ritual_get_26QQuickPathAnimationUpdater15attributePoints',
    )
    return QList[QQuickPath.AttributePoint]._cuteInside(address, self)

  @target.GET
  def _getTarget(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuickPathAnimationUpdater::target'.
    """
    #  reads the data member QQuickItem * QQuickPathAnimationUpdater::target
    address = self.uglySide.call(
        'ritual_get_26QQuickPathAnimationUpdater6target',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @reverse.GET
  def _getReverse(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathAnimationUpdater::reverse'.
    """
    #  reads the data member bool QQuickPathAnimationUpdater::reverse
    return self.uglySide.call(
        'ritual_get_26QQuickPathAnimationUpdater7reverse',
    )

  @fromIsSourced.GET
  def _getFromIsSourced(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathAnimationUpdater::fromIsSourced'.
    """
    #  reads the data member bool QQuickPathAnimationUpdater::fromIsSourced
    return self.uglySide.call(
        'ritual_get_26QQuickPathAnimationUpdater13fromIsSourced',
    )

  @fromIsDefined.GET
  def _getFromIsDefined(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathAnimationUpdater::fromIsDefined'.
    """
    #  reads the data member bool QQuickPathAnimationUpdater::fromIsDefined
    return self.uglySide.call(
        'ritual_get_26QQuickPathAnimationUpdater13fromIsDefined',
    )

  @toIsDefined.GET
  def _getToIsDefined(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathAnimationUpdater::toIsDefined'.
    """
    #  reads the data member bool QQuickPathAnimationUpdater::toIsDefined
    return self.uglySide.call(
        'ritual_get_26QQuickPathAnimationUpdater11toIsDefined',
    )

  @toX.GET
  def _getToX(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathAnimationUpdater::toX'.
    """
    #  reads the data member qreal QQuickPathAnimationUpdater::toX
    return self.uglySide.call('ritual_get_26QQuickPathAnimationUpdater3toX')

  @toY.GET
  def _getToY(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathAnimationUpdater::toY'.
    """
    #  reads the data member qreal QQuickPathAnimationUpdater::toY
    return self.uglySide.call('ritual_get_26QQuickPathAnimationUpdater3toY')

  @currentV.GET
  def _getCurrentV(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathAnimationUpdater::currentV'.
    """
    #  reads the data member qreal QQuickPathAnimationUpdater::currentV
    return self.uglySide.call(
        'ritual_get_26QQuickPathAnimationUpdater8currentV',
    )

  @orientation.GET
  def _getOrientation(self) -> QQuickPathAnimation.Orientation:
    """
    Reads Qt's data member 'QQuickPathAnimation::Orientation
    QQuickPathAnimationUpdater::orientation'.
    """
    #  reads the data member QQuickPathAnimation::Orientation
    #      QQuickPathAnimationUpdater::orientation
    return QQuickPathAnimation.Orientation(self.uglySide.call(
        'ritual_get_26QQuickPathAnimationUpdater11orientation',
    ))

  @anchorPoint.GET
  def _getAnchorPoint(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickPathAnimationUpdater::anchorPoint'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickPathAnimationUpdater. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QQuickPathAnimationUpdater::anchorPoint
    address = self.uglySide.call(
        'ritual_get_26QQuickPathAnimationUpdater11anchorPoint',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @entryInterval.GET
  def _getEntryInterval(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathAnimationUpdater::entryInterval'.
    """
    #  reads the data member qreal QQuickPathAnimationUpdater::entryInterval
    return self.uglySide.call(
        'ritual_get_26QQuickPathAnimationUpdater13entryInterval',
    )

  @exitInterval.GET
  def _getExitInterval(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathAnimationUpdater::exitInterval'.
    """
    #  reads the data member qreal QQuickPathAnimationUpdater::exitInterval
    return self.uglySide.call(
        'ritual_get_26QQuickPathAnimationUpdater12exitInterval',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @path.SET
  def _setPath(self, value: QQuickPath) -> None:
    """
    Writes Qt's data member 'QQuickPath * QQuickPathAnimationUpdater::path'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQuickPath, NoneType)):
      raise TypeException('path', value, QQuickPath, NoneType)
    #  writes the data member QQuickPath * QQuickPathAnimationUpdater::path
    self.uglySide.call(
        'ritual_set_26QQuickPathAnimationUpdater4path',
        self._addressOf(value),
    )

  @painterPath.SET
  def _setPainterPath(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath
    QQuickPathAnimationUpdater::painterPath'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('painterPath', value, QPainterPath)
    #  writes the data member QPainterPath
    #      QQuickPathAnimationUpdater::painterPath
    self.uglySide.call(
        'ritual_set_26QQuickPathAnimationUpdater11painterPath',
        self._valueOf(value),
    )

  @prevBez.SET
  def _setPrevBez(self, value: QQuickCachedBezier) -> None:
    """
    Writes Qt's data member 'QQuickCachedBezier
    QQuickPathAnimationUpdater::prevBez'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickCachedBezier
    if not isinstance(value, QQuickCachedBezier):
      raise TypeException('prevBez', value, QQuickCachedBezier)
    #  writes the data member QQuickCachedBezier
    #      QQuickPathAnimationUpdater::prevBez
    self.uglySide.call(
        'ritual_set_26QQuickPathAnimationUpdater7prevBez',
        self._valueOf(value),
    )

  @pathLength.SET
  def _setPathLength(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPathAnimationUpdater::pathLength'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('pathLength', value, int, float)
    #  writes the data member qreal QQuickPathAnimationUpdater::pathLength
    self.uglySide.call(
        'ritual_set_26QQuickPathAnimationUpdater10pathLength', value,
    )

  @attributePoints.SET
  def _setAttributePoints(
      self,
      value: QList[QQuickPath.AttributePoint],
  ) -> None:
    """
    Writes Qt's data member 'QList<QQuickPath::AttributePoint>
    QQuickPathAnimationUpdater::attributePoints'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickPath.AttributePoint](value)
    if not isinstance(value, QList[QQuickPath.AttributePoint]):
      raise TypeException(
          'attributePoints', value, QList[QQuickPath.AttributePoint])
    #  writes the data member QList<QQuickPath::AttributePoint>
    #      QQuickPathAnimationUpdater::attributePoints
    self.uglySide.call(
        'ritual_set_26QQuickPathAnimationUpdater15attributePoints',
        self._valueOf(value),
    )

  @target.SET
  def _setTarget(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickPathAnimationUpdater::target'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('target', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuickPathAnimationUpdater::target
    self.uglySide.call(
        'ritual_set_26QQuickPathAnimationUpdater6target',
        self._addressOf(value),
    )

  @reverse.SET
  def _setReverse(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathAnimationUpdater::reverse'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('reverse', value, bool)
    #  writes the data member bool QQuickPathAnimationUpdater::reverse
    self.uglySide.call(
        'ritual_set_26QQuickPathAnimationUpdater7reverse', value,
    )

  @fromIsSourced.SET
  def _setFromIsSourced(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathAnimationUpdater::fromIsSourced'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('fromIsSourced', value, bool)
    #  writes the data member bool QQuickPathAnimationUpdater::fromIsSourced
    self.uglySide.call(
        'ritual_set_26QQuickPathAnimationUpdater13fromIsSourced', value,
    )

  @fromIsDefined.SET
  def _setFromIsDefined(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathAnimationUpdater::fromIsDefined'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('fromIsDefined', value, bool)
    #  writes the data member bool QQuickPathAnimationUpdater::fromIsDefined
    self.uglySide.call(
        'ritual_set_26QQuickPathAnimationUpdater13fromIsDefined', value,
    )

  @toIsDefined.SET
  def _setToIsDefined(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathAnimationUpdater::toIsDefined'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('toIsDefined', value, bool)
    #  writes the data member bool QQuickPathAnimationUpdater::toIsDefined
    self.uglySide.call(
        'ritual_set_26QQuickPathAnimationUpdater11toIsDefined', value,
    )

  @toX.SET
  def _setToX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPathAnimationUpdater::toX'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('toX', value, int, float)
    #  writes the data member qreal QQuickPathAnimationUpdater::toX
    self.uglySide.call('ritual_set_26QQuickPathAnimationUpdater3toX', value)

  @toY.SET
  def _setToY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPathAnimationUpdater::toY'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('toY', value, int, float)
    #  writes the data member qreal QQuickPathAnimationUpdater::toY
    self.uglySide.call('ritual_set_26QQuickPathAnimationUpdater3toY', value)

  @currentV.SET
  def _setCurrentV(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPathAnimationUpdater::currentV'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('currentV', value, int, float)
    #  writes the data member qreal QQuickPathAnimationUpdater::currentV
    self.uglySide.call(
        'ritual_set_26QQuickPathAnimationUpdater8currentV', value,
    )

  @orientation.SET
  def _setOrientation(self, value: QQuickPathAnimation.Orientation) -> None:
    """
    Writes Qt's data member 'QQuickPathAnimation::Orientation
    QQuickPathAnimationUpdater::orientation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickPathAnimation.Orientation):
      raise TypeException(
          'orientation', value, QQuickPathAnimation.Orientation)
    #  writes the data member QQuickPathAnimation::Orientation
    #      QQuickPathAnimationUpdater::orientation
    self.uglySide.call(
        'ritual_set_26QQuickPathAnimationUpdater11orientation', value.value,
    )

  @anchorPoint.SET
  def _setAnchorPoint(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QQuickPathAnimationUpdater::anchorPoint'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('anchorPoint', value, QPointF)
    #  writes the data member QPointF QQuickPathAnimationUpdater::anchorPoint
    self.uglySide.call(
        'ritual_set_26QQuickPathAnimationUpdater11anchorPoint',
        self._valueOf(value, 'QPointF'),
    )

  @entryInterval.SET
  def _setEntryInterval(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickPathAnimationUpdater::entryInterval'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('entryInterval', value, int, float)
    #  writes the data member qreal QQuickPathAnimationUpdater::entryInterval
    self.uglySide.call(
        'ritual_set_26QQuickPathAnimationUpdater13entryInterval', value,
    )

  @exitInterval.SET
  def _setExitInterval(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPathAnimationUpdater::exitInterval'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('exitInterval', value, int, float)
    #  writes the data member qreal QQuickPathAnimationUpdater::exitInterval
    self.uglySide.call(
        'ritual_set_26QQuickPathAnimationUpdater12exitInterval', value,
    )

  @overload(float)
  def setValue(self, v: float) -> None:
    """
    Calls Qt's 'void QQuickPathAnimationUpdater::setValue(qreal v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathanimationupdater.html#setValue

    Parameters
    ----------

    v : float
      Passed on as it is.
    """
    #  void QQuickPathAnimationUpdater::setValue(qreal v)
    ritual = 'ritual_ZN26QQuickPathAnimationUpdater8setValueEd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN26QQuickPathAnimationUpdater8setValueEd'
    self.uglySide.call(ritual, v)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickPathAnimationUpdater:
    """
    Gives a new QQuickPathAnimationUpdater made by Qt's copy constructor: a
    C++ QQuickPathAnimationUpdater of its own, which Python owns, holding
    what this one holds.
    """
    return QQuickPathAnimationUpdater(self)

  def __deepcopy__(self, memo: dict) -> QQuickPathAnimationUpdater:
    """As '__copy__': C++ copies a QQuickPathAnimationUpdater whole."""
    return QQuickPathAnimationUpdater(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickPathAnimationUpdater::QQuickPathAnimationUpdater()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathanimationupdater.html
    """
    #  QQuickPathAnimationUpdater::QQuickPathAnimationUpdater()
    self._noteCreation(QQuickPathAnimationUpdater, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN26QQuickPathAnimationUpdaterC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickPathAnimationUpdater) -> None:
    """
    Notes what was given, for Qt's
    'QQuickPathAnimationUpdater::QQuickPathAnimationUpdater(const
    QQuickPathAnimationUpdater &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathanimationupdater.html

    Parameters
    ----------

    other : QQuickPathAnimationUpdater
      Passed on as a value: Qt reads the C++ QQuickPathAnimationUpdater,
      which stays Python's own.
    """
    #  QQuickPathAnimationUpdater::QQuickPathAnimationUpdater(const
    #      QQuickPathAnimationUpdater &other)
    self._noteCreation(QQuickPathAnimationUpdater, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN26QQuickPathAnimationUpdaterC1ERKS_',
        self._valueOf(other),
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
