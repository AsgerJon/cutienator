"""
QDynamicPropertyChangeEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qcoreevent.h, Qt 6.12.0. Changes made here are lost, save 'clone',
#  written by hand on 2026-12-22, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QEvent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QDynamicPropertyChangeEvent(QEvent):
  """
  The cute side of Qt's QDynamicPropertyChangeEvent: a plain Python object
  standing in front of one C++ QDynamicPropertyChangeEvent.

  It is built on the cute 'QEvent', as Qt's QDynamicPropertyChangeEvent is
  built on Qt's QEvent, and has everything that class has.

  C++ hands a QDynamicPropertyChangeEvent around as a copy, so every C++
  QDynamicPropertyChangeEvent behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QDynamicPropertyChangeEvent that has a ritual and
  that Python can call so far, 2 names in all: 'clone', 'propertyName'. It
  can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDynamicPropertyChangeEvent
    &QDynamicPropertyChangeEvent::operator=(const QDynamicPropertyChangeEvent
    &other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QDynamicPropertyChangeEvent::~QDynamicPropertyChangeEvent()': the
    destructor: Python removes its C++ QDynamicPropertyChangeEvent by it, and
    has no other use for it.

  What has no ritual
  ------------------

  2 of the 8 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QDynamicPropertyChangeEvent is created by
    'QDynamicPropertyChangeEvent(...)' at once, as C++ creates it: Qt reads
    what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDynamicPropertyChangeEvent back gives a copy the
    ritual made for Python, in a new cute QDynamicPropertyChangeEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDynamicPropertyChangeEvent'

  #  A C++ QDynamicPropertyChangeEvent Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDynamicPropertyChangeEvent'

  #  Qt's '~QDynamicPropertyChangeEvent()'. Naming it makes this a value
  #  class: Python owns every C++ QDynamicPropertyChangeEvent behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QDynamicPropertyChangeEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def clone(self) -> Optional[QDynamicPropertyChangeEvent]:
    """
    Calls Qt's 'QDynamicPropertyChangeEvent
    *QDynamicPropertyChangeEvent::clone() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdynamicpropertychangeevent.html#clone

    Returns
    -------

    Optional[QDynamicPropertyChangeEvent]
      A new cute object around the copy Qt made, which Python owns.
    """
    #  QDynamicPropertyChangeEvent *QDynamicPropertyChangeEvent::clone()
    #      const
    ritual = 'ritual_ZNK27QDynamicPropertyChangeEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK27QDynamicPropertyChangeEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QDynamicPropertyChangeEvent._cuteOwning(address)

  def propertyName(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QDynamicPropertyChangeEvent::propertyName()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdynamicpropertychangeevent.html#propertyName

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QDynamicPropertyChangeEvent::propertyName() const
    address = self.uglySide.call(
        'ritual_ZNK27QDynamicPropertyChangeEvent12propertyNameEv',
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDynamicPropertyChangeEvent:
    """
    Gives a new QDynamicPropertyChangeEvent made by Qt's copy constructor: a
    C++ QDynamicPropertyChangeEvent of its own, which Python owns, holding
    what this one holds.
    """
    return QDynamicPropertyChangeEvent(self)

  def __deepcopy__(self, memo: dict) -> QDynamicPropertyChangeEvent:
    """As '__copy__': C++ copies a QDynamicPropertyChangeEvent whole."""
    return QDynamicPropertyChangeEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, name: QDynamicPropertyChangeEvent) -> None:
    """
    Calls Qt's
    'QDynamicPropertyChangeEvent::QDynamicPropertyChangeEvent(const
    QDynamicPropertyChangeEvent &a0)' at once, as C++ does: Qt reads what it
    is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qdynamicpropertychangeevent.html

    Parameters
    ----------

    name : QDynamicPropertyChangeEvent
      Passed on as a value: Qt reads the C++ QDynamicPropertyChangeEvent,
      which stays Python's own.
    """
    #  QDynamicPropertyChangeEvent::QDynamicPropertyChangeEvent(const
    #      QDynamicPropertyChangeEvent &a0)
    self._noteCreation(QDynamicPropertyChangeEvent, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN27QDynamicPropertyChangeEventC1ERKS_',
        self._valueOf(name),
    ))
    self._getUglySide()

  @overload(QByteArray)
  def __init__(self, name: QByteArray) -> None:
    """
    Calls Qt's
    'QDynamicPropertyChangeEvent::QDynamicPropertyChangeEvent(const
    QByteArray &name)' at once, as C++ does: Qt reads what it is handed as it
    is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qdynamicpropertychangeevent.html

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  QDynamicPropertyChangeEvent::QDynamicPropertyChangeEvent(const
    #      QByteArray &name)
    self._noteCreation(QDynamicPropertyChangeEvent, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN27QDynamicPropertyChangeEventC1ERK10QByteArray',
        self._valueOf(name),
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
