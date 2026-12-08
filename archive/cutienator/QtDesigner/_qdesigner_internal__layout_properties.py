"""
qdesigner_internal::LayoutProperties binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qlayout_widget_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::LayoutProperties to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtWidgets import QLayout
  from . import QDesignerFormEditorInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDesignerFormEditorInterface = WAIT['QDesignerFormEditorInterface']
  QLayout = WAIT['QLayout']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class LayoutProperties(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's qdesigner_internal::LayoutProperties: a plain Python
  object standing in front of one C++ qdesigner_internal::LayoutProperties.

  C++ hands a qdesigner_internal::LayoutProperties around as a copy, so every
  C++ qdesigner_internal::LayoutProperties behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::LayoutProperties that has a
  ritual and that Python can call so far, 4 names in all: 'clear',
  'visibleProperties', 'fromPropertySheet', 'toPropertySheet'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  qdesigner_internal::LayoutProperties that Python can read are attributes,
  22 in all: 'm_objectName', 'm_objectNameChanged', 'm_sizeConstraint',
  'm_sizeConstraintChanged', 'm_fieldGrowthPolicyChanged',
  'm_fieldGrowthPolicy', 'm_rowWrapPolicyChanged', 'm_rowWrapPolicy',
  'm_labelAlignmentChanged', 'm_labelAlignment', 'm_formAlignmentChanged',
  'm_formAlignment', 'm_boxStretchChanged', 'm_boxStretch',
  'm_gridRowStretchChanged', 'm_gridRowStretch',
  'm_gridColumnStretchChanged', 'm_gridColumnStretch',
  'm_gridRowMinimumHeightChanged', 'm_gridRowMinimumHeight',
  'm_gridColumnMinimumWidthChanged', 'm_gridColumnMinimumWidth'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'qdesigner_internal::LayoutProperties::~LayoutProperties()': the
    destructor: Python removes its C++ qdesigner_internal::LayoutProperties
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ qdesigner_internal::LayoutProperties is created at the first use,
    not by 'qdesigner_internal::LayoutProperties(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a qdesigner_internal::LayoutProperties back gives a
    copy the ritual made for Python, in a new cute
    qdesigner_internal::LayoutProperties.
  """

  #  The enums Qt writes inside qdesigner_internal::LayoutProperties, each a
  #  class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class Margins(CuteNum):
    """
    The enum 'qdesigner_internal::LayoutProperties::Margins' of Qt, with the
    5 names Qt gives in it.
    """

    LeftMargin = Kee[int](0)
    TopMargin = Kee[int](1)
    RightMargin = Kee[int](2)
    BottomMargin = Kee[int](3)
    MarginCount = Kee[int](4)

  class PropertyMask(CuteNum):
    """
    The enum 'qdesigner_internal::LayoutProperties::PropertyMask' of Qt, with
    the 19 names Qt gives in it.
    """

    ObjectNameProperty = Kee[int](1)
    LeftMarginProperty = Kee[int](2)
    TopMarginProperty = Kee[int](4)
    RightMarginProperty = Kee[int](8)
    BottomMarginProperty = Kee[int](16)
    SpacingProperty = Kee[int](32)
    HorizSpacingProperty = Kee[int](64)
    VertSpacingProperty = Kee[int](128)
    SizeConstraintProperty = Kee[int](256)
    FieldGrowthPolicyProperty = Kee[int](1024)
    RowWrapPolicyProperty = Kee[int](2048)
    LabelAlignmentProperty = Kee[int](4096)
    FormAlignmentProperty = Kee[int](8192)
    BoxStretchProperty = Kee[int](16384)
    GridRowStretchProperty = Kee[int](32768)
    GridColumnStretchProperty = Kee[int](65536)
    GridRowMinimumHeightProperty = Kee[int](131072)
    GridColumnMinimumWidthProperty = Kee[int](262144)
    AllProperties = Kee[int](1048575)

  class Spacings(CuteNum):
    """
    The enum 'qdesigner_internal::LayoutProperties::Spacings' of Qt, with the
    4 names Qt gives in it.
    """

    Spacing = Kee[int](0)
    HorizSpacing = Kee[int](1)
    VertSpacing = Kee[int](2)
    SpacingsCount = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QLayout)
  @overload(NoneType)
  def visibleProperties(layout: Optional[QLayout]) -> int:
    """
    Calls Qt's 'int
    qdesigner_internal::LayoutProperties::visibleProperties(const QLayout
    *layout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-layoutproperties.html

    Parameters
    ----------

    layout : Optional[QLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int qdesigner_internal::LayoutProperties::visibleProperties(const
    #      QLayout *layout)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal16LayoutProperties17visibleProperties'
        'EPK7QLayout',
        CuteMixin._addressOf(layout),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::LayoutProperties'

  #  Qt's '~qdesigner_internal::LayoutProperties()'. Naming it makes this a
  #  value class: Python owns every C++ qdesigner_internal::LayoutProperties
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN18qdesigner_internal16LayoutPropertiesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::LayoutProperties, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_objectName = Field()
  m_objectNameChanged = Field()
  m_sizeConstraint = Field()
  m_sizeConstraintChanged = Field()
  m_fieldGrowthPolicyChanged = Field()
  m_fieldGrowthPolicy = Field()
  m_rowWrapPolicyChanged = Field()
  m_rowWrapPolicy = Field()
  m_labelAlignmentChanged = Field()
  m_labelAlignment = Field()
  m_formAlignmentChanged = Field()
  m_formAlignment = Field()
  m_boxStretchChanged = Field()
  m_boxStretch = Field()
  m_gridRowStretchChanged = Field()
  m_gridRowStretch = Field()
  m_gridColumnStretchChanged = Field()
  m_gridColumnStretch = Field()
  m_gridRowMinimumHeightChanged = Field()
  m_gridRowMinimumHeight = Field()
  m_gridColumnMinimumWidthChanged = Field()
  m_gridColumnMinimumWidth = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_objectName.GET
  def _getM_objectName(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant
    qdesigner_internal::LayoutProperties::m_objectName' in place: what it
    gives stands for the member itself, and a change made through it changes
    this qdesigner_internal::LayoutProperties. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVariant
    #      qdesigner_internal::LayoutProperties::m_objectName
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal16LayoutProperties12m_objectName',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @m_objectNameChanged.GET
  def _getM_objectNameChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    qdesigner_internal::LayoutProperties::m_objectNameChanged'.
    """
    #  reads the data member bool
    #      qdesigner_internal::LayoutProperties::m_objectNameChanged
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal16LayoutProperties19m_objectNameCha'
        'nged',
    )

  @m_sizeConstraint.GET
  def _getM_sizeConstraint(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant
    qdesigner_internal::LayoutProperties::m_sizeConstraint' in place: what it
    gives stands for the member itself, and a change made through it changes
    this qdesigner_internal::LayoutProperties. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVariant
    #      qdesigner_internal::LayoutProperties::m_sizeConstraint
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal16LayoutProperties16m_sizeConstrain'
        't',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @m_sizeConstraintChanged.GET
  def _getM_sizeConstraintChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    qdesigner_internal::LayoutProperties::m_sizeConstraintChanged'.
    """
    #  reads the data member bool
    #      qdesigner_internal::LayoutProperties::m_sizeConstraintChanged
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal16LayoutProperties23m_sizeConstrain'
        'tChanged',
    )

  @m_fieldGrowthPolicyChanged.GET
  def _getM_fieldGrowthPolicyChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    qdesigner_internal::LayoutProperties::m_fieldGrowthPolicyChanged'.
    """
    #  reads the data member bool
    #      qdesigner_internal::LayoutProperties::m_fieldGrowthPolicyChanged
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal16LayoutProperties26m_fieldGrowthPo'
        'licyChanged',
    )

  @m_fieldGrowthPolicy.GET
  def _getM_fieldGrowthPolicy(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant
    qdesigner_internal::LayoutProperties::m_fieldGrowthPolicy' in place: what
    it gives stands for the member itself, and a change made through it
    changes this qdesigner_internal::LayoutProperties. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVariant
    #      qdesigner_internal::LayoutProperties::m_fieldGrowthPolicy
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal16LayoutProperties19m_fieldGrowthPo'
        'licy',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @m_rowWrapPolicyChanged.GET
  def _getM_rowWrapPolicyChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    qdesigner_internal::LayoutProperties::m_rowWrapPolicyChanged'.
    """
    #  reads the data member bool
    #      qdesigner_internal::LayoutProperties::m_rowWrapPolicyChanged
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal16LayoutProperties22m_rowWrapPolicy'
        'Changed',
    )

  @m_rowWrapPolicy.GET
  def _getM_rowWrapPolicy(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant
    qdesigner_internal::LayoutProperties::m_rowWrapPolicy' in place: what it
    gives stands for the member itself, and a change made through it changes
    this qdesigner_internal::LayoutProperties. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVariant
    #      qdesigner_internal::LayoutProperties::m_rowWrapPolicy
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal16LayoutProperties15m_rowWrapPolicy',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @m_labelAlignmentChanged.GET
  def _getM_labelAlignmentChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    qdesigner_internal::LayoutProperties::m_labelAlignmentChanged'.
    """
    #  reads the data member bool
    #      qdesigner_internal::LayoutProperties::m_labelAlignmentChanged
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal16LayoutProperties23m_labelAlignmen'
        'tChanged',
    )

  @m_labelAlignment.GET
  def _getM_labelAlignment(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant
    qdesigner_internal::LayoutProperties::m_labelAlignment' in place: what it
    gives stands for the member itself, and a change made through it changes
    this qdesigner_internal::LayoutProperties. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVariant
    #      qdesigner_internal::LayoutProperties::m_labelAlignment
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal16LayoutProperties16m_labelAlignmen'
        't',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @m_formAlignmentChanged.GET
  def _getM_formAlignmentChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    qdesigner_internal::LayoutProperties::m_formAlignmentChanged'.
    """
    #  reads the data member bool
    #      qdesigner_internal::LayoutProperties::m_formAlignmentChanged
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal16LayoutProperties22m_formAlignment'
        'Changed',
    )

  @m_formAlignment.GET
  def _getM_formAlignment(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant
    qdesigner_internal::LayoutProperties::m_formAlignment' in place: what it
    gives stands for the member itself, and a change made through it changes
    this qdesigner_internal::LayoutProperties. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVariant
    #      qdesigner_internal::LayoutProperties::m_formAlignment
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal16LayoutProperties15m_formAlignment',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @m_boxStretchChanged.GET
  def _getM_boxStretchChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    qdesigner_internal::LayoutProperties::m_boxStretchChanged'.
    """
    #  reads the data member bool
    #      qdesigner_internal::LayoutProperties::m_boxStretchChanged
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal16LayoutProperties19m_boxStretchCha'
        'nged',
    )

  @m_boxStretch.GET
  def _getM_boxStretch(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant
    qdesigner_internal::LayoutProperties::m_boxStretch' in place: what it
    gives stands for the member itself, and a change made through it changes
    this qdesigner_internal::LayoutProperties. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVariant
    #      qdesigner_internal::LayoutProperties::m_boxStretch
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal16LayoutProperties12m_boxStretch',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @m_gridRowStretchChanged.GET
  def _getM_gridRowStretchChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    qdesigner_internal::LayoutProperties::m_gridRowStretchChanged'.
    """
    #  reads the data member bool
    #      qdesigner_internal::LayoutProperties::m_gridRowStretchChanged
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal16LayoutProperties23m_gridRowStretc'
        'hChanged',
    )

  @m_gridRowStretch.GET
  def _getM_gridRowStretch(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant
    qdesigner_internal::LayoutProperties::m_gridRowStretch' in place: what it
    gives stands for the member itself, and a change made through it changes
    this qdesigner_internal::LayoutProperties. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVariant
    #      qdesigner_internal::LayoutProperties::m_gridRowStretch
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal16LayoutProperties16m_gridRowStretc'
        'h',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @m_gridColumnStretchChanged.GET
  def _getM_gridColumnStretchChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    qdesigner_internal::LayoutProperties::m_gridColumnStretchChanged'.
    """
    #  reads the data member bool
    #      qdesigner_internal::LayoutProperties::m_gridColumnStretchChanged
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal16LayoutProperties26m_gridColumnStr'
        'etchChanged',
    )

  @m_gridColumnStretch.GET
  def _getM_gridColumnStretch(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant
    qdesigner_internal::LayoutProperties::m_gridColumnStretch' in place: what
    it gives stands for the member itself, and a change made through it
    changes this qdesigner_internal::LayoutProperties. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVariant
    #      qdesigner_internal::LayoutProperties::m_gridColumnStretch
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal16LayoutProperties19m_gridColumnStr'
        'etch',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @m_gridRowMinimumHeightChanged.GET
  def _getM_gridRowMinimumHeightChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    qdesigner_internal::LayoutProperties::m_gridRowMinimumHeightChanged'.
    """
    #  reads the data member bool qdesigner_internal::LayoutProperties::
    #      m_gridRowMinimumHeightChanged
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal16LayoutProperties29m_gridRowMinimu'
        'mHeightChanged',
    )

  @m_gridRowMinimumHeight.GET
  def _getM_gridRowMinimumHeight(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant
    qdesigner_internal::LayoutProperties::m_gridRowMinimumHeight' in place:
    what it gives stands for the member itself, and a change made through it
    changes this qdesigner_internal::LayoutProperties. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVariant
    #      qdesigner_internal::LayoutProperties::m_gridRowMinimumHeight
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal16LayoutProperties22m_gridRowMinimu'
        'mHeight',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @m_gridColumnMinimumWidthChanged.GET
  def _getM_gridColumnMinimumWidthChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    qdesigner_internal::LayoutProperties::m_gridColumnMinimumWidthChanged'.
    """
    #  reads the data member bool qdesigner_internal::LayoutProperties::
    #      m_gridColumnMinimumWidthChanged
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal16LayoutProperties31m_gridColumnMin'
        'imumWidthChanged',
    )

  @m_gridColumnMinimumWidth.GET
  def _getM_gridColumnMinimumWidth(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant
    qdesigner_internal::LayoutProperties::m_gridColumnMinimumWidth' in place:
    what it gives stands for the member itself, and a change made through it
    changes this qdesigner_internal::LayoutProperties. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVariant
    #      qdesigner_internal::LayoutProperties::m_gridColumnMinimumWidth
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal16LayoutProperties24m_gridColumnMin'
        'imumWidth',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @overload(QDesignerFormEditorInterface, QLayout)
  @overload(QDesignerFormEditorInterface, NoneType)
  @overload(NoneType, QLayout)
  @overload(NoneType, NoneType)
  @overload(QDesignerFormEditorInterface, QLayout, int)
  @overload(QDesignerFormEditorInterface, NoneType, int)
  @overload(NoneType, QLayout, int)
  @overload(NoneType, NoneType, int)
  @overload(QDesignerFormEditorInterface, QLayout, int, bool)
  @overload(QDesignerFormEditorInterface, NoneType, int, bool)
  @overload(NoneType, QLayout, int, bool)
  @overload(NoneType, NoneType, int, bool)
  def toPropertySheet(
      self,
      core: Optional[QDesignerFormEditorInterface],
      l: Optional[QLayout],
      mask: int = 1048575,
      applyChanged: bool = True,
  ) -> int:
    """
    Calls Qt's 'int
    qdesigner_internal::LayoutProperties::toPropertySheet(const
    QDesignerFormEditorInterface *core, QLayout *l, int mask, bool
    applyChanged) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-layoutproperties.html

    Parameters
    ----------

    core : Optional[QDesignerFormEditorInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    l : Optional[QLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mask : int
      Passed on as it is. May be left out, as in Qt: it is then 1048575.

    applyChanged : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  int qdesigner_internal::LayoutProperties::toPropertySheet(const
    #      QDesignerFormEditorInterface *core, QLayout *l, int mask, bool
    #      applyChanged) const
    return self.uglySide.call(
        'ritual_ZNK18qdesigner_internal16LayoutProperties15toPropertySheetE'
        'PK28QDesignerFormEditorInterfaceP7QLayoutib',
        self._addressOf(core), self._addressOf(l), mask, applyChanged,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_objectName.SET
  def _setM_objectName(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    qdesigner_internal::LayoutProperties::m_objectName'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_objectName', value, QVariant)
    #  writes the data member QVariant
    #      qdesigner_internal::LayoutProperties::m_objectName
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16LayoutProperties12m_objectName',
        self._valueOf(value),
    )

  @m_objectNameChanged.SET
  def _setM_objectNameChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    qdesigner_internal::LayoutProperties::m_objectNameChanged'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_objectNameChanged', value, bool)
    #  writes the data member bool
    #      qdesigner_internal::LayoutProperties::m_objectNameChanged
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16LayoutProperties19m_objectNameCha'
        'nged',
        value,
    )

  @m_sizeConstraint.SET
  def _setM_sizeConstraint(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    qdesigner_internal::LayoutProperties::m_sizeConstraint'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_sizeConstraint', value, QVariant)
    #  writes the data member QVariant
    #      qdesigner_internal::LayoutProperties::m_sizeConstraint
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16LayoutProperties16m_sizeConstrain'
        't',
        self._valueOf(value),
    )

  @m_sizeConstraintChanged.SET
  def _setM_sizeConstraintChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    qdesigner_internal::LayoutProperties::m_sizeConstraintChanged'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_sizeConstraintChanged', value, bool)
    #  writes the data member bool
    #      qdesigner_internal::LayoutProperties::m_sizeConstraintChanged
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16LayoutProperties23m_sizeConstrain'
        'tChanged',
        value,
    )

  @m_fieldGrowthPolicyChanged.SET
  def _setM_fieldGrowthPolicyChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    qdesigner_internal::LayoutProperties::m_fieldGrowthPolicyChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_fieldGrowthPolicyChanged', value, bool)
    #  writes the data member bool
    #      qdesigner_internal::LayoutProperties::m_fieldGrowthPolicyChanged
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16LayoutProperties26m_fieldGrowthPo'
        'licyChanged',
        value,
    )

  @m_fieldGrowthPolicy.SET
  def _setM_fieldGrowthPolicy(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    qdesigner_internal::LayoutProperties::m_fieldGrowthPolicy'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_fieldGrowthPolicy', value, QVariant)
    #  writes the data member QVariant
    #      qdesigner_internal::LayoutProperties::m_fieldGrowthPolicy
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16LayoutProperties19m_fieldGrowthPo'
        'licy',
        self._valueOf(value),
    )

  @m_rowWrapPolicyChanged.SET
  def _setM_rowWrapPolicyChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    qdesigner_internal::LayoutProperties::m_rowWrapPolicyChanged'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_rowWrapPolicyChanged', value, bool)
    #  writes the data member bool
    #      qdesigner_internal::LayoutProperties::m_rowWrapPolicyChanged
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16LayoutProperties22m_rowWrapPolicy'
        'Changed',
        value,
    )

  @m_rowWrapPolicy.SET
  def _setM_rowWrapPolicy(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    qdesigner_internal::LayoutProperties::m_rowWrapPolicy'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_rowWrapPolicy', value, QVariant)
    #  writes the data member QVariant
    #      qdesigner_internal::LayoutProperties::m_rowWrapPolicy
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16LayoutProperties15m_rowWrapPolicy',
        self._valueOf(value),
    )

  @m_labelAlignmentChanged.SET
  def _setM_labelAlignmentChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    qdesigner_internal::LayoutProperties::m_labelAlignmentChanged'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_labelAlignmentChanged', value, bool)
    #  writes the data member bool
    #      qdesigner_internal::LayoutProperties::m_labelAlignmentChanged
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16LayoutProperties23m_labelAlignmen'
        'tChanged',
        value,
    )

  @m_labelAlignment.SET
  def _setM_labelAlignment(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    qdesigner_internal::LayoutProperties::m_labelAlignment'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_labelAlignment', value, QVariant)
    #  writes the data member QVariant
    #      qdesigner_internal::LayoutProperties::m_labelAlignment
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16LayoutProperties16m_labelAlignmen'
        't',
        self._valueOf(value),
    )

  @m_formAlignmentChanged.SET
  def _setM_formAlignmentChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    qdesigner_internal::LayoutProperties::m_formAlignmentChanged'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_formAlignmentChanged', value, bool)
    #  writes the data member bool
    #      qdesigner_internal::LayoutProperties::m_formAlignmentChanged
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16LayoutProperties22m_formAlignment'
        'Changed',
        value,
    )

  @m_formAlignment.SET
  def _setM_formAlignment(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    qdesigner_internal::LayoutProperties::m_formAlignment'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_formAlignment', value, QVariant)
    #  writes the data member QVariant
    #      qdesigner_internal::LayoutProperties::m_formAlignment
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16LayoutProperties15m_formAlignment',
        self._valueOf(value),
    )

  @m_boxStretchChanged.SET
  def _setM_boxStretchChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    qdesigner_internal::LayoutProperties::m_boxStretchChanged'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_boxStretchChanged', value, bool)
    #  writes the data member bool
    #      qdesigner_internal::LayoutProperties::m_boxStretchChanged
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16LayoutProperties19m_boxStretchCha'
        'nged',
        value,
    )

  @m_boxStretch.SET
  def _setM_boxStretch(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    qdesigner_internal::LayoutProperties::m_boxStretch'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_boxStretch', value, QVariant)
    #  writes the data member QVariant
    #      qdesigner_internal::LayoutProperties::m_boxStretch
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16LayoutProperties12m_boxStretch',
        self._valueOf(value),
    )

  @m_gridRowStretchChanged.SET
  def _setM_gridRowStretchChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    qdesigner_internal::LayoutProperties::m_gridRowStretchChanged'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_gridRowStretchChanged', value, bool)
    #  writes the data member bool
    #      qdesigner_internal::LayoutProperties::m_gridRowStretchChanged
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16LayoutProperties23m_gridRowStretc'
        'hChanged',
        value,
    )

  @m_gridRowStretch.SET
  def _setM_gridRowStretch(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    qdesigner_internal::LayoutProperties::m_gridRowStretch'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_gridRowStretch', value, QVariant)
    #  writes the data member QVariant
    #      qdesigner_internal::LayoutProperties::m_gridRowStretch
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16LayoutProperties16m_gridRowStretc'
        'h',
        self._valueOf(value),
    )

  @m_gridColumnStretchChanged.SET
  def _setM_gridColumnStretchChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    qdesigner_internal::LayoutProperties::m_gridColumnStretchChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_gridColumnStretchChanged', value, bool)
    #  writes the data member bool
    #      qdesigner_internal::LayoutProperties::m_gridColumnStretchChanged
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16LayoutProperties26m_gridColumnStr'
        'etchChanged',
        value,
    )

  @m_gridColumnStretch.SET
  def _setM_gridColumnStretch(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    qdesigner_internal::LayoutProperties::m_gridColumnStretch'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_gridColumnStretch', value, QVariant)
    #  writes the data member QVariant
    #      qdesigner_internal::LayoutProperties::m_gridColumnStretch
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16LayoutProperties19m_gridColumnStr'
        'etch',
        self._valueOf(value),
    )

  @m_gridRowMinimumHeightChanged.SET
  def _setM_gridRowMinimumHeightChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    qdesigner_internal::LayoutProperties::m_gridRowMinimumHeightChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_gridRowMinimumHeightChanged', value, bool)
    #  writes the data member bool qdesigner_internal::LayoutProperties::
    #      m_gridRowMinimumHeightChanged
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16LayoutProperties29m_gridRowMinimu'
        'mHeightChanged',
        value,
    )

  @m_gridRowMinimumHeight.SET
  def _setM_gridRowMinimumHeight(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    qdesigner_internal::LayoutProperties::m_gridRowMinimumHeight'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_gridRowMinimumHeight', value, QVariant)
    #  writes the data member QVariant
    #      qdesigner_internal::LayoutProperties::m_gridRowMinimumHeight
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16LayoutProperties22m_gridRowMinimu'
        'mHeight',
        self._valueOf(value),
    )

  @m_gridColumnMinimumWidthChanged.SET
  def _setM_gridColumnMinimumWidthChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    qdesigner_internal::LayoutProperties::m_gridColumnMinimumWidthChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_gridColumnMinimumWidthChanged', value, bool)
    #  writes the data member bool qdesigner_internal::LayoutProperties::
    #      m_gridColumnMinimumWidthChanged
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16LayoutProperties31m_gridColumnMin'
        'imumWidthChanged',
        value,
    )

  @m_gridColumnMinimumWidth.SET
  def _setM_gridColumnMinimumWidth(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    qdesigner_internal::LayoutProperties::m_gridColumnMinimumWidth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_gridColumnMinimumWidth', value, QVariant)
    #  writes the data member QVariant
    #      qdesigner_internal::LayoutProperties::m_gridColumnMinimumWidth
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16LayoutProperties24m_gridColumnMin'
        'imumWidth',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> LayoutProperties:
    """
    Gives a new qdesigner_internal::LayoutProperties made by Qt's copy
    constructor: a C++ qdesigner_internal::LayoutProperties of its own, which
    Python owns, holding what this one holds.
    """
    return LayoutProperties(self)

  def __deepcopy__(self, memo: dict) -> LayoutProperties:
    """As '__copy__': C++ copies a qdesigner_internal::LayoutProperties whole."""
    return LayoutProperties(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::LayoutProperties::LayoutProperties()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-layoutproperties.html
    """
    #  qdesigner_internal::LayoutProperties::LayoutProperties()
    self._noteCreation(LayoutProperties, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN18qdesigner_internal16LayoutPropertiesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: LayoutProperties) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::LayoutProperties::LayoutProperties(const
    qdesigner_internal::LayoutProperties &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-layoutproperties.html

    Parameters
    ----------

    other : LayoutProperties
      Passed on as a value: Qt reads the C++
      qdesigner_internal::LayoutProperties, which stays Python's own.
    """
    #  qdesigner_internal::LayoutProperties::LayoutProperties(const
    #      qdesigner_internal::LayoutProperties &other)
    self._noteCreation(LayoutProperties, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal16LayoutPropertiesC1ERKS0_',
        self._valueOf(other),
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

  def clear(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::LayoutProperties::clear()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-layoutproperties.html#clear
    """
    #  void qdesigner_internal::LayoutProperties::clear()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal16LayoutProperties5clearEv',
    )

  @overload(QDesignerFormEditorInterface, QLayout)
  @overload(QDesignerFormEditorInterface, NoneType)
  @overload(NoneType, QLayout)
  @overload(NoneType, NoneType)
  @overload(QDesignerFormEditorInterface, QLayout, int)
  @overload(QDesignerFormEditorInterface, NoneType, int)
  @overload(NoneType, QLayout, int)
  @overload(NoneType, NoneType, int)
  def fromPropertySheet(
      self,
      core: Optional[QDesignerFormEditorInterface],
      l: Optional[QLayout],
      mask: int = 1048575,
  ) -> int:
    """
    Calls Qt's 'int
    qdesigner_internal::LayoutProperties::fromPropertySheet(const
    QDesignerFormEditorInterface *core, QLayout *l, int mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-layoutproperties.html

    Parameters
    ----------

    core : Optional[QDesignerFormEditorInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    l : Optional[QLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mask : int
      Passed on as it is. May be left out, as in Qt: it is then 1048575.
    """
    #  int qdesigner_internal::LayoutProperties::fromPropertySheet(const
    #      QDesignerFormEditorInterface *core, QLayout *l, int mask)
    return self.uglySide.call(
        'ritual_ZN18qdesigner_internal16LayoutProperties17fromPropertySheet'
        'EPK28QDesignerFormEditorInterfaceP7QLayouti',
        self._addressOf(core), self._addressOf(l), mask,
    )
