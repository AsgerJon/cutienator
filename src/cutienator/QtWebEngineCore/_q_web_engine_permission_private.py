"""
QWebEnginePermissionPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineCore/6.12.0/QtWebEngineCore/private/qwebenginepermission_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QWebEnginePermissionPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QSharedData
from . import QWebEnginePermission


class QWebEnginePermissionPrivate(QSharedData):
  """
  The cute side of Qt's QWebEnginePermissionPrivate: a plain Python object
  standing in front of one C++ QWebEnginePermissionPrivate.

  It is built on the cute 'QSharedData', as Qt's QWebEnginePermissionPrivate
  is built on Qt's QSharedData, and has everything that class has.

  C++ hands a QWebEnginePermissionPrivate around as a copy, so every C++
  QWebEnginePermissionPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QWebEnginePermissionPrivate yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QWebEnginePermissionPrivate that Python can read are attributes, 3 in all:
  'origin', 'permissionType', 'childId'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWebEnginePermissionPrivate::QWebEnginePermissionPrivate(const QUrl
    &a0, QWebEnginePermission::PermissionType a1,
    QtWebEngineCore::ProfileAdapter *a2, int a3, const std::string &a4)':
    names 'std::string', which has no cute class yet.
  - Qt's 'QWebEnginePermissionPrivate::~QWebEnginePermissionPrivate()': the
    destructor: Python removes its C++ QWebEnginePermissionPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QWebEnginePermissionPrivate is created at the first use, not by
    'QWebEnginePermissionPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWebEnginePermissionPrivate back gives a copy the
    ritual made for Python, in a new cute QWebEnginePermissionPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEnginePermissionPrivate'

  #  Qt's '~QWebEnginePermissionPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QWebEnginePermissionPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QWebEnginePermissionPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWebEnginePermissionPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  origin = Field()
  permissionType = Field()
  childId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @origin.GET
  def _getOrigin(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QWebEnginePermissionPrivate::origin' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QWebEnginePermissionPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QUrl QWebEnginePermissionPrivate::origin
    address = self.uglySide.call(
        'ritual_get_27QWebEnginePermissionPrivate6origin',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @permissionType.GET
  def _getPermissionType(self) -> QWebEnginePermission.PermissionType:
    """
    Reads Qt's data member 'QWebEnginePermission::PermissionType
    QWebEnginePermissionPrivate::permissionType'.
    """
    #  reads the data member QWebEnginePermission::PermissionType
    #      QWebEnginePermissionPrivate::permissionType
    return QWebEnginePermission.PermissionType(self.uglySide.call(
        'ritual_get_27QWebEnginePermissionPrivate14permissionType',
    ))

  @childId.GET
  def _getChildId(self) -> int:
    """
    Reads Qt's data member 'int QWebEnginePermissionPrivate::childId'.
    """
    #  reads the data member int QWebEnginePermissionPrivate::childId
    return self.uglySide.call(
        'ritual_get_27QWebEnginePermissionPrivate7childId',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @origin.SET
  def _setOrigin(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QWebEnginePermissionPrivate::origin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('origin', value, QUrl)
    #  writes the data member QUrl QWebEnginePermissionPrivate::origin
    self.uglySide.call(
        'ritual_set_27QWebEnginePermissionPrivate6origin',
        self._valueOf(value),
    )

  @permissionType.SET
  def _setPermissionType(
      self,
      value: QWebEnginePermission.PermissionType,
  ) -> None:
    """
    Writes Qt's data member 'QWebEnginePermission::PermissionType
    QWebEnginePermissionPrivate::permissionType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QWebEnginePermission.PermissionType):
      raise TypeException(
          'permissionType', value, QWebEnginePermission.PermissionType)
    #  writes the data member QWebEnginePermission::PermissionType
    #      QWebEnginePermissionPrivate::permissionType
    self.uglySide.call(
        'ritual_set_27QWebEnginePermissionPrivate14permissionType',
        value.value,
    )

  @childId.SET
  def _setChildId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QWebEnginePermissionPrivate::childId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('childId', value, int)
    #  writes the data member int QWebEnginePermissionPrivate::childId
    self.uglySide.call(
        'ritual_set_27QWebEnginePermissionPrivate7childId', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QWebEnginePermissionPrivate:
    """
    Gives a new QWebEnginePermissionPrivate made by Qt's copy constructor: a
    C++ QWebEnginePermissionPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QWebEnginePermissionPrivate(self)

  def __deepcopy__(self, memo: dict) -> QWebEnginePermissionPrivate:
    """As '__copy__': C++ copies a QWebEnginePermissionPrivate whole."""
    return QWebEnginePermissionPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QWebEnginePermissionPrivate::QWebEnginePermissionPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepermissionprivate.html
    """
    #  QWebEnginePermissionPrivate::QWebEnginePermissionPrivate()
    self._noteCreation(QWebEnginePermissionPrivate, lambda: Rituals.callFrom(
        'QtWebEngineCore', 'ritual_ZN27QWebEnginePermissionPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QWebEnginePermissionPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QWebEnginePermissionPrivate::QWebEnginePermissionPrivate(const
    QWebEnginePermissionPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginepermissionprivate.html

    Parameters
    ----------

    other : QWebEnginePermissionPrivate
      Passed on as a value: Qt reads the C++ QWebEnginePermissionPrivate,
      which stays Python's own.
    """
    #  QWebEnginePermissionPrivate::QWebEnginePermissionPrivate(const
    #      QWebEnginePermissionPrivate &other)
    self._noteCreation(QWebEnginePermissionPrivate, lambda: Rituals.callFrom(
        'QtWebEngineCore', 'ritual_ZN27QWebEnginePermissionPrivateC1ERKS_',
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
