"""
QQmlHandlingSignalProfiler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlprofiler_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlHandlingSignalProfiler to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QQmlProfilerHelper

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQmlBoundSignalExpression, QQmlProfiler
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlBoundSignalExpression = WAIT['QQmlBoundSignalExpression']
  QQmlProfiler = WAIT['QQmlProfiler']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlHandlingSignalProfiler(QQmlProfilerHelper):
  """
  The cute side of Qt's QQmlHandlingSignalProfiler: a plain Python object
  standing in front of one C++ QQmlHandlingSignalProfiler.

  It is built on the cute 'QQmlProfilerHelper', as Qt's
  QQmlHandlingSignalProfiler is built on Qt's QQmlProfilerHelper, and has
  everything that class has.

  C++ hands a QQmlHandlingSignalProfiler around as a copy, so every C++
  QQmlHandlingSignalProfiler behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQmlHandlingSignalProfiler yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlHandlingSignalProfiler::~QQmlHandlingSignalProfiler()': the
    destructor: Python removes its C++ QQmlHandlingSignalProfiler by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQmlHandlingSignalProfiler is created at the first use, not by
    'QQmlHandlingSignalProfiler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlHandlingSignalProfiler back gives a copy the
    ritual made for Python, in a new cute QQmlHandlingSignalProfiler.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlHandlingSignalProfiler'

  #  Qt's '~QQmlHandlingSignalProfiler()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlHandlingSignalProfiler behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QQmlHandlingSignalProfilerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlHandlingSignalProfiler:
    """
    Gives a new QQmlHandlingSignalProfiler made by Qt's copy constructor: a
    C++ QQmlHandlingSignalProfiler of its own, which Python owns, holding
    what this one holds.
    """
    return QQmlHandlingSignalProfiler(self)

  def __deepcopy__(self, memo: dict) -> QQmlHandlingSignalProfiler:
    """As '__copy__': C++ copies a QQmlHandlingSignalProfiler whole."""
    return QQmlHandlingSignalProfiler(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQmlProfiler, QQmlBoundSignalExpression)
  @overload(QQmlProfiler, NoneType)
  @overload(NoneType, QQmlBoundSignalExpression)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      profiler: Optional[QQmlProfiler],
      expression: Optional[QQmlBoundSignalExpression],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlHandlingSignalProfiler::QQmlHandlingSignalProfiler(QQmlProfiler
    *profiler, QQmlBoundSignalExpression *expression)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlhandlingsignalprofiler.html

    Parameters
    ----------

    profiler : Optional[QQmlProfiler]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    expression : Optional[QQmlBoundSignalExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlHandlingSignalProfiler::QQmlHandlingSignalProfiler(QQmlProfiler
    #      *profiler, QQmlBoundSignalExpression *expression)
    self._noteCreation(QQmlHandlingSignalProfiler, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN26QQmlHandlingSignalProfilerC1EP12QQmlProfilerP25QQmlBoun'
        'dSignalExpression',
        self._addressOf(profiler), self._addressOf(expression),
    ))

  @overload(THIS)
  def __init__(self, other: QQmlHandlingSignalProfiler) -> None:
    """
    Notes what was given, for Qt's
    'QQmlHandlingSignalProfiler::QQmlHandlingSignalProfiler(const
    QQmlHandlingSignalProfiler &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlhandlingsignalprofiler.html

    Parameters
    ----------

    other : QQmlHandlingSignalProfiler
      Passed on as a value: Qt reads the C++ QQmlHandlingSignalProfiler,
      which stays Python's own.
    """
    #  QQmlHandlingSignalProfiler::QQmlHandlingSignalProfiler(const
    #      QQmlHandlingSignalProfiler &other)
    self._noteCreation(QQmlHandlingSignalProfiler, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN26QQmlHandlingSignalProfilerC1ERKS_',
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
