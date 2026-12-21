"""
DomResourcePixmap binding of Qt Designer's ui4_p.h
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


class DomResourcePixmap(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomResourcePixmap, the element
  '<resourcepixmap>' of a '.ui' file as Qt reads it into memory: what Qt
  Designer, uic and QFormBuilder read a form from, and write one with. Qt
  declares it in its private header 'ui4_p.h', and hands its objects out: a
  class of a program built on QFormBuilder is handed them, and makes them.
  A program makes one as 'DomResourcePixmap()', reads a '<resourcepixmap>'
  into it with 'read', and writes it with 'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomResourcePixmap' deletes it as it goes, as a setter of its element
  deletes the child it replaces, as 'clear...' and 'read' do, and its cute
  objects then raise RuntimeError, where C++ would read freed memory. A
  setter takes a child the program owns, and this one owns it from there
  on; 'take...' gives it back to the program.
  """

  __qt_class__ = 'DomResourcePixmap'
  __delete_ritual__ = 'ritual_cute_dom_resource_pixmap_delete'

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'DomResourcePixmap::DomResourcePixmap()', which is called at the
    first use: a new DomResourcePixmap holding nothing, which Python
    owns.
    """
    #  DomResourcePixmap::DomResourcePixmap()
    ritual = ('ritual_cute_dom_resource_pixmap_new')
    self._noteCreation(
        DomResourcePixmap,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomResourcePixmap::read(QXmlStreamReader &reader)':
    reads the element at the reader into this DomResourcePixmap. Qt
    deletes the children it replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    self.uglySide.call(
        'ritual_cute_dom_resource_pixmap_read',
        self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomResourcePixmap::write(QXmlStreamWriter &writer,
    const QString &tagName = QString()) const': writes this
    DomResourcePixmap as an element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_resource_pixmap_write',
        self._valueOf(writer),
        tagName)

  def text(self) -> str:
    """Calls Qt's 'QString DomResourcePixmap::text() const'."""
    return self.uglySide.call('ritual_cute_dom_resource_pixmap_text')

  @overload(str)
  def setText(self, s: str) -> None:
    """Calls Qt's 'void DomResourcePixmap::setText(const QString &s)'."""
    self.uglySide.call('ritual_cute_dom_resource_pixmap_setText', s)

  def hasAttributeResource(self) -> bool:
    """Calls Qt's 'bool DomResourcePixmap::hasAttributeResource() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_resource_pixmap_hasAttributeResource')

  def attributeResource(self) -> str:
    """Calls Qt's 'QString DomResourcePixmap::attributeResource() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_resource_pixmap_attributeResource')

  @overload(str)
  def setAttributeResource(self, a: str) -> None:
    """
    Calls Qt's 'void DomResourcePixmap::setAttributeResource(const
    QString &a)'.
    """
    self.uglySide.call(
        'ritual_cute_dom_resource_pixmap_setAttributeResource',
        a)

  def clearAttributeResource(self) -> None:
    """Calls Qt's 'void DomResourcePixmap::clearAttributeResource()'."""
    self.uglySide.call(
        'ritual_cute_dom_resource_pixmap_clearAttributeResource')

  def hasAttributeAlias(self) -> bool:
    """Calls Qt's 'bool DomResourcePixmap::hasAttributeAlias() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_resource_pixmap_hasAttributeAlias')

  def attributeAlias(self) -> str:
    """Calls Qt's 'QString DomResourcePixmap::attributeAlias() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_resource_pixmap_attributeAlias')

  @overload(str)
  def setAttributeAlias(self, a: str) -> None:
    """
    Calls Qt's 'void DomResourcePixmap::setAttributeAlias(const QString
    &a)'.
    """
    self.uglySide.call(
        'ritual_cute_dom_resource_pixmap_setAttributeAlias',
        a)

  def clearAttributeAlias(self) -> None:
    """Calls Qt's 'void DomResourcePixmap::clearAttributeAlias()'."""
    self.uglySide.call('ritual_cute_dom_resource_pixmap_clearAttributeAlias')
