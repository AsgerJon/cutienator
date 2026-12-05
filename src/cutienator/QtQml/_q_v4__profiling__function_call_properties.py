"""
QV4::Profiling::FunctionCallProperties binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4profiling_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::Profiling::FunctionCallProperties to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class FunctionCallProperties(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Profiling::FunctionCallProperties: a plain
  Python object standing in front of one C++
  QV4::Profiling::FunctionCallProperties.

  C++ hands a QV4::Profiling::FunctionCallProperties around as a copy, so
  every C++ QV4::Profiling::FunctionCallProperties behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::Profiling::FunctionCallProperties yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::Profiling::FunctionCallProperties that Python can read are attributes,
  3 in all: 'start', 'end', 'id'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Profiling::FunctionCallProperties::~FunctionCallProperties()':
    the destructor: Python removes its C++
    QV4::Profiling::FunctionCallProperties by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QV4::Profiling::FunctionCallProperties is created at the first
    use, not by 'QV4::Profiling::FunctionCallProperties(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Profiling::FunctionCallProperties back gives a
    copy the ritual made for Python, in a new cute
    QV4::Profiling::FunctionCallProperties.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Profiling::FunctionCallProperties'

  #  Qt's '~QV4::Profiling::FunctionCallProperties()'. Naming it makes this a
  #  value class: Python owns every C++
  #  QV4::Profiling::FunctionCallProperties behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV49Profiling22FunctionCallPropertiesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Profiling::FunctionCallProperties, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  start = Field()
  end = Field()
  id = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @start.GET
  def _getStart(self) -> int:
    """
    Reads Qt's data member 'qint64
    QV4::Profiling::FunctionCallProperties::start'.
    """
    #  reads the data member qint64
    #      QV4::Profiling::FunctionCallProperties::start
    return self.uglySide.call(
        'ritual_get_3QV49Profiling22FunctionCallProperties5start',
    )

  @end.GET
  def _getEnd(self) -> int:
    """
    Reads Qt's data member 'qint64
    QV4::Profiling::FunctionCallProperties::end'.
    """
    #  reads the data member qint64
    #      QV4::Profiling::FunctionCallProperties::end
    return self.uglySide.call(
        'ritual_get_3QV49Profiling22FunctionCallProperties3end',
    )

  @id.GET
  def _getId(self) -> int:
    """
    Reads Qt's data member 'quintptr
    QV4::Profiling::FunctionCallProperties::id'.
    """
    #  reads the data member quintptr
    #      QV4::Profiling::FunctionCallProperties::id
    return self.uglySide.call(
        'ritual_get_3QV49Profiling22FunctionCallProperties2id',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @start.SET
  def _setStart(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QV4::Profiling::FunctionCallProperties::start'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('start', value, int)
    #  writes the data member qint64
    #      QV4::Profiling::FunctionCallProperties::start
    self.uglySide.call(
        'ritual_set_3QV49Profiling22FunctionCallProperties5start', value,
    )

  @end.SET
  def _setEnd(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QV4::Profiling::FunctionCallProperties::end'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('end', value, int)
    #  writes the data member qint64
    #      QV4::Profiling::FunctionCallProperties::end
    self.uglySide.call(
        'ritual_set_3QV49Profiling22FunctionCallProperties3end', value,
    )

  @id.SET
  def _setId(self, value: int) -> None:
    """
    Writes Qt's data member 'quintptr
    QV4::Profiling::FunctionCallProperties::id'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('id', value, int)
    #  writes the data member quintptr
    #      QV4::Profiling::FunctionCallProperties::id
    self.uglySide.call(
        'ritual_set_3QV49Profiling22FunctionCallProperties2id', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> FunctionCallProperties:
    """
    Gives a new QV4::Profiling::FunctionCallProperties made by Qt's copy
    constructor: a C++ QV4::Profiling::FunctionCallProperties of its own,
    which Python owns, holding what this one holds.
    """
    return FunctionCallProperties(self)

  def __deepcopy__(self, memo: dict) -> FunctionCallProperties:
    """As '__copy__': C++ copies a QV4::Profiling::FunctionCallProperties whole."""
    return FunctionCallProperties(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Profiling::FunctionCallProperties::FunctionCallProperties()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-profiling-functioncallproperties.html
    """
    #  QV4::Profiling::FunctionCallProperties::FunctionCallProperties()
    self._noteCreation(FunctionCallProperties, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV49Profiling22FunctionCallPropertiesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: FunctionCallProperties) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Profiling::FunctionCallProperties::FunctionCallProperties(const
    QV4::Profiling::FunctionCallProperties &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-profiling-functioncallproperties.html

    Parameters
    ----------

    other : FunctionCallProperties
      Passed on as a value: Qt reads the C++
      QV4::Profiling::FunctionCallProperties, which stays Python's own.
    """
    #  QV4::Profiling::FunctionCallProperties::FunctionCallProperties(const
    #      QV4::Profiling::FunctionCallProperties &other)
    self._noteCreation(FunctionCallProperties, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV49Profiling22FunctionCallPropertiesC1ERKS1_',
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


#  Qt's 'QList<QV4::Profiling::FunctionCallProperties>': the list of
#  QV4::Profiling::FunctionCallProperties, which
#  'QList[FunctionCallProperties]' gives. It is made here, so that there is
#  one as soon as there can be a QV4::Profiling::FunctionCallProperties.
QList.createSpecialization(
    FunctionCallProperties, 'value',
    make='ritual_list_make_QV4__Profiling__FunctionCallProperties',
    add='ritual_list_add_QV4__Profiling__FunctionCallProperties',
    size='ritual_list_size_QV4__Profiling__FunctionCallProperties',
    at='ritual_list_at_QV4__Profiling__FunctionCallProperties',
    drop='ritual_list_drop_QV4__Profiling__FunctionCallProperties',
)
