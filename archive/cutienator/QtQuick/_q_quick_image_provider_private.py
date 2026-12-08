"""
QQuickImageProviderPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickpixmap_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickImageProviderPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtQml import QQmlImageProviderBase


class QQuickImageProviderPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickImageProviderPrivate: a plain Python object
  standing in front of one C++ QQuickImageProviderPrivate.

  C++ hands a QQuickImageProviderPrivate around as a copy, so every C++
  QQuickImageProviderPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQuickImageProviderPrivate yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQuickImageProviderPrivate that Python can read are attributes, 3 in all:
  'type', 'flags', 'isProviderWithOptions'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickImageProviderPrivate::~QQuickImageProviderPrivate()': the
    destructor: Python removes its C++ QQuickImageProviderPrivate by it, and
    has no other use for it.
  - Qt's 'writes the data member QQuickImageProvider::ImageType
    QQuickImageProviderPrivate::type': names the enum
    'QQuickImageProvider::ImageType', whose class cannot be named here.

  What to expect
  --------------

  - The C++ QQuickImageProviderPrivate is created at the first use, not by
    'QQuickImageProviderPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickImageProviderPrivate back gives a copy the
    ritual made for Python, in a new cute QQuickImageProviderPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickImageProviderPrivate'

  #  Qt's '~QQuickImageProviderPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QQuickImageProviderPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QQuickImageProviderPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickImageProviderPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  type = Field()
  flags = Field()
  isProviderWithOptions = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.GET
  def _getType(self) -> QQmlImageProviderBase.ImageType:
    """
    Reads Qt's data member 'QQuickImageProvider::ImageType
    QQuickImageProviderPrivate::type'.
    """
    #  reads the data member QQuickImageProvider::ImageType
    #      QQuickImageProviderPrivate::type
    return QQmlImageProviderBase.ImageType(self.uglySide.call(
        'ritual_get_26QQuickImageProviderPrivate4type',
    ))

  @flags.GET
  def _getFlags(self) -> QQmlImageProviderBase.Flags:
    """
    Reads Qt's data member 'QQuickImageProvider::Flags
    QQuickImageProviderPrivate::flags'.
    """
    #  reads the data member QQuickImageProvider::Flags
    #      QQuickImageProviderPrivate::flags
    return QQmlImageProviderBase.Flags(self.uglySide.call(
        'ritual_get_26QQuickImageProviderPrivate5flags',
    ))

  @isProviderWithOptions.GET
  def _getIsProviderWithOptions(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickImageProviderPrivate::isProviderWithOptions'.
    """
    #  reads the data member bool
    #      QQuickImageProviderPrivate::isProviderWithOptions
    return self.uglySide.call(
        'ritual_get_26QQuickImageProviderPrivate21isProviderWithOptions',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @flags.SET
  def _setFlags(self, value: QQmlImageProviderBase.Flags) -> None:
    """
    Writes Qt's data member 'QQuickImageProvider::Flags
    QQuickImageProviderPrivate::flags'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlImageProviderBase.Flags):
      raise TypeException('flags', value, QQmlImageProviderBase.Flags)
    #  writes the data member QQuickImageProvider::Flags
    #      QQuickImageProviderPrivate::flags
    self.uglySide.call(
        'ritual_set_26QQuickImageProviderPrivate5flags', value.value,
    )

  @isProviderWithOptions.SET
  def _setIsProviderWithOptions(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickImageProviderPrivate::isProviderWithOptions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isProviderWithOptions', value, bool)
    #  writes the data member bool
    #      QQuickImageProviderPrivate::isProviderWithOptions
    self.uglySide.call(
        'ritual_set_26QQuickImageProviderPrivate21isProviderWithOptions',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickImageProviderPrivate:
    """
    Gives a new QQuickImageProviderPrivate made by Qt's copy constructor: a
    C++ QQuickImageProviderPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QQuickImageProviderPrivate(self)

  def __deepcopy__(self, memo: dict) -> QQuickImageProviderPrivate:
    """As '__copy__': C++ copies a QQuickImageProviderPrivate whole."""
    return QQuickImageProviderPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickImageProviderPrivate::QQuickImageProviderPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageproviderprivate.html
    """
    #  QQuickImageProviderPrivate::QQuickImageProviderPrivate()
    self._noteCreation(QQuickImageProviderPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN26QQuickImageProviderPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickImageProviderPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QQuickImageProviderPrivate::QQuickImageProviderPrivate(const
    QQuickImageProviderPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageproviderprivate.html

    Parameters
    ----------

    other : QQuickImageProviderPrivate
      Passed on as a value: Qt reads the C++ QQuickImageProviderPrivate,
      which stays Python's own.
    """
    #  QQuickImageProviderPrivate::QQuickImageProviderPrivate(const
    #      QQuickImageProviderPrivate &other)
    self._noteCreation(QQuickImageProviderPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN26QQuickImageProviderPrivateC1ERKS_',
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
