"""
QUtf8BaseTraitsNoAscii binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qstringconverter_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QUtf8BaseTraitsNoAscii to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from . import QUtf8BaseTraits


class QUtf8BaseTraitsNoAscii(QUtf8BaseTraits):
  """
  The cute side of Qt's QUtf8BaseTraitsNoAscii: a plain Python object
  standing in front of one C++ QUtf8BaseTraitsNoAscii.

  It is built on the cute 'QUtf8BaseTraits', as Qt's QUtf8BaseTraitsNoAscii
  is built on Qt's QUtf8BaseTraits, and has everything that class has.

  C++ hands a QUtf8BaseTraitsNoAscii around as a copy, so every C++
  QUtf8BaseTraitsNoAscii behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QUtf8BaseTraitsNoAscii yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QUtf8BaseTraitsNoAscii::~QUtf8BaseTraitsNoAscii()': the destructor:
    Python removes its C++ QUtf8BaseTraitsNoAscii by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QUtf8BaseTraitsNoAscii is created at the first use, not by
    'QUtf8BaseTraitsNoAscii(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QUtf8BaseTraitsNoAscii back gives a copy the ritual
    made for Python, in a new cute QUtf8BaseTraitsNoAscii.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QUtf8BaseTraitsNoAscii'

  #  Qt's '~QUtf8BaseTraitsNoAscii()'. Naming it makes this a value class:
  #  Python owns every C++ QUtf8BaseTraitsNoAscii behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QUtf8BaseTraitsNoAsciiD1Ev'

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

  def __copy__(self) -> QUtf8BaseTraitsNoAscii:
    """
    Gives a new QUtf8BaseTraitsNoAscii made by Qt's copy constructor: a C++
    QUtf8BaseTraitsNoAscii of its own, which Python owns, holding what this
    one holds.
    """
    return QUtf8BaseTraitsNoAscii(self)

  def __deepcopy__(self, memo: dict) -> QUtf8BaseTraitsNoAscii:
    """As '__copy__': C++ copies a QUtf8BaseTraitsNoAscii whole."""
    return QUtf8BaseTraitsNoAscii(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QUtf8BaseTraitsNoAscii::QUtf8BaseTraitsNoAscii()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qutf8basetraitsnoascii.html#QUtf8BaseTraitsNoAscii
    """
    #  QUtf8BaseTraitsNoAscii::QUtf8BaseTraitsNoAscii()
    self._noteCreation(QUtf8BaseTraitsNoAscii, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN22QUtf8BaseTraitsNoAsciiC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QUtf8BaseTraitsNoAscii) -> None:
    """
    Notes what was given, for Qt's
    'QUtf8BaseTraitsNoAscii::QUtf8BaseTraitsNoAscii(const
    QUtf8BaseTraitsNoAscii &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qutf8basetraitsnoascii.html#QUtf8BaseTraitsNoAscii

    Parameters
    ----------

    other : QUtf8BaseTraitsNoAscii
      Passed on as a value: Qt reads the C++ QUtf8BaseTraitsNoAscii, which
      stays Python's own.
    """
    #  QUtf8BaseTraitsNoAscii::QUtf8BaseTraitsNoAscii(const
    #      QUtf8BaseTraitsNoAscii &other)
    self._noteCreation(QUtf8BaseTraitsNoAscii, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN22QUtf8BaseTraitsNoAsciiC1ERKS_',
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
