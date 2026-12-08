"""
QQmlTypeLoaderConfiguredData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmltypeloaderdata_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlTypeLoaderConfiguredData to be private: it declares the class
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
from ..QtCore import QList, QStringList
from . import QV4


class QQmlTypeLoaderConfiguredData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlTypeLoaderConfiguredData: a plain Python object
  standing in front of one C++ QQmlTypeLoaderConfiguredData.

  What exists
  -----------

  No function of Qt's QQmlTypeLoaderConfiguredData yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlTypeLoaderConfiguredData that Python can read are attributes, 6 in all:
  'importPaths', 'pluginPaths', 'urlInterceptors', 'diskCacheOptions',
  'isDebugging', 'initialized'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  4 of the 5 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QQmlTypeLoaderConfiguredData is created at the first use, not by
    'QQmlTypeLoaderConfiguredData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlTypeLoaderConfiguredData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlTypeLoaderConfiguredData'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlTypeLoaderConfiguredData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  importPaths = Field()
  pluginPaths = Field()
  urlInterceptors = Field()
  diskCacheOptions = Field()
  isDebugging = Field()
  initialized = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @importPaths.GET
  def _getImportPaths(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QQmlTypeLoaderConfiguredData::importPaths' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlTypeLoaderConfiguredData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QStringList
    #      QQmlTypeLoaderConfiguredData::importPaths
    address = self.uglySide.call(
        'ritual_get_28QQmlTypeLoaderConfiguredData11importPaths',
    )
    return QStringList._cuteInside(address, self)

  @pluginPaths.GET
  def _getPluginPaths(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QQmlTypeLoaderConfiguredData::pluginPaths' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlTypeLoaderConfiguredData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QStringList
    #      QQmlTypeLoaderConfiguredData::pluginPaths
    address = self.uglySide.call(
        'ritual_get_28QQmlTypeLoaderConfiguredData11pluginPaths',
    )
    return QStringList._cuteInside(address, self)

  @urlInterceptors.GET
  def _getUrlInterceptors(self) -> QList[QQmlAbstractUrlInterceptor]:
    """
    Reads Qt's data member 'QList<QQmlAbstractUrlInterceptor *>
    QQmlTypeLoaderConfiguredData::urlInterceptors' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlTypeLoaderConfiguredData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QQmlAbstractUrlInterceptor *>
    #      QQmlTypeLoaderConfiguredData::urlInterceptors
    address = self.uglySide.call(
        'ritual_get_28QQmlTypeLoaderConfiguredData15urlInterceptors',
    )
    from . import QQmlAbstractUrlInterceptor
    return QList[QQmlAbstractUrlInterceptor]._cuteInside(address, self)

  @diskCacheOptions.GET
  def _getDiskCacheOptions(self) -> QV4.ExecutionEngine.DiskCacheOptions:
    """
    Reads Qt's data member 'QV4::ExecutionEngine::DiskCacheOptions
    QQmlTypeLoaderConfiguredData::diskCacheOptions'.
    """
    #  reads the data member QV4::ExecutionEngine::DiskCacheOptions
    #      QQmlTypeLoaderConfiguredData::diskCacheOptions
    return QV4.ExecutionEngine.DiskCacheOptions(self.uglySide.call(
        'ritual_get_28QQmlTypeLoaderConfiguredData16diskCacheOptions',
    ))

  @isDebugging.GET
  def _getIsDebugging(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlTypeLoaderConfiguredData::isDebugging'.
    """
    #  reads the data member bool QQmlTypeLoaderConfiguredData::isDebugging
    return self.uglySide.call(
        'ritual_get_28QQmlTypeLoaderConfiguredData11isDebugging',
    )

  @initialized.GET
  def _getInitialized(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlTypeLoaderConfiguredData::initialized'.
    """
    #  reads the data member bool QQmlTypeLoaderConfiguredData::initialized
    return self.uglySide.call(
        'ritual_get_28QQmlTypeLoaderConfiguredData11initialized',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @importPaths.SET
  def _setImportPaths(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QQmlTypeLoaderConfiguredData::importPaths'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('importPaths', value, QStringList)
    #  writes the data member QStringList
    #      QQmlTypeLoaderConfiguredData::importPaths
    self.uglySide.call(
        'ritual_set_28QQmlTypeLoaderConfiguredData11importPaths',
        self._valueOf(value),
    )

  @pluginPaths.SET
  def _setPluginPaths(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QQmlTypeLoaderConfiguredData::pluginPaths'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('pluginPaths', value, QStringList)
    #  writes the data member QStringList
    #      QQmlTypeLoaderConfiguredData::pluginPaths
    self.uglySide.call(
        'ritual_set_28QQmlTypeLoaderConfiguredData11pluginPaths',
        self._valueOf(value),
    )

  @urlInterceptors.SET
  def _setUrlInterceptors(
      self,
      value: QList[QQmlAbstractUrlInterceptor],
  ) -> None:
    """
    Writes Qt's data member 'QList<QQmlAbstractUrlInterceptor *>
    QQmlTypeLoaderConfiguredData::urlInterceptors'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQmlAbstractUrlInterceptor
    if isinstance(value, (list, tuple)):
      value = QList[QQmlAbstractUrlInterceptor](value)
    if not isinstance(value, QList[QQmlAbstractUrlInterceptor]):
      raise TypeException(
          'urlInterceptors', value, QList[QQmlAbstractUrlInterceptor])
    #  writes the data member QList<QQmlAbstractUrlInterceptor *>
    #      QQmlTypeLoaderConfiguredData::urlInterceptors
    self.uglySide.call(
        'ritual_set_28QQmlTypeLoaderConfiguredData15urlInterceptors',
        self._valueOf(value),
    )

  @diskCacheOptions.SET
  def _setDiskCacheOptions(
      self,
      value: QV4.ExecutionEngine.DiskCacheOptions,
  ) -> None:
    """
    Writes Qt's data member 'QV4::ExecutionEngine::DiskCacheOptions
    QQmlTypeLoaderConfiguredData::diskCacheOptions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.ExecutionEngine.DiskCacheOptions):
      raise TypeException(
          'diskCacheOptions', value, QV4.ExecutionEngine.DiskCacheOptions)
    #  writes the data member QV4::ExecutionEngine::DiskCacheOptions
    #      QQmlTypeLoaderConfiguredData::diskCacheOptions
    self.uglySide.call(
        'ritual_set_28QQmlTypeLoaderConfiguredData16diskCacheOptions',
        value.value,
    )

  @isDebugging.SET
  def _setIsDebugging(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlTypeLoaderConfiguredData::isDebugging'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isDebugging', value, bool)
    #  writes the data member bool QQmlTypeLoaderConfiguredData::isDebugging
    self.uglySide.call(
        'ritual_set_28QQmlTypeLoaderConfiguredData11isDebugging', value,
    )

  @initialized.SET
  def _setInitialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlTypeLoaderConfiguredData::initialized'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('initialized', value, bool)
    #  writes the data member bool QQmlTypeLoaderConfiguredData::initialized
    self.uglySide.call(
        'ritual_set_28QQmlTypeLoaderConfiguredData11initialized', value,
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
    'QQmlTypeLoaderConfiguredData::QQmlTypeLoaderConfiguredData()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloaderconfigureddata.html
    """
    #  QQmlTypeLoaderConfiguredData::QQmlTypeLoaderConfiguredData()
    self._noteCreation(
        QQmlTypeLoaderConfiguredData, lambda: Rituals.callFrom(
            'QtQml', 'ritual_ZN28QQmlTypeLoaderConfiguredDataC1Ev',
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
