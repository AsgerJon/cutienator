"""
QV4::Profiling::FunctionCallProfiler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4profiling_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::Profiling::FunctionCallProfiler to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class FunctionCallProfiler(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Profiling::FunctionCallProfiler: a plain Python
  object standing in front of one C++ QV4::Profiling::FunctionCallProfiler.

  What exists
  -----------

  No function of Qt's QV4::Profiling::FunctionCallProfiler yet. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QV4::Profiling::FunctionCallProfiler that Python can read are attributes, 3
  in all: 'profiler', 'function', 'startTime'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Profiling::FunctionCallProfiler::~FunctionCallProfiler()': the
    destructor: Python never removes a C++
    QV4::Profiling::FunctionCallProfiler.

  What has no ritual
  ------------------

  2 of the 4 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QV4::Profiling::FunctionCallProfiler is created at the first use,
    not by 'QV4::Profiling::FunctionCallProfiler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::Profiling::FunctionCallProfiler.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Profiling::FunctionCallProfiler'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Profiling::FunctionCallProfiler, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  profiler = Field()
  function = Field()
  startTime = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @profiler.GET
  def _getProfiler(self) -> Optional[QV4.Profiling.Profiler]:
    """
    Reads Qt's data member 'QV4::Profiling::Profiler *
    QV4::Profiling::FunctionCallProfiler::profiler'.
    """
    #  reads the data member Profiler *
    #      QV4::Profiling::FunctionCallProfiler::profiler
    address = self.uglySide.call(
        'ritual_get_3QV49Profiling20FunctionCallProfiler8profiler',
    )
    return QV4.Profiling.Profiler._cuteAt(address)

  @function.GET
  def _getFunction(self) -> Optional[QV4.Function]:
    """
    Reads Qt's data member 'QV4::Function *
    QV4::Profiling::FunctionCallProfiler::function'.
    """
    #  reads the data member Function *
    #      QV4::Profiling::FunctionCallProfiler::function
    address = self.uglySide.call(
        'ritual_get_3QV49Profiling20FunctionCallProfiler8function',
    )
    return QV4.Function._cuteAt(address)

  @startTime.GET
  def _getStartTime(self) -> int:
    """
    Reads Qt's data member 'qint64
    QV4::Profiling::FunctionCallProfiler::startTime'.
    """
    #  reads the data member qint64
    #      QV4::Profiling::FunctionCallProfiler::startTime
    return self.uglySide.call(
        'ritual_get_3QV49Profiling20FunctionCallProfiler9startTime',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @profiler.SET
  def _setProfiler(self, value: QV4.Profiling.Profiler) -> None:
    """
    Writes Qt's data member 'QV4::Profiling::Profiler *
    QV4::Profiling::FunctionCallProfiler::profiler'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Profiling.Profiler, NoneType)):
      raise TypeException(
          'profiler', value, QV4.Profiling.Profiler, NoneType)
    #  writes the data member Profiler *
    #      QV4::Profiling::FunctionCallProfiler::profiler
    self.uglySide.call(
        'ritual_set_3QV49Profiling20FunctionCallProfiler8profiler',
        self._addressOf(value),
    )

  @function.SET
  def _setFunction(self, value: QV4.Function) -> None:
    """
    Writes Qt's data member 'QV4::Function *
    QV4::Profiling::FunctionCallProfiler::function'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Function, NoneType)):
      raise TypeException('function', value, QV4.Function, NoneType)
    #  writes the data member Function *
    #      QV4::Profiling::FunctionCallProfiler::function
    self.uglySide.call(
        'ritual_set_3QV49Profiling20FunctionCallProfiler8function',
        self._addressOf(value),
    )

  @startTime.SET
  def _setStartTime(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QV4::Profiling::FunctionCallProfiler::startTime'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('startTime', value, int)
    #  writes the data member qint64
    #      QV4::Profiling::FunctionCallProfiler::startTime
    self.uglySide.call(
        'ritual_set_3QV49Profiling20FunctionCallProfiler9startTime', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['QV4.ExecutionEngine'], WAIT['QV4.Function'])
  @overload(WAIT['QV4.ExecutionEngine'], NoneType)
  @overload(NoneType, WAIT['QV4.Function'])
  @overload(NoneType, NoneType)
  def __init__(
      self,
      engine: Optional[QV4.ExecutionEngine],
      f: Optional[QV4.Function],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Profiling::FunctionCallProfiler::FunctionCallProfiler(
    ExecutionEngine *engine, Function *f)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-profiling-functioncallprofiler.html

    Parameters
    ----------

    engine : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    f : Optional[QV4.Function]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QV4::Profiling::FunctionCallProfiler::FunctionCallProfiler(
    #      ExecutionEngine *engine, Function *f)
    self._noteCreation(FunctionCallProfiler, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV49Profiling20FunctionCallProfilerC1EPNS_15ExecutionEng'
        'ineEPNS_8FunctionE',
        self._addressOf(engine), self._addressOf(f),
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
