"""
DomConnectionHint binding of Qt Designer's ui4_p.h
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


class DomConnectionHint(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomConnectionHint, the element
  '<connectionhint>' of a '.ui' file as Qt reads it into memory: what Qt
  Designer, uic and QFormBuilder read a form from, and write one with. Qt
  declares it in its private header 'ui4_p.h', and hands its objects out: a
  class of a program built on QFormBuilder is handed them, and makes them.
  A program makes one as 'DomConnectionHint()', reads a '<connectionhint>'
  into it with 'read', and writes it with 'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomConnectionHint' deletes it as it goes, as a setter of its element
  deletes the child it replaces, as 'clear...' and 'read' do, and its cute
  objects then raise RuntimeError, where C++ would read freed memory. A
  setter takes a child the program owns, and this one owns it from there
  on; 'take...' gives it back to the program.
  """

  __qt_class__ = 'DomConnectionHint'
  __delete_ritual__ = 'ritual_cute_dom_connection_hint_delete'

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'DomConnectionHint::DomConnectionHint()', which is called at the
    first use: a new DomConnectionHint holding nothing, which Python
    owns.
    """
    #  DomConnectionHint::DomConnectionHint()
    ritual = ('ritual_cute_dom_connection_hint_new')
    self._noteCreation(
        DomConnectionHint,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomConnectionHint::read(QXmlStreamReader &reader)':
    reads the element at the reader into this DomConnectionHint. Qt
    deletes the children it replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    self.uglySide.call(
        'ritual_cute_dom_connection_hint_read',
        self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomConnectionHint::write(QXmlStreamWriter &writer,
    const QString &tagName = QString()) const': writes this
    DomConnectionHint as an element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_connection_hint_write',
        self._valueOf(writer),
        tagName)

  def hasAttributeType(self) -> bool:
    """Calls Qt's 'bool DomConnectionHint::hasAttributeType() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_connection_hint_hasAttributeType')

  def attributeType(self) -> str:
    """Calls Qt's 'QString DomConnectionHint::attributeType() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_connection_hint_attributeType')

  @overload(str)
  def setAttributeType(self, a: str) -> None:
    """
    Calls Qt's 'void DomConnectionHint::setAttributeType(const QString
    &a)'.
    """
    self.uglySide.call('ritual_cute_dom_connection_hint_setAttributeType', a)

  def clearAttributeType(self) -> None:
    """Calls Qt's 'void DomConnectionHint::clearAttributeType()'."""
    self.uglySide.call('ritual_cute_dom_connection_hint_clearAttributeType')

  def elementX(self) -> int:
    """Calls Qt's 'int DomConnectionHint::elementX() const'."""
    return self.uglySide.call('ritual_cute_dom_connection_hint_elementX')

  @overload(int)
  def setElementX(self, a: int) -> None:
    """Calls Qt's 'void DomConnectionHint::setElementX(int a)'."""
    self.uglySide.call('ritual_cute_dom_connection_hint_setElementX', a)

  def hasElementX(self) -> bool:
    """Calls Qt's 'bool DomConnectionHint::hasElementX() const'."""
    return self.uglySide.call('ritual_cute_dom_connection_hint_hasElementX')

  def clearElementX(self) -> None:
    """Calls Qt's 'void DomConnectionHint::clearElementX()'."""
    self.uglySide.call('ritual_cute_dom_connection_hint_clearElementX')

  def elementY(self) -> int:
    """Calls Qt's 'int DomConnectionHint::elementY() const'."""
    return self.uglySide.call('ritual_cute_dom_connection_hint_elementY')

  @overload(int)
  def setElementY(self, a: int) -> None:
    """Calls Qt's 'void DomConnectionHint::setElementY(int a)'."""
    self.uglySide.call('ritual_cute_dom_connection_hint_setElementY', a)

  def hasElementY(self) -> bool:
    """Calls Qt's 'bool DomConnectionHint::hasElementY() const'."""
    return self.uglySide.call('ritual_cute_dom_connection_hint_hasElementY')

  def clearElementY(self) -> None:
    """Calls Qt's 'void DomConnectionHint::clearElementY()'."""
    self.uglySide.call('ritual_cute_dom_connection_hint_clearElementY')
