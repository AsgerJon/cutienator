"""
DomInclude binding of Qt Designer's ui4_p.h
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


class DomInclude(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomInclude, the element '<include>' of a
  '.ui' file as Qt reads it into memory: what Qt Designer, uic and
  QFormBuilder read a form from, and write one with. Qt declares it in its
  private header 'ui4_p.h', and hands its objects out: a class of a program
  built on QFormBuilder is handed them, and makes them. A program makes one
  as 'DomInclude()', reads a '<include>' into it with 'read', and writes it
  with 'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomInclude' deletes it as it goes, as a setter of its element deletes
  the child it replaces, as 'clear...' and 'read' do, and its cute objects
  then raise RuntimeError, where C++ would read freed memory. A setter
  takes a child the program owns, and this one owns it from there on;
  'take...' gives it back to the program.
  """

  __qt_class__ = 'DomInclude'
  __delete_ritual__ = 'ritual_cute_dom_include_delete'

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomInclude::DomInclude()', which is
    called at the first use: a new DomInclude holding nothing, which
    Python owns.
    """
    #  DomInclude::DomInclude()
    ritual = ('ritual_cute_dom_include_new')
    self._noteCreation(
        DomInclude,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomInclude::read(QXmlStreamReader &reader)': reads
    the element at the reader into this DomInclude. Qt deletes the
    children it replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    self.uglySide.call('ritual_cute_dom_include_read', self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomInclude::write(QXmlStreamWriter &writer, const
    QString &tagName = QString()) const': writes this DomInclude as an
    element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_include_write',
        self._valueOf(writer),
        tagName)

  def text(self) -> str:
    """Calls Qt's 'QString DomInclude::text() const'."""
    return self.uglySide.call('ritual_cute_dom_include_text')

  @overload(str)
  def setText(self, s: str) -> None:
    """Calls Qt's 'void DomInclude::setText(const QString &s)'."""
    self.uglySide.call('ritual_cute_dom_include_setText', s)

  def hasAttributeLocation(self) -> bool:
    """Calls Qt's 'bool DomInclude::hasAttributeLocation() const'."""
    return self.uglySide.call('ritual_cute_dom_include_hasAttributeLocation')

  def attributeLocation(self) -> str:
    """Calls Qt's 'QString DomInclude::attributeLocation() const'."""
    return self.uglySide.call('ritual_cute_dom_include_attributeLocation')

  @overload(str)
  def setAttributeLocation(self, a: str) -> None:
    """
    Calls Qt's 'void DomInclude::setAttributeLocation(const QString &a)'.
    """
    self.uglySide.call('ritual_cute_dom_include_setAttributeLocation', a)

  def clearAttributeLocation(self) -> None:
    """Calls Qt's 'void DomInclude::clearAttributeLocation()'."""
    self.uglySide.call('ritual_cute_dom_include_clearAttributeLocation')

  def hasAttributeImpldecl(self) -> bool:
    """Calls Qt's 'bool DomInclude::hasAttributeImpldecl() const'."""
    return self.uglySide.call('ritual_cute_dom_include_hasAttributeImpldecl')

  def attributeImpldecl(self) -> str:
    """Calls Qt's 'QString DomInclude::attributeImpldecl() const'."""
    return self.uglySide.call('ritual_cute_dom_include_attributeImpldecl')

  @overload(str)
  def setAttributeImpldecl(self, a: str) -> None:
    """
    Calls Qt's 'void DomInclude::setAttributeImpldecl(const QString &a)'.
    """
    self.uglySide.call('ritual_cute_dom_include_setAttributeImpldecl', a)

  def clearAttributeImpldecl(self) -> None:
    """Calls Qt's 'void DomInclude::clearAttributeImpldecl()'."""
    self.uglySide.call('ritual_cute_dom_include_clearAttributeImpldecl')
