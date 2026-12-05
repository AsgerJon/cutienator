"""
QBarDataItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/qbardataitem.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBarDataItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBarDataItem: a plain Python object standing in front
  of one C++ QBarDataItem.

  C++ hands a QBarDataItem around as a copy, so every C++ QBarDataItem behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QBarDataItem that has a ritual and that Python can
  call so far, 5 names in all: 'setValue', 'value', 'setRotation',
  'rotation', 'createExtraData'. It can be made from Python, in 4 ways; see
  '__init__'. The data members of Qt's QBarDataItem that Python can read are
  attributes, 3 in all: 'd_ptr', 'm_value', 'm_angle'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QBarDataItem::~QBarDataItem()': the destructor: Python removes its
    C++ QBarDataItem by it, and has no other use for it.
  - Qt's 'QBarDataItem &QBarDataItem::operator=(const QBarDataItem &other)':
    assignment: Python binds a name and has no operator for it.

  What to expect
  --------------

  - The C++ QBarDataItem is created at the first use, not by
    'QBarDataItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QBarDataItem back gives a copy the ritual made for
    Python, in a new cute QBarDataItem.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBarDataItem'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtDataVisualization'

  #  What C++ makes a QBarDataItem of, unasked, where a QBarDataItem is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QBarDataItem is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('float',)

  #  Qt's '~QBarDataItem()'. Naming it makes this a value class: Python owns
  #  every C++ QBarDataItem behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QBarDataItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBarDataItem, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d_ptr = Field()
  m_value = Field()
  m_angle = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.GET
  def _getD_ptr(self) -> Optional[QBarDataItemPrivate]:
    """
    Reads Qt's data member 'QBarDataItemPrivate * QBarDataItem::d_ptr'.
    """
    #  reads the data member QBarDataItemPrivate * QBarDataItem::d_ptr
    address = self.uglySide.call('ritual_get_12QBarDataItem5d_ptr')
    from . import QBarDataItemPrivate
    return QBarDataItemPrivate._cuteAt(address)

  @m_value.GET
  def _getM_value(self) -> float:
    """
    Reads Qt's data member 'float QBarDataItem::m_value'.
    """
    #  reads the data member float QBarDataItem::m_value
    return self.uglySide.call('ritual_get_12QBarDataItem7m_value')

  @m_angle.GET
  def _getM_angle(self) -> float:
    """
    Reads Qt's data member 'float QBarDataItem::m_angle'.
    """
    #  reads the data member float QBarDataItem::m_angle
    return self.uglySide.call('ritual_get_12QBarDataItem7m_angle')

  def value(self) -> float:
    """
    Calls Qt's 'float QBarDataItem::value() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataitem.html#value
    """
    #  float QBarDataItem::value() const
    return self.uglySide.call('ritual_ZNK12QBarDataItem5valueEv')

  def rotation(self) -> float:
    """
    Calls Qt's 'float QBarDataItem::rotation() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataitem.html#rotation
    """
    #  float QBarDataItem::rotation() const
    return self.uglySide.call('ritual_ZNK12QBarDataItem8rotationEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.SET
  def _setD_ptr(self, value: QBarDataItemPrivate) -> None:
    """
    Writes Qt's data member 'QBarDataItemPrivate * QBarDataItem::d_ptr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QBarDataItemPrivate
    if not isinstance(value, (QBarDataItemPrivate, NoneType)):
      raise TypeException('d_ptr', value, QBarDataItemPrivate, NoneType)
    #  writes the data member QBarDataItemPrivate * QBarDataItem::d_ptr
    self.uglySide.call(
        'ritual_set_12QBarDataItem5d_ptr', self._addressOf(value),
    )

  @m_value.SET
  def _setM_value(self, value: float) -> None:
    """
    Writes Qt's data member 'float QBarDataItem::m_value'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_value', value, int, float)
    #  writes the data member float QBarDataItem::m_value
    self.uglySide.call('ritual_set_12QBarDataItem7m_value', value)

  @m_angle.SET
  def _setM_angle(self, value: float) -> None:
    """
    Writes Qt's data member 'float QBarDataItem::m_angle'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_angle', value, int, float)
    #  writes the data member float QBarDataItem::m_angle
    self.uglySide.call('ritual_set_12QBarDataItem7m_angle', value)

  @overload(float)
  def setValue(self, val: float) -> None:
    """
    Calls Qt's 'void QBarDataItem::setValue(float val)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataitem.html#setValue

    Parameters
    ----------

    val : float
      Passed on as it is.
    """
    #  void QBarDataItem::setValue(float val)
    self.uglySide.call('ritual_ZN12QBarDataItem8setValueEf', val)

  @overload(float)
  def setRotation(self, angle: float) -> None:
    """
    Calls Qt's 'void QBarDataItem::setRotation(float angle)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataitem.html#setRotation

    Parameters
    ----------

    angle : float
      Passed on as it is.
    """
    #  void QBarDataItem::setRotation(float angle)
    self.uglySide.call('ritual_ZN12QBarDataItem11setRotationEf', angle)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QBarDataItem:
    """
    Gives a new QBarDataItem made by Qt's copy constructor: a C++
    QBarDataItem of its own, which Python owns, holding what this one holds.
    """
    return QBarDataItem(self)

  def __deepcopy__(self, memo: dict) -> QBarDataItem:
    """As '__copy__': C++ copies a QBarDataItem whole."""
    return QBarDataItem(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QBarDataItem::QBarDataItem()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbardataitem.html#QBarDataItem
    """
    #  QBarDataItem::QBarDataItem()
    self._noteCreation(QBarDataItem, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN12QBarDataItemC1Ev',
    ))

  @overload(float)
  def __init__(self, value: float) -> None:
    """
    Notes what was given, for Qt's 'QBarDataItem::QBarDataItem(float value)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbardataitem.html#QBarDataItem

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  QBarDataItem::QBarDataItem(float value)
    self._noteCreation(QBarDataItem, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN12QBarDataItemC1Ef', value,
    ))

  @overload(float, float)
  def __init__(self, value: float, angle: float) -> None:
    """
    Notes what was given, for Qt's 'QBarDataItem::QBarDataItem(float value,
    float angle)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbardataitem.html#QBarDataItem

    Parameters
    ----------

    value : float
      Passed on as it is.

    angle : float
      Passed on as it is.
    """
    #  QBarDataItem::QBarDataItem(float value, float angle)
    self._noteCreation(QBarDataItem, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN12QBarDataItemC1Eff', value, angle,
    ))

  @overload(THIS)
  def __init__(self, other: QBarDataItem) -> None:
    """
    Notes what was given, for Qt's 'QBarDataItem::QBarDataItem(const
    QBarDataItem &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbardataitem.html#QBarDataItem

    Parameters
    ----------

    other : QBarDataItem
      Passed on as a value: Qt reads the C++ QBarDataItem, which stays
      Python's own.
    """
    #  QBarDataItem::QBarDataItem(const QBarDataItem &other)
    self._noteCreation(QBarDataItem, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN12QBarDataItemC1ERKS_',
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
    Calls Qt's 'void QBarDataItem::createExtraData()'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataitem.html#createExtraData
    """
    #  void QBarDataItem::createExtraData()
    self.uglySide.call('ritual_ZN12QBarDataItem15createExtraDataEv')
