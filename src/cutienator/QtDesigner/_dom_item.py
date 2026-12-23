"""
DomItem binding of Qt Designer's ui4_p.h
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
  from . import DomProperty
else:
  #  The cute classes this file names in a signature; each is brought in
  #  by the program that uses it, and a signature naming it waits until
  #  then; see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']
  DomProperty = WAIT['DomProperty']


class DomItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomItem, the element '<item>' of a '.ui'
  file as Qt reads it into memory: what Qt Designer, uic and QFormBuilder
  read a form from, and write one with. Qt declares it in its private
  header 'ui4_p.h', and hands its objects out: a class of a program built
  on QFormBuilder is handed them, and makes them. A program makes one as
  'DomItem()', reads a '<item>' into it with 'read', and writes it with
  'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive; 'DomItem'
  deletes it as it goes, as a setter of its element deletes the child it
  replaces, as 'clear...' and 'read' do, and its cute objects then raise
  RuntimeError, where C++ would read freed memory. A setter takes a child
  the program owns, and this one owns it from there on; 'take...' gives it
  back to the program.
  """

  __qt_class__ = 'DomItem'
  __delete_ritual__ = 'ritual_cute_dom_item_delete'

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomItem::DomItem()', which is called
    at the first use: a new DomItem holding nothing, which Python owns.
    """
    #  DomItem::DomItem()
    ritual = ('ritual_cute_dom_item_new')
    self._noteCreation(
        DomItem,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomItem::read(QXmlStreamReader &reader)': reads the
    element at the reader into this DomItem. Qt deletes the children it
    replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    self.uglySide.call('ritual_cute_dom_item_read', self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomItem::write(QXmlStreamWriter &writer, const
    QString &tagName = QString()) const': writes this DomItem as an
    element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_item_write',
        self._valueOf(writer),
        tagName)

  def hasAttributeRow(self) -> bool:
    """Calls Qt's 'bool DomItem::hasAttributeRow() const'."""
    return self.uglySide.call('ritual_cute_dom_item_hasAttributeRow')

  def attributeRow(self) -> int:
    """Calls Qt's 'int DomItem::attributeRow() const'."""
    return self.uglySide.call('ritual_cute_dom_item_attributeRow')

  @overload(int)
  def setAttributeRow(self, a: int) -> None:
    """Calls Qt's 'void DomItem::setAttributeRow(int a)'."""
    self.uglySide.call('ritual_cute_dom_item_setAttributeRow', a)

  def clearAttributeRow(self) -> None:
    """Calls Qt's 'void DomItem::clearAttributeRow()'."""
    self.uglySide.call('ritual_cute_dom_item_clearAttributeRow')

  def hasAttributeColumn(self) -> bool:
    """Calls Qt's 'bool DomItem::hasAttributeColumn() const'."""
    return self.uglySide.call('ritual_cute_dom_item_hasAttributeColumn')

  def attributeColumn(self) -> int:
    """Calls Qt's 'int DomItem::attributeColumn() const'."""
    return self.uglySide.call('ritual_cute_dom_item_attributeColumn')

  @overload(int)
  def setAttributeColumn(self, a: int) -> None:
    """Calls Qt's 'void DomItem::setAttributeColumn(int a)'."""
    self.uglySide.call('ritual_cute_dom_item_setAttributeColumn', a)

  def clearAttributeColumn(self) -> None:
    """Calls Qt's 'void DomItem::clearAttributeColumn()'."""
    self.uglySide.call('ritual_cute_dom_item_clearAttributeColumn')

  def elementProperty(self) -> List[DomProperty]:
    """
    Calls Qt's 'QList<DomProperty *> DomItem::elementProperty() const':
    the children of the element, in their order, which live inside this
    DomItem.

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
        'ritual_cute_dom_item_elementProperty_count',
        'ritual_cute_dom_item_elementProperty_at')

  @overload(list)
  @overload(tuple)
  def setElementProperty(self, a: Sequence[DomProperty]) -> None:
    """
    Calls Qt's 'void DomItem::setElementProperty(const QList<DomProperty
    *> &a)': the children of the element are the DomProperty given, in
    their order, which this DomItem owns from here on. As in C++, those
    it held before are not deleted, and stay where they are.

    Parameters
    ----------

    a
      Sequence[DomProperty]: Each a DomProperty the program owns.

    Raises
    ------

    TypeError
      None or an object of another class in it.
    ValueError
      A child of a tree already, one holding this DomItem, or the same
      one twice.
    """
    from . import DomProperty
    items = domCheckList(self, a, DomProperty, 'setElementProperty')
    addresses = [self._addressOf(item, 'DomProperty') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_item_setElementProperty',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'Property')

  def elementItem(self) -> List[DomItem]:
    """
    Calls Qt's 'QList<DomItem *> DomItem::elementItem() const': the
    children of the element, in their order, which live inside this
    DomItem.

    Returns
    -------

    List[DomItem]
      The children.
    """
    from . import DomItem
    return domChildren(
        self,
        DomItem,
        'Item',
        'ritual_cute_dom_item_elementItem_count',
        'ritual_cute_dom_item_elementItem_at')

  @overload(list)
  @overload(tuple)
  def setElementItem(self, a: Sequence[DomItem]) -> None:
    """
    Calls Qt's 'void DomItem::setElementItem(const QList<DomItem *> &a)':
    the children of the element are the DomItem given, in their order,
    which this DomItem owns from here on. As in C++, those it held before
    are not deleted, and stay where they are.

    Parameters
    ----------

    a
      Sequence[DomItem]: Each a DomItem the program owns.

    Raises
    ------

    TypeError
      None or an object of another class in it.
    ValueError
      A child of a tree already, one holding this DomItem, or the same
      one twice.
    """
    from . import DomItem
    items = domCheckList(self, a, DomItem, 'setElementItem')
    addresses = [self._addressOf(item, 'DomItem') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_item_setElementItem',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'Item')
