"""
QnxAudioDeviceInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qqnxaudiodevice_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QnxAudioDeviceInfo to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from . import QAudioDevicePrivate


class QnxAudioDeviceInfo(QAudioDevicePrivate):
  """
  The cute side of Qt's QnxAudioDeviceInfo: a plain Python object standing in
  front of one C++ QnxAudioDeviceInfo.

  It is built on the cute 'QAudioDevicePrivate', as Qt's QnxAudioDeviceInfo
  is built on Qt's QAudioDevicePrivate, and has everything that class has.

  C++ hands a QnxAudioDeviceInfo around as a copy, so every C++
  QnxAudioDeviceInfo behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QnxAudioDeviceInfo yet. It can be made from Python, in
  1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QnxAudioDeviceInfo::~QnxAudioDeviceInfo()': the destructor: Python
    removes its C++ QnxAudioDeviceInfo by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 4 functions Qt declares: 2 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QnxAudioDeviceInfo is created at the first use, not by
    'QnxAudioDeviceInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QnxAudioDeviceInfo back gives a copy the ritual made
    for Python, in a new cute QnxAudioDeviceInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QnxAudioDeviceInfo'

  #  Qt's '~QnxAudioDeviceInfo()'. Naming it makes this a value class: Python
  #  owns every C++ QnxAudioDeviceInfo behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QnxAudioDeviceInfoD1Ev'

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

  def __copy__(self) -> QnxAudioDeviceInfo:
    """
    Gives a new QnxAudioDeviceInfo made by Qt's copy constructor: a C++
    QnxAudioDeviceInfo of its own, which Python owns, holding what this one
    holds.
    """
    return QnxAudioDeviceInfo(self)

  def __deepcopy__(self, memo: dict) -> QnxAudioDeviceInfo:
    """As '__copy__': C++ copies a QnxAudioDeviceInfo whole."""
    return QnxAudioDeviceInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QnxAudioDeviceInfo) -> None:
    """
    Notes what was given, for Qt's
    'QnxAudioDeviceInfo::QnxAudioDeviceInfo(const QnxAudioDeviceInfo
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnxaudiodeviceinfo.html#QnxAudioDeviceInfo

    Parameters
    ----------

    other : QnxAudioDeviceInfo
      Passed on as a value: Qt reads the C++ QnxAudioDeviceInfo, which stays
      Python's own.
    """
    #  QnxAudioDeviceInfo::QnxAudioDeviceInfo(const QnxAudioDeviceInfo
    #      &other)
    self._noteCreation(QnxAudioDeviceInfo, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN18QnxAudioDeviceInfoC1ERKS_',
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
