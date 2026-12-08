"""
QGenericUnixThemePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qgenericunixtheme_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QGenericUnixThemePrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QPlatformThemePrivate


class QGenericUnixThemePrivate(QPlatformThemePrivate):
  """
  The cute side of Qt's QGenericUnixThemePrivate: a plain Python object
  standing in front of one C++ QGenericUnixThemePrivate.

  It is built on the cute 'QPlatformThemePrivate', as Qt's
  QGenericUnixThemePrivate is built on Qt's QPlatformThemePrivate, and has
  everything that class has.

  C++ hands a QGenericUnixThemePrivate around as a copy, so every C++
  QGenericUnixThemePrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QGenericUnixThemePrivate yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QGenericUnixThemePrivate that Python can read are attributes, 2 in all:
  'systemFont', 'fixedFont'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGenericUnixThemePrivate::~QGenericUnixThemePrivate()': the
    destructor: Python removes its C++ QGenericUnixThemePrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QGenericUnixThemePrivate is created at the first use, not by
    'QGenericUnixThemePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGenericUnixThemePrivate back gives a copy the ritual
    made for Python, in a new cute QGenericUnixThemePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGenericUnixThemePrivate'

  #  Qt's '~QGenericUnixThemePrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QGenericUnixThemePrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QGenericUnixThemePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGenericUnixThemePrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  systemFont = Field()
  fixedFont = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @systemFont.GET
  def _getSystemFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QGenericUnixThemePrivate::systemFont'.
    """
    #  reads the data member const QFont QGenericUnixThemePrivate::systemFont
    address = self.uglySide.call(
        'ritual_get_24QGenericUnixThemePrivate10systemFont',
    )
    from . import QFont
    return QFont._cuteOwning(address)

  @fixedFont.GET
  def _getFixedFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QGenericUnixThemePrivate::fixedFont' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGenericUnixThemePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QFont QGenericUnixThemePrivate::fixedFont
    address = self.uglySide.call(
        'ritual_get_24QGenericUnixThemePrivate9fixedFont',
    )
    from . import QFont
    return QFont._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fixedFont.SET
  def _setFixedFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QGenericUnixThemePrivate::fixedFont'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QFont
    if not isinstance(value, QFont):
      raise TypeException('fixedFont', value, QFont)
    #  writes the data member QFont QGenericUnixThemePrivate::fixedFont
    self.uglySide.call(
        'ritual_set_24QGenericUnixThemePrivate9fixedFont',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGenericUnixThemePrivate:
    """
    Gives a new QGenericUnixThemePrivate made by Qt's copy constructor: a C++
    QGenericUnixThemePrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QGenericUnixThemePrivate(self)

  def __deepcopy__(self, memo: dict) -> QGenericUnixThemePrivate:
    """As '__copy__': C++ copies a QGenericUnixThemePrivate whole."""
    return QGenericUnixThemePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGenericUnixThemePrivate::QGenericUnixThemePrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgenericunixthemeprivate.html
    """
    #  QGenericUnixThemePrivate::QGenericUnixThemePrivate()
    self._noteCreation(QGenericUnixThemePrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN24QGenericUnixThemePrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGenericUnixThemePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QGenericUnixThemePrivate::QGenericUnixThemePrivate(const
    QGenericUnixThemePrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgenericunixthemeprivate.html

    Parameters
    ----------

    other : QGenericUnixThemePrivate
      Passed on as a value: Qt reads the C++ QGenericUnixThemePrivate, which
      stays Python's own.
    """
    #  QGenericUnixThemePrivate::QGenericUnixThemePrivate(const
    #      QGenericUnixThemePrivate &other)
    self._noteCreation(QGenericUnixThemePrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN24QGenericUnixThemePrivateC1ERKS_',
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
