"""
QMimeTypeXMLData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qmimetypeparser_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QMimeTypeXMLData to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QStringList


class QMimeTypeXMLData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMimeTypeXMLData: a plain Python object standing in
  front of one C++ QMimeTypeXMLData.

  C++ hands a QMimeTypeXMLData around as a copy, so every C++
  QMimeTypeXMLData behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMimeTypeXMLData that has a ritual and that Python
  can call so far, 2 names in all: 'clear', 'addGlobPattern'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QMimeTypeXMLData that Python can read are attributes, 5 in all:
  'hasGlobDeleteAll', 'name', 'genericIconName', 'iconName', 'globPatterns';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMimeTypeXMLData::~QMimeTypeXMLData()': the destructor: Python
    removes its C++ QMimeTypeXMLData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QMimeTypeXMLData is created at the first use, not by
    'QMimeTypeXMLData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMimeTypeXMLData back gives a copy the ritual made
    for Python, in a new cute QMimeTypeXMLData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMimeTypeXMLData'

  #  Qt's '~QMimeTypeXMLData()'. Naming it makes this a value class: Python
  #  owns every C++ QMimeTypeXMLData behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QMimeTypeXMLDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMimeTypeXMLData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  hasGlobDeleteAll = Field()
  name = Field()
  genericIconName = Field()
  iconName = Field()
  globPatterns = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @hasGlobDeleteAll.GET
  def _getHasGlobDeleteAll(self) -> bool:
    """
    Reads Qt's data member 'bool QMimeTypeXMLData::hasGlobDeleteAll'.
    """
    #  reads the data member bool QMimeTypeXMLData::hasGlobDeleteAll
    return self.uglySide.call(
        'ritual_get_16QMimeTypeXMLData16hasGlobDeleteAll',
    )

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QMimeTypeXMLData::name'.
    """
    #  reads the data member QString QMimeTypeXMLData::name
    return self.uglySide.call('ritual_get_16QMimeTypeXMLData4name')

  @genericIconName.GET
  def _getGenericIconName(self) -> str:
    """
    Reads Qt's data member 'QString QMimeTypeXMLData::genericIconName'.
    """
    #  reads the data member QString QMimeTypeXMLData::genericIconName
    return self.uglySide.call(
        'ritual_get_16QMimeTypeXMLData15genericIconName',
    )

  @iconName.GET
  def _getIconName(self) -> str:
    """
    Reads Qt's data member 'QString QMimeTypeXMLData::iconName'.
    """
    #  reads the data member QString QMimeTypeXMLData::iconName
    return self.uglySide.call('ritual_get_16QMimeTypeXMLData8iconName')

  @globPatterns.GET
  def _getGlobPatterns(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QMimeTypeXMLData::globPatterns' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QMimeTypeXMLData. It keeps this object alive
    while it is held.
    """
    #  reads the data member QStringList QMimeTypeXMLData::globPatterns
    address = self.uglySide.call(
        'ritual_get_16QMimeTypeXMLData12globPatterns',
    )
    return QStringList._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @hasGlobDeleteAll.SET
  def _setHasGlobDeleteAll(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMimeTypeXMLData::hasGlobDeleteAll'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasGlobDeleteAll', value, bool)
    #  writes the data member bool QMimeTypeXMLData::hasGlobDeleteAll
    self.uglySide.call(
        'ritual_set_16QMimeTypeXMLData16hasGlobDeleteAll', value,
    )

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QMimeTypeXMLData::name'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QMimeTypeXMLData::name
    self.uglySide.call('ritual_set_16QMimeTypeXMLData4name', value)

  @genericIconName.SET
  def _setGenericIconName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QMimeTypeXMLData::genericIconName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('genericIconName', value, str)
    #  writes the data member QString QMimeTypeXMLData::genericIconName
    self.uglySide.call(
        'ritual_set_16QMimeTypeXMLData15genericIconName', value,
    )

  @iconName.SET
  def _setIconName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QMimeTypeXMLData::iconName'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('iconName', value, str)
    #  writes the data member QString QMimeTypeXMLData::iconName
    self.uglySide.call('ritual_set_16QMimeTypeXMLData8iconName', value)

  @globPatterns.SET
  def _setGlobPatterns(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QMimeTypeXMLData::globPatterns'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('globPatterns', value, QStringList)
    #  writes the data member QStringList QMimeTypeXMLData::globPatterns
    self.uglySide.call(
        'ritual_set_16QMimeTypeXMLData12globPatterns', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMimeTypeXMLData:
    """
    Gives a new QMimeTypeXMLData made by Qt's copy constructor: a C++
    QMimeTypeXMLData of its own, which Python owns, holding what this one
    holds.
    """
    return QMimeTypeXMLData(self)

  def __deepcopy__(self, memo: dict) -> QMimeTypeXMLData:
    """As '__copy__': C++ copies a QMimeTypeXMLData whole."""
    return QMimeTypeXMLData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QMimeTypeXMLData::QMimeTypeXMLData()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimetypexmldata.html#QMimeTypeXMLData
    """
    #  QMimeTypeXMLData::QMimeTypeXMLData()
    self._noteCreation(QMimeTypeXMLData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QMimeTypeXMLDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMimeTypeXMLData) -> None:
    """
    Notes what was given, for Qt's 'QMimeTypeXMLData::QMimeTypeXMLData(const
    QMimeTypeXMLData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimetypexmldata.html#QMimeTypeXMLData

    Parameters
    ----------

    other : QMimeTypeXMLData
      Passed on as a value: Qt reads the C++ QMimeTypeXMLData, which stays
      Python's own.
    """
    #  QMimeTypeXMLData::QMimeTypeXMLData(const QMimeTypeXMLData &other)
    self._noteCreation(QMimeTypeXMLData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QMimeTypeXMLDataC1ERKS_', self._valueOf(other),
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

  def clear(self) -> None:
    """
    Calls Qt's 'void QMimeTypeXMLData::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qmimetypexmldata.html#clear
    """
    #  void QMimeTypeXMLData::clear()
    self.uglySide.call('ritual_ZN16QMimeTypeXMLData5clearEv')

  @overload(str)
  def addGlobPattern(self, pattern: str) -> None:
    """
    Calls Qt's 'void QMimeTypeXMLData::addGlobPattern(const QString
    &pattern)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimetypexmldata.html#addGlobPattern

    Parameters
    ----------

    pattern : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QMimeTypeXMLData::addGlobPattern(const QString &pattern)
    self.uglySide.call(
        'ritual_ZN16QMimeTypeXMLData14addGlobPatternERK7QString', pattern,
    )
