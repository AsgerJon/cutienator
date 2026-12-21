"""
DomCustomWidget binding of Qt Designer's ui4_p.h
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
  from . import DomHeader
  from . import DomPropertySpecifications
  from . import DomSize
  from . import DomSlots
else:
  #  The cute classes this file names in a signature; each is brought in
  #  by the program that uses it, and a signature naming it waits until
  #  then; see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']
  DomHeader = WAIT['DomHeader']
  DomPropertySpecifications = WAIT['DomPropertySpecifications']
  DomSize = WAIT['DomSize']
  DomSlots = WAIT['DomSlots']


class DomCustomWidget(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomCustomWidget, the element
  '<customwidget>' of a '.ui' file as Qt reads it into memory: what Qt
  Designer, uic and QFormBuilder read a form from, and write one with. Qt
  declares it in its private header 'ui4_p.h', and hands its objects out: a
  class of a program built on QFormBuilder is handed them, and makes them.
  A program makes one as 'DomCustomWidget()', reads a '<customwidget>' into
  it with 'read', and writes it with 'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomCustomWidget' deletes it as it goes, as a setter of its element
  deletes the child it replaces, as 'clear...' and 'read' do, and its cute
  objects then raise RuntimeError, where C++ would read freed memory. A
  setter takes a child the program owns, and this one owns it from there
  on; 'take...' gives it back to the program.
  """

  __qt_class__ = 'DomCustomWidget'
  __delete_ritual__ = 'ritual_cute_dom_custom_widget_delete'

  #  The elements whose child Qt holds by its address, and deletes as it
  #  replaces it.
  __dom_elements__ = (
      'Header', 'Propertyspecifications', 'SizeHint', 'Slots',
  )

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomCustomWidget::DomCustomWidget()',
    which is called at the first use: a new DomCustomWidget holding
    nothing, which Python owns.
    """
    #  DomCustomWidget::DomCustomWidget()
    ritual = ('ritual_cute_dom_custom_widget_new')
    self._noteCreation(
        DomCustomWidget,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomCustomWidget::read(QXmlStreamReader &reader)':
    reads the element at the reader into this DomCustomWidget. Qt deletes
    the children it replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    domEmpty(self, self.__dom_elements__, 'read anew')
    self.uglySide.call(
        'ritual_cute_dom_custom_widget_read',
        self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomCustomWidget::write(QXmlStreamWriter &writer,
    const QString &tagName = QString()) const': writes this
    DomCustomWidget as an element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_custom_widget_write',
        self._valueOf(writer),
        tagName)

  def elementClass(self) -> str:
    """Calls Qt's 'QString DomCustomWidget::elementClass() const'."""
    return self.uglySide.call('ritual_cute_dom_custom_widget_elementClass')

  @overload(str)
  def setElementClass(self, a: str) -> None:
    """
    Calls Qt's 'void DomCustomWidget::setElementClass(const QString &a)'.
    """
    self.uglySide.call('ritual_cute_dom_custom_widget_setElementClass', a)

  def hasElementClass(self) -> bool:
    """Calls Qt's 'bool DomCustomWidget::hasElementClass() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_custom_widget_hasElementClass')

  def clearElementClass(self) -> None:
    """Calls Qt's 'void DomCustomWidget::clearElementClass()'."""
    self.uglySide.call('ritual_cute_dom_custom_widget_clearElementClass')

  def elementExtends(self) -> str:
    """Calls Qt's 'QString DomCustomWidget::elementExtends() const'."""
    return self.uglySide.call('ritual_cute_dom_custom_widget_elementExtends')

  @overload(str)
  def setElementExtends(self, a: str) -> None:
    """
    Calls Qt's 'void DomCustomWidget::setElementExtends(const QString
    &a)'.
    """
    self.uglySide.call('ritual_cute_dom_custom_widget_setElementExtends', a)

  def hasElementExtends(self) -> bool:
    """Calls Qt's 'bool DomCustomWidget::hasElementExtends() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_custom_widget_hasElementExtends')

  def clearElementExtends(self) -> None:
    """Calls Qt's 'void DomCustomWidget::clearElementExtends()'."""
    self.uglySide.call('ritual_cute_dom_custom_widget_clearElementExtends')

  def elementHeader(self) -> Optional[DomHeader]:
    """
    Calls Qt's 'DomHeader * DomCustomWidget::elementHeader() const': the
    child of the element, which lives inside this DomCustomWidget; None
    where it holds none.

    Returns
    -------

    Optional[DomHeader]
      The child, or None.
    """
    from . import DomHeader
    address = self.uglySide.call(
        'ritual_cute_dom_custom_widget_elementHeader')
    return domChild(self, DomHeader, 'Header', address)

  def takeElementHeader(self) -> Optional[DomHeader]:
    """
    Calls Qt's 'DomHeader * DomCustomWidget::takeElementHeader()': gives
    the child of the element back to the program, which owns it from here
    on, and this DomCustomWidget holds it no more; None where it holds
    none. The cute objects of the child handed out before are emptied:
    the one given here stands for it.

    Returns
    -------

    Optional[DomHeader]
      The child, or None.
    """
    from . import DomHeader
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementHeader():
      return None
    address = self.uglySide.call(
        'ritual_cute_dom_custom_widget_takeElementHeader')
    domEmpty(self, ('Header',), 'taken out by \'takeElementHeader\'')
    if not address:
      return None
    return DomHeader._cuteOwning(address)

  @overload(DomHeader)
  def setElementHeader(self, a: DomHeader) -> None:
    """
    Calls Qt's 'void DomCustomWidget::setElementHeader(DomHeader *a)':
    the child of the element is the DomHeader given, which this
    DomCustomWidget owns from here on. The child it replaces is deleted,
    and its cute objects emptied.

    Parameters
    ----------

    a
      DomHeader: A DomHeader the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomCustomWidget.
    """
    domCheck(self, a, 'setElementHeader')
    domEmpty(self, ('Header',), 'replaced by \'setElementHeader\'')
    self.uglySide.call(
        'ritual_cute_dom_custom_widget_setElementHeader',
        self._addressOf(a))
    domAdopt(self, a, 'Header')

  def hasElementHeader(self) -> bool:
    """Calls Qt's 'bool DomCustomWidget::hasElementHeader() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_custom_widget_hasElementHeader')

  def clearElementHeader(self) -> None:
    """
    Calls Qt's 'void DomCustomWidget::clearElementHeader()': deletes the
    child of the element, and empties its cute objects.
    """
    domEmpty(self, ('Header',), 'cleared by \'clearElementHeader\'')
    self.uglySide.call('ritual_cute_dom_custom_widget_clearElementHeader')

  def elementSizeHint(self) -> Optional[DomSize]:
    """
    Calls Qt's 'DomSize * DomCustomWidget::elementSizeHint() const': the
    child of the element, which lives inside this DomCustomWidget; None
    where it holds none.

    Returns
    -------

    Optional[DomSize]
      The child, or None.
    """
    from . import DomSize
    address = self.uglySide.call(
        'ritual_cute_dom_custom_widget_elementSizeHint')
    return domChild(self, DomSize, 'SizeHint', address)

  def takeElementSizeHint(self) -> Optional[DomSize]:
    """
    Calls Qt's 'DomSize * DomCustomWidget::takeElementSizeHint()': gives
    the child of the element back to the program, which owns it from here
    on, and this DomCustomWidget holds it no more; None where it holds
    none. The cute objects of the child handed out before are emptied:
    the one given here stands for it.

    Returns
    -------

    Optional[DomSize]
      The child, or None.
    """
    from . import DomSize
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementSizeHint():
      return None
    address = self.uglySide.call(
        'ritual_cute_dom_custom_widget_takeElementSizeHint')
    domEmpty(self, ('SizeHint',), 'taken out by \'takeElementSizeHint\'')
    if not address:
      return None
    return DomSize._cuteOwning(address)

  @overload(DomSize)
  def setElementSizeHint(self, a: DomSize) -> None:
    """
    Calls Qt's 'void DomCustomWidget::setElementSizeHint(DomSize *a)':
    the child of the element is the DomSize given, which this
    DomCustomWidget owns from here on. The child it replaces is deleted,
    and its cute objects emptied.

    Parameters
    ----------

    a
      DomSize: A DomSize the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomCustomWidget.
    """
    domCheck(self, a, 'setElementSizeHint')
    domEmpty(self, ('SizeHint',), 'replaced by \'setElementSizeHint\'')
    self.uglySide.call(
        'ritual_cute_dom_custom_widget_setElementSizeHint',
        self._addressOf(a))
    domAdopt(self, a, 'SizeHint')

  def hasElementSizeHint(self) -> bool:
    """Calls Qt's 'bool DomCustomWidget::hasElementSizeHint() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_custom_widget_hasElementSizeHint')

  def clearElementSizeHint(self) -> None:
    """
    Calls Qt's 'void DomCustomWidget::clearElementSizeHint()': deletes
    the child of the element, and empties its cute objects.
    """
    domEmpty(self, ('SizeHint',), 'cleared by \'clearElementSizeHint\'')
    self.uglySide.call('ritual_cute_dom_custom_widget_clearElementSizeHint')

  def elementAddPageMethod(self) -> str:
    """Calls Qt's 'QString DomCustomWidget::elementAddPageMethod() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_custom_widget_elementAddPageMethod')

  @overload(str)
  def setElementAddPageMethod(self, a: str) -> None:
    """
    Calls Qt's 'void DomCustomWidget::setElementAddPageMethod(const
    QString &a)'.
    """
    self.uglySide.call(
        'ritual_cute_dom_custom_widget_setElementAddPageMethod',
        a)

  def hasElementAddPageMethod(self) -> bool:
    """Calls Qt's 'bool DomCustomWidget::hasElementAddPageMethod() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_custom_widget_hasElementAddPageMethod')

  def clearElementAddPageMethod(self) -> None:
    """Calls Qt's 'void DomCustomWidget::clearElementAddPageMethod()'."""
    self.uglySide.call(
        'ritual_cute_dom_custom_widget_clearElementAddPageMethod')

  def elementContainer(self) -> int:
    """Calls Qt's 'int DomCustomWidget::elementContainer() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_custom_widget_elementContainer')

  @overload(int)
  def setElementContainer(self, a: int) -> None:
    """Calls Qt's 'void DomCustomWidget::setElementContainer(int a)'."""
    self.uglySide.call(
        'ritual_cute_dom_custom_widget_setElementContainer',
        a)

  def hasElementContainer(self) -> bool:
    """Calls Qt's 'bool DomCustomWidget::hasElementContainer() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_custom_widget_hasElementContainer')

  def clearElementContainer(self) -> None:
    """Calls Qt's 'void DomCustomWidget::clearElementContainer()'."""
    self.uglySide.call('ritual_cute_dom_custom_widget_clearElementContainer')

  def elementPixmap(self) -> str:
    """Calls Qt's 'QString DomCustomWidget::elementPixmap() const'."""
    return self.uglySide.call('ritual_cute_dom_custom_widget_elementPixmap')

  @overload(str)
  def setElementPixmap(self, a: str) -> None:
    """
    Calls Qt's 'void DomCustomWidget::setElementPixmap(const QString
    &a)'.
    """
    self.uglySide.call('ritual_cute_dom_custom_widget_setElementPixmap', a)

  def hasElementPixmap(self) -> bool:
    """Calls Qt's 'bool DomCustomWidget::hasElementPixmap() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_custom_widget_hasElementPixmap')

  def clearElementPixmap(self) -> None:
    """Calls Qt's 'void DomCustomWidget::clearElementPixmap()'."""
    self.uglySide.call('ritual_cute_dom_custom_widget_clearElementPixmap')

  def elementSlots(self) -> Optional[DomSlots]:
    """
    Calls Qt's 'DomSlots * DomCustomWidget::elementSlots() const': the
    child of the element, which lives inside this DomCustomWidget; None
    where it holds none.

    Returns
    -------

    Optional[DomSlots]
      The child, or None.
    """
    from . import DomSlots
    address = self.uglySide.call(
        'ritual_cute_dom_custom_widget_elementSlots')
    return domChild(self, DomSlots, 'Slots', address)

  def takeElementSlots(self) -> Optional[DomSlots]:
    """
    Calls Qt's 'DomSlots * DomCustomWidget::takeElementSlots()': gives
    the child of the element back to the program, which owns it from here
    on, and this DomCustomWidget holds it no more; None where it holds
    none. The cute objects of the child handed out before are emptied:
    the one given here stands for it.

    Returns
    -------

    Optional[DomSlots]
      The child, or None.
    """
    from . import DomSlots
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementSlots():
      return None
    address = self.uglySide.call(
        'ritual_cute_dom_custom_widget_takeElementSlots')
    domEmpty(self, ('Slots',), 'taken out by \'takeElementSlots\'')
    if not address:
      return None
    return DomSlots._cuteOwning(address)

  @overload(DomSlots)
  def setElementSlots(self, a: DomSlots) -> None:
    """
    Calls Qt's 'void DomCustomWidget::setElementSlots(DomSlots *a)': the
    child of the element is the DomSlots given, which this
    DomCustomWidget owns from here on. The child it replaces is deleted,
    and its cute objects emptied.

    Parameters
    ----------

    a
      DomSlots: A DomSlots the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomCustomWidget.
    """
    domCheck(self, a, 'setElementSlots')
    domEmpty(self, ('Slots',), 'replaced by \'setElementSlots\'')
    self.uglySide.call(
        'ritual_cute_dom_custom_widget_setElementSlots',
        self._addressOf(a))
    domAdopt(self, a, 'Slots')

  def hasElementSlots(self) -> bool:
    """Calls Qt's 'bool DomCustomWidget::hasElementSlots() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_custom_widget_hasElementSlots')

  def clearElementSlots(self) -> None:
    """
    Calls Qt's 'void DomCustomWidget::clearElementSlots()': deletes the
    child of the element, and empties its cute objects.
    """
    domEmpty(self, ('Slots',), 'cleared by \'clearElementSlots\'')
    self.uglySide.call('ritual_cute_dom_custom_widget_clearElementSlots')

  def elementPropertyspecifications(
      self) -> Optional[DomPropertySpecifications]:
    """
    Calls Qt's 'DomPropertySpecifications *
    DomCustomWidget::elementPropertyspecifications() const': the child of
    the element, which lives inside this DomCustomWidget; None where it
    holds none.

    Returns
    -------

    Optional[DomPropertySpecifications]
      The child, or None.
    """
    from . import DomPropertySpecifications
    address = self.uglySide.call(
        'ritual_cute_dom_custom_widget_elementPropertyspecifications')
    return domChild(
        self,
        DomPropertySpecifications,
        'Propertyspecifications',
        address)

  def takeElementPropertyspecifications(
      self) -> Optional[DomPropertySpecifications]:
    """
    Calls Qt's 'DomPropertySpecifications *
    DomCustomWidget::takeElementPropertyspecifications()': gives the
    child of the element back to the program, which owns it from here on,
    and this DomCustomWidget holds it no more; None where it holds none.
    The cute objects of the child handed out before are emptied: the one
    given here stands for it.

    Returns
    -------

    Optional[DomPropertySpecifications]
      The child, or None.
    """
    from . import DomPropertySpecifications
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementPropertyspecifications():
      return None
    address = self.uglySide.call(
        'ritual_cute_dom_custom_widget_takeElementPropertyspecifications')
    domEmpty(
        self,
        ('Propertyspecifications',),
        'taken out by \'takeElementPropertyspecifications\'')
    if not address:
      return None
    return DomPropertySpecifications._cuteOwning(address)

  @overload(DomPropertySpecifications)
  def setElementPropertyspecifications(
      self, a: DomPropertySpecifications) -> None:
    """
    Calls Qt's 'void DomCustomWidget::setElementPropertyspecifications(Do
    mPropertySpecifications *a)': the child of the element is the
    DomPropertySpecifications given, which this DomCustomWidget owns from
    here on. The child it replaces is deleted, and its cute objects
    emptied.

    Parameters
    ----------

    a
      DomPropertySpecifications: A DomPropertySpecifications the
      program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomCustomWidget.
    """
    domCheck(self, a, 'setElementPropertyspecifications')
    domEmpty(
        self,
        ('Propertyspecifications',),
        'replaced by \'setElementPropertyspecifications\'')
    self.uglySide.call(
        'ritual_cute_dom_custom_widget_setElementPropertyspecifications',
        self._addressOf(a))
    domAdopt(self, a, 'Propertyspecifications')

  def hasElementPropertyspecifications(self) -> bool:
    """
    Calls Qt's 'bool DomCustomWidget::hasElementPropertyspecifications()
    const'.
    """
    return self.uglySide.call(
        'ritual_cute_dom_custom_widget_hasElementPropertyspecifications')

  def clearElementPropertyspecifications(self) -> None:
    """
    Calls Qt's 'void
    DomCustomWidget::clearElementPropertyspecifications()': deletes the
    child of the element, and empties its cute objects.
    """
    domEmpty(
        self,
        ('Propertyspecifications',),
        'cleared by \'clearElementPropertyspecifications\'')
    self.uglySide.call(
        'ritual_cute_dom_custom_widget_clearElementPropertyspecifications')
