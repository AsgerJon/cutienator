"""
MatchCandidate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRepParser/qregexparser.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class MatchCandidate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's MatchCandidate: a plain Python object standing in
  front of one C++ MatchCandidate.

  C++ hands a MatchCandidate around as a copy, so every C++ MatchCandidate
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's MatchCandidate yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's MatchCandidate that Python
  can read are attributes, 3 in all: 'name', 'matchText', 'index'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'MatchCandidate::~MatchCandidate()': the destructor: Python removes
    its C++ MatchCandidate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ MatchCandidate is created by 'MatchCandidate(...)' at once where
    it is handed a cute object, a list, a map or memory, which Qt reads as it
    is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a MatchCandidate back gives a copy the ritual made for
    Python, in a new cute MatchCandidate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'MatchCandidate'

  #  Qt's '~MatchCandidate()'. Naming it makes this a value class: Python
  #  owns every C++ MatchCandidate behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14MatchCandidateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's MatchCandidate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  name = Field()
  matchText = Field()
  index = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString MatchCandidate::name'.
    """
    #  reads the data member QString MatchCandidate::name
    return self.uglySide.call('ritual_get_14MatchCandidate4name')

  @matchText.GET
  def _getMatchText(self) -> str:
    """
    Reads Qt's data member 'QString MatchCandidate::matchText'.
    """
    #  reads the data member QString MatchCandidate::matchText
    return self.uglySide.call('ritual_get_14MatchCandidate9matchText')

  @index.GET
  def _getIndex(self) -> int:
    """
    Reads Qt's data member 'int MatchCandidate::index'.
    """
    #  reads the data member int MatchCandidate::index
    return self.uglySide.call('ritual_get_14MatchCandidate5index')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString MatchCandidate::name'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString MatchCandidate::name
    self.uglySide.call('ritual_set_14MatchCandidate4name', value)

  @matchText.SET
  def _setMatchText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString MatchCandidate::matchText'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('matchText', value, str)
    #  writes the data member QString MatchCandidate::matchText
    self.uglySide.call('ritual_set_14MatchCandidate9matchText', value)

  @index.SET
  def _setIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int MatchCandidate::index'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('index', value, int)
    #  writes the data member int MatchCandidate::index
    self.uglySide.call('ritual_set_14MatchCandidate5index', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> MatchCandidate:
    """
    Gives a new MatchCandidate made by Qt's copy constructor: a C++
    MatchCandidate of its own, which Python owns, holding what this one
    holds.
    """
    return MatchCandidate(self)

  def __deepcopy__(self, memo: dict) -> MatchCandidate:
    """As '__copy__': C++ copies a MatchCandidate whole."""
    return MatchCandidate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, str, int)
  def __init__(self, n: str, t: str, i: int) -> None:
    """
    Notes what was given, for Qt's 'MatchCandidate::MatchCandidate(const
    QString &n, const QString &t, int i)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/matchcandidate.html#MatchCandidate

    Parameters
    ----------

    n : str
      Passed on as it is: a QString is made of it for the call.

    t : str
      Passed on as it is: a QString is made of it for the call.

    i : int
      Passed on as it is.
    """
    #  MatchCandidate::MatchCandidate(const QString &n, const QString &t, int
    #      i)
    self._noteCreation(MatchCandidate, lambda: Rituals.callFrom(
        'QtRepParser', 'ritual_ZN14MatchCandidateC1ERK7QStringS2_i', n, t, i,
    ))

  @overload(THIS)
  def __init__(self, other: MatchCandidate) -> None:
    """
    Calls Qt's 'MatchCandidate::MatchCandidate(const MatchCandidate &other)'
    at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/matchcandidate.html#MatchCandidate

    Parameters
    ----------

    other : MatchCandidate
      Passed on as a value: Qt reads the C++ MatchCandidate, which stays
      Python's own.
    """
    #  MatchCandidate::MatchCandidate(const MatchCandidate &other)
    self._noteCreation(MatchCandidate, lambda: Rituals.callFrom(
        'QtRepParser', 'ritual_ZN14MatchCandidateC1ERKS_',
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
