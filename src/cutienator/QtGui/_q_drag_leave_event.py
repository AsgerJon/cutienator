"""
QDragLeaveEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qevent.h,
#  Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from ..QtCore import QEvent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QDragLeaveEvent(QEvent):
  """
  The cute side of Qt's QDragLeaveEvent: a plain Python object standing in
  front of one C++ QDragLeaveEvent.

  It is built on the cute 'QEvent', as Qt's QDragLeaveEvent is built on Qt's
  QEvent, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDragLeaveEvent that has a ritual and that Python
  can call so far, 1 name in all: 'clone'. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDragLeaveEvent &QDragLeaveEvent::operator=(const QDragLeaveEvent
    &other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QDragLeaveEvent::~QDragLeaveEvent()': the destructor: Python never
    removes a C++ QDragLeaveEvent.

  What has no ritual
  ------------------

  2 of the 7 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QDragLeaveEvent is created at the first use, not by
    'QDragLeaveEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDragLeaveEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDragLeaveEvent'

  #  A C++ QDragLeaveEvent Python makes is of a C++ class of ours, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDragLeaveEvent'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def clone(self) -> Optional[QDragLeaveEvent]:
    """
    Calls Qt's 'QDragLeaveEvent *QDragLeaveEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdragleaveevent.html#clone

    Returns
    -------

    Optional[QDragLeaveEvent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDragLeaveEvent *QDragLeaveEvent::clone() const
    ritual = 'ritual_ZNK15QDragLeaveEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QDragLeaveEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QDragLeaveEvent._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QDragLeaveEvent) -> None:
    """
    Notes what was given, for Qt's 'QDragLeaveEvent::QDragLeaveEvent(const
    QDragLeaveEvent &a0)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdragleaveevent.html#QDragLeaveEvent

    Parameters
    ----------

    a0 : QDragLeaveEvent
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QDragLeaveEvent::QDragLeaveEvent(const QDragLeaveEvent &a0)
    self._noteCreation(QDragLeaveEvent, lambda: Rituals.call(
        'ritual_ZN15QDragLeaveEventC1ERKS_', self._addressOf(a0),
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDragLeaveEvent::QDragLeaveEvent()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdragleaveevent.html#QDragLeaveEvent
    """
    #  QDragLeaveEvent::QDragLeaveEvent()
    self._noteCreation(QDragLeaveEvent, lambda: Rituals.call(
        'ritual_ZN15QDragLeaveEventC1Ev',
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
