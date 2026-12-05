"""
QQC2::QStyleHintReturn binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QStyleHintReturn to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QStyleHintReturn(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQC2::QStyleHintReturn: a plain Python object
  standing in front of one C++ QQC2::QStyleHintReturn.

  C++ hands a QQC2::QStyleHintReturn around as a copy, so every C++
  QQC2::QStyleHintReturn behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQC2::QStyleHintReturn yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QQC2::QStyleHintReturn
  that Python can read are attributes, 2 in all: 'version', 'type'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQC2::QStyleHintReturn::~QStyleHintReturn()': the destructor:
    Python removes its C++ QQC2::QStyleHintReturn by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QQC2::QStyleHintReturn is created at the first use, not by
    'QQC2::QStyleHintReturn(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQC2::QStyleHintReturn back gives a copy the ritual
    made for Python, in a new cute QQC2::QStyleHintReturn.
  """

  #  The enums Qt writes inside QQC2::QStyleHintReturn, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class HintReturnType(CuteNum):
    """
    The enum 'QQC2::QStyleHintReturn::HintReturnType' of Qt, with the 3 names
    Qt gives in it.
    """

    SH_Default = Kee[int](61440)
    SH_Mask = Kee[int](61441)
    SH_Variant = Kee[int](61442)

  class StyleOptionType(CuteNum):
    """
    The enum 'QQC2::QStyleHintReturn::StyleOptionType' of Qt, with the 1
    names Qt gives in it.
    """

    Type = Kee[int](61440)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QQC2::QStyleHintReturn::StyleOptionVersion' of Qt, with the 1
    names Qt gives in it.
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
  __qt_class__ = 'QQC2::QStyleHintReturn'

  #  What C++ makes a QQC2::QStyleHintReturn of, unasked, where a
  #  QQC2::QStyleHintReturn is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQC2::QStyleHintReturn is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QQC2::QStyleHintReturn()'. Naming it makes this a value class:
  #  Python owns every C++ QQC2::QStyleHintReturn behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QQC216QStyleHintReturnD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QStyleHintReturn, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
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
    Reads Qt's data member 'int QQC2::QStyleHintReturn::version'.
    """
    #  reads the data member int QQC2::QStyleHintReturn::version
    return self.uglySide.call('ritual_get_4QQC216QStyleHintReturn7version')

  @type.GET
  def _getType(self) -> int:
    """
    Reads Qt's data member 'int QQC2::QStyleHintReturn::type'.
    """
    #  reads the data member int QQC2::QStyleHintReturn::type
    return self.uglySide.call('ritual_get_4QQC216QStyleHintReturn4type')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @version.SET
  def _setVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQC2::QStyleHintReturn::version'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('version', value, int)
    #  writes the data member int QQC2::QStyleHintReturn::version
    self.uglySide.call('ritual_set_4QQC216QStyleHintReturn7version', value)

  @type.SET
  def _setType(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQC2::QStyleHintReturn::type'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('type', value, int)
    #  writes the data member int QQC2::QStyleHintReturn::type
    self.uglySide.call('ritual_set_4QQC216QStyleHintReturn4type', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleHintReturn:
    """
    Gives a new QQC2::QStyleHintReturn made by Qt's copy constructor: a C++
    QQC2::QStyleHintReturn of its own, which Python owns, holding what this
    one holds.
    """
    return QStyleHintReturn(self)

  def __deepcopy__(self, memo: dict) -> QStyleHintReturn:
    """As '__copy__': C++ copies a QQC2::QStyleHintReturn whole."""
    return QStyleHintReturn(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(int)
  @overload(int, int)
  def __init__(self, version: int = 1, type: int = 61440) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleHintReturn::QStyleHintReturn(int version, int type)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstylehintreturn.html#QStyleHintReturn

    Parameters
    ----------

    version : int
      Passed on as it is. May be left out, as in Qt: it is then 1.

    type : int
      Passed on as it is. May be left out, as in Qt: it is then 61440.
    """
    #  QQC2::QStyleHintReturn::QStyleHintReturn(int version, int type)
    self._noteCreation(QStyleHintReturn, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC216QStyleHintReturnC1Eii',
        version, type,
    ))

  @overload(THIS)
  def __init__(self, other: QStyleHintReturn) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleHintReturn::QStyleHintReturn(const QQC2::QStyleHintReturn
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstylehintreturn.html#QStyleHintReturn

    Parameters
    ----------

    other : QStyleHintReturn
      Passed on as a value: Qt reads the C++ QQC2::QStyleHintReturn, which
      stays Python's own.
    """
    #  QQC2::QStyleHintReturn::QStyleHintReturn(const QQC2::QStyleHintReturn
    #      &other)
    self._noteCreation(QStyleHintReturn, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC216QStyleHintReturnC1ERKS0_',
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
