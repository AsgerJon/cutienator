"""
DomColor binding of Qt Designer's ui4_p.h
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


class DomColor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomColor, the element '<color>' of a '.ui'
  file as Qt reads it into memory: what Qt Designer, uic and QFormBuilder
  read a form from, and write one with. Qt declares it in its private
  header 'ui4_p.h', and hands its objects out: a class of a program built
  on QFormBuilder is handed them, and makes them. A program makes one as
  'DomColor()', reads a '<color>' into it with 'read', and writes it with
  'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomColor' deletes it as it goes, as a setter of its element deletes the
  child it replaces, as 'clear...' and 'read' do, and its cute objects then
  raise RuntimeError, where C++ would read freed memory. A setter takes a
  child the program owns, and this one owns it from there on; 'take...'
  gives it back to the program.
  """

  __qt_class__ = 'DomColor'
  __delete_ritual__ = 'ritual_cute_dom_color_delete'

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomColor::DomColor()', which is
    called at the first use: a new DomColor holding nothing, which Python
    owns.
    """
    #  DomColor::DomColor()
    ritual = ('ritual_cute_dom_color_new')
    self._noteCreation(
        DomColor,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomColor::read(QXmlStreamReader &reader)': reads the
    element at the reader into this DomColor. Qt deletes the children it
    replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    self.uglySide.call('ritual_cute_dom_color_read', self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomColor::write(QXmlStreamWriter &writer, const
    QString &tagName = QString()) const': writes this DomColor as an
    element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_color_write',
        self._valueOf(writer),
        tagName)

  def hasAttributeAlpha(self) -> bool:
    """Calls Qt's 'bool DomColor::hasAttributeAlpha() const'."""
    return self.uglySide.call('ritual_cute_dom_color_hasAttributeAlpha')

  def attributeAlpha(self) -> int:
    """Calls Qt's 'int DomColor::attributeAlpha() const'."""
    return self.uglySide.call('ritual_cute_dom_color_attributeAlpha')

  @overload(int)
  def setAttributeAlpha(self, a: int) -> None:
    """Calls Qt's 'void DomColor::setAttributeAlpha(int a)'."""
    self.uglySide.call('ritual_cute_dom_color_setAttributeAlpha', a)

  def clearAttributeAlpha(self) -> None:
    """Calls Qt's 'void DomColor::clearAttributeAlpha()'."""
    self.uglySide.call('ritual_cute_dom_color_clearAttributeAlpha')

  def elementRed(self) -> int:
    """Calls Qt's 'int DomColor::elementRed() const'."""
    return self.uglySide.call('ritual_cute_dom_color_elementRed')

  @overload(int)
  def setElementRed(self, a: int) -> None:
    """Calls Qt's 'void DomColor::setElementRed(int a)'."""
    self.uglySide.call('ritual_cute_dom_color_setElementRed', a)

  def hasElementRed(self) -> bool:
    """Calls Qt's 'bool DomColor::hasElementRed() const'."""
    return self.uglySide.call('ritual_cute_dom_color_hasElementRed')

  def clearElementRed(self) -> None:
    """Calls Qt's 'void DomColor::clearElementRed()'."""
    self.uglySide.call('ritual_cute_dom_color_clearElementRed')

  def elementGreen(self) -> int:
    """Calls Qt's 'int DomColor::elementGreen() const'."""
    return self.uglySide.call('ritual_cute_dom_color_elementGreen')

  @overload(int)
  def setElementGreen(self, a: int) -> None:
    """Calls Qt's 'void DomColor::setElementGreen(int a)'."""
    self.uglySide.call('ritual_cute_dom_color_setElementGreen', a)

  def hasElementGreen(self) -> bool:
    """Calls Qt's 'bool DomColor::hasElementGreen() const'."""
    return self.uglySide.call('ritual_cute_dom_color_hasElementGreen')

  def clearElementGreen(self) -> None:
    """Calls Qt's 'void DomColor::clearElementGreen()'."""
    self.uglySide.call('ritual_cute_dom_color_clearElementGreen')

  def elementBlue(self) -> int:
    """Calls Qt's 'int DomColor::elementBlue() const'."""
    return self.uglySide.call('ritual_cute_dom_color_elementBlue')

  @overload(int)
  def setElementBlue(self, a: int) -> None:
    """Calls Qt's 'void DomColor::setElementBlue(int a)'."""
    self.uglySide.call('ritual_cute_dom_color_setElementBlue', a)

  def hasElementBlue(self) -> bool:
    """Calls Qt's 'bool DomColor::hasElementBlue() const'."""
    return self.uglySide.call('ritual_cute_dom_color_hasElementBlue')

  def clearElementBlue(self) -> None:
    """Calls Qt's 'void DomColor::clearElementBlue()'."""
    self.uglySide.call('ritual_cute_dom_color_clearElementBlue')
