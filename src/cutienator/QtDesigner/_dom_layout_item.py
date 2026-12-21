"""
DomLayoutItem binding of Qt Designer's ui4_p.h
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
#  (his word "script") from Qt Designer's private header 'ui4_p.h',
#  Qt 6.12.0, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, MetaCute, CuteNum, WAIT
from ..occult import Rituals
from ._dom_children import domCheck, domAdopt, domEmpty, domChild
from ._dom_children import domCheckTake, domNoteTaken

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional, Sequence, Union

  from ..QtCore import QXmlStreamReader, QXmlStreamWriter
  from . import DomLayout
  from . import DomSpacer
  from . import DomWidget
else:
  #  The cute classes this file names in a signature; each is brought in
  #  by the program that uses it, and a signature naming it waits until
  #  then; see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']
  DomLayout = WAIT['DomLayout']
  DomSpacer = WAIT['DomSpacer']
  DomWidget = WAIT['DomWidget']


class DomLayoutItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomLayoutItem, the element '<layoutitem>'
  of a '.ui' file as Qt reads it into memory: what Qt Designer, uic and
  QFormBuilder read a form from, and write one with. Qt declares it in its
  private header 'ui4_p.h', and hands its objects out: a class of a program
  built on QFormBuilder is handed them, and makes them. A program makes one
  as 'DomLayoutItem()', reads a '<layoutitem>' into it with 'read', and
  writes it with 'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomLayoutItem' deletes it as it goes, as a setter of its element deletes
  the child it replaces, as 'clear...' and 'read' do, and its cute objects
  then raise RuntimeError, where C++ would read freed memory. A setter
  takes a child the program owns, and this one owns it from there on;
  'take...' gives it back to the program. It holds one element of those it
  may hold, which 'kind' names: setting one deletes every other.
  'take...' leaves 'kind' naming the child it took, and Qt reads the child
  'kind' names without looking: a Dom object holding such a node is
  refused before Qt reads it, and out of one Qt lent for a call that child
  is not taken; see '_dom_children.domCheckWhole'.
  """

  __qt_class__ = 'DomLayoutItem'
  __delete_ritual__ = 'ritual_cute_dom_layout_item_delete'

  #  The elements whose child Qt holds by its address, and deletes as it
  #  replaces it.
  __dom_elements__ = ('Layout', 'Spacer', 'Widget',)

  class Kind(CuteNum):
    """
    The enum 'DomLayoutItem::Kind' of Qt: which element the DomLayoutItem
    holds, of those it may hold one of.
    """

    Unknown = Kee[int](0)
    Widget = Kee[int](1)
    Layout = Kee[int](2)
    Spacer = Kee[int](3)

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomLayoutItem::DomLayoutItem()',
    which is called at the first use: a new DomLayoutItem holding
    nothing, which Python owns.
    """
    #  DomLayoutItem::DomLayoutItem()
    ritual = ('ritual_cute_dom_layout_item_new')
    self._noteCreation(
        DomLayoutItem,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomLayoutItem::read(QXmlStreamReader &reader)':
    reads the element at the reader into this DomLayoutItem. Qt deletes
    the children it replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    domEmpty(self, self.__dom_elements__, 'read anew')
    self.uglySide.call(
        'ritual_cute_dom_layout_item_read',
        self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomLayoutItem::write(QXmlStreamWriter &writer, const
    QString &tagName = QString()) const': writes this DomLayoutItem as an
    element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_layout_item_write',
        self._valueOf(writer),
        tagName)

  def hasAttributeRow(self) -> bool:
    """Calls Qt's 'bool DomLayoutItem::hasAttributeRow() const'."""
    return self.uglySide.call('ritual_cute_dom_layout_item_hasAttributeRow')

  def attributeRow(self) -> int:
    """Calls Qt's 'int DomLayoutItem::attributeRow() const'."""
    return self.uglySide.call('ritual_cute_dom_layout_item_attributeRow')

  @overload(int)
  def setAttributeRow(self, a: int) -> None:
    """
    Calls Qt's 'void DomLayoutItem::setAttributeRow(int a)'.
    DomLayoutItem holds one element of those it may hold: the children it
    held are deleted, and their cute objects emptied.
    """
    domEmpty(self, self.__dom_elements__, 'replaced by \'setAttributeRow\'')
    self.uglySide.call('ritual_cute_dom_layout_item_setAttributeRow', a)

  def clearAttributeRow(self) -> None:
    """Calls Qt's 'void DomLayoutItem::clearAttributeRow()'."""
    self.uglySide.call('ritual_cute_dom_layout_item_clearAttributeRow')

  def hasAttributeColumn(self) -> bool:
    """Calls Qt's 'bool DomLayoutItem::hasAttributeColumn() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_layout_item_hasAttributeColumn')

  def attributeColumn(self) -> int:
    """Calls Qt's 'int DomLayoutItem::attributeColumn() const'."""
    return self.uglySide.call('ritual_cute_dom_layout_item_attributeColumn')

  @overload(int)
  def setAttributeColumn(self, a: int) -> None:
    """
    Calls Qt's 'void DomLayoutItem::setAttributeColumn(int a)'.
    DomLayoutItem holds one element of those it may hold: the children it
    held are deleted, and their cute objects emptied.
    """
    domEmpty(
        self,
        self.__dom_elements__,
        'replaced by \'setAttributeColumn\'')
    self.uglySide.call('ritual_cute_dom_layout_item_setAttributeColumn', a)

  def clearAttributeColumn(self) -> None:
    """Calls Qt's 'void DomLayoutItem::clearAttributeColumn()'."""
    self.uglySide.call('ritual_cute_dom_layout_item_clearAttributeColumn')

  def hasAttributeRowSpan(self) -> bool:
    """Calls Qt's 'bool DomLayoutItem::hasAttributeRowSpan() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_layout_item_hasAttributeRowSpan')

  def attributeRowSpan(self) -> int:
    """Calls Qt's 'int DomLayoutItem::attributeRowSpan() const'."""
    return self.uglySide.call('ritual_cute_dom_layout_item_attributeRowSpan')

  @overload(int)
  def setAttributeRowSpan(self, a: int) -> None:
    """
    Calls Qt's 'void DomLayoutItem::setAttributeRowSpan(int a)'.
    DomLayoutItem holds one element of those it may hold: the children it
    held are deleted, and their cute objects emptied.
    """
    domEmpty(
        self,
        self.__dom_elements__,
        'replaced by \'setAttributeRowSpan\'')
    self.uglySide.call('ritual_cute_dom_layout_item_setAttributeRowSpan', a)

  def clearAttributeRowSpan(self) -> None:
    """Calls Qt's 'void DomLayoutItem::clearAttributeRowSpan()'."""
    self.uglySide.call('ritual_cute_dom_layout_item_clearAttributeRowSpan')

  def hasAttributeColSpan(self) -> bool:
    """Calls Qt's 'bool DomLayoutItem::hasAttributeColSpan() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_layout_item_hasAttributeColSpan')

  def attributeColSpan(self) -> int:
    """Calls Qt's 'int DomLayoutItem::attributeColSpan() const'."""
    return self.uglySide.call('ritual_cute_dom_layout_item_attributeColSpan')

  @overload(int)
  def setAttributeColSpan(self, a: int) -> None:
    """
    Calls Qt's 'void DomLayoutItem::setAttributeColSpan(int a)'.
    DomLayoutItem holds one element of those it may hold: the children it
    held are deleted, and their cute objects emptied.
    """
    domEmpty(
        self,
        self.__dom_elements__,
        'replaced by \'setAttributeColSpan\'')
    self.uglySide.call('ritual_cute_dom_layout_item_setAttributeColSpan', a)

  def clearAttributeColSpan(self) -> None:
    """Calls Qt's 'void DomLayoutItem::clearAttributeColSpan()'."""
    self.uglySide.call('ritual_cute_dom_layout_item_clearAttributeColSpan')

  def hasAttributeAlignment(self) -> bool:
    """Calls Qt's 'bool DomLayoutItem::hasAttributeAlignment() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_layout_item_hasAttributeAlignment')

  def attributeAlignment(self) -> str:
    """Calls Qt's 'QString DomLayoutItem::attributeAlignment() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_layout_item_attributeAlignment')

  @overload(str)
  def setAttributeAlignment(self, a: str) -> None:
    """
    Calls Qt's 'void DomLayoutItem::setAttributeAlignment(const QString
    &a)'. DomLayoutItem holds one element of those it may hold: the
    children it held are deleted, and their cute objects emptied.
    """
    domEmpty(
        self,
        self.__dom_elements__,
        'replaced by \'setAttributeAlignment\'')
    self.uglySide.call(
        'ritual_cute_dom_layout_item_setAttributeAlignment',
        a)

  def clearAttributeAlignment(self) -> None:
    """Calls Qt's 'void DomLayoutItem::clearAttributeAlignment()'."""
    self.uglySide.call('ritual_cute_dom_layout_item_clearAttributeAlignment')

  def kind(self) -> DomLayoutItem.Kind:
    """
    Calls Qt's 'Kind DomLayoutItem::kind() const': which element this
    DomLayoutItem holds.
    """
    value = self.uglySide.call('ritual_cute_dom_layout_item_kind')
    return DomLayoutItem.Kind(value)

  def elementWidget(self) -> Optional[DomWidget]:
    """
    Calls Qt's 'DomWidget * DomLayoutItem::elementWidget() const': the
    child of the element, which lives inside this DomLayoutItem; None
    where it holds none.

    Returns
    -------

    Optional[DomWidget]
      The child, or None.
    """
    from . import DomWidget
    address = self.uglySide.call('ritual_cute_dom_layout_item_elementWidget')
    return domChild(self, DomWidget, 'Widget', address)

  def takeElementWidget(self) -> Optional[DomWidget]:
    """
    Calls Qt's 'DomWidget * DomLayoutItem::takeElementWidget()': gives
    the child of the element back to the program, which owns it from here
    on, and this DomLayoutItem holds it no more; None where it holds
    none. The cute objects of the child handed out before are emptied:
    the one given here stands for it.

    Returns
    -------

    Optional[DomWidget]
      The child, or None.
    """
    from . import DomWidget
    domCheckTake(self, 'Widget', 'takeElementWidget')
    address = self.uglySide.call(
        'ritual_cute_dom_layout_item_takeElementWidget')
    domEmpty(self, ('Widget',), 'taken out by \'takeElementWidget\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomWidget._cuteOwning(address)

  @overload(DomWidget)
  def setElementWidget(self, a: DomWidget) -> None:
    """
    Calls Qt's 'void DomLayoutItem::setElementWidget(DomWidget *a)': the
    child of the element is the DomWidget given, which this DomLayoutItem
    owns from here on. The child it replaces is deleted, and its cute
    objects emptied.

    Parameters
    ----------

    a
      DomWidget: A DomWidget the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomLayoutItem.
    """
    domCheck(self, a, 'setElementWidget')
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementWidget\'')
    self.uglySide.call(
        'ritual_cute_dom_layout_item_setElementWidget',
        self._addressOf(a))
    domAdopt(self, a, 'Widget')

  def elementLayout(self) -> Optional[DomLayout]:
    """
    Calls Qt's 'DomLayout * DomLayoutItem::elementLayout() const': the
    child of the element, which lives inside this DomLayoutItem; None
    where it holds none.

    Returns
    -------

    Optional[DomLayout]
      The child, or None.
    """
    from . import DomLayout
    address = self.uglySide.call('ritual_cute_dom_layout_item_elementLayout')
    return domChild(self, DomLayout, 'Layout', address)

  def takeElementLayout(self) -> Optional[DomLayout]:
    """
    Calls Qt's 'DomLayout * DomLayoutItem::takeElementLayout()': gives
    the child of the element back to the program, which owns it from here
    on, and this DomLayoutItem holds it no more; None where it holds
    none. The cute objects of the child handed out before are emptied:
    the one given here stands for it.

    Returns
    -------

    Optional[DomLayout]
      The child, or None.
    """
    from . import DomLayout
    domCheckTake(self, 'Layout', 'takeElementLayout')
    address = self.uglySide.call(
        'ritual_cute_dom_layout_item_takeElementLayout')
    domEmpty(self, ('Layout',), 'taken out by \'takeElementLayout\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomLayout._cuteOwning(address)

  @overload(DomLayout)
  def setElementLayout(self, a: DomLayout) -> None:
    """
    Calls Qt's 'void DomLayoutItem::setElementLayout(DomLayout *a)': the
    child of the element is the DomLayout given, which this DomLayoutItem
    owns from here on. The child it replaces is deleted, and its cute
    objects emptied.

    Parameters
    ----------

    a
      DomLayout: A DomLayout the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomLayoutItem.
    """
    domCheck(self, a, 'setElementLayout')
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementLayout\'')
    self.uglySide.call(
        'ritual_cute_dom_layout_item_setElementLayout',
        self._addressOf(a))
    domAdopt(self, a, 'Layout')

  def elementSpacer(self) -> Optional[DomSpacer]:
    """
    Calls Qt's 'DomSpacer * DomLayoutItem::elementSpacer() const': the
    child of the element, which lives inside this DomLayoutItem; None
    where it holds none.

    Returns
    -------

    Optional[DomSpacer]
      The child, or None.
    """
    from . import DomSpacer
    address = self.uglySide.call('ritual_cute_dom_layout_item_elementSpacer')
    return domChild(self, DomSpacer, 'Spacer', address)

  def takeElementSpacer(self) -> Optional[DomSpacer]:
    """
    Calls Qt's 'DomSpacer * DomLayoutItem::takeElementSpacer()': gives
    the child of the element back to the program, which owns it from here
    on, and this DomLayoutItem holds it no more; None where it holds
    none. The cute objects of the child handed out before are emptied:
    the one given here stands for it.

    Returns
    -------

    Optional[DomSpacer]
      The child, or None.
    """
    from . import DomSpacer
    domCheckTake(self, 'Spacer', 'takeElementSpacer')
    address = self.uglySide.call(
        'ritual_cute_dom_layout_item_takeElementSpacer')
    domEmpty(self, ('Spacer',), 'taken out by \'takeElementSpacer\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomSpacer._cuteOwning(address)

  @overload(DomSpacer)
  def setElementSpacer(self, a: DomSpacer) -> None:
    """
    Calls Qt's 'void DomLayoutItem::setElementSpacer(DomSpacer *a)': the
    child of the element is the DomSpacer given, which this DomLayoutItem
    owns from here on. The child it replaces is deleted, and its cute
    objects emptied.

    Parameters
    ----------

    a
      DomSpacer: A DomSpacer the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomLayoutItem.
    """
    domCheck(self, a, 'setElementSpacer')
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementSpacer\'')
    self.uglySide.call(
        'ritual_cute_dom_layout_item_setElementSpacer',
        self._addressOf(a))
    domAdopt(self, a, 'Spacer')
