"""
QGeoCodingManagerEnginePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qgeocodingmanagerengine_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QGeoCodingManagerEnginePrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QGeoCodingManagerEnginePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGeoCodingManagerEnginePrivate: a plain Python object
  standing in front of one C++ QGeoCodingManagerEnginePrivate.

  What exists
  -----------

  No function of Qt's QGeoCodingManagerEnginePrivate yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QGeoCodingManagerEnginePrivate that Python can read are attributes, 3 in
  all: 'managerName', 'locale', 'managerVersion'; see the section
  'NAMESPACE'.

  What has no ritual
  ------------------

  2 of the 3 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QGeoCodingManagerEnginePrivate is created at the first use, not
    by 'QGeoCodingManagerEnginePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGeoCodingManagerEnginePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoCodingManagerEnginePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoCodingManagerEnginePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  managerName = Field()
  locale = Field()
  managerVersion = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @managerName.GET
  def _getManagerName(self) -> str:
    """
    Reads Qt's data member 'QString
    QGeoCodingManagerEnginePrivate::managerName'.
    """
    #  reads the data member QString
    #      QGeoCodingManagerEnginePrivate::managerName
    return self.uglySide.call(
        'ritual_get_30QGeoCodingManagerEnginePrivate11managerName',
    )

  @locale.GET
  def _getLocale(self) -> QLocale:
    """
    Reads Qt's data member 'QLocale QGeoCodingManagerEnginePrivate::locale'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGeoCodingManagerEnginePrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QLocale QGeoCodingManagerEnginePrivate::locale
    address = self.uglySide.call(
        'ritual_get_30QGeoCodingManagerEnginePrivate6locale',
    )
    from ..QtCore import QLocale
    return QLocale._cuteInside(address, self)

  @managerVersion.GET
  def _getManagerVersion(self) -> int:
    """
    Reads Qt's data member 'int
    QGeoCodingManagerEnginePrivate::managerVersion'.
    """
    #  reads the data member int
    #      QGeoCodingManagerEnginePrivate::managerVersion
    return self.uglySide.call(
        'ritual_get_30QGeoCodingManagerEnginePrivate14managerVersion',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @managerName.SET
  def _setManagerName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QGeoCodingManagerEnginePrivate::managerName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('managerName', value, str)
    #  writes the data member QString
    #      QGeoCodingManagerEnginePrivate::managerName
    self.uglySide.call(
        'ritual_set_30QGeoCodingManagerEnginePrivate11managerName', value,
    )

  @locale.SET
  def _setLocale(self, value: QLocale) -> None:
    """
    Writes Qt's data member 'QLocale QGeoCodingManagerEnginePrivate::locale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QLocale
    if not isinstance(value, QLocale):
      raise TypeException('locale', value, QLocale)
    #  writes the data member QLocale QGeoCodingManagerEnginePrivate::locale
    self.uglySide.call(
        'ritual_set_30QGeoCodingManagerEnginePrivate6locale',
        self._valueOf(value),
    )

  @managerVersion.SET
  def _setManagerVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QGeoCodingManagerEnginePrivate::managerVersion'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('managerVersion', value, int)
    #  writes the data member int
    #      QGeoCodingManagerEnginePrivate::managerVersion
    self.uglySide.call(
        'ritual_set_30QGeoCodingManagerEnginePrivate14managerVersion', value,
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
    'QGeoCodingManagerEnginePrivate::QGeoCodingManagerEnginePrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeocodingmanagerengineprivate.html
    """
    #  QGeoCodingManagerEnginePrivate::QGeoCodingManagerEnginePrivate()
    self._noteCreation(
        QGeoCodingManagerEnginePrivate, lambda: Rituals.callFrom(
            'QtLocation', 'ritual_ZN30QGeoCodingManagerEnginePrivateC1Ev',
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
