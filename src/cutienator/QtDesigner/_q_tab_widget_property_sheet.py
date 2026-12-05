"""
QTabWidgetPropertySheet binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qdesigner_tabwidget_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QTabWidgetPropertySheet to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from . import QDesignerPropertySheet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QVariant
  from ..QtWidgets import QTabWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTabWidget = WAIT['QTabWidget']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTabWidgetPropertySheet(QDesignerPropertySheet):
  """
  The cute side of Qt's QTabWidgetPropertySheet: a plain Python object
  standing in front of one C++ QTabWidgetPropertySheet.

  It is built on the cute 'QDesignerPropertySheet', as Qt's
  QTabWidgetPropertySheet is built on Qt's QDesignerPropertySheet, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QTabWidgetPropertySheet that has a ritual and that
  Python can call so far, 6 names in all: 'setProperty', 'property', 'reset',
  'isEnabled', 'checkProperty', 'tabWidgetPropertyFromName'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QTabWidgetPropertySheet that Python can read are attributes, 1 in all:
  'm_tabWidget'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QTabWidgetPropertySheet is created at the first use, not by
    'QTabWidgetPropertySheet(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QTabWidgetPropertySheet.
  - Qt tells when it has removed the C++ QTabWidgetPropertySheet. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QTabWidgetPropertySheet, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class TabWidgetProperty(CuteNum):
    """
    The enum 'QTabWidgetPropertySheet::TabWidgetProperty' of Qt, with the 6
    names Qt gives in it.
    """

    PropertyCurrentTabText = Kee[int](0)
    PropertyCurrentTabName = Kee[int](1)
    PropertyCurrentTabIcon = Kee[int](2)
    PropertyCurrentTabToolTip = Kee[int](3)
    PropertyCurrentTabWhatsThis = Kee[int](4)
    PropertyTabWidgetNone = Kee[int](5)

  #  The classes Qt writes inside QTabWidgetPropertySheet, each a class in
  #  here as in C++.

  class PageData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QTabWidgetPropertySheet::PageData: a plain Python
    object standing in front of one C++ QTabWidgetPropertySheet::PageData.

    C++ hands a QTabWidgetPropertySheet::PageData around as a copy, so every
    C++ QTabWidgetPropertySheet::PageData behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QTabWidgetPropertySheet::PageData yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QTabWidgetPropertySheet::PageData that Python can read are attributes, 4
    in all: 'text', 'tooltip', 'whatsthis', 'icon'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QTabWidgetPropertySheet::PageData::~PageData()': the destructor:
      Python removes its C++ QTabWidgetPropertySheet::PageData by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QTabWidgetPropertySheet::PageData is created at the first use,
      not by 'QTabWidgetPropertySheet::PageData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QTabWidgetPropertySheet::PageData back gives a copy
      the ritual made for Python, in a new cute
      QTabWidgetPropertySheet::PageData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QTabWidgetPropertySheet::PageData'

    #  Qt's '~QTabWidgetPropertySheet::PageData()'. Naming it makes this a
    #  value class: Python owns every C++ QTabWidgetPropertySheet::PageData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN23QTabWidgetPropertySheet8PageDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QTabWidgetPropertySheet::PageData, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    text = Field()
    tooltip = Field()
    whatsthis = Field()
    icon = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @text.GET
    def _getText(self) -> qdesigner_internal.PropertySheetStringValue:
      """
      Reads Qt's data member 'qdesigner_internal::PropertySheetStringValue
      QTabWidgetPropertySheet::PageData::text' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QTabWidgetPropertySheet::PageData. It keeps this object alive while it
      is held.
      """
      #  reads the data member qdesigner_internal::PropertySheetStringValue
      #      QTabWidgetPropertySheet::PageData::text
      address = self.uglySide.call(
          'ritual_get_23QTabWidgetPropertySheet8PageData4text',
      )
      return qdesigner_internal.PropertySheetStringValue._cuteInside(address, self)

    @tooltip.GET
    def _getTooltip(self) -> qdesigner_internal.PropertySheetStringValue:
      """
      Reads Qt's data member 'qdesigner_internal::PropertySheetStringValue
      QTabWidgetPropertySheet::PageData::tooltip' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QTabWidgetPropertySheet::PageData. It keeps this object alive while it
      is held.
      """
      #  reads the data member qdesigner_internal::PropertySheetStringValue
      #      QTabWidgetPropertySheet::PageData::tooltip
      address = self.uglySide.call(
          'ritual_get_23QTabWidgetPropertySheet8PageData7tooltip',
      )
      return qdesigner_internal.PropertySheetStringValue._cuteInside(address, self)

    @whatsthis.GET
    def _getWhatsthis(self) -> qdesigner_internal.PropertySheetStringValue:
      """
      Reads Qt's data member 'qdesigner_internal::PropertySheetStringValue
      QTabWidgetPropertySheet::PageData::whatsthis' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QTabWidgetPropertySheet::PageData. It keeps this object alive while it
      is held.
      """
      #  reads the data member qdesigner_internal::PropertySheetStringValue
      #      QTabWidgetPropertySheet::PageData::whatsthis
      address = self.uglySide.call(
          'ritual_get_23QTabWidgetPropertySheet8PageData9whatsthis',
      )
      return qdesigner_internal.PropertySheetStringValue._cuteInside(address, self)

    @icon.GET
    def _getIcon(self) -> qdesigner_internal.PropertySheetIconValue:
      """
      Reads Qt's data member 'qdesigner_internal::PropertySheetIconValue
      QTabWidgetPropertySheet::PageData::icon' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QTabWidgetPropertySheet::PageData. It keeps this object alive while it
      is held.
      """
      #  reads the data member qdesigner_internal::PropertySheetIconValue
      #      QTabWidgetPropertySheet::PageData::icon
      address = self.uglySide.call(
          'ritual_get_23QTabWidgetPropertySheet8PageData4icon',
      )
      return qdesigner_internal.PropertySheetIconValue._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @text.SET
    def _setText(
        self,
        value: qdesigner_internal.PropertySheetStringValue,
    ) -> None:
      """
      Writes Qt's data member 'qdesigner_internal::PropertySheetStringValue
      QTabWidgetPropertySheet::PageData::text'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, qdesigner_internal.PropertySheetStringValue):
        raise TypeException(
            'text', value, qdesigner_internal.PropertySheetStringValue)
      #  writes the data member qdesigner_internal::PropertySheetStringValue
      #      QTabWidgetPropertySheet::PageData::text
      self.uglySide.call(
          'ritual_set_23QTabWidgetPropertySheet8PageData4text',
          self._valueOf(value),
      )

    @tooltip.SET
    def _setTooltip(
        self,
        value: qdesigner_internal.PropertySheetStringValue,
    ) -> None:
      """
      Writes Qt's data member 'qdesigner_internal::PropertySheetStringValue
      QTabWidgetPropertySheet::PageData::tooltip'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, qdesigner_internal.PropertySheetStringValue):
        raise TypeException(
            'tooltip', value, qdesigner_internal.PropertySheetStringValue)
      #  writes the data member qdesigner_internal::PropertySheetStringValue
      #      QTabWidgetPropertySheet::PageData::tooltip
      self.uglySide.call(
          'ritual_set_23QTabWidgetPropertySheet8PageData7tooltip',
          self._valueOf(value),
      )

    @whatsthis.SET
    def _setWhatsthis(
        self,
        value: qdesigner_internal.PropertySheetStringValue,
    ) -> None:
      """
      Writes Qt's data member 'qdesigner_internal::PropertySheetStringValue
      QTabWidgetPropertySheet::PageData::whatsthis'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, qdesigner_internal.PropertySheetStringValue):
        raise TypeException(
            'whatsthis', value, qdesigner_internal.PropertySheetStringValue)
      #  writes the data member qdesigner_internal::PropertySheetStringValue
      #      QTabWidgetPropertySheet::PageData::whatsthis
      self.uglySide.call(
          'ritual_set_23QTabWidgetPropertySheet8PageData9whatsthis',
          self._valueOf(value),
      )

    @icon.SET
    def _setIcon(
        self,
        value: qdesigner_internal.PropertySheetIconValue,
    ) -> None:
      """
      Writes Qt's data member 'qdesigner_internal::PropertySheetIconValue
      QTabWidgetPropertySheet::PageData::icon'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, qdesigner_internal.PropertySheetIconValue):
        raise TypeException(
            'icon', value, qdesigner_internal.PropertySheetIconValue)
      #  writes the data member qdesigner_internal::PropertySheetIconValue
      #      QTabWidgetPropertySheet::PageData::icon
      self.uglySide.call(
          'ritual_set_23QTabWidgetPropertySheet8PageData4icon',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PageData:
      """
      Gives a new QTabWidgetPropertySheet::PageData made by Qt's copy
      constructor: a C++ QTabWidgetPropertySheet::PageData of its own, which
      Python owns, holding what this one holds.
      """
      return QTabWidgetPropertySheet.PageData(self)

    def __deepcopy__(self, memo: dict) -> PageData:
      """As '__copy__': C++ copies a QTabWidgetPropertySheet::PageData whole."""
      return QTabWidgetPropertySheet.PageData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QTabWidgetPropertySheet::PageData::PageData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtabwidgetpropertysheet-pagedata.html#PageData
      """
      #  QTabWidgetPropertySheet::PageData::PageData()
      self._noteCreation(
          QTabWidgetPropertySheet.PageData, lambda: Rituals.callFrom(
              'QtDesigner',
              'ritual_ZN23QTabWidgetPropertySheet8PageDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QTabWidgetPropertySheet.PageData) -> None:
      """
      Notes what was given, for Qt's
      'QTabWidgetPropertySheet::PageData::PageData(const
      QTabWidgetPropertySheet::PageData &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtabwidgetpropertysheet-pagedata.html#PageData

      Parameters
      ----------

      other : QTabWidgetPropertySheet.PageData
        Passed on as a value: Qt reads the C++
        QTabWidgetPropertySheet::PageData, which stays Python's own.
      """
      #  QTabWidgetPropertySheet::PageData::PageData(const
      #      QTabWidgetPropertySheet::PageData &other)
      self._noteCreation(
          QTabWidgetPropertySheet.PageData, lambda: Rituals.callFrom(
              'QtDesigner',
              'ritual_ZN23QTabWidgetPropertySheet8PageDataC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  def checkProperty(propertyName: str) -> bool:
    """
    Calls Qt's 'bool QTabWidgetPropertySheet::checkProperty(const QString
    &propertyName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabwidgetpropertysheet.html#checkProperty

    Parameters
    ----------

    propertyName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QTabWidgetPropertySheet::checkProperty(const QString
    #      &propertyName)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN23QTabWidgetPropertySheet13checkPropertyERK7QString',
        propertyName,
    )

  @staticmethod
  @overload(str)
  def tabWidgetPropertyFromName(name: str) -> TabWidgetProperty:
    """
    Calls Qt's 'TabWidgetProperty
    QTabWidgetPropertySheet::tabWidgetPropertyFromName(const QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabwidgetpropertysheet.html

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    TabWidgetProperty
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'TabWidgetProperty(number)' gives.
    """
    #  TabWidgetProperty
    #      QTabWidgetPropertySheet::tabWidgetPropertyFromName(const QString
    #      &name)
    return QTabWidgetPropertySheet.TabWidgetProperty(Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN23QTabWidgetPropertySheet25tabWidgetPropertyFromNameERK7Q'
        'String',
        name,
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTabWidgetPropertySheet'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTabWidgetPropertySheet, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_tabWidget = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_tabWidget.GET
  def _getM_tabWidget(self) -> Optional[QTabWidget]:
    """
    Reads Qt's data member 'QTabWidget *
    QTabWidgetPropertySheet::m_tabWidget'.
    """
    #  reads the data member QTabWidget *
    #      QTabWidgetPropertySheet::m_tabWidget
    address = self.uglySide.call(
        'ritual_get_23QTabWidgetPropertySheet11m_tabWidget',
    )
    from ..QtWidgets import QTabWidget
    return QTabWidget._cuteAt(address)

  @overload(int)
  def property(self, index: int) -> QVariant:
    """
    Calls Qt's 'QVariant QTabWidgetPropertySheet::property(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabwidgetpropertysheet.html#property

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QTabWidgetPropertySheet::property(int index) const
    ritual = 'ritual_ZNK23QTabWidgetPropertySheet8propertyEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK23QTabWidgetPropertySheet8propertyEi'
    address = self.uglySide.call(ritual, index)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(int)
  def isEnabled(self, index: int) -> bool:
    """
    Calls Qt's 'bool QTabWidgetPropertySheet::isEnabled(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabwidgetpropertysheet.html#isEnabled

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  bool QTabWidgetPropertySheet::isEnabled(int index) const
    ritual = 'ritual_ZNK23QTabWidgetPropertySheet9isEnabledEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK23QTabWidgetPropertySheet9isEnabledEi'
    return self.uglySide.call(ritual, index)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_tabWidget.SET
  def _setM_tabWidget(self, value: QTabWidget) -> None:
    """
    Writes Qt's data member 'QTabWidget *
    QTabWidgetPropertySheet::m_tabWidget'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtWidgets import QTabWidget
    if not isinstance(value, (QTabWidget, NoneType)):
      raise TypeException('m_tabWidget', value, QTabWidget, NoneType)
    #  writes the data member QTabWidget *
    #      QTabWidgetPropertySheet::m_tabWidget
    self.uglySide.call(
        'ritual_set_23QTabWidgetPropertySheet11m_tabWidget',
        self._addressOf(value),
    )

  @overload(int, QVariant)
  def setProperty(self, index: int, value: QVariant) -> None:
    """
    Calls Qt's 'void QTabWidgetPropertySheet::setProperty(int index, const
    QVariant &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabwidgetpropertysheet.html#setProperty

    Parameters
    ----------

    index : int
      Passed on as it is.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QTabWidgetPropertySheet::setProperty(int index, const QVariant
    #      &value)
    ritual = 'ritual_ZN23QTabWidgetPropertySheet11setPropertyEiRK8QVariant'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QTabWidgetPropertySheet11setPropertyEiRK8QVariant')
    self.uglySide.call(ritual, index, self._valueOf(value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QTabWidget)
  @overload(NoneType)
  @overload(QTabWidget, QObject)
  @overload(QTabWidget, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      object: Optional[QTabWidget],
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QTabWidgetPropertySheet::QTabWidgetPropertySheet(QTabWidget *object,
    QObject *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabwidgetpropertysheet.html

    Parameters
    ----------

    object : Optional[QTabWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QTabWidgetPropertySheet::QTabWidgetPropertySheet(QTabWidget *object,
    #      QObject *parent)
    self._noteCreation(QTabWidgetPropertySheet, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN23QTabWidgetPropertySheetC1EP10QTabWidgetP7QObject',
        self._addressOf(object), self._addressOf(parent, 'QObject'),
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

  @overload(int)
  def reset(self, index: int) -> bool:
    """
    Calls Qt's 'bool QTabWidgetPropertySheet::reset(int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qtabwidgetpropertysheet.html#reset

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  bool QTabWidgetPropertySheet::reset(int index)
    ritual = 'ritual_ZN23QTabWidgetPropertySheet5resetEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QTabWidgetPropertySheet5resetEi'
    return self.uglySide.call(ritual, index)
