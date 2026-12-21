"""
DomRect binding of Qt Designer's ui4_p.h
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


class DomRect(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomRect, the element '<rect>' of a '.ui'
  file as Qt reads it into memory: what Qt Designer, uic and QFormBuilder
  read a form from, and write one with. Qt declares it in its private
  header 'ui4_p.h', and hands its objects out: a class of a program built
  on QFormBuilder is handed them, and makes them. A program makes one as
  'DomRect()', reads a '<rect>' into it with 'read', and writes it with
  'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive; 'DomRect'
  deletes it as it goes, as a setter of its element deletes the child it
  replaces, as 'clear...' and 'read' do, and its cute objects then raise
  RuntimeError, where C++ would read freed memory. A setter takes a child
  the program owns, and this one owns it from there on; 'take...' gives it
  back to the program.
  """

  __qt_class__ = 'DomRect'
  __delete_ritual__ = 'ritual_cute_dom_rect_delete'

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomRect::DomRect()', which is called
    at the first use: a new DomRect holding nothing, which Python owns.
    """
    #  DomRect::DomRect()
    ritual = ('ritual_cute_dom_rect_new')
    self._noteCreation(
        DomRect,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomRect::read(QXmlStreamReader &reader)': reads the
    element at the reader into this DomRect. Qt deletes the children it
    replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    self.uglySide.call('ritual_cute_dom_rect_read', self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomRect::write(QXmlStreamWriter &writer, const
    QString &tagName = QString()) const': writes this DomRect as an
    element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_rect_write',
        self._valueOf(writer),
        tagName)

  def elementX(self) -> int:
    """Calls Qt's 'int DomRect::elementX() const'."""
    return self.uglySide.call('ritual_cute_dom_rect_elementX')

  @overload(int)
  def setElementX(self, a: int) -> None:
    """Calls Qt's 'void DomRect::setElementX(int a)'."""
    self.uglySide.call('ritual_cute_dom_rect_setElementX', a)

  def hasElementX(self) -> bool:
    """Calls Qt's 'bool DomRect::hasElementX() const'."""
    return self.uglySide.call('ritual_cute_dom_rect_hasElementX')

  def clearElementX(self) -> None:
    """Calls Qt's 'void DomRect::clearElementX()'."""
    self.uglySide.call('ritual_cute_dom_rect_clearElementX')

  def elementY(self) -> int:
    """Calls Qt's 'int DomRect::elementY() const'."""
    return self.uglySide.call('ritual_cute_dom_rect_elementY')

  @overload(int)
  def setElementY(self, a: int) -> None:
    """Calls Qt's 'void DomRect::setElementY(int a)'."""
    self.uglySide.call('ritual_cute_dom_rect_setElementY', a)

  def hasElementY(self) -> bool:
    """Calls Qt's 'bool DomRect::hasElementY() const'."""
    return self.uglySide.call('ritual_cute_dom_rect_hasElementY')

  def clearElementY(self) -> None:
    """Calls Qt's 'void DomRect::clearElementY()'."""
    self.uglySide.call('ritual_cute_dom_rect_clearElementY')

  def elementWidth(self) -> int:
    """Calls Qt's 'int DomRect::elementWidth() const'."""
    return self.uglySide.call('ritual_cute_dom_rect_elementWidth')

  @overload(int)
  def setElementWidth(self, a: int) -> None:
    """Calls Qt's 'void DomRect::setElementWidth(int a)'."""
    self.uglySide.call('ritual_cute_dom_rect_setElementWidth', a)

  def hasElementWidth(self) -> bool:
    """Calls Qt's 'bool DomRect::hasElementWidth() const'."""
    return self.uglySide.call('ritual_cute_dom_rect_hasElementWidth')

  def clearElementWidth(self) -> None:
    """Calls Qt's 'void DomRect::clearElementWidth()'."""
    self.uglySide.call('ritual_cute_dom_rect_clearElementWidth')

  def elementHeight(self) -> int:
    """Calls Qt's 'int DomRect::elementHeight() const'."""
    return self.uglySide.call('ritual_cute_dom_rect_elementHeight')

  @overload(int)
  def setElementHeight(self, a: int) -> None:
    """Calls Qt's 'void DomRect::setElementHeight(int a)'."""
    self.uglySide.call('ritual_cute_dom_rect_setElementHeight', a)

  def hasElementHeight(self) -> bool:
    """Calls Qt's 'bool DomRect::hasElementHeight() const'."""
    return self.uglySide.call('ritual_cute_dom_rect_hasElementHeight')

  def clearElementHeight(self) -> None:
    """Calls Qt's 'void DomRect::clearElementHeight()'."""
    self.uglySide.call('ritual_cute_dom_rect_clearElementHeight')
