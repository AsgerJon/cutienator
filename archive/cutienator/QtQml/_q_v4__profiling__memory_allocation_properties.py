"""
QV4::Profiling::MemoryAllocationProperties binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4profiling_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::Profiling::MemoryAllocationProperties to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from . import QV4


class MemoryAllocationProperties(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Profiling::MemoryAllocationProperties: a plain
  Python object standing in front of one C++
  QV4::Profiling::MemoryAllocationProperties.

  C++ hands a QV4::Profiling::MemoryAllocationProperties around as a copy, so
  every C++ QV4::Profiling::MemoryAllocationProperties behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::Profiling::MemoryAllocationProperties yet. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::Profiling::MemoryAllocationProperties that Python can read are
  attributes, 3 in all: 'timestamp', 'size', 'type'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QV4::Profiling::MemoryAllocationProperties::~MemoryAllocationProperties(
    )': the destructor: Python removes its C++
    QV4::Profiling::MemoryAllocationProperties by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QV4::Profiling::MemoryAllocationProperties is created at the
    first use, not by 'QV4::Profiling::MemoryAllocationProperties(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Profiling::MemoryAllocationProperties back gives
    a copy the ritual made for Python, in a new cute
    QV4::Profiling::MemoryAllocationProperties.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Profiling::MemoryAllocationProperties'

  #  Qt's '~QV4::Profiling::MemoryAllocationProperties()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QV4::Profiling::MemoryAllocationProperties behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN3QV49Profiling26MemoryAllocationPropertiesD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Profiling::MemoryAllocationProperties,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  timestamp = Field()
  size = Field()
  type = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @timestamp.GET
  def _getTimestamp(self) -> int:
    """
    Reads Qt's data member 'qint64
    QV4::Profiling::MemoryAllocationProperties::timestamp'.
    """
    #  reads the data member qint64
    #      QV4::Profiling::MemoryAllocationProperties::timestamp
    return self.uglySide.call(
        'ritual_get_3QV49Profiling26MemoryAllocationProperties9timestamp',
    )

  @size.GET
  def _getSize(self) -> int:
    """
    Reads Qt's data member 'qint64
    QV4::Profiling::MemoryAllocationProperties::size'.
    """
    #  reads the data member qint64
    #      QV4::Profiling::MemoryAllocationProperties::size
    return self.uglySide.call(
        'ritual_get_3QV49Profiling26MemoryAllocationProperties4size',
    )

  @type.GET
  def _getType(self) -> QV4.Profiling.MemoryType:
    """
    Reads Qt's data member 'QV4::Profiling::MemoryType
    QV4::Profiling::MemoryAllocationProperties::type'.
    """
    #  reads the data member MemoryType
    #      QV4::Profiling::MemoryAllocationProperties::type
    return QV4.Profiling.MemoryType(self.uglySide.call(
        'ritual_get_3QV49Profiling26MemoryAllocationProperties4type',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @timestamp.SET
  def _setTimestamp(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QV4::Profiling::MemoryAllocationProperties::timestamp'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('timestamp', value, int)
    #  writes the data member qint64
    #      QV4::Profiling::MemoryAllocationProperties::timestamp
    self.uglySide.call(
        'ritual_set_3QV49Profiling26MemoryAllocationProperties9timestamp',
        value,
    )

  @size.SET
  def _setSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QV4::Profiling::MemoryAllocationProperties::size'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('size', value, int)
    #  writes the data member qint64
    #      QV4::Profiling::MemoryAllocationProperties::size
    self.uglySide.call(
        'ritual_set_3QV49Profiling26MemoryAllocationProperties4size', value,
    )

  @type.SET
  def _setType(self, value: QV4.Profiling.MemoryType) -> None:
    """
    Writes Qt's data member 'QV4::Profiling::MemoryType
    QV4::Profiling::MemoryAllocationProperties::type'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.Profiling.MemoryType):
      raise TypeException('type', value, QV4.Profiling.MemoryType)
    #  writes the data member MemoryType
    #      QV4::Profiling::MemoryAllocationProperties::type
    self.uglySide.call(
        'ritual_set_3QV49Profiling26MemoryAllocationProperties4type',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> MemoryAllocationProperties:
    """
    Gives a new QV4::Profiling::MemoryAllocationProperties made by Qt's copy
    constructor: a C++ QV4::Profiling::MemoryAllocationProperties of its own,
    which Python owns, holding what this one holds.
    """
    return MemoryAllocationProperties(self)

  def __deepcopy__(self, memo: dict) -> MemoryAllocationProperties:
    """As '__copy__': C++ copies a QV4::Profiling::MemoryAllocationProperties whole."""
    return MemoryAllocationProperties(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Profiling::MemoryAllocationProperties::MemoryAllocationProperties(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-profiling-memoryallocationproperties.html
    """
    #  QV4::Profiling::MemoryAllocationProperties::
    #      MemoryAllocationProperties()
    self._noteCreation(MemoryAllocationProperties, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV49Profiling26MemoryAllocationPropertiesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: MemoryAllocationProperties) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Profiling::MemoryAllocationProperties::MemoryAllocationProperties(
    const QV4::Profiling::MemoryAllocationProperties &other)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-profiling-memoryallocationproperties.html

    Parameters
    ----------

    other : MemoryAllocationProperties
      Passed on as a value: Qt reads the C++
      QV4::Profiling::MemoryAllocationProperties, which stays Python's own.
    """
    #  QV4::Profiling::MemoryAllocationProperties::
    #      MemoryAllocationProperties(const
    #      QV4::Profiling::MemoryAllocationProperties &other)
    self._noteCreation(MemoryAllocationProperties, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV49Profiling26MemoryAllocationPropertiesC1ERKS1_',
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


#  Qt's 'QList<QV4::Profiling::MemoryAllocationProperties>': the list of
#  QV4::Profiling::MemoryAllocationProperties, which
#  'QList[MemoryAllocationProperties]' gives. It is made here, so that there
#  is one as soon as there can be a
#  QV4::Profiling::MemoryAllocationProperties.
QList.createSpecialization(
    MemoryAllocationProperties, 'value',
    make='ritual_list_make_QV4__Profiling__MemoryAllocationProperties',
    add='ritual_list_add_QV4__Profiling__MemoryAllocationProperties',
    size='ritual_list_size_QV4__Profiling__MemoryAllocationProperties',
    at='ritual_list_at_QV4__Profiling__MemoryAllocationProperties',
    drop='ritual_list_drop_QV4__Profiling__MemoryAllocationProperties',
)
