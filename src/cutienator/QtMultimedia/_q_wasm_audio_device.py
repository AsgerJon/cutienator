"""
QWasmAudioDevice binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qwasmaudiodevice_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QWasmAudioDevice to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from . import QAudioDevice, QAudioDevicePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWasmAudioDevice(QAudioDevicePrivate):
  """
  The cute side of Qt's QWasmAudioDevice: a plain Python object standing in
  front of one C++ QWasmAudioDevice.

  It is built on the cute 'QAudioDevicePrivate', as Qt's QWasmAudioDevice is
  built on Qt's QAudioDevicePrivate, and has everything that class has.

  C++ hands a QWasmAudioDevice around as a copy, so every C++
  QWasmAudioDevice behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QWasmAudioDevice yet. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWasmAudioDevice::~QWasmAudioDevice()': the destructor: Python
    removes its C++ QWasmAudioDevice by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QWasmAudioDevice is created at the first use, not by
    'QWasmAudioDevice(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWasmAudioDevice back gives a copy the ritual made
    for Python, in a new cute QWasmAudioDevice.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWasmAudioDevice'

  #  Qt's '~QWasmAudioDevice()'. Naming it makes this a value class: Python
  #  owns every C++ QWasmAudioDevice behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QWasmAudioDeviceD1Ev'

  #  Fallback Variables

  #  Private Variables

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

  def __copy__(self) -> QWasmAudioDevice:
    """
    Gives a new QWasmAudioDevice made by Qt's copy constructor: a C++
    QWasmAudioDevice of its own, which Python owns, holding what this one
    holds.
    """
    return QWasmAudioDevice(self)

  def __deepcopy__(self, memo: dict) -> QWasmAudioDevice:
    """As '__copy__': C++ copies a QWasmAudioDevice whole."""
    return QWasmAudioDevice(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, str, bool, QAudioDevice.Mode)
  @overload(str, NoneType, bool, QAudioDevice.Mode)
  @overload(NoneType, str, bool, QAudioDevice.Mode)
  @overload(NoneType, NoneType, bool, QAudioDevice.Mode)
  def __init__(
      self,
      device: Optional[str],
      description: Optional[str],
      isDefault: bool,
      mode: QAudioDevice.Mode,
  ) -> None:
    """
    Notes what was given, for Qt's 'QWasmAudioDevice::QWasmAudioDevice(const
    char *device, const char *description, bool isDefault, QAudioDevice::Mode
    mode)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwasmaudiodevice.html#QWasmAudioDevice

    Parameters
    ----------

    device : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    description : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    isDefault : bool
      Passed on as it is.

    mode : QAudioDevice.Mode
      Passed on as its number.
    """
    #  QWasmAudioDevice::QWasmAudioDevice(const char *device, const char
    #      *description, bool isDefault, QAudioDevice::Mode mode)
    self._noteCreation(QWasmAudioDevice, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN16QWasmAudioDeviceC1EPKcS1_bN12QAudioDevice4ModeE',
        self._bytesOf(device), self._bytesOf(description), isDefault,
        mode.value,
    ))

  @overload(THIS)
  def __init__(self, other: QWasmAudioDevice) -> None:
    """
    Notes what was given, for Qt's 'QWasmAudioDevice::QWasmAudioDevice(const
    QWasmAudioDevice &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwasmaudiodevice.html#QWasmAudioDevice

    Parameters
    ----------

    other : QWasmAudioDevice
      Passed on as a value: Qt reads the C++ QWasmAudioDevice, which stays
      Python's own.
    """
    #  QWasmAudioDevice::QWasmAudioDevice(const QWasmAudioDevice &other)
    self._noteCreation(QWasmAudioDevice, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN16QWasmAudioDeviceC1ERKS_',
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
