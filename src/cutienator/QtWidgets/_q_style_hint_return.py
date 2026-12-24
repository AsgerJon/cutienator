"""
QStyleHintReturn binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost, save
#  '_cuteAnew', written by hand on 2026-12-24, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class QStyleHintReturn(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QStyleHintReturn: a plain Python object standing in
  front of one C++ QStyleHintReturn.

  C++ hands a QStyleHintReturn around as a copy, so every C++
  QStyleHintReturn behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QStyleHintReturn yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QStyleHintReturn that Python
  can read are attributes, 2 in all: 'version', 'type'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleHintReturn::~QStyleHintReturn()': the destructor: Python
    removes its C++ QStyleHintReturn by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QStyleHintReturn is created by 'QStyleHintReturn(...)' at once
    where it is handed a cute object, a list, a map or memory, which Qt reads
    as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStyleHintReturn back gives a copy the ritual made
    for Python, in a new cute QStyleHintReturn.
  """

  #  The enums Qt writes inside QStyleHintReturn, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class HintReturnType(CuteNum):
    """
    The enum 'QStyleHintReturn::HintReturnType' of Qt, with the 3 names Qt
    gives in it.
    """

    SH_Default = Kee[int](61440)
    SH_Mask = Kee[int](61441)
    SH_Variant = Kee[int](61442)

  class StyleOptionType(CuteNum):
    """
    The enum 'QStyleHintReturn::StyleOptionType' of Qt, with the 1 names Qt
    gives in it.
    """

    Type = Kee[int](61440)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QStyleHintReturn::StyleOptionVersion' of Qt, with the 1 names
    Qt gives in it.
    """

    Version = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStyleHintReturn'

  #  What C++ makes a QStyleHintReturn of, unasked, where a QStyleHintReturn
  #  is taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QStyleHintReturn is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QStyleHintReturn()'. Naming it makes this a value class: Python
  #  owns every C++ QStyleHintReturn behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QStyleHintReturnD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStyleHintReturn, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  version = Field()
  type = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @version.GET
  def _getVersion(self) -> int:
    """
    Reads Qt's data member 'int QStyleHintReturn::version'.
    """
    #  reads the data member int QStyleHintReturn::version
    return self.uglySide.call('ritual_get_16QStyleHintReturn7version')

  @type.GET
  def _getType(self) -> int:
    """
    Reads Qt's data member 'int QStyleHintReturn::type'.
    """
    #  reads the data member int QStyleHintReturn::type
    return self.uglySide.call('ritual_get_16QStyleHintReturn4type')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @version.SET
  def _setVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleHintReturn::version'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('version', value, int)
    #  writes the data member int QStyleHintReturn::version
    self.uglySide.call('ritual_set_16QStyleHintReturn7version', value)

  @type.SET
  def _setType(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleHintReturn::type'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('type', value, int)
    #  writes the data member int QStyleHintReturn::type
    self.uglySide.call('ritual_set_16QStyleHintReturn4type', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleHintReturn:
    """
    Gives a new QStyleHintReturn made by Qt's copy constructor: a C++
    QStyleHintReturn of its own, which Python owns, holding what this one
    holds.
    """
    return QStyleHintReturn(self)

  def __deepcopy__(self, memo: dict) -> QStyleHintReturn:
    """As '__copy__': C++ copies a QStyleHintReturn whole."""
    return QStyleHintReturn(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(int)
  @overload(int, int)
  def __init__(self, version: int = 1, type: int = 61440) -> None:
    """
    Notes what was given, for Qt's 'QStyleHintReturn::QStyleHintReturn(int
    version, int type)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylehintreturn.html#QStyleHintReturn

    Parameters
    ----------

    version : int
      Passed on as it is. May be left out, as in Qt: it is then 1.

    type : int
      Passed on as it is. May be left out, as in Qt: it is then 61440.
    """
    #  QStyleHintReturn::QStyleHintReturn(int version, int type)
    self._noteCreation(QStyleHintReturn, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN16QStyleHintReturnC1Eii', version, type,
    ))

  @overload(THIS)
  def __init__(self, other: QStyleHintReturn) -> None:
    """
    Calls Qt's 'QStyleHintReturn::QStyleHintReturn(const QStyleHintReturn
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylehintreturn.html#QStyleHintReturn

    Parameters
    ----------

    other : QStyleHintReturn
      Passed on as a value: Qt reads the C++ QStyleHintReturn, which stays
      Python's own.
    """
    #  QStyleHintReturn::QStyleHintReturn(const QStyleHintReturn &other)
    self._noteCreation(QStyleHintReturn, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN16QStyleHintReturnC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _cuteAnew(cls, address: int) -> Any:
    """
    Gives a new cute object for what Qt hands 'QStyle.styleHint' to write
    into, of the class its type says: a QStyleHintReturnMask or a
    QStyleHintReturnVariant. Written by hand on 2026-12-24 (the ledger's
    P282); see 'QStyleOption._cuteAnew'.

    Parameters
    ----------

    address : int
      Where the QStyleHintReturn is.
    """
    number = Rituals.callFrom(
        'QtWidgets', 'ritual_get_16QStyleHintReturn4type', address)
    name = {61441: 'QStyleHintReturnMask',
            61442: 'QStyleHintReturnVariant'}.get(number, None)
    if cls is QStyleHintReturn and name is not None:
      from .. import QtWidgets
      return getattr(QtWidgets, name)._cuteAnew(address)
    return super()._cuteAnew(address)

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
