"""
DomUI binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomUI to be private: it declares the class in a header it calls
#  private. cutienator does not care. Qt hands objects of the class out all
#  the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QXmlStreamReader, QXmlStreamWriter
  from . import DomButtonGroups, DomConnections, DomCustomWidgets
  from . import DomDesignerData, DomIncludes, DomLayoutDefault
  from . import DomLayoutFunction, DomResources, DomSlots, DomTabStops
  from . import DomWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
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
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class DomUI(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomUI: a plain Python object standing in front of one
  C++ DomUI.

  What exists
  -----------

  Every function of Qt's DomUI that has a ritual and that Python can call so
  far, 109 names in all: 'read', 'write', 'hasAttributeVersion',
  'attributeVersion', 'setAttributeVersion', 'clearAttributeVersion',
  'hasAttributeLanguage', 'attributeLanguage', 'setAttributeLanguage',
  'clearAttributeLanguage', 'hasAttributeDisplayname',
  'attributeDisplayname', 'setAttributeDisplayname',
  'clearAttributeDisplayname', 'hasAttributeIdbasedtr', 'attributeIdbasedtr',
  'setAttributeIdbasedtr', 'clearAttributeIdbasedtr', 'hasAttributeLabel',
  'attributeLabel', 'setAttributeLabel', 'clearAttributeLabel',
  'hasAttributeConnectslotsbyname', 'attributeConnectslotsbyname',
  'setAttributeConnectslotsbyname', 'clearAttributeConnectslotsbyname',
  'hasAttributeStdsetdef', 'attributeStdsetdef', 'setAttributeStdsetdef',
  'clearAttributeStdsetdef', 'hasAttributeStdSetDef', 'attributeStdSetDef',
  'setAttributeStdSetDef', 'clearAttributeStdSetDef', 'elementAuthor',
  'setElementAuthor', 'hasElementAuthor', 'clearElementAuthor',
  'elementComment', 'setElementComment', 'hasElementComment',
  'clearElementComment', 'elementExportMacro', 'setElementExportMacro',
  'hasElementExportMacro', 'clearElementExportMacro', 'elementClass',
  'setElementClass', 'hasElementClass', 'clearElementClass', 'elementWidget',
  'takeElementWidget', 'setElementWidget', 'hasElementWidget',
  'clearElementWidget', 'elementLayoutDefault', 'takeElementLayoutDefault',
  'setElementLayoutDefault', 'hasElementLayoutDefault',
  'clearElementLayoutDefault', 'elementLayoutFunction',
  'takeElementLayoutFunction', 'setElementLayoutFunction',
  'hasElementLayoutFunction', 'clearElementLayoutFunction',
  'elementPixmapFunction', 'setElementPixmapFunction',
  'hasElementPixmapFunction', 'clearElementPixmapFunction',
  'elementCustomWidgets', 'takeElementCustomWidgets',
  'setElementCustomWidgets', 'hasElementCustomWidgets',
  'clearElementCustomWidgets', 'elementTabStops', 'takeElementTabStops',
  'setElementTabStops', 'hasElementTabStops', 'clearElementTabStops',
  'elementIncludes', 'takeElementIncludes', 'setElementIncludes',
  'hasElementIncludes', 'clearElementIncludes', 'elementResources',
  'takeElementResources', 'setElementResources', 'hasElementResources',
  'clearElementResources', 'elementConnections', 'takeElementConnections',
  'setElementConnections', 'hasElementConnections',
  'clearElementConnections', 'elementDesignerdata',
  'takeElementDesignerdata', 'setElementDesignerdata',
  'hasElementDesignerdata', 'clearElementDesignerdata', 'elementSlots',
  'takeElementSlots', 'setElementSlots', 'hasElementSlots',
  'clearElementSlots', 'elementButtonGroups', 'takeElementButtonGroups',
  'setElementButtonGroups', 'hasElementButtonGroups',
  'clearElementButtonGroups'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's DomUI that Python can read are
  attributes, 33 in all: 'm_attr_version', 'm_has_attr_version',
  'm_attr_language', 'm_has_attr_language', 'm_attr_displayname',
  'm_has_attr_displayname', 'm_attr_idbasedtr', 'm_has_attr_idbasedtr',
  'm_attr_label', 'm_has_attr_label', 'm_attr_connectslotsbyname',
  'm_has_attr_connectslotsbyname', 'm_attr_stdsetdef',
  'm_has_attr_stdsetdef', 'm_attr_stdSetDef', 'm_has_attr_stdSetDef',
  'm_children', 'm_author', 'm_comment', 'm_exportMacro', 'm_class',
  'm_widget', 'm_layoutDefault', 'm_layoutFunction', 'm_pixmapFunction',
  'm_customWidgets', 'm_tabStops', 'm_includes', 'm_resources',
  'm_connections', 'm_designerdata', 'm_slots', 'm_buttonGroups'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomUI::~DomUI()': the destructor: Python never removes a C++ DomUI.

  What has no ritual
  ------------------

  4 of the 115 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomUI is created at the first use, not by 'DomUI(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomUI.
  """

  #  The enums Qt writes inside DomUI, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """The enum 'DomUI::Child' of Qt, with the 16 names Qt gives in it."""

    Author = Kee[int](1)
    Comment = Kee[int](2)
    ExportMacro = Kee[int](4)
    Class = Kee[int](8)
    Widget = Kee[int](16)
    LayoutDefault = Kee[int](32)
    LayoutFunction = Kee[int](64)
    PixmapFunction = Kee[int](128)
    CustomWidgets = Kee[int](256)
    TabStops = Kee[int](512)
    Includes = Kee[int](1024)
    Resources = Kee[int](2048)
    Connections = Kee[int](4096)
    Designerdata = Kee[int](8192)
    Slots = Kee[int](16384)
    ButtonGroups = Kee[int](32768)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomUI'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomUI, each read and written by rituals of its
  #  own. A member that is a value of a class is read in place: what reading
  #  it gives stands for the member itself, so a change made through it
  #  changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_attr_version = Field()
  m_has_attr_version = Field()
  m_attr_language = Field()
  m_has_attr_language = Field()
  m_attr_displayname = Field()
  m_has_attr_displayname = Field()
  m_attr_idbasedtr = Field()
  m_has_attr_idbasedtr = Field()
  m_attr_label = Field()
  m_has_attr_label = Field()
  m_attr_connectslotsbyname = Field()
  m_has_attr_connectslotsbyname = Field()
  m_attr_stdsetdef = Field()
  m_has_attr_stdsetdef = Field()
  m_attr_stdSetDef = Field()
  m_has_attr_stdSetDef = Field()
  m_children = Field()
  m_author = Field()
  m_comment = Field()
  m_exportMacro = Field()
  m_class = Field()
  m_widget = Field()
  m_layoutDefault = Field()
  m_layoutFunction = Field()
  m_pixmapFunction = Field()
  m_customWidgets = Field()
  m_tabStops = Field()
  m_includes = Field()
  m_resources = Field()
  m_connections = Field()
  m_designerdata = Field()
  m_slots = Field()
  m_buttonGroups = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_version.GET
  def _getM_attr_version(self) -> str:
    """
    Reads Qt's data member 'QString DomUI::m_attr_version'.
    """
    #  reads the data member QString DomUI::m_attr_version
    return self.uglySide.call('ritual_get_5DomUI14m_attr_version')

  @m_has_attr_version.GET
  def _getM_has_attr_version(self) -> bool:
    """
    Reads Qt's data member 'bool DomUI::m_has_attr_version'.
    """
    #  reads the data member bool DomUI::m_has_attr_version
    return self.uglySide.call('ritual_get_5DomUI18m_has_attr_version')

  @m_attr_language.GET
  def _getM_attr_language(self) -> str:
    """
    Reads Qt's data member 'QString DomUI::m_attr_language'.
    """
    #  reads the data member QString DomUI::m_attr_language
    return self.uglySide.call('ritual_get_5DomUI15m_attr_language')

  @m_has_attr_language.GET
  def _getM_has_attr_language(self) -> bool:
    """
    Reads Qt's data member 'bool DomUI::m_has_attr_language'.
    """
    #  reads the data member bool DomUI::m_has_attr_language
    return self.uglySide.call('ritual_get_5DomUI19m_has_attr_language')

  @m_attr_displayname.GET
  def _getM_attr_displayname(self) -> str:
    """
    Reads Qt's data member 'QString DomUI::m_attr_displayname'.
    """
    #  reads the data member QString DomUI::m_attr_displayname
    return self.uglySide.call('ritual_get_5DomUI18m_attr_displayname')

  @m_has_attr_displayname.GET
  def _getM_has_attr_displayname(self) -> bool:
    """
    Reads Qt's data member 'bool DomUI::m_has_attr_displayname'.
    """
    #  reads the data member bool DomUI::m_has_attr_displayname
    return self.uglySide.call('ritual_get_5DomUI22m_has_attr_displayname')

  @m_attr_idbasedtr.GET
  def _getM_attr_idbasedtr(self) -> bool:
    """
    Reads Qt's data member 'bool DomUI::m_attr_idbasedtr'.
    """
    #  reads the data member bool DomUI::m_attr_idbasedtr
    return self.uglySide.call('ritual_get_5DomUI16m_attr_idbasedtr')

  @m_has_attr_idbasedtr.GET
  def _getM_has_attr_idbasedtr(self) -> bool:
    """
    Reads Qt's data member 'bool DomUI::m_has_attr_idbasedtr'.
    """
    #  reads the data member bool DomUI::m_has_attr_idbasedtr
    return self.uglySide.call('ritual_get_5DomUI20m_has_attr_idbasedtr')

  @m_attr_label.GET
  def _getM_attr_label(self) -> str:
    """
    Reads Qt's data member 'QString DomUI::m_attr_label'.
    """
    #  reads the data member QString DomUI::m_attr_label
    return self.uglySide.call('ritual_get_5DomUI12m_attr_label')

  @m_has_attr_label.GET
  def _getM_has_attr_label(self) -> bool:
    """
    Reads Qt's data member 'bool DomUI::m_has_attr_label'.
    """
    #  reads the data member bool DomUI::m_has_attr_label
    return self.uglySide.call('ritual_get_5DomUI16m_has_attr_label')

  @m_attr_connectslotsbyname.GET
  def _getM_attr_connectslotsbyname(self) -> bool:
    """
    Reads Qt's data member 'bool DomUI::m_attr_connectslotsbyname'.
    """
    #  reads the data member bool DomUI::m_attr_connectslotsbyname
    return self.uglySide.call('ritual_get_5DomUI25m_attr_connectslotsbyname')

  @m_has_attr_connectslotsbyname.GET
  def _getM_has_attr_connectslotsbyname(self) -> bool:
    """
    Reads Qt's data member 'bool DomUI::m_has_attr_connectslotsbyname'.
    """
    #  reads the data member bool DomUI::m_has_attr_connectslotsbyname
    return self.uglySide.call(
        'ritual_get_5DomUI29m_has_attr_connectslotsbyname',
    )

  @m_attr_stdsetdef.GET
  def _getM_attr_stdsetdef(self) -> int:
    """
    Reads Qt's data member 'int DomUI::m_attr_stdsetdef'.
    """
    #  reads the data member int DomUI::m_attr_stdsetdef
    return self.uglySide.call('ritual_get_5DomUI16m_attr_stdsetdef')

  @m_has_attr_stdsetdef.GET
  def _getM_has_attr_stdsetdef(self) -> bool:
    """
    Reads Qt's data member 'bool DomUI::m_has_attr_stdsetdef'.
    """
    #  reads the data member bool DomUI::m_has_attr_stdsetdef
    return self.uglySide.call('ritual_get_5DomUI20m_has_attr_stdsetdef')

  @m_attr_stdSetDef.GET
  def _getM_attr_stdSetDef(self) -> int:
    """
    Reads Qt's data member 'int DomUI::m_attr_stdSetDef'.
    """
    #  reads the data member int DomUI::m_attr_stdSetDef
    return self.uglySide.call('ritual_get_5DomUI16m_attr_stdSetDef')

  @m_has_attr_stdSetDef.GET
  def _getM_has_attr_stdSetDef(self) -> bool:
    """
    Reads Qt's data member 'bool DomUI::m_has_attr_stdSetDef'.
    """
    #  reads the data member bool DomUI::m_has_attr_stdSetDef
    return self.uglySide.call('ritual_get_5DomUI20m_has_attr_stdSetDef')

  @m_children.GET
  def _getM_children(self) -> int:
    """
    Reads Qt's data member 'uint DomUI::m_children'.
    """
    #  reads the data member uint DomUI::m_children
    return self.uglySide.call('ritual_get_5DomUI10m_children')

  @m_author.GET
  def _getM_author(self) -> str:
    """
    Reads Qt's data member 'QString DomUI::m_author'.
    """
    #  reads the data member QString DomUI::m_author
    return self.uglySide.call('ritual_get_5DomUI8m_author')

  @m_comment.GET
  def _getM_comment(self) -> str:
    """
    Reads Qt's data member 'QString DomUI::m_comment'.
    """
    #  reads the data member QString DomUI::m_comment
    return self.uglySide.call('ritual_get_5DomUI9m_comment')

  @m_exportMacro.GET
  def _getM_exportMacro(self) -> str:
    """
    Reads Qt's data member 'QString DomUI::m_exportMacro'.
    """
    #  reads the data member QString DomUI::m_exportMacro
    return self.uglySide.call('ritual_get_5DomUI13m_exportMacro')

  @m_class.GET
  def _getM_class(self) -> str:
    """
    Reads Qt's data member 'QString DomUI::m_class'.
    """
    #  reads the data member QString DomUI::m_class
    return self.uglySide.call('ritual_get_5DomUI7m_class')

  @m_widget.GET
  def _getM_widget(self) -> Optional[DomWidget]:
    """
    Reads Qt's data member 'DomWidget * DomUI::m_widget'.
    """
    #  reads the data member DomWidget * DomUI::m_widget
    address = self.uglySide.call('ritual_get_5DomUI8m_widget')
    from . import DomWidget
    return DomWidget._cuteAt(address)

  @m_layoutDefault.GET
  def _getM_layoutDefault(self) -> Optional[DomLayoutDefault]:
    """
    Reads Qt's data member 'DomLayoutDefault * DomUI::m_layoutDefault'.
    """
    #  reads the data member DomLayoutDefault * DomUI::m_layoutDefault
    address = self.uglySide.call('ritual_get_5DomUI15m_layoutDefault')
    from . import DomLayoutDefault
    return DomLayoutDefault._cuteAt(address)

  @m_layoutFunction.GET
  def _getM_layoutFunction(self) -> Optional[DomLayoutFunction]:
    """
    Reads Qt's data member 'DomLayoutFunction * DomUI::m_layoutFunction'.
    """
    #  reads the data member DomLayoutFunction * DomUI::m_layoutFunction
    address = self.uglySide.call('ritual_get_5DomUI16m_layoutFunction')
    from . import DomLayoutFunction
    return DomLayoutFunction._cuteAt(address)

  @m_pixmapFunction.GET
  def _getM_pixmapFunction(self) -> str:
    """
    Reads Qt's data member 'QString DomUI::m_pixmapFunction'.
    """
    #  reads the data member QString DomUI::m_pixmapFunction
    return self.uglySide.call('ritual_get_5DomUI16m_pixmapFunction')

  @m_customWidgets.GET
  def _getM_customWidgets(self) -> Optional[DomCustomWidgets]:
    """
    Reads Qt's data member 'DomCustomWidgets * DomUI::m_customWidgets'.
    """
    #  reads the data member DomCustomWidgets * DomUI::m_customWidgets
    address = self.uglySide.call('ritual_get_5DomUI15m_customWidgets')
    from . import DomCustomWidgets
    return DomCustomWidgets._cuteAt(address)

  @m_tabStops.GET
  def _getM_tabStops(self) -> Optional[DomTabStops]:
    """
    Reads Qt's data member 'DomTabStops * DomUI::m_tabStops'.
    """
    #  reads the data member DomTabStops * DomUI::m_tabStops
    address = self.uglySide.call('ritual_get_5DomUI10m_tabStops')
    from . import DomTabStops
    return DomTabStops._cuteAt(address)

  @m_includes.GET
  def _getM_includes(self) -> Optional[DomIncludes]:
    """
    Reads Qt's data member 'DomIncludes * DomUI::m_includes'.
    """
    #  reads the data member DomIncludes * DomUI::m_includes
    address = self.uglySide.call('ritual_get_5DomUI10m_includes')
    from . import DomIncludes
    return DomIncludes._cuteAt(address)

  @m_resources.GET
  def _getM_resources(self) -> Optional[DomResources]:
    """
    Reads Qt's data member 'DomResources * DomUI::m_resources'.
    """
    #  reads the data member DomResources * DomUI::m_resources
    address = self.uglySide.call('ritual_get_5DomUI11m_resources')
    from . import DomResources
    return DomResources._cuteAt(address)

  @m_connections.GET
  def _getM_connections(self) -> Optional[DomConnections]:
    """
    Reads Qt's data member 'DomConnections * DomUI::m_connections'.
    """
    #  reads the data member DomConnections * DomUI::m_connections
    address = self.uglySide.call('ritual_get_5DomUI13m_connections')
    from . import DomConnections
    return DomConnections._cuteAt(address)

  @m_designerdata.GET
  def _getM_designerdata(self) -> Optional[DomDesignerData]:
    """
    Reads Qt's data member 'DomDesignerData * DomUI::m_designerdata'.
    """
    #  reads the data member DomDesignerData * DomUI::m_designerdata
    address = self.uglySide.call('ritual_get_5DomUI14m_designerdata')
    from . import DomDesignerData
    return DomDesignerData._cuteAt(address)

  @m_slots.GET
  def _getM_slots(self) -> Optional[DomSlots]:
    """
    Reads Qt's data member 'DomSlots * DomUI::m_slots'.
    """
    #  reads the data member DomSlots * DomUI::m_slots
    address = self.uglySide.call('ritual_get_5DomUI7m_slots')
    from . import DomSlots
    return DomSlots._cuteAt(address)

  @m_buttonGroups.GET
  def _getM_buttonGroups(self) -> Optional[DomButtonGroups]:
    """
    Reads Qt's data member 'DomButtonGroups * DomUI::m_buttonGroups'.
    """
    #  reads the data member DomButtonGroups * DomUI::m_buttonGroups
    address = self.uglySide.call('ritual_get_5DomUI14m_buttonGroups')
    from . import DomButtonGroups
    return DomButtonGroups._cuteAt(address)

  def hasAttributeVersion(self) -> bool:
    """
    Calls Qt's 'bool DomUI::hasAttributeVersion() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#hasAttributeVersion
    """
    #  bool DomUI::hasAttributeVersion() const
    return self.uglySide.call('ritual_ZNK5DomUI19hasAttributeVersionEv')

  def attributeVersion(self) -> str:
    """
    Calls Qt's 'QString DomUI::attributeVersion() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#attributeVersion

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomUI::attributeVersion() const
    return self.uglySide.call('ritual_ZNK5DomUI16attributeVersionEv')

  def hasAttributeLanguage(self) -> bool:
    """
    Calls Qt's 'bool DomUI::hasAttributeLanguage() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#hasAttributeLanguage
    """
    #  bool DomUI::hasAttributeLanguage() const
    return self.uglySide.call('ritual_ZNK5DomUI20hasAttributeLanguageEv')

  def attributeLanguage(self) -> str:
    """
    Calls Qt's 'QString DomUI::attributeLanguage() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#attributeLanguage

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomUI::attributeLanguage() const
    return self.uglySide.call('ritual_ZNK5DomUI17attributeLanguageEv')

  def hasAttributeDisplayname(self) -> bool:
    """
    Calls Qt's 'bool DomUI::hasAttributeDisplayname() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#hasAttributeDisplayname
    """
    #  bool DomUI::hasAttributeDisplayname() const
    return self.uglySide.call('ritual_ZNK5DomUI23hasAttributeDisplaynameEv')

  def attributeDisplayname(self) -> str:
    """
    Calls Qt's 'QString DomUI::attributeDisplayname() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#attributeDisplayname

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomUI::attributeDisplayname() const
    return self.uglySide.call('ritual_ZNK5DomUI20attributeDisplaynameEv')

  def hasAttributeIdbasedtr(self) -> bool:
    """
    Calls Qt's 'bool DomUI::hasAttributeIdbasedtr() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#hasAttributeIdbasedtr
    """
    #  bool DomUI::hasAttributeIdbasedtr() const
    return self.uglySide.call('ritual_ZNK5DomUI21hasAttributeIdbasedtrEv')

  def attributeIdbasedtr(self) -> bool:
    """
    Calls Qt's 'bool DomUI::attributeIdbasedtr() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#attributeIdbasedtr
    """
    #  bool DomUI::attributeIdbasedtr() const
    return self.uglySide.call('ritual_ZNK5DomUI18attributeIdbasedtrEv')

  def hasAttributeLabel(self) -> bool:
    """
    Calls Qt's 'bool DomUI::hasAttributeLabel() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#hasAttributeLabel
    """
    #  bool DomUI::hasAttributeLabel() const
    return self.uglySide.call('ritual_ZNK5DomUI17hasAttributeLabelEv')

  def attributeLabel(self) -> str:
    """
    Calls Qt's 'QString DomUI::attributeLabel() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#attributeLabel

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomUI::attributeLabel() const
    return self.uglySide.call('ritual_ZNK5DomUI14attributeLabelEv')

  def hasAttributeConnectslotsbyname(self) -> bool:
    """
    Calls Qt's 'bool DomUI::hasAttributeConnectslotsbyname() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domui.html#hasAttributeConnectslotsbyname
    """
    #  bool DomUI::hasAttributeConnectslotsbyname() const
    return self.uglySide.call(
        'ritual_ZNK5DomUI30hasAttributeConnectslotsbynameEv',
    )

  def attributeConnectslotsbyname(self) -> bool:
    """
    Calls Qt's 'bool DomUI::attributeConnectslotsbyname() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domui.html#attributeConnectslotsbyname
    """
    #  bool DomUI::attributeConnectslotsbyname() const
    return self.uglySide.call(
        'ritual_ZNK5DomUI27attributeConnectslotsbynameEv',
    )

  def hasAttributeStdsetdef(self) -> bool:
    """
    Calls Qt's 'bool DomUI::hasAttributeStdsetdef() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#hasAttributeStdsetdef
    """
    #  bool DomUI::hasAttributeStdsetdef() const
    return self.uglySide.call('ritual_ZNK5DomUI21hasAttributeStdsetdefEv')

  def attributeStdsetdef(self) -> int:
    """
    Calls Qt's 'int DomUI::attributeStdsetdef() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#attributeStdsetdef
    """
    #  int DomUI::attributeStdsetdef() const
    return self.uglySide.call('ritual_ZNK5DomUI18attributeStdsetdefEv')

  def hasAttributeStdSetDef(self) -> bool:
    """
    Calls Qt's 'bool DomUI::hasAttributeStdSetDef() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#hasAttributeStdSetDef
    """
    #  bool DomUI::hasAttributeStdSetDef() const
    return self.uglySide.call('ritual_ZNK5DomUI21hasAttributeStdSetDefEv')

  def attributeStdSetDef(self) -> int:
    """
    Calls Qt's 'int DomUI::attributeStdSetDef() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#attributeStdSetDef
    """
    #  int DomUI::attributeStdSetDef() const
    return self.uglySide.call('ritual_ZNK5DomUI18attributeStdSetDefEv')

  def elementAuthor(self) -> str:
    """
    Calls Qt's 'QString DomUI::elementAuthor() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#elementAuthor

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomUI::elementAuthor() const
    return self.uglySide.call('ritual_ZNK5DomUI13elementAuthorEv')

  def hasElementAuthor(self) -> bool:
    """
    Calls Qt's 'bool DomUI::hasElementAuthor() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#hasElementAuthor
    """
    #  bool DomUI::hasElementAuthor() const
    return self.uglySide.call('ritual_ZNK5DomUI16hasElementAuthorEv')

  def elementComment(self) -> str:
    """
    Calls Qt's 'QString DomUI::elementComment() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#elementComment

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomUI::elementComment() const
    return self.uglySide.call('ritual_ZNK5DomUI14elementCommentEv')

  def hasElementComment(self) -> bool:
    """
    Calls Qt's 'bool DomUI::hasElementComment() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#hasElementComment
    """
    #  bool DomUI::hasElementComment() const
    return self.uglySide.call('ritual_ZNK5DomUI17hasElementCommentEv')

  def elementExportMacro(self) -> str:
    """
    Calls Qt's 'QString DomUI::elementExportMacro() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#elementExportMacro

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomUI::elementExportMacro() const
    return self.uglySide.call('ritual_ZNK5DomUI18elementExportMacroEv')

  def hasElementExportMacro(self) -> bool:
    """
    Calls Qt's 'bool DomUI::hasElementExportMacro() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#hasElementExportMacro
    """
    #  bool DomUI::hasElementExportMacro() const
    return self.uglySide.call('ritual_ZNK5DomUI21hasElementExportMacroEv')

  def elementClass(self) -> str:
    """
    Calls Qt's 'QString DomUI::elementClass() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#elementClass

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomUI::elementClass() const
    return self.uglySide.call('ritual_ZNK5DomUI12elementClassEv')

  def hasElementClass(self) -> bool:
    """
    Calls Qt's 'bool DomUI::hasElementClass() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#hasElementClass
    """
    #  bool DomUI::hasElementClass() const
    return self.uglySide.call('ritual_ZNK5DomUI15hasElementClassEv')

  def elementWidget(self) -> Optional[DomWidget]:
    """
    Calls Qt's 'DomWidget *DomUI::elementWidget() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#elementWidget

    Returns
    -------

    Optional[DomWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomWidget *DomUI::elementWidget() const
    address = self.uglySide.call('ritual_ZNK5DomUI13elementWidgetEv')
    from . import DomWidget
    return DomWidget._cuteAt(address)

  def hasElementWidget(self) -> bool:
    """
    Calls Qt's 'bool DomUI::hasElementWidget() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#hasElementWidget
    """
    #  bool DomUI::hasElementWidget() const
    return self.uglySide.call('ritual_ZNK5DomUI16hasElementWidgetEv')

  def elementLayoutDefault(self) -> Optional[DomLayoutDefault]:
    """
    Calls Qt's 'DomLayoutDefault *DomUI::elementLayoutDefault() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#elementLayoutDefault

    Returns
    -------

    Optional[DomLayoutDefault]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomLayoutDefault *DomUI::elementLayoutDefault() const
    address = self.uglySide.call('ritual_ZNK5DomUI20elementLayoutDefaultEv')
    from . import DomLayoutDefault
    return DomLayoutDefault._cuteAt(address)

  def hasElementLayoutDefault(self) -> bool:
    """
    Calls Qt's 'bool DomUI::hasElementLayoutDefault() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#hasElementLayoutDefault
    """
    #  bool DomUI::hasElementLayoutDefault() const
    return self.uglySide.call('ritual_ZNK5DomUI23hasElementLayoutDefaultEv')

  def elementLayoutFunction(self) -> Optional[DomLayoutFunction]:
    """
    Calls Qt's 'DomLayoutFunction *DomUI::elementLayoutFunction() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#elementLayoutFunction

    Returns
    -------

    Optional[DomLayoutFunction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomLayoutFunction *DomUI::elementLayoutFunction() const
    address = self.uglySide.call('ritual_ZNK5DomUI21elementLayoutFunctionEv')
    from . import DomLayoutFunction
    return DomLayoutFunction._cuteAt(address)

  def hasElementLayoutFunction(self) -> bool:
    """
    Calls Qt's 'bool DomUI::hasElementLayoutFunction() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domui.html#hasElementLayoutFunction
    """
    #  bool DomUI::hasElementLayoutFunction() const
    return self.uglySide.call('ritual_ZNK5DomUI24hasElementLayoutFunctionEv')

  def elementPixmapFunction(self) -> str:
    """
    Calls Qt's 'QString DomUI::elementPixmapFunction() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#elementPixmapFunction

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomUI::elementPixmapFunction() const
    return self.uglySide.call('ritual_ZNK5DomUI21elementPixmapFunctionEv')

  def hasElementPixmapFunction(self) -> bool:
    """
    Calls Qt's 'bool DomUI::hasElementPixmapFunction() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domui.html#hasElementPixmapFunction
    """
    #  bool DomUI::hasElementPixmapFunction() const
    return self.uglySide.call('ritual_ZNK5DomUI24hasElementPixmapFunctionEv')

  def elementCustomWidgets(self) -> Optional[DomCustomWidgets]:
    """
    Calls Qt's 'DomCustomWidgets *DomUI::elementCustomWidgets() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#elementCustomWidgets

    Returns
    -------

    Optional[DomCustomWidgets]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomCustomWidgets *DomUI::elementCustomWidgets() const
    address = self.uglySide.call('ritual_ZNK5DomUI20elementCustomWidgetsEv')
    from . import DomCustomWidgets
    return DomCustomWidgets._cuteAt(address)

  def hasElementCustomWidgets(self) -> bool:
    """
    Calls Qt's 'bool DomUI::hasElementCustomWidgets() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#hasElementCustomWidgets
    """
    #  bool DomUI::hasElementCustomWidgets() const
    return self.uglySide.call('ritual_ZNK5DomUI23hasElementCustomWidgetsEv')

  def elementTabStops(self) -> Optional[DomTabStops]:
    """
    Calls Qt's 'DomTabStops *DomUI::elementTabStops() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#elementTabStops

    Returns
    -------

    Optional[DomTabStops]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomTabStops *DomUI::elementTabStops() const
    address = self.uglySide.call('ritual_ZNK5DomUI15elementTabStopsEv')
    from . import DomTabStops
    return DomTabStops._cuteAt(address)

  def hasElementTabStops(self) -> bool:
    """
    Calls Qt's 'bool DomUI::hasElementTabStops() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#hasElementTabStops
    """
    #  bool DomUI::hasElementTabStops() const
    return self.uglySide.call('ritual_ZNK5DomUI18hasElementTabStopsEv')

  def elementIncludes(self) -> Optional[DomIncludes]:
    """
    Calls Qt's 'DomIncludes *DomUI::elementIncludes() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#elementIncludes

    Returns
    -------

    Optional[DomIncludes]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomIncludes *DomUI::elementIncludes() const
    address = self.uglySide.call('ritual_ZNK5DomUI15elementIncludesEv')
    from . import DomIncludes
    return DomIncludes._cuteAt(address)

  def hasElementIncludes(self) -> bool:
    """
    Calls Qt's 'bool DomUI::hasElementIncludes() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#hasElementIncludes
    """
    #  bool DomUI::hasElementIncludes() const
    return self.uglySide.call('ritual_ZNK5DomUI18hasElementIncludesEv')

  def elementResources(self) -> Optional[DomResources]:
    """
    Calls Qt's 'DomResources *DomUI::elementResources() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#elementResources

    Returns
    -------

    Optional[DomResources]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomResources *DomUI::elementResources() const
    address = self.uglySide.call('ritual_ZNK5DomUI16elementResourcesEv')
    from . import DomResources
    return DomResources._cuteAt(address)

  def hasElementResources(self) -> bool:
    """
    Calls Qt's 'bool DomUI::hasElementResources() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#hasElementResources
    """
    #  bool DomUI::hasElementResources() const
    return self.uglySide.call('ritual_ZNK5DomUI19hasElementResourcesEv')

  def elementConnections(self) -> Optional[DomConnections]:
    """
    Calls Qt's 'DomConnections *DomUI::elementConnections() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#elementConnections

    Returns
    -------

    Optional[DomConnections]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomConnections *DomUI::elementConnections() const
    address = self.uglySide.call('ritual_ZNK5DomUI18elementConnectionsEv')
    from . import DomConnections
    return DomConnections._cuteAt(address)

  def hasElementConnections(self) -> bool:
    """
    Calls Qt's 'bool DomUI::hasElementConnections() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#hasElementConnections
    """
    #  bool DomUI::hasElementConnections() const
    return self.uglySide.call('ritual_ZNK5DomUI21hasElementConnectionsEv')

  def elementDesignerdata(self) -> Optional[DomDesignerData]:
    """
    Calls Qt's 'DomDesignerData *DomUI::elementDesignerdata() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#elementDesignerdata

    Returns
    -------

    Optional[DomDesignerData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomDesignerData *DomUI::elementDesignerdata() const
    address = self.uglySide.call('ritual_ZNK5DomUI19elementDesignerdataEv')
    from . import DomDesignerData
    return DomDesignerData._cuteAt(address)

  def hasElementDesignerdata(self) -> bool:
    """
    Calls Qt's 'bool DomUI::hasElementDesignerdata() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#hasElementDesignerdata
    """
    #  bool DomUI::hasElementDesignerdata() const
    return self.uglySide.call('ritual_ZNK5DomUI22hasElementDesignerdataEv')

  def elementSlots(self) -> Optional[DomSlots]:
    """
    Calls Qt's 'DomSlots *DomUI::elementSlots() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#elementSlots

    Returns
    -------

    Optional[DomSlots]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomSlots *DomUI::elementSlots() const
    address = self.uglySide.call('ritual_ZNK5DomUI12elementSlotsEv')
    from . import DomSlots
    return DomSlots._cuteAt(address)

  def hasElementSlots(self) -> bool:
    """
    Calls Qt's 'bool DomUI::hasElementSlots() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#hasElementSlots
    """
    #  bool DomUI::hasElementSlots() const
    return self.uglySide.call('ritual_ZNK5DomUI15hasElementSlotsEv')

  def elementButtonGroups(self) -> Optional[DomButtonGroups]:
    """
    Calls Qt's 'DomButtonGroups *DomUI::elementButtonGroups() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#elementButtonGroups

    Returns
    -------

    Optional[DomButtonGroups]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomButtonGroups *DomUI::elementButtonGroups() const
    address = self.uglySide.call('ritual_ZNK5DomUI19elementButtonGroupsEv')
    from . import DomButtonGroups
    return DomButtonGroups._cuteAt(address)

  def hasElementButtonGroups(self) -> bool:
    """
    Calls Qt's 'bool DomUI::hasElementButtonGroups() const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#hasElementButtonGroups
    """
    #  bool DomUI::hasElementButtonGroups() const
    return self.uglySide.call('ritual_ZNK5DomUI22hasElementButtonGroupsEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_version.SET
  def _setM_attr_version(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomUI::m_attr_version'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_version', value, str)
    #  writes the data member QString DomUI::m_attr_version
    self.uglySide.call('ritual_set_5DomUI14m_attr_version', value)

  @m_has_attr_version.SET
  def _setM_has_attr_version(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomUI::m_has_attr_version'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_version', value, bool)
    #  writes the data member bool DomUI::m_has_attr_version
    self.uglySide.call('ritual_set_5DomUI18m_has_attr_version', value)

  @m_attr_language.SET
  def _setM_attr_language(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomUI::m_attr_language'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_language', value, str)
    #  writes the data member QString DomUI::m_attr_language
    self.uglySide.call('ritual_set_5DomUI15m_attr_language', value)

  @m_has_attr_language.SET
  def _setM_has_attr_language(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomUI::m_has_attr_language'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_language', value, bool)
    #  writes the data member bool DomUI::m_has_attr_language
    self.uglySide.call('ritual_set_5DomUI19m_has_attr_language', value)

  @m_attr_displayname.SET
  def _setM_attr_displayname(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomUI::m_attr_displayname'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_displayname', value, str)
    #  writes the data member QString DomUI::m_attr_displayname
    self.uglySide.call('ritual_set_5DomUI18m_attr_displayname', value)

  @m_has_attr_displayname.SET
  def _setM_has_attr_displayname(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomUI::m_has_attr_displayname'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_displayname', value, bool)
    #  writes the data member bool DomUI::m_has_attr_displayname
    self.uglySide.call('ritual_set_5DomUI22m_has_attr_displayname', value)

  @m_attr_idbasedtr.SET
  def _setM_attr_idbasedtr(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomUI::m_attr_idbasedtr'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_attr_idbasedtr', value, bool)
    #  writes the data member bool DomUI::m_attr_idbasedtr
    self.uglySide.call('ritual_set_5DomUI16m_attr_idbasedtr', value)

  @m_has_attr_idbasedtr.SET
  def _setM_has_attr_idbasedtr(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomUI::m_has_attr_idbasedtr'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_idbasedtr', value, bool)
    #  writes the data member bool DomUI::m_has_attr_idbasedtr
    self.uglySide.call('ritual_set_5DomUI20m_has_attr_idbasedtr', value)

  @m_attr_label.SET
  def _setM_attr_label(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomUI::m_attr_label'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_label', value, str)
    #  writes the data member QString DomUI::m_attr_label
    self.uglySide.call('ritual_set_5DomUI12m_attr_label', value)

  @m_has_attr_label.SET
  def _setM_has_attr_label(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomUI::m_has_attr_label'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_label', value, bool)
    #  writes the data member bool DomUI::m_has_attr_label
    self.uglySide.call('ritual_set_5DomUI16m_has_attr_label', value)

  @m_attr_connectslotsbyname.SET
  def _setM_attr_connectslotsbyname(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomUI::m_attr_connectslotsbyname'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_attr_connectslotsbyname', value, bool)
    #  writes the data member bool DomUI::m_attr_connectslotsbyname
    self.uglySide.call('ritual_set_5DomUI25m_attr_connectslotsbyname', value)

  @m_has_attr_connectslotsbyname.SET
  def _setM_has_attr_connectslotsbyname(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomUI::m_has_attr_connectslotsbyname'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_connectslotsbyname', value, bool)
    #  writes the data member bool DomUI::m_has_attr_connectslotsbyname
    self.uglySide.call(
        'ritual_set_5DomUI29m_has_attr_connectslotsbyname', value,
    )

  @m_attr_stdsetdef.SET
  def _setM_attr_stdsetdef(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomUI::m_attr_stdsetdef'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_attr_stdsetdef', value, int)
    #  writes the data member int DomUI::m_attr_stdsetdef
    self.uglySide.call('ritual_set_5DomUI16m_attr_stdsetdef', value)

  @m_has_attr_stdsetdef.SET
  def _setM_has_attr_stdsetdef(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomUI::m_has_attr_stdsetdef'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_stdsetdef', value, bool)
    #  writes the data member bool DomUI::m_has_attr_stdsetdef
    self.uglySide.call('ritual_set_5DomUI20m_has_attr_stdsetdef', value)

  @m_attr_stdSetDef.SET
  def _setM_attr_stdSetDef(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomUI::m_attr_stdSetDef'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_attr_stdSetDef', value, int)
    #  writes the data member int DomUI::m_attr_stdSetDef
    self.uglySide.call('ritual_set_5DomUI16m_attr_stdSetDef', value)

  @m_has_attr_stdSetDef.SET
  def _setM_has_attr_stdSetDef(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomUI::m_has_attr_stdSetDef'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_stdSetDef', value, bool)
    #  writes the data member bool DomUI::m_has_attr_stdSetDef
    self.uglySide.call('ritual_set_5DomUI20m_has_attr_stdSetDef', value)

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomUI::m_children'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomUI::m_children
    self.uglySide.call('ritual_set_5DomUI10m_children', value)

  @m_author.SET
  def _setM_author(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomUI::m_author'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_author', value, str)
    #  writes the data member QString DomUI::m_author
    self.uglySide.call('ritual_set_5DomUI8m_author', value)

  @m_comment.SET
  def _setM_comment(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomUI::m_comment'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_comment', value, str)
    #  writes the data member QString DomUI::m_comment
    self.uglySide.call('ritual_set_5DomUI9m_comment', value)

  @m_exportMacro.SET
  def _setM_exportMacro(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomUI::m_exportMacro'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_exportMacro', value, str)
    #  writes the data member QString DomUI::m_exportMacro
    self.uglySide.call('ritual_set_5DomUI13m_exportMacro', value)

  @m_class.SET
  def _setM_class(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomUI::m_class'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_class', value, str)
    #  writes the data member QString DomUI::m_class
    self.uglySide.call('ritual_set_5DomUI7m_class', value)

  @m_widget.SET
  def _setM_widget(self, value: DomWidget) -> None:
    """
    Writes Qt's data member 'DomWidget * DomUI::m_widget'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import DomWidget
    if not isinstance(value, (DomWidget, NoneType)):
      raise TypeException('m_widget', value, DomWidget, NoneType)
    #  writes the data member DomWidget * DomUI::m_widget
    self.uglySide.call('ritual_set_5DomUI8m_widget', self._addressOf(value))

  @m_layoutDefault.SET
  def _setM_layoutDefault(self, value: DomLayoutDefault) -> None:
    """
    Writes Qt's data member 'DomLayoutDefault * DomUI::m_layoutDefault'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import DomLayoutDefault
    if not isinstance(value, (DomLayoutDefault, NoneType)):
      raise TypeException(
          'm_layoutDefault', value, DomLayoutDefault, NoneType)
    #  writes the data member DomLayoutDefault * DomUI::m_layoutDefault
    self.uglySide.call(
        'ritual_set_5DomUI15m_layoutDefault', self._addressOf(value),
    )

  @m_layoutFunction.SET
  def _setM_layoutFunction(self, value: DomLayoutFunction) -> None:
    """
    Writes Qt's data member 'DomLayoutFunction * DomUI::m_layoutFunction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import DomLayoutFunction
    if not isinstance(value, (DomLayoutFunction, NoneType)):
      raise TypeException(
          'm_layoutFunction', value, DomLayoutFunction, NoneType)
    #  writes the data member DomLayoutFunction * DomUI::m_layoutFunction
    self.uglySide.call(
        'ritual_set_5DomUI16m_layoutFunction', self._addressOf(value),
    )

  @m_pixmapFunction.SET
  def _setM_pixmapFunction(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomUI::m_pixmapFunction'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_pixmapFunction', value, str)
    #  writes the data member QString DomUI::m_pixmapFunction
    self.uglySide.call('ritual_set_5DomUI16m_pixmapFunction', value)

  @m_customWidgets.SET
  def _setM_customWidgets(self, value: DomCustomWidgets) -> None:
    """
    Writes Qt's data member 'DomCustomWidgets * DomUI::m_customWidgets'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import DomCustomWidgets
    if not isinstance(value, (DomCustomWidgets, NoneType)):
      raise TypeException(
          'm_customWidgets', value, DomCustomWidgets, NoneType)
    #  writes the data member DomCustomWidgets * DomUI::m_customWidgets
    self.uglySide.call(
        'ritual_set_5DomUI15m_customWidgets', self._addressOf(value),
    )

  @m_tabStops.SET
  def _setM_tabStops(self, value: DomTabStops) -> None:
    """
    Writes Qt's data member 'DomTabStops * DomUI::m_tabStops'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import DomTabStops
    if not isinstance(value, (DomTabStops, NoneType)):
      raise TypeException('m_tabStops', value, DomTabStops, NoneType)
    #  writes the data member DomTabStops * DomUI::m_tabStops
    self.uglySide.call(
        'ritual_set_5DomUI10m_tabStops', self._addressOf(value),
    )

  @m_includes.SET
  def _setM_includes(self, value: DomIncludes) -> None:
    """
    Writes Qt's data member 'DomIncludes * DomUI::m_includes'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import DomIncludes
    if not isinstance(value, (DomIncludes, NoneType)):
      raise TypeException('m_includes', value, DomIncludes, NoneType)
    #  writes the data member DomIncludes * DomUI::m_includes
    self.uglySide.call(
        'ritual_set_5DomUI10m_includes', self._addressOf(value),
    )

  @m_resources.SET
  def _setM_resources(self, value: DomResources) -> None:
    """
    Writes Qt's data member 'DomResources * DomUI::m_resources'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import DomResources
    if not isinstance(value, (DomResources, NoneType)):
      raise TypeException('m_resources', value, DomResources, NoneType)
    #  writes the data member DomResources * DomUI::m_resources
    self.uglySide.call(
        'ritual_set_5DomUI11m_resources', self._addressOf(value),
    )

  @m_connections.SET
  def _setM_connections(self, value: DomConnections) -> None:
    """
    Writes Qt's data member 'DomConnections * DomUI::m_connections'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import DomConnections
    if not isinstance(value, (DomConnections, NoneType)):
      raise TypeException('m_connections', value, DomConnections, NoneType)
    #  writes the data member DomConnections * DomUI::m_connections
    self.uglySide.call(
        'ritual_set_5DomUI13m_connections', self._addressOf(value),
    )

  @m_designerdata.SET
  def _setM_designerdata(self, value: DomDesignerData) -> None:
    """
    Writes Qt's data member 'DomDesignerData * DomUI::m_designerdata'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import DomDesignerData
    if not isinstance(value, (DomDesignerData, NoneType)):
      raise TypeException('m_designerdata', value, DomDesignerData, NoneType)
    #  writes the data member DomDesignerData * DomUI::m_designerdata
    self.uglySide.call(
        'ritual_set_5DomUI14m_designerdata', self._addressOf(value),
    )

  @m_slots.SET
  def _setM_slots(self, value: DomSlots) -> None:
    """
    Writes Qt's data member 'DomSlots * DomUI::m_slots'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import DomSlots
    if not isinstance(value, (DomSlots, NoneType)):
      raise TypeException('m_slots', value, DomSlots, NoneType)
    #  writes the data member DomSlots * DomUI::m_slots
    self.uglySide.call('ritual_set_5DomUI7m_slots', self._addressOf(value))

  @m_buttonGroups.SET
  def _setM_buttonGroups(self, value: DomButtonGroups) -> None:
    """
    Writes Qt's data member 'DomButtonGroups * DomUI::m_buttonGroups'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import DomButtonGroups
    if not isinstance(value, (DomButtonGroups, NoneType)):
      raise TypeException('m_buttonGroups', value, DomButtonGroups, NoneType)
    #  writes the data member DomButtonGroups * DomUI::m_buttonGroups
    self.uglySide.call(
        'ritual_set_5DomUI14m_buttonGroups', self._addressOf(value),
    )

  @overload(str)
  def setAttributeVersion(self, a: str) -> None:
    """
    Calls Qt's 'void DomUI::setAttributeVersion(const QString &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#setAttributeVersion

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomUI::setAttributeVersion(const QString &a)
    self.uglySide.call('ritual_ZN5DomUI19setAttributeVersionERK7QString', a)

  @overload(str)
  def setAttributeLanguage(self, a: str) -> None:
    """
    Calls Qt's 'void DomUI::setAttributeLanguage(const QString &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#setAttributeLanguage

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomUI::setAttributeLanguage(const QString &a)
    self.uglySide.call('ritual_ZN5DomUI20setAttributeLanguageERK7QString', a)

  @overload(str)
  def setAttributeDisplayname(self, a: str) -> None:
    """
    Calls Qt's 'void DomUI::setAttributeDisplayname(const QString &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#setAttributeDisplayname

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomUI::setAttributeDisplayname(const QString &a)
    self.uglySide.call(
        'ritual_ZN5DomUI23setAttributeDisplaynameERK7QString', a,
    )

  @overload(bool)
  def setAttributeIdbasedtr(self, a: bool) -> None:
    """
    Calls Qt's 'void DomUI::setAttributeIdbasedtr(bool a)'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#setAttributeIdbasedtr

    Parameters
    ----------

    a : bool
      Passed on as it is.
    """
    #  void DomUI::setAttributeIdbasedtr(bool a)
    self.uglySide.call('ritual_ZN5DomUI21setAttributeIdbasedtrEb', a)

  @overload(str)
  def setAttributeLabel(self, a: str) -> None:
    """
    Calls Qt's 'void DomUI::setAttributeLabel(const QString &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#setAttributeLabel

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomUI::setAttributeLabel(const QString &a)
    self.uglySide.call('ritual_ZN5DomUI17setAttributeLabelERK7QString', a)

  @overload(bool)
  def setAttributeConnectslotsbyname(self, a: bool) -> None:
    """
    Calls Qt's 'void DomUI::setAttributeConnectslotsbyname(bool a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domui.html#setAttributeConnectslotsbyname

    Parameters
    ----------

    a : bool
      Passed on as it is.
    """
    #  void DomUI::setAttributeConnectslotsbyname(bool a)
    self.uglySide.call(
        'ritual_ZN5DomUI30setAttributeConnectslotsbynameEb', a,
    )

  @overload(int)
  def setAttributeStdsetdef(self, a: int) -> None:
    """
    Calls Qt's 'void DomUI::setAttributeStdsetdef(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#setAttributeStdsetdef

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomUI::setAttributeStdsetdef(int a)
    self.uglySide.call('ritual_ZN5DomUI21setAttributeStdsetdefEi', a)

  @overload(int)
  def setAttributeStdSetDef(self, a: int) -> None:
    """
    Calls Qt's 'void DomUI::setAttributeStdSetDef(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#setAttributeStdSetDef

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomUI::setAttributeStdSetDef(int a)
    self.uglySide.call('ritual_ZN5DomUI21setAttributeStdSetDefEi', a)

  @overload(str)
  def setElementAuthor(self, a: str) -> None:
    """
    Calls Qt's 'void DomUI::setElementAuthor(const QString &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#setElementAuthor

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomUI::setElementAuthor(const QString &a)
    self.uglySide.call('ritual_ZN5DomUI16setElementAuthorERK7QString', a)

  @overload(str)
  def setElementComment(self, a: str) -> None:
    """
    Calls Qt's 'void DomUI::setElementComment(const QString &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#setElementComment

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomUI::setElementComment(const QString &a)
    self.uglySide.call('ritual_ZN5DomUI17setElementCommentERK7QString', a)

  @overload(str)
  def setElementExportMacro(self, a: str) -> None:
    """
    Calls Qt's 'void DomUI::setElementExportMacro(const QString &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#setElementExportMacro

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomUI::setElementExportMacro(const QString &a)
    self.uglySide.call(
        'ritual_ZN5DomUI21setElementExportMacroERK7QString', a,
    )

  @overload(str)
  def setElementClass(self, a: str) -> None:
    """
    Calls Qt's 'void DomUI::setElementClass(const QString &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#setElementClass

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomUI::setElementClass(const QString &a)
    self.uglySide.call('ritual_ZN5DomUI15setElementClassERK7QString', a)

  @overload(DomWidget)
  @overload(NoneType)
  def setElementWidget(self, a: Optional[DomWidget]) -> None:
    """
    Calls Qt's 'void DomUI::setElementWidget(DomWidget *a)'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#setElementWidget

    Parameters
    ----------

    a : Optional[DomWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomUI::setElementWidget(DomWidget *a)
    self.uglySide.call(
        'ritual_ZN5DomUI16setElementWidgetEP9DomWidget', self._addressOf(a),
    )

  @overload(DomLayoutDefault)
  @overload(NoneType)
  def setElementLayoutDefault(self, a: Optional[DomLayoutDefault]) -> None:
    """
    Calls Qt's 'void DomUI::setElementLayoutDefault(DomLayoutDefault *a)'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#setElementLayoutDefault

    Parameters
    ----------

    a : Optional[DomLayoutDefault]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomUI::setElementLayoutDefault(DomLayoutDefault *a)
    self.uglySide.call(
        'ritual_ZN5DomUI23setElementLayoutDefaultEP16DomLayoutDefault',
        self._addressOf(a),
    )

  @overload(DomLayoutFunction)
  @overload(NoneType)
  def setElementLayoutFunction(self, a: Optional[DomLayoutFunction]) -> None:
    """
    Calls Qt's 'void DomUI::setElementLayoutFunction(DomLayoutFunction *a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domui.html#setElementLayoutFunction

    Parameters
    ----------

    a : Optional[DomLayoutFunction]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomUI::setElementLayoutFunction(DomLayoutFunction *a)
    self.uglySide.call(
        'ritual_ZN5DomUI24setElementLayoutFunctionEP17DomLayoutFunction',
        self._addressOf(a),
    )

  @overload(str)
  def setElementPixmapFunction(self, a: str) -> None:
    """
    Calls Qt's 'void DomUI::setElementPixmapFunction(const QString &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domui.html#setElementPixmapFunction

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomUI::setElementPixmapFunction(const QString &a)
    self.uglySide.call(
        'ritual_ZN5DomUI24setElementPixmapFunctionERK7QString', a,
    )

  @overload(DomCustomWidgets)
  @overload(NoneType)
  def setElementCustomWidgets(self, a: Optional[DomCustomWidgets]) -> None:
    """
    Calls Qt's 'void DomUI::setElementCustomWidgets(DomCustomWidgets *a)'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#setElementCustomWidgets

    Parameters
    ----------

    a : Optional[DomCustomWidgets]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomUI::setElementCustomWidgets(DomCustomWidgets *a)
    self.uglySide.call(
        'ritual_ZN5DomUI23setElementCustomWidgetsEP16DomCustomWidgets',
        self._addressOf(a),
    )

  @overload(DomTabStops)
  @overload(NoneType)
  def setElementTabStops(self, a: Optional[DomTabStops]) -> None:
    """
    Calls Qt's 'void DomUI::setElementTabStops(DomTabStops *a)'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#setElementTabStops

    Parameters
    ----------

    a : Optional[DomTabStops]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomUI::setElementTabStops(DomTabStops *a)
    self.uglySide.call(
        'ritual_ZN5DomUI18setElementTabStopsEP11DomTabStops',
        self._addressOf(a),
    )

  @overload(DomIncludes)
  @overload(NoneType)
  def setElementIncludes(self, a: Optional[DomIncludes]) -> None:
    """
    Calls Qt's 'void DomUI::setElementIncludes(DomIncludes *a)'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#setElementIncludes

    Parameters
    ----------

    a : Optional[DomIncludes]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomUI::setElementIncludes(DomIncludes *a)
    self.uglySide.call(
        'ritual_ZN5DomUI18setElementIncludesEP11DomIncludes',
        self._addressOf(a),
    )

  @overload(DomResources)
  @overload(NoneType)
  def setElementResources(self, a: Optional[DomResources]) -> None:
    """
    Calls Qt's 'void DomUI::setElementResources(DomResources *a)'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#setElementResources

    Parameters
    ----------

    a : Optional[DomResources]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomUI::setElementResources(DomResources *a)
    self.uglySide.call(
        'ritual_ZN5DomUI19setElementResourcesEP12DomResources',
        self._addressOf(a),
    )

  @overload(DomConnections)
  @overload(NoneType)
  def setElementConnections(self, a: Optional[DomConnections]) -> None:
    """
    Calls Qt's 'void DomUI::setElementConnections(DomConnections *a)'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#setElementConnections

    Parameters
    ----------

    a : Optional[DomConnections]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomUI::setElementConnections(DomConnections *a)
    self.uglySide.call(
        'ritual_ZN5DomUI21setElementConnectionsEP14DomConnections',
        self._addressOf(a),
    )

  @overload(DomDesignerData)
  @overload(NoneType)
  def setElementDesignerdata(self, a: Optional[DomDesignerData]) -> None:
    """
    Calls Qt's 'void DomUI::setElementDesignerdata(DomDesignerData *a)'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#setElementDesignerdata

    Parameters
    ----------

    a : Optional[DomDesignerData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomUI::setElementDesignerdata(DomDesignerData *a)
    self.uglySide.call(
        'ritual_ZN5DomUI22setElementDesignerdataEP15DomDesignerData',
        self._addressOf(a),
    )

  @overload(DomSlots)
  @overload(NoneType)
  def setElementSlots(self, a: Optional[DomSlots]) -> None:
    """
    Calls Qt's 'void DomUI::setElementSlots(DomSlots *a)'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#setElementSlots

    Parameters
    ----------

    a : Optional[DomSlots]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomUI::setElementSlots(DomSlots *a)
    self.uglySide.call(
        'ritual_ZN5DomUI15setElementSlotsEP8DomSlots', self._addressOf(a),
    )

  @overload(DomButtonGroups)
  @overload(NoneType)
  def setElementButtonGroups(self, a: Optional[DomButtonGroups]) -> None:
    """
    Calls Qt's 'void DomUI::setElementButtonGroups(DomButtonGroups *a)'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#setElementButtonGroups

    Parameters
    ----------

    a : Optional[DomButtonGroups]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomUI::setElementButtonGroups(DomButtonGroups *a)
    self.uglySide.call(
        'ritual_ZN5DomUI22setElementButtonGroupsEP15DomButtonGroups',
        self._addressOf(a),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomUI::DomUI()', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#DomUI
    """
    #  DomUI::DomUI()
    self._noteCreation(DomUI, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN5DomUIC1Ev',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomUI::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomUI::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN5DomUI4readER16QXmlStreamReader', self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomUI::write(QXmlStreamWriter &writer, const QString
    &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomUI::write(QXmlStreamWriter &writer, const QString &tagName)
    #      const
    self.uglySide.call(
        'ritual_ZNK5DomUI5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearAttributeVersion(self) -> None:
    """
    Calls Qt's 'void DomUI::clearAttributeVersion()'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#clearAttributeVersion
    """
    #  void DomUI::clearAttributeVersion()
    self.uglySide.call('ritual_ZN5DomUI21clearAttributeVersionEv')

  def clearAttributeLanguage(self) -> None:
    """
    Calls Qt's 'void DomUI::clearAttributeLanguage()'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#clearAttributeLanguage
    """
    #  void DomUI::clearAttributeLanguage()
    self.uglySide.call('ritual_ZN5DomUI22clearAttributeLanguageEv')

  def clearAttributeDisplayname(self) -> None:
    """
    Calls Qt's 'void DomUI::clearAttributeDisplayname()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domui.html#clearAttributeDisplayname
    """
    #  void DomUI::clearAttributeDisplayname()
    self.uglySide.call('ritual_ZN5DomUI25clearAttributeDisplaynameEv')

  def clearAttributeIdbasedtr(self) -> None:
    """
    Calls Qt's 'void DomUI::clearAttributeIdbasedtr()'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#clearAttributeIdbasedtr
    """
    #  void DomUI::clearAttributeIdbasedtr()
    self.uglySide.call('ritual_ZN5DomUI23clearAttributeIdbasedtrEv')

  def clearAttributeLabel(self) -> None:
    """
    Calls Qt's 'void DomUI::clearAttributeLabel()'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#clearAttributeLabel
    """
    #  void DomUI::clearAttributeLabel()
    self.uglySide.call('ritual_ZN5DomUI19clearAttributeLabelEv')

  def clearAttributeConnectslotsbyname(self) -> None:
    """
    Calls Qt's 'void DomUI::clearAttributeConnectslotsbyname()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domui.html#clearAttributeConnectslotsbyname
    """
    #  void DomUI::clearAttributeConnectslotsbyname()
    self.uglySide.call('ritual_ZN5DomUI32clearAttributeConnectslotsbynameEv')

  def clearAttributeStdsetdef(self) -> None:
    """
    Calls Qt's 'void DomUI::clearAttributeStdsetdef()'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#clearAttributeStdsetdef
    """
    #  void DomUI::clearAttributeStdsetdef()
    self.uglySide.call('ritual_ZN5DomUI23clearAttributeStdsetdefEv')

  def clearAttributeStdSetDef(self) -> None:
    """
    Calls Qt's 'void DomUI::clearAttributeStdSetDef()'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#clearAttributeStdSetDef
    """
    #  void DomUI::clearAttributeStdSetDef()
    self.uglySide.call('ritual_ZN5DomUI23clearAttributeStdSetDefEv')

  def clearElementAuthor(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementAuthor()'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#clearElementAuthor
    """
    #  void DomUI::clearElementAuthor()
    self.uglySide.call('ritual_ZN5DomUI18clearElementAuthorEv')

  def clearElementComment(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementComment()'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#clearElementComment
    """
    #  void DomUI::clearElementComment()
    self.uglySide.call('ritual_ZN5DomUI19clearElementCommentEv')

  def clearElementExportMacro(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementExportMacro()'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#clearElementExportMacro
    """
    #  void DomUI::clearElementExportMacro()
    self.uglySide.call('ritual_ZN5DomUI23clearElementExportMacroEv')

  def clearElementClass(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementClass()'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#clearElementClass
    """
    #  void DomUI::clearElementClass()
    self.uglySide.call('ritual_ZN5DomUI17clearElementClassEv')

  def takeElementWidget(self) -> Optional[DomWidget]:
    """
    Calls Qt's 'DomWidget *DomUI::takeElementWidget()'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#takeElementWidget

    Returns
    -------

    Optional[DomWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomWidget *DomUI::takeElementWidget()
    address = self.uglySide.call('ritual_ZN5DomUI17takeElementWidgetEv')
    from . import DomWidget
    return DomWidget._cuteAt(address)

  def clearElementWidget(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementWidget()'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#clearElementWidget
    """
    #  void DomUI::clearElementWidget()
    self.uglySide.call('ritual_ZN5DomUI18clearElementWidgetEv')

  def takeElementLayoutDefault(self) -> Optional[DomLayoutDefault]:
    """
    Calls Qt's 'DomLayoutDefault *DomUI::takeElementLayoutDefault()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domui.html#takeElementLayoutDefault

    Returns
    -------

    Optional[DomLayoutDefault]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomLayoutDefault *DomUI::takeElementLayoutDefault()
    address = self.uglySide.call(
        'ritual_ZN5DomUI24takeElementLayoutDefaultEv',
    )
    from . import DomLayoutDefault
    return DomLayoutDefault._cuteAt(address)

  def clearElementLayoutDefault(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementLayoutDefault()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domui.html#clearElementLayoutDefault
    """
    #  void DomUI::clearElementLayoutDefault()
    self.uglySide.call('ritual_ZN5DomUI25clearElementLayoutDefaultEv')

  def takeElementLayoutFunction(self) -> Optional[DomLayoutFunction]:
    """
    Calls Qt's 'DomLayoutFunction *DomUI::takeElementLayoutFunction()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domui.html#takeElementLayoutFunction

    Returns
    -------

    Optional[DomLayoutFunction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomLayoutFunction *DomUI::takeElementLayoutFunction()
    address = self.uglySide.call(
        'ritual_ZN5DomUI25takeElementLayoutFunctionEv',
    )
    from . import DomLayoutFunction
    return DomLayoutFunction._cuteAt(address)

  def clearElementLayoutFunction(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementLayoutFunction()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domui.html#clearElementLayoutFunction
    """
    #  void DomUI::clearElementLayoutFunction()
    self.uglySide.call('ritual_ZN5DomUI26clearElementLayoutFunctionEv')

  def clearElementPixmapFunction(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementPixmapFunction()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domui.html#clearElementPixmapFunction
    """
    #  void DomUI::clearElementPixmapFunction()
    self.uglySide.call('ritual_ZN5DomUI26clearElementPixmapFunctionEv')

  def takeElementCustomWidgets(self) -> Optional[DomCustomWidgets]:
    """
    Calls Qt's 'DomCustomWidgets *DomUI::takeElementCustomWidgets()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domui.html#takeElementCustomWidgets

    Returns
    -------

    Optional[DomCustomWidgets]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomCustomWidgets *DomUI::takeElementCustomWidgets()
    address = self.uglySide.call(
        'ritual_ZN5DomUI24takeElementCustomWidgetsEv',
    )
    from . import DomCustomWidgets
    return DomCustomWidgets._cuteAt(address)

  def clearElementCustomWidgets(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementCustomWidgets()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domui.html#clearElementCustomWidgets
    """
    #  void DomUI::clearElementCustomWidgets()
    self.uglySide.call('ritual_ZN5DomUI25clearElementCustomWidgetsEv')

  def takeElementTabStops(self) -> Optional[DomTabStops]:
    """
    Calls Qt's 'DomTabStops *DomUI::takeElementTabStops()'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#takeElementTabStops

    Returns
    -------

    Optional[DomTabStops]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomTabStops *DomUI::takeElementTabStops()
    address = self.uglySide.call('ritual_ZN5DomUI19takeElementTabStopsEv')
    from . import DomTabStops
    return DomTabStops._cuteAt(address)

  def clearElementTabStops(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementTabStops()'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#clearElementTabStops
    """
    #  void DomUI::clearElementTabStops()
    self.uglySide.call('ritual_ZN5DomUI20clearElementTabStopsEv')

  def takeElementIncludes(self) -> Optional[DomIncludes]:
    """
    Calls Qt's 'DomIncludes *DomUI::takeElementIncludes()'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#takeElementIncludes

    Returns
    -------

    Optional[DomIncludes]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomIncludes *DomUI::takeElementIncludes()
    address = self.uglySide.call('ritual_ZN5DomUI19takeElementIncludesEv')
    from . import DomIncludes
    return DomIncludes._cuteAt(address)

  def clearElementIncludes(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementIncludes()'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#clearElementIncludes
    """
    #  void DomUI::clearElementIncludes()
    self.uglySide.call('ritual_ZN5DomUI20clearElementIncludesEv')

  def takeElementResources(self) -> Optional[DomResources]:
    """
    Calls Qt's 'DomResources *DomUI::takeElementResources()'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#takeElementResources

    Returns
    -------

    Optional[DomResources]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomResources *DomUI::takeElementResources()
    address = self.uglySide.call('ritual_ZN5DomUI20takeElementResourcesEv')
    from . import DomResources
    return DomResources._cuteAt(address)

  def clearElementResources(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementResources()'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#clearElementResources
    """
    #  void DomUI::clearElementResources()
    self.uglySide.call('ritual_ZN5DomUI21clearElementResourcesEv')

  def takeElementConnections(self) -> Optional[DomConnections]:
    """
    Calls Qt's 'DomConnections *DomUI::takeElementConnections()'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#takeElementConnections

    Returns
    -------

    Optional[DomConnections]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomConnections *DomUI::takeElementConnections()
    address = self.uglySide.call('ritual_ZN5DomUI22takeElementConnectionsEv')
    from . import DomConnections
    return DomConnections._cuteAt(address)

  def clearElementConnections(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementConnections()'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#clearElementConnections
    """
    #  void DomUI::clearElementConnections()
    self.uglySide.call('ritual_ZN5DomUI23clearElementConnectionsEv')

  def takeElementDesignerdata(self) -> Optional[DomDesignerData]:
    """
    Calls Qt's 'DomDesignerData *DomUI::takeElementDesignerdata()'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#takeElementDesignerdata

    Returns
    -------

    Optional[DomDesignerData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomDesignerData *DomUI::takeElementDesignerdata()
    address = self.uglySide.call(
        'ritual_ZN5DomUI23takeElementDesignerdataEv',
    )
    from . import DomDesignerData
    return DomDesignerData._cuteAt(address)

  def clearElementDesignerdata(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementDesignerdata()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domui.html#clearElementDesignerdata
    """
    #  void DomUI::clearElementDesignerdata()
    self.uglySide.call('ritual_ZN5DomUI24clearElementDesignerdataEv')

  def takeElementSlots(self) -> Optional[DomSlots]:
    """
    Calls Qt's 'DomSlots *DomUI::takeElementSlots()'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#takeElementSlots

    Returns
    -------

    Optional[DomSlots]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomSlots *DomUI::takeElementSlots()
    address = self.uglySide.call('ritual_ZN5DomUI16takeElementSlotsEv')
    from . import DomSlots
    return DomSlots._cuteAt(address)

  def clearElementSlots(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementSlots()'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#clearElementSlots
    """
    #  void DomUI::clearElementSlots()
    self.uglySide.call('ritual_ZN5DomUI17clearElementSlotsEv')

  def takeElementButtonGroups(self) -> Optional[DomButtonGroups]:
    """
    Calls Qt's 'DomButtonGroups *DomUI::takeElementButtonGroups()'.

    Qt's own words: https://doc.qt.io/qt-6/domui.html#takeElementButtonGroups

    Returns
    -------

    Optional[DomButtonGroups]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomButtonGroups *DomUI::takeElementButtonGroups()
    address = self.uglySide.call(
        'ritual_ZN5DomUI23takeElementButtonGroupsEv',
    )
    from . import DomButtonGroups
    return DomButtonGroups._cuteAt(address)

  def clearElementButtonGroups(self) -> None:
    """
    Calls Qt's 'void DomUI::clearElementButtonGroups()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domui.html#clearElementButtonGroups
    """
    #  void DomUI::clearElementButtonGroups()
    self.uglySide.call('ritual_ZN5DomUI24clearElementButtonGroupsEv')
