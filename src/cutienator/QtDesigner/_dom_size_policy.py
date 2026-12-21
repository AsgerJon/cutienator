"""
DomSizePolicy binding of Qt Designer's ui4_p.h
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


class DomSizePolicy(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomSizePolicy, the element '<sizepolicy>'
  of a '.ui' file as Qt reads it into memory: what Qt Designer, uic and
  QFormBuilder read a form from, and write one with. Qt declares it in its
  private header 'ui4_p.h', and hands its objects out: a class of a program
  built on QFormBuilder is handed them, and makes them. A program makes one
  as 'DomSizePolicy()', reads a '<sizepolicy>' into it with 'read', and
  writes it with 'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomSizePolicy' deletes it as it goes, as a setter of its element deletes
  the child it replaces, as 'clear...' and 'read' do, and its cute objects
  then raise RuntimeError, where C++ would read freed memory. A setter
  takes a child the program owns, and this one owns it from there on;
  'take...' gives it back to the program.
  """

  __qt_class__ = 'DomSizePolicy'
  __delete_ritual__ = 'ritual_cute_dom_size_policy_delete'

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomSizePolicy::DomSizePolicy()',
    which is called at the first use: a new DomSizePolicy holding
    nothing, which Python owns.
    """
    #  DomSizePolicy::DomSizePolicy()
    ritual = ('ritual_cute_dom_size_policy_new')
    self._noteCreation(
        DomSizePolicy,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomSizePolicy::read(QXmlStreamReader &reader)':
    reads the element at the reader into this DomSizePolicy. Qt deletes
    the children it replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    self.uglySide.call(
        'ritual_cute_dom_size_policy_read',
        self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomSizePolicy::write(QXmlStreamWriter &writer, const
    QString &tagName = QString()) const': writes this DomSizePolicy as an
    element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_size_policy_write',
        self._valueOf(writer),
        tagName)

  def hasAttributeHSizeType(self) -> bool:
    """Calls Qt's 'bool DomSizePolicy::hasAttributeHSizeType() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_size_policy_hasAttributeHSizeType')

  def attributeHSizeType(self) -> str:
    """Calls Qt's 'QString DomSizePolicy::attributeHSizeType() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_size_policy_attributeHSizeType')

  @overload(str)
  def setAttributeHSizeType(self, a: str) -> None:
    """
    Calls Qt's 'void DomSizePolicy::setAttributeHSizeType(const QString
    &a)'.
    """
    self.uglySide.call(
        'ritual_cute_dom_size_policy_setAttributeHSizeType',
        a)

  def clearAttributeHSizeType(self) -> None:
    """Calls Qt's 'void DomSizePolicy::clearAttributeHSizeType()'."""
    self.uglySide.call('ritual_cute_dom_size_policy_clearAttributeHSizeType')

  def hasAttributeVSizeType(self) -> bool:
    """Calls Qt's 'bool DomSizePolicy::hasAttributeVSizeType() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_size_policy_hasAttributeVSizeType')

  def attributeVSizeType(self) -> str:
    """Calls Qt's 'QString DomSizePolicy::attributeVSizeType() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_size_policy_attributeVSizeType')

  @overload(str)
  def setAttributeVSizeType(self, a: str) -> None:
    """
    Calls Qt's 'void DomSizePolicy::setAttributeVSizeType(const QString
    &a)'.
    """
    self.uglySide.call(
        'ritual_cute_dom_size_policy_setAttributeVSizeType',
        a)

  def clearAttributeVSizeType(self) -> None:
    """Calls Qt's 'void DomSizePolicy::clearAttributeVSizeType()'."""
    self.uglySide.call('ritual_cute_dom_size_policy_clearAttributeVSizeType')

  def elementHSizeType(self) -> int:
    """Calls Qt's 'int DomSizePolicy::elementHSizeType() const'."""
    return self.uglySide.call('ritual_cute_dom_size_policy_elementHSizeType')

  @overload(int)
  def setElementHSizeType(self, a: int) -> None:
    """Calls Qt's 'void DomSizePolicy::setElementHSizeType(int a)'."""
    self.uglySide.call('ritual_cute_dom_size_policy_setElementHSizeType', a)

  def hasElementHSizeType(self) -> bool:
    """Calls Qt's 'bool DomSizePolicy::hasElementHSizeType() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_size_policy_hasElementHSizeType')

  def clearElementHSizeType(self) -> None:
    """Calls Qt's 'void DomSizePolicy::clearElementHSizeType()'."""
    self.uglySide.call('ritual_cute_dom_size_policy_clearElementHSizeType')

  def elementVSizeType(self) -> int:
    """Calls Qt's 'int DomSizePolicy::elementVSizeType() const'."""
    return self.uglySide.call('ritual_cute_dom_size_policy_elementVSizeType')

  @overload(int)
  def setElementVSizeType(self, a: int) -> None:
    """Calls Qt's 'void DomSizePolicy::setElementVSizeType(int a)'."""
    self.uglySide.call('ritual_cute_dom_size_policy_setElementVSizeType', a)

  def hasElementVSizeType(self) -> bool:
    """Calls Qt's 'bool DomSizePolicy::hasElementVSizeType() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_size_policy_hasElementVSizeType')

  def clearElementVSizeType(self) -> None:
    """Calls Qt's 'void DomSizePolicy::clearElementVSizeType()'."""
    self.uglySide.call('ritual_cute_dom_size_policy_clearElementVSizeType')

  def elementHorStretch(self) -> int:
    """Calls Qt's 'int DomSizePolicy::elementHorStretch() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_size_policy_elementHorStretch')

  @overload(int)
  def setElementHorStretch(self, a: int) -> None:
    """Calls Qt's 'void DomSizePolicy::setElementHorStretch(int a)'."""
    self.uglySide.call('ritual_cute_dom_size_policy_setElementHorStretch', a)

  def hasElementHorStretch(self) -> bool:
    """Calls Qt's 'bool DomSizePolicy::hasElementHorStretch() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_size_policy_hasElementHorStretch')

  def clearElementHorStretch(self) -> None:
    """Calls Qt's 'void DomSizePolicy::clearElementHorStretch()'."""
    self.uglySide.call('ritual_cute_dom_size_policy_clearElementHorStretch')

  def elementVerStretch(self) -> int:
    """Calls Qt's 'int DomSizePolicy::elementVerStretch() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_size_policy_elementVerStretch')

  @overload(int)
  def setElementVerStretch(self, a: int) -> None:
    """Calls Qt's 'void DomSizePolicy::setElementVerStretch(int a)'."""
    self.uglySide.call('ritual_cute_dom_size_policy_setElementVerStretch', a)

  def hasElementVerStretch(self) -> bool:
    """Calls Qt's 'bool DomSizePolicy::hasElementVerStretch() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_size_policy_hasElementVerStretch')

  def clearElementVerStretch(self) -> None:
    """Calls Qt's 'void DomSizePolicy::clearElementVerStretch()'."""
    self.uglySide.call('ritual_cute_dom_size_policy_clearElementVerStretch')
