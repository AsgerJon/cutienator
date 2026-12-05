"""
QV4::CompiledData::InlineComponentData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::CompiledData::InlineComponentData to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QQmlType
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlType = WAIT['QQmlType']


class InlineComponentData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::CompiledData::InlineComponentData: a plain
  Python object standing in front of one C++
  QV4::CompiledData::InlineComponentData.

  C++ hands a QV4::CompiledData::InlineComponentData around as a copy, so
  every C++ QV4::CompiledData::InlineComponentData behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::CompiledData::InlineComponentData yet. It can be
  made from Python, in 3 ways; see '__init__'. The data members of Qt's
  QV4::CompiledData::InlineComponentData that Python can read are attributes,
  3 in all: 'qmlType', 'objectIndex', 'nameIndex'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::CompiledData::InlineComponentData::~InlineComponentData()':
    the destructor: Python removes its C++
    QV4::CompiledData::InlineComponentData by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QV4::CompiledData::InlineComponentData is created at the first
    use, not by 'QV4::CompiledData::InlineComponentData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::CompiledData::InlineComponentData back gives a
    copy the ritual made for Python, in a new cute
    QV4::CompiledData::InlineComponentData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::CompiledData::InlineComponentData'

  #  Qt's '~QV4::CompiledData::InlineComponentData()'. Naming it makes this a
  #  value class: Python owns every C++
  #  QV4::CompiledData::InlineComponentData behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV412CompiledData19InlineComponentDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::CompiledData::InlineComponentData, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  qmlType = Field()
  objectIndex = Field()
  nameIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @qmlType.GET
  def _getQmlType(self) -> QQmlType:
    """
    Reads Qt's data member 'QQmlType
    QV4::CompiledData::InlineComponentData::qmlType' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QV4::CompiledData::InlineComponentData. It keeps this object alive while
    it is held.
    """
    #  reads the data member QQmlType
    #      QV4::CompiledData::InlineComponentData::qmlType
    address = self.uglySide.call(
        'ritual_get_3QV412CompiledData19InlineComponentData7qmlType',
    )
    from . import QQmlType
    return QQmlType._cuteInside(address, self)

  @objectIndex.GET
  def _getObjectIndex(self) -> int:
    """
    Reads Qt's data member 'int
    QV4::CompiledData::InlineComponentData::objectIndex'.
    """
    #  reads the data member int
    #      QV4::CompiledData::InlineComponentData::objectIndex
    return self.uglySide.call(
        'ritual_get_3QV412CompiledData19InlineComponentData11objectIndex',
    )

  @nameIndex.GET
  def _getNameIndex(self) -> int:
    """
    Reads Qt's data member 'int
    QV4::CompiledData::InlineComponentData::nameIndex'.
    """
    #  reads the data member int
    #      QV4::CompiledData::InlineComponentData::nameIndex
    return self.uglySide.call(
        'ritual_get_3QV412CompiledData19InlineComponentData9nameIndex',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @qmlType.SET
  def _setQmlType(self, value: QQmlType) -> None:
    """
    Writes Qt's data member 'QQmlType
    QV4::CompiledData::InlineComponentData::qmlType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQmlType
    if not isinstance(value, QQmlType):
      raise TypeException('qmlType', value, QQmlType)
    #  writes the data member QQmlType
    #      QV4::CompiledData::InlineComponentData::qmlType
    self.uglySide.call(
        'ritual_set_3QV412CompiledData19InlineComponentData7qmlType',
        self._valueOf(value),
    )

  @objectIndex.SET
  def _setObjectIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QV4::CompiledData::InlineComponentData::objectIndex'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('objectIndex', value, int)
    #  writes the data member int
    #      QV4::CompiledData::InlineComponentData::objectIndex
    self.uglySide.call(
        'ritual_set_3QV412CompiledData19InlineComponentData11objectIndex',
        value,
    )

  @nameIndex.SET
  def _setNameIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QV4::CompiledData::InlineComponentData::nameIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nameIndex', value, int)
    #  writes the data member int
    #      QV4::CompiledData::InlineComponentData::nameIndex
    self.uglySide.call(
        'ritual_set_3QV412CompiledData19InlineComponentData9nameIndex',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> InlineComponentData:
    """
    Gives a new QV4::CompiledData::InlineComponentData made by Qt's copy
    constructor: a C++ QV4::CompiledData::InlineComponentData of its own,
    which Python owns, holding what this one holds.
    """
    return InlineComponentData(self)

  def __deepcopy__(self, memo: dict) -> InlineComponentData:
    """As '__copy__': C++ copies a QV4::CompiledData::InlineComponentData whole."""
    return InlineComponentData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::CompiledData::InlineComponentData::InlineComponentData()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-inlinecomponentdata.html
    """
    #  QV4::CompiledData::InlineComponentData::InlineComponentData()
    self._noteCreation(InlineComponentData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV412CompiledData19InlineComponentDataC1Ev',
    ))

  @overload(QQmlType, int, int)
  def __init__(
      self,
      qmlType: QQmlType,
      objectIndex: int,
      nameIndex: int,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QV4::CompiledData::InlineComponentData::InlineComponentData(const
    QQmlType &qmlType, int objectIndex, int nameIndex)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-inlinecomponentdata.html

    Parameters
    ----------

    qmlType : QQmlType
      Passed on as a value: Qt reads the C++ QQmlType, which stays Python's
      own.

    objectIndex : int
      Passed on as it is.

    nameIndex : int
      Passed on as it is.
    """
    #  QV4::CompiledData::InlineComponentData::InlineComponentData(const
    #      QQmlType &qmlType, int objectIndex, int nameIndex)
    self._noteCreation(InlineComponentData, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV412CompiledData19InlineComponentDataC1ERK8QQmlTypeii',
        self._valueOf(qmlType), objectIndex, nameIndex,
    ))

  @overload(THIS)
  def __init__(self, other: InlineComponentData) -> None:
    """
    Notes what was given, for Qt's
    'QV4::CompiledData::InlineComponentData::InlineComponentData(const
    QV4::CompiledData::InlineComponentData &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-inlinecomponentdata.html

    Parameters
    ----------

    other : InlineComponentData
      Passed on as a value: Qt reads the C++
      QV4::CompiledData::InlineComponentData, which stays Python's own.
    """
    #  QV4::CompiledData::InlineComponentData::InlineComponentData(const
    #      QV4::CompiledData::InlineComponentData &other)
    self._noteCreation(InlineComponentData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV412CompiledData19InlineComponentDataC1ERKS1_',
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
