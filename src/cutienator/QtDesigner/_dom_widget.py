"""
DomWidget binding of Qt Designer's ui4_p.h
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

  from ..QtCore import QStringList, QXmlStreamReader
  from ..QtCore import QXmlStreamWriter
  from . import DomAction
  from . import DomActionGroup
  from . import DomActionRef
  from . import DomColumn
  from . import DomItem
  from . import DomLayout
  from . import DomProperty
  from . import DomRow
else:
  #  The cute classes this file names in a signature; each is brought in
  #  by the program that uses it, and a signature naming it waits until
  #  then; see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']
  QStringList = WAIT['QStringList']
  DomAction = WAIT['DomAction']
  DomActionGroup = WAIT['DomActionGroup']
  DomActionRef = WAIT['DomActionRef']
  DomColumn = WAIT['DomColumn']
  DomItem = WAIT['DomItem']
  DomLayout = WAIT['DomLayout']
  DomProperty = WAIT['DomProperty']
  DomRow = WAIT['DomRow']


class DomWidget(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomWidget, the element '<widget>' of a
  '.ui' file as Qt reads it into memory: what Qt Designer, uic and
  QFormBuilder read a form from, and write one with. Qt declares it in its
  private header 'ui4_p.h', and hands its objects out: a class of a program
  built on QFormBuilder is handed them, and makes them. A program makes one
  as 'DomWidget()', reads a '<widget>' into it with 'read', and writes it
  with 'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomWidget' deletes it as it goes, as a setter of its element deletes the
  child it replaces, as 'clear...' and 'read' do, and its cute objects then
  raise RuntimeError, where C++ would read freed memory. A setter takes a
  child the program owns, and this one owns it from there on; 'take...'
  gives it back to the program.
  """

  __qt_class__ = 'DomWidget'
  __delete_ritual__ = 'ritual_cute_dom_widget_delete'

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomWidget::DomWidget()', which is
    called at the first use: a new DomWidget holding nothing, which
    Python owns.
    """
    #  DomWidget::DomWidget()
    ritual = ('ritual_cute_dom_widget_new')
    self._noteCreation(
        DomWidget,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomWidget::read(QXmlStreamReader &reader)': reads
    the element at the reader into this DomWidget. Qt deletes the
    children it replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    self.uglySide.call('ritual_cute_dom_widget_read', self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomWidget::write(QXmlStreamWriter &writer, const
    QString &tagName = QString()) const': writes this DomWidget as an
    element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_widget_write',
        self._valueOf(writer),
        tagName)

  def hasAttributeClass(self) -> bool:
    """Calls Qt's 'bool DomWidget::hasAttributeClass() const'."""
    return self.uglySide.call('ritual_cute_dom_widget_hasAttributeClass')

  def attributeClass(self) -> str:
    """Calls Qt's 'QString DomWidget::attributeClass() const'."""
    return self.uglySide.call('ritual_cute_dom_widget_attributeClass')

  @overload(str)
  def setAttributeClass(self, a: str) -> None:
    """Calls Qt's 'void DomWidget::setAttributeClass(const QString &a)'."""
    self.uglySide.call('ritual_cute_dom_widget_setAttributeClass', a)

  def clearAttributeClass(self) -> None:
    """Calls Qt's 'void DomWidget::clearAttributeClass()'."""
    self.uglySide.call('ritual_cute_dom_widget_clearAttributeClass')

  def hasAttributeName(self) -> bool:
    """Calls Qt's 'bool DomWidget::hasAttributeName() const'."""
    return self.uglySide.call('ritual_cute_dom_widget_hasAttributeName')

  def attributeName(self) -> str:
    """Calls Qt's 'QString DomWidget::attributeName() const'."""
    return self.uglySide.call('ritual_cute_dom_widget_attributeName')

  @overload(str)
  def setAttributeName(self, a: str) -> None:
    """Calls Qt's 'void DomWidget::setAttributeName(const QString &a)'."""
    self.uglySide.call('ritual_cute_dom_widget_setAttributeName', a)

  def clearAttributeName(self) -> None:
    """Calls Qt's 'void DomWidget::clearAttributeName()'."""
    self.uglySide.call('ritual_cute_dom_widget_clearAttributeName')

  def hasAttributeNative(self) -> bool:
    """Calls Qt's 'bool DomWidget::hasAttributeNative() const'."""
    return self.uglySide.call('ritual_cute_dom_widget_hasAttributeNative')

  def attributeNative(self) -> bool:
    """Calls Qt's 'bool DomWidget::attributeNative() const'."""
    return self.uglySide.call('ritual_cute_dom_widget_attributeNative')

  @overload(bool)
  def setAttributeNative(self, a: bool) -> None:
    """Calls Qt's 'void DomWidget::setAttributeNative(bool a)'."""
    self.uglySide.call('ritual_cute_dom_widget_setAttributeNative', a)

  def clearAttributeNative(self) -> None:
    """Calls Qt's 'void DomWidget::clearAttributeNative()'."""
    self.uglySide.call('ritual_cute_dom_widget_clearAttributeNative')

  def elementClass(self) -> QStringList:
    """Calls Qt's 'QStringList DomWidget::elementClass() const'."""
    from ..QtCore import QStringList
    address = self.uglySide.call('ritual_cute_dom_widget_elementClass')
    return QStringList._cuteOwning(address)

  @overload(QStringList)
  def setElementClass(self, a: QStringList) -> None:
    """Calls Qt's 'void DomWidget::setElementClass(const QStringList &a)'."""
    self.uglySide.call(
        'ritual_cute_dom_widget_setElementClass',
        self._valueOf(a))

  def elementProperty(self) -> List[DomProperty]:
    """
    Calls Qt's 'QList<DomProperty *> DomWidget::elementProperty() const':
    the children of the element, in their order, which live inside this
    DomWidget.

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
        'ritual_cute_dom_widget_elementProperty_count',
        'ritual_cute_dom_widget_elementProperty_at')

  @overload(list)
  @overload(tuple)
  def setElementProperty(self, a: Sequence[DomProperty]) -> None:
    """
    Calls Qt's 'void DomWidget::setElementProperty(const
    QList<DomProperty *> &a)': the children of the element are the
    DomProperty given, in their order, which this DomWidget owns from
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
      A child of a tree already, one holding this DomWidget, or the
      same one twice.
    """
    from . import DomProperty
    items = domCheckList(self, a, DomProperty, 'setElementProperty')
    addresses = [self._addressOf(item, 'DomProperty') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_widget_setElementProperty',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'Property')

  def elementAttribute(self) -> List[DomProperty]:
    """
    Calls Qt's 'QList<DomProperty *> DomWidget::elementAttribute()
    const': the children of the element, in their order, which live
    inside this DomWidget.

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
        'ritual_cute_dom_widget_elementAttribute_count',
        'ritual_cute_dom_widget_elementAttribute_at')

  @overload(list)
  @overload(tuple)
  def setElementAttribute(self, a: Sequence[DomProperty]) -> None:
    """
    Calls Qt's 'void DomWidget::setElementAttribute(const
    QList<DomProperty *> &a)': the children of the element are the
    DomProperty given, in their order, which this DomWidget owns from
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
      A child of a tree already, one holding this DomWidget, or the
      same one twice.
    """
    from . import DomProperty
    items = domCheckList(self, a, DomProperty, 'setElementAttribute')
    addresses = [self._addressOf(item, 'DomProperty') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_widget_setElementAttribute',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'Attribute')

  def elementRow(self) -> List[DomRow]:
    """
    Calls Qt's 'QList<DomRow *> DomWidget::elementRow() const': the
    children of the element, in their order, which live inside this
    DomWidget.

    Returns
    -------

    List[DomRow]
      The children.
    """
    from . import DomRow
    return domChildren(
        self,
        DomRow,
        'Row',
        'ritual_cute_dom_widget_elementRow_count',
        'ritual_cute_dom_widget_elementRow_at')

  @overload(list)
  @overload(tuple)
  def setElementRow(self, a: Sequence[DomRow]) -> None:
    """
    Calls Qt's 'void DomWidget::setElementRow(const QList<DomRow *> &a)':
    the children of the element are the DomRow given, in their order,
    which this DomWidget owns from here on. As in C++, those it held
    before are not deleted, and stay where they are.

    Parameters
    ----------

    a
      Sequence[DomRow]: Each a DomRow the program owns.

    Raises
    ------

    TypeError
      None or an object of another class in it.
    ValueError
      A child of a tree already, one holding this DomWidget, or the
      same one twice.
    """
    from . import DomRow
    items = domCheckList(self, a, DomRow, 'setElementRow')
    addresses = [self._addressOf(item, 'DomRow') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_widget_setElementRow',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'Row')

  def elementColumn(self) -> List[DomColumn]:
    """
    Calls Qt's 'QList<DomColumn *> DomWidget::elementColumn() const': the
    children of the element, in their order, which live inside this
    DomWidget.

    Returns
    -------

    List[DomColumn]
      The children.
    """
    from . import DomColumn
    return domChildren(
        self,
        DomColumn,
        'Column',
        'ritual_cute_dom_widget_elementColumn_count',
        'ritual_cute_dom_widget_elementColumn_at')

  @overload(list)
  @overload(tuple)
  def setElementColumn(self, a: Sequence[DomColumn]) -> None:
    """
    Calls Qt's 'void DomWidget::setElementColumn(const QList<DomColumn *>
    &a)': the children of the element are the DomColumn given, in their
    order, which this DomWidget owns from here on. As in C++, those it
    held before are not deleted, and stay where they are.

    Parameters
    ----------

    a
      Sequence[DomColumn]: Each a DomColumn the program owns.

    Raises
    ------

    TypeError
      None or an object of another class in it.
    ValueError
      A child of a tree already, one holding this DomWidget, or the
      same one twice.
    """
    from . import DomColumn
    items = domCheckList(self, a, DomColumn, 'setElementColumn')
    addresses = [self._addressOf(item, 'DomColumn') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_widget_setElementColumn',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'Column')

  def elementItem(self) -> List[DomItem]:
    """
    Calls Qt's 'QList<DomItem *> DomWidget::elementItem() const': the
    children of the element, in their order, which live inside this
    DomWidget.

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
        'ritual_cute_dom_widget_elementItem_count',
        'ritual_cute_dom_widget_elementItem_at')

  @overload(list)
  @overload(tuple)
  def setElementItem(self, a: Sequence[DomItem]) -> None:
    """
    Calls Qt's 'void DomWidget::setElementItem(const QList<DomItem *>
    &a)': the children of the element are the DomItem given, in their
    order, which this DomWidget owns from here on. As in C++, those it
    held before are not deleted, and stay where they are.

    Parameters
    ----------

    a
      Sequence[DomItem]: Each a DomItem the program owns.

    Raises
    ------

    TypeError
      None or an object of another class in it.
    ValueError
      A child of a tree already, one holding this DomWidget, or the
      same one twice.
    """
    from . import DomItem
    items = domCheckList(self, a, DomItem, 'setElementItem')
    addresses = [self._addressOf(item, 'DomItem') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_widget_setElementItem',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'Item')

  def elementLayout(self) -> List[DomLayout]:
    """
    Calls Qt's 'QList<DomLayout *> DomWidget::elementLayout() const': the
    children of the element, in their order, which live inside this
    DomWidget.

    Returns
    -------

    List[DomLayout]
      The children.
    """
    from . import DomLayout
    return domChildren(
        self,
        DomLayout,
        'Layout',
        'ritual_cute_dom_widget_elementLayout_count',
        'ritual_cute_dom_widget_elementLayout_at')

  @overload(list)
  @overload(tuple)
  def setElementLayout(self, a: Sequence[DomLayout]) -> None:
    """
    Calls Qt's 'void DomWidget::setElementLayout(const QList<DomLayout *>
    &a)': the children of the element are the DomLayout given, in their
    order, which this DomWidget owns from here on. As in C++, those it
    held before are not deleted, and stay where they are.

    Parameters
    ----------

    a
      Sequence[DomLayout]: Each a DomLayout the program owns.

    Raises
    ------

    TypeError
      None or an object of another class in it.
    ValueError
      A child of a tree already, one holding this DomWidget, or the
      same one twice.
    """
    from . import DomLayout
    items = domCheckList(self, a, DomLayout, 'setElementLayout')
    addresses = [self._addressOf(item, 'DomLayout') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_widget_setElementLayout',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'Layout')

  def elementWidget(self) -> List[DomWidget]:
    """
    Calls Qt's 'QList<DomWidget *> DomWidget::elementWidget() const': the
    children of the element, in their order, which live inside this
    DomWidget.

    Returns
    -------

    List[DomWidget]
      The children.
    """
    from . import DomWidget
    return domChildren(
        self,
        DomWidget,
        'Widget',
        'ritual_cute_dom_widget_elementWidget_count',
        'ritual_cute_dom_widget_elementWidget_at')

  @overload(list)
  @overload(tuple)
  def setElementWidget(self, a: Sequence[DomWidget]) -> None:
    """
    Calls Qt's 'void DomWidget::setElementWidget(const QList<DomWidget *>
    &a)': the children of the element are the DomWidget given, in their
    order, which this DomWidget owns from here on. As in C++, those it
    held before are not deleted, and stay where they are.

    Parameters
    ----------

    a
      Sequence[DomWidget]: Each a DomWidget the program owns.

    Raises
    ------

    TypeError
      None or an object of another class in it.
    ValueError
      A child of a tree already, one holding this DomWidget, or the
      same one twice.
    """
    from . import DomWidget
    items = domCheckList(self, a, DomWidget, 'setElementWidget')
    addresses = [self._addressOf(item, 'DomWidget') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_widget_setElementWidget',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'Widget')

  def elementAction(self) -> List[DomAction]:
    """
    Calls Qt's 'QList<DomAction *> DomWidget::elementAction() const': the
    children of the element, in their order, which live inside this
    DomWidget.

    Returns
    -------

    List[DomAction]
      The children.
    """
    from . import DomAction
    return domChildren(
        self,
        DomAction,
        'Action',
        'ritual_cute_dom_widget_elementAction_count',
        'ritual_cute_dom_widget_elementAction_at')

  @overload(list)
  @overload(tuple)
  def setElementAction(self, a: Sequence[DomAction]) -> None:
    """
    Calls Qt's 'void DomWidget::setElementAction(const QList<DomAction *>
    &a)': the children of the element are the DomAction given, in their
    order, which this DomWidget owns from here on. As in C++, those it
    held before are not deleted, and stay where they are.

    Parameters
    ----------

    a
      Sequence[DomAction]: Each a DomAction the program owns.

    Raises
    ------

    TypeError
      None or an object of another class in it.
    ValueError
      A child of a tree already, one holding this DomWidget, or the
      same one twice.
    """
    from . import DomAction
    items = domCheckList(self, a, DomAction, 'setElementAction')
    addresses = [self._addressOf(item, 'DomAction') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_widget_setElementAction',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'Action')

  def elementActionGroup(self) -> List[DomActionGroup]:
    """
    Calls Qt's 'QList<DomActionGroup *> DomWidget::elementActionGroup()
    const': the children of the element, in their order, which live
    inside this DomWidget.

    Returns
    -------

    List[DomActionGroup]
      The children.
    """
    from . import DomActionGroup
    return domChildren(
        self,
        DomActionGroup,
        'ActionGroup',
        'ritual_cute_dom_widget_elementActionGroup_count',
        'ritual_cute_dom_widget_elementActionGroup_at')

  @overload(list)
  @overload(tuple)
  def setElementActionGroup(self, a: Sequence[DomActionGroup]) -> None:
    """
    Calls Qt's 'void DomWidget::setElementActionGroup(const
    QList<DomActionGroup *> &a)': the children of the element are the
    DomActionGroup given, in their order, which this DomWidget owns from
    here on. As in C++, those it held before are not deleted, and stay
    where they are.

    Parameters
    ----------

    a
      Sequence[DomActionGroup]: Each a DomActionGroup the program owns.

    Raises
    ------

    TypeError
      None or an object of another class in it.
    ValueError
      A child of a tree already, one holding this DomWidget, or the
      same one twice.
    """
    from . import DomActionGroup
    items = domCheckList(self, a, DomActionGroup, 'setElementActionGroup')
    addresses = [self._addressOf(item, 'DomActionGroup') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_widget_setElementActionGroup',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'ActionGroup')

  def elementAddAction(self) -> List[DomActionRef]:
    """
    Calls Qt's 'QList<DomActionRef *> DomWidget::elementAddAction()
    const': the children of the element, in their order, which live
    inside this DomWidget.

    Returns
    -------

    List[DomActionRef]
      The children.
    """
    from . import DomActionRef
    return domChildren(
        self,
        DomActionRef,
        'AddAction',
        'ritual_cute_dom_widget_elementAddAction_count',
        'ritual_cute_dom_widget_elementAddAction_at')

  @overload(list)
  @overload(tuple)
  def setElementAddAction(self, a: Sequence[DomActionRef]) -> None:
    """
    Calls Qt's 'void DomWidget::setElementAddAction(const
    QList<DomActionRef *> &a)': the children of the element are the
    DomActionRef given, in their order, which this DomWidget owns from
    here on. As in C++, those it held before are not deleted, and stay
    where they are.

    Parameters
    ----------

    a
      Sequence[DomActionRef]: Each a DomActionRef the program owns.

    Raises
    ------

    TypeError
      None or an object of another class in it.
    ValueError
      A child of a tree already, one holding this DomWidget, or the
      same one twice.
    """
    from . import DomActionRef
    items = domCheckList(self, a, DomActionRef, 'setElementAddAction')
    addresses = [self._addressOf(item, 'DomActionRef') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_widget_setElementAddAction',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'AddAction')

  def elementZOrder(self) -> QStringList:
    """Calls Qt's 'QStringList DomWidget::elementZOrder() const'."""
    from ..QtCore import QStringList
    address = self.uglySide.call('ritual_cute_dom_widget_elementZOrder')
    return QStringList._cuteOwning(address)

  @overload(QStringList)
  def setElementZOrder(self, a: QStringList) -> None:
    """
    Calls Qt's 'void DomWidget::setElementZOrder(const QStringList &a)'.
    """
    self.uglySide.call(
        'ritual_cute_dom_widget_setElementZOrder',
        self._valueOf(a))
