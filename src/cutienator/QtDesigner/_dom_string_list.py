"""
DomStringList binding of Qt Designer's ui4_p.h
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
#  (his word "script") from Qt Designer's private header 'ui4_p.h',
#  Qt 6.12.0, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ._dom_children import domCheck, domAdopt, domEmpty, domChild

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional, Sequence, Union

  from ..QtCore import QStringList, QXmlStreamReader
  from ..QtCore import QXmlStreamWriter
else:
  #  The cute classes this file names in a signature; each is brought in
  #  by the program that uses it, and a signature naming it waits until
  #  then; see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']
  QStringList = WAIT['QStringList']


class DomStringList(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomStringList, the element '<stringlist>'
  of a '.ui' file as Qt reads it into memory: what Qt Designer, uic and
  QFormBuilder read a form from, and write one with. Qt declares it in its
  private header 'ui4_p.h', and hands its objects out: a class of a program
  built on QFormBuilder is handed them, and makes them. A program makes one
  as 'DomStringList()', reads a '<stringlist>' into it with 'read', and
  writes it with 'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomStringList' deletes it as it goes, as a setter of its element deletes
  the child it replaces, as 'clear...' and 'read' do, and its cute objects
  then raise RuntimeError, where C++ would read freed memory. A setter
  takes a child the program owns, and this one owns it from there on;
  'take...' gives it back to the program.
  """

  __qt_class__ = 'DomStringList'
  __delete_ritual__ = 'ritual_cute_dom_string_list_delete'

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomStringList::DomStringList()',
    which is called at the first use: a new DomStringList holding
    nothing, which Python owns.
    """
    #  DomStringList::DomStringList()
    ritual = ('ritual_cute_dom_string_list_new')
    self._noteCreation(
        DomStringList,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomStringList::read(QXmlStreamReader &reader)':
    reads the element at the reader into this DomStringList. Qt deletes
    the children it replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    self.uglySide.call(
        'ritual_cute_dom_string_list_read',
        self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomStringList::write(QXmlStreamWriter &writer, const
    QString &tagName = QString()) const': writes this DomStringList as an
    element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_string_list_write',
        self._valueOf(writer),
        tagName)

  def hasAttributeNotr(self) -> bool:
    """Calls Qt's 'bool DomStringList::hasAttributeNotr() const'."""
    return self.uglySide.call('ritual_cute_dom_string_list_hasAttributeNotr')

  def attributeNotr(self) -> str:
    """Calls Qt's 'QString DomStringList::attributeNotr() const'."""
    return self.uglySide.call('ritual_cute_dom_string_list_attributeNotr')

  @overload(str)
  def setAttributeNotr(self, a: str) -> None:
    """
    Calls Qt's 'void DomStringList::setAttributeNotr(const QString &a)'.
    """
    self.uglySide.call('ritual_cute_dom_string_list_setAttributeNotr', a)

  def clearAttributeNotr(self) -> None:
    """Calls Qt's 'void DomStringList::clearAttributeNotr()'."""
    self.uglySide.call('ritual_cute_dom_string_list_clearAttributeNotr')

  def hasAttributeComment(self) -> bool:
    """Calls Qt's 'bool DomStringList::hasAttributeComment() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_string_list_hasAttributeComment')

  def attributeComment(self) -> str:
    """Calls Qt's 'QString DomStringList::attributeComment() const'."""
    return self.uglySide.call('ritual_cute_dom_string_list_attributeComment')

  @overload(str)
  def setAttributeComment(self, a: str) -> None:
    """
    Calls Qt's 'void DomStringList::setAttributeComment(const QString
    &a)'.
    """
    self.uglySide.call('ritual_cute_dom_string_list_setAttributeComment', a)

  def clearAttributeComment(self) -> None:
    """Calls Qt's 'void DomStringList::clearAttributeComment()'."""
    self.uglySide.call('ritual_cute_dom_string_list_clearAttributeComment')

  def hasAttributeExtraComment(self) -> bool:
    """Calls Qt's 'bool DomStringList::hasAttributeExtraComment() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_string_list_hasAttributeExtraComment')

  def attributeExtraComment(self) -> str:
    """Calls Qt's 'QString DomStringList::attributeExtraComment() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_string_list_attributeExtraComment')

  @overload(str)
  def setAttributeExtraComment(self, a: str) -> None:
    """
    Calls Qt's 'void DomStringList::setAttributeExtraComment(const
    QString &a)'.
    """
    self.uglySide.call(
        'ritual_cute_dom_string_list_setAttributeExtraComment',
        a)

  def clearAttributeExtraComment(self) -> None:
    """Calls Qt's 'void DomStringList::clearAttributeExtraComment()'."""
    self.uglySide.call(
        'ritual_cute_dom_string_list_clearAttributeExtraComment')

  def hasAttributeId(self) -> bool:
    """Calls Qt's 'bool DomStringList::hasAttributeId() const'."""
    return self.uglySide.call('ritual_cute_dom_string_list_hasAttributeId')

  def attributeId(self) -> str:
    """Calls Qt's 'QString DomStringList::attributeId() const'."""
    return self.uglySide.call('ritual_cute_dom_string_list_attributeId')

  @overload(str)
  def setAttributeId(self, a: str) -> None:
    """Calls Qt's 'void DomStringList::setAttributeId(const QString &a)'."""
    self.uglySide.call('ritual_cute_dom_string_list_setAttributeId', a)

  def clearAttributeId(self) -> None:
    """Calls Qt's 'void DomStringList::clearAttributeId()'."""
    self.uglySide.call('ritual_cute_dom_string_list_clearAttributeId')

  def elementString(self) -> QStringList:
    """Calls Qt's 'QStringList DomStringList::elementString() const'."""
    from ..QtCore import QStringList
    address = self.uglySide.call('ritual_cute_dom_string_list_elementString')
    return QStringList._cuteOwning(address)

  @overload(QStringList)
  def setElementString(self, a: QStringList) -> None:
    """
    Calls Qt's 'void DomStringList::setElementString(const QStringList
    &a)'.
    """
    self.uglySide.call(
        'ritual_cute_dom_string_list_setElementString',
        self._valueOf(a))
