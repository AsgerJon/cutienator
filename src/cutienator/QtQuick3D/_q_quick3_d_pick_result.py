"""
QQuick3DPickResult binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dpickresult_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuick3DPickResult to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QQuick3DPickResultEnums

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QVector2D, QVector3D
  from ..QtQuick import QQuickItem
  from . import QQuick3DModel
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuick3DModel = WAIT['QQuick3DModel']
  QQuickItem = WAIT['QQuickItem']
  QVector2D = WAIT['QVector2D']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DPickResult(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuick3DPickResult: a plain Python object standing in
  front of one C++ QQuick3DPickResult.

  C++ hands a QQuick3DPickResult around as a copy, so every C++
  QQuick3DPickResult behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuick3DPickResult that has a ritual and that Python
  can call so far, 10 names in all: 'objectHit', 'distance', 'uvPosition',
  'scenePosition', 'position', 'normal', 'sceneNormal', 'instanceIndex',
  'itemHit', 'hitType'. It can be made from Python, in 4 ways; see
  '__init__'. The data members of Qt's QQuick3DPickResult that Python can
  read are attributes, 10 in all: 'm_objectHit', 'm_distance',
  'm_uvPosition', 'm_scenePosition', 'm_position', 'm_normal',
  'm_sceneNormal', 'm_instanceIndex', 'm_itemHit', 'm_hitType'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuick3DPickResult::~QQuick3DPickResult()': the destructor: Python
    removes its C++ QQuick3DPickResult by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 18 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DPickResult is created at the first use, not by
    'QQuick3DPickResult(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuick3DPickResult back gives a copy the ritual made
    for Python, in a new cute QQuick3DPickResult.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DPickResult'

  #  Qt's '~QQuick3DPickResult()'. Naming it makes this a value class: Python
  #  owns every C++ QQuick3DPickResult behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QQuick3DPickResultD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DPickResult, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_objectHit = Field()
  m_distance = Field()
  m_uvPosition = Field()
  m_scenePosition = Field()
  m_position = Field()
  m_normal = Field()
  m_sceneNormal = Field()
  m_instanceIndex = Field()
  m_itemHit = Field()
  m_hitType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_objectHit.GET
  def _getM_objectHit(self) -> Optional[QQuick3DModel]:
    """
    Reads Qt's data member 'QQuick3DModel * QQuick3DPickResult::m_objectHit'.
    """
    #  reads the data member QQuick3DModel * QQuick3DPickResult::m_objectHit
    address = self.uglySide.call(
        'ritual_get_18QQuick3DPickResult11m_objectHit',
    )
    from . import QQuick3DModel
    return QQuick3DModel._cuteAt(address)

  @m_distance.GET
  def _getM_distance(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DPickResult::m_distance'.
    """
    #  reads the data member float QQuick3DPickResult::m_distance
    return self.uglySide.call('ritual_get_18QQuick3DPickResult10m_distance')

  @m_uvPosition.GET
  def _getM_uvPosition(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D QQuick3DPickResult::m_uvPosition' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DPickResult. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector2D QQuick3DPickResult::m_uvPosition
    address = self.uglySide.call(
        'ritual_get_18QQuick3DPickResult12m_uvPosition',
    )
    from ..QtGui import QVector2D
    return QVector2D._cuteInside(address, self)

  @m_scenePosition.GET
  def _getM_scenePosition(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuick3DPickResult::m_scenePosition' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DPickResult. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D QQuick3DPickResult::m_scenePosition
    address = self.uglySide.call(
        'ritual_get_18QQuick3DPickResult15m_scenePosition',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_position.GET
  def _getM_position(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuick3DPickResult::m_position' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DPickResult. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D QQuick3DPickResult::m_position
    address = self.uglySide.call(
        'ritual_get_18QQuick3DPickResult10m_position',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_normal.GET
  def _getM_normal(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuick3DPickResult::m_normal' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuick3DPickResult. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D QQuick3DPickResult::m_normal
    address = self.uglySide.call('ritual_get_18QQuick3DPickResult8m_normal')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_sceneNormal.GET
  def _getM_sceneNormal(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuick3DPickResult::m_sceneNormal' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DPickResult. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D QQuick3DPickResult::m_sceneNormal
    address = self.uglySide.call(
        'ritual_get_18QQuick3DPickResult13m_sceneNormal',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_instanceIndex.GET
  def _getM_instanceIndex(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DPickResult::m_instanceIndex'.
    """
    #  reads the data member int QQuick3DPickResult::m_instanceIndex
    return self.uglySide.call(
        'ritual_get_18QQuick3DPickResult15m_instanceIndex',
    )

  @m_itemHit.GET
  def _getM_itemHit(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuick3DPickResult::m_itemHit'.
    """
    #  reads the data member QQuickItem * QQuick3DPickResult::m_itemHit
    address = self.uglySide.call('ritual_get_18QQuick3DPickResult9m_itemHit')
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @m_hitType.GET
  def _getM_hitType(self) -> QQuick3DPickResultEnums.HitType:
    """
    Reads Qt's data member 'QQuick3DPickResultEnums::HitType
    QQuick3DPickResult::m_hitType'.
    """
    #  reads the data member QQuick3DPickResultEnums::HitType
    #      QQuick3DPickResult::m_hitType
    return QQuick3DPickResultEnums.HitType(self.uglySide.call(
        'ritual_get_18QQuick3DPickResult9m_hitType',
    ))

  def objectHit(self) -> Optional[QQuick3DModel]:
    """
    Calls Qt's 'QQuick3DModel *QQuick3DPickResult::objectHit() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dpickresult.html#objectHit

    Returns
    -------

    Optional[QQuick3DModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DModel *QQuick3DPickResult::objectHit() const
    address = self.uglySide.call(
        'ritual_ZNK18QQuick3DPickResult9objectHitEv',
    )
    from . import QQuick3DModel
    return QQuick3DModel._cuteAt(address)

  def distance(self) -> float:
    """
    Calls Qt's 'float QQuick3DPickResult::distance() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dpickresult.html#distance
    """
    #  float QQuick3DPickResult::distance() const
    return self.uglySide.call('ritual_ZNK18QQuick3DPickResult8distanceEv')

  def uvPosition(self) -> QVector2D:
    """
    Calls Qt's 'QVector2D QQuick3DPickResult::uvPosition() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dpickresult.html#uvPosition

    Returns
    -------

    QVector2D
      A new cute QVector2D around the copy Qt gave back. Python owns it.
    """
    #  QVector2D QQuick3DPickResult::uvPosition() const
    address = self.uglySide.call(
        'ritual_ZNK18QQuick3DPickResult10uvPositionEv',
    )
    from ..QtGui import QVector2D
    return QVector2D._cuteOwning(address)

  def scenePosition(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DPickResult::scenePosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dpickresult.html#scenePosition

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DPickResult::scenePosition() const
    address = self.uglySide.call(
        'ritual_ZNK18QQuick3DPickResult13scenePositionEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def position(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DPickResult::position() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dpickresult.html#position

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DPickResult::position() const
    address = self.uglySide.call('ritual_ZNK18QQuick3DPickResult8positionEv')
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def normal(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DPickResult::normal() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dpickresult.html#normal

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DPickResult::normal() const
    address = self.uglySide.call('ritual_ZNK18QQuick3DPickResult6normalEv')
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def sceneNormal(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DPickResult::sceneNormal() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dpickresult.html#sceneNormal

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DPickResult::sceneNormal() const
    address = self.uglySide.call(
        'ritual_ZNK18QQuick3DPickResult11sceneNormalEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def instanceIndex(self) -> int:
    """
    Calls Qt's 'int QQuick3DPickResult::instanceIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dpickresult.html#instanceIndex
    """
    #  int QQuick3DPickResult::instanceIndex() const
    return self.uglySide.call(
        'ritual_ZNK18QQuick3DPickResult13instanceIndexEv',
    )

  def itemHit(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QQuick3DPickResult::itemHit() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dpickresult.html#itemHit

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuick3DPickResult::itemHit() const
    address = self.uglySide.call('ritual_ZNK18QQuick3DPickResult7itemHitEv')
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  def hitType(self) -> QQuick3DPickResultEnums.HitType:
    """
    Calls Qt's 'QQuick3DPickResultEnums::HitType
    QQuick3DPickResult::hitType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dpickresult.html#hitType

    Returns
    -------

    QQuick3DPickResultEnums.HitType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQuick3DPickResultEnums.HitType(number)' gives.
    """
    #  QQuick3DPickResultEnums::HitType QQuick3DPickResult::hitType() const
    return QQuick3DPickResultEnums.HitType(self.uglySide.call(
        'ritual_ZNK18QQuick3DPickResult7hitTypeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_objectHit.SET
  def _setM_objectHit(self, value: QQuick3DModel) -> None:
    """
    Writes Qt's data member 'QQuick3DModel *
    QQuick3DPickResult::m_objectHit'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuick3DModel
    if not isinstance(value, (QQuick3DModel, NoneType)):
      raise TypeException('m_objectHit', value, QQuick3DModel, NoneType)
    #  writes the data member QQuick3DModel * QQuick3DPickResult::m_objectHit
    self.uglySide.call(
        'ritual_set_18QQuick3DPickResult11m_objectHit',
        self._addressOf(value),
    )

  @m_distance.SET
  def _setM_distance(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DPickResult::m_distance'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_distance', value, int, float)
    #  writes the data member float QQuick3DPickResult::m_distance
    self.uglySide.call('ritual_set_18QQuick3DPickResult10m_distance', value)

  @m_uvPosition.SET
  def _setM_uvPosition(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D QQuick3DPickResult::m_uvPosition'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('m_uvPosition', value, QVector2D)
    #  writes the data member QVector2D QQuick3DPickResult::m_uvPosition
    self.uglySide.call(
        'ritual_set_18QQuick3DPickResult12m_uvPosition',
        self._valueOf(value),
    )

  @m_scenePosition.SET
  def _setM_scenePosition(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QQuick3DPickResult::m_scenePosition'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_scenePosition', value, QVector3D)
    #  writes the data member QVector3D QQuick3DPickResult::m_scenePosition
    self.uglySide.call(
        'ritual_set_18QQuick3DPickResult15m_scenePosition',
        self._valueOf(value),
    )

  @m_position.SET
  def _setM_position(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QQuick3DPickResult::m_position'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_position', value, QVector3D)
    #  writes the data member QVector3D QQuick3DPickResult::m_position
    self.uglySide.call(
        'ritual_set_18QQuick3DPickResult10m_position', self._valueOf(value),
    )

  @m_normal.SET
  def _setM_normal(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QQuick3DPickResult::m_normal'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_normal', value, QVector3D)
    #  writes the data member QVector3D QQuick3DPickResult::m_normal
    self.uglySide.call(
        'ritual_set_18QQuick3DPickResult8m_normal', self._valueOf(value),
    )

  @m_sceneNormal.SET
  def _setM_sceneNormal(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QQuick3DPickResult::m_sceneNormal'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_sceneNormal', value, QVector3D)
    #  writes the data member QVector3D QQuick3DPickResult::m_sceneNormal
    self.uglySide.call(
        'ritual_set_18QQuick3DPickResult13m_sceneNormal',
        self._valueOf(value),
    )

  @m_instanceIndex.SET
  def _setM_instanceIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DPickResult::m_instanceIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_instanceIndex', value, int)
    #  writes the data member int QQuick3DPickResult::m_instanceIndex
    self.uglySide.call(
        'ritual_set_18QQuick3DPickResult15m_instanceIndex', value,
    )

  @m_itemHit.SET
  def _setM_itemHit(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem * QQuick3DPickResult::m_itemHit'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('m_itemHit', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuick3DPickResult::m_itemHit
    self.uglySide.call(
        'ritual_set_18QQuick3DPickResult9m_itemHit', self._addressOf(value),
    )

  @m_hitType.SET
  def _setM_hitType(self, value: QQuick3DPickResultEnums.HitType) -> None:
    """
    Writes Qt's data member 'QQuick3DPickResultEnums::HitType
    QQuick3DPickResult::m_hitType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DPickResultEnums.HitType):
      raise TypeException(
          'm_hitType', value, QQuick3DPickResultEnums.HitType)
    #  writes the data member QQuick3DPickResultEnums::HitType
    #      QQuick3DPickResult::m_hitType
    self.uglySide.call(
        'ritual_set_18QQuick3DPickResult9m_hitType', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuick3DPickResult:
    """
    Gives a new QQuick3DPickResult made by Qt's copy constructor: a C++
    QQuick3DPickResult of its own, which Python owns, holding what this one
    holds.
    """
    return QQuick3DPickResult(self)

  def __deepcopy__(self, memo: dict) -> QQuick3DPickResult:
    """As '__copy__': C++ copies a QQuick3DPickResult whole."""
    return QQuick3DPickResult(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DPickResult::QQuick3DPickResult()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dpickresult.html#QQuick3DPickResult
    """
    #  QQuick3DPickResult::QQuick3DPickResult()
    self._noteCreation(QQuick3DPickResult, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN18QQuick3DPickResultC1Ev',
    ))

  @overload(
      QQuick3DModel, float, QVector2D, QVector3D, QVector3D, QVector3D,
      QVector3D, int,
  )
  @overload(
      NoneType, float, QVector2D, QVector3D, QVector3D, QVector3D, QVector3D,
      int,
  )
  @overload(
      QQuick3DModel, float, QVector2D, QVector3D, QVector3D, QVector3D,
      QVector3D, int, QQuickItem,
  )
  @overload(
      QQuick3DModel, float, QVector2D, QVector3D, QVector3D, QVector3D,
      QVector3D, int, NoneType,
  )
  @overload(
      NoneType, float, QVector2D, QVector3D, QVector3D, QVector3D, QVector3D,
      int, QQuickItem,
  )
  @overload(
      NoneType, float, QVector2D, QVector3D, QVector3D, QVector3D, QVector3D,
      int, NoneType,
  )
  def __init__(
      self,
      hitObject: Optional[QQuick3DModel],
      distanceFromCamera: float,
      uvPosition: QVector2D,
      scenePosition: QVector3D,
      position: QVector3D,
      normal: QVector3D,
      sceneNormal: QVector3D,
      instanceIndex: int,
      itemHit: Optional[QQuickItem] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DPickResult::QQuick3DPickResult(QQuick3DModel *hitObject, float
    distanceFromCamera, const QVector2D &uvPosition, const QVector3D
    &scenePosition, const QVector3D &position, const QVector3D &normal, const
    QVector3D &sceneNormal, int instanceIndex, QQuickItem *itemHit)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dpickresult.html#QQuick3DPickResult

    Parameters
    ----------

    hitObject : Optional[QQuick3DModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    distanceFromCamera : float
      Passed on as it is.

    uvPosition : QVector2D
      Passed on as a value: Qt reads the C++ QVector2D, which stays Python's
      own.

    scenePosition : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    normal : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    sceneNormal : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    instanceIndex : int
      Passed on as it is.

    itemHit : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DPickResult::QQuick3DPickResult(QQuick3DModel *hitObject, float
    #      distanceFromCamera, const QVector2D &uvPosition, const QVector3D
    #      &scenePosition, const QVector3D &position, const QVector3D
    #      &normal, const QVector3D &sceneNormal, int instanceIndex,
    #      QQuickItem *itemHit)
    self._noteCreation(QQuick3DPickResult, lambda: Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN18QQuick3DPickResultC1EP13QQuick3DModelfRK9QVector2DRK9QV'
        'ector3DS7_S7_S7_iP10QQuickItem',
        self._addressOf(hitObject), distanceFromCamera,
        self._valueOf(uvPosition), self._valueOf(scenePosition),
        self._valueOf(position), self._valueOf(normal),
        self._valueOf(sceneNormal), instanceIndex, self._addressOf(itemHit),
    ))

  @overload(QQuickItem, float, QVector2D, QVector3D, QVector3D, QVector3D)
  @overload(NoneType, float, QVector2D, QVector3D, QVector3D, QVector3D)
  def __init__(
      self,
      itemHit: Optional[QQuickItem],
      distanceFromCamera: float,
      uvPosition: QVector2D,
      scenePosition: QVector3D,
      position: QVector3D,
      sceneNormal: QVector3D,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DPickResult::QQuick3DPickResult(QQuickItem *itemHit, float
    distanceFromCamera, const QVector2D &uvPosition, const QVector3D
    &scenePosition, const QVector3D &position, const QVector3D
    &sceneNormal)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dpickresult.html#QQuick3DPickResult

    Parameters
    ----------

    itemHit : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    distanceFromCamera : float
      Passed on as it is.

    uvPosition : QVector2D
      Passed on as a value: Qt reads the C++ QVector2D, which stays Python's
      own.

    scenePosition : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    sceneNormal : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  QQuick3DPickResult::QQuick3DPickResult(QQuickItem *itemHit, float
    #      distanceFromCamera, const QVector2D &uvPosition, const QVector3D
    #      &scenePosition, const QVector3D &position, const QVector3D
    #      &sceneNormal)
    self._noteCreation(QQuick3DPickResult, lambda: Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN18QQuick3DPickResultC1EP10QQuickItemfRK9QVector2DRK9QVect'
        'or3DS7_S7_',
        self._addressOf(itemHit), distanceFromCamera,
        self._valueOf(uvPosition), self._valueOf(scenePosition),
        self._valueOf(position), self._valueOf(sceneNormal),
    ))

  @overload(THIS)
  def __init__(self, other: QQuick3DPickResult) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DPickResult::QQuick3DPickResult(const QQuick3DPickResult
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dpickresult.html#QQuick3DPickResult

    Parameters
    ----------

    other : QQuick3DPickResult
      Passed on as a value: Qt reads the C++ QQuick3DPickResult, which stays
      Python's own.
    """
    #  QQuick3DPickResult::QQuick3DPickResult(const QQuick3DPickResult
    #      &other)
    self._noteCreation(QQuick3DPickResult, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN18QQuick3DPickResultC1ERKS_',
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


#  Qt's 'QList<QQuick3DPickResult>': the list of QQuick3DPickResult, which
#  'QList[QQuick3DPickResult]' gives. It is made here, so that there is one
#  as soon as there can be a QQuick3DPickResult.
QList.createSpecialization(
    QQuick3DPickResult, 'value',
    make='ritual_list_make_QQuick3DPickResult',
    add='ritual_list_add_QQuick3DPickResult',
    size='ritual_list_size_QQuick3DPickResult',
    at='ritual_list_at_QQuick3DPickResult',
    drop='ritual_list_drop_QQuick3DPickResult',
)
