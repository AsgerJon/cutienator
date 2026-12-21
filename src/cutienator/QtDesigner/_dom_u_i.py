"""
DomUI binding of Qt Designer's ui4_p.h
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
  from . import DomButtonGroups
  from . import DomConnections
  from . import DomCustomWidgets
  from . import DomDesignerData
  from . import DomIncludes
  from . import DomLayoutDefault
  from . import DomLayoutFunction
  from . import DomResources
  from . import DomSlots
  from . import DomTabStops
  from . import DomWidget
else:
  #  The cute classes this file names in a signature; each is brought in
  #  by the program that uses it, and a signature naming it waits until
  #  then; see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']
  DomButtonGroups = WAIT['DomButtonGroups']
  DomConnections = WAIT['DomConnections']
  DomCustomWidgets = WAIT['DomCustomWidgets']
  DomDesignerData = WAIT['DomDesignerData']
  DomIncludes = WAIT['DomIncludes']
  DomLayoutDefault = WAIT['DomLayoutDefault']
  DomLayoutFunction = WAIT['DomLayoutFunction']
  DomResources = WAIT['DomResources']
  DomSlots = WAIT['DomSlots']
  DomTabStops = WAIT['DomTabStops']
  DomWidget = WAIT['DomWidget']


class DomUI(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomUI, the element '<ui>' of a '.ui' file
  as Qt reads it into memory: what Qt Designer, uic and QFormBuilder read a
  form from, and write one with. Qt declares it in its private header
  'ui4_p.h', and hands its objects out: a class of a program built on
  QFormBuilder is handed them, and makes them. A program makes one as
  'DomUI()', reads a '<ui>' into it with 'read', and writes it with
  'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive; 'DomUI'
  deletes it as it goes, as a setter of its element deletes the child it
  replaces, as 'clear...' and 'read' do, and its cute objects then raise
  RuntimeError, where C++ would read freed memory. A setter takes a child
  the program owns, and this one owns it from there on; 'take...' gives it
  back to the program.
  """

  __qt_class__ = 'DomUI'
  __delete_ritual__ = 'ritual_cute_dom_u_i_delete'

  #  The elements whose child Qt holds by its address, and deletes as it
  #  replaces it.
  __dom_elements__ = (
      'ButtonGroups', 'Connections', 'CustomWidgets', 'Designerdata',
      'Includes', 'LayoutDefault', 'LayoutFunction', 'Resources',
      'Slots', 'TabStops', 'Widget',
  )

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomUI::DomUI()', which is called at
    the first use: a new DomUI holding nothing, which Python owns.
    """
    #  DomUI::DomUI()
    ritual = ('ritual_cute_dom_u_i_new')
    self._noteCreation(DomUI, lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomUI::read(QXmlStreamReader &reader)': reads the
    element at the reader into this DomUI. Qt deletes the children it
    replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    domEmpty(self, self.__dom_elements__, 'read anew')
    self.uglySide.call('ritual_cute_dom_u_i_read', self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomUI::write(QXmlStreamWriter &writer, const QString
    &tagName = QString()) const': writes this DomUI as an element to the
    writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_u_i_write',
        self._valueOf(writer),
        tagName)

  def hasAttributeVersion(self) -> bool:
    """Calls Qt's 'bool DomUI::hasAttributeVersion() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_hasAttributeVersion')

  def attributeVersion(self) -> str:
    """Calls Qt's 'QString DomUI::attributeVersion() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_attributeVersion')

  @overload(str)
  def setAttributeVersion(self, a: str) -> None:
    """Calls Qt's 'void DomUI::setAttributeVersion(const QString &a)'."""
    self.uglySide.call('ritual_cute_dom_u_i_setAttributeVersion', a)

  def clearAttributeVersion(self) -> None:
    """Calls Qt's 'void DomUI::clearAttributeVersion()'."""
    self.uglySide.call('ritual_cute_dom_u_i_clearAttributeVersion')

  def hasAttributeLanguage(self) -> bool:
    """Calls Qt's 'bool DomUI::hasAttributeLanguage() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_hasAttributeLanguage')

  def attributeLanguage(self) -> str:
    """Calls Qt's 'QString DomUI::attributeLanguage() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_attributeLanguage')

  @overload(str)
  def setAttributeLanguage(self, a: str) -> None:
    """Calls Qt's 'void DomUI::setAttributeLanguage(const QString &a)'."""
    self.uglySide.call('ritual_cute_dom_u_i_setAttributeLanguage', a)

  def clearAttributeLanguage(self) -> None:
    """Calls Qt's 'void DomUI::clearAttributeLanguage()'."""
    self.uglySide.call('ritual_cute_dom_u_i_clearAttributeLanguage')

  def hasAttributeDisplayname(self) -> bool:
    """Calls Qt's 'bool DomUI::hasAttributeDisplayname() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_hasAttributeDisplayname')

  def attributeDisplayname(self) -> str:
    """Calls Qt's 'QString DomUI::attributeDisplayname() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_attributeDisplayname')

  @overload(str)
  def setAttributeDisplayname(self, a: str) -> None:
    """Calls Qt's 'void DomUI::setAttributeDisplayname(const QString &a)'."""
    self.uglySide.call('ritual_cute_dom_u_i_setAttributeDisplayname', a)

  def clearAttributeDisplayname(self) -> None:
    """Calls Qt's 'void DomUI::clearAttributeDisplayname()'."""
    self.uglySide.call('ritual_cute_dom_u_i_clearAttributeDisplayname')

  def hasAttributeIdbasedtr(self) -> bool:
    """Calls Qt's 'bool DomUI::hasAttributeIdbasedtr() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_hasAttributeIdbasedtr')

  def attributeIdbasedtr(self) -> bool:
    """Calls Qt's 'bool DomUI::attributeIdbasedtr() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_attributeIdbasedtr')

  @overload(bool)
  def setAttributeIdbasedtr(self, a: bool) -> None:
    """Calls Qt's 'void DomUI::setAttributeIdbasedtr(bool a)'."""
    self.uglySide.call('ritual_cute_dom_u_i_setAttributeIdbasedtr', a)

  def clearAttributeIdbasedtr(self) -> None:
    """Calls Qt's 'void DomUI::clearAttributeIdbasedtr()'."""
    self.uglySide.call('ritual_cute_dom_u_i_clearAttributeIdbasedtr')

  def hasAttributeLabel(self) -> bool:
    """Calls Qt's 'bool DomUI::hasAttributeLabel() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_hasAttributeLabel')

  def attributeLabel(self) -> str:
    """Calls Qt's 'QString DomUI::attributeLabel() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_attributeLabel')

  @overload(str)
  def setAttributeLabel(self, a: str) -> None:
    """Calls Qt's 'void DomUI::setAttributeLabel(const QString &a)'."""
    self.uglySide.call('ritual_cute_dom_u_i_setAttributeLabel', a)

  def clearAttributeLabel(self) -> None:
    """Calls Qt's 'void DomUI::clearAttributeLabel()'."""
    self.uglySide.call('ritual_cute_dom_u_i_clearAttributeLabel')

  def hasAttributeConnectslotsbyname(self) -> bool:
    """Calls Qt's 'bool DomUI::hasAttributeConnectslotsbyname() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_u_i_hasAttributeConnectslotsbyname')

  def attributeConnectslotsbyname(self) -> bool:
    """Calls Qt's 'bool DomUI::attributeConnectslotsbyname() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_u_i_attributeConnectslotsbyname')

  @overload(bool)
  def setAttributeConnectslotsbyname(self, a: bool) -> None:
    """Calls Qt's 'void DomUI::setAttributeConnectslotsbyname(bool a)'."""
    self.uglySide.call(
        'ritual_cute_dom_u_i_setAttributeConnectslotsbyname',
        a)

  def clearAttributeConnectslotsbyname(self) -> None:
    """Calls Qt's 'void DomUI::clearAttributeConnectslotsbyname()'."""
    self.uglySide.call(
        'ritual_cute_dom_u_i_clearAttributeConnectslotsbyname')

  def hasAttributeStdsetdef(self) -> bool:
    """Calls Qt's 'bool DomUI::hasAttributeStdsetdef() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_hasAttributeStdsetdef')

  def attributeStdsetdef(self) -> int:
    """Calls Qt's 'int DomUI::attributeStdsetdef() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_attributeStdsetdef')

  @overload(int)
  def setAttributeStdsetdef(self, a: int) -> None:
    """Calls Qt's 'void DomUI::setAttributeStdsetdef(int a)'."""
    self.uglySide.call('ritual_cute_dom_u_i_setAttributeStdsetdef', a)

  def clearAttributeStdsetdef(self) -> None:
    """Calls Qt's 'void DomUI::clearAttributeStdsetdef()'."""
    self.uglySide.call('ritual_cute_dom_u_i_clearAttributeStdsetdef')

  def hasAttributeStdSetDef(self) -> bool:
    """Calls Qt's 'bool DomUI::hasAttributeStdSetDef() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_hasAttributeStdSetDef')

  def attributeStdSetDef(self) -> int:
    """Calls Qt's 'int DomUI::attributeStdSetDef() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_attributeStdSetDef')

  @overload(int)
  def setAttributeStdSetDef(self, a: int) -> None:
    """Calls Qt's 'void DomUI::setAttributeStdSetDef(int a)'."""
    self.uglySide.call('ritual_cute_dom_u_i_setAttributeStdSetDef', a)

  def clearAttributeStdSetDef(self) -> None:
    """Calls Qt's 'void DomUI::clearAttributeStdSetDef()'."""
    self.uglySide.call('ritual_cute_dom_u_i_clearAttributeStdSetDef')

  def elementAuthor(self) -> str:
    """Calls Qt's 'QString DomUI::elementAuthor() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_elementAuthor')

  @overload(str)
  def setElementAuthor(self, a: str) -> None:
    """Calls Qt's 'void DomUI::setElementAuthor(const QString &a)'."""
    self.uglySide.call('ritual_cute_dom_u_i_setElementAuthor', a)

  def hasElementAuthor(self) -> bool:
    """Calls Qt's 'bool DomUI::hasElementAuthor() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_hasElementAuthor')

  def clearElementAuthor(self) -> None:
    """Calls Qt's 'void DomUI::clearElementAuthor()'."""
    self.uglySide.call('ritual_cute_dom_u_i_clearElementAuthor')

  def elementComment(self) -> str:
    """Calls Qt's 'QString DomUI::elementComment() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_elementComment')

  @overload(str)
  def setElementComment(self, a: str) -> None:
    """Calls Qt's 'void DomUI::setElementComment(const QString &a)'."""
    self.uglySide.call('ritual_cute_dom_u_i_setElementComment', a)

  def hasElementComment(self) -> bool:
    """Calls Qt's 'bool DomUI::hasElementComment() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_hasElementComment')

  def clearElementComment(self) -> None:
    """Calls Qt's 'void DomUI::clearElementComment()'."""
    self.uglySide.call('ritual_cute_dom_u_i_clearElementComment')

  def elementExportMacro(self) -> str:
    """Calls Qt's 'QString DomUI::elementExportMacro() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_elementExportMacro')

  @overload(str)
  def setElementExportMacro(self, a: str) -> None:
    """Calls Qt's 'void DomUI::setElementExportMacro(const QString &a)'."""
    self.uglySide.call('ritual_cute_dom_u_i_setElementExportMacro', a)

  def hasElementExportMacro(self) -> bool:
    """Calls Qt's 'bool DomUI::hasElementExportMacro() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_hasElementExportMacro')

  def clearElementExportMacro(self) -> None:
    """Calls Qt's 'void DomUI::clearElementExportMacro()'."""
    self.uglySide.call('ritual_cute_dom_u_i_clearElementExportMacro')

  def elementClass(self) -> str:
    """Calls Qt's 'QString DomUI::elementClass() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_elementClass')

  @overload(str)
  def setElementClass(self, a: str) -> None:
    """Calls Qt's 'void DomUI::setElementClass(const QString &a)'."""
    self.uglySide.call('ritual_cute_dom_u_i_setElementClass', a)

  def hasElementClass(self) -> bool:
    """Calls Qt's 'bool DomUI::hasElementClass() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_hasElementClass')

  def clearElementClass(self) -> None:
    """Calls Qt's 'void DomUI::clearElementClass()'."""
    self.uglySide.call('ritual_cute_dom_u_i_clearElementClass')

  def elementWidget(self) -> Optional[DomWidget]:
    """
    Calls Qt's 'DomWidget * DomUI::elementWidget() const': the child of
    the element, which lives inside this DomUI; None where it holds none.

    Returns
    -------

    Optional[DomWidget]
      The child, or None.
    """
    from . import DomWidget
    address = self.uglySide.call('ritual_cute_dom_u_i_elementWidget')
    return domChild(self, DomWidget, 'Widget', address)

  def takeElementWidget(self) -> Optional[DomWidget]:
    """
    Calls Qt's 'DomWidget * DomUI::takeElementWidget()': gives the child
    of the element back to the program, which owns it from here on, and
    this DomUI holds it no more; None where it holds none. The cute
    objects of the child handed out before are emptied: the one given
    here stands for it.

    Returns
    -------

    Optional[DomWidget]
      The child, or None.
    """
    from . import DomWidget
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementWidget():
      return None
    address = self.uglySide.call('ritual_cute_dom_u_i_takeElementWidget')
    domEmpty(self, ('Widget',), 'taken out by \'takeElementWidget\'')
    if not address:
      return None
    return DomWidget._cuteOwning(address)

  @overload(DomWidget)
  def setElementWidget(self, a: DomWidget) -> None:
    """
    Calls Qt's 'void DomUI::setElementWidget(DomWidget *a)': the child of
    the element is the DomWidget given, which this DomUI owns from here
    on. The child it replaces is deleted, and its cute objects emptied.

    Parameters
    ----------

    a
      DomWidget: A DomWidget the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomUI.
    """
    domCheck(self, a, 'setElementWidget')
    domEmpty(self, ('Widget',), 'replaced by \'setElementWidget\'')
    self.uglySide.call(
        'ritual_cute_dom_u_i_setElementWidget',
        self._addressOf(a))
    domAdopt(self, a, 'Widget')

  def hasElementWidget(self) -> bool:
    """Calls Qt's 'bool DomUI::hasElementWidget() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_hasElementWidget')

  def clearElementWidget(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementWidget()': deletes the child of
    the element, and empties its cute objects.
    """
    domEmpty(self, ('Widget',), 'cleared by \'clearElementWidget\'')
    self.uglySide.call('ritual_cute_dom_u_i_clearElementWidget')

  def elementLayoutDefault(self) -> Optional[DomLayoutDefault]:
    """
    Calls Qt's 'DomLayoutDefault * DomUI::elementLayoutDefault() const':
    the child of the element, which lives inside this DomUI; None where
    it holds none.

    Returns
    -------

    Optional[DomLayoutDefault]
      The child, or None.
    """
    from . import DomLayoutDefault
    address = self.uglySide.call('ritual_cute_dom_u_i_elementLayoutDefault')
    return domChild(self, DomLayoutDefault, 'LayoutDefault', address)

  def takeElementLayoutDefault(self) -> Optional[DomLayoutDefault]:
    """
    Calls Qt's 'DomLayoutDefault * DomUI::takeElementLayoutDefault()':
    gives the child of the element back to the program, which owns it
    from here on, and this DomUI holds it no more; None where it holds
    none. The cute objects of the child handed out before are emptied:
    the one given here stands for it.

    Returns
    -------

    Optional[DomLayoutDefault]
      The child, or None.
    """
    from . import DomLayoutDefault
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementLayoutDefault():
      return None
    address = self.uglySide.call(
        'ritual_cute_dom_u_i_takeElementLayoutDefault')
    domEmpty(
        self,
        ('LayoutDefault',),
        'taken out by \'takeElementLayoutDefault\'')
    if not address:
      return None
    return DomLayoutDefault._cuteOwning(address)

  @overload(DomLayoutDefault)
  def setElementLayoutDefault(self, a: DomLayoutDefault) -> None:
    """
    Calls Qt's 'void DomUI::setElementLayoutDefault(DomLayoutDefault
    *a)': the child of the element is the DomLayoutDefault given, which
    this DomUI owns from here on. The child it replaces is deleted, and
    its cute objects emptied.

    Parameters
    ----------

    a
      DomLayoutDefault: A DomLayoutDefault the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomUI.
    """
    domCheck(self, a, 'setElementLayoutDefault')
    domEmpty(
        self,
        ('LayoutDefault',),
        'replaced by \'setElementLayoutDefault\'')
    self.uglySide.call(
        'ritual_cute_dom_u_i_setElementLayoutDefault',
        self._addressOf(a))
    domAdopt(self, a, 'LayoutDefault')

  def hasElementLayoutDefault(self) -> bool:
    """Calls Qt's 'bool DomUI::hasElementLayoutDefault() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_hasElementLayoutDefault')

  def clearElementLayoutDefault(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementLayoutDefault()': deletes the
    child of the element, and empties its cute objects.
    """
    domEmpty(
        self,
        ('LayoutDefault',),
        'cleared by \'clearElementLayoutDefault\'')
    self.uglySide.call('ritual_cute_dom_u_i_clearElementLayoutDefault')

  def elementLayoutFunction(self) -> Optional[DomLayoutFunction]:
    """
    Calls Qt's 'DomLayoutFunction * DomUI::elementLayoutFunction()
    const': the child of the element, which lives inside this DomUI; None
    where it holds none.

    Returns
    -------

    Optional[DomLayoutFunction]
      The child, or None.
    """
    from . import DomLayoutFunction
    address = self.uglySide.call('ritual_cute_dom_u_i_elementLayoutFunction')
    return domChild(self, DomLayoutFunction, 'LayoutFunction', address)

  def takeElementLayoutFunction(self) -> Optional[DomLayoutFunction]:
    """
    Calls Qt's 'DomLayoutFunction * DomUI::takeElementLayoutFunction()':
    gives the child of the element back to the program, which owns it
    from here on, and this DomUI holds it no more; None where it holds
    none. The cute objects of the child handed out before are emptied:
    the one given here stands for it.

    Returns
    -------

    Optional[DomLayoutFunction]
      The child, or None.
    """
    from . import DomLayoutFunction
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementLayoutFunction():
      return None
    address = self.uglySide.call(
        'ritual_cute_dom_u_i_takeElementLayoutFunction')
    domEmpty(
        self,
        ('LayoutFunction',),
        'taken out by \'takeElementLayoutFunction\'')
    if not address:
      return None
    return DomLayoutFunction._cuteOwning(address)

  @overload(DomLayoutFunction)
  def setElementLayoutFunction(self, a: DomLayoutFunction) -> None:
    """
    Calls Qt's 'void DomUI::setElementLayoutFunction(DomLayoutFunction
    *a)': the child of the element is the DomLayoutFunction given, which
    this DomUI owns from here on. The child it replaces is deleted, and
    its cute objects emptied.

    Parameters
    ----------

    a
      DomLayoutFunction: A DomLayoutFunction the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomUI.
    """
    domCheck(self, a, 'setElementLayoutFunction')
    domEmpty(
        self,
        ('LayoutFunction',),
        'replaced by \'setElementLayoutFunction\'')
    self.uglySide.call(
        'ritual_cute_dom_u_i_setElementLayoutFunction',
        self._addressOf(a))
    domAdopt(self, a, 'LayoutFunction')

  def hasElementLayoutFunction(self) -> bool:
    """Calls Qt's 'bool DomUI::hasElementLayoutFunction() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_hasElementLayoutFunction')

  def clearElementLayoutFunction(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementLayoutFunction()': deletes the
    child of the element, and empties its cute objects.
    """
    domEmpty(
        self,
        ('LayoutFunction',),
        'cleared by \'clearElementLayoutFunction\'')
    self.uglySide.call('ritual_cute_dom_u_i_clearElementLayoutFunction')

  def elementPixmapFunction(self) -> str:
    """Calls Qt's 'QString DomUI::elementPixmapFunction() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_elementPixmapFunction')

  @overload(str)
  def setElementPixmapFunction(self, a: str) -> None:
    """
    Calls Qt's 'void DomUI::setElementPixmapFunction(const QString &a)'.
    """
    self.uglySide.call('ritual_cute_dom_u_i_setElementPixmapFunction', a)

  def hasElementPixmapFunction(self) -> bool:
    """Calls Qt's 'bool DomUI::hasElementPixmapFunction() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_hasElementPixmapFunction')

  def clearElementPixmapFunction(self) -> None:
    """Calls Qt's 'void DomUI::clearElementPixmapFunction()'."""
    self.uglySide.call('ritual_cute_dom_u_i_clearElementPixmapFunction')

  def elementCustomWidgets(self) -> Optional[DomCustomWidgets]:
    """
    Calls Qt's 'DomCustomWidgets * DomUI::elementCustomWidgets() const':
    the child of the element, which lives inside this DomUI; None where
    it holds none.

    Returns
    -------

    Optional[DomCustomWidgets]
      The child, or None.
    """
    from . import DomCustomWidgets
    address = self.uglySide.call('ritual_cute_dom_u_i_elementCustomWidgets')
    return domChild(self, DomCustomWidgets, 'CustomWidgets', address)

  def takeElementCustomWidgets(self) -> Optional[DomCustomWidgets]:
    """
    Calls Qt's 'DomCustomWidgets * DomUI::takeElementCustomWidgets()':
    gives the child of the element back to the program, which owns it
    from here on, and this DomUI holds it no more; None where it holds
    none. The cute objects of the child handed out before are emptied:
    the one given here stands for it.

    Returns
    -------

    Optional[DomCustomWidgets]
      The child, or None.
    """
    from . import DomCustomWidgets
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementCustomWidgets():
      return None
    address = self.uglySide.call(
        'ritual_cute_dom_u_i_takeElementCustomWidgets')
    domEmpty(
        self,
        ('CustomWidgets',),
        'taken out by \'takeElementCustomWidgets\'')
    if not address:
      return None
    return DomCustomWidgets._cuteOwning(address)

  @overload(DomCustomWidgets)
  def setElementCustomWidgets(self, a: DomCustomWidgets) -> None:
    """
    Calls Qt's 'void DomUI::setElementCustomWidgets(DomCustomWidgets
    *a)': the child of the element is the DomCustomWidgets given, which
    this DomUI owns from here on. The child it replaces is deleted, and
    its cute objects emptied.

    Parameters
    ----------

    a
      DomCustomWidgets: A DomCustomWidgets the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomUI.
    """
    domCheck(self, a, 'setElementCustomWidgets')
    domEmpty(
        self,
        ('CustomWidgets',),
        'replaced by \'setElementCustomWidgets\'')
    self.uglySide.call(
        'ritual_cute_dom_u_i_setElementCustomWidgets',
        self._addressOf(a))
    domAdopt(self, a, 'CustomWidgets')

  def hasElementCustomWidgets(self) -> bool:
    """Calls Qt's 'bool DomUI::hasElementCustomWidgets() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_hasElementCustomWidgets')

  def clearElementCustomWidgets(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementCustomWidgets()': deletes the
    child of the element, and empties its cute objects.
    """
    domEmpty(
        self,
        ('CustomWidgets',),
        'cleared by \'clearElementCustomWidgets\'')
    self.uglySide.call('ritual_cute_dom_u_i_clearElementCustomWidgets')

  def elementTabStops(self) -> Optional[DomTabStops]:
    """
    Calls Qt's 'DomTabStops * DomUI::elementTabStops() const': the child
    of the element, which lives inside this DomUI; None where it holds
    none.

    Returns
    -------

    Optional[DomTabStops]
      The child, or None.
    """
    from . import DomTabStops
    address = self.uglySide.call('ritual_cute_dom_u_i_elementTabStops')
    return domChild(self, DomTabStops, 'TabStops', address)

  def takeElementTabStops(self) -> Optional[DomTabStops]:
    """
    Calls Qt's 'DomTabStops * DomUI::takeElementTabStops()': gives the
    child of the element back to the program, which owns it from here on,
    and this DomUI holds it no more; None where it holds none. The cute
    objects of the child handed out before are emptied: the one given
    here stands for it.

    Returns
    -------

    Optional[DomTabStops]
      The child, or None.
    """
    from . import DomTabStops
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementTabStops():
      return None
    address = self.uglySide.call('ritual_cute_dom_u_i_takeElementTabStops')
    domEmpty(self, ('TabStops',), 'taken out by \'takeElementTabStops\'')
    if not address:
      return None
    return DomTabStops._cuteOwning(address)

  @overload(DomTabStops)
  def setElementTabStops(self, a: DomTabStops) -> None:
    """
    Calls Qt's 'void DomUI::setElementTabStops(DomTabStops *a)': the
    child of the element is the DomTabStops given, which this DomUI owns
    from here on. The child it replaces is deleted, and its cute objects
    emptied.

    Parameters
    ----------

    a
      DomTabStops: A DomTabStops the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomUI.
    """
    domCheck(self, a, 'setElementTabStops')
    domEmpty(self, ('TabStops',), 'replaced by \'setElementTabStops\'')
    self.uglySide.call(
        'ritual_cute_dom_u_i_setElementTabStops',
        self._addressOf(a))
    domAdopt(self, a, 'TabStops')

  def hasElementTabStops(self) -> bool:
    """Calls Qt's 'bool DomUI::hasElementTabStops() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_hasElementTabStops')

  def clearElementTabStops(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementTabStops()': deletes the child of
    the element, and empties its cute objects.
    """
    domEmpty(self, ('TabStops',), 'cleared by \'clearElementTabStops\'')
    self.uglySide.call('ritual_cute_dom_u_i_clearElementTabStops')

  def elementIncludes(self) -> Optional[DomIncludes]:
    """
    Calls Qt's 'DomIncludes * DomUI::elementIncludes() const': the child
    of the element, which lives inside this DomUI; None where it holds
    none.

    Returns
    -------

    Optional[DomIncludes]
      The child, or None.
    """
    from . import DomIncludes
    address = self.uglySide.call('ritual_cute_dom_u_i_elementIncludes')
    return domChild(self, DomIncludes, 'Includes', address)

  def takeElementIncludes(self) -> Optional[DomIncludes]:
    """
    Calls Qt's 'DomIncludes * DomUI::takeElementIncludes()': gives the
    child of the element back to the program, which owns it from here on,
    and this DomUI holds it no more; None where it holds none. The cute
    objects of the child handed out before are emptied: the one given
    here stands for it.

    Returns
    -------

    Optional[DomIncludes]
      The child, or None.
    """
    from . import DomIncludes
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementIncludes():
      return None
    address = self.uglySide.call('ritual_cute_dom_u_i_takeElementIncludes')
    domEmpty(self, ('Includes',), 'taken out by \'takeElementIncludes\'')
    if not address:
      return None
    return DomIncludes._cuteOwning(address)

  @overload(DomIncludes)
  def setElementIncludes(self, a: DomIncludes) -> None:
    """
    Calls Qt's 'void DomUI::setElementIncludes(DomIncludes *a)': the
    child of the element is the DomIncludes given, which this DomUI owns
    from here on. The child it replaces is deleted, and its cute objects
    emptied.

    Parameters
    ----------

    a
      DomIncludes: A DomIncludes the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomUI.
    """
    domCheck(self, a, 'setElementIncludes')
    domEmpty(self, ('Includes',), 'replaced by \'setElementIncludes\'')
    self.uglySide.call(
        'ritual_cute_dom_u_i_setElementIncludes',
        self._addressOf(a))
    domAdopt(self, a, 'Includes')

  def hasElementIncludes(self) -> bool:
    """Calls Qt's 'bool DomUI::hasElementIncludes() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_hasElementIncludes')

  def clearElementIncludes(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementIncludes()': deletes the child of
    the element, and empties its cute objects.
    """
    domEmpty(self, ('Includes',), 'cleared by \'clearElementIncludes\'')
    self.uglySide.call('ritual_cute_dom_u_i_clearElementIncludes')

  def elementResources(self) -> Optional[DomResources]:
    """
    Calls Qt's 'DomResources * DomUI::elementResources() const': the
    child of the element, which lives inside this DomUI; None where it
    holds none.

    Returns
    -------

    Optional[DomResources]
      The child, or None.
    """
    from . import DomResources
    address = self.uglySide.call('ritual_cute_dom_u_i_elementResources')
    return domChild(self, DomResources, 'Resources', address)

  def takeElementResources(self) -> Optional[DomResources]:
    """
    Calls Qt's 'DomResources * DomUI::takeElementResources()': gives the
    child of the element back to the program, which owns it from here on,
    and this DomUI holds it no more; None where it holds none. The cute
    objects of the child handed out before are emptied: the one given
    here stands for it.

    Returns
    -------

    Optional[DomResources]
      The child, or None.
    """
    from . import DomResources
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementResources():
      return None
    address = self.uglySide.call('ritual_cute_dom_u_i_takeElementResources')
    domEmpty(self, ('Resources',), 'taken out by \'takeElementResources\'')
    if not address:
      return None
    return DomResources._cuteOwning(address)

  @overload(DomResources)
  def setElementResources(self, a: DomResources) -> None:
    """
    Calls Qt's 'void DomUI::setElementResources(DomResources *a)': the
    child of the element is the DomResources given, which this DomUI owns
    from here on. The child it replaces is deleted, and its cute objects
    emptied.

    Parameters
    ----------

    a
      DomResources: A DomResources the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomUI.
    """
    domCheck(self, a, 'setElementResources')
    domEmpty(self, ('Resources',), 'replaced by \'setElementResources\'')
    self.uglySide.call(
        'ritual_cute_dom_u_i_setElementResources',
        self._addressOf(a))
    domAdopt(self, a, 'Resources')

  def hasElementResources(self) -> bool:
    """Calls Qt's 'bool DomUI::hasElementResources() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_hasElementResources')

  def clearElementResources(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementResources()': deletes the child
    of the element, and empties its cute objects.
    """
    domEmpty(self, ('Resources',), 'cleared by \'clearElementResources\'')
    self.uglySide.call('ritual_cute_dom_u_i_clearElementResources')

  def elementConnections(self) -> Optional[DomConnections]:
    """
    Calls Qt's 'DomConnections * DomUI::elementConnections() const': the
    child of the element, which lives inside this DomUI; None where it
    holds none.

    Returns
    -------

    Optional[DomConnections]
      The child, or None.
    """
    from . import DomConnections
    address = self.uglySide.call('ritual_cute_dom_u_i_elementConnections')
    return domChild(self, DomConnections, 'Connections', address)

  def takeElementConnections(self) -> Optional[DomConnections]:
    """
    Calls Qt's 'DomConnections * DomUI::takeElementConnections()': gives
    the child of the element back to the program, which owns it from here
    on, and this DomUI holds it no more; None where it holds none. The
    cute objects of the child handed out before are emptied: the one
    given here stands for it.

    Returns
    -------

    Optional[DomConnections]
      The child, or None.
    """
    from . import DomConnections
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementConnections():
      return None
    address = self.uglySide.call(
        'ritual_cute_dom_u_i_takeElementConnections')
    domEmpty(
        self,
        ('Connections',),
        'taken out by \'takeElementConnections\'')
    if not address:
      return None
    return DomConnections._cuteOwning(address)

  @overload(DomConnections)
  def setElementConnections(self, a: DomConnections) -> None:
    """
    Calls Qt's 'void DomUI::setElementConnections(DomConnections *a)':
    the child of the element is the DomConnections given, which this
    DomUI owns from here on. The child it replaces is deleted, and its
    cute objects emptied.

    Parameters
    ----------

    a
      DomConnections: A DomConnections the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomUI.
    """
    domCheck(self, a, 'setElementConnections')
    domEmpty(self, ('Connections',), 'replaced by \'setElementConnections\'')
    self.uglySide.call(
        'ritual_cute_dom_u_i_setElementConnections',
        self._addressOf(a))
    domAdopt(self, a, 'Connections')

  def hasElementConnections(self) -> bool:
    """Calls Qt's 'bool DomUI::hasElementConnections() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_hasElementConnections')

  def clearElementConnections(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementConnections()': deletes the child
    of the element, and empties its cute objects.
    """
    domEmpty(
        self,
        ('Connections',),
        'cleared by \'clearElementConnections\'')
    self.uglySide.call('ritual_cute_dom_u_i_clearElementConnections')

  def elementDesignerdata(self) -> Optional[DomDesignerData]:
    """
    Calls Qt's 'DomDesignerData * DomUI::elementDesignerdata() const':
    the child of the element, which lives inside this DomUI; None where
    it holds none.

    Returns
    -------

    Optional[DomDesignerData]
      The child, or None.
    """
    from . import DomDesignerData
    address = self.uglySide.call('ritual_cute_dom_u_i_elementDesignerdata')
    return domChild(self, DomDesignerData, 'Designerdata', address)

  def takeElementDesignerdata(self) -> Optional[DomDesignerData]:
    """
    Calls Qt's 'DomDesignerData * DomUI::takeElementDesignerdata()':
    gives the child of the element back to the program, which owns it
    from here on, and this DomUI holds it no more; None where it holds
    none. The cute objects of the child handed out before are emptied:
    the one given here stands for it.

    Returns
    -------

    Optional[DomDesignerData]
      The child, or None.
    """
    from . import DomDesignerData
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementDesignerdata():
      return None
    address = self.uglySide.call(
        'ritual_cute_dom_u_i_takeElementDesignerdata')
    domEmpty(
        self,
        ('Designerdata',),
        'taken out by \'takeElementDesignerdata\'')
    if not address:
      return None
    return DomDesignerData._cuteOwning(address)

  @overload(DomDesignerData)
  def setElementDesignerdata(self, a: DomDesignerData) -> None:
    """
    Calls Qt's 'void DomUI::setElementDesignerdata(DomDesignerData *a)':
    the child of the element is the DomDesignerData given, which this
    DomUI owns from here on. The child it replaces is deleted, and its
    cute objects emptied.

    Parameters
    ----------

    a
      DomDesignerData: A DomDesignerData the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomUI.
    """
    domCheck(self, a, 'setElementDesignerdata')
    domEmpty(
        self,
        ('Designerdata',),
        'replaced by \'setElementDesignerdata\'')
    self.uglySide.call(
        'ritual_cute_dom_u_i_setElementDesignerdata',
        self._addressOf(a))
    domAdopt(self, a, 'Designerdata')

  def hasElementDesignerdata(self) -> bool:
    """Calls Qt's 'bool DomUI::hasElementDesignerdata() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_hasElementDesignerdata')

  def clearElementDesignerdata(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementDesignerdata()': deletes the
    child of the element, and empties its cute objects.
    """
    domEmpty(
        self,
        ('Designerdata',),
        'cleared by \'clearElementDesignerdata\'')
    self.uglySide.call('ritual_cute_dom_u_i_clearElementDesignerdata')

  def elementSlots(self) -> Optional[DomSlots]:
    """
    Calls Qt's 'DomSlots * DomUI::elementSlots() const': the child of the
    element, which lives inside this DomUI; None where it holds none.

    Returns
    -------

    Optional[DomSlots]
      The child, or None.
    """
    from . import DomSlots
    address = self.uglySide.call('ritual_cute_dom_u_i_elementSlots')
    return domChild(self, DomSlots, 'Slots', address)

  def takeElementSlots(self) -> Optional[DomSlots]:
    """
    Calls Qt's 'DomSlots * DomUI::takeElementSlots()': gives the child of
    the element back to the program, which owns it from here on, and this
    DomUI holds it no more; None where it holds none. The cute objects of
    the child handed out before are emptied: the one given here stands
    for it.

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
    address = self.uglySide.call('ritual_cute_dom_u_i_takeElementSlots')
    domEmpty(self, ('Slots',), 'taken out by \'takeElementSlots\'')
    if not address:
      return None
    return DomSlots._cuteOwning(address)

  @overload(DomSlots)
  def setElementSlots(self, a: DomSlots) -> None:
    """
    Calls Qt's 'void DomUI::setElementSlots(DomSlots *a)': the child of
    the element is the DomSlots given, which this DomUI owns from here
    on. The child it replaces is deleted, and its cute objects emptied.

    Parameters
    ----------

    a
      DomSlots: A DomSlots the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomUI.
    """
    domCheck(self, a, 'setElementSlots')
    domEmpty(self, ('Slots',), 'replaced by \'setElementSlots\'')
    self.uglySide.call(
        'ritual_cute_dom_u_i_setElementSlots',
        self._addressOf(a))
    domAdopt(self, a, 'Slots')

  def hasElementSlots(self) -> bool:
    """Calls Qt's 'bool DomUI::hasElementSlots() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_hasElementSlots')

  def clearElementSlots(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementSlots()': deletes the child of
    the element, and empties its cute objects.
    """
    domEmpty(self, ('Slots',), 'cleared by \'clearElementSlots\'')
    self.uglySide.call('ritual_cute_dom_u_i_clearElementSlots')

  def elementButtonGroups(self) -> Optional[DomButtonGroups]:
    """
    Calls Qt's 'DomButtonGroups * DomUI::elementButtonGroups() const':
    the child of the element, which lives inside this DomUI; None where
    it holds none.

    Returns
    -------

    Optional[DomButtonGroups]
      The child, or None.
    """
    from . import DomButtonGroups
    address = self.uglySide.call('ritual_cute_dom_u_i_elementButtonGroups')
    return domChild(self, DomButtonGroups, 'ButtonGroups', address)

  def takeElementButtonGroups(self) -> Optional[DomButtonGroups]:
    """
    Calls Qt's 'DomButtonGroups * DomUI::takeElementButtonGroups()':
    gives the child of the element back to the program, which owns it
    from here on, and this DomUI holds it no more; None where it holds
    none. The cute objects of the child handed out before are emptied:
    the one given here stands for it.

    Returns
    -------

    Optional[DomButtonGroups]
      The child, or None.
    """
    from . import DomButtonGroups
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementButtonGroups():
      return None
    address = self.uglySide.call(
        'ritual_cute_dom_u_i_takeElementButtonGroups')
    domEmpty(
        self,
        ('ButtonGroups',),
        'taken out by \'takeElementButtonGroups\'')
    if not address:
      return None
    return DomButtonGroups._cuteOwning(address)

  @overload(DomButtonGroups)
  def setElementButtonGroups(self, a: DomButtonGroups) -> None:
    """
    Calls Qt's 'void DomUI::setElementButtonGroups(DomButtonGroups *a)':
    the child of the element is the DomButtonGroups given, which this
    DomUI owns from here on. The child it replaces is deleted, and its
    cute objects emptied.

    Parameters
    ----------

    a
      DomButtonGroups: A DomButtonGroups the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomUI.
    """
    domCheck(self, a, 'setElementButtonGroups')
    domEmpty(
        self,
        ('ButtonGroups',),
        'replaced by \'setElementButtonGroups\'')
    self.uglySide.call(
        'ritual_cute_dom_u_i_setElementButtonGroups',
        self._addressOf(a))
    domAdopt(self, a, 'ButtonGroups')

  def hasElementButtonGroups(self) -> bool:
    """Calls Qt's 'bool DomUI::hasElementButtonGroups() const'."""
    return self.uglySide.call('ritual_cute_dom_u_i_hasElementButtonGroups')

  def clearElementButtonGroups(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementButtonGroups()': deletes the
    child of the element, and empties its cute objects.
    """
    domEmpty(
        self,
        ('ButtonGroups',),
        'cleared by \'clearElementButtonGroups\'')
    self.uglySide.call('ritual_cute_dom_u_i_clearElementButtonGroups')
