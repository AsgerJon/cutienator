"""
QV4::Profiling::FunctionCall binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4profiling_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::Profiling::FunctionCall to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class FunctionCall(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Profiling::FunctionCall: a plain Python object
  standing in front of one C++ QV4::Profiling::FunctionCall.

  C++ hands a QV4::Profiling::FunctionCall around as a copy, so every C++
  QV4::Profiling::FunctionCall behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QV4::Profiling::FunctionCall that has a ritual and
  that Python can call so far, 4 names in all: 'swap', 'function',
  'resolveLocation', 'properties'. It can be made from Python, in 3 ways; see
  '__init__'. The data members of Qt's QV4::Profiling::FunctionCall that
  Python can read are attributes, 3 in all: 'm_function', 'm_start', 'm_end';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Profiling::FunctionCall::FunctionCall(FunctionCall &&other)':
    takes a type Python has no way to hand over yet.
  - Qt's 'QV4::Profiling::FunctionCall::~FunctionCall()': the destructor:
    Python removes its C++ QV4::Profiling::FunctionCall by it, and has no
    other use for it.
  - Qt's 'FunctionCall &QV4::Profiling::FunctionCall::operator=(const
    FunctionCall &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'FunctionCall &QV4::Profiling::FunctionCall::operator=(FunctionCall
    &&other)': assignment: Python binds a name and has no operator for it.

  What has no ritual
  ------------------

  1 of the 12 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QV4::Profiling::FunctionCall is created at the first use, not by
    'QV4::Profiling::FunctionCall(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Profiling::FunctionCall back gives a copy the
    ritual made for Python, in a new cute QV4::Profiling::FunctionCall.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Profiling::FunctionCall'

  #  Qt's '~QV4::Profiling::FunctionCall()'. Naming it makes this a value
  #  class: Python owns every C++ QV4::Profiling::FunctionCall behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV49Profiling12FunctionCallD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Profiling::FunctionCall, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_function = Field()
  m_start = Field()
  m_end = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_function.GET
  def _getM_function(self) -> Optional[QV4.Function]:
    """
    Reads Qt's data member 'QV4::Function *
    QV4::Profiling::FunctionCall::m_function'.
    """
    #  reads the data member Function *
    #      QV4::Profiling::FunctionCall::m_function
    address = self.uglySide.call(
        'ritual_get_3QV49Profiling12FunctionCall10m_function',
    )
    return QV4.Function._cuteAt(address)

  @m_start.GET
  def _getM_start(self) -> int:
    """
    Reads Qt's data member 'qint64 QV4::Profiling::FunctionCall::m_start'.
    """
    #  reads the data member qint64 QV4::Profiling::FunctionCall::m_start
    return self.uglySide.call(
        'ritual_get_3QV49Profiling12FunctionCall7m_start',
    )

  @m_end.GET
  def _getM_end(self) -> int:
    """
    Reads Qt's data member 'qint64 QV4::Profiling::FunctionCall::m_end'.
    """
    #  reads the data member qint64 QV4::Profiling::FunctionCall::m_end
    return self.uglySide.call(
        'ritual_get_3QV49Profiling12FunctionCall5m_end',
    )

  def function(self) -> Optional[QV4.Function]:
    """
    Calls Qt's 'Function *QV4::Profiling::FunctionCall::function() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-profiling-functioncall.html#function

    Returns
    -------

    Optional[QV4.Function]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Function *QV4::Profiling::FunctionCall::function() const
    address = self.uglySide.call(
        'ritual_ZNK3QV49Profiling12FunctionCall8functionEv',
    )
    return QV4.Function._cuteAt(address)

  def resolveLocation(self) -> QV4.Profiling.FunctionLocation:
    """
    Calls Qt's 'FunctionLocation
    QV4::Profiling::FunctionCall::resolveLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-profiling-functioncall.html#resolveLocation

    Returns
    -------

    QV4.Profiling.FunctionLocation
      A new cute QV4::Profiling::FunctionLocation around the copy Qt gave
      back. Python owns it.
    """
    #  FunctionLocation QV4::Profiling::FunctionCall::resolveLocation() const
    address = self.uglySide.call(
        'ritual_ZNK3QV49Profiling12FunctionCall15resolveLocationEv',
    )
    return QV4.Profiling.FunctionLocation._cuteOwning(address)

  def properties(self) -> QV4.Profiling.FunctionCallProperties:
    """
    Calls Qt's 'FunctionCallProperties
    QV4::Profiling::FunctionCall::properties() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-profiling-functioncall.html#properties

    Returns
    -------

    QV4.Profiling.FunctionCallProperties
      A new cute QV4::Profiling::FunctionCallProperties around the copy Qt
      gave back. Python owns it.
    """
    #  FunctionCallProperties QV4::Profiling::FunctionCall::properties()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK3QV49Profiling12FunctionCall10propertiesEv',
    )
    return QV4.Profiling.FunctionCallProperties._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_function.SET
  def _setM_function(self, value: QV4.Function) -> None:
    """
    Writes Qt's data member 'QV4::Function *
    QV4::Profiling::FunctionCall::m_function'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Function, NoneType)):
      raise TypeException('m_function', value, QV4.Function, NoneType)
    #  writes the data member Function *
    #      QV4::Profiling::FunctionCall::m_function
    self.uglySide.call(
        'ritual_set_3QV49Profiling12FunctionCall10m_function',
        self._addressOf(value),
    )

  @m_start.SET
  def _setM_start(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QV4::Profiling::FunctionCall::m_start'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_start', value, int)
    #  writes the data member qint64 QV4::Profiling::FunctionCall::m_start
    self.uglySide.call(
        'ritual_set_3QV49Profiling12FunctionCall7m_start', value,
    )

  @m_end.SET
  def _setM_end(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QV4::Profiling::FunctionCall::m_end'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_end', value, int)
    #  writes the data member qint64 QV4::Profiling::FunctionCall::m_end
    self.uglySide.call(
        'ritual_set_3QV49Profiling12FunctionCall5m_end', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> FunctionCall:
    """
    Gives a new QV4::Profiling::FunctionCall made by Qt's copy constructor: a
    C++ QV4::Profiling::FunctionCall of its own, which Python owns, holding
    what this one holds.
    """
    return FunctionCall(self)

  def __deepcopy__(self, memo: dict) -> FunctionCall:
    """As '__copy__': C++ copies a QV4::Profiling::FunctionCall whole."""
    return FunctionCall(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Profiling::FunctionCall::FunctionCall()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-profiling-functioncall.html#FunctionCall
    """
    #  QV4::Profiling::FunctionCall::FunctionCall()
    self._noteCreation(FunctionCall, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV49Profiling12FunctionCallC1Ev',
    ))

  @overload(WAIT['QV4.Function'], int, int)
  @overload(NoneType, int, int)
  def __init__(
      self,
      function: Optional[QV4.Function],
      start: int,
      end: int,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Profiling::FunctionCall::FunctionCall(Function *function, qint64
    start, qint64 end)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-profiling-functioncall.html#FunctionCall

    Parameters
    ----------

    function : Optional[QV4.Function]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  QV4::Profiling::FunctionCall::FunctionCall(Function *function, qint64
    #      start, qint64 end)
    self._noteCreation(FunctionCall, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV49Profiling12FunctionCallC1EPNS_8FunctionExx',
        self._addressOf(function), start, end,
    ))

  @overload(THIS)
  def __init__(self, other: FunctionCall) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Profiling::FunctionCall::FunctionCall(const FunctionCall &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-profiling-functioncall.html#FunctionCall

    Parameters
    ----------

    other : FunctionCall
      Passed on as a value: Qt reads the C++ QV4::Profiling::FunctionCall,
      which stays Python's own.
    """
    #  QV4::Profiling::FunctionCall::FunctionCall(const FunctionCall &other)
    self._noteCreation(FunctionCall, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV49Profiling12FunctionCallC1ERKS1_',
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

  @overload(THIS)
  def swap(self, other: FunctionCall) -> None:
    """
    Calls Qt's 'void QV4::Profiling::FunctionCall::swap(FunctionCall
    &other)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-profiling-functioncall.html#swap

    Parameters
    ----------

    other : FunctionCall
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QV4::Profiling::FunctionCall::swap(FunctionCall &other)
    self.uglySide.call(
        'ritual_ZN3QV49Profiling12FunctionCall4swapERS1_',
        self._addressOf(other),
    )


#  Qt's 'QList<QV4::Profiling::FunctionCall>': the list of
#  QV4::Profiling::FunctionCall, which 'QList[FunctionCall]' gives. It is
#  made here, so that there is one as soon as there can be a
#  QV4::Profiling::FunctionCall.
QList.createSpecialization(
    FunctionCall, 'value',
    make='ritual_list_make_QV4__Profiling__FunctionCall',
    add='ritual_list_add_QV4__Profiling__FunctionCall',
    size='ritual_list_size_QV4__Profiling__FunctionCall',
    at='ritual_list_at_QV4__Profiling__FunctionCall',
    drop='ritual_list_drop_QV4__Profiling__FunctionCall',
)
