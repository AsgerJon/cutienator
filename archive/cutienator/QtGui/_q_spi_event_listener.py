"""
QSpiEventListener binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSpiEventListener to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QSpiEventListener(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSpiEventListener: a plain Python object standing in
  front of one C++ QSpiEventListener.

  C++ hands a QSpiEventListener around as a copy, so every C++
  QSpiEventListener behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSpiEventListener yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QSpiEventListener that
  Python can read are attributes, 2 in all: 'listenerAddress', 'eventName';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSpiEventListener::~QSpiEventListener()': the destructor: Python
    removes its C++ QSpiEventListener by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSpiEventListener is created at the first use, not by
    'QSpiEventListener(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSpiEventListener back gives a copy the ritual made
    for Python, in a new cute QSpiEventListener.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSpiEventListener'

  #  Qt's '~QSpiEventListener()'. Naming it makes this a value class: Python
  #  owns every C++ QSpiEventListener behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QSpiEventListenerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSpiEventListener, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  listenerAddress = Field()
  eventName = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @listenerAddress.GET
  def _getListenerAddress(self) -> str:
    """
    Reads Qt's data member 'QString QSpiEventListener::listenerAddress'.
    """
    #  reads the data member QString QSpiEventListener::listenerAddress
    return self.uglySide.call(
        'ritual_get_17QSpiEventListener15listenerAddress',
    )

  @eventName.GET
  def _getEventName(self) -> str:
    """
    Reads Qt's data member 'QString QSpiEventListener::eventName'.
    """
    #  reads the data member QString QSpiEventListener::eventName
    return self.uglySide.call('ritual_get_17QSpiEventListener9eventName')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @listenerAddress.SET
  def _setListenerAddress(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSpiEventListener::listenerAddress'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('listenerAddress', value, str)
    #  writes the data member QString QSpiEventListener::listenerAddress
    self.uglySide.call(
        'ritual_set_17QSpiEventListener15listenerAddress', value,
    )

  @eventName.SET
  def _setEventName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSpiEventListener::eventName'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('eventName', value, str)
    #  writes the data member QString QSpiEventListener::eventName
    self.uglySide.call('ritual_set_17QSpiEventListener9eventName', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSpiEventListener:
    """
    Gives a new QSpiEventListener made by Qt's copy constructor: a C++
    QSpiEventListener of its own, which Python owns, holding what this one
    holds.
    """
    return QSpiEventListener(self)

  def __deepcopy__(self, memo: dict) -> QSpiEventListener:
    """As '__copy__': C++ copies a QSpiEventListener whole."""
    return QSpiEventListener(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSpiEventListener::QSpiEventListener()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qspieventlistener.html#QSpiEventListener
    """
    #  QSpiEventListener::QSpiEventListener()
    self._noteCreation(QSpiEventListener, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QSpiEventListenerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSpiEventListener) -> None:
    """
    Notes what was given, for Qt's
    'QSpiEventListener::QSpiEventListener(const QSpiEventListener &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qspieventlistener.html#QSpiEventListener

    Parameters
    ----------

    other : QSpiEventListener
      Passed on as a value: Qt reads the C++ QSpiEventListener, which stays
      Python's own.
    """
    #  QSpiEventListener::QSpiEventListener(const QSpiEventListener &other)
    self._noteCreation(QSpiEventListener, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QSpiEventListenerC1ERKS_', self._valueOf(other),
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
