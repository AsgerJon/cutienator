"""
RequiredPropertyInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlobjectcreator_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means RequiredPropertyInfo to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList


class RequiredPropertyInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's RequiredPropertyInfo: a plain Python object standing
  in front of one C++ RequiredPropertyInfo.

  C++ hands a RequiredPropertyInfo around as a copy, so every C++
  RequiredPropertyInfo behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's RequiredPropertyInfo yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's RequiredPropertyInfo
  that Python can read are attributes, 4 in all: 'propertyName', 'fileUrl',
  'location', 'aliasesToRequired'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'RequiredPropertyInfo::~RequiredPropertyInfo()': the destructor:
    Python removes its C++ RequiredPropertyInfo by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ RequiredPropertyInfo is created at the first use, not by
    'RequiredPropertyInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a RequiredPropertyInfo back gives a copy the ritual
    made for Python, in a new cute RequiredPropertyInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'RequiredPropertyInfo'

  #  Qt's '~RequiredPropertyInfo()'. Naming it makes this a value class:
  #  Python owns every C++ RequiredPropertyInfo behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20RequiredPropertyInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's RequiredPropertyInfo, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  propertyName = Field()
  fileUrl = Field()
  location = Field()
  aliasesToRequired = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @propertyName.GET
  def _getPropertyName(self) -> str:
    """
    Reads Qt's data member 'QString RequiredPropertyInfo::propertyName'.
    """
    #  reads the data member QString RequiredPropertyInfo::propertyName
    return self.uglySide.call(
        'ritual_get_20RequiredPropertyInfo12propertyName',
    )

  @fileUrl.GET
  def _getFileUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl RequiredPropertyInfo::fileUrl' in place:
    what it gives stands for the member itself, and a change made through it
    changes this RequiredPropertyInfo. It keeps this object alive while it is
    held.
    """
    #  reads the data member QUrl RequiredPropertyInfo::fileUrl
    address = self.uglySide.call('ritual_get_20RequiredPropertyInfo7fileUrl')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @location.GET
  def _getLocation(self) -> QV4.CompiledData.Location:
    """
    Reads Qt's data member 'QV4::CompiledData::Location
    RequiredPropertyInfo::location' in place: what it gives stands for the
    member itself, and a change made through it changes this
    RequiredPropertyInfo. It keeps this object alive while it is held.
    """
    #  reads the data member QV4::CompiledData::Location
    #      RequiredPropertyInfo::location
    address = self.uglySide.call(
        'ritual_get_20RequiredPropertyInfo8location',
    )
    return QV4.CompiledData.Location._cuteInside(address, self)

  @aliasesToRequired.GET
  def _getAliasesToRequired(self) -> QList[AliasToRequiredInfo]:
    """
    Reads Qt's data member 'QList<AliasToRequiredInfo>
    RequiredPropertyInfo::aliasesToRequired' in place: what it gives stands
    for the member itself, and a change made through it changes this
    RequiredPropertyInfo. It keeps this object alive while it is held.
    """
    #  reads the data member QList<AliasToRequiredInfo>
    #      RequiredPropertyInfo::aliasesToRequired
    address = self.uglySide.call(
        'ritual_get_20RequiredPropertyInfo17aliasesToRequired',
    )
    from . import AliasToRequiredInfo
    return QList[AliasToRequiredInfo]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @propertyName.SET
  def _setPropertyName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString RequiredPropertyInfo::propertyName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('propertyName', value, str)
    #  writes the data member QString RequiredPropertyInfo::propertyName
    self.uglySide.call(
        'ritual_set_20RequiredPropertyInfo12propertyName', value,
    )

  @fileUrl.SET
  def _setFileUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl RequiredPropertyInfo::fileUrl'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('fileUrl', value, QUrl)
    #  writes the data member QUrl RequiredPropertyInfo::fileUrl
    self.uglySide.call(
        'ritual_set_20RequiredPropertyInfo7fileUrl', self._valueOf(value),
    )

  @location.SET
  def _setLocation(self, value: QV4.CompiledData.Location) -> None:
    """
    Writes Qt's data member 'QV4::CompiledData::Location
    RequiredPropertyInfo::location'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QV4.CompiledData.Location):
      raise TypeException('location', value, QV4.CompiledData.Location)
    #  writes the data member QV4::CompiledData::Location
    #      RequiredPropertyInfo::location
    self.uglySide.call(
        'ritual_set_20RequiredPropertyInfo8location', self._valueOf(value),
    )

  @aliasesToRequired.SET
  def _setAliasesToRequired(self, value: QList[AliasToRequiredInfo]) -> None:
    """
    Writes Qt's data member 'QList<AliasToRequiredInfo>
    RequiredPropertyInfo::aliasesToRequired'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import AliasToRequiredInfo
    if isinstance(value, (list, tuple)):
      value = QList[AliasToRequiredInfo](value)
    if not isinstance(value, QList[AliasToRequiredInfo]):
      raise TypeException(
          'aliasesToRequired', value, QList[AliasToRequiredInfo])
    #  writes the data member QList<AliasToRequiredInfo>
    #      RequiredPropertyInfo::aliasesToRequired
    self.uglySide.call(
        'ritual_set_20RequiredPropertyInfo17aliasesToRequired',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> RequiredPropertyInfo:
    """
    Gives a new RequiredPropertyInfo made by Qt's copy constructor: a C++
    RequiredPropertyInfo of its own, which Python owns, holding what this one
    holds.
    """
    return RequiredPropertyInfo(self)

  def __deepcopy__(self, memo: dict) -> RequiredPropertyInfo:
    """As '__copy__': C++ copies a RequiredPropertyInfo whole."""
    return RequiredPropertyInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'RequiredPropertyInfo::RequiredPropertyInfo()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/requiredpropertyinfo.html#RequiredPropertyInfo
    """
    #  RequiredPropertyInfo::RequiredPropertyInfo()
    self._noteCreation(RequiredPropertyInfo, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN20RequiredPropertyInfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: RequiredPropertyInfo) -> None:
    """
    Notes what was given, for Qt's
    'RequiredPropertyInfo::RequiredPropertyInfo(const RequiredPropertyInfo
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/requiredpropertyinfo.html#RequiredPropertyInfo

    Parameters
    ----------

    other : RequiredPropertyInfo
      Passed on as a value: Qt reads the C++ RequiredPropertyInfo, which
      stays Python's own.
    """
    #  RequiredPropertyInfo::RequiredPropertyInfo(const RequiredPropertyInfo
    #      &other)
    self._noteCreation(RequiredPropertyInfo, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN20RequiredPropertyInfoC1ERKS_',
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
