"""
DomStringList binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomStringList to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QXmlStreamReader, QXmlStreamWriter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']


class DomStringList(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomStringList: a plain Python object standing in
  front of one C++ DomStringList.

  What exists
  -----------

  Every function of Qt's DomStringList that has a ritual and that Python can
  call so far, 20 names in all: 'read', 'write', 'hasAttributeNotr',
  'attributeNotr', 'setAttributeNotr', 'clearAttributeNotr',
  'hasAttributeComment', 'attributeComment', 'setAttributeComment',
  'clearAttributeComment', 'hasAttributeExtraComment',
  'attributeExtraComment', 'setAttributeExtraComment',
  'clearAttributeExtraComment', 'hasAttributeId', 'attributeId',
  'setAttributeId', 'clearAttributeId', 'elementString', 'setElementString'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's DomStringList that Python can read are attributes, 10 in all:
  'm_attr_notr', 'm_has_attr_notr', 'm_attr_comment', 'm_has_attr_comment',
  'm_attr_extraComment', 'm_has_attr_extraComment', 'm_attr_id',
  'm_has_attr_id', 'm_children', 'm_string'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomStringList::~DomStringList()': the destructor: Python never
    removes a C++ DomStringList.

  What has no ritual
  ------------------

  4 of the 26 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomStringList is created at the first use, not by
    'DomStringList(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomStringList.
  """

  #  The enums Qt writes inside DomStringList, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """
    The enum 'DomStringList::Child' of Qt, with the 1 names Qt gives in it.
    """

    String = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomStringList'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomStringList, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_attr_notr = Field()
  m_has_attr_notr = Field()
  m_attr_comment = Field()
  m_has_attr_comment = Field()
  m_attr_extraComment = Field()
  m_has_attr_extraComment = Field()
  m_attr_id = Field()
  m_has_attr_id = Field()
  m_children = Field()
  m_string = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_notr.GET
  def _getM_attr_notr(self) -> str:
    """
    Reads Qt's data member 'QString DomStringList::m_attr_notr'.
    """
    #  reads the data member QString DomStringList::m_attr_notr
    return self.uglySide.call('ritual_get_13DomStringList11m_attr_notr')

  @m_has_attr_notr.GET
  def _getM_has_attr_notr(self) -> bool:
    """
    Reads Qt's data member 'bool DomStringList::m_has_attr_notr'.
    """
    #  reads the data member bool DomStringList::m_has_attr_notr
    return self.uglySide.call('ritual_get_13DomStringList15m_has_attr_notr')

  @m_attr_comment.GET
  def _getM_attr_comment(self) -> str:
    """
    Reads Qt's data member 'QString DomStringList::m_attr_comment'.
    """
    #  reads the data member QString DomStringList::m_attr_comment
    return self.uglySide.call('ritual_get_13DomStringList14m_attr_comment')

  @m_has_attr_comment.GET
  def _getM_has_attr_comment(self) -> bool:
    """
    Reads Qt's data member 'bool DomStringList::m_has_attr_comment'.
    """
    #  reads the data member bool DomStringList::m_has_attr_comment
    return self.uglySide.call(
        'ritual_get_13DomStringList18m_has_attr_comment',
    )

  @m_attr_extraComment.GET
  def _getM_attr_extraComment(self) -> str:
    """
    Reads Qt's data member 'QString DomStringList::m_attr_extraComment'.
    """
    #  reads the data member QString DomStringList::m_attr_extraComment
    return self.uglySide.call(
        'ritual_get_13DomStringList19m_attr_extraComment',
    )

  @m_has_attr_extraComment.GET
  def _getM_has_attr_extraComment(self) -> bool:
    """
    Reads Qt's data member 'bool DomStringList::m_has_attr_extraComment'.
    """
    #  reads the data member bool DomStringList::m_has_attr_extraComment
    return self.uglySide.call(
        'ritual_get_13DomStringList23m_has_attr_extraComment',
    )

  @m_attr_id.GET
  def _getM_attr_id(self) -> str:
    """
    Reads Qt's data member 'QString DomStringList::m_attr_id'.
    """
    #  reads the data member QString DomStringList::m_attr_id
    return self.uglySide.call('ritual_get_13DomStringList9m_attr_id')

  @m_has_attr_id.GET
  def _getM_has_attr_id(self) -> bool:
    """
    Reads Qt's data member 'bool DomStringList::m_has_attr_id'.
    """
    #  reads the data member bool DomStringList::m_has_attr_id
    return self.uglySide.call('ritual_get_13DomStringList13m_has_attr_id')

  @m_children.GET
  def _getM_children(self) -> int:
    """
    Reads Qt's data member 'uint DomStringList::m_children'.
    """
    #  reads the data member uint DomStringList::m_children
    return self.uglySide.call('ritual_get_13DomStringList10m_children')

  @m_string.GET
  def _getM_string(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList DomStringList::m_string' in place:
    what it gives stands for the member itself, and a change made through it
    changes this DomStringList. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList DomStringList::m_string
    address = self.uglySide.call('ritual_get_13DomStringList8m_string')
    return QStringList._cuteInside(address, self)

  def hasAttributeNotr(self) -> bool:
    """
    Calls Qt's 'bool DomStringList::hasAttributeNotr() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringlist.html#hasAttributeNotr
    """
    #  bool DomStringList::hasAttributeNotr() const
    return self.uglySide.call(
        'ritual_ZNK13DomStringList16hasAttributeNotrEv',
    )

  def attributeNotr(self) -> str:
    """
    Calls Qt's 'QString DomStringList::attributeNotr() const'.

    Qt's own words: https://doc.qt.io/qt-6/domstringlist.html#attributeNotr

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomStringList::attributeNotr() const
    return self.uglySide.call('ritual_ZNK13DomStringList13attributeNotrEv')

  def hasAttributeComment(self) -> bool:
    """
    Calls Qt's 'bool DomStringList::hasAttributeComment() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringlist.html#hasAttributeComment
    """
    #  bool DomStringList::hasAttributeComment() const
    return self.uglySide.call(
        'ritual_ZNK13DomStringList19hasAttributeCommentEv',
    )

  def attributeComment(self) -> str:
    """
    Calls Qt's 'QString DomStringList::attributeComment() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringlist.html#attributeComment

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomStringList::attributeComment() const
    return self.uglySide.call(
        'ritual_ZNK13DomStringList16attributeCommentEv',
    )

  def hasAttributeExtraComment(self) -> bool:
    """
    Calls Qt's 'bool DomStringList::hasAttributeExtraComment() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringlist.html#hasAttributeExtraComment
    """
    #  bool DomStringList::hasAttributeExtraComment() const
    return self.uglySide.call(
        'ritual_ZNK13DomStringList24hasAttributeExtraCommentEv',
    )

  def attributeExtraComment(self) -> str:
    """
    Calls Qt's 'QString DomStringList::attributeExtraComment() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringlist.html#attributeExtraComment

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomStringList::attributeExtraComment() const
    return self.uglySide.call(
        'ritual_ZNK13DomStringList21attributeExtraCommentEv',
    )

  def hasAttributeId(self) -> bool:
    """
    Calls Qt's 'bool DomStringList::hasAttributeId() const'.

    Qt's own words: https://doc.qt.io/qt-6/domstringlist.html#hasAttributeId
    """
    #  bool DomStringList::hasAttributeId() const
    return self.uglySide.call('ritual_ZNK13DomStringList14hasAttributeIdEv')

  def attributeId(self) -> str:
    """
    Calls Qt's 'QString DomStringList::attributeId() const'.

    Qt's own words: https://doc.qt.io/qt-6/domstringlist.html#attributeId

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomStringList::attributeId() const
    return self.uglySide.call('ritual_ZNK13DomStringList11attributeIdEv')

  def elementString(self) -> QStringList:
    """
    Calls Qt's 'QStringList DomStringList::elementString() const'.

    Qt's own words: https://doc.qt.io/qt-6/domstringlist.html#elementString

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList DomStringList::elementString() const
    address = self.uglySide.call(
        'ritual_ZNK13DomStringList13elementStringEv',
    )
    return QStringList._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_notr.SET
  def _setM_attr_notr(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomStringList::m_attr_notr'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_notr', value, str)
    #  writes the data member QString DomStringList::m_attr_notr
    self.uglySide.call('ritual_set_13DomStringList11m_attr_notr', value)

  @m_has_attr_notr.SET
  def _setM_has_attr_notr(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomStringList::m_has_attr_notr'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_notr', value, bool)
    #  writes the data member bool DomStringList::m_has_attr_notr
    self.uglySide.call('ritual_set_13DomStringList15m_has_attr_notr', value)

  @m_attr_comment.SET
  def _setM_attr_comment(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomStringList::m_attr_comment'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_comment', value, str)
    #  writes the data member QString DomStringList::m_attr_comment
    self.uglySide.call('ritual_set_13DomStringList14m_attr_comment', value)

  @m_has_attr_comment.SET
  def _setM_has_attr_comment(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomStringList::m_has_attr_comment'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_comment', value, bool)
    #  writes the data member bool DomStringList::m_has_attr_comment
    self.uglySide.call(
        'ritual_set_13DomStringList18m_has_attr_comment', value,
    )

  @m_attr_extraComment.SET
  def _setM_attr_extraComment(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomStringList::m_attr_extraComment'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_extraComment', value, str)
    #  writes the data member QString DomStringList::m_attr_extraComment
    self.uglySide.call(
        'ritual_set_13DomStringList19m_attr_extraComment', value,
    )

  @m_has_attr_extraComment.SET
  def _setM_has_attr_extraComment(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomStringList::m_has_attr_extraComment'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_extraComment', value, bool)
    #  writes the data member bool DomStringList::m_has_attr_extraComment
    self.uglySide.call(
        'ritual_set_13DomStringList23m_has_attr_extraComment', value,
    )

  @m_attr_id.SET
  def _setM_attr_id(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomStringList::m_attr_id'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_id', value, str)
    #  writes the data member QString DomStringList::m_attr_id
    self.uglySide.call('ritual_set_13DomStringList9m_attr_id', value)

  @m_has_attr_id.SET
  def _setM_has_attr_id(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomStringList::m_has_attr_id'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_id', value, bool)
    #  writes the data member bool DomStringList::m_has_attr_id
    self.uglySide.call('ritual_set_13DomStringList13m_has_attr_id', value)

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomStringList::m_children'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomStringList::m_children
    self.uglySide.call('ritual_set_13DomStringList10m_children', value)

  @m_string.SET
  def _setM_string(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList DomStringList::m_string'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_string', value, QStringList)
    #  writes the data member QStringList DomStringList::m_string
    self.uglySide.call(
        'ritual_set_13DomStringList8m_string', self._valueOf(value),
    )

  @overload(str)
  def setAttributeNotr(self, a: str) -> None:
    """
    Calls Qt's 'void DomStringList::setAttributeNotr(const QString &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringlist.html#setAttributeNotr

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomStringList::setAttributeNotr(const QString &a)
    self.uglySide.call(
        'ritual_ZN13DomStringList16setAttributeNotrERK7QString', a,
    )

  @overload(str)
  def setAttributeComment(self, a: str) -> None:
    """
    Calls Qt's 'void DomStringList::setAttributeComment(const QString &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringlist.html#setAttributeComment

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomStringList::setAttributeComment(const QString &a)
    self.uglySide.call(
        'ritual_ZN13DomStringList19setAttributeCommentERK7QString', a,
    )

  @overload(str)
  def setAttributeExtraComment(self, a: str) -> None:
    """
    Calls Qt's 'void DomStringList::setAttributeExtraComment(const QString
    &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringlist.html#setAttributeExtraComment

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomStringList::setAttributeExtraComment(const QString &a)
    self.uglySide.call(
        'ritual_ZN13DomStringList24setAttributeExtraCommentERK7QString', a,
    )

  @overload(str)
  def setAttributeId(self, a: str) -> None:
    """
    Calls Qt's 'void DomStringList::setAttributeId(const QString &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domstringlist.html#setAttributeId

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomStringList::setAttributeId(const QString &a)
    self.uglySide.call(
        'ritual_ZN13DomStringList14setAttributeIdERK7QString', a,
    )

  @overload(QStringList)
  def setElementString(self, a: QStringList) -> None:
    """
    Calls Qt's 'void DomStringList::setElementString(const QStringList &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringlist.html#setElementString

    Parameters
    ----------

    a : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DomStringList::setElementString(const QStringList &a)
    self.uglySide.call(
        'ritual_ZN13DomStringList16setElementStringERK5QListI7QStringE',
        self._valueOf(a),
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
    Notes what was given, for Qt's 'DomStringList::DomStringList()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/domstringlist.html#DomStringList
    """
    #  DomStringList::DomStringList()
    self._noteCreation(DomStringList, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN13DomStringListC1Ev',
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

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomStringList::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domstringlist.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomStringList::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN13DomStringList4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomStringList::write(QXmlStreamWriter &writer, const
    QString &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domstringlist.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomStringList::write(QXmlStreamWriter &writer, const QString
    #      &tagName) const
    self.uglySide.call(
        'ritual_ZNK13DomStringList5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearAttributeNotr(self) -> None:
    """
    Calls Qt's 'void DomStringList::clearAttributeNotr()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringlist.html#clearAttributeNotr
    """
    #  void DomStringList::clearAttributeNotr()
    self.uglySide.call('ritual_ZN13DomStringList18clearAttributeNotrEv')

  def clearAttributeComment(self) -> None:
    """
    Calls Qt's 'void DomStringList::clearAttributeComment()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringlist.html#clearAttributeComment
    """
    #  void DomStringList::clearAttributeComment()
    self.uglySide.call('ritual_ZN13DomStringList21clearAttributeCommentEv')

  def clearAttributeExtraComment(self) -> None:
    """
    Calls Qt's 'void DomStringList::clearAttributeExtraComment()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringlist.html#clearAttributeExtraComment
    """
    #  void DomStringList::clearAttributeExtraComment()
    self.uglySide.call(
        'ritual_ZN13DomStringList26clearAttributeExtraCommentEv',
    )

  def clearAttributeId(self) -> None:
    """
    Calls Qt's 'void DomStringList::clearAttributeId()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringlist.html#clearAttributeId
    """
    #  void DomStringList::clearAttributeId()
    self.uglySide.call('ritual_ZN13DomStringList16clearAttributeIdEv')
