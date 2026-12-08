"""
DomString binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomString to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QXmlStreamReader, QXmlStreamWriter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']


class DomString(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomString: a plain Python object standing in front of
  one C++ DomString.

  What exists
  -----------

  Every function of Qt's DomString that has a ritual and that Python can call
  so far, 20 names in all: 'read', 'write', 'text', 'setText',
  'hasAttributeNotr', 'attributeNotr', 'setAttributeNotr',
  'clearAttributeNotr', 'hasAttributeComment', 'attributeComment',
  'setAttributeComment', 'clearAttributeComment', 'hasAttributeExtraComment',
  'attributeExtraComment', 'setAttributeExtraComment',
  'clearAttributeExtraComment', 'hasAttributeId', 'attributeId',
  'setAttributeId', 'clearAttributeId'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's DomString that Python can read are
  attributes, 9 in all: 'm_text', 'm_attr_notr', 'm_has_attr_notr',
  'm_attr_comment', 'm_has_attr_comment', 'm_attr_extraComment',
  'm_has_attr_extraComment', 'm_attr_id', 'm_has_attr_id'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomString::~DomString()': the destructor: Python never removes a
    C++ DomString.

  What has no ritual
  ------------------

  4 of the 26 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomString is created at the first use, not by 'DomString(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomString.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomString'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomString, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_text = Field()
  m_attr_notr = Field()
  m_has_attr_notr = Field()
  m_attr_comment = Field()
  m_has_attr_comment = Field()
  m_attr_extraComment = Field()
  m_has_attr_extraComment = Field()
  m_attr_id = Field()
  m_has_attr_id = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_text.GET
  def _getM_text(self) -> str:
    """
    Reads Qt's data member 'QString DomString::m_text'.
    """
    #  reads the data member QString DomString::m_text
    return self.uglySide.call('ritual_get_9DomString6m_text')

  @m_attr_notr.GET
  def _getM_attr_notr(self) -> str:
    """
    Reads Qt's data member 'QString DomString::m_attr_notr'.
    """
    #  reads the data member QString DomString::m_attr_notr
    return self.uglySide.call('ritual_get_9DomString11m_attr_notr')

  @m_has_attr_notr.GET
  def _getM_has_attr_notr(self) -> bool:
    """
    Reads Qt's data member 'bool DomString::m_has_attr_notr'.
    """
    #  reads the data member bool DomString::m_has_attr_notr
    return self.uglySide.call('ritual_get_9DomString15m_has_attr_notr')

  @m_attr_comment.GET
  def _getM_attr_comment(self) -> str:
    """
    Reads Qt's data member 'QString DomString::m_attr_comment'.
    """
    #  reads the data member QString DomString::m_attr_comment
    return self.uglySide.call('ritual_get_9DomString14m_attr_comment')

  @m_has_attr_comment.GET
  def _getM_has_attr_comment(self) -> bool:
    """
    Reads Qt's data member 'bool DomString::m_has_attr_comment'.
    """
    #  reads the data member bool DomString::m_has_attr_comment
    return self.uglySide.call('ritual_get_9DomString18m_has_attr_comment')

  @m_attr_extraComment.GET
  def _getM_attr_extraComment(self) -> str:
    """
    Reads Qt's data member 'QString DomString::m_attr_extraComment'.
    """
    #  reads the data member QString DomString::m_attr_extraComment
    return self.uglySide.call('ritual_get_9DomString19m_attr_extraComment')

  @m_has_attr_extraComment.GET
  def _getM_has_attr_extraComment(self) -> bool:
    """
    Reads Qt's data member 'bool DomString::m_has_attr_extraComment'.
    """
    #  reads the data member bool DomString::m_has_attr_extraComment
    return self.uglySide.call(
        'ritual_get_9DomString23m_has_attr_extraComment',
    )

  @m_attr_id.GET
  def _getM_attr_id(self) -> str:
    """
    Reads Qt's data member 'QString DomString::m_attr_id'.
    """
    #  reads the data member QString DomString::m_attr_id
    return self.uglySide.call('ritual_get_9DomString9m_attr_id')

  @m_has_attr_id.GET
  def _getM_has_attr_id(self) -> bool:
    """
    Reads Qt's data member 'bool DomString::m_has_attr_id'.
    """
    #  reads the data member bool DomString::m_has_attr_id
    return self.uglySide.call('ritual_get_9DomString13m_has_attr_id')

  def text(self) -> str:
    """
    Calls Qt's 'QString DomString::text() const'.

    Qt's own words: https://doc.qt.io/qt-6/domstring.html#text

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomString::text() const
    return self.uglySide.call('ritual_ZNK9DomString4textEv')

  def hasAttributeNotr(self) -> bool:
    """
    Calls Qt's 'bool DomString::hasAttributeNotr() const'.

    Qt's own words: https://doc.qt.io/qt-6/domstring.html#hasAttributeNotr
    """
    #  bool DomString::hasAttributeNotr() const
    return self.uglySide.call('ritual_ZNK9DomString16hasAttributeNotrEv')

  def attributeNotr(self) -> str:
    """
    Calls Qt's 'QString DomString::attributeNotr() const'.

    Qt's own words: https://doc.qt.io/qt-6/domstring.html#attributeNotr

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomString::attributeNotr() const
    return self.uglySide.call('ritual_ZNK9DomString13attributeNotrEv')

  def hasAttributeComment(self) -> bool:
    """
    Calls Qt's 'bool DomString::hasAttributeComment() const'.

    Qt's own words: https://doc.qt.io/qt-6/domstring.html#hasAttributeComment
    """
    #  bool DomString::hasAttributeComment() const
    return self.uglySide.call('ritual_ZNK9DomString19hasAttributeCommentEv')

  def attributeComment(self) -> str:
    """
    Calls Qt's 'QString DomString::attributeComment() const'.

    Qt's own words: https://doc.qt.io/qt-6/domstring.html#attributeComment

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomString::attributeComment() const
    return self.uglySide.call('ritual_ZNK9DomString16attributeCommentEv')

  def hasAttributeExtraComment(self) -> bool:
    """
    Calls Qt's 'bool DomString::hasAttributeExtraComment() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstring.html#hasAttributeExtraComment
    """
    #  bool DomString::hasAttributeExtraComment() const
    return self.uglySide.call(
        'ritual_ZNK9DomString24hasAttributeExtraCommentEv',
    )

  def attributeExtraComment(self) -> str:
    """
    Calls Qt's 'QString DomString::attributeExtraComment() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstring.html#attributeExtraComment

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomString::attributeExtraComment() const
    return self.uglySide.call(
        'ritual_ZNK9DomString21attributeExtraCommentEv',
    )

  def hasAttributeId(self) -> bool:
    """
    Calls Qt's 'bool DomString::hasAttributeId() const'.

    Qt's own words: https://doc.qt.io/qt-6/domstring.html#hasAttributeId
    """
    #  bool DomString::hasAttributeId() const
    return self.uglySide.call('ritual_ZNK9DomString14hasAttributeIdEv')

  def attributeId(self) -> str:
    """
    Calls Qt's 'QString DomString::attributeId() const'.

    Qt's own words: https://doc.qt.io/qt-6/domstring.html#attributeId

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomString::attributeId() const
    return self.uglySide.call('ritual_ZNK9DomString11attributeIdEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_text.SET
  def _setM_text(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomString::m_text'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_text', value, str)
    #  writes the data member QString DomString::m_text
    self.uglySide.call('ritual_set_9DomString6m_text', value)

  @m_attr_notr.SET
  def _setM_attr_notr(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomString::m_attr_notr'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_notr', value, str)
    #  writes the data member QString DomString::m_attr_notr
    self.uglySide.call('ritual_set_9DomString11m_attr_notr', value)

  @m_has_attr_notr.SET
  def _setM_has_attr_notr(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomString::m_has_attr_notr'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_notr', value, bool)
    #  writes the data member bool DomString::m_has_attr_notr
    self.uglySide.call('ritual_set_9DomString15m_has_attr_notr', value)

  @m_attr_comment.SET
  def _setM_attr_comment(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomString::m_attr_comment'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_comment', value, str)
    #  writes the data member QString DomString::m_attr_comment
    self.uglySide.call('ritual_set_9DomString14m_attr_comment', value)

  @m_has_attr_comment.SET
  def _setM_has_attr_comment(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomString::m_has_attr_comment'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_comment', value, bool)
    #  writes the data member bool DomString::m_has_attr_comment
    self.uglySide.call('ritual_set_9DomString18m_has_attr_comment', value)

  @m_attr_extraComment.SET
  def _setM_attr_extraComment(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomString::m_attr_extraComment'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_extraComment', value, str)
    #  writes the data member QString DomString::m_attr_extraComment
    self.uglySide.call('ritual_set_9DomString19m_attr_extraComment', value)

  @m_has_attr_extraComment.SET
  def _setM_has_attr_extraComment(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomString::m_has_attr_extraComment'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_extraComment', value, bool)
    #  writes the data member bool DomString::m_has_attr_extraComment
    self.uglySide.call(
        'ritual_set_9DomString23m_has_attr_extraComment', value,
    )

  @m_attr_id.SET
  def _setM_attr_id(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomString::m_attr_id'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_id', value, str)
    #  writes the data member QString DomString::m_attr_id
    self.uglySide.call('ritual_set_9DomString9m_attr_id', value)

  @m_has_attr_id.SET
  def _setM_has_attr_id(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomString::m_has_attr_id'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_id', value, bool)
    #  writes the data member bool DomString::m_has_attr_id
    self.uglySide.call('ritual_set_9DomString13m_has_attr_id', value)

  @overload(str)
  def setText(self, s: str) -> None:
    """
    Calls Qt's 'void DomString::setText(const QString &s)'.

    Qt's own words: https://doc.qt.io/qt-6/domstring.html#setText

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomString::setText(const QString &s)
    self.uglySide.call('ritual_ZN9DomString7setTextERK7QString', s)

  @overload(str)
  def setAttributeNotr(self, a: str) -> None:
    """
    Calls Qt's 'void DomString::setAttributeNotr(const QString &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domstring.html#setAttributeNotr

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomString::setAttributeNotr(const QString &a)
    self.uglySide.call('ritual_ZN9DomString16setAttributeNotrERK7QString', a)

  @overload(str)
  def setAttributeComment(self, a: str) -> None:
    """
    Calls Qt's 'void DomString::setAttributeComment(const QString &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domstring.html#setAttributeComment

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomString::setAttributeComment(const QString &a)
    self.uglySide.call(
        'ritual_ZN9DomString19setAttributeCommentERK7QString', a,
    )

  @overload(str)
  def setAttributeExtraComment(self, a: str) -> None:
    """
    Calls Qt's 'void DomString::setAttributeExtraComment(const QString &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstring.html#setAttributeExtraComment

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomString::setAttributeExtraComment(const QString &a)
    self.uglySide.call(
        'ritual_ZN9DomString24setAttributeExtraCommentERK7QString', a,
    )

  @overload(str)
  def setAttributeId(self, a: str) -> None:
    """
    Calls Qt's 'void DomString::setAttributeId(const QString &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domstring.html#setAttributeId

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomString::setAttributeId(const QString &a)
    self.uglySide.call('ritual_ZN9DomString14setAttributeIdERK7QString', a)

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
    Notes what was given, for Qt's 'DomString::DomString()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/domstring.html#DomString
    """
    #  DomString::DomString()
    self._noteCreation(DomString, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN9DomStringC1Ev',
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
    Calls Qt's 'void DomString::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domstring.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomString::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN9DomString4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomString::write(QXmlStreamWriter &writer, const QString
    &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domstring.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomString::write(QXmlStreamWriter &writer, const QString
    #      &tagName) const
    self.uglySide.call(
        'ritual_ZNK9DomString5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearAttributeNotr(self) -> None:
    """
    Calls Qt's 'void DomString::clearAttributeNotr()'.

    Qt's own words: https://doc.qt.io/qt-6/domstring.html#clearAttributeNotr
    """
    #  void DomString::clearAttributeNotr()
    self.uglySide.call('ritual_ZN9DomString18clearAttributeNotrEv')

  def clearAttributeComment(self) -> None:
    """
    Calls Qt's 'void DomString::clearAttributeComment()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstring.html#clearAttributeComment
    """
    #  void DomString::clearAttributeComment()
    self.uglySide.call('ritual_ZN9DomString21clearAttributeCommentEv')

  def clearAttributeExtraComment(self) -> None:
    """
    Calls Qt's 'void DomString::clearAttributeExtraComment()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstring.html#clearAttributeExtraComment
    """
    #  void DomString::clearAttributeExtraComment()
    self.uglySide.call('ritual_ZN9DomString26clearAttributeExtraCommentEv')

  def clearAttributeId(self) -> None:
    """
    Calls Qt's 'void DomString::clearAttributeId()'.

    Qt's own words: https://doc.qt.io/qt-6/domstring.html#clearAttributeId
    """
    #  void DomString::clearAttributeId()
    self.uglySide.call('ritual_ZN9DomString16clearAttributeIdEv')
