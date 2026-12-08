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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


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
  attributes, 16 in all: 'mode', 'destFetch', 'destStore', 'srcFetch',
  'funcSolid', 'func', 'destFetch64', 'destStore64', 'srcFetch64',
  'funcSolid64', 'func64', 'destFetchFP', 'destStoreFP', 'srcFetchFP',
  'funcSolidFP', 'funcFP'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Operator::~Operator()': the destructor: Python removes its C++
    Operator by it, and has no other use for it.
  - Qt's 'writes the data member DestFetchProc Operator::destFetch': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member DestStoreProc Operator::destStore': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member SourceFetchProc Operator::srcFetch': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member CompositionFunctionSolid
    Operator::funcSolid': a data member of a type Python has no way to hand
    over yet.
  - Qt's 'writes the data member CompositionFunction Operator::func': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member DestFetchProc64 Operator::destFetch64': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member DestStoreProc64 Operator::destStore64': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member SourceFetchProc64 Operator::srcFetch64': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member CompositionFunctionSolid64
    Operator::funcSolid64': a data member of a type Python has no way to hand
    over yet.
  - Qt's 'writes the data member CompositionFunction64 Operator::func64': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member DestFetchProcFP Operator::destFetchFP': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member DestStoreProcFP Operator::destStoreFP': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member SourceFetchProcFP Operator::srcFetchFP': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member CompositionFunctionSolidFP
    Operator::funcSolidFP': a data member of a type Python has no way to hand
    over yet.
  - Qt's 'writes the data member CompositionFunctionFP Operator::funcFP': a
    data member of a type Python has no way to hand over yet.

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
  destFetch = Field()
  destStore = Field()
  srcFetch = Field()
  funcSolid = Field()
  func = Field()
  destFetch64 = Field()
  destStore64 = Field()
  srcFetch64 = Field()
  funcSolid64 = Field()
  func64 = Field()
  destFetchFP = Field()
  destStoreFP = Field()
  srcFetchFP = Field()
  funcSolidFP = Field()
  funcFP = Field()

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

  @destFetch.GET
  def _getDestFetch(self) -> Optional[int]:
    """
    Reads Qt's data member 'DestFetchProc Operator::destFetch'.
    """
    #  reads the data member DestFetchProc Operator::destFetch
    return self.uglySide.call('ritual_get_8Operator9destFetch')

  @destStore.GET
  def _getDestStore(self) -> Optional[int]:
    """
    Reads Qt's data member 'DestStoreProc Operator::destStore'.
    """
    #  reads the data member DestStoreProc Operator::destStore
    return self.uglySide.call('ritual_get_8Operator9destStore')

  @srcFetch.GET
  def _getSrcFetch(self) -> Optional[int]:
    """
    Reads Qt's data member 'SourceFetchProc Operator::srcFetch'.
    """
    #  reads the data member SourceFetchProc Operator::srcFetch
    return self.uglySide.call('ritual_get_8Operator8srcFetch')

  @funcSolid.GET
  def _getFuncSolid(self) -> Optional[int]:
    """
    Reads Qt's data member 'CompositionFunctionSolid Operator::funcSolid'.
    """
    #  reads the data member CompositionFunctionSolid Operator::funcSolid
    return self.uglySide.call('ritual_get_8Operator9funcSolid')

  @func.GET
  def _getFunc(self) -> Optional[int]:
    """
    Reads Qt's data member 'CompositionFunction Operator::func'.
    """
    #  reads the data member CompositionFunction Operator::func
    return self.uglySide.call('ritual_get_8Operator4func')

  @destFetch64.GET
  def _getDestFetch64(self) -> Optional[int]:
    """
    Reads Qt's data member 'DestFetchProc64 Operator::destFetch64'.
    """
    #  reads the data member DestFetchProc64 Operator::destFetch64
    return self.uglySide.call('ritual_get_8Operator11destFetch64')

  @destStore64.GET
  def _getDestStore64(self) -> Optional[int]:
    """
    Reads Qt's data member 'DestStoreProc64 Operator::destStore64'.
    """
    #  reads the data member DestStoreProc64 Operator::destStore64
    return self.uglySide.call('ritual_get_8Operator11destStore64')

  @srcFetch64.GET
  def _getSrcFetch64(self) -> Optional[int]:
    """
    Reads Qt's data member 'SourceFetchProc64 Operator::srcFetch64'.
    """
    #  reads the data member SourceFetchProc64 Operator::srcFetch64
    return self.uglySide.call('ritual_get_8Operator10srcFetch64')

  @funcSolid64.GET
  def _getFuncSolid64(self) -> Optional[int]:
    """
    Reads Qt's data member 'CompositionFunctionSolid64
    Operator::funcSolid64'.
    """
    #  reads the data member CompositionFunctionSolid64 Operator::funcSolid64
    return self.uglySide.call('ritual_get_8Operator11funcSolid64')

  @func64.GET
  def _getFunc64(self) -> Optional[int]:
    """
    Reads Qt's data member 'CompositionFunction64 Operator::func64'.
    """
    #  reads the data member CompositionFunction64 Operator::func64
    return self.uglySide.call('ritual_get_8Operator6func64')

  @destFetchFP.GET
  def _getDestFetchFP(self) -> Optional[int]:
    """
    Reads Qt's data member 'DestFetchProcFP Operator::destFetchFP'.
    """
    #  reads the data member DestFetchProcFP Operator::destFetchFP
    return self.uglySide.call('ritual_get_8Operator11destFetchFP')

  @destStoreFP.GET
  def _getDestStoreFP(self) -> Optional[int]:
    """
    Reads Qt's data member 'DestStoreProcFP Operator::destStoreFP'.
    """
    #  reads the data member DestStoreProcFP Operator::destStoreFP
    return self.uglySide.call('ritual_get_8Operator11destStoreFP')

  @srcFetchFP.GET
  def _getSrcFetchFP(self) -> Optional[int]:
    """
    Reads Qt's data member 'SourceFetchProcFP Operator::srcFetchFP'.
    """
    #  reads the data member SourceFetchProcFP Operator::srcFetchFP
    return self.uglySide.call('ritual_get_8Operator10srcFetchFP')

  @funcSolidFP.GET
  def _getFuncSolidFP(self) -> Optional[int]:
    """
    Reads Qt's data member 'CompositionFunctionSolidFP
    Operator::funcSolidFP'.
    """
    #  reads the data member CompositionFunctionSolidFP Operator::funcSolidFP
    return self.uglySide.call('ritual_get_8Operator11funcSolidFP')

  @funcFP.GET
  def _getFuncFP(self) -> Optional[int]:
    """
    Reads Qt's data member 'CompositionFunctionFP Operator::funcFP'.
    """
    #  reads the data member CompositionFunctionFP Operator::funcFP
    return self.uglySide.call('ritual_get_8Operator6funcFP')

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
    self._noteCreation(Operator, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8OperatorC1Ev',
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
    self._noteCreation(Operator, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8OperatorC1ERKS_', self._valueOf(other),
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
