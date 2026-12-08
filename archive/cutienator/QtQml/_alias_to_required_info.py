"""
AliasToRequiredInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlobjectcreator_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means AliasToRequiredInfo to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class AliasToRequiredInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's AliasToRequiredInfo: a plain Python object standing
  in front of one C++ AliasToRequiredInfo.

  C++ hands a AliasToRequiredInfo around as a copy, so every C++
  AliasToRequiredInfo behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's AliasToRequiredInfo yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's AliasToRequiredInfo that
  Python can read are attributes, 2 in all: 'propertyName', 'fileUrl'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'AliasToRequiredInfo::~AliasToRequiredInfo()': the destructor:
    Python removes its C++ AliasToRequiredInfo by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ AliasToRequiredInfo is created at the first use, not by
    'AliasToRequiredInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a AliasToRequiredInfo back gives a copy the ritual made
    for Python, in a new cute AliasToRequiredInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'AliasToRequiredInfo'

  #  Qt's '~AliasToRequiredInfo()'. Naming it makes this a value class:
  #  Python owns every C++ AliasToRequiredInfo behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19AliasToRequiredInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's AliasToRequiredInfo, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  propertyName = Field()
  fileUrl = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @propertyName.GET
  def _getPropertyName(self) -> str:
    """
    Reads Qt's data member 'QString AliasToRequiredInfo::propertyName'.
    """
    #  reads the data member QString AliasToRequiredInfo::propertyName
    return self.uglySide.call(
        'ritual_get_19AliasToRequiredInfo12propertyName',
    )

  @fileUrl.GET
  def _getFileUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl AliasToRequiredInfo::fileUrl' in place: what
    it gives stands for the member itself, and a change made through it
    changes this AliasToRequiredInfo. It keeps this object alive while it is
    held.
    """
    #  reads the data member QUrl AliasToRequiredInfo::fileUrl
    address = self.uglySide.call('ritual_get_19AliasToRequiredInfo7fileUrl')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @propertyName.SET
  def _setPropertyName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString AliasToRequiredInfo::propertyName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('propertyName', value, str)
    #  writes the data member QString AliasToRequiredInfo::propertyName
    self.uglySide.call(
        'ritual_set_19AliasToRequiredInfo12propertyName', value,
    )

  @fileUrl.SET
  def _setFileUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl AliasToRequiredInfo::fileUrl'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('fileUrl', value, QUrl)
    #  writes the data member QUrl AliasToRequiredInfo::fileUrl
    self.uglySide.call(
        'ritual_set_19AliasToRequiredInfo7fileUrl', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> AliasToRequiredInfo:
    """
    Gives a new AliasToRequiredInfo made by Qt's copy constructor: a C++
    AliasToRequiredInfo of its own, which Python owns, holding what this one
    holds.
    """
    return AliasToRequiredInfo(self)

  def __deepcopy__(self, memo: dict) -> AliasToRequiredInfo:
    """As '__copy__': C++ copies a AliasToRequiredInfo whole."""
    return AliasToRequiredInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'AliasToRequiredInfo::AliasToRequiredInfo()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/aliastorequiredinfo.html#AliasToRequiredInfo
    """
    #  AliasToRequiredInfo::AliasToRequiredInfo()
    self._noteCreation(AliasToRequiredInfo, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN19AliasToRequiredInfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: AliasToRequiredInfo) -> None:
    """
    Notes what was given, for Qt's
    'AliasToRequiredInfo::AliasToRequiredInfo(const AliasToRequiredInfo
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/aliastorequiredinfo.html#AliasToRequiredInfo

    Parameters
    ----------

    other : AliasToRequiredInfo
      Passed on as a value: Qt reads the C++ AliasToRequiredInfo, which stays
      Python's own.
    """
    #  AliasToRequiredInfo::AliasToRequiredInfo(const AliasToRequiredInfo
    #      &other)
    self._noteCreation(AliasToRequiredInfo, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN19AliasToRequiredInfoC1ERKS_',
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


#  Qt's 'QList<AliasToRequiredInfo>': the list of AliasToRequiredInfo, which
#  'QList[AliasToRequiredInfo]' gives. It is made here, so that there is one
#  as soon as there can be a AliasToRequiredInfo.
QList.createSpecialization(
    AliasToRequiredInfo, 'value',
    make='ritual_list_make_AliasToRequiredInfo',
    add='ritual_list_add_AliasToRequiredInfo',
    size='ritual_list_size_AliasToRequiredInfo',
    at='ritual_list_at_AliasToRequiredInfo',
    drop='ritual_list_drop_AliasToRequiredInfo',
)
