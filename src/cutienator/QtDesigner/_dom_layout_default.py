"""
DomLayoutDefault binding of Qt Designer's ui4_p.h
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


class DomLayoutDefault(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomLayoutDefault, the element
  '<layoutdefault>' of a '.ui' file as Qt reads it into memory: what Qt
  Designer, uic and QFormBuilder read a form from, and write one with. Qt
  declares it in its private header 'ui4_p.h', and hands its objects out: a
  class of a program built on QFormBuilder is handed them, and makes them.
  A program makes one as 'DomLayoutDefault()', reads a '<layoutdefault>'
  into it with 'read', and writes it with 'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomLayoutDefault' deletes it as it goes, as a setter of its element
  deletes the child it replaces, as 'clear...' and 'read' do, and its cute
  objects then raise RuntimeError, where C++ would read freed memory. A
  setter takes a child the program owns, and this one owns it from there
  on; 'take...' gives it back to the program.
  """

  __qt_class__ = 'DomLayoutDefault'
  __delete_ritual__ = 'ritual_cute_dom_layout_default_delete'

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'DomLayoutDefault::DomLayoutDefault()', which is called at the first
    use: a new DomLayoutDefault holding nothing, which Python owns.
    """
    #  DomLayoutDefault::DomLayoutDefault()
    ritual = ('ritual_cute_dom_layout_default_new')
    self._noteCreation(
        DomLayoutDefault,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomLayoutDefault::read(QXmlStreamReader &reader)':
    reads the element at the reader into this DomLayoutDefault. Qt
    deletes the children it replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    self.uglySide.call(
        'ritual_cute_dom_layout_default_read',
        self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomLayoutDefault::write(QXmlStreamWriter &writer,
    const QString &tagName = QString()) const': writes this
    DomLayoutDefault as an element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_layout_default_write',
        self._valueOf(writer),
        tagName)

  def hasAttributeSpacing(self) -> bool:
    """Calls Qt's 'bool DomLayoutDefault::hasAttributeSpacing() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_layout_default_hasAttributeSpacing')

  def attributeSpacing(self) -> int:
    """Calls Qt's 'int DomLayoutDefault::attributeSpacing() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_layout_default_attributeSpacing')

  @overload(int)
  def setAttributeSpacing(self, a: int) -> None:
    """Calls Qt's 'void DomLayoutDefault::setAttributeSpacing(int a)'."""
    self.uglySide.call(
        'ritual_cute_dom_layout_default_setAttributeSpacing',
        a)

  def clearAttributeSpacing(self) -> None:
    """Calls Qt's 'void DomLayoutDefault::clearAttributeSpacing()'."""
    self.uglySide.call(
        'ritual_cute_dom_layout_default_clearAttributeSpacing')

  def hasAttributeMargin(self) -> bool:
    """Calls Qt's 'bool DomLayoutDefault::hasAttributeMargin() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_layout_default_hasAttributeMargin')

  def attributeMargin(self) -> int:
    """Calls Qt's 'int DomLayoutDefault::attributeMargin() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_layout_default_attributeMargin')

  @overload(int)
  def setAttributeMargin(self, a: int) -> None:
    """Calls Qt's 'void DomLayoutDefault::setAttributeMargin(int a)'."""
    self.uglySide.call(
        'ritual_cute_dom_layout_default_setAttributeMargin',
        a)

  def clearAttributeMargin(self) -> None:
    """Calls Qt's 'void DomLayoutDefault::clearAttributeMargin()'."""
    self.uglySide.call('ritual_cute_dom_layout_default_clearAttributeMargin')
