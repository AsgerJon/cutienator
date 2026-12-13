"""
QStyleOptionComplex binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum
from ..occult import Rituals
from . import QStyle, QStyleOption


class QStyleOptionComplex(QStyleOption):
  """
  The cute side of Qt's QStyleOptionComplex: a plain Python object standing
  in front of one C++ QStyleOptionComplex.

  It is built on the cute 'QStyleOption', as Qt's QStyleOptionComplex is
  built on Qt's QStyleOption, and has everything that class has.

  C++ hands a QStyleOptionComplex around as a copy, so every C++
  QStyleOptionComplex behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QStyleOptionComplex yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QStyleOptionComplex that
  Python can read are attributes, 2 in all: 'subControls',
  'activeSubControls'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionComplex &QStyleOptionComplex::operator=(const
    QStyleOptionComplex &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QStyleOptionComplex::~QStyleOptionComplex()': the destructor:
    Python removes its C++ QStyleOptionComplex by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QStyleOptionComplex is created by 'QStyleOptionComplex(...)' at
    once where it is handed a cute object, a list, a map or memory, which Qt
    reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStyleOptionComplex back gives a copy the ritual made
    for Python, in a new cute QStyleOptionComplex.
  """

  #  The enums Qt writes inside QStyleOptionComplex, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QStyleOptionComplex::StyleOptionType' of Qt, with the 1 names
    Qt gives in it.
    """

    Type = Kee[int](983040)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QStyleOptionComplex::StyleOptionVersion' of Qt, with the 1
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
  __qt_class__ = 'QStyleOptionComplex'

  #  What C++ makes a QStyleOptionComplex of, unasked, where a
  #  QStyleOptionComplex is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QStyleOptionComplex is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QStyleOptionComplex()'. Naming it makes this a value class:
  #  Python owns every C++ QStyleOptionComplex behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QStyleOptionComplexD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStyleOptionComplex, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  subControls = Field()
  activeSubControls = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @subControls.GET
  def _getSubControls(self) -> QStyle.SubControls:
    """
    Reads Qt's data member 'QStyle::SubControls
    QStyleOptionComplex::subControls'.
    """
    #  reads the data member QStyle::SubControls
    #      QStyleOptionComplex::subControls
    return QStyle.SubControls(self.uglySide.call(
        'ritual_get_19QStyleOptionComplex11subControls',
    ))

  @activeSubControls.GET
  def _getActiveSubControls(self) -> QStyle.SubControls:
    """
    Reads Qt's data member 'QStyle::SubControls
    QStyleOptionComplex::activeSubControls'.
    """
    #  reads the data member QStyle::SubControls
    #      QStyleOptionComplex::activeSubControls
    return QStyle.SubControls(self.uglySide.call(
        'ritual_get_19QStyleOptionComplex17activeSubControls',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @subControls.SET
  def _setSubControls(self, value: QStyle.SubControls) -> None:
    """
    Writes Qt's data member 'QStyle::SubControls
    QStyleOptionComplex::subControls'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QStyle.SubControls):
      raise TypeException('subControls', value, QStyle.SubControls)
    #  writes the data member QStyle::SubControls
    #      QStyleOptionComplex::subControls
    self.uglySide.call(
        'ritual_set_19QStyleOptionComplex11subControls', value.value,
    )

  @activeSubControls.SET
  def _setActiveSubControls(self, value: QStyle.SubControls) -> None:
    """
    Writes Qt's data member 'QStyle::SubControls
    QStyleOptionComplex::activeSubControls'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QStyle.SubControls):
      raise TypeException('activeSubControls', value, QStyle.SubControls)
    #  writes the data member QStyle::SubControls
    #      QStyleOptionComplex::activeSubControls
    self.uglySide.call(
        'ritual_set_19QStyleOptionComplex17activeSubControls', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionComplex:
    """
    Gives a new QStyleOptionComplex made by Qt's copy constructor: a C++
    QStyleOptionComplex of its own, which Python owns, holding what this one
    holds.
    """
    return QStyleOptionComplex(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionComplex:
    """As '__copy__': C++ copies a QStyleOptionComplex whole."""
    return QStyleOptionComplex(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(int)
  @overload(int, int)
  def __init__(self, version: int = 1, type: int = 983040) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionComplex::QStyleOptionComplex(int version, int type)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptioncomplex.html#QStyleOptionComplex

    Parameters
    ----------

    version : int
      Passed on as it is. May be left out, as in Qt: it is then 1.

    type : int
      Passed on as it is. May be left out, as in Qt: it is then 983040.
    """
    #  QStyleOptionComplex::QStyleOptionComplex(int version, int type)
    self._noteCreation(QStyleOptionComplex, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN19QStyleOptionComplexC1Eii', version, type,
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionComplex) -> None:
    """
    Calls Qt's 'QStyleOptionComplex::QStyleOptionComplex(const
    QStyleOptionComplex &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptioncomplex.html#QStyleOptionComplex

    Parameters
    ----------

    other : QStyleOptionComplex
      Passed on as a value: Qt reads the C++ QStyleOptionComplex, which stays
      Python's own.
    """
    #  QStyleOptionComplex::QStyleOptionComplex(const QStyleOptionComplex
    #      &other)
    self._noteCreation(QStyleOptionComplex, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN19QStyleOptionComplexC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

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
