"""
QScatterDataItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/qscatterdataitem.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QQuaternion, QVector3D
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuaternion = WAIT['QQuaternion']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QScatterDataItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QScatterDataItem: a plain Python object standing in
  front of one C++ QScatterDataItem.

  C++ hands a QScatterDataItem around as a copy, so every C++
  QScatterDataItem behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QScatterDataItem that has a ritual and that Python
  can call so far, 11 names in all: 'setPosition', 'position', 'setRotation',
  'rotation', 'setX', 'setY', 'setZ', 'x', 'y', 'z', 'createExtraData'. It
  can be made from Python, in 4 ways; see '__init__'. The data members of
  Qt's QScatterDataItem that Python can read are attributes, 3 in all:
  'd_ptr', 'm_position', 'm_rotation'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScatterDataItem::~QScatterDataItem()': the destructor: Python
    removes its C++ QScatterDataItem by it, and has no other use for it.
  - Qt's 'QScatterDataItem &QScatterDataItem::operator=(const
    QScatterDataItem &other)': assignment: Python binds a name and has no
    operator for it.

  What to expect
  --------------

  - The C++ QScatterDataItem is created at the first use, not by
    'QScatterDataItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScatterDataItem back gives a copy the ritual made
    for Python, in a new cute QScatterDataItem.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScatterDataItem'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtDataVisualization'

  #  What C++ makes a QScatterDataItem of, unasked, where a QScatterDataItem
  #  is taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QScatterDataItem is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QVector3D',)

  #  Qt's '~QScatterDataItem()'. Naming it makes this a value class: Python
  #  owns every C++ QScatterDataItem behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QScatterDataItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScatterDataItem, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d_ptr = Field()
  m_position = Field()
  m_rotation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.GET
  def _getD_ptr(self) -> Optional[QScatterDataItemPrivate]:
    """
    Reads Qt's data member 'QScatterDataItemPrivate *
    QScatterDataItem::d_ptr'.
    """
    #  reads the data member QScatterDataItemPrivate *
    #      QScatterDataItem::d_ptr
    address = self.uglySide.call('ritual_get_16QScatterDataItem5d_ptr')
    from . import QScatterDataItemPrivate
    return QScatterDataItemPrivate._cuteAt(address)

  @m_position.GET
  def _getM_position(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QScatterDataItem::m_position' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QScatterDataItem. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D QScatterDataItem::m_position
    address = self.uglySide.call('ritual_get_16QScatterDataItem10m_position')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_rotation.GET
  def _getM_rotation(self) -> QQuaternion:
    """
    Reads Qt's data member 'QQuaternion QScatterDataItem::m_rotation' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QScatterDataItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QQuaternion QScatterDataItem::m_rotation
    address = self.uglySide.call('ritual_get_16QScatterDataItem10m_rotation')
    from ..QtGui import QQuaternion
    return QQuaternion._cuteInside(address, self)

  def position(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QScatterDataItem::position() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscatterdataitem.html#position

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QScatterDataItem::position() const
    address = self.uglySide.call('ritual_ZNK16QScatterDataItem8positionEv')
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def rotation(self) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion QScatterDataItem::rotation() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscatterdataitem.html#rotation

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.
    """
    #  QQuaternion QScatterDataItem::rotation() const
    address = self.uglySide.call('ritual_ZNK16QScatterDataItem8rotationEv')
    from ..QtGui import QQuaternion
    return QQuaternion._cuteOwning(address)

  def x(self) -> float:
    """
    Calls Qt's 'float QScatterDataItem::x() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscatterdataitem.html#x
    """
    #  float QScatterDataItem::x() const
    return self.uglySide.call('ritual_ZNK16QScatterDataItem1xEv')

  def y(self) -> float:
    """
    Calls Qt's 'float QScatterDataItem::y() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscatterdataitem.html#y
    """
    #  float QScatterDataItem::y() const
    return self.uglySide.call('ritual_ZNK16QScatterDataItem1yEv')

  def z(self) -> float:
    """
    Calls Qt's 'float QScatterDataItem::z() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscatterdataitem.html#z
    """
    #  float QScatterDataItem::z() const
    return self.uglySide.call('ritual_ZNK16QScatterDataItem1zEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.SET
  def _setD_ptr(self, value: QScatterDataItemPrivate) -> None:
    """
    Writes Qt's data member 'QScatterDataItemPrivate *
    QScatterDataItem::d_ptr'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QScatterDataItemPrivate
    if not isinstance(value, (QScatterDataItemPrivate, NoneType)):
      raise TypeException('d_ptr', value, QScatterDataItemPrivate, NoneType)
    #  writes the data member QScatterDataItemPrivate *
    #      QScatterDataItem::d_ptr
    self.uglySide.call(
        'ritual_set_16QScatterDataItem5d_ptr', self._addressOf(value),
    )

  @m_position.SET
  def _setM_position(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QScatterDataItem::m_position'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_position', value, QVector3D)
    #  writes the data member QVector3D QScatterDataItem::m_position
    self.uglySide.call(
        'ritual_set_16QScatterDataItem10m_position', self._valueOf(value),
    )

  @m_rotation.SET
  def _setM_rotation(self, value: QQuaternion) -> None:
    """
    Writes Qt's data member 'QQuaternion QScatterDataItem::m_rotation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QQuaternion
    if not isinstance(value, QQuaternion):
      raise TypeException('m_rotation', value, QQuaternion)
    #  writes the data member QQuaternion QScatterDataItem::m_rotation
    self.uglySide.call(
        'ritual_set_16QScatterDataItem10m_rotation', self._valueOf(value),
    )

  @overload(QVector3D)
  def setPosition(self, pos: QVector3D) -> None:
    """
    Calls Qt's 'void QScatterDataItem::setPosition(const QVector3D &pos)'.

    Qt's own words: https://doc.qt.io/qt-6/qscatterdataitem.html#setPosition

    Parameters
    ----------

    pos : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QScatterDataItem::setPosition(const QVector3D &pos)
    self.uglySide.call(
        'ritual_ZN16QScatterDataItem11setPositionERK9QVector3D',
        self._valueOf(pos),
    )

  @overload(QQuaternion)
  def setRotation(self, rot: QQuaternion) -> None:
    """
    Calls Qt's 'void QScatterDataItem::setRotation(const QQuaternion &rot)'.

    Qt's own words: https://doc.qt.io/qt-6/qscatterdataitem.html#setRotation

    Parameters
    ----------

    rot : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.
    """
    #  void QScatterDataItem::setRotation(const QQuaternion &rot)
    self.uglySide.call(
        'ritual_ZN16QScatterDataItem11setRotationERK11QQuaternion',
        self._valueOf(rot),
    )

  @overload(float)
  def setX(self, value: float) -> None:
    """
    Calls Qt's 'void QScatterDataItem::setX(float value)'.

    Qt's own words: https://doc.qt.io/qt-6/qscatterdataitem.html#setX

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QScatterDataItem::setX(float value)
    self.uglySide.call('ritual_ZN16QScatterDataItem4setXEf', value)

  @overload(float)
  def setY(self, value: float) -> None:
    """
    Calls Qt's 'void QScatterDataItem::setY(float value)'.

    Qt's own words: https://doc.qt.io/qt-6/qscatterdataitem.html#setY

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QScatterDataItem::setY(float value)
    self.uglySide.call('ritual_ZN16QScatterDataItem4setYEf', value)

  @overload(float)
  def setZ(self, value: float) -> None:
    """
    Calls Qt's 'void QScatterDataItem::setZ(float value)'.

    Qt's own words: https://doc.qt.io/qt-6/qscatterdataitem.html#setZ

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QScatterDataItem::setZ(float value)
    self.uglySide.call('ritual_ZN16QScatterDataItem4setZEf', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QScatterDataItem:
    """
    Gives a new QScatterDataItem made by Qt's copy constructor: a C++
    QScatterDataItem of its own, which Python owns, holding what this one
    holds.
    """
    return QScatterDataItem(self)

  def __deepcopy__(self, memo: dict) -> QScatterDataItem:
    """As '__copy__': C++ copies a QScatterDataItem whole."""
    return QScatterDataItem(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QScatterDataItem::QScatterDataItem()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscatterdataitem.html#QScatterDataItem
    """
    #  QScatterDataItem::QScatterDataItem()
    self._noteCreation(QScatterDataItem, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN16QScatterDataItemC1Ev',
    ))

  @overload(QVector3D)
  def __init__(self, position: QVector3D) -> None:
    """
    Notes what was given, for Qt's 'QScatterDataItem::QScatterDataItem(const
    QVector3D &position)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscatterdataitem.html#QScatterDataItem

    Parameters
    ----------

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  QScatterDataItem::QScatterDataItem(const QVector3D &position)
    self._noteCreation(QScatterDataItem, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN16QScatterDataItemC1ERK9QVector3D',
        self._valueOf(position),
    ))

  @overload(QVector3D, QQuaternion)
  def __init__(self, position: QVector3D, rotation: QQuaternion) -> None:
    """
    Notes what was given, for Qt's 'QScatterDataItem::QScatterDataItem(const
    QVector3D &position, const QQuaternion &rotation)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscatterdataitem.html#QScatterDataItem

    Parameters
    ----------

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    rotation : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.
    """
    #  QScatterDataItem::QScatterDataItem(const QVector3D &position, const
    #      QQuaternion &rotation)
    self._noteCreation(QScatterDataItem, lambda: Rituals.callFrom(
        'QtDataVisualization',
        'ritual_ZN16QScatterDataItemC1ERK9QVector3DRK11QQuaternion',
        self._valueOf(position), self._valueOf(rotation),
    ))

  @overload(THIS)
  def __init__(self, other: QScatterDataItem) -> None:
    """
    Notes what was given, for Qt's 'QScatterDataItem::QScatterDataItem(const
    QScatterDataItem &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscatterdataitem.html#QScatterDataItem

    Parameters
    ----------

    other : QScatterDataItem
      Passed on as a value: Qt reads the C++ QScatterDataItem, which stays
      Python's own.
    """
    #  QScatterDataItem::QScatterDataItem(const QScatterDataItem &other)
    self._noteCreation(QScatterDataItem, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN16QScatterDataItemC1ERKS_',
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

  def createExtraData(self) -> None:
    """
    Calls Qt's 'void QScatterDataItem::createExtraData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscatterdataitem.html#createExtraData
    """
    #  void QScatterDataItem::createExtraData()
    self.uglySide.call('ritual_ZN16QScatterDataItem15createExtraDataEv')


#  Qt's 'QList<QScatterDataItem>': the list of QScatterDataItem, which
#  'QList[QScatterDataItem]' gives. It is made here, so that there is one as
#  soon as there can be a QScatterDataItem. Qt has a name of its own for it.
QScatterDataArray = QList.createSpecialization(
    QScatterDataItem, 'value',
    name='QScatterDataArray',
    make='ritual_list_make_QScatterDataItem',
    add='ritual_list_add_QScatterDataItem',
    size='ritual_list_size_QScatterDataItem',
    at='ritual_list_at_QScatterDataItem',
    drop='ritual_list_drop_QScatterDataItem',
)
