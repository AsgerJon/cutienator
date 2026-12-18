"""
QDomCharacterData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtXml/qdom.h, Qt
#  6.12.0. Changes made here are lost, save 'insertData', written by hand on
#  2026-12-18 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from . import QDomNode


class QDomCharacterData(QDomNode):
  """
  The cute side of Qt's QDomCharacterData: a plain Python object standing in
  front of one C++ QDomCharacterData.

  It is built on the cute 'QDomNode', as Qt's QDomCharacterData is built on
  Qt's QDomNode, and has everything that class has.

  C++ hands a QDomCharacterData around as a copy, so every C++
  QDomCharacterData behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDomCharacterData that has a ritual and that Python
  can call so far, 9 names in all: 'substringData', 'appendData',
  'insertData', 'deleteData', 'replaceData', 'length', 'data', 'setData',
  'nodeType'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDomCharacterData &QDomCharacterData::operator=(const
    QDomCharacterData &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QDomCharacterData::~QDomCharacterData()': the destructor: Python
    removes its C++ QDomCharacterData by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 14 functions Qt declares: 1 not a gap.

  What to expect
  --------------

  - The C++ QDomCharacterData is created by 'QDomCharacterData(...)' at once
    where it is handed a cute object, a list, a map or memory, which Qt reads
    as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDomCharacterData back gives a copy the ritual made
    for Python, in a new cute QDomCharacterData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDomCharacterData'

  #  Qt's '~QDomCharacterData()'. Naming it makes this a value class: Python
  #  owns every C++ QDomCharacterData behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QDomCharacterDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def length(self) -> int:
    """
    Calls Qt's 'int QDomCharacterData::length() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomcharacterdata.html#length
    """
    #  int QDomCharacterData::length() const
    return self.uglySide.call('ritual_ZNK17QDomCharacterData6lengthEv')

  def data(self) -> str:
    """
    Calls Qt's 'QString QDomCharacterData::data() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomcharacterdata.html#data

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDomCharacterData::data() const
    return self.uglySide.call('ritual_ZNK17QDomCharacterData4dataEv')

  def nodeType(self) -> QDomNode.NodeType:
    """
    Calls Qt's 'QDomNode::NodeType QDomCharacterData::nodeType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomcharacterdata.html#nodeType

    Returns
    -------

    QDomNode.NodeType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QDomNode.NodeType(number)' gives.
    """
    #  QDomNode::NodeType QDomCharacterData::nodeType() const
    return QDomNode.NodeType(self.uglySide.call(
        'ritual_ZNK17QDomCharacterData8nodeTypeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setData(self, data: str) -> None:
    """
    Calls Qt's 'void QDomCharacterData::setData(const QString &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qdomcharacterdata.html#setData

    Parameters
    ----------

    data : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDomCharacterData::setData(const QString &data)
    self.uglySide.call(
        'ritual_ZN17QDomCharacterData7setDataERK7QString', data,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDomCharacterData:
    """
    Gives a new QDomCharacterData made by Qt's copy constructor: a C++
    QDomCharacterData of its own, which Python owns, holding what this one
    holds.
    """
    return QDomCharacterData(self)

  def __deepcopy__(self, memo: dict) -> QDomCharacterData:
    """As '__copy__': C++ copies a QDomCharacterData whole."""
    return QDomCharacterData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDomCharacterData::QDomCharacterData()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomcharacterdata.html#QDomCharacterData
    """
    #  QDomCharacterData::QDomCharacterData()
    self._noteCreation(QDomCharacterData, lambda: Rituals.callFrom(
        'QtXml', 'ritual_ZN17QDomCharacterDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, characterData: QDomCharacterData) -> None:
    """
    Calls Qt's 'QDomCharacterData::QDomCharacterData(const QDomCharacterData
    &characterData)' at once, as C++ does: Qt reads what it is handed as it
    is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomcharacterdata.html#QDomCharacterData

    Parameters
    ----------

    characterData : QDomCharacterData
      Passed on as a value: Qt reads the C++ QDomCharacterData, which stays
      Python's own.
    """
    #  QDomCharacterData::QDomCharacterData(const QDomCharacterData
    #      &characterData)
    self._noteCreation(QDomCharacterData, lambda: Rituals.callFrom(
        'QtXml', 'ritual_ZN17QDomCharacterDataC1ERKS_',
        self._valueOf(characterData),
    ))
    self._getUglySide()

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

  @overload(int, int)
  def substringData(self, offset: int, count: int) -> str:
    """
    Calls Qt's 'QString QDomCharacterData::substringData(unsigned long
    offset, unsigned long count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomcharacterdata.html#substringData

    Parameters
    ----------

    offset : int
      Passed on as it is.

    count : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDomCharacterData::substringData(unsigned long offset,
    #      unsigned long count)
    return self.uglySide.call(
        'ritual_ZN17QDomCharacterData13substringDataEmm', offset, count,
    )

  @overload(str)
  def appendData(self, arg: str) -> None:
    """
    Calls Qt's 'void QDomCharacterData::appendData(const QString &arg)'.

    Qt's own words: https://doc.qt.io/qt-6/qdomcharacterdata.html#appendData

    Parameters
    ----------

    arg : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDomCharacterData::appendData(const QString &arg)
    self.uglySide.call(
        'ritual_ZN17QDomCharacterData10appendDataERK7QString', arg,
    )

  @overload(int, str)
  def insertData(self, offset: int, arg: str) -> None:
    """
    Calls Qt's 'void QDomCharacterData::insertData(unsigned long offset,
    const QString &arg)'.

    Qt's own words: https://doc.qt.io/qt-6/qdomcharacterdata.html#insertData

    Parameters
    ----------

    offset : int
      Passed on as it is.

    arg : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    MemoryError
      The system has no room for the text Qt pads with blanks up to
      'offset': C++ would end the program.
    """
    #  void QDomCharacterData::insertData(unsigned long offset, const QString
    #      &arg)
    if offset > self.length():
      self._roomFor(
          offset + len(arg), 2, 'QDomCharacterData::insertData')
    self.uglySide.call(
        'ritual_ZN17QDomCharacterData10insertDataEmRK7QString', offset, arg,
    )

  @overload(int, int)
  def deleteData(self, offset: int, count: int) -> None:
    """
    Calls Qt's 'void QDomCharacterData::deleteData(unsigned long offset,
    unsigned long count)'.

    Qt's own words: https://doc.qt.io/qt-6/qdomcharacterdata.html#deleteData

    Parameters
    ----------

    offset : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QDomCharacterData::deleteData(unsigned long offset, unsigned long
    #      count)
    self.uglySide.call(
        'ritual_ZN17QDomCharacterData10deleteDataEmm', offset, count,
    )

  @overload(int, int, str)
  def replaceData(self, offset: int, count: int, arg: str) -> None:
    """
    Calls Qt's 'void QDomCharacterData::replaceData(unsigned long offset,
    unsigned long count, const QString &arg)'.

    Qt's own words: https://doc.qt.io/qt-6/qdomcharacterdata.html#replaceData

    Parameters
    ----------

    offset : int
      Passed on as it is.

    count : int
      Passed on as it is.

    arg : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDomCharacterData::replaceData(unsigned long offset, unsigned
    #      long count, const QString &arg)
    self.uglySide.call(
        'ritual_ZN17QDomCharacterData11replaceDataEmmRK7QString',
        offset, count, arg,
    )
