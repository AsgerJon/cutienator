"""
QSSGAssetImporterPluginInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DAssetImport/6.12.0/QtQuick3DAssetImport/private/qssgassetimportmanager_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGAssetImporterPluginInfo to be private: it declares the class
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
from ..QtCore import QList, QStringList


class QSSGAssetImporterPluginInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGAssetImporterPluginInfo: a plain Python object
  standing in front of one C++ QSSGAssetImporterPluginInfo.

  C++ hands a QSSGAssetImporterPluginInfo around as a copy, so every C++
  QSSGAssetImporterPluginInfo behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QSSGAssetImporterPluginInfo yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGAssetImporterPluginInfo that Python can read are attributes, 6 in all:
  'name', 'inputExtensions', 'outputExtension', 'type', 'importOptions',
  'typeDescription'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGAssetImporterPluginInfo::~QSSGAssetImporterPluginInfo()': the
    destructor: Python removes its C++ QSSGAssetImporterPluginInfo by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QSSGAssetImporterPluginInfo is created at the first use, not by
    'QSSGAssetImporterPluginInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGAssetImporterPluginInfo back gives a copy the
    ritual made for Python, in a new cute QSSGAssetImporterPluginInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGAssetImporterPluginInfo'

  #  Qt's '~QSSGAssetImporterPluginInfo()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGAssetImporterPluginInfo behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QSSGAssetImporterPluginInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGAssetImporterPluginInfo, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  name = Field()
  inputExtensions = Field()
  outputExtension = Field()
  type = Field()
  importOptions = Field()
  typeDescription = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QSSGAssetImporterPluginInfo::name'.
    """
    #  reads the data member QString QSSGAssetImporterPluginInfo::name
    return self.uglySide.call(
        'ritual_get_27QSSGAssetImporterPluginInfo4name',
    )

  @inputExtensions.GET
  def _getInputExtensions(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QSSGAssetImporterPluginInfo::inputExtensions' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGAssetImporterPluginInfo. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList
    #      QSSGAssetImporterPluginInfo::inputExtensions
    address = self.uglySide.call(
        'ritual_get_27QSSGAssetImporterPluginInfo15inputExtensions',
    )
    return QStringList._cuteInside(address, self)

  @outputExtension.GET
  def _getOutputExtension(self) -> str:
    """
    Reads Qt's data member 'QString
    QSSGAssetImporterPluginInfo::outputExtension'.
    """
    #  reads the data member QString
    #      QSSGAssetImporterPluginInfo::outputExtension
    return self.uglySide.call(
        'ritual_get_27QSSGAssetImporterPluginInfo15outputExtension',
    )

  @type.GET
  def _getType(self) -> str:
    """
    Reads Qt's data member 'QString QSSGAssetImporterPluginInfo::type'.
    """
    #  reads the data member QString QSSGAssetImporterPluginInfo::type
    return self.uglySide.call(
        'ritual_get_27QSSGAssetImporterPluginInfo4type',
    )

  @importOptions.GET
  def _getImportOptions(self) -> QJsonObject:
    """
    Reads Qt's data member 'QJsonObject
    QSSGAssetImporterPluginInfo::importOptions' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGAssetImporterPluginInfo. It keeps this object alive while it is held.
    """
    #  reads the data member QJsonObject
    #      QSSGAssetImporterPluginInfo::importOptions
    address = self.uglySide.call(
        'ritual_get_27QSSGAssetImporterPluginInfo13importOptions',
    )
    from ..QtCore import QJsonObject
    return QJsonObject._cuteInside(address, self)

  @typeDescription.GET
  def _getTypeDescription(self) -> str:
    """
    Reads Qt's data member 'QString
    QSSGAssetImporterPluginInfo::typeDescription'.
    """
    #  reads the data member QString
    #      QSSGAssetImporterPluginInfo::typeDescription
    return self.uglySide.call(
        'ritual_get_27QSSGAssetImporterPluginInfo15typeDescription',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSSGAssetImporterPluginInfo::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QSSGAssetImporterPluginInfo::name
    self.uglySide.call(
        'ritual_set_27QSSGAssetImporterPluginInfo4name', value,
    )

  @inputExtensions.SET
  def _setInputExtensions(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QSSGAssetImporterPluginInfo::inputExtensions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('inputExtensions', value, QStringList)
    #  writes the data member QStringList
    #      QSSGAssetImporterPluginInfo::inputExtensions
    self.uglySide.call(
        'ritual_set_27QSSGAssetImporterPluginInfo15inputExtensions',
        self._valueOf(value),
    )

  @outputExtension.SET
  def _setOutputExtension(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QSSGAssetImporterPluginInfo::outputExtension'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('outputExtension', value, str)
    #  writes the data member QString
    #      QSSGAssetImporterPluginInfo::outputExtension
    self.uglySide.call(
        'ritual_set_27QSSGAssetImporterPluginInfo15outputExtension', value,
    )

  @type.SET
  def _setType(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSSGAssetImporterPluginInfo::type'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('type', value, str)
    #  writes the data member QString QSSGAssetImporterPluginInfo::type
    self.uglySide.call(
        'ritual_set_27QSSGAssetImporterPluginInfo4type', value,
    )

  @importOptions.SET
  def _setImportOptions(self, value: QJsonObject) -> None:
    """
    Writes Qt's data member 'QJsonObject
    QSSGAssetImporterPluginInfo::importOptions'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QJsonObject
    if not isinstance(value, QJsonObject):
      raise TypeException('importOptions', value, QJsonObject)
    #  writes the data member QJsonObject
    #      QSSGAssetImporterPluginInfo::importOptions
    self.uglySide.call(
        'ritual_set_27QSSGAssetImporterPluginInfo13importOptions',
        self._valueOf(value),
    )

  @typeDescription.SET
  def _setTypeDescription(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QSSGAssetImporterPluginInfo::typeDescription'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('typeDescription', value, str)
    #  writes the data member QString
    #      QSSGAssetImporterPluginInfo::typeDescription
    self.uglySide.call(
        'ritual_set_27QSSGAssetImporterPluginInfo15typeDescription', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGAssetImporterPluginInfo:
    """
    Gives a new QSSGAssetImporterPluginInfo made by Qt's copy constructor: a
    C++ QSSGAssetImporterPluginInfo of its own, which Python owns, holding
    what this one holds.
    """
    return QSSGAssetImporterPluginInfo(self)

  def __deepcopy__(self, memo: dict) -> QSSGAssetImporterPluginInfo:
    """As '__copy__': C++ copies a QSSGAssetImporterPluginInfo whole."""
    return QSSGAssetImporterPluginInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGAssetImporterPluginInfo::QSSGAssetImporterPluginInfo()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgassetimporterplugininfo.html
    """
    #  QSSGAssetImporterPluginInfo::QSSGAssetImporterPluginInfo()
    self._noteCreation(QSSGAssetImporterPluginInfo, lambda: Rituals.callFrom(
        'QtQuick3DAssetImport', 'ritual_ZN27QSSGAssetImporterPluginInfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGAssetImporterPluginInfo) -> None:
    """
    Notes what was given, for Qt's
    'QSSGAssetImporterPluginInfo::QSSGAssetImporterPluginInfo(const
    QSSGAssetImporterPluginInfo &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgassetimporterplugininfo.html

    Parameters
    ----------

    other : QSSGAssetImporterPluginInfo
      Passed on as a value: Qt reads the C++ QSSGAssetImporterPluginInfo,
      which stays Python's own.
    """
    #  QSSGAssetImporterPluginInfo::QSSGAssetImporterPluginInfo(const
    #      QSSGAssetImporterPluginInfo &other)
    self._noteCreation(QSSGAssetImporterPluginInfo, lambda: Rituals.callFrom(
        'QtQuick3DAssetImport',
        'ritual_ZN27QSSGAssetImporterPluginInfoC1ERKS_',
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


#  Qt's 'QList<QSSGAssetImporterPluginInfo>': the list of
#  QSSGAssetImporterPluginInfo, which 'QList[QSSGAssetImporterPluginInfo]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QSSGAssetImporterPluginInfo.
QList.createSpecialization(
    QSSGAssetImporterPluginInfo, 'value',
    make='ritual_list_make_QSSGAssetImporterPluginInfo',
    add='ritual_list_add_QSSGAssetImporterPluginInfo',
    size='ritual_list_size_QSSGAssetImporterPluginInfo',
    at='ritual_list_at_QSSGAssetImporterPluginInfo',
    drop='ritual_list_drop_QSSGAssetImporterPluginInfo',
)
