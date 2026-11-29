"""
QPulseAudioDevicePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qpulseaudiodevice_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QPulseAudioDevicePrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from . import QAudioDevicePrivate


class QPulseAudioDevicePrivate(QAudioDevicePrivate):
  """
  The cute side of Qt's QPulseAudioDevicePrivate: a plain Python object
  standing in front of one C++ QPulseAudioDevicePrivate.

  It is built on the cute 'QAudioDevicePrivate', as Qt's
  QPulseAudioDevicePrivate is built on Qt's QAudioDevicePrivate, and has
  everything that class has.

  C++ hands a QPulseAudioDevicePrivate around as a copy, so every C++
  QPulseAudioDevicePrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QPulseAudioDevicePrivate yet. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPulseAudioDevicePrivate::~QPulseAudioDevicePrivate()': the
    destructor: Python removes its C++ QPulseAudioDevicePrivate by it, and
    has no other use for it.

  What has no ritual
  ------------------

  1 of the 3 functions Qt declares: 1 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QPulseAudioDevicePrivate is created at the first use, not by
    'QPulseAudioDevicePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPulseAudioDevicePrivate back gives a copy the ritual
    made for Python, in a new cute QPulseAudioDevicePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPulseAudioDevicePrivate'

  #  Qt's '~QPulseAudioDevicePrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QPulseAudioDevicePrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QPulseAudioDevicePrivateD1Ev'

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

  def __copy__(self) -> QPulseAudioDevicePrivate:
    """
    Gives a new QPulseAudioDevicePrivate made by Qt's copy constructor: a C++
    QPulseAudioDevicePrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QPulseAudioDevicePrivate(self)

  def __deepcopy__(self, memo: dict) -> QPulseAudioDevicePrivate:
    """As '__copy__': C++ copies a QPulseAudioDevicePrivate whole."""
    return QPulseAudioDevicePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QPulseAudioDevicePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QPulseAudioDevicePrivate::QPulseAudioDevicePrivate(const
    QPulseAudioDevicePrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpulseaudiodeviceprivate.html

    Parameters
    ----------

    other : QPulseAudioDevicePrivate
      Passed on as a value: Qt reads the C++ QPulseAudioDevicePrivate, which
      stays Python's own.
    """
    #  QPulseAudioDevicePrivate::QPulseAudioDevicePrivate(const
    #      QPulseAudioDevicePrivate &other)
    self._noteCreation(QPulseAudioDevicePrivate, lambda: Rituals.call(
        'ritual_ZN24QPulseAudioDevicePrivateC1ERKS_', self._valueOf(other),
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
