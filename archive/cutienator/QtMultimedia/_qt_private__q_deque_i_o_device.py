"""
QtPrivate::QDequeIODevice binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qaudio_qiodevice_support_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QtPrivate::QDequeIODevice to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..occult import Rituals
from ..QtCore import QIODevice, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDequeIODevice(QIODevice):
  """
  The cute side of Qt's QtPrivate::QDequeIODevice: a plain Python object
  standing in front of one C++ QtPrivate::QDequeIODevice.

  It is built on the cute 'QIODevice', as Qt's QtPrivate::QDequeIODevice is
  built on Qt's QIODevice, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QtPrivate::QDequeIODevice that has a ritual and that
  Python can call so far, 3 names in all: 'bytesAvailable', 'readData',
  'writeData'. It can be made from Python, in 1 way; see '__init__'.

  What to expect
  --------------

  - The C++ QtPrivate::QDequeIODevice is created at the first use, not by
    'QtPrivate::QDequeIODevice(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtPrivate::QDequeIODevice.
  - Qt tells when it has removed the C++ QtPrivate::QDequeIODevice. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::QDequeIODevice'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def bytesAvailable(self) -> int:
    """
    Calls Qt's 'qint64 QtPrivate::QDequeIODevice::bytesAvailable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qdequeiodevice.html#bytesAvailable
    """
    #  qint64 QtPrivate::QDequeIODevice::bytesAvailable() const
    return self.uglySide.call(
        'ritual_ZNK9QtPrivate14QDequeIODevice14bytesAvailableEv',
    )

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

  @overload()
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QDequeIODevice::QDequeIODevice(QObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qdequeiodevice.html#QDequeIODevice

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QtPrivate::QDequeIODevice::QDequeIODevice(QObject *parent)
    self._noteCreation(QDequeIODevice, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN9QtPrivate14QDequeIODeviceC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  @overload(object, int)
  def readData(self, data: object, maxlen: int) -> int:
    """
    Calls Qt's 'qint64 QtPrivate::QDequeIODevice::readData(char *data, qint64
    maxlen)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qdequeiodevice.html#readData

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    maxlen : int
      Passed on as it is.
    """
    #  qint64 QtPrivate::QDequeIODevice::readData(char *data, qint64 maxlen)
    data = self._memoryOf(data, ctypes.c_char, True)
    return self.uglySide.call(
        'ritual_ZN9QtPrivate14QDequeIODevice8readDataEPcx', data[0], maxlen,
    )

  @overload(bytes)
  def writeData(self, data: bytes) -> int:
    """
    Calls Qt's 'qint64 QtPrivate::QDequeIODevice::writeData(const char *data,
    qint64 len)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qdequeiodevice.html#writeData

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  qint64 QtPrivate::QDequeIODevice::writeData(const char *data, qint64
    #      len)
    return self.uglySide.call(
        'ritual_ZN9QtPrivate14QDequeIODevice9writeDataEPKcx',
        data, len(data),
    )
