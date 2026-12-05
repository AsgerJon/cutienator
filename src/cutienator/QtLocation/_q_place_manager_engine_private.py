"""
QPlaceManagerEnginePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qplacemanagerengine_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QPlaceManagerEnginePrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlaceManagerEnginePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPlaceManagerEnginePrivate: a plain Python object
  standing in front of one C++ QPlaceManagerEnginePrivate.

  What exists
  -----------

  No function of Qt's QPlaceManagerEnginePrivate yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QPlaceManagerEnginePrivate that Python can read are attributes, 3 in all:
  'managerName', 'managerVersion', 'manager'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  2 of the 3 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QPlaceManagerEnginePrivate is created at the first use, not by
    'QPlaceManagerEnginePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPlaceManagerEnginePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlaceManagerEnginePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlaceManagerEnginePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  managerName = Field()
  managerVersion = Field()
  manager = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @managerName.GET
  def _getManagerName(self) -> str:
    """
    Reads Qt's data member 'QString QPlaceManagerEnginePrivate::managerName'.
    """
    #  reads the data member QString QPlaceManagerEnginePrivate::managerName
    return self.uglySide.call(
        'ritual_get_26QPlaceManagerEnginePrivate11managerName',
    )

  @managerVersion.GET
  def _getManagerVersion(self) -> int:
    """
    Reads Qt's data member 'int QPlaceManagerEnginePrivate::managerVersion'.
    """
    #  reads the data member int QPlaceManagerEnginePrivate::managerVersion
    return self.uglySide.call(
        'ritual_get_26QPlaceManagerEnginePrivate14managerVersion',
    )

  @manager.GET
  def _getManager(self) -> Optional[QPlaceManager]:
    """
    Reads Qt's data member 'QPlaceManager *
    QPlaceManagerEnginePrivate::manager'.
    """
    #  reads the data member QPlaceManager *
    #      QPlaceManagerEnginePrivate::manager
    address = self.uglySide.call(
        'ritual_get_26QPlaceManagerEnginePrivate7manager',
    )
    from . import QPlaceManager
    return QPlaceManager._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @managerName.SET
  def _setManagerName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QPlaceManagerEnginePrivate::managerName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('managerName', value, str)
    #  writes the data member QString QPlaceManagerEnginePrivate::managerName
    self.uglySide.call(
        'ritual_set_26QPlaceManagerEnginePrivate11managerName', value,
    )

  @managerVersion.SET
  def _setManagerVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPlaceManagerEnginePrivate::managerVersion'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('managerVersion', value, int)
    #  writes the data member int QPlaceManagerEnginePrivate::managerVersion
    self.uglySide.call(
        'ritual_set_26QPlaceManagerEnginePrivate14managerVersion', value,
    )

  @manager.SET
  def _setManager(self, value: QPlaceManager) -> None:
    """
    Writes Qt's data member 'QPlaceManager *
    QPlaceManagerEnginePrivate::manager'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QPlaceManager
    if not isinstance(value, (QPlaceManager, NoneType)):
      raise TypeException('manager', value, QPlaceManager, NoneType)
    #  writes the data member QPlaceManager *
    #      QPlaceManagerEnginePrivate::manager
    self.uglySide.call(
        'ritual_set_26QPlaceManagerEnginePrivate7manager',
        self._addressOf(value),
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
    'QPlaceManagerEnginePrivate::QPlaceManagerEnginePrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplacemanagerengineprivate.html
    """
    #  QPlaceManagerEnginePrivate::QPlaceManagerEnginePrivate()
    self._noteCreation(QPlaceManagerEnginePrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN26QPlaceManagerEnginePrivateC1Ev',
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
