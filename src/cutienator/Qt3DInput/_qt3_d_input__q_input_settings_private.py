"""
Qt3DInput::QInputSettingsPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qinputsettings_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DInput::QInputSettingsPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QMetaObject
from ..Qt3DCore import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QInputSettingsPrivate(Qt3DCore.QComponentPrivate):
  """
  The cute side of Qt's Qt3DInput::QInputSettingsPrivate: a plain Python
  object standing in front of one C++ Qt3DInput::QInputSettingsPrivate.

  It is built on the cute 'Qt3DCore::QComponentPrivate', as Qt's
  Qt3DInput::QInputSettingsPrivate is built on Qt's
  Qt3DCore::QComponentPrivate, and has everything that class has.

  What exists
  -----------

  No function of Qt's Qt3DInput::QInputSettingsPrivate yet. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DInput::QInputSettingsPrivate that Python can read are attributes, 2 in
  all: 'm_eventSource', 'm_connection'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DInput::QInputSettingsPrivate is created at the first use, not
    by 'Qt3DInput::QInputSettingsPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DInput::QInputSettingsPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QInputSettingsPrivate'

  #  A C++ Qt3DInput::QInputSettingsPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DInput_QInputSettingsPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::QInputSettingsPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_eventSource = Field()
  m_connection = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_eventSource.GET
  def _getM_eventSource(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject *
    Qt3DInput::QInputSettingsPrivate::m_eventSource'.
    """
    #  reads the data member QObject *
    #      Qt3DInput::QInputSettingsPrivate::m_eventSource
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput21QInputSettingsPrivate13m_eventSource',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @m_connection.GET
  def _getM_connection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    Qt3DInput::QInputSettingsPrivate::m_connection' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DInput::QInputSettingsPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QMetaObject::Connection
    #      Qt3DInput::QInputSettingsPrivate::m_connection
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput21QInputSettingsPrivate12m_connection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_eventSource.SET
  def _setM_eventSource(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject *
    Qt3DInput::QInputSettingsPrivate::m_eventSource'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('m_eventSource', value, QObject, NoneType)
    #  writes the data member QObject *
    #      Qt3DInput::QInputSettingsPrivate::m_eventSource
    self.uglySide.call(
        'ritual_set_9Qt3DInput21QInputSettingsPrivate13m_eventSource',
        self._addressOf(value, 'QObject'),
    )

  @m_connection.SET
  def _setM_connection(self, value: QMetaObject.Connection) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    Qt3DInput::QInputSettingsPrivate::m_connection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException('m_connection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      Qt3DInput::QInputSettingsPrivate::m_connection
    self.uglySide.call(
        'ritual_set_9Qt3DInput21QInputSettingsPrivate12m_connection',
        self._valueOf(value),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QInputSettingsPrivate::QInputSettingsPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qinputsettingsprivate.html
    """
    #  Qt3DInput::QInputSettingsPrivate::QInputSettingsPrivate()
    self._noteCreation(QInputSettingsPrivate, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput21QInputSettingsPrivateC1Ev',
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
