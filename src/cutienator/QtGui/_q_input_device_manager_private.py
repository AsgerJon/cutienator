"""
QInputDeviceManagerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qinputdevicemanager_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QInputDeviceManagerPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import Qt, QObjectPrivate
from . import QInputDeviceManager

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QInputDeviceManagerPrivate(QObjectPrivate):
  """
  The cute side of Qt's QInputDeviceManagerPrivate: a plain Python object
  standing in front of one C++ QInputDeviceManagerPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QInputDeviceManagerPrivate is built on Qt's QObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QInputDeviceManagerPrivate that has a ritual and
  that Python can call so far, 4 names in all: 'q_func', 'get',
  'deviceCount', 'setDeviceCount'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QInputDeviceManagerPrivate that Python
  can read are attributes, 1 in all: 'keyboardModifiers'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QInputDeviceManager *QInputDeviceManagerPrivate::q_func()
    const': takes in Python what 'QInputDeviceManager
    *QInputDeviceManagerPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QInputDeviceManagerPrivate is created at the first use, not by
    'QInputDeviceManagerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QInputDeviceManagerPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QInputDeviceManager)
  @overload(NoneType)
  def get(
      mgr: Optional[QInputDeviceManager],
  ) -> Optional[QInputDeviceManagerPrivate]:
    """
    Calls Qt's 'QInputDeviceManagerPrivate
    *QInputDeviceManagerPrivate::get(QInputDeviceManager *mgr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qinputdevicemanagerprivate.html#get

    Parameters
    ----------

    mgr : Optional[QInputDeviceManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QInputDeviceManagerPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QInputDeviceManagerPrivate
    #      *QInputDeviceManagerPrivate::get(QInputDeviceManager *mgr)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN26QInputDeviceManagerPrivate3getEP19QInputDeviceManager',
        CuteMixin._addressOf(mgr),
    )
    return QInputDeviceManagerPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QInputDeviceManagerPrivate'

  #  A C++ QInputDeviceManagerPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QInputDeviceManagerPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QInputDeviceManagerPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  keyboardModifiers = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @keyboardModifiers.GET
  def _getKeyboardModifiers(self) -> Qt.KeyboardModifiers:
    """
    Reads Qt's data member 'Qt::KeyboardModifiers
    QInputDeviceManagerPrivate::keyboardModifiers'.
    """
    #  reads the data member Qt::KeyboardModifiers
    #      QInputDeviceManagerPrivate::keyboardModifiers
    return Qt.KeyboardModifiers(self.uglySide.call(
        'ritual_get_26QInputDeviceManagerPrivate17keyboardModifiers',
    ))

  @overload(QInputDeviceManager.DeviceType)
  def deviceCount(self, type: QInputDeviceManager.DeviceType) -> int:
    """
    Calls Qt's 'int
    QInputDeviceManagerPrivate::deviceCount(QInputDeviceManager::DeviceType
    type) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qinputdevicemanagerprivate.html#deviceCount

    Parameters
    ----------

    type : QInputDeviceManager.DeviceType
      Passed on as its number.
    """
    #  int QInputDeviceManagerPrivate::deviceCount(QInputDeviceManager::
    #      DeviceType type) const
    return self.uglySide.call(
        'ritual_ZNK26QInputDeviceManagerPrivate11deviceCountEN19QInputDevic'
        'eManager10DeviceTypeE',
        type.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @keyboardModifiers.SET
  def _setKeyboardModifiers(self, value: Qt.KeyboardModifiers) -> None:
    """
    Writes Qt's data member 'Qt::KeyboardModifiers
    QInputDeviceManagerPrivate::keyboardModifiers'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.KeyboardModifiers):
      raise TypeException('keyboardModifiers', value, Qt.KeyboardModifiers)
    #  writes the data member Qt::KeyboardModifiers
    #      QInputDeviceManagerPrivate::keyboardModifiers
    self.uglySide.call(
        'ritual_set_26QInputDeviceManagerPrivate17keyboardModifiers',
        value.value,
    )

  @overload(QInputDeviceManager.DeviceType, int)
  def setDeviceCount(
      self,
      type: QInputDeviceManager.DeviceType,
      count: int,
  ) -> None:
    """
    Calls Qt's 'void
    QInputDeviceManagerPrivate::setDeviceCount(QInputDeviceManager::
    DeviceType type, int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qinputdevicemanagerprivate.html#setDeviceCount

    Parameters
    ----------

    type : QInputDeviceManager.DeviceType
      Passed on as its number.

    count : int
      Passed on as it is.
    """
    #  void QInputDeviceManagerPrivate::setDeviceCount(QInputDeviceManager::
    #      DeviceType type, int count)
    self.uglySide.call(
        'ritual_ZN26QInputDeviceManagerPrivate14setDeviceCountEN19QInputDev'
        'iceManager10DeviceTypeEi',
        type.value, count,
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
    'QInputDeviceManagerPrivate::QInputDeviceManagerPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qinputdevicemanagerprivate.html
    """
    #  QInputDeviceManagerPrivate::QInputDeviceManagerPrivate()
    self._noteCreation(QInputDeviceManagerPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN26QInputDeviceManagerPrivateC1Ev',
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

  def q_func(self) -> Optional[QInputDeviceManager]:
    """
    Calls Qt's 'QInputDeviceManager *QInputDeviceManagerPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qinputdevicemanagerprivate.html#q_func

    Returns
    -------

    Optional[QInputDeviceManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QInputDeviceManager *QInputDeviceManagerPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN26QInputDeviceManagerPrivate6q_funcEv',
    )
    return QInputDeviceManager._cuteAt(address)
