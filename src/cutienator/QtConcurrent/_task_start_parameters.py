"""
QtConcurrent::TaskStartParameters binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtConcurrent/qtconcurrentrunbase.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class TaskStartParameters(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtConcurrent::TaskStartParameters: a plain Python
  object standing in front of one C++ QtConcurrent::TaskStartParameters.

  C++ hands a QtConcurrent::TaskStartParameters around as a copy, so every
  C++ QtConcurrent::TaskStartParameters behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QtConcurrent::TaskStartParameters yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QtConcurrent::TaskStartParameters that Python can read are attributes, 2 in
  all: 'threadPool', 'priority'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtConcurrent::TaskStartParameters::~TaskStartParameters()': the
    destructor: Python removes its C++ QtConcurrent::TaskStartParameters by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QtConcurrent::TaskStartParameters is created by
    'QtConcurrent::TaskStartParameters(...)' at once where it is handed a
    cute object, a list, a map or memory, which Qt reads as it is then, as
    C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtConcurrent::TaskStartParameters back gives a copy
    the ritual made for Python, in a new cute
    QtConcurrent::TaskStartParameters.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtConcurrent::TaskStartParameters'

  #  Qt's '~QtConcurrent::TaskStartParameters()'. Naming it makes this a
  #  value class: Python owns every C++ QtConcurrent::TaskStartParameters
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QtConcurrent19TaskStartParametersD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtConcurrent::TaskStartParameters, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  threadPool = Field()
  priority = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @threadPool.GET
  def _getThreadPool(self) -> Optional[QThreadPool]:
    """
    Reads Qt's data member 'QThreadPool *
    QtConcurrent::TaskStartParameters::threadPool'.
    """
    #  reads the data member QThreadPool *
    #      QtConcurrent::TaskStartParameters::threadPool
    address = self.uglySide.call(
        'ritual_get_12QtConcurrent19TaskStartParameters10threadPool',
    )
    from ..QtCore import QThreadPool
    return QThreadPool._cuteAt(address)

  @priority.GET
  def _getPriority(self) -> int:
    """
    Reads Qt's data member 'int QtConcurrent::TaskStartParameters::priority'.
    """
    #  reads the data member int QtConcurrent::TaskStartParameters::priority
    return self.uglySide.call(
        'ritual_get_12QtConcurrent19TaskStartParameters8priority',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @threadPool.SET
  def _setThreadPool(self, value: QThreadPool) -> None:
    """
    Writes Qt's data member 'QThreadPool *
    QtConcurrent::TaskStartParameters::threadPool'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QThreadPool
    if not isinstance(value, (QThreadPool, NoneType)):
      raise TypeException('threadPool', value, QThreadPool, NoneType)
    #  writes the data member QThreadPool *
    #      QtConcurrent::TaskStartParameters::threadPool
    self.uglySide.call(
        'ritual_set_12QtConcurrent19TaskStartParameters10threadPool',
        self._addressOf(value),
    )

  @priority.SET
  def _setPriority(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QtConcurrent::TaskStartParameters::priority'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('priority', value, int)
    #  writes the data member int QtConcurrent::TaskStartParameters::priority
    self.uglySide.call(
        'ritual_set_12QtConcurrent19TaskStartParameters8priority', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> TaskStartParameters:
    """
    Gives a new QtConcurrent::TaskStartParameters made by Qt's copy
    constructor: a C++ QtConcurrent::TaskStartParameters of its own, which
    Python owns, holding what this one holds.
    """
    return TaskStartParameters(self)

  def __deepcopy__(self, memo: dict) -> TaskStartParameters:
    """As '__copy__': C++ copies a QtConcurrent::TaskStartParameters whole."""
    return TaskStartParameters(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtConcurrent::TaskStartParameters::TaskStartParameters()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtconcurrent-taskstartparameters.html
    """
    #  QtConcurrent::TaskStartParameters::TaskStartParameters()
    self._noteCreation(TaskStartParameters, lambda: Rituals.callFrom(
        'QtConcurrent', 'ritual_ZN12QtConcurrent19TaskStartParametersC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: TaskStartParameters) -> None:
    """
    Calls Qt's 'QtConcurrent::TaskStartParameters::TaskStartParameters(const
    QtConcurrent::TaskStartParameters &other)' at once, as C++ does: Qt reads
    what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qtconcurrent-taskstartparameters.html

    Parameters
    ----------

    other : TaskStartParameters
      Passed on as a value: Qt reads the C++
      QtConcurrent::TaskStartParameters, which stays Python's own.
    """
    #  QtConcurrent::TaskStartParameters::TaskStartParameters(const
    #      QtConcurrent::TaskStartParameters &other)
    self._noteCreation(TaskStartParameters, lambda: Rituals.callFrom(
        'QtConcurrent',
        'ritual_ZN12QtConcurrent19TaskStartParametersC1ERKS0_',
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
