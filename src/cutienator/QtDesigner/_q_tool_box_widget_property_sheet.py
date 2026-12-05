"""
QToolBoxWidgetPropertySheet binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qdesigner_toolbox_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QToolBoxWidgetPropertySheet to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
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
  from ..QtWidgets import QToolBox
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QToolBox = WAIT['QToolBox']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QToolBoxWidgetPropertySheet(QDesignerPropertySheet):
  """
  The cute side of Qt's QToolBoxWidgetPropertySheet: a plain Python object
  standing in front of one C++ QToolBoxWidgetPropertySheet.

  It is built on the cute 'QDesignerPropertySheet', as Qt's
  QToolBoxWidgetPropertySheet is built on Qt's QDesignerPropertySheet, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QToolBoxWidgetPropertySheet that has a ritual and
  that Python can call so far, 6 names in all: 'setProperty', 'property',
  'reset', 'isEnabled', 'checkProperty', 'toolBoxPropertyFromName'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QToolBoxWidgetPropertySheet that Python can read are attributes, 1 in all:
  'm_toolBox'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QToolBoxWidgetPropertySheet is created at the first use, not by
    'QToolBoxWidgetPropertySheet(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QToolBoxWidgetPropertySheet.
  - Qt tells when it has removed the C++ QToolBoxWidgetPropertySheet. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QToolBoxWidgetPropertySheet, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class ToolBoxProperty(CuteNum):
    """
    The enum 'QToolBoxWidgetPropertySheet::ToolBoxProperty' of Qt, with the 6
    names Qt gives in it.
    """

    PropertyCurrentItemText = Kee[int](0)
    PropertyCurrentItemName = Kee[int](1)
    PropertyCurrentItemIcon = Kee[int](2)
    PropertyCurrentItemToolTip = Kee[int](3)
    PropertyTabSpacing = Kee[int](4)
    PropertyToolBoxNone = Kee[int](5)

  #  The classes Qt writes inside QToolBoxWidgetPropertySheet, each a class
  #  in here as in C++.

  class PageData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QToolBoxWidgetPropertySheet::PageData: a plain
    Python object standing in front of one C++
    QToolBoxWidgetPropertySheet::PageData.

    C++ hands a QToolBoxWidgetPropertySheet::PageData around as a copy, so
    every C++ QToolBoxWidgetPropertySheet::PageData behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QToolBoxWidgetPropertySheet::PageData yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QToolBoxWidgetPropertySheet::PageData that Python can read are
    attributes, 3 in all: 'text', 'tooltip', 'icon'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QToolBoxWidgetPropertySheet::PageData::~PageData()': the
      destructor: Python removes its C++
      QToolBoxWidgetPropertySheet::PageData by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QToolBoxWidgetPropertySheet::PageData is created at the first
      use, not by 'QToolBoxWidgetPropertySheet::PageData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QToolBoxWidgetPropertySheet::PageData back gives a
      copy the ritual made for Python, in a new cute
      QToolBoxWidgetPropertySheet::PageData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QToolBoxWidgetPropertySheet::PageData'

    #  Qt's '~QToolBoxWidgetPropertySheet::PageData()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QToolBoxWidgetPropertySheet::PageData behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN27QToolBoxWidgetPropertySheet8PageDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QToolBoxWidgetPropertySheet::PageData, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    text = Field()
    tooltip = Field()
    icon = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @text.GET
    def _getText(self) -> qdesigner_internal.PropertySheetStringValue:
      """
      Reads Qt's data member 'qdesigner_internal::PropertySheetStringValue
      QToolBoxWidgetPropertySheet::PageData::text' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QToolBoxWidgetPropertySheet::PageData. It keeps this object alive while
      it is held.
      """
      #  reads the data member qdesigner_internal::PropertySheetStringValue
      #      QToolBoxWidgetPropertySheet::PageData::text
      address = self.uglySide.call(
          'ritual_get_27QToolBoxWidgetPropertySheet8PageData4text',
      )
      return qdesigner_internal.PropertySheetStringValue._cuteInside(address, self)

    @tooltip.GET
    def _getTooltip(self) -> qdesigner_internal.PropertySheetStringValue:
      """
      Reads Qt's data member 'qdesigner_internal::PropertySheetStringValue
      QToolBoxWidgetPropertySheet::PageData::tooltip' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QToolBoxWidgetPropertySheet::PageData. It keeps this object alive while
      it is held.
      """
      #  reads the data member qdesigner_internal::PropertySheetStringValue
      #      QToolBoxWidgetPropertySheet::PageData::tooltip
      address = self.uglySide.call(
          'ritual_get_27QToolBoxWidgetPropertySheet8PageData7tooltip',
      )
      return qdesigner_internal.PropertySheetStringValue._cuteInside(address, self)

    @icon.GET
    def _getIcon(self) -> qdesigner_internal.PropertySheetIconValue:
      """
      Reads Qt's data member 'qdesigner_internal::PropertySheetIconValue
      QToolBoxWidgetPropertySheet::PageData::icon' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QToolBoxWidgetPropertySheet::PageData. It keeps this object alive while
      it is held.
      """
      #  reads the data member qdesigner_internal::PropertySheetIconValue
      #      QToolBoxWidgetPropertySheet::PageData::icon
      address = self.uglySide.call(
          'ritual_get_27QToolBoxWidgetPropertySheet8PageData4icon',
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
      QToolBoxWidgetPropertySheet::PageData::text'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, qdesigner_internal.PropertySheetStringValue):
        raise TypeException(
            'text', value, qdesigner_internal.PropertySheetStringValue)
      #  writes the data member qdesigner_internal::PropertySheetStringValue
      #      QToolBoxWidgetPropertySheet::PageData::text
      self.uglySide.call(
          'ritual_set_27QToolBoxWidgetPropertySheet8PageData4text',
          self._valueOf(value),
      )

    @tooltip.SET
    def _setTooltip(
        self,
        value: qdesigner_internal.PropertySheetStringValue,
    ) -> None:
      """
      Writes Qt's data member 'qdesigner_internal::PropertySheetStringValue
      QToolBoxWidgetPropertySheet::PageData::tooltip'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, qdesigner_internal.PropertySheetStringValue):
        raise TypeException(
            'tooltip', value, qdesigner_internal.PropertySheetStringValue)
      #  writes the data member qdesigner_internal::PropertySheetStringValue
      #      QToolBoxWidgetPropertySheet::PageData::tooltip
      self.uglySide.call(
          'ritual_set_27QToolBoxWidgetPropertySheet8PageData7tooltip',
          self._valueOf(value),
      )

    @icon.SET
    def _setIcon(
        self,
        value: qdesigner_internal.PropertySheetIconValue,
    ) -> None:
      """
      Writes Qt's data member 'qdesigner_internal::PropertySheetIconValue
      QToolBoxWidgetPropertySheet::PageData::icon'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, qdesigner_internal.PropertySheetIconValue):
        raise TypeException(
            'icon', value, qdesigner_internal.PropertySheetIconValue)
      #  writes the data member qdesigner_internal::PropertySheetIconValue
      #      QToolBoxWidgetPropertySheet::PageData::icon
      self.uglySide.call(
          'ritual_set_27QToolBoxWidgetPropertySheet8PageData4icon',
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
      Gives a new QToolBoxWidgetPropertySheet::PageData made by Qt's copy
      constructor: a C++ QToolBoxWidgetPropertySheet::PageData of its own,
      which Python owns, holding what this one holds.
      """
      return QToolBoxWidgetPropertySheet.PageData(self)

    def __deepcopy__(self, memo: dict) -> PageData:
      """As '__copy__': C++ copies a QToolBoxWidgetPropertySheet::PageData whole."""
      return QToolBoxWidgetPropertySheet.PageData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QToolBoxWidgetPropertySheet::PageData::PageData()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtoolboxwidgetpropertysheet-pagedata.html
      """
      #  QToolBoxWidgetPropertySheet::PageData::PageData()
      self._noteCreation(
          QToolBoxWidgetPropertySheet.PageData, lambda: Rituals.callFrom(
              'QtDesigner',
              'ritual_ZN27QToolBoxWidgetPropertySheet8PageDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QToolBoxWidgetPropertySheet.PageData) -> None:
      """
      Notes what was given, for Qt's
      'QToolBoxWidgetPropertySheet::PageData::PageData(const
      QToolBoxWidgetPropertySheet::PageData &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtoolboxwidgetpropertysheet-pagedata.html

      Parameters
      ----------

      other : QToolBoxWidgetPropertySheet.PageData
        Passed on as a value: Qt reads the C++
        QToolBoxWidgetPropertySheet::PageData, which stays Python's own.
      """
      #  QToolBoxWidgetPropertySheet::PageData::PageData(const
      #      QToolBoxWidgetPropertySheet::PageData &other)
      self._noteCreation(
          QToolBoxWidgetPropertySheet.PageData, lambda: Rituals.callFrom(
              'QtDesigner',
              'ritual_ZN27QToolBoxWidgetPropertySheet8PageDataC1ERKS0_',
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
    Calls Qt's 'bool QToolBoxWidgetPropertySheet::checkProperty(const QString
    &propertyName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolboxwidgetpropertysheet.html#checkProperty

    Parameters
    ----------

    propertyName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QToolBoxWidgetPropertySheet::checkProperty(const QString
    #      &propertyName)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN27QToolBoxWidgetPropertySheet13checkPropertyERK7QString',
        propertyName,
    )

  @staticmethod
  @overload(str)
  def toolBoxPropertyFromName(name: str) -> ToolBoxProperty:
    """
    Calls Qt's 'ToolBoxProperty
    QToolBoxWidgetPropertySheet::toolBoxPropertyFromName(const QString
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolboxwidgetpropertysheet.html

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    ToolBoxProperty
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ToolBoxProperty(number)'
      gives.
    """
    #  ToolBoxProperty
    #      QToolBoxWidgetPropertySheet::toolBoxPropertyFromName(const QString
    #      &name)
    return QToolBoxWidgetPropertySheet.ToolBoxProperty(Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN27QToolBoxWidgetPropertySheet23toolBoxPropertyFromNameERK'
        '7QString',
        name,
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QToolBoxWidgetPropertySheet'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QToolBoxWidgetPropertySheet, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_toolBox = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_toolBox.GET
  def _getM_toolBox(self) -> Optional[QToolBox]:
    """
    Reads Qt's data member 'QToolBox *
    QToolBoxWidgetPropertySheet::m_toolBox'.
    """
    #  reads the data member QToolBox *
    #      QToolBoxWidgetPropertySheet::m_toolBox
    address = self.uglySide.call(
        'ritual_get_27QToolBoxWidgetPropertySheet9m_toolBox',
    )
    from ..QtWidgets import QToolBox
    return QToolBox._cuteAt(address)

  @overload(int)
  def property(self, index: int) -> QVariant:
    """
    Calls Qt's 'QVariant QToolBoxWidgetPropertySheet::property(int index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolboxwidgetpropertysheet.html#property

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QToolBoxWidgetPropertySheet::property(int index) const
    ritual = 'ritual_ZNK27QToolBoxWidgetPropertySheet8propertyEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK27QToolBoxWidgetPropertySheet8propertyEi'
    address = self.uglySide.call(ritual, index)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(int)
  def isEnabled(self, index: int) -> bool:
    """
    Calls Qt's 'bool QToolBoxWidgetPropertySheet::isEnabled(int index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolboxwidgetpropertysheet.html#isEnabled

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  bool QToolBoxWidgetPropertySheet::isEnabled(int index) const
    ritual = 'ritual_ZNK27QToolBoxWidgetPropertySheet9isEnabledEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK27QToolBoxWidgetPropertySheet9isEnabledEi'
    return self.uglySide.call(ritual, index)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_toolBox.SET
  def _setM_toolBox(self, value: QToolBox) -> None:
    """
    Writes Qt's data member 'QToolBox *
    QToolBoxWidgetPropertySheet::m_toolBox'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QToolBox
    if not isinstance(value, (QToolBox, NoneType)):
      raise TypeException('m_toolBox', value, QToolBox, NoneType)
    #  writes the data member QToolBox *
    #      QToolBoxWidgetPropertySheet::m_toolBox
    self.uglySide.call(
        'ritual_set_27QToolBoxWidgetPropertySheet9m_toolBox',
        self._addressOf(value),
    )

  @overload(int, QVariant)
  def setProperty(self, index: int, value: QVariant) -> None:
    """
    Calls Qt's 'void QToolBoxWidgetPropertySheet::setProperty(int index,
    const QVariant &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolboxwidgetpropertysheet.html#setProperty

    Parameters
    ----------

    index : int
      Passed on as it is.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QToolBoxWidgetPropertySheet::setProperty(int index, const
    #      QVariant &value)
    ritual = (
        'ritual_ZN27QToolBoxWidgetPropertySheet11setPropertyEiRK8QVariant')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QToolBoxWidgetPropertySheet11setPropertyEiRK8QVar'
          'iant')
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

  @overload(QToolBox)
  @overload(NoneType)
  @overload(QToolBox, QObject)
  @overload(QToolBox, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      object: Optional[QToolBox],
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QToolBoxWidgetPropertySheet::QToolBoxWidgetPropertySheet(QToolBox
    *object, QObject *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolboxwidgetpropertysheet.html

    Parameters
    ----------

    object : Optional[QToolBox]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QToolBoxWidgetPropertySheet::QToolBoxWidgetPropertySheet(QToolBox
    #      *object, QObject *parent)
    self._noteCreation(QToolBoxWidgetPropertySheet, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN27QToolBoxWidgetPropertySheetC1EP8QToolBoxP7QObject',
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
    Calls Qt's 'bool QToolBoxWidgetPropertySheet::reset(int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolboxwidgetpropertysheet.html#reset

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  bool QToolBoxWidgetPropertySheet::reset(int index)
    ritual = 'ritual_ZN27QToolBoxWidgetPropertySheet5resetEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN27QToolBoxWidgetPropertySheet5resetEi'
    return self.uglySide.call(ritual, index)
