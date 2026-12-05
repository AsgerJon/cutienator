"""
Qt3DInput::QKeyboardDevicePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qkeyboarddevice_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DInput::QKeyboardDevicePrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QStringList
from . import Qt3DInput

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QKeyboardDevicePrivate(Qt3DInput.QAbstractPhysicalDevicePrivate):
  """
  The cute side of Qt's Qt3DInput::QKeyboardDevicePrivate: a plain Python
  object standing in front of one C++ Qt3DInput::QKeyboardDevicePrivate.

  It is built on the cute 'Qt3DInput::QAbstractPhysicalDevicePrivate', as
  Qt's Qt3DInput::QKeyboardDevicePrivate is built on Qt's
  Qt3DInput::QAbstractPhysicalDevicePrivate, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's Qt3DInput::QKeyboardDevicePrivate that has a ritual
  and that Python can call so far, 1 name in all: 'q_func'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DInput::QKeyboardDevicePrivate that Python can read are attributes, 2 in
  all: 'm_activeInput', 'm_keyNames'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QKeyboardDevice *Qt3DInput::QKeyboardDevicePrivate::q_func()
    const': takes in Python what 'QKeyboardDevice
    *Qt3DInput::QKeyboardDevicePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DInput::QKeyboardDevicePrivate is created at the first use,
    not by 'Qt3DInput::QKeyboardDevicePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DInput::QKeyboardDevicePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QKeyboardDevicePrivate'

  #  A C++ Qt3DInput::QKeyboardDevicePrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DInput_QKeyboardDevicePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::QKeyboardDevicePrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_activeInput = Field()
  m_keyNames = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_activeInput.GET
  def _getM_activeInput(self) -> Optional[Qt3DInput.QKeyboardHandler]:
    """
    Reads Qt's data member 'Qt3DInput::QKeyboardHandler *
    Qt3DInput::QKeyboardDevicePrivate::m_activeInput'.
    """
    #  reads the data member QKeyboardHandler *
    #      Qt3DInput::QKeyboardDevicePrivate::m_activeInput
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput22QKeyboardDevicePrivate13m_activeInput',
    )
    return Qt3DInput.QKeyboardHandler._cuteAt(address)

  @m_keyNames.GET
  def _getM_keyNames(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    Qt3DInput::QKeyboardDevicePrivate::m_keyNames' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DInput::QKeyboardDevicePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QStringList
    #      Qt3DInput::QKeyboardDevicePrivate::m_keyNames
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput22QKeyboardDevicePrivate10m_keyNames',
    )
    return QStringList._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_activeInput.SET
  def _setM_activeInput(self, value: Qt3DInput.QKeyboardHandler) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QKeyboardHandler *
    Qt3DInput::QKeyboardDevicePrivate::m_activeInput'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QKeyboardHandler, NoneType)):
      raise TypeException(
          'm_activeInput', value, Qt3DInput.QKeyboardHandler, NoneType)
    #  writes the data member QKeyboardHandler *
    #      Qt3DInput::QKeyboardDevicePrivate::m_activeInput
    self.uglySide.call(
        'ritual_set_9Qt3DInput22QKeyboardDevicePrivate13m_activeInput',
        self._addressOf(value),
    )

  @m_keyNames.SET
  def _setM_keyNames(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    Qt3DInput::QKeyboardDevicePrivate::m_keyNames'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_keyNames', value, QStringList)
    #  writes the data member QStringList
    #      Qt3DInput::QKeyboardDevicePrivate::m_keyNames
    self.uglySide.call(
        'ritual_set_9Qt3DInput22QKeyboardDevicePrivate10m_keyNames',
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
    'Qt3DInput::QKeyboardDevicePrivate::QKeyboardDevicePrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qkeyboarddeviceprivate.html
    """
    #  Qt3DInput::QKeyboardDevicePrivate::QKeyboardDevicePrivate()
    self._noteCreation(QKeyboardDevicePrivate, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput22QKeyboardDevicePrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DInput.QKeyboardDevice]:
    """
    Calls Qt's 'QKeyboardDevice
    *Qt3DInput::QKeyboardDevicePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qkeyboarddeviceprivate.html#q_func

    Returns
    -------

    Optional[Qt3DInput.QKeyboardDevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QKeyboardDevice *Qt3DInput::QKeyboardDevicePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN9Qt3DInput22QKeyboardDevicePrivate6q_funcEv',
    )
    return Qt3DInput.QKeyboardDevice._cuteAt(address)
