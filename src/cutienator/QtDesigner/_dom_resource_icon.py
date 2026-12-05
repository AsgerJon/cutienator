"""
DomResourceIcon binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomResourceIcon to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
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
  from . import DomResourcePixmap
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  DomResourcePixmap = WAIT['DomResourcePixmap']
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class DomResourceIcon(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomResourceIcon: a plain Python object standing in
  front of one C++ DomResourceIcon.

  What exists
  -----------

  Every function of Qt's DomResourceIcon that has a ritual and that Python
  can call so far, 52 names in all: 'read', 'write', 'text', 'setText',
  'hasAttributeTheme', 'attributeTheme', 'setAttributeTheme',
  'clearAttributeTheme', 'hasAttributeResource', 'attributeResource',
  'setAttributeResource', 'clearAttributeResource', 'elementNormalOff',
  'takeElementNormalOff', 'setElementNormalOff', 'hasElementNormalOff',
  'clearElementNormalOff', 'elementNormalOn', 'takeElementNormalOn',
  'setElementNormalOn', 'hasElementNormalOn', 'clearElementNormalOn',
  'elementDisabledOff', 'takeElementDisabledOff', 'setElementDisabledOff',
  'hasElementDisabledOff', 'clearElementDisabledOff', 'elementDisabledOn',
  'takeElementDisabledOn', 'setElementDisabledOn', 'hasElementDisabledOn',
  'clearElementDisabledOn', 'elementActiveOff', 'takeElementActiveOff',
  'setElementActiveOff', 'hasElementActiveOff', 'clearElementActiveOff',
  'elementActiveOn', 'takeElementActiveOn', 'setElementActiveOn',
  'hasElementActiveOn', 'clearElementActiveOn', 'elementSelectedOff',
  'takeElementSelectedOff', 'setElementSelectedOff', 'hasElementSelectedOff',
  'clearElementSelectedOff', 'elementSelectedOn', 'takeElementSelectedOn',
  'setElementSelectedOn', 'hasElementSelectedOn', 'clearElementSelectedOn'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's DomResourceIcon that Python can read are attributes, 14 in all:
  'm_text', 'm_attr_theme', 'm_has_attr_theme', 'm_attr_resource',
  'm_has_attr_resource', 'm_children', 'm_normalOff', 'm_normalOn',
  'm_disabledOff', 'm_disabledOn', 'm_activeOff', 'm_activeOn',
  'm_selectedOff', 'm_selectedOn'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomResourceIcon::~DomResourceIcon()': the destructor: Python never
    removes a C++ DomResourceIcon.

  What has no ritual
  ------------------

  4 of the 58 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomResourceIcon is created at the first use, not by
    'DomResourceIcon(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomResourceIcon.
  """

  #  The enums Qt writes inside DomResourceIcon, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """
    The enum 'DomResourceIcon::Child' of Qt, with the 8 names Qt gives in it.
    """

    NormalOff = Kee[int](1)
    NormalOn = Kee[int](2)
    DisabledOff = Kee[int](4)
    DisabledOn = Kee[int](8)
    ActiveOff = Kee[int](16)
    ActiveOn = Kee[int](32)
    SelectedOff = Kee[int](64)
    SelectedOn = Kee[int](128)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomResourceIcon'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomResourceIcon, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_text = Field()
  m_attr_theme = Field()
  m_has_attr_theme = Field()
  m_attr_resource = Field()
  m_has_attr_resource = Field()
  m_children = Field()
  m_normalOff = Field()
  m_normalOn = Field()
  m_disabledOff = Field()
  m_disabledOn = Field()
  m_activeOff = Field()
  m_activeOn = Field()
  m_selectedOff = Field()
  m_selectedOn = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_text.GET
  def _getM_text(self) -> str:
    """
    Reads Qt's data member 'QString DomResourceIcon::m_text'.
    """
    #  reads the data member QString DomResourceIcon::m_text
    return self.uglySide.call('ritual_get_15DomResourceIcon6m_text')

  @m_attr_theme.GET
  def _getM_attr_theme(self) -> str:
    """
    Reads Qt's data member 'QString DomResourceIcon::m_attr_theme'.
    """
    #  reads the data member QString DomResourceIcon::m_attr_theme
    return self.uglySide.call('ritual_get_15DomResourceIcon12m_attr_theme')

  @m_has_attr_theme.GET
  def _getM_has_attr_theme(self) -> bool:
    """
    Reads Qt's data member 'bool DomResourceIcon::m_has_attr_theme'.
    """
    #  reads the data member bool DomResourceIcon::m_has_attr_theme
    return self.uglySide.call(
        'ritual_get_15DomResourceIcon16m_has_attr_theme',
    )

  @m_attr_resource.GET
  def _getM_attr_resource(self) -> str:
    """
    Reads Qt's data member 'QString DomResourceIcon::m_attr_resource'.
    """
    #  reads the data member QString DomResourceIcon::m_attr_resource
    return self.uglySide.call(
        'ritual_get_15DomResourceIcon15m_attr_resource',
    )

  @m_has_attr_resource.GET
  def _getM_has_attr_resource(self) -> bool:
    """
    Reads Qt's data member 'bool DomResourceIcon::m_has_attr_resource'.
    """
    #  reads the data member bool DomResourceIcon::m_has_attr_resource
    return self.uglySide.call(
        'ritual_get_15DomResourceIcon19m_has_attr_resource',
    )

  @m_children.GET
  def _getM_children(self) -> int:
    """
    Reads Qt's data member 'uint DomResourceIcon::m_children'.
    """
    #  reads the data member uint DomResourceIcon::m_children
    return self.uglySide.call('ritual_get_15DomResourceIcon10m_children')

  @m_normalOff.GET
  def _getM_normalOff(self) -> Optional[DomResourcePixmap]:
    """
    Reads Qt's data member 'DomResourcePixmap *
    DomResourceIcon::m_normalOff'.
    """
    #  reads the data member DomResourcePixmap * DomResourceIcon::m_normalOff
    address = self.uglySide.call('ritual_get_15DomResourceIcon11m_normalOff')
    from . import DomResourcePixmap
    return DomResourcePixmap._cuteAt(address)

  @m_normalOn.GET
  def _getM_normalOn(self) -> Optional[DomResourcePixmap]:
    """
    Reads Qt's data member 'DomResourcePixmap * DomResourceIcon::m_normalOn'.
    """
    #  reads the data member DomResourcePixmap * DomResourceIcon::m_normalOn
    address = self.uglySide.call('ritual_get_15DomResourceIcon10m_normalOn')
    from . import DomResourcePixmap
    return DomResourcePixmap._cuteAt(address)

  @m_disabledOff.GET
  def _getM_disabledOff(self) -> Optional[DomResourcePixmap]:
    """
    Reads Qt's data member 'DomResourcePixmap *
    DomResourceIcon::m_disabledOff'.
    """
    #  reads the data member DomResourcePixmap *
    #      DomResourceIcon::m_disabledOff
    address = self.uglySide.call(
        'ritual_get_15DomResourceIcon13m_disabledOff',
    )
    from . import DomResourcePixmap
    return DomResourcePixmap._cuteAt(address)

  @m_disabledOn.GET
  def _getM_disabledOn(self) -> Optional[DomResourcePixmap]:
    """
    Reads Qt's data member 'DomResourcePixmap *
    DomResourceIcon::m_disabledOn'.
    """
    #  reads the data member DomResourcePixmap *
    #      DomResourceIcon::m_disabledOn
    address = self.uglySide.call(
        'ritual_get_15DomResourceIcon12m_disabledOn',
    )
    from . import DomResourcePixmap
    return DomResourcePixmap._cuteAt(address)

  @m_activeOff.GET
  def _getM_activeOff(self) -> Optional[DomResourcePixmap]:
    """
    Reads Qt's data member 'DomResourcePixmap *
    DomResourceIcon::m_activeOff'.
    """
    #  reads the data member DomResourcePixmap * DomResourceIcon::m_activeOff
    address = self.uglySide.call('ritual_get_15DomResourceIcon11m_activeOff')
    from . import DomResourcePixmap
    return DomResourcePixmap._cuteAt(address)

  @m_activeOn.GET
  def _getM_activeOn(self) -> Optional[DomResourcePixmap]:
    """
    Reads Qt's data member 'DomResourcePixmap * DomResourceIcon::m_activeOn'.
    """
    #  reads the data member DomResourcePixmap * DomResourceIcon::m_activeOn
    address = self.uglySide.call('ritual_get_15DomResourceIcon10m_activeOn')
    from . import DomResourcePixmap
    return DomResourcePixmap._cuteAt(address)

  @m_selectedOff.GET
  def _getM_selectedOff(self) -> Optional[DomResourcePixmap]:
    """
    Reads Qt's data member 'DomResourcePixmap *
    DomResourceIcon::m_selectedOff'.
    """
    #  reads the data member DomResourcePixmap *
    #      DomResourceIcon::m_selectedOff
    address = self.uglySide.call(
        'ritual_get_15DomResourceIcon13m_selectedOff',
    )
    from . import DomResourcePixmap
    return DomResourcePixmap._cuteAt(address)

  @m_selectedOn.GET
  def _getM_selectedOn(self) -> Optional[DomResourcePixmap]:
    """
    Reads Qt's data member 'DomResourcePixmap *
    DomResourceIcon::m_selectedOn'.
    """
    #  reads the data member DomResourcePixmap *
    #      DomResourceIcon::m_selectedOn
    address = self.uglySide.call(
        'ritual_get_15DomResourceIcon12m_selectedOn',
    )
    from . import DomResourcePixmap
    return DomResourcePixmap._cuteAt(address)

  def text(self) -> str:
    """
    Calls Qt's 'QString DomResourceIcon::text() const'.

    Qt's own words: https://doc.qt.io/qt-6/domresourceicon.html#text

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomResourceIcon::text() const
    return self.uglySide.call('ritual_ZNK15DomResourceIcon4textEv')

  def hasAttributeTheme(self) -> bool:
    """
    Calls Qt's 'bool DomResourceIcon::hasAttributeTheme() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#hasAttributeTheme
    """
    #  bool DomResourceIcon::hasAttributeTheme() const
    return self.uglySide.call(
        'ritual_ZNK15DomResourceIcon17hasAttributeThemeEv',
    )

  def attributeTheme(self) -> str:
    """
    Calls Qt's 'QString DomResourceIcon::attributeTheme() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#attributeTheme

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomResourceIcon::attributeTheme() const
    return self.uglySide.call(
        'ritual_ZNK15DomResourceIcon14attributeThemeEv',
    )

  def hasAttributeResource(self) -> bool:
    """
    Calls Qt's 'bool DomResourceIcon::hasAttributeResource() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#hasAttributeResource
    """
    #  bool DomResourceIcon::hasAttributeResource() const
    return self.uglySide.call(
        'ritual_ZNK15DomResourceIcon20hasAttributeResourceEv',
    )

  def attributeResource(self) -> str:
    """
    Calls Qt's 'QString DomResourceIcon::attributeResource() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#attributeResource

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomResourceIcon::attributeResource() const
    return self.uglySide.call(
        'ritual_ZNK15DomResourceIcon17attributeResourceEv',
    )

  def elementNormalOff(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap *DomResourceIcon::elementNormalOff()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#elementNormalOff

    Returns
    -------

    Optional[DomResourcePixmap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomResourcePixmap *DomResourceIcon::elementNormalOff() const
    address = self.uglySide.call(
        'ritual_ZNK15DomResourceIcon16elementNormalOffEv',
    )
    from . import DomResourcePixmap
    return DomResourcePixmap._cuteAt(address)

  def hasElementNormalOff(self) -> bool:
    """
    Calls Qt's 'bool DomResourceIcon::hasElementNormalOff() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#hasElementNormalOff
    """
    #  bool DomResourceIcon::hasElementNormalOff() const
    return self.uglySide.call(
        'ritual_ZNK15DomResourceIcon19hasElementNormalOffEv',
    )

  def elementNormalOn(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap *DomResourceIcon::elementNormalOn() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#elementNormalOn

    Returns
    -------

    Optional[DomResourcePixmap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomResourcePixmap *DomResourceIcon::elementNormalOn() const
    address = self.uglySide.call(
        'ritual_ZNK15DomResourceIcon15elementNormalOnEv',
    )
    from . import DomResourcePixmap
    return DomResourcePixmap._cuteAt(address)

  def hasElementNormalOn(self) -> bool:
    """
    Calls Qt's 'bool DomResourceIcon::hasElementNormalOn() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#hasElementNormalOn
    """
    #  bool DomResourceIcon::hasElementNormalOn() const
    return self.uglySide.call(
        'ritual_ZNK15DomResourceIcon18hasElementNormalOnEv',
    )

  def elementDisabledOff(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap *DomResourceIcon::elementDisabledOff()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#elementDisabledOff

    Returns
    -------

    Optional[DomResourcePixmap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomResourcePixmap *DomResourceIcon::elementDisabledOff() const
    address = self.uglySide.call(
        'ritual_ZNK15DomResourceIcon18elementDisabledOffEv',
    )
    from . import DomResourcePixmap
    return DomResourcePixmap._cuteAt(address)

  def hasElementDisabledOff(self) -> bool:
    """
    Calls Qt's 'bool DomResourceIcon::hasElementDisabledOff() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#hasElementDisabledOff
    """
    #  bool DomResourceIcon::hasElementDisabledOff() const
    return self.uglySide.call(
        'ritual_ZNK15DomResourceIcon21hasElementDisabledOffEv',
    )

  def elementDisabledOn(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap *DomResourceIcon::elementDisabledOn()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#elementDisabledOn

    Returns
    -------

    Optional[DomResourcePixmap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomResourcePixmap *DomResourceIcon::elementDisabledOn() const
    address = self.uglySide.call(
        'ritual_ZNK15DomResourceIcon17elementDisabledOnEv',
    )
    from . import DomResourcePixmap
    return DomResourcePixmap._cuteAt(address)

  def hasElementDisabledOn(self) -> bool:
    """
    Calls Qt's 'bool DomResourceIcon::hasElementDisabledOn() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#hasElementDisabledOn
    """
    #  bool DomResourceIcon::hasElementDisabledOn() const
    return self.uglySide.call(
        'ritual_ZNK15DomResourceIcon20hasElementDisabledOnEv',
    )

  def elementActiveOff(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap *DomResourceIcon::elementActiveOff()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#elementActiveOff

    Returns
    -------

    Optional[DomResourcePixmap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomResourcePixmap *DomResourceIcon::elementActiveOff() const
    address = self.uglySide.call(
        'ritual_ZNK15DomResourceIcon16elementActiveOffEv',
    )
    from . import DomResourcePixmap
    return DomResourcePixmap._cuteAt(address)

  def hasElementActiveOff(self) -> bool:
    """
    Calls Qt's 'bool DomResourceIcon::hasElementActiveOff() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#hasElementActiveOff
    """
    #  bool DomResourceIcon::hasElementActiveOff() const
    return self.uglySide.call(
        'ritual_ZNK15DomResourceIcon19hasElementActiveOffEv',
    )

  def elementActiveOn(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap *DomResourceIcon::elementActiveOn() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#elementActiveOn

    Returns
    -------

    Optional[DomResourcePixmap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomResourcePixmap *DomResourceIcon::elementActiveOn() const
    address = self.uglySide.call(
        'ritual_ZNK15DomResourceIcon15elementActiveOnEv',
    )
    from . import DomResourcePixmap
    return DomResourcePixmap._cuteAt(address)

  def hasElementActiveOn(self) -> bool:
    """
    Calls Qt's 'bool DomResourceIcon::hasElementActiveOn() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#hasElementActiveOn
    """
    #  bool DomResourceIcon::hasElementActiveOn() const
    return self.uglySide.call(
        'ritual_ZNK15DomResourceIcon18hasElementActiveOnEv',
    )

  def elementSelectedOff(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap *DomResourceIcon::elementSelectedOff()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#elementSelectedOff

    Returns
    -------

    Optional[DomResourcePixmap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomResourcePixmap *DomResourceIcon::elementSelectedOff() const
    address = self.uglySide.call(
        'ritual_ZNK15DomResourceIcon18elementSelectedOffEv',
    )
    from . import DomResourcePixmap
    return DomResourcePixmap._cuteAt(address)

  def hasElementSelectedOff(self) -> bool:
    """
    Calls Qt's 'bool DomResourceIcon::hasElementSelectedOff() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#hasElementSelectedOff
    """
    #  bool DomResourceIcon::hasElementSelectedOff() const
    return self.uglySide.call(
        'ritual_ZNK15DomResourceIcon21hasElementSelectedOffEv',
    )

  def elementSelectedOn(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap *DomResourceIcon::elementSelectedOn()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#elementSelectedOn

    Returns
    -------

    Optional[DomResourcePixmap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomResourcePixmap *DomResourceIcon::elementSelectedOn() const
    address = self.uglySide.call(
        'ritual_ZNK15DomResourceIcon17elementSelectedOnEv',
    )
    from . import DomResourcePixmap
    return DomResourcePixmap._cuteAt(address)

  def hasElementSelectedOn(self) -> bool:
    """
    Calls Qt's 'bool DomResourceIcon::hasElementSelectedOn() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#hasElementSelectedOn
    """
    #  bool DomResourceIcon::hasElementSelectedOn() const
    return self.uglySide.call(
        'ritual_ZNK15DomResourceIcon20hasElementSelectedOnEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_text.SET
  def _setM_text(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomResourceIcon::m_text'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_text', value, str)
    #  writes the data member QString DomResourceIcon::m_text
    self.uglySide.call('ritual_set_15DomResourceIcon6m_text', value)

  @m_attr_theme.SET
  def _setM_attr_theme(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomResourceIcon::m_attr_theme'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_theme', value, str)
    #  writes the data member QString DomResourceIcon::m_attr_theme
    self.uglySide.call('ritual_set_15DomResourceIcon12m_attr_theme', value)

  @m_has_attr_theme.SET
  def _setM_has_attr_theme(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomResourceIcon::m_has_attr_theme'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_theme', value, bool)
    #  writes the data member bool DomResourceIcon::m_has_attr_theme
    self.uglySide.call(
        'ritual_set_15DomResourceIcon16m_has_attr_theme', value,
    )

  @m_attr_resource.SET
  def _setM_attr_resource(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomResourceIcon::m_attr_resource'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_resource', value, str)
    #  writes the data member QString DomResourceIcon::m_attr_resource
    self.uglySide.call(
        'ritual_set_15DomResourceIcon15m_attr_resource', value,
    )

  @m_has_attr_resource.SET
  def _setM_has_attr_resource(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomResourceIcon::m_has_attr_resource'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_resource', value, bool)
    #  writes the data member bool DomResourceIcon::m_has_attr_resource
    self.uglySide.call(
        'ritual_set_15DomResourceIcon19m_has_attr_resource', value,
    )

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomResourceIcon::m_children'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomResourceIcon::m_children
    self.uglySide.call('ritual_set_15DomResourceIcon10m_children', value)

  @m_normalOff.SET
  def _setM_normalOff(self, value: DomResourcePixmap) -> None:
    """
    Writes Qt's data member 'DomResourcePixmap *
    DomResourceIcon::m_normalOff'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import DomResourcePixmap
    if not isinstance(value, (DomResourcePixmap, NoneType)):
      raise TypeException('m_normalOff', value, DomResourcePixmap, NoneType)
    #  writes the data member DomResourcePixmap *
    #      DomResourceIcon::m_normalOff
    self.uglySide.call(
        'ritual_set_15DomResourceIcon11m_normalOff', self._addressOf(value),
    )

  @m_normalOn.SET
  def _setM_normalOn(self, value: DomResourcePixmap) -> None:
    """
    Writes Qt's data member 'DomResourcePixmap *
    DomResourceIcon::m_normalOn'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import DomResourcePixmap
    if not isinstance(value, (DomResourcePixmap, NoneType)):
      raise TypeException('m_normalOn', value, DomResourcePixmap, NoneType)
    #  writes the data member DomResourcePixmap * DomResourceIcon::m_normalOn
    self.uglySide.call(
        'ritual_set_15DomResourceIcon10m_normalOn', self._addressOf(value),
    )

  @m_disabledOff.SET
  def _setM_disabledOff(self, value: DomResourcePixmap) -> None:
    """
    Writes Qt's data member 'DomResourcePixmap *
    DomResourceIcon::m_disabledOff'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import DomResourcePixmap
    if not isinstance(value, (DomResourcePixmap, NoneType)):
      raise TypeException(
          'm_disabledOff', value, DomResourcePixmap, NoneType)
    #  writes the data member DomResourcePixmap *
    #      DomResourceIcon::m_disabledOff
    self.uglySide.call(
        'ritual_set_15DomResourceIcon13m_disabledOff',
        self._addressOf(value),
    )

  @m_disabledOn.SET
  def _setM_disabledOn(self, value: DomResourcePixmap) -> None:
    """
    Writes Qt's data member 'DomResourcePixmap *
    DomResourceIcon::m_disabledOn'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import DomResourcePixmap
    if not isinstance(value, (DomResourcePixmap, NoneType)):
      raise TypeException('m_disabledOn', value, DomResourcePixmap, NoneType)
    #  writes the data member DomResourcePixmap *
    #      DomResourceIcon::m_disabledOn
    self.uglySide.call(
        'ritual_set_15DomResourceIcon12m_disabledOn', self._addressOf(value),
    )

  @m_activeOff.SET
  def _setM_activeOff(self, value: DomResourcePixmap) -> None:
    """
    Writes Qt's data member 'DomResourcePixmap *
    DomResourceIcon::m_activeOff'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import DomResourcePixmap
    if not isinstance(value, (DomResourcePixmap, NoneType)):
      raise TypeException('m_activeOff', value, DomResourcePixmap, NoneType)
    #  writes the data member DomResourcePixmap *
    #      DomResourceIcon::m_activeOff
    self.uglySide.call(
        'ritual_set_15DomResourceIcon11m_activeOff', self._addressOf(value),
    )

  @m_activeOn.SET
  def _setM_activeOn(self, value: DomResourcePixmap) -> None:
    """
    Writes Qt's data member 'DomResourcePixmap *
    DomResourceIcon::m_activeOn'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import DomResourcePixmap
    if not isinstance(value, (DomResourcePixmap, NoneType)):
      raise TypeException('m_activeOn', value, DomResourcePixmap, NoneType)
    #  writes the data member DomResourcePixmap * DomResourceIcon::m_activeOn
    self.uglySide.call(
        'ritual_set_15DomResourceIcon10m_activeOn', self._addressOf(value),
    )

  @m_selectedOff.SET
  def _setM_selectedOff(self, value: DomResourcePixmap) -> None:
    """
    Writes Qt's data member 'DomResourcePixmap *
    DomResourceIcon::m_selectedOff'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import DomResourcePixmap
    if not isinstance(value, (DomResourcePixmap, NoneType)):
      raise TypeException(
          'm_selectedOff', value, DomResourcePixmap, NoneType)
    #  writes the data member DomResourcePixmap *
    #      DomResourceIcon::m_selectedOff
    self.uglySide.call(
        'ritual_set_15DomResourceIcon13m_selectedOff',
        self._addressOf(value),
    )

  @m_selectedOn.SET
  def _setM_selectedOn(self, value: DomResourcePixmap) -> None:
    """
    Writes Qt's data member 'DomResourcePixmap *
    DomResourceIcon::m_selectedOn'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import DomResourcePixmap
    if not isinstance(value, (DomResourcePixmap, NoneType)):
      raise TypeException('m_selectedOn', value, DomResourcePixmap, NoneType)
    #  writes the data member DomResourcePixmap *
    #      DomResourceIcon::m_selectedOn
    self.uglySide.call(
        'ritual_set_15DomResourceIcon12m_selectedOn', self._addressOf(value),
    )

  @overload(str)
  def setText(self, s: str) -> None:
    """
    Calls Qt's 'void DomResourceIcon::setText(const QString &s)'.

    Qt's own words: https://doc.qt.io/qt-6/domresourceicon.html#setText

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomResourceIcon::setText(const QString &s)
    self.uglySide.call('ritual_ZN15DomResourceIcon7setTextERK7QString', s)

  @overload(str)
  def setAttributeTheme(self, a: str) -> None:
    """
    Calls Qt's 'void DomResourceIcon::setAttributeTheme(const QString &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#setAttributeTheme

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomResourceIcon::setAttributeTheme(const QString &a)
    self.uglySide.call(
        'ritual_ZN15DomResourceIcon17setAttributeThemeERK7QString', a,
    )

  @overload(str)
  def setAttributeResource(self, a: str) -> None:
    """
    Calls Qt's 'void DomResourceIcon::setAttributeResource(const QString
    &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#setAttributeResource

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomResourceIcon::setAttributeResource(const QString &a)
    self.uglySide.call(
        'ritual_ZN15DomResourceIcon20setAttributeResourceERK7QString', a,
    )

  @overload(DomResourcePixmap)
  @overload(NoneType)
  def setElementNormalOff(self, a: Optional[DomResourcePixmap]) -> None:
    """
    Calls Qt's 'void DomResourceIcon::setElementNormalOff(DomResourcePixmap
    *a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#setElementNormalOff

    Parameters
    ----------

    a : Optional[DomResourcePixmap]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomResourceIcon::setElementNormalOff(DomResourcePixmap *a)
    self.uglySide.call(
        'ritual_ZN15DomResourceIcon19setElementNormalOffEP17DomResourcePixm'
        'ap',
        self._addressOf(a),
    )

  @overload(DomResourcePixmap)
  @overload(NoneType)
  def setElementNormalOn(self, a: Optional[DomResourcePixmap]) -> None:
    """
    Calls Qt's 'void DomResourceIcon::setElementNormalOn(DomResourcePixmap
    *a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#setElementNormalOn

    Parameters
    ----------

    a : Optional[DomResourcePixmap]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomResourceIcon::setElementNormalOn(DomResourcePixmap *a)
    self.uglySide.call(
        'ritual_ZN15DomResourceIcon18setElementNormalOnEP17DomResourcePixma'
        'p',
        self._addressOf(a),
    )

  @overload(DomResourcePixmap)
  @overload(NoneType)
  def setElementDisabledOff(self, a: Optional[DomResourcePixmap]) -> None:
    """
    Calls Qt's 'void DomResourceIcon::setElementDisabledOff(DomResourcePixmap
    *a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#setElementDisabledOff

    Parameters
    ----------

    a : Optional[DomResourcePixmap]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomResourceIcon::setElementDisabledOff(DomResourcePixmap *a)
    self.uglySide.call(
        'ritual_ZN15DomResourceIcon21setElementDisabledOffEP17DomResourcePi'
        'xmap',
        self._addressOf(a),
    )

  @overload(DomResourcePixmap)
  @overload(NoneType)
  def setElementDisabledOn(self, a: Optional[DomResourcePixmap]) -> None:
    """
    Calls Qt's 'void DomResourceIcon::setElementDisabledOn(DomResourcePixmap
    *a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#setElementDisabledOn

    Parameters
    ----------

    a : Optional[DomResourcePixmap]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomResourceIcon::setElementDisabledOn(DomResourcePixmap *a)
    self.uglySide.call(
        'ritual_ZN15DomResourceIcon20setElementDisabledOnEP17DomResourcePix'
        'map',
        self._addressOf(a),
    )

  @overload(DomResourcePixmap)
  @overload(NoneType)
  def setElementActiveOff(self, a: Optional[DomResourcePixmap]) -> None:
    """
    Calls Qt's 'void DomResourceIcon::setElementActiveOff(DomResourcePixmap
    *a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#setElementActiveOff

    Parameters
    ----------

    a : Optional[DomResourcePixmap]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomResourceIcon::setElementActiveOff(DomResourcePixmap *a)
    self.uglySide.call(
        'ritual_ZN15DomResourceIcon19setElementActiveOffEP17DomResourcePixm'
        'ap',
        self._addressOf(a),
    )

  @overload(DomResourcePixmap)
  @overload(NoneType)
  def setElementActiveOn(self, a: Optional[DomResourcePixmap]) -> None:
    """
    Calls Qt's 'void DomResourceIcon::setElementActiveOn(DomResourcePixmap
    *a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#setElementActiveOn

    Parameters
    ----------

    a : Optional[DomResourcePixmap]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomResourceIcon::setElementActiveOn(DomResourcePixmap *a)
    self.uglySide.call(
        'ritual_ZN15DomResourceIcon18setElementActiveOnEP17DomResourcePixma'
        'p',
        self._addressOf(a),
    )

  @overload(DomResourcePixmap)
  @overload(NoneType)
  def setElementSelectedOff(self, a: Optional[DomResourcePixmap]) -> None:
    """
    Calls Qt's 'void DomResourceIcon::setElementSelectedOff(DomResourcePixmap
    *a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#setElementSelectedOff

    Parameters
    ----------

    a : Optional[DomResourcePixmap]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomResourceIcon::setElementSelectedOff(DomResourcePixmap *a)
    self.uglySide.call(
        'ritual_ZN15DomResourceIcon21setElementSelectedOffEP17DomResourcePi'
        'xmap',
        self._addressOf(a),
    )

  @overload(DomResourcePixmap)
  @overload(NoneType)
  def setElementSelectedOn(self, a: Optional[DomResourcePixmap]) -> None:
    """
    Calls Qt's 'void DomResourceIcon::setElementSelectedOn(DomResourcePixmap
    *a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#setElementSelectedOn

    Parameters
    ----------

    a : Optional[DomResourcePixmap]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomResourceIcon::setElementSelectedOn(DomResourcePixmap *a)
    self.uglySide.call(
        'ritual_ZN15DomResourceIcon20setElementSelectedOnEP17DomResourcePix'
        'map',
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
    Notes what was given, for Qt's 'DomResourceIcon::DomResourceIcon()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#DomResourceIcon
    """
    #  DomResourceIcon::DomResourceIcon()
    self._noteCreation(DomResourceIcon, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN15DomResourceIconC1Ev',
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
    Calls Qt's 'void DomResourceIcon::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domresourceicon.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomResourceIcon::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN15DomResourceIcon4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomResourceIcon::write(QXmlStreamWriter &writer, const
    QString &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domresourceicon.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomResourceIcon::write(QXmlStreamWriter &writer, const QString
    #      &tagName) const
    self.uglySide.call(
        'ritual_ZNK15DomResourceIcon5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearAttributeTheme(self) -> None:
    """
    Calls Qt's 'void DomResourceIcon::clearAttributeTheme()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#clearAttributeTheme
    """
    #  void DomResourceIcon::clearAttributeTheme()
    self.uglySide.call('ritual_ZN15DomResourceIcon19clearAttributeThemeEv')

  def clearAttributeResource(self) -> None:
    """
    Calls Qt's 'void DomResourceIcon::clearAttributeResource()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#clearAttributeResource
    """
    #  void DomResourceIcon::clearAttributeResource()
    self.uglySide.call(
        'ritual_ZN15DomResourceIcon22clearAttributeResourceEv',
    )

  def takeElementNormalOff(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap *DomResourceIcon::takeElementNormalOff()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#takeElementNormalOff

    Returns
    -------

    Optional[DomResourcePixmap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomResourcePixmap *DomResourceIcon::takeElementNormalOff()
    address = self.uglySide.call(
        'ritual_ZN15DomResourceIcon20takeElementNormalOffEv',
    )
    from . import DomResourcePixmap
    return DomResourcePixmap._cuteAt(address)

  def clearElementNormalOff(self) -> None:
    """
    Calls Qt's 'void DomResourceIcon::clearElementNormalOff()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#clearElementNormalOff
    """
    #  void DomResourceIcon::clearElementNormalOff()
    self.uglySide.call('ritual_ZN15DomResourceIcon21clearElementNormalOffEv')

  def takeElementNormalOn(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap *DomResourceIcon::takeElementNormalOn()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#takeElementNormalOn

    Returns
    -------

    Optional[DomResourcePixmap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomResourcePixmap *DomResourceIcon::takeElementNormalOn()
    address = self.uglySide.call(
        'ritual_ZN15DomResourceIcon19takeElementNormalOnEv',
    )
    from . import DomResourcePixmap
    return DomResourcePixmap._cuteAt(address)

  def clearElementNormalOn(self) -> None:
    """
    Calls Qt's 'void DomResourceIcon::clearElementNormalOn()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#clearElementNormalOn
    """
    #  void DomResourceIcon::clearElementNormalOn()
    self.uglySide.call('ritual_ZN15DomResourceIcon20clearElementNormalOnEv')

  def takeElementDisabledOff(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap
    *DomResourceIcon::takeElementDisabledOff()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#takeElementDisabledOff

    Returns
    -------

    Optional[DomResourcePixmap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomResourcePixmap *DomResourceIcon::takeElementDisabledOff()
    address = self.uglySide.call(
        'ritual_ZN15DomResourceIcon22takeElementDisabledOffEv',
    )
    from . import DomResourcePixmap
    return DomResourcePixmap._cuteAt(address)

  def clearElementDisabledOff(self) -> None:
    """
    Calls Qt's 'void DomResourceIcon::clearElementDisabledOff()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#clearElementDisabledOff
    """
    #  void DomResourceIcon::clearElementDisabledOff()
    self.uglySide.call(
        'ritual_ZN15DomResourceIcon23clearElementDisabledOffEv',
    )

  def takeElementDisabledOn(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap *DomResourceIcon::takeElementDisabledOn()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#takeElementDisabledOn

    Returns
    -------

    Optional[DomResourcePixmap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomResourcePixmap *DomResourceIcon::takeElementDisabledOn()
    address = self.uglySide.call(
        'ritual_ZN15DomResourceIcon21takeElementDisabledOnEv',
    )
    from . import DomResourcePixmap
    return DomResourcePixmap._cuteAt(address)

  def clearElementDisabledOn(self) -> None:
    """
    Calls Qt's 'void DomResourceIcon::clearElementDisabledOn()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#clearElementDisabledOn
    """
    #  void DomResourceIcon::clearElementDisabledOn()
    self.uglySide.call(
        'ritual_ZN15DomResourceIcon22clearElementDisabledOnEv',
    )

  def takeElementActiveOff(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap *DomResourceIcon::takeElementActiveOff()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#takeElementActiveOff

    Returns
    -------

    Optional[DomResourcePixmap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomResourcePixmap *DomResourceIcon::takeElementActiveOff()
    address = self.uglySide.call(
        'ritual_ZN15DomResourceIcon20takeElementActiveOffEv',
    )
    from . import DomResourcePixmap
    return DomResourcePixmap._cuteAt(address)

  def clearElementActiveOff(self) -> None:
    """
    Calls Qt's 'void DomResourceIcon::clearElementActiveOff()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#clearElementActiveOff
    """
    #  void DomResourceIcon::clearElementActiveOff()
    self.uglySide.call('ritual_ZN15DomResourceIcon21clearElementActiveOffEv')

  def takeElementActiveOn(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap *DomResourceIcon::takeElementActiveOn()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#takeElementActiveOn

    Returns
    -------

    Optional[DomResourcePixmap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomResourcePixmap *DomResourceIcon::takeElementActiveOn()
    address = self.uglySide.call(
        'ritual_ZN15DomResourceIcon19takeElementActiveOnEv',
    )
    from . import DomResourcePixmap
    return DomResourcePixmap._cuteAt(address)

  def clearElementActiveOn(self) -> None:
    """
    Calls Qt's 'void DomResourceIcon::clearElementActiveOn()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#clearElementActiveOn
    """
    #  void DomResourceIcon::clearElementActiveOn()
    self.uglySide.call('ritual_ZN15DomResourceIcon20clearElementActiveOnEv')

  def takeElementSelectedOff(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap
    *DomResourceIcon::takeElementSelectedOff()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#takeElementSelectedOff

    Returns
    -------

    Optional[DomResourcePixmap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomResourcePixmap *DomResourceIcon::takeElementSelectedOff()
    address = self.uglySide.call(
        'ritual_ZN15DomResourceIcon22takeElementSelectedOffEv',
    )
    from . import DomResourcePixmap
    return DomResourcePixmap._cuteAt(address)

  def clearElementSelectedOff(self) -> None:
    """
    Calls Qt's 'void DomResourceIcon::clearElementSelectedOff()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#clearElementSelectedOff
    """
    #  void DomResourceIcon::clearElementSelectedOff()
    self.uglySide.call(
        'ritual_ZN15DomResourceIcon23clearElementSelectedOffEv',
    )

  def takeElementSelectedOn(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap *DomResourceIcon::takeElementSelectedOn()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#takeElementSelectedOn

    Returns
    -------

    Optional[DomResourcePixmap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomResourcePixmap *DomResourceIcon::takeElementSelectedOn()
    address = self.uglySide.call(
        'ritual_ZN15DomResourceIcon21takeElementSelectedOnEv',
    )
    from . import DomResourcePixmap
    return DomResourcePixmap._cuteAt(address)

  def clearElementSelectedOn(self) -> None:
    """
    Calls Qt's 'void DomResourceIcon::clearElementSelectedOn()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresourceicon.html#clearElementSelectedOn
    """
    #  void DomResourceIcon::clearElementSelectedOn()
    self.uglySide.call(
        'ritual_ZN15DomResourceIcon22clearElementSelectedOnEv',
    )
