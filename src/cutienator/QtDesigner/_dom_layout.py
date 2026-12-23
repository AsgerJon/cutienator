"""
DomLayout binding of Qt Designer's ui4_p.h
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
#  (his word "script") from Qt Designer's private header 'ui4_p.h',
#  Qt 6.12.0, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ._dom_children import (
    domCheck,
    domAdopt,
    domEmpty,
    domChild,
    domChildren,
    domCheckList)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional, Sequence, Union

  from ..QtCore import QXmlStreamReader, QXmlStreamWriter
  from . import DomLayoutItem
  from . import DomProperty
else:
  #  The cute classes this file names in a signature; each is brought in
  #  by the program that uses it, and a signature naming it waits until
  #  then; see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']
  DomLayoutItem = WAIT['DomLayoutItem']
  DomProperty = WAIT['DomProperty']


class DomLayout(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomLayout, the element '<layout>' of a
  '.ui' file as Qt reads it into memory: what Qt Designer, uic and
  QFormBuilder read a form from, and write one with. Qt declares it in its
  private header 'ui4_p.h', and hands its objects out: a class of a program
  built on QFormBuilder is handed them, and makes them. A program makes one
  as 'DomLayout()', reads a '<layout>' into it with 'read', and writes it
  with 'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomLayout' deletes it as it goes, as a setter of its element deletes the
  child it replaces, as 'clear...' and 'read' do, and its cute objects then
  raise RuntimeError, where C++ would read freed memory. A setter takes a
  child the program owns, and this one owns it from there on; 'take...'
  gives it back to the program.
  """

  __qt_class__ = 'DomLayout'
  __delete_ritual__ = 'ritual_cute_dom_layout_delete'

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomLayout::DomLayout()', which is
    called at the first use: a new DomLayout holding nothing, which
    Python owns.
    """
    #  DomLayout::DomLayout()
    ritual = ('ritual_cute_dom_layout_new')
    self._noteCreation(
        DomLayout,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomLayout::read(QXmlStreamReader &reader)': reads
    the element at the reader into this DomLayout. Qt deletes the
    children it replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    self.uglySide.call('ritual_cute_dom_layout_read', self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomLayout::write(QXmlStreamWriter &writer, const
    QString &tagName = QString()) const': writes this DomLayout as an
    element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_layout_write',
        self._valueOf(writer),
        tagName)

  def hasAttributeClass(self) -> bool:
    """Calls Qt's 'bool DomLayout::hasAttributeClass() const'."""
    return self.uglySide.call('ritual_cute_dom_layout_hasAttributeClass')

  def attributeClass(self) -> str:
    """Calls Qt's 'QString DomLayout::attributeClass() const'."""
    return self.uglySide.call('ritual_cute_dom_layout_attributeClass')

  @overload(str)
  def setAttributeClass(self, a: str) -> None:
    """Calls Qt's 'void DomLayout::setAttributeClass(const QString &a)'."""
    self.uglySide.call('ritual_cute_dom_layout_setAttributeClass', a)

  def clearAttributeClass(self) -> None:
    """Calls Qt's 'void DomLayout::clearAttributeClass()'."""
    self.uglySide.call('ritual_cute_dom_layout_clearAttributeClass')

  def hasAttributeName(self) -> bool:
    """Calls Qt's 'bool DomLayout::hasAttributeName() const'."""
    return self.uglySide.call('ritual_cute_dom_layout_hasAttributeName')

  def attributeName(self) -> str:
    """Calls Qt's 'QString DomLayout::attributeName() const'."""
    return self.uglySide.call('ritual_cute_dom_layout_attributeName')

  @overload(str)
  def setAttributeName(self, a: str) -> None:
    """Calls Qt's 'void DomLayout::setAttributeName(const QString &a)'."""
    self.uglySide.call('ritual_cute_dom_layout_setAttributeName', a)

  def clearAttributeName(self) -> None:
    """Calls Qt's 'void DomLayout::clearAttributeName()'."""
    self.uglySide.call('ritual_cute_dom_layout_clearAttributeName')

  def hasAttributeStretch(self) -> bool:
    """Calls Qt's 'bool DomLayout::hasAttributeStretch() const'."""
    return self.uglySide.call('ritual_cute_dom_layout_hasAttributeStretch')

  def attributeStretch(self) -> str:
    """Calls Qt's 'QString DomLayout::attributeStretch() const'."""
    return self.uglySide.call('ritual_cute_dom_layout_attributeStretch')

  @overload(str)
  def setAttributeStretch(self, a: str) -> None:
    """Calls Qt's 'void DomLayout::setAttributeStretch(const QString &a)'."""
    self.uglySide.call('ritual_cute_dom_layout_setAttributeStretch', a)

  def clearAttributeStretch(self) -> None:
    """Calls Qt's 'void DomLayout::clearAttributeStretch()'."""
    self.uglySide.call('ritual_cute_dom_layout_clearAttributeStretch')

  def hasAttributeRowStretch(self) -> bool:
    """Calls Qt's 'bool DomLayout::hasAttributeRowStretch() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_layout_hasAttributeRowStretch')

  def attributeRowStretch(self) -> str:
    """Calls Qt's 'QString DomLayout::attributeRowStretch() const'."""
    return self.uglySide.call('ritual_cute_dom_layout_attributeRowStretch')

  @overload(str)
  def setAttributeRowStretch(self, a: str) -> None:
    """
    Calls Qt's 'void DomLayout::setAttributeRowStretch(const QString
    &a)'.
    """
    self.uglySide.call('ritual_cute_dom_layout_setAttributeRowStretch', a)

  def clearAttributeRowStretch(self) -> None:
    """Calls Qt's 'void DomLayout::clearAttributeRowStretch()'."""
    self.uglySide.call('ritual_cute_dom_layout_clearAttributeRowStretch')

  def hasAttributeColumnStretch(self) -> bool:
    """Calls Qt's 'bool DomLayout::hasAttributeColumnStretch() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_layout_hasAttributeColumnStretch')

  def attributeColumnStretch(self) -> str:
    """Calls Qt's 'QString DomLayout::attributeColumnStretch() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_layout_attributeColumnStretch')

  @overload(str)
  def setAttributeColumnStretch(self, a: str) -> None:
    """
    Calls Qt's 'void DomLayout::setAttributeColumnStretch(const QString
    &a)'.
    """
    self.uglySide.call('ritual_cute_dom_layout_setAttributeColumnStretch', a)

  def clearAttributeColumnStretch(self) -> None:
    """Calls Qt's 'void DomLayout::clearAttributeColumnStretch()'."""
    self.uglySide.call('ritual_cute_dom_layout_clearAttributeColumnStretch')

  def hasAttributeRowMinimumHeight(self) -> bool:
    """Calls Qt's 'bool DomLayout::hasAttributeRowMinimumHeight() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_layout_hasAttributeRowMinimumHeight')

  def attributeRowMinimumHeight(self) -> str:
    """Calls Qt's 'QString DomLayout::attributeRowMinimumHeight() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_layout_attributeRowMinimumHeight')

  @overload(str)
  def setAttributeRowMinimumHeight(self, a: str) -> None:
    """
    Calls Qt's 'void DomLayout::setAttributeRowMinimumHeight(const
    QString &a)'.
    """
    self.uglySide.call(
        'ritual_cute_dom_layout_setAttributeRowMinimumHeight',
        a)

  def clearAttributeRowMinimumHeight(self) -> None:
    """Calls Qt's 'void DomLayout::clearAttributeRowMinimumHeight()'."""
    self.uglySide.call(
        'ritual_cute_dom_layout_clearAttributeRowMinimumHeight')

  def hasAttributeColumnMinimumWidth(self) -> bool:
    """
    Calls Qt's 'bool DomLayout::hasAttributeColumnMinimumWidth() const'.
    """
    return self.uglySide.call(
        'ritual_cute_dom_layout_hasAttributeColumnMinimumWidth')

  def attributeColumnMinimumWidth(self) -> str:
    """
    Calls Qt's 'QString DomLayout::attributeColumnMinimumWidth() const'.
    """
    return self.uglySide.call(
        'ritual_cute_dom_layout_attributeColumnMinimumWidth')

  @overload(str)
  def setAttributeColumnMinimumWidth(self, a: str) -> None:
    """
    Calls Qt's 'void DomLayout::setAttributeColumnMinimumWidth(const
    QString &a)'.
    """
    self.uglySide.call(
        'ritual_cute_dom_layout_setAttributeColumnMinimumWidth',
        a)

  def clearAttributeColumnMinimumWidth(self) -> None:
    """Calls Qt's 'void DomLayout::clearAttributeColumnMinimumWidth()'."""
    self.uglySide.call(
        'ritual_cute_dom_layout_clearAttributeColumnMinimumWidth')

  def elementProperty(self) -> List[DomProperty]:
    """
    Calls Qt's 'QList<DomProperty *> DomLayout::elementProperty() const':
    the children of the element, in their order, which live inside this
    DomLayout.

    Returns
    -------

    List[DomProperty]
      The children.
    """
    from . import DomProperty
    return domChildren(
        self,
        DomProperty,
        'Property',
        'ritual_cute_dom_layout_elementProperty_count',
        'ritual_cute_dom_layout_elementProperty_at')

  @overload(list)
  @overload(tuple)
  def setElementProperty(self, a: Sequence[DomProperty]) -> None:
    """
    Calls Qt's 'void DomLayout::setElementProperty(const
    QList<DomProperty *> &a)': the children of the element are the
    DomProperty given, in their order, which this DomLayout owns from
    here on. As in C++, those it held before are not deleted, and stay
    where they are.

    Parameters
    ----------

    a
      Sequence[DomProperty]: Each a DomProperty the program owns.

    Raises
    ------

    TypeError
      None or an object of another class in it.
    ValueError
      A child of a tree already, one holding this DomLayout, or the
      same one twice.
    """
    from . import DomProperty
    items = domCheckList(self, a, DomProperty, 'setElementProperty')
    addresses = [self._addressOf(item, 'DomProperty') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_layout_setElementProperty',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'Property')

  def elementAttribute(self) -> List[DomProperty]:
    """
    Calls Qt's 'QList<DomProperty *> DomLayout::elementAttribute()
    const': the children of the element, in their order, which live
    inside this DomLayout.

    Returns
    -------

    List[DomProperty]
      The children.
    """
    from . import DomProperty
    return domChildren(
        self,
        DomProperty,
        'Attribute',
        'ritual_cute_dom_layout_elementAttribute_count',
        'ritual_cute_dom_layout_elementAttribute_at')

  @overload(list)
  @overload(tuple)
  def setElementAttribute(self, a: Sequence[DomProperty]) -> None:
    """
    Calls Qt's 'void DomLayout::setElementAttribute(const
    QList<DomProperty *> &a)': the children of the element are the
    DomProperty given, in their order, which this DomLayout owns from
    here on. As in C++, those it held before are not deleted, and stay
    where they are.

    Parameters
    ----------

    a
      Sequence[DomProperty]: Each a DomProperty the program owns.

    Raises
    ------

    TypeError
      None or an object of another class in it.
    ValueError
      A child of a tree already, one holding this DomLayout, or the
      same one twice.
    """
    from . import DomProperty
    items = domCheckList(self, a, DomProperty, 'setElementAttribute')
    addresses = [self._addressOf(item, 'DomProperty') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_layout_setElementAttribute',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'Attribute')

  def elementItem(self) -> List[DomLayoutItem]:
    """
    Calls Qt's 'QList<DomLayoutItem *> DomLayout::elementItem() const':
    the children of the element, in their order, which live inside this
    DomLayout.

    Returns
    -------

    List[DomLayoutItem]
      The children.
    """
    from . import DomLayoutItem
    return domChildren(
        self,
        DomLayoutItem,
        'Item',
        'ritual_cute_dom_layout_elementItem_count',
        'ritual_cute_dom_layout_elementItem_at')

  @overload(list)
  @overload(tuple)
  def setElementItem(self, a: Sequence[DomLayoutItem]) -> None:
    """
    Calls Qt's 'void DomLayout::setElementItem(const QList<DomLayoutItem
    *> &a)': the children of the element are the DomLayoutItem given, in
    their order, which this DomLayout owns from here on. As in C++, those
    it held before are not deleted, and stay where they are.

    Parameters
    ----------

    a
      Sequence[DomLayoutItem]: Each a DomLayoutItem the program owns.

    Raises
    ------

    TypeError
      None or an object of another class in it.
    ValueError
      A child of a tree already, one holding this DomLayout, or the
      same one twice.
    """
    from . import DomLayoutItem
    items = domCheckList(self, a, DomLayoutItem, 'setElementItem')
    addresses = [self._addressOf(item, 'DomLayoutItem') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_layout_setElementItem',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'Item')
