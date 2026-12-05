"""
QQmlXmlListModelQueryJob binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlXmlListModel/6.12.0/QtQmlXmlListModel/private/qqmlxmllistmodel_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQmlXmlListModelQueryJob to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QStringList


class QQmlXmlListModelQueryJob(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlXmlListModelQueryJob: a plain Python object
  standing in front of one C++ QQmlXmlListModelQueryJob.

  C++ hands a QQmlXmlListModelQueryJob around as a copy, so every C++
  QQmlXmlListModelQueryJob behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlXmlListModelQueryJob yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlXmlListModelQueryJob that Python can read are attributes, 6 in all:
  'queryId', 'data', 'query', 'roleNames', 'elementNames',
  'elementAttributes'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlXmlListModelQueryJob::~QQmlXmlListModelQueryJob()': the
    destructor: Python removes its C++ QQmlXmlListModelQueryJob by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQmlXmlListModelQueryJob is created at the first use, not by
    'QQmlXmlListModelQueryJob(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlXmlListModelQueryJob back gives a copy the ritual
    made for Python, in a new cute QQmlXmlListModelQueryJob.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlXmlListModelQueryJob'

  #  Qt's '~QQmlXmlListModelQueryJob()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlXmlListModelQueryJob behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QQmlXmlListModelQueryJobD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlXmlListModelQueryJob, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  queryId = Field()
  data = Field()
  query = Field()
  roleNames = Field()
  elementNames = Field()
  elementAttributes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @queryId.GET
  def _getQueryId(self) -> int:
    """
    Reads Qt's data member 'int QQmlXmlListModelQueryJob::queryId'.
    """
    #  reads the data member int QQmlXmlListModelQueryJob::queryId
    return self.uglySide.call(
        'ritual_get_24QQmlXmlListModelQueryJob7queryId',
    )

  @data.GET
  def _getData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QQmlXmlListModelQueryJob::data' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlXmlListModelQueryJob. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QQmlXmlListModelQueryJob::data
    address = self.uglySide.call(
        'ritual_get_24QQmlXmlListModelQueryJob4data',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @query.GET
  def _getQuery(self) -> str:
    """
    Reads Qt's data member 'QString QQmlXmlListModelQueryJob::query'.
    """
    #  reads the data member QString QQmlXmlListModelQueryJob::query
    return self.uglySide.call('ritual_get_24QQmlXmlListModelQueryJob5query')

  @roleNames.GET
  def _getRoleNames(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QQmlXmlListModelQueryJob::roleNames'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQmlXmlListModelQueryJob. It keeps this object
    alive while it is held.
    """
    #  reads the data member QStringList QQmlXmlListModelQueryJob::roleNames
    address = self.uglySide.call(
        'ritual_get_24QQmlXmlListModelQueryJob9roleNames',
    )
    return QStringList._cuteInside(address, self)

  @elementNames.GET
  def _getElementNames(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QQmlXmlListModelQueryJob::elementNames' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlXmlListModelQueryJob. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList
    #      QQmlXmlListModelQueryJob::elementNames
    address = self.uglySide.call(
        'ritual_get_24QQmlXmlListModelQueryJob12elementNames',
    )
    return QStringList._cuteInside(address, self)

  @elementAttributes.GET
  def _getElementAttributes(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QQmlXmlListModelQueryJob::elementAttributes' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlXmlListModelQueryJob. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList
    #      QQmlXmlListModelQueryJob::elementAttributes
    address = self.uglySide.call(
        'ritual_get_24QQmlXmlListModelQueryJob17elementAttributes',
    )
    return QStringList._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @queryId.SET
  def _setQueryId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlXmlListModelQueryJob::queryId'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('queryId', value, int)
    #  writes the data member int QQmlXmlListModelQueryJob::queryId
    self.uglySide.call(
        'ritual_set_24QQmlXmlListModelQueryJob7queryId', value,
    )

  @data.SET
  def _setData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QQmlXmlListModelQueryJob::data'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('data', value, QByteArray)
    #  writes the data member QByteArray QQmlXmlListModelQueryJob::data
    self.uglySide.call(
        'ritual_set_24QQmlXmlListModelQueryJob4data', self._valueOf(value),
    )

  @query.SET
  def _setQuery(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlXmlListModelQueryJob::query'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('query', value, str)
    #  writes the data member QString QQmlXmlListModelQueryJob::query
    self.uglySide.call('ritual_set_24QQmlXmlListModelQueryJob5query', value)

  @roleNames.SET
  def _setRoleNames(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QQmlXmlListModelQueryJob::roleNames'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('roleNames', value, QStringList)
    #  writes the data member QStringList QQmlXmlListModelQueryJob::roleNames
    self.uglySide.call(
        'ritual_set_24QQmlXmlListModelQueryJob9roleNames',
        self._valueOf(value),
    )

  @elementNames.SET
  def _setElementNames(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QQmlXmlListModelQueryJob::elementNames'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('elementNames', value, QStringList)
    #  writes the data member QStringList
    #      QQmlXmlListModelQueryJob::elementNames
    self.uglySide.call(
        'ritual_set_24QQmlXmlListModelQueryJob12elementNames',
        self._valueOf(value),
    )

  @elementAttributes.SET
  def _setElementAttributes(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QQmlXmlListModelQueryJob::elementAttributes'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('elementAttributes', value, QStringList)
    #  writes the data member QStringList
    #      QQmlXmlListModelQueryJob::elementAttributes
    self.uglySide.call(
        'ritual_set_24QQmlXmlListModelQueryJob17elementAttributes',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlXmlListModelQueryJob:
    """
    Gives a new QQmlXmlListModelQueryJob made by Qt's copy constructor: a C++
    QQmlXmlListModelQueryJob of its own, which Python owns, holding what this
    one holds.
    """
    return QQmlXmlListModelQueryJob(self)

  def __deepcopy__(self, memo: dict) -> QQmlXmlListModelQueryJob:
    """As '__copy__': C++ copies a QQmlXmlListModelQueryJob whole."""
    return QQmlXmlListModelQueryJob(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlXmlListModelQueryJob::QQmlXmlListModelQueryJob()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlxmllistmodelqueryjob.html
    """
    #  QQmlXmlListModelQueryJob::QQmlXmlListModelQueryJob()
    self._noteCreation(QQmlXmlListModelQueryJob, lambda: Rituals.callFrom(
        'QtQmlXmlListModel', 'ritual_ZN24QQmlXmlListModelQueryJobC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlXmlListModelQueryJob) -> None:
    """
    Notes what was given, for Qt's
    'QQmlXmlListModelQueryJob::QQmlXmlListModelQueryJob(const
    QQmlXmlListModelQueryJob &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlxmllistmodelqueryjob.html

    Parameters
    ----------

    other : QQmlXmlListModelQueryJob
      Passed on as a value: Qt reads the C++ QQmlXmlListModelQueryJob, which
      stays Python's own.
    """
    #  QQmlXmlListModelQueryJob::QQmlXmlListModelQueryJob(const
    #      QQmlXmlListModelQueryJob &other)
    self._noteCreation(QQmlXmlListModelQueryJob, lambda: Rituals.callFrom(
        'QtQmlXmlListModel', 'ritual_ZN24QQmlXmlListModelQueryJobC1ERKS_',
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
