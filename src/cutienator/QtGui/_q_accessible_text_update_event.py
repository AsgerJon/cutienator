"""
QAccessibleTextUpdateEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qaccessible.h, Qt 6.12.0. Changes made here are lost, save
#  '__init__', written by hand on 2026-12-19 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QAccessibleTextCursorEvent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
  from . import QAccessibleInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAccessibleInterface = WAIT['QAccessibleInterface']
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAccessibleTextUpdateEvent(QAccessibleTextCursorEvent):
  """
  The cute side of Qt's QAccessibleTextUpdateEvent: a plain Python object
  standing in front of one C++ QAccessibleTextUpdateEvent.

  It is built on the cute 'QAccessibleTextCursorEvent', as Qt's
  QAccessibleTextUpdateEvent is built on Qt's QAccessibleTextCursorEvent, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QAccessibleTextUpdateEvent that has a ritual and
  that Python can call so far, 3 names in all: 'textRemoved', 'textInserted',
  'changePosition'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's QAccessibleTextUpdateEvent that Python can read
  are attributes, 3 in all: 'm_position', 'm_oldText', 'm_text'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAccessibleTextUpdateEvent::~QAccessibleTextUpdateEvent()': the
    destructor: Python never removes a C++ QAccessibleTextUpdateEvent.

  What to expect
  --------------

  - The C++ QAccessibleTextUpdateEvent is created at the first use, not by
    'QAccessibleTextUpdateEvent(...)': Python never removes it, and what its
    destructor undoes would last for good. Qt reads what it was handed as
    that is at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAccessibleTextUpdateEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAccessibleTextUpdateEvent'

  #  A C++ QAccessibleTextUpdateEvent Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAccessibleTextUpdateEvent'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAccessibleTextUpdateEvent, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_position = Field()
  m_oldText = Field()
  m_text = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_position.GET
  def _getM_position(self) -> int:
    """
    Reads Qt's data member 'int QAccessibleTextUpdateEvent::m_position'.
    """
    #  reads the data member int QAccessibleTextUpdateEvent::m_position
    return self.uglySide.call(
        'ritual_get_26QAccessibleTextUpdateEvent10m_position',
    )

  @m_oldText.GET
  def _getM_oldText(self) -> str:
    """
    Reads Qt's data member 'QString QAccessibleTextUpdateEvent::m_oldText'.
    """
    #  reads the data member QString QAccessibleTextUpdateEvent::m_oldText
    return self.uglySide.call(
        'ritual_get_26QAccessibleTextUpdateEvent9m_oldText',
    )

  @m_text.GET
  def _getM_text(self) -> str:
    """
    Reads Qt's data member 'QString QAccessibleTextUpdateEvent::m_text'.
    """
    #  reads the data member QString QAccessibleTextUpdateEvent::m_text
    return self.uglySide.call(
        'ritual_get_26QAccessibleTextUpdateEvent6m_text',
    )

  def textRemoved(self) -> str:
    """
    Calls Qt's 'QString QAccessibleTextUpdateEvent::textRemoved() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletextupdateevent.html#textRemoved

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAccessibleTextUpdateEvent::textRemoved() const
    return self.uglySide.call(
        'ritual_ZNK26QAccessibleTextUpdateEvent11textRemovedEv',
    )

  def textInserted(self) -> str:
    """
    Calls Qt's 'QString QAccessibleTextUpdateEvent::textInserted() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletextupdateevent.html#textInserted

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAccessibleTextUpdateEvent::textInserted() const
    return self.uglySide.call(
        'ritual_ZNK26QAccessibleTextUpdateEvent12textInsertedEv',
    )

  def changePosition(self) -> int:
    """
    Calls Qt's 'int QAccessibleTextUpdateEvent::changePosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletextupdateevent.html#changePosition
    """
    #  int QAccessibleTextUpdateEvent::changePosition() const
    return self.uglySide.call(
        'ritual_ZNK26QAccessibleTextUpdateEvent14changePositionEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_position.SET
  def _setM_position(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAccessibleTextUpdateEvent::m_position'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_position', value, int)
    #  writes the data member int QAccessibleTextUpdateEvent::m_position
    self.uglySide.call(
        'ritual_set_26QAccessibleTextUpdateEvent10m_position', value,
    )

  @m_oldText.SET
  def _setM_oldText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAccessibleTextUpdateEvent::m_oldText'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_oldText', value, str)
    #  writes the data member QString QAccessibleTextUpdateEvent::m_oldText
    self.uglySide.call(
        'ritual_set_26QAccessibleTextUpdateEvent9m_oldText', value,
    )

  @m_text.SET
  def _setM_text(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAccessibleTextUpdateEvent::m_text'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_text', value, str)
    #  writes the data member QString QAccessibleTextUpdateEvent::m_text
    self.uglySide.call(
        'ritual_set_26QAccessibleTextUpdateEvent6m_text', value,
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

  @overload(QObject, int, str, str)
  @overload(NoneType, int, str, str)
  def __init__(
      self,
      obj: Optional[QObject],
      position: int,
      oldText: str,
      text: str,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QAccessibleTextUpdateEvent::QAccessibleTextUpdateEvent(QObject *obj, int
    position, const QString &oldText, const QString &text)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletextupdateevent.html

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. Qt goes on reading it, so the object made holds it for as long
      as it lives itself; the program may let go of it.

    position : int
      Passed on as it is.

    oldText : str
      Passed on as it is: a QString is made of it for the call.

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QAccessibleTextUpdateEvent::QAccessibleTextUpdateEvent(QObject *obj,
    #      int position, const QString &oldText, const QString &text)
    self._noteCreation(QAccessibleTextUpdateEvent, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN26QAccessibleTextUpdateEventC1EP7QObjectiRK7QStringS4_',
        self._madeOnAddress(obj), position, oldText, text,
    ))

  @overload(QAccessibleInterface, int, str, str)
  def __init__(
      self,
      iface: Optional[QAccessibleInterface],
      position: int,
      oldText: str,
      text: str,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QAccessibleTextUpdateEvent::QAccessibleTextUpdateEvent(
    QAccessibleInterface *iface, int position, const QString &oldText, const
    QString &text)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletextupdateevent.html

    Parameters
    ----------

    iface : Optional[QAccessibleInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    position : int
      Passed on as it is.

    oldText : str
      Passed on as it is: a QString is made of it for the call.

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QAccessibleTextUpdateEvent::QAccessibleTextUpdateEvent(
    #      QAccessibleInterface *iface, int position, const QString &oldText,
    #      const QString &text)
    self._noteCreation(QAccessibleTextUpdateEvent, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN26QAccessibleTextUpdateEventC1EP20QAccessibleInterfaceiRK'
        '7QStringS4_',
        self._addressOf(iface), position, oldText, text,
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
