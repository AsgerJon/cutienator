"""
QmlIR::Signal binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QmlIR::Signal to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QStringList
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Signal(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QmlIR::Signal: a plain Python object standing in
  front of one C++ QmlIR::Signal.

  C++ hands a QmlIR::Signal around as a copy, so every C++ QmlIR::Signal
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QmlIR::Signal that has a ritual and that Python can
  call so far, 2 names in all: 'parameterStringList', 'parameterCount'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QmlIR::Signal that Python can read are attributes, 3 in all:
  'nameIndex', 'location', 'next'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QmlIR::Signal::~Signal()': the destructor: Python removes its C++
    QmlIR::Signal by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 7 functions Qt declares: 2 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QmlIR::Signal is created at the first use, not by
    'QmlIR::Signal(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QmlIR::Signal back gives a copy the ritual made for
    Python, in a new cute QmlIR::Signal.
  - Each name of Qt's QmlIR::Signal that has no cute function yet,
    'parametersBegin', 'parametersEnd', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QmlIR::Signal'

  #  Qt's '~QmlIR::Signal()'. Naming it makes this a value class: Python owns
  #  every C++ QmlIR::Signal behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN5QmlIR6SignalD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QmlIR::Signal, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  nameIndex = Field()
  location = Field()
  next = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nameIndex.GET
  def _getNameIndex(self) -> int:
    """
    Reads Qt's data member 'int QmlIR::Signal::nameIndex'.
    """
    #  reads the data member int QmlIR::Signal::nameIndex
    return self.uglySide.call('ritual_get_5QmlIR6Signal9nameIndex')

  @location.GET
  def _getLocation(self) -> QV4.CompiledData.Location:
    """
    Reads Qt's data member 'QV4::CompiledData::Location
    QmlIR::Signal::location' in place: what it gives stands for the member
    itself, and a change made through it changes this QmlIR::Signal. It keeps
    this object alive while it is held.
    """
    #  reads the data member QV4::CompiledData::Location
    #      QmlIR::Signal::location
    address = self.uglySide.call('ritual_get_5QmlIR6Signal8location')
    return QV4.CompiledData.Location._cuteInside(address, self)

  @next.GET
  def _getNext(self) -> Optional[Signal]:
    """
    Reads Qt's data member 'QmlIR::Signal * QmlIR::Signal::next'.
    """
    #  reads the data member Signal * QmlIR::Signal::next
    address = self.uglySide.call('ritual_get_5QmlIR6Signal4next')
    return Signal._cuteAt(address)

  @overload(WAIT['QV4.Compiler.StringTableGenerator'])
  @overload(NoneType)
  def parameterStringList(
      self,
      stringPool: Optional[QV4.Compiler.StringTableGenerator],
  ) -> QStringList:
    """
    Calls Qt's 'QStringList QmlIR::Signal::parameterStringList(const
    QV4::Compiler::StringTableGenerator *stringPool) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlir-signal.html#parameterStringList

    Parameters
    ----------

    stringPool : Optional[QV4.Compiler.StringTableGenerator]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QmlIR::Signal::parameterStringList(const
    #      QV4::Compiler::StringTableGenerator *stringPool) const
    address = self.uglySide.call(
        'ritual_ZNK5QmlIR6Signal19parameterStringListEPKN3QV48Compiler20Str'
        'ingTableGeneratorE',
        self._addressOf(stringPool),
    )
    return QStringList._cuteOwning(address)

  def parameterCount(self) -> int:
    """
    Calls Qt's 'int QmlIR::Signal::parameterCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-signal.html#parameterCount
    """
    #  int QmlIR::Signal::parameterCount() const
    return self.uglySide.call('ritual_ZNK5QmlIR6Signal14parameterCountEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nameIndex.SET
  def _setNameIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QmlIR::Signal::nameIndex'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nameIndex', value, int)
    #  writes the data member int QmlIR::Signal::nameIndex
    self.uglySide.call('ritual_set_5QmlIR6Signal9nameIndex', value)

  @location.SET
  def _setLocation(self, value: QV4.CompiledData.Location) -> None:
    """
    Writes Qt's data member 'QV4::CompiledData::Location
    QmlIR::Signal::location'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QV4.CompiledData.Location):
      raise TypeException('location', value, QV4.CompiledData.Location)
    #  writes the data member QV4::CompiledData::Location
    #      QmlIR::Signal::location
    self.uglySide.call(
        'ritual_set_5QmlIR6Signal8location', self._valueOf(value),
    )

  @next.SET
  def _setNext(self, value: Signal) -> None:
    """
    Writes Qt's data member 'QmlIR::Signal * QmlIR::Signal::next'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Signal, NoneType)):
      raise TypeException('next', value, Signal, NoneType)
    #  writes the data member Signal * QmlIR::Signal::next
    self.uglySide.call(
        'ritual_set_5QmlIR6Signal4next', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Signal:
    """
    Gives a new QmlIR::Signal made by Qt's copy constructor: a C++
    QmlIR::Signal of its own, which Python owns, holding what this one holds.
    """
    return Signal(self)

  def __deepcopy__(self, memo: dict) -> Signal:
    """As '__copy__': C++ copies a QmlIR::Signal whole."""
    return Signal(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QmlIR::Signal::Signal()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-signal.html#Signal
    """
    #  QmlIR::Signal::Signal()
    self._noteCreation(Signal, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN5QmlIR6SignalC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Signal) -> None:
    """
    Notes what was given, for Qt's 'QmlIR::Signal::Signal(const QmlIR::Signal
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-signal.html#Signal

    Parameters
    ----------

    other : Signal
      Passed on as a value: Qt reads the C++ QmlIR::Signal, which stays
      Python's own.
    """
    #  QmlIR::Signal::Signal(const QmlIR::Signal &other)
    self._noteCreation(Signal, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN5QmlIR6SignalC1ERKS0_', self._valueOf(other),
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

  @staticmethod
  def parametersBegin(*__, **_) -> Never:
    """
    Qt's 'PoolList<Parameter>::Iterator QmlIR::Signal::parametersBegin()
    const': the compiler refuses its ritual as it would be written here: no
    template named 'PoolList'; did you mean 'QmlIR::PoolList'?.
    """
    raise NotImplementedError(
        "'QmlIR.Signal.parametersBegin' has no cute function yet. Qt's "
        "'PoolList<Parameter>::Iterator QmlIR::Signal::parametersBegin() "
        "const': the compiler refuses its ritual as it would be written "
        "here: no template named 'PoolList'; did you mean "
        "'QmlIR::PoolList'?.")

  @staticmethod
  def parametersEnd(*__, **_) -> Never:
    """
    Qt's 'PoolList<Parameter>::Iterator QmlIR::Signal::parametersEnd()
    const': the compiler refuses its ritual as it would be written here: no
    template named 'PoolList'; did you mean 'QmlIR::PoolList'?.
    """
    raise NotImplementedError(
        "'QmlIR.Signal.parametersEnd' has no cute function yet. Qt's "
        "'PoolList<Parameter>::Iterator QmlIR::Signal::parametersEnd() "
        "const': the compiler refuses its ritual as it would be written "
        "here: no template named 'PoolList'; did you mean "
        "'QmlIR::PoolList'?.")
