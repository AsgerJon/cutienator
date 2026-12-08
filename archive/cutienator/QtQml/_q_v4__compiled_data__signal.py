"""
QV4::CompiledData::Signal binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::CompiledData::Signal to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class Signal(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::CompiledData::Signal: a plain Python object
  standing in front of one C++ QV4::CompiledData::Signal.

  C++ hands a QV4::CompiledData::Signal around as a copy, so every C++
  QV4::CompiledData::Signal behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QV4::CompiledData::Signal that has a ritual and that
  Python can call so far, 5 names in all: 'parameterAt', 'calculateSize',
  'parametersBegin', 'parametersEnd', 'parameterCount'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::CompiledData::Signal that Python can read are attributes, 1 in all:
  'location'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::CompiledData::Signal::~Signal()': the destructor: Python
    removes its C++ QV4::CompiledData::Signal by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QV4::CompiledData::Signal is created at the first use, not by
    'QV4::CompiledData::Signal(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::CompiledData::Signal back gives a copy the
    ritual made for Python, in a new cute QV4::CompiledData::Signal.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int)
  def calculateSize(nParameters: int) -> int:
    """
    Calls Qt's 'int QV4::CompiledData::Signal::calculateSize(int
    nParameters)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-signal.html#calculateSize

    Parameters
    ----------

    nParameters : int
      Passed on as it is.
    """
    #  int QV4::CompiledData::Signal::calculateSize(int nParameters)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV412CompiledData6Signal13calculateSizeEi',
        nParameters,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::CompiledData::Signal'

  #  Qt's '~QV4::CompiledData::Signal()'. Naming it makes this a value class:
  #  Python owns every C++ QV4::CompiledData::Signal behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV412CompiledData6SignalD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::CompiledData::Signal, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  location = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @location.GET
  def _getLocation(self) -> QV4.CompiledData.Location:
    """
    Reads Qt's data member 'QV4::CompiledData::Location
    QV4::CompiledData::Signal::location' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QV4::CompiledData::Signal. It keeps this object alive while it is held.
    """
    #  reads the data member Location QV4::CompiledData::Signal::location
    address = self.uglySide.call(
        'ritual_get_3QV412CompiledData6Signal8location',
    )
    return QV4.CompiledData.Location._cuteInside(address, self)

  @overload(int)
  def parameterAt(self, idx: int) -> Optional[QV4.CompiledData.Parameter]:
    """
    Calls Qt's 'const Parameter *QV4::CompiledData::Signal::parameterAt(int
    idx) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-signal.html#parameterAt

    Parameters
    ----------

    idx : int
      Passed on as it is.

    Returns
    -------

    Optional[QV4.CompiledData.Parameter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const Parameter *QV4::CompiledData::Signal::parameterAt(int idx) const
    address = self.uglySide.call(
        'ritual_ZNK3QV412CompiledData6Signal11parameterAtEi', idx,
    )
    return QV4.CompiledData.Parameter._cuteAt(address)

  def parametersBegin(self) -> Optional[QV4.CompiledData.Parameter]:
    """
    Calls Qt's 'const Parameter *QV4::CompiledData::Signal::parametersBegin()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-signal.html#parametersBegin

    Returns
    -------

    Optional[QV4.CompiledData.Parameter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const Parameter *QV4::CompiledData::Signal::parametersBegin() const
    address = self.uglySide.call(
        'ritual_ZNK3QV412CompiledData6Signal15parametersBeginEv',
    )
    return QV4.CompiledData.Parameter._cuteAt(address)

  def parametersEnd(self) -> Optional[QV4.CompiledData.Parameter]:
    """
    Calls Qt's 'const Parameter *QV4::CompiledData::Signal::parametersEnd()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-signal.html#parametersEnd

    Returns
    -------

    Optional[QV4.CompiledData.Parameter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const Parameter *QV4::CompiledData::Signal::parametersEnd() const
    address = self.uglySide.call(
        'ritual_ZNK3QV412CompiledData6Signal13parametersEndEv',
    )
    return QV4.CompiledData.Parameter._cuteAt(address)

  def parameterCount(self) -> int:
    """
    Calls Qt's 'int QV4::CompiledData::Signal::parameterCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-signal.html#parameterCount
    """
    #  int QV4::CompiledData::Signal::parameterCount() const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData6Signal14parameterCountEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @location.SET
  def _setLocation(self, value: QV4.CompiledData.Location) -> None:
    """
    Writes Qt's data member 'QV4::CompiledData::Location
    QV4::CompiledData::Signal::location'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.CompiledData.Location):
      raise TypeException('location', value, QV4.CompiledData.Location)
    #  writes the data member Location QV4::CompiledData::Signal::location
    self.uglySide.call(
        'ritual_set_3QV412CompiledData6Signal8location',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Signal:
    """
    Gives a new QV4::CompiledData::Signal made by Qt's copy constructor: a
    C++ QV4::CompiledData::Signal of its own, which Python owns, holding what
    this one holds.
    """
    return Signal(self)

  def __deepcopy__(self, memo: dict) -> Signal:
    """As '__copy__': C++ copies a QV4::CompiledData::Signal whole."""
    return Signal(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QV4::CompiledData::Signal::Signal()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-signal.html#Signal
    """
    #  QV4::CompiledData::Signal::Signal()
    self._noteCreation(Signal, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV412CompiledData6SignalC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Signal) -> None:
    """
    Notes what was given, for Qt's 'QV4::CompiledData::Signal::Signal(const
    QV4::CompiledData::Signal &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-signal.html#Signal

    Parameters
    ----------

    other : Signal
      Passed on as a value: Qt reads the C++ QV4::CompiledData::Signal, which
      stays Python's own.
    """
    #  QV4::CompiledData::Signal::Signal(const QV4::CompiledData::Signal
    #      &other)
    self._noteCreation(Signal, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV412CompiledData6SignalC1ERKS1_',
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
