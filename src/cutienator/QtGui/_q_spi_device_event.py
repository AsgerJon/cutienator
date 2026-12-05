"""
QSpiDeviceEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSpiDeviceEvent to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QSpiDeviceEvent(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSpiDeviceEvent: a plain Python object standing in
  front of one C++ QSpiDeviceEvent.

  C++ hands a QSpiDeviceEvent around as a copy, so every C++ QSpiDeviceEvent
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSpiDeviceEvent yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QSpiDeviceEvent that Python
  can read are attributes, 7 in all: 'type', 'id', 'hardwareCode',
  'modifiers', 'timestamp', 'text', 'isText'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSpiDeviceEvent::~QSpiDeviceEvent()': the destructor: Python
    removes its C++ QSpiDeviceEvent by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSpiDeviceEvent is created at the first use, not by
    'QSpiDeviceEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSpiDeviceEvent back gives a copy the ritual made for
    Python, in a new cute QSpiDeviceEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSpiDeviceEvent'

  #  Qt's '~QSpiDeviceEvent()'. Naming it makes this a value class: Python
  #  owns every C++ QSpiDeviceEvent behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QSpiDeviceEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSpiDeviceEvent, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  type = Field()
  id = Field()
  hardwareCode = Field()
  modifiers = Field()
  timestamp = Field()
  text = Field()
  isText = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.GET
  def _getType(self) -> int:
    """
    Reads Qt's data member 'unsigned int QSpiDeviceEvent::type'.
    """
    #  reads the data member unsigned int QSpiDeviceEvent::type
    return self.uglySide.call('ritual_get_15QSpiDeviceEvent4type')

  @id.GET
  def _getId(self) -> int:
    """
    Reads Qt's data member 'int QSpiDeviceEvent::id'.
    """
    #  reads the data member int QSpiDeviceEvent::id
    return self.uglySide.call('ritual_get_15QSpiDeviceEvent2id')

  @hardwareCode.GET
  def _getHardwareCode(self) -> int:
    """
    Reads Qt's data member 'int QSpiDeviceEvent::hardwareCode'.
    """
    #  reads the data member int QSpiDeviceEvent::hardwareCode
    return self.uglySide.call('ritual_get_15QSpiDeviceEvent12hardwareCode')

  @modifiers.GET
  def _getModifiers(self) -> int:
    """
    Reads Qt's data member 'int QSpiDeviceEvent::modifiers'.
    """
    #  reads the data member int QSpiDeviceEvent::modifiers
    return self.uglySide.call('ritual_get_15QSpiDeviceEvent9modifiers')

  @timestamp.GET
  def _getTimestamp(self) -> int:
    """
    Reads Qt's data member 'int QSpiDeviceEvent::timestamp'.
    """
    #  reads the data member int QSpiDeviceEvent::timestamp
    return self.uglySide.call('ritual_get_15QSpiDeviceEvent9timestamp')

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QSpiDeviceEvent::text'.
    """
    #  reads the data member QString QSpiDeviceEvent::text
    return self.uglySide.call('ritual_get_15QSpiDeviceEvent4text')

  @isText.GET
  def _getIsText(self) -> bool:
    """
    Reads Qt's data member 'bool QSpiDeviceEvent::isText'.
    """
    #  reads the data member bool QSpiDeviceEvent::isText
    return self.uglySide.call('ritual_get_15QSpiDeviceEvent6isText')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.SET
  def _setType(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int QSpiDeviceEvent::type'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('type', value, int)
    #  writes the data member unsigned int QSpiDeviceEvent::type
    self.uglySide.call('ritual_set_15QSpiDeviceEvent4type', value)

  @id.SET
  def _setId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSpiDeviceEvent::id'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('id', value, int)
    #  writes the data member int QSpiDeviceEvent::id
    self.uglySide.call('ritual_set_15QSpiDeviceEvent2id', value)

  @hardwareCode.SET
  def _setHardwareCode(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSpiDeviceEvent::hardwareCode'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hardwareCode', value, int)
    #  writes the data member int QSpiDeviceEvent::hardwareCode
    self.uglySide.call('ritual_set_15QSpiDeviceEvent12hardwareCode', value)

  @modifiers.SET
  def _setModifiers(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSpiDeviceEvent::modifiers'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('modifiers', value, int)
    #  writes the data member int QSpiDeviceEvent::modifiers
    self.uglySide.call('ritual_set_15QSpiDeviceEvent9modifiers', value)

  @timestamp.SET
  def _setTimestamp(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSpiDeviceEvent::timestamp'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('timestamp', value, int)
    #  writes the data member int QSpiDeviceEvent::timestamp
    self.uglySide.call('ritual_set_15QSpiDeviceEvent9timestamp', value)

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSpiDeviceEvent::text'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QSpiDeviceEvent::text
    self.uglySide.call('ritual_set_15QSpiDeviceEvent4text', value)

  @isText.SET
  def _setIsText(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSpiDeviceEvent::isText'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isText', value, bool)
    #  writes the data member bool QSpiDeviceEvent::isText
    self.uglySide.call('ritual_set_15QSpiDeviceEvent6isText', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSpiDeviceEvent:
    """
    Gives a new QSpiDeviceEvent made by Qt's copy constructor: a C++
    QSpiDeviceEvent of its own, which Python owns, holding what this one
    holds.
    """
    return QSpiDeviceEvent(self)

  def __deepcopy__(self, memo: dict) -> QSpiDeviceEvent:
    """As '__copy__': C++ copies a QSpiDeviceEvent whole."""
    return QSpiDeviceEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSpiDeviceEvent::QSpiDeviceEvent()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qspideviceevent.html#QSpiDeviceEvent
    """
    #  QSpiDeviceEvent::QSpiDeviceEvent()
    self._noteCreation(QSpiDeviceEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN15QSpiDeviceEventC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSpiDeviceEvent) -> None:
    """
    Notes what was given, for Qt's 'QSpiDeviceEvent::QSpiDeviceEvent(const
    QSpiDeviceEvent &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qspideviceevent.html#QSpiDeviceEvent

    Parameters
    ----------

    other : QSpiDeviceEvent
      Passed on as a value: Qt reads the C++ QSpiDeviceEvent, which stays
      Python's own.
    """
    #  QSpiDeviceEvent::QSpiDeviceEvent(const QSpiDeviceEvent &other)
    self._noteCreation(QSpiDeviceEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN15QSpiDeviceEventC1ERKS_', self._valueOf(other),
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
