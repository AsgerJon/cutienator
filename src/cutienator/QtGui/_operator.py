"""
Operator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qdrawhelper_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means Operator to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QPainter


class Operator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Operator: a plain Python object standing in front of
  one C++ Operator.

  C++ hands a Operator around as a copy, so every C++ Operator behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Operator yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's Operator that Python can read are
  attributes, 1 in all: 'mode'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Operator::~Operator()': the destructor: Python removes its C++
    Operator by it, and has no other use for it.
  - Qt's 'reads the data member DestFetchProc Operator::destFetch': gives a
    type Python has no way to take yet.
  - Qt's 'reads the data member DestStoreProc Operator::destStore': gives a
    type Python has no way to take yet.
  - Qt's 'reads the data member SourceFetchProc Operator::srcFetch': gives a
    type Python has no way to take yet.
  - Qt's 'reads the data member CompositionFunctionSolid
    Operator::funcSolid': gives a type Python has no way to take yet.
  - Qt's 'reads the data member CompositionFunction Operator::func': gives a
    type Python has no way to take yet.
  - Qt's 'reads the data member DestFetchProc64 Operator::destFetch64': gives
    a type Python has no way to take yet.
  - Qt's 'reads the data member DestStoreProc64 Operator::destStore64': gives
    a type Python has no way to take yet.
  - Qt's 'reads the data member SourceFetchProc64 Operator::srcFetch64':
    gives a type Python has no way to take yet.
  - Qt's 'reads the data member CompositionFunctionSolid64
    Operator::funcSolid64': gives a type Python has no way to take yet.
  - Qt's 'reads the data member CompositionFunction64 Operator::func64':
    gives a type Python has no way to take yet.
  - Qt's 'reads the data member DestFetchProcFP Operator::destFetchFP': gives
    a type Python has no way to take yet.
  - Qt's 'reads the data member DestStoreProcFP Operator::destStoreFP': gives
    a type Python has no way to take yet.
  - Qt's 'reads the data member SourceFetchProcFP Operator::srcFetchFP':
    gives a type Python has no way to take yet.
  - Qt's 'reads the data member CompositionFunctionSolidFP
    Operator::funcSolidFP': gives a type Python has no way to take yet.
  - Qt's 'reads the data member CompositionFunctionFP Operator::funcFP':
    gives a type Python has no way to take yet.

  What to expect
  --------------

  - The C++ Operator is created at the first use, not by 'Operator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Operator back gives a copy the ritual made for
    Python, in a new cute Operator.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Operator'

  #  Qt's '~Operator()'. Naming it makes this a value class: Python owns
  #  every C++ Operator behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8OperatorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Operator, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  mode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mode.GET
  def _getMode(self) -> QPainter.CompositionMode:
    """
    Reads Qt's data member 'QPainter::CompositionMode Operator::mode'.
    """
    #  reads the data member QPainter::CompositionMode Operator::mode
    return QPainter.CompositionMode(self.uglySide.call(
        'ritual_get_8Operator4mode',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mode.SET
  def _setMode(self, value: QPainter.CompositionMode) -> None:
    """
    Writes Qt's data member 'QPainter::CompositionMode Operator::mode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QPainter.CompositionMode):
      raise TypeException('mode', value, QPainter.CompositionMode)
    #  writes the data member QPainter::CompositionMode Operator::mode
    self.uglySide.call('ritual_set_8Operator4mode', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Operator:
    """
    Gives a new Operator made by Qt's copy constructor: a C++ Operator of its
    own, which Python owns, holding what this one holds.
    """
    return Operator(self)

  def __deepcopy__(self, memo: dict) -> Operator:
    """As '__copy__': C++ copies a Operator whole."""
    return Operator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'Operator::Operator()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/operator.html#Operator
    """
    #  Operator::Operator()
    self._noteCreation(Operator, lambda: Rituals.call(
        'ritual_ZN8OperatorC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Operator) -> None:
    """
    Notes what was given, for Qt's 'Operator::Operator(const Operator
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/operator.html#Operator

    Parameters
    ----------

    other : Operator
      Passed on as a value: Qt reads the C++ Operator, which stays Python's
      own.
    """
    #  Operator::Operator(const Operator &other)
    self._noteCreation(Operator, lambda: Rituals.call(
        'ritual_ZN8OperatorC1ERKS_', self._valueOf(other),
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
