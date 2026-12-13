"""
QMethodRawArguments binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qobjectdefs.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QMethodRawArguments(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMethodRawArguments: a plain Python object standing
  in front of one C++ QMethodRawArguments.

  C++ hands a QMethodRawArguments around as a copy, so every C++
  QMethodRawArguments behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QMethodRawArguments yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QMethodRawArguments that
  Python can read are attributes, 1 in all: 'arguments'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMethodRawArguments::~QMethodRawArguments()': the destructor:
    Python removes its C++ QMethodRawArguments by it, and has no other use
    for it.
  - Qt's 'writes the data member void ** QMethodRawArguments::arguments': a
    data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QMethodRawArguments is created by 'QMethodRawArguments(...)' at
    once where it is handed a cute object, a list, a map or memory, which Qt
    reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMethodRawArguments back gives a copy the ritual made
    for Python, in a new cute QMethodRawArguments.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMethodRawArguments'

  #  Qt's '~QMethodRawArguments()'. Naming it makes this a value class:
  #  Python owns every C++ QMethodRawArguments behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QMethodRawArgumentsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMethodRawArguments, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  arguments = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @arguments.GET
  def _getArguments(self) -> Optional[int]:
    """
    Reads Qt's data member 'void ** QMethodRawArguments::arguments'.
    """
    #  reads the data member void ** QMethodRawArguments::arguments
    return self.uglySide.call('ritual_get_19QMethodRawArguments9arguments')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMethodRawArguments:
    """
    Gives a new QMethodRawArguments made by Qt's copy constructor: a C++
    QMethodRawArguments of its own, which Python owns, holding what this one
    holds.
    """
    return QMethodRawArguments(self)

  def __deepcopy__(self, memo: dict) -> QMethodRawArguments:
    """As '__copy__': C++ copies a QMethodRawArguments whole."""
    return QMethodRawArguments(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QMethodRawArguments::QMethodRawArguments()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmethodrawarguments.html#QMethodRawArguments
    """
    #  QMethodRawArguments::QMethodRawArguments()
    self._noteCreation(QMethodRawArguments, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QMethodRawArgumentsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMethodRawArguments) -> None:
    """
    Calls Qt's 'QMethodRawArguments::QMethodRawArguments(const
    QMethodRawArguments &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qmethodrawarguments.html#QMethodRawArguments

    Parameters
    ----------

    other : QMethodRawArguments
      Passed on as a value: Qt reads the C++ QMethodRawArguments, which stays
      Python's own.
    """
    #  QMethodRawArguments::QMethodRawArguments(const QMethodRawArguments
    #      &other)
    self._noteCreation(QMethodRawArguments, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QMethodRawArgumentsC1ERKS_',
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
