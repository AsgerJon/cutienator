"""
DomFont binding of Qt Designer's ui4_p.h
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


class DomFont(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomFont, the element '<font>' of a '.ui'
  file as Qt reads it into memory: what Qt Designer, uic and QFormBuilder
  read a form from, and write one with. Qt declares it in its private
  header 'ui4_p.h', and hands its objects out: a class of a program built
  on QFormBuilder is handed them, and makes them. A program makes one as
  'DomFont()', reads a '<font>' into it with 'read', and writes it with
  'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive; 'DomFont'
  deletes it as it goes, as a setter of its element deletes the child it
  replaces, as 'clear...' and 'read' do, and its cute objects then raise
  RuntimeError, where C++ would read freed memory. A setter takes a child
  the program owns, and this one owns it from there on; 'take...' gives it
  back to the program.
  """

  __qt_class__ = 'DomFont'
  __delete_ritual__ = 'ritual_cute_dom_font_delete'

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomFont::DomFont()', which is called
    at the first use: a new DomFont holding nothing, which Python owns.
    """
    #  DomFont::DomFont()
    ritual = ('ritual_cute_dom_font_new')
    self._noteCreation(
        DomFont,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomFont::read(QXmlStreamReader &reader)': reads the
    element at the reader into this DomFont. Qt deletes the children it
    replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    self.uglySide.call('ritual_cute_dom_font_read', self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomFont::write(QXmlStreamWriter &writer, const
    QString &tagName = QString()) const': writes this DomFont as an
    element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_font_write',
        self._valueOf(writer),
        tagName)

  def elementFamily(self) -> str:
    """Calls Qt's 'QString DomFont::elementFamily() const'."""
    return self.uglySide.call('ritual_cute_dom_font_elementFamily')

  @overload(str)
  def setElementFamily(self, a: str) -> None:
    """Calls Qt's 'void DomFont::setElementFamily(const QString &a)'."""
    self.uglySide.call('ritual_cute_dom_font_setElementFamily', a)

  def hasElementFamily(self) -> bool:
    """Calls Qt's 'bool DomFont::hasElementFamily() const'."""
    return self.uglySide.call('ritual_cute_dom_font_hasElementFamily')

  def clearElementFamily(self) -> None:
    """Calls Qt's 'void DomFont::clearElementFamily()'."""
    self.uglySide.call('ritual_cute_dom_font_clearElementFamily')

  def elementPointSize(self) -> int:
    """Calls Qt's 'int DomFont::elementPointSize() const'."""
    return self.uglySide.call('ritual_cute_dom_font_elementPointSize')

  @overload(int)
  def setElementPointSize(self, a: int) -> None:
    """Calls Qt's 'void DomFont::setElementPointSize(int a)'."""
    self.uglySide.call('ritual_cute_dom_font_setElementPointSize', a)

  def hasElementPointSize(self) -> bool:
    """Calls Qt's 'bool DomFont::hasElementPointSize() const'."""
    return self.uglySide.call('ritual_cute_dom_font_hasElementPointSize')

  def clearElementPointSize(self) -> None:
    """Calls Qt's 'void DomFont::clearElementPointSize()'."""
    self.uglySide.call('ritual_cute_dom_font_clearElementPointSize')

  def elementWeight(self) -> int:
    """Calls Qt's 'int DomFont::elementWeight() const'."""
    return self.uglySide.call('ritual_cute_dom_font_elementWeight')

  @overload(int)
  def setElementWeight(self, a: int) -> None:
    """Calls Qt's 'void DomFont::setElementWeight(int a)'."""
    self.uglySide.call('ritual_cute_dom_font_setElementWeight', a)

  def hasElementWeight(self) -> bool:
    """Calls Qt's 'bool DomFont::hasElementWeight() const'."""
    return self.uglySide.call('ritual_cute_dom_font_hasElementWeight')

  def clearElementWeight(self) -> None:
    """Calls Qt's 'void DomFont::clearElementWeight()'."""
    self.uglySide.call('ritual_cute_dom_font_clearElementWeight')

  def elementItalic(self) -> bool:
    """Calls Qt's 'bool DomFont::elementItalic() const'."""
    return self.uglySide.call('ritual_cute_dom_font_elementItalic')

  @overload(bool)
  def setElementItalic(self, a: bool) -> None:
    """Calls Qt's 'void DomFont::setElementItalic(bool a)'."""
    self.uglySide.call('ritual_cute_dom_font_setElementItalic', a)

  def hasElementItalic(self) -> bool:
    """Calls Qt's 'bool DomFont::hasElementItalic() const'."""
    return self.uglySide.call('ritual_cute_dom_font_hasElementItalic')

  def clearElementItalic(self) -> None:
    """Calls Qt's 'void DomFont::clearElementItalic()'."""
    self.uglySide.call('ritual_cute_dom_font_clearElementItalic')

  def elementBold(self) -> bool:
    """Calls Qt's 'bool DomFont::elementBold() const'."""
    return self.uglySide.call('ritual_cute_dom_font_elementBold')

  @overload(bool)
  def setElementBold(self, a: bool) -> None:
    """Calls Qt's 'void DomFont::setElementBold(bool a)'."""
    self.uglySide.call('ritual_cute_dom_font_setElementBold', a)

  def hasElementBold(self) -> bool:
    """Calls Qt's 'bool DomFont::hasElementBold() const'."""
    return self.uglySide.call('ritual_cute_dom_font_hasElementBold')

  def clearElementBold(self) -> None:
    """Calls Qt's 'void DomFont::clearElementBold()'."""
    self.uglySide.call('ritual_cute_dom_font_clearElementBold')

  def elementUnderline(self) -> bool:
    """Calls Qt's 'bool DomFont::elementUnderline() const'."""
    return self.uglySide.call('ritual_cute_dom_font_elementUnderline')

  @overload(bool)
  def setElementUnderline(self, a: bool) -> None:
    """Calls Qt's 'void DomFont::setElementUnderline(bool a)'."""
    self.uglySide.call('ritual_cute_dom_font_setElementUnderline', a)

  def hasElementUnderline(self) -> bool:
    """Calls Qt's 'bool DomFont::hasElementUnderline() const'."""
    return self.uglySide.call('ritual_cute_dom_font_hasElementUnderline')

  def clearElementUnderline(self) -> None:
    """Calls Qt's 'void DomFont::clearElementUnderline()'."""
    self.uglySide.call('ritual_cute_dom_font_clearElementUnderline')

  def elementStrikeOut(self) -> bool:
    """Calls Qt's 'bool DomFont::elementStrikeOut() const'."""
    return self.uglySide.call('ritual_cute_dom_font_elementStrikeOut')

  @overload(bool)
  def setElementStrikeOut(self, a: bool) -> None:
    """Calls Qt's 'void DomFont::setElementStrikeOut(bool a)'."""
    self.uglySide.call('ritual_cute_dom_font_setElementStrikeOut', a)

  def hasElementStrikeOut(self) -> bool:
    """Calls Qt's 'bool DomFont::hasElementStrikeOut() const'."""
    return self.uglySide.call('ritual_cute_dom_font_hasElementStrikeOut')

  def clearElementStrikeOut(self) -> None:
    """Calls Qt's 'void DomFont::clearElementStrikeOut()'."""
    self.uglySide.call('ritual_cute_dom_font_clearElementStrikeOut')

  def elementAntialiasing(self) -> bool:
    """Calls Qt's 'bool DomFont::elementAntialiasing() const'."""
    return self.uglySide.call('ritual_cute_dom_font_elementAntialiasing')

  @overload(bool)
  def setElementAntialiasing(self, a: bool) -> None:
    """Calls Qt's 'void DomFont::setElementAntialiasing(bool a)'."""
    self.uglySide.call('ritual_cute_dom_font_setElementAntialiasing', a)

  def hasElementAntialiasing(self) -> bool:
    """Calls Qt's 'bool DomFont::hasElementAntialiasing() const'."""
    return self.uglySide.call('ritual_cute_dom_font_hasElementAntialiasing')

  def clearElementAntialiasing(self) -> None:
    """Calls Qt's 'void DomFont::clearElementAntialiasing()'."""
    self.uglySide.call('ritual_cute_dom_font_clearElementAntialiasing')

  def elementStyleStrategy(self) -> str:
    """Calls Qt's 'QString DomFont::elementStyleStrategy() const'."""
    return self.uglySide.call('ritual_cute_dom_font_elementStyleStrategy')

  @overload(str)
  def setElementStyleStrategy(self, a: str) -> None:
    """
    Calls Qt's 'void DomFont::setElementStyleStrategy(const QString &a)'.
    """
    self.uglySide.call('ritual_cute_dom_font_setElementStyleStrategy', a)

  def hasElementStyleStrategy(self) -> bool:
    """Calls Qt's 'bool DomFont::hasElementStyleStrategy() const'."""
    return self.uglySide.call('ritual_cute_dom_font_hasElementStyleStrategy')

  def clearElementStyleStrategy(self) -> None:
    """Calls Qt's 'void DomFont::clearElementStyleStrategy()'."""
    self.uglySide.call('ritual_cute_dom_font_clearElementStyleStrategy')

  def elementKerning(self) -> bool:
    """Calls Qt's 'bool DomFont::elementKerning() const'."""
    return self.uglySide.call('ritual_cute_dom_font_elementKerning')

  @overload(bool)
  def setElementKerning(self, a: bool) -> None:
    """Calls Qt's 'void DomFont::setElementKerning(bool a)'."""
    self.uglySide.call('ritual_cute_dom_font_setElementKerning', a)

  def hasElementKerning(self) -> bool:
    """Calls Qt's 'bool DomFont::hasElementKerning() const'."""
    return self.uglySide.call('ritual_cute_dom_font_hasElementKerning')

  def clearElementKerning(self) -> None:
    """Calls Qt's 'void DomFont::clearElementKerning()'."""
    self.uglySide.call('ritual_cute_dom_font_clearElementKerning')

  def elementHintingPreference(self) -> str:
    """Calls Qt's 'QString DomFont::elementHintingPreference() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_font_elementHintingPreference')

  @overload(str)
  def setElementHintingPreference(self, a: str) -> None:
    """
    Calls Qt's 'void DomFont::setElementHintingPreference(const QString
    &a)'.
    """
    self.uglySide.call('ritual_cute_dom_font_setElementHintingPreference', a)

  def hasElementHintingPreference(self) -> bool:
    """Calls Qt's 'bool DomFont::hasElementHintingPreference() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_font_hasElementHintingPreference')

  def clearElementHintingPreference(self) -> None:
    """Calls Qt's 'void DomFont::clearElementHintingPreference()'."""
    self.uglySide.call('ritual_cute_dom_font_clearElementHintingPreference')

  def elementFontWeight(self) -> str:
    """Calls Qt's 'QString DomFont::elementFontWeight() const'."""
    return self.uglySide.call('ritual_cute_dom_font_elementFontWeight')

  @overload(str)
  def setElementFontWeight(self, a: str) -> None:
    """Calls Qt's 'void DomFont::setElementFontWeight(const QString &a)'."""
    self.uglySide.call('ritual_cute_dom_font_setElementFontWeight', a)

  def hasElementFontWeight(self) -> bool:
    """Calls Qt's 'bool DomFont::hasElementFontWeight() const'."""
    return self.uglySide.call('ritual_cute_dom_font_hasElementFontWeight')

  def clearElementFontWeight(self) -> None:
    """Calls Qt's 'void DomFont::clearElementFontWeight()'."""
    self.uglySide.call('ritual_cute_dom_font_clearElementFontWeight')
