"""
DomString binding of Qt Designer's ui4_p.h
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

  from ..QtCore import QXmlStreamReader, QXmlStreamWriter
else:
  #  The cute classes this file names in a signature; each is brought in
  #  by the program that uses it, and a signature naming it waits until
  #  then; see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']


class DomString(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomString, the element '<string>' of a
  '.ui' file as Qt reads it into memory: what Qt Designer, uic and
  QFormBuilder read a form from, and write one with. Qt declares it in its
  private header 'ui4_p.h', and hands its objects out: a class of a program
  built on QFormBuilder is handed them, and makes them. A program makes one
  as 'DomString()', reads a '<string>' into it with 'read', and writes it
  with 'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomString' deletes it as it goes, as a setter of its element deletes the
  child it replaces, as 'clear...' and 'read' do, and its cute objects then
  raise RuntimeError, where C++ would read freed memory. A setter takes a
  child the program owns, and this one owns it from there on; 'take...'
  gives it back to the program.
  """

  __qt_class__ = 'DomString'
  __delete_ritual__ = 'ritual_cute_dom_string_delete'

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomString::DomString()', which is
    called at the first use: a new DomString holding nothing, which
    Python owns.
    """
    #  DomString::DomString()
    ritual = ('ritual_cute_dom_string_new')
    self._noteCreation(
        DomString,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomString::read(QXmlStreamReader &reader)': reads
    the element at the reader into this DomString. Qt deletes the
    children it replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    self.uglySide.call('ritual_cute_dom_string_read', self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomString::write(QXmlStreamWriter &writer, const
    QString &tagName = QString()) const': writes this DomString as an
    element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_string_write',
        self._valueOf(writer),
        tagName)

  def text(self) -> str:
    """Calls Qt's 'QString DomString::text() const'."""
    return self.uglySide.call('ritual_cute_dom_string_text')

  @overload(str)
  def setText(self, s: str) -> None:
    """Calls Qt's 'void DomString::setText(const QString &s)'."""
    self.uglySide.call('ritual_cute_dom_string_setText', s)

  def hasAttributeNotr(self) -> bool:
    """Calls Qt's 'bool DomString::hasAttributeNotr() const'."""
    return self.uglySide.call('ritual_cute_dom_string_hasAttributeNotr')

  def attributeNotr(self) -> str:
    """Calls Qt's 'QString DomString::attributeNotr() const'."""
    return self.uglySide.call('ritual_cute_dom_string_attributeNotr')

  @overload(str)
  def setAttributeNotr(self, a: str) -> None:
    """Calls Qt's 'void DomString::setAttributeNotr(const QString &a)'."""
    self.uglySide.call('ritual_cute_dom_string_setAttributeNotr', a)

  def clearAttributeNotr(self) -> None:
    """Calls Qt's 'void DomString::clearAttributeNotr()'."""
    self.uglySide.call('ritual_cute_dom_string_clearAttributeNotr')

  def hasAttributeComment(self) -> bool:
    """Calls Qt's 'bool DomString::hasAttributeComment() const'."""
    return self.uglySide.call('ritual_cute_dom_string_hasAttributeComment')

  def attributeComment(self) -> str:
    """Calls Qt's 'QString DomString::attributeComment() const'."""
    return self.uglySide.call('ritual_cute_dom_string_attributeComment')

  @overload(str)
  def setAttributeComment(self, a: str) -> None:
    """Calls Qt's 'void DomString::setAttributeComment(const QString &a)'."""
    self.uglySide.call('ritual_cute_dom_string_setAttributeComment', a)

  def clearAttributeComment(self) -> None:
    """Calls Qt's 'void DomString::clearAttributeComment()'."""
    self.uglySide.call('ritual_cute_dom_string_clearAttributeComment')

  def hasAttributeExtraComment(self) -> bool:
    """Calls Qt's 'bool DomString::hasAttributeExtraComment() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_string_hasAttributeExtraComment')

  def attributeExtraComment(self) -> str:
    """Calls Qt's 'QString DomString::attributeExtraComment() const'."""
    return self.uglySide.call('ritual_cute_dom_string_attributeExtraComment')

  @overload(str)
  def setAttributeExtraComment(self, a: str) -> None:
    """
    Calls Qt's 'void DomString::setAttributeExtraComment(const QString
    &a)'.
    """
    self.uglySide.call('ritual_cute_dom_string_setAttributeExtraComment', a)

  def clearAttributeExtraComment(self) -> None:
    """Calls Qt's 'void DomString::clearAttributeExtraComment()'."""
    self.uglySide.call('ritual_cute_dom_string_clearAttributeExtraComment')

  def hasAttributeId(self) -> bool:
    """Calls Qt's 'bool DomString::hasAttributeId() const'."""
    return self.uglySide.call('ritual_cute_dom_string_hasAttributeId')

  def attributeId(self) -> str:
    """Calls Qt's 'QString DomString::attributeId() const'."""
    return self.uglySide.call('ritual_cute_dom_string_attributeId')

  @overload(str)
  def setAttributeId(self, a: str) -> None:
    """Calls Qt's 'void DomString::setAttributeId(const QString &a)'."""
    self.uglySide.call('ritual_cute_dom_string_setAttributeId', a)

  def clearAttributeId(self) -> None:
    """Calls Qt's 'void DomString::clearAttributeId()'."""
    self.uglySide.call('ritual_cute_dom_string_clearAttributeId')
