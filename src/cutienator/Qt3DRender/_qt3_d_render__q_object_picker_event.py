"""
Qt3DRender::QObjectPickerEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qobjectpicker_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QObjectPickerEvent to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QObjectPickerEvent(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::QObjectPickerEvent: a plain Python object
  standing in front of one C++ Qt3DRender::QObjectPickerEvent.

  C++ hands a Qt3DRender::QObjectPickerEvent around as a copy, so every C++
  Qt3DRender::QObjectPickerEvent behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::QObjectPickerEvent yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::QObjectPickerEvent that Python can read are attributes, 2 in
  all: 'event', 'viewportNodeId'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QObjectPickerEvent::~QObjectPickerEvent()': the
    destructor: Python removes its C++ Qt3DRender::QObjectPickerEvent by it,
    and has no other use for it.
  - Qt's 'writes the data member QPickEventPtr
    Qt3DRender::QObjectPickerEvent::event': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ Qt3DRender::QObjectPickerEvent is created at the first use, not
    by 'Qt3DRender::QObjectPickerEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::QObjectPickerEvent back gives a copy the
    ritual made for Python, in a new cute Qt3DRender::QObjectPickerEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QObjectPickerEvent'

  #  Qt's '~Qt3DRender::QObjectPickerEvent()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::QObjectPickerEvent behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender18QObjectPickerEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QObjectPickerEvent, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  event = Field()
  viewportNodeId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @event.GET
  def _getEvent(self) -> Optional[Qt3DRender.QPickEvent]:
    """
    Reads Qt's data member 'Qt3DRender::QPickEventPtr
    Qt3DRender::QObjectPickerEvent::event'.
    """
    #  reads the data member QPickEventPtr
    #      Qt3DRender::QObjectPickerEvent::event
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender18QObjectPickerEvent5event',
    )
    return Qt3DRender.QPickEvent._cuteShared(
        address,
        'Qt3DRender',
        'Qt3DRender_QObjectPickerEvent__qsp_Qt3DRender_QPickEvent')

  @viewportNodeId.GET
  def _getViewportNodeId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::QObjectPickerEvent::viewportNodeId' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::QObjectPickerEvent. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::QObjectPickerEvent::viewportNodeId
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender18QObjectPickerEvent14viewportNodeId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @viewportNodeId.SET
  def _setViewportNodeId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::QObjectPickerEvent::viewportNodeId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('viewportNodeId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::QObjectPickerEvent::viewportNodeId
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QObjectPickerEvent14viewportNodeId',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QObjectPickerEvent:
    """
    Gives a new Qt3DRender::QObjectPickerEvent made by Qt's copy constructor:
    a C++ Qt3DRender::QObjectPickerEvent of its own, which Python owns,
    holding what this one holds.
    """
    return QObjectPickerEvent(self)

  def __deepcopy__(self, memo: dict) -> QObjectPickerEvent:
    """As '__copy__': C++ copies a Qt3DRender::QObjectPickerEvent whole."""
    return QObjectPickerEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QObjectPickerEvent::QObjectPickerEvent()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qobjectpickerevent.html
    """
    #  Qt3DRender::QObjectPickerEvent::QObjectPickerEvent()
    self._noteCreation(QObjectPickerEvent, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender18QObjectPickerEventC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QObjectPickerEvent) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QObjectPickerEvent::QObjectPickerEvent(const
    Qt3DRender::QObjectPickerEvent &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qobjectpickerevent.html

    Parameters
    ----------

    other : QObjectPickerEvent
      Passed on as a value: Qt reads the C++ Qt3DRender::QObjectPickerEvent,
      which stays Python's own.
    """
    #  Qt3DRender::QObjectPickerEvent::QObjectPickerEvent(const
    #      Qt3DRender::QObjectPickerEvent &other)
    self._noteCreation(QObjectPickerEvent, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender18QObjectPickerEventC1ERKS0_',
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
