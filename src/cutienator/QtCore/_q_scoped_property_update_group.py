"""
QScopedPropertyUpdateGroup binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qproperty.h, Qt 6.12.0. Changes made here are lost, save '__doc__',
#  '__init__', '_endGroup', '__enter__', '__exit__', 'ELSEWHERE',
#  '__group_end__', '__group_thread__', written by hand on 2026-12-22, and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import threading
import weakref
from typing import TYPE_CHECKING

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional


class QScopedPropertyUpdateGroup(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QScopedPropertyUpdateGroup: a plain Python object
  standing in front of one C++ QScopedPropertyUpdateGroup.

  While it is there, what the bindings of Qt's bindable properties calculate
  is held back, and calculated once as it goes:

    with QScopedPropertyUpdateGroup():
      timer.setInterval(20)
      timer.setSingleShot(True)

  The C++ QScopedPropertyUpdateGroup is made on the line it is written on,
  and removed at the end of the 'with' block, or else as the cute object
  goes. Qt keeps the groups of each thread apart, so one is ended in the
  thread it began in alone; see '_endGroup'. That is written by hand
  (2026-12-22, the ledger's P192): made at the first use before, as others
  are, it was never made, having no function to use.

  What exists
  -----------

  No function of Qt's QScopedPropertyUpdateGroup yet. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScopedPropertyUpdateGroup::~QScopedPropertyUpdateGroup()': the
    destructor: Python removes its C++ QScopedPropertyUpdateGroup by it, and
    has no other use for it.

  What has no ritual
  ------------------

  4 of the 6 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QScopedPropertyUpdateGroup is created by
    'QScopedPropertyUpdateGroup()', at once.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Let go of in another thread than its own, the group never ends: Python
    says so on 'stderr', and the program goes on.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _endGroup(address: int, thread: threading.Thread) -> None:
    """
    Removes the C++ object at an address, which ends the group.

    Raises
    ------

    RuntimeError
      This is another thread than the one the group began in, where Qt
      would read a group that is not there, which ended the program. The
      group stays open.
    """
    if threading.current_thread() is not thread:
      raise RuntimeError(QScopedPropertyUpdateGroup.ELSEWHERE)
    Rituals.callFrom(
        'QtCore', QScopedPropertyUpdateGroup.__delete_ritual__, address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScopedPropertyUpdateGroup'

  #  Qt's '~QScopedPropertyUpdateGroup()'. C++ cannot copy the class, and
  #  nothing of Qt takes one over, so Python owns the C++
  #  QScopedPropertyUpdateGroup behind a cute one a program made, and removes
  #  it by this ritual when the cute object goes.
  __delete_ritual__ = 'ritual_ZN26QScopedPropertyUpdateGroupD1Ev'

  #  What is said of a group ended in another thread.
  ELSEWHERE = ' '.join("""A QScopedPropertyUpdateGroup ends in the thread it
  began in alone, and this is another one. End it there: 'with
  QScopedPropertyUpdateGroup():' does.""".split())

  #  Fallback Variables

  #  Private Variables

  #  What ends the group: called at the end of the 'with' block, or as this
  #  object goes.
  __group_end__ = None  # type: Optional[Any]
  #  The thread the group began in.
  __group_thread__ = None  # type: Optional[threading.Thread]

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

  def __enter__(self) -> QScopedPropertyUpdateGroup:
    """
    Begins a 'with' block: gives this object. The group began as it was
    made.

    Raises
    ------

    RuntimeError
      The block of this object ended before.
    """
    _ = self.uglySide.getAddress()
    return self

  def __exit__(self, *_: Any) -> None:
    """
    Ends the 'with' block and the group with it: what was held back is
    calculated now. An exception of the block goes on.

    Raises
    ------

    RuntimeError
      This is another thread than the one the group began in.
    """
    if threading.current_thread() is not self.__group_thread__:
      raise RuntimeError(self.ELSEWHERE)
    self.uglySide.setEmptied("its 'with' block ended, and the group with it")
    self.__group_end__()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Calls Qt's
    'QScopedPropertyUpdateGroup::QScopedPropertyUpdateGroup()' at once, as
    C++ does: the group begins here.

    Qt's own words:
    https://doc.qt.io/qt-6/qscopedpropertyupdategroup.html
    """
    #  QScopedPropertyUpdateGroup::QScopedPropertyUpdateGroup()
    self._noteCreation(QScopedPropertyUpdateGroup, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN26QScopedPropertyUpdateGroupC1Ev',
    ))
    address = self.uglySide.getAddress()
    self.uglySide.disown()
    self.__group_thread__ = threading.current_thread()
    self.__group_end__ = weakref.finalize(
        self, self._endGroup, address, self.__group_thread__)
    self.__group_end__.atexit = False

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
