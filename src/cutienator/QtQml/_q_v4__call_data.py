"""
QV4::CallData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4calldata_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::CallData to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class CallData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::CallData: a plain Python object standing in
  front of one C++ QV4::CallData.

  C++ hands a QV4::CallData around as a copy, so every C++ QV4::CallData
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QV4::CallData that has a ritual and that Python can
  call so far, 4 names in all: 'argc', 'setArgc', 'argument', 'HeaderSize'.
  It can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QV4::CallData that Python can read are attributes, 6 in all:
  'function', 'context', 'accumulator', 'thisObject', 'newTarget', '_argc';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::CallData::~CallData()': the destructor: Python removes its C++
    QV4::CallData by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 2 a template.

  What to expect
  --------------

  - The C++ QV4::CallData is created at the first use, not by
    'QV4::CallData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::CallData back gives a copy the ritual made for
    Python, in a new cute QV4::CallData.
  - Each name of Qt's QV4::CallData that has no cute function yet,
    'argValues', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The enums Qt writes inside QV4::CallData, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Offsets(CuteNum):
    """
    The enum 'QV4::CallData::Offsets' of Qt, with the 8 names Qt gives in it.
    """

    Function = Kee[int](0)
    Context = Kee[int](1)
    Accumulator = Kee[int](2)
    This = Kee[int](3)
    NewTarget = Kee[int](4)
    Argc = Kee[int](5)
    LastOffset = Kee[int](5)
    OffsetCount = Kee[int](6)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def HeaderSize() -> int:
    """
    Calls Qt's 'int QV4::CallData::HeaderSize()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-calldata.html#HeaderSize
    """
    #  int QV4::CallData::HeaderSize()
    return Rituals.callFrom('QtQml', 'ritual_ZN3QV48CallData10HeaderSizeEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::CallData'

  #  Qt's '~QV4::CallData()'. Naming it makes this a value class: Python owns
  #  every C++ QV4::CallData behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN3QV48CallDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::CallData, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  function = Field()
  context = Field()
  accumulator = Field()
  thisObject = Field()
  newTarget = Field()
  _argc = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @function.GET
  def _getFunction(self) -> QV4.StaticValue:
    """
    Reads Qt's data member 'QV4::StaticValue QV4::CallData::function' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QV4::CallData. It keeps this object alive while
    it is held.
    """
    #  reads the data member StaticValue QV4::CallData::function
    address = self.uglySide.call('ritual_get_3QV48CallData8function')
    return QV4.StaticValue._cuteInside(address, self)

  @context.GET
  def _getContext(self) -> QV4.StaticValue:
    """
    Reads Qt's data member 'QV4::StaticValue QV4::CallData::context' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QV4::CallData. It keeps this object alive while
    it is held.
    """
    #  reads the data member StaticValue QV4::CallData::context
    address = self.uglySide.call('ritual_get_3QV48CallData7context')
    return QV4.StaticValue._cuteInside(address, self)

  @accumulator.GET
  def _getAccumulator(self) -> QV4.StaticValue:
    """
    Reads Qt's data member 'QV4::StaticValue QV4::CallData::accumulator' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QV4::CallData. It keeps this object alive while
    it is held.
    """
    #  reads the data member StaticValue QV4::CallData::accumulator
    address = self.uglySide.call('ritual_get_3QV48CallData11accumulator')
    return QV4.StaticValue._cuteInside(address, self)

  @thisObject.GET
  def _getThisObject(self) -> QV4.StaticValue:
    """
    Reads Qt's data member 'QV4::StaticValue QV4::CallData::thisObject' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QV4::CallData. It keeps this object alive while
    it is held.
    """
    #  reads the data member StaticValue QV4::CallData::thisObject
    address = self.uglySide.call('ritual_get_3QV48CallData10thisObject')
    return QV4.StaticValue._cuteInside(address, self)

  @newTarget.GET
  def _getNewTarget(self) -> QV4.StaticValue:
    """
    Reads Qt's data member 'QV4::StaticValue QV4::CallData::newTarget' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QV4::CallData. It keeps this object alive while
    it is held.
    """
    #  reads the data member StaticValue QV4::CallData::newTarget
    address = self.uglySide.call('ritual_get_3QV48CallData9newTarget')
    return QV4.StaticValue._cuteInside(address, self)

  @_argc.GET
  def _getArgc(self) -> QV4.StaticValue:
    """
    Reads Qt's data member 'QV4::StaticValue QV4::CallData::_argc' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QV4::CallData. It keeps this object alive while it is held.
    """
    #  reads the data member StaticValue QV4::CallData::_argc
    address = self.uglySide.call('ritual_get_3QV48CallData5_argc')
    return QV4.StaticValue._cuteInside(address, self)

  def argc(self) -> int:
    """
    Calls Qt's 'int QV4::CallData::argc() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-calldata.html#argc
    """
    #  int QV4::CallData::argc() const
    return self.uglySide.call('ritual_ZNK3QV48CallData4argcEv')

  @overload(int)
  def argument(self, i: int) -> int:
    """
    Calls Qt's 'ReturnedValue QV4::CallData::argument(int i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-calldata.html#argument

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  ReturnedValue QV4::CallData::argument(int i) const
    return self.uglySide.call('ritual_ZNK3QV48CallData8argumentEi', i)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @function.SET
  def _setFunction(self, value: QV4.StaticValue) -> None:
    """
    Writes Qt's data member 'QV4::StaticValue QV4::CallData::function'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.StaticValue):
      raise TypeException('function', value, QV4.StaticValue)
    #  writes the data member StaticValue QV4::CallData::function
    self.uglySide.call(
        'ritual_set_3QV48CallData8function', self._valueOf(value),
    )

  @context.SET
  def _setContext(self, value: QV4.StaticValue) -> None:
    """
    Writes Qt's data member 'QV4::StaticValue QV4::CallData::context'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.StaticValue):
      raise TypeException('context', value, QV4.StaticValue)
    #  writes the data member StaticValue QV4::CallData::context
    self.uglySide.call(
        'ritual_set_3QV48CallData7context', self._valueOf(value),
    )

  @accumulator.SET
  def _setAccumulator(self, value: QV4.StaticValue) -> None:
    """
    Writes Qt's data member 'QV4::StaticValue QV4::CallData::accumulator'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.StaticValue):
      raise TypeException('accumulator', value, QV4.StaticValue)
    #  writes the data member StaticValue QV4::CallData::accumulator
    self.uglySide.call(
        'ritual_set_3QV48CallData11accumulator', self._valueOf(value),
    )

  @thisObject.SET
  def _setThisObject(self, value: QV4.StaticValue) -> None:
    """
    Writes Qt's data member 'QV4::StaticValue QV4::CallData::thisObject'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.StaticValue):
      raise TypeException('thisObject', value, QV4.StaticValue)
    #  writes the data member StaticValue QV4::CallData::thisObject
    self.uglySide.call(
        'ritual_set_3QV48CallData10thisObject', self._valueOf(value),
    )

  @newTarget.SET
  def _setNewTarget(self, value: QV4.StaticValue) -> None:
    """
    Writes Qt's data member 'QV4::StaticValue QV4::CallData::newTarget'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.StaticValue):
      raise TypeException('newTarget', value, QV4.StaticValue)
    #  writes the data member StaticValue QV4::CallData::newTarget
    self.uglySide.call(
        'ritual_set_3QV48CallData9newTarget', self._valueOf(value),
    )

  @_argc.SET
  def _setArgc(self, value: QV4.StaticValue) -> None:
    """
    Writes Qt's data member 'QV4::StaticValue QV4::CallData::_argc'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.StaticValue):
      raise TypeException('_argc', value, QV4.StaticValue)
    #  writes the data member StaticValue QV4::CallData::_argc
    self.uglySide.call(
        'ritual_set_3QV48CallData5_argc', self._valueOf(value),
    )

  @overload(int)
  def setArgc(self, argc: int) -> None:
    """
    Calls Qt's 'void QV4::CallData::setArgc(int argc)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-calldata.html#setArgc

    Parameters
    ----------

    argc : int
      Passed on as it is.
    """
    #  void QV4::CallData::setArgc(int argc)
    self.uglySide.call('ritual_ZN3QV48CallData7setArgcEi', argc)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> CallData:
    """
    Gives a new QV4::CallData made by Qt's copy constructor: a C++
    QV4::CallData of its own, which Python owns, holding what this one holds.
    """
    return CallData(self)

  def __deepcopy__(self, memo: dict) -> CallData:
    """As '__copy__': C++ copies a QV4::CallData whole."""
    return CallData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QV4::CallData::CallData()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-calldata.html#CallData
    """
    #  QV4::CallData::CallData()
    self._noteCreation(CallData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV48CallDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: CallData) -> None:
    """
    Notes what was given, for Qt's 'QV4::CallData::CallData(const
    QV4::CallData &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-calldata.html#CallData

    Parameters
    ----------

    other : CallData
      Passed on as a value: Qt reads the C++ QV4::CallData, which stays
      Python's own.
    """
    #  QV4::CallData::CallData(const QV4::CallData &other)
    self._noteCreation(CallData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV48CallDataC1ERKS0_', self._valueOf(other),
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
  def argValues(*__, **_) -> Never:
    """
    Qt's 'QV4::CallData::argValues': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QV4.CallData.argValues' has no cute function yet. Qt's "
        "'QV4::CallData::argValues': a template: a pattern and no single "
        "function.")
