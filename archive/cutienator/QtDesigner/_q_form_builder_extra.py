"""
QFormBuilderExtra binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/formbuilderextra_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QFormBuilderExtra to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList, QMap, QStringList
from ..QtGui import QPalette

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QIODevice, QObject, QVariant
  from ..QtGui import QBrush
  from ..QtWidgets import QBoxLayout, QGridLayout, QLabel, QWidget
  from . import DomBrush, DomButtonGroups, DomColorGroup, DomCustomWidget
  from . import DomPalette, DomProperty, DomUI, QResourceBuilder
  from . import QTextBuilder
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  DomBrush = WAIT['DomBrush']
  DomButtonGroups = WAIT['DomButtonGroups']
  DomColorGroup = WAIT['DomColorGroup']
  DomCustomWidget = WAIT['DomCustomWidget']
  DomPalette = WAIT['DomPalette']
  DomProperty = WAIT['DomProperty']
  QBoxLayout = WAIT['QBoxLayout']
  QBrush = WAIT['QBrush']
  QGridLayout = WAIT['QGridLayout']
  QIODevice = WAIT['QIODevice']
  QLabel = WAIT['QLabel']
  QObject = WAIT['QObject']
  QResourceBuilder = WAIT['QResourceBuilder']
  QTextBuilder = WAIT['QTextBuilder']
  QVariant = WAIT['QVariant']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFormBuilderExtra(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFormBuilderExtra: a plain Python object standing in
  front of one C++ QFormBuilderExtra.

  What exists
  -----------

  Every function of Qt's QFormBuilderExtra that has a ritual and that Python
  can call so far, 46 names in all: 'clear', 'readUi', 'msgInvalidUiFile',
  'applyPropertyInternally', 'applyInternalProperties', 'applyBuddy',
  'parentWidget', 'parentWidgetIsSet', 'setParentWidget',
  'setProcessingLayoutWidget', 'processingLayoutWidget',
  'setResourceBuilder', 'resourceBuilder', 'setTextBuilder', 'textBuilder',
  'storeCustomWidgetData', 'customWidgetAddPageMethod',
  'customWidgetBaseClass', 'isCustomWidgetContainer', 'registerButtonGroups',
  'getLayoutMargins', 'boxLayoutStretch', 'setBoxLayoutStretch',
  'clearBoxLayoutStretch', 'gridLayoutRowStretch', 'setGridLayoutRowStretch',
  'clearGridLayoutRowStretch', 'gridLayoutColumnStretch',
  'setGridLayoutColumnStretch', 'clearGridLayoutColumnStretch',
  'gridLayoutRowMinimumHeight', 'setGridLayoutRowMinimumHeight',
  'clearGridLayoutRowMinimumHeight', 'gridLayoutColumnMinimumWidth',
  'setGridLayoutColumnMinimumWidth', 'clearGridLayoutColumnMinimumWidth',
  'loadPalette', 'setupColorGroup', 'saveColorGroup', 'savePalette',
  'setupBrush', 'saveBrush', 'propertyByName', 'isQFontComboBox',
  'clearResourceBuilder', 'clearTextBuilder'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's QFormBuilderExtra that
  Python can read are attributes, 18 in all: 'm_pluginPaths',
  'm_customWidgets', 'm_laidout', 'm_actions', 'm_actionGroups',
  'm_fullyQualifiedEnums', 'm_saveVersion', 'm_defaultMargin',
  'm_defaultSpacing', 'm_workingDirectory', 'm_errorString', 'm_language',
  'm_buddies', 'm_layoutWidget', 'm_resourceBuilder', 'm_textBuilder',
  'm_parentWidget', 'm_parentWidgetIsSet'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFormBuilderExtra::~QFormBuilderExtra()': the destructor: Python
    never removes a C++ QFormBuilderExtra.
  - Qt's 'const ButtonGroupHash &QFormBuilderExtra::buttonGroups() const':
    gives 'QHash<QString, std::pair<DomButtonGroup *, QButtonGroup *>>',
    which has no cute class yet.
  - Qt's 'ButtonGroupHash &QFormBuilderExtra::buttonGroups()': gives
    'QHash<QString, std::pair<DomButtonGroup *, QButtonGroup *>>', which has
    no cute class yet.
  - Qt's 'void QFormBuilderExtra::setPixmapProperty(DomProperty *p, const
    std::pair<QString, QString> &ip)': names 'std::pair<QString, QString>',
    which has no cute class yet.
  - Qt's 'writes the data member QPointer<QWidget>
    QFormBuilderExtra::m_parentWidget': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  4 of the 55 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QFormBuilderExtra is created at the first use, not by
    'QFormBuilderExtra(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QFormBuilderExtra.
  - Each name of Qt's QFormBuilderExtra that has no cute function yet,
    'buttonGroups', 'setPixmapProperty', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QFormBuilderExtra, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class BuddyMode(CuteNum):
    """
    The enum 'QFormBuilderExtra::BuddyMode' of Qt, with the 2 names Qt gives
    in it.
    """

    BuddyApplyAll = Kee[int](0)
    BuddyApplyVisibleOnly = Kee[int](1)

  #  The classes Qt writes inside QFormBuilderExtra, each a class in here as
  #  in C++.

  class CustomWidgetData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QFormBuilderExtra::CustomWidgetData: a plain Python
    object standing in front of one C++ QFormBuilderExtra::CustomWidgetData.

    C++ hands a QFormBuilderExtra::CustomWidgetData around as a copy, so
    every C++ QFormBuilderExtra::CustomWidgetData behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QFormBuilderExtra::CustomWidgetData yet. It can be
    made from Python, in 3 ways; see '__init__'. The data members of Qt's
    QFormBuilderExtra::CustomWidgetData that Python can read are attributes,
    4 in all: 'addPageMethod', 'script', 'baseClass', 'isContainer'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QFormBuilderExtra::CustomWidgetData::~CustomWidgetData()': the
      destructor: Python removes its C++ QFormBuilderExtra::CustomWidgetData
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QFormBuilderExtra::CustomWidgetData is created at the first
      use, not by 'QFormBuilderExtra::CustomWidgetData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QFormBuilderExtra::CustomWidgetData back gives a
      copy the ritual made for Python, in a new cute
      QFormBuilderExtra::CustomWidgetData.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      DomCustomWidget = WAIT['DomCustomWidget']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QFormBuilderExtra::CustomWidgetData'

    #  Qt's '~QFormBuilderExtra::CustomWidgetData()'. Naming it makes this a
    #  value class: Python owns every C++ QFormBuilderExtra::CustomWidgetData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QFormBuilderExtra16CustomWidgetDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QFormBuilderExtra::CustomWidgetData, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    addPageMethod = Field()
    script = Field()
    baseClass = Field()
    isContainer = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @addPageMethod.GET
    def _getAddPageMethod(self) -> str:
      """
      Reads Qt's data member 'QString
      QFormBuilderExtra::CustomWidgetData::addPageMethod'.
      """
      #  reads the data member QString
      #      QFormBuilderExtra::CustomWidgetData::addPageMethod
      return self.uglySide.call(
          'ritual_get_17QFormBuilderExtra16CustomWidgetData13addPageMethod',
      )

    @script.GET
    def _getScript(self) -> str:
      """
      Reads Qt's data member 'QString
      QFormBuilderExtra::CustomWidgetData::script'.
      """
      #  reads the data member QString
      #      QFormBuilderExtra::CustomWidgetData::script
      return self.uglySide.call(
          'ritual_get_17QFormBuilderExtra16CustomWidgetData6script',
      )

    @baseClass.GET
    def _getBaseClass(self) -> str:
      """
      Reads Qt's data member 'QString
      QFormBuilderExtra::CustomWidgetData::baseClass'.
      """
      #  reads the data member QString
      #      QFormBuilderExtra::CustomWidgetData::baseClass
      return self.uglySide.call(
          'ritual_get_17QFormBuilderExtra16CustomWidgetData9baseClass',
      )

    @isContainer.GET
    def _getIsContainer(self) -> bool:
      """
      Reads Qt's data member 'bool
      QFormBuilderExtra::CustomWidgetData::isContainer'.
      """
      #  reads the data member bool
      #      QFormBuilderExtra::CustomWidgetData::isContainer
      return self.uglySide.call(
          'ritual_get_17QFormBuilderExtra16CustomWidgetData11isContainer',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @addPageMethod.SET
    def _setAddPageMethod(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QFormBuilderExtra::CustomWidgetData::addPageMethod'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('addPageMethod', value, str)
      #  writes the data member QString
      #      QFormBuilderExtra::CustomWidgetData::addPageMethod
      self.uglySide.call(
          'ritual_set_17QFormBuilderExtra16CustomWidgetData13addPageMethod',
          value,
      )

    @script.SET
    def _setScript(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QFormBuilderExtra::CustomWidgetData::script'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('script', value, str)
      #  writes the data member QString
      #      QFormBuilderExtra::CustomWidgetData::script
      self.uglySide.call(
          'ritual_set_17QFormBuilderExtra16CustomWidgetData6script', value,
      )

    @baseClass.SET
    def _setBaseClass(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QFormBuilderExtra::CustomWidgetData::baseClass'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('baseClass', value, str)
      #  writes the data member QString
      #      QFormBuilderExtra::CustomWidgetData::baseClass
      self.uglySide.call(
          'ritual_set_17QFormBuilderExtra16CustomWidgetData9baseClass',
          value,
      )

    @isContainer.SET
    def _setIsContainer(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QFormBuilderExtra::CustomWidgetData::isContainer'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isContainer', value, bool)
      #  writes the data member bool
      #      QFormBuilderExtra::CustomWidgetData::isContainer
      self.uglySide.call(
          'ritual_set_17QFormBuilderExtra16CustomWidgetData11isContainer',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> CustomWidgetData:
      """
      Gives a new QFormBuilderExtra::CustomWidgetData made by Qt's copy
      constructor: a C++ QFormBuilderExtra::CustomWidgetData of its own,
      which Python owns, holding what this one holds.
      """
      return QFormBuilderExtra.CustomWidgetData(self)

    def __deepcopy__(self, memo: dict) -> CustomWidgetData:
      """As '__copy__': C++ copies a QFormBuilderExtra::CustomWidgetData whole."""
      return QFormBuilderExtra.CustomWidgetData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QFormBuilderExtra::CustomWidgetData::CustomWidgetData()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qformbuilderextra-customwidgetdata.html
      """
      #  QFormBuilderExtra::CustomWidgetData::CustomWidgetData()
      self._noteCreation(
          QFormBuilderExtra.CustomWidgetData, lambda: Rituals.callFrom(
              'QtDesigner',
              'ritual_ZN17QFormBuilderExtra16CustomWidgetDataC1Ev',
          ))

    @overload(DomCustomWidget)
    @overload(NoneType)
    def __init__(self, dc: Optional[DomCustomWidget]) -> None:
      """
      Notes what was given, for Qt's
      'QFormBuilderExtra::CustomWidgetData::CustomWidgetData(const
      DomCustomWidget *dc)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qformbuilderextra-customwidgetdata.html

      Parameters
      ----------

      dc : Optional[DomCustomWidget]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QFormBuilderExtra::CustomWidgetData::CustomWidgetData(const
      #      DomCustomWidget *dc)
      self._noteCreation(
          QFormBuilderExtra.CustomWidgetData, lambda: Rituals.callFrom(
              'QtDesigner',
              'ritual_ZN17QFormBuilderExtra16CustomWidgetDataC1EPK15DomCust'
              'omWidget',
              self._addressOf(dc),
          ))

    @overload(THIS)
    def __init__(self, other: QFormBuilderExtra.CustomWidgetData) -> None:
      """
      Notes what was given, for Qt's
      'QFormBuilderExtra::CustomWidgetData::CustomWidgetData(const
      QFormBuilderExtra::CustomWidgetData &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qformbuilderextra-customwidgetdata.html

      Parameters
      ----------

      other : QFormBuilderExtra.CustomWidgetData
        Passed on as a value: Qt reads the C++
        QFormBuilderExtra::CustomWidgetData, which stays Python's own.
      """
      #  QFormBuilderExtra::CustomWidgetData::CustomWidgetData(const
      #      QFormBuilderExtra::CustomWidgetData &other)
      self._noteCreation(
          QFormBuilderExtra.CustomWidgetData, lambda: Rituals.callFrom(
              'QtDesigner',
              'ritual_ZN17QFormBuilderExtra16CustomWidgetDataC1ERKS0_',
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
  def msgInvalidUiFile() -> str:
    """
    Calls Qt's 'QString QFormBuilderExtra::msgInvalidUiFile()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#msgInvalidUiFile

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFormBuilderExtra::msgInvalidUiFile()
    return Rituals.callFrom(
        'QtDesigner', 'ritual_ZN17QFormBuilderExtra16msgInvalidUiFileEv',
    )

  @staticmethod
  @overload(str, BuddyMode, QLabel)
  @overload(str, BuddyMode, NoneType)
  def applyBuddy(
      buddyName: str,
      applyMode: BuddyMode,
      label: Optional[QLabel],
  ) -> bool:
    """
    Calls Qt's 'bool QFormBuilderExtra::applyBuddy(const QString &buddyName,
    BuddyMode applyMode, QLabel *label)'.

    Qt's own words: https://doc.qt.io/qt-6/qformbuilderextra.html#applyBuddy

    Parameters
    ----------

    buddyName : str
      Passed on as it is: a QString is made of it for the call.

    applyMode : BuddyMode
      Passed on as its number.

    label : Optional[QLabel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QFormBuilderExtra::applyBuddy(const QString &buddyName, BuddyMode
    #      applyMode, QLabel *label)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN17QFormBuilderExtra10applyBuddyERK7QStringNS_9BuddyModeEP'
        '6QLabel',
        buddyName, applyMode.value, CuteMixin._addressOf(label),
    )

  @staticmethod
  @overload(QList[DomProperty])
  def getLayoutMargins(
      properties: QList[DomProperty],
  ) -> Tuple[int, int, int, int]:
    """
    Calls Qt's 'void QFormBuilderExtra::getLayoutMargins(const
    QList<DomProperty *> &properties, int *left, int *top, int *right, int
    *bottom)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#getLayoutMargins

    Parameters
    ----------

    properties : QList[DomProperty]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Tuple[int, int, int, int]
      What Qt left in 'left', 'top', 'right' and 'bottom', in that order.
    """
    #  void QFormBuilderExtra::getLayoutMargins(const QList<DomProperty *>
    #      &properties, int *left, int *top, int *right, int *bottom)
    left = ctypes.c_int()
    top = ctypes.c_int()
    right = ctypes.c_int()
    bottom = ctypes.c_int()
    Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN17QFormBuilderExtra16getLayoutMarginsERK5QListIP11DomProp'
        'ertyEPiS6_S6_S6_',
        CuteMixin._valueOf(properties), ctypes.addressof(left),
        ctypes.addressof(top), ctypes.addressof(right),
        ctypes.addressof(bottom),
    )
    return left.value, top.value, right.value, bottom.value

  @staticmethod
  @overload(QBoxLayout)
  @overload(NoneType)
  def boxLayoutStretch(box: Optional[QBoxLayout]) -> str:
    """
    Calls Qt's 'QString QFormBuilderExtra::boxLayoutStretch(const QBoxLayout
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#boxLayoutStretch

    Parameters
    ----------

    box : Optional[QBoxLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFormBuilderExtra::boxLayoutStretch(const QBoxLayout *a0)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN17QFormBuilderExtra16boxLayoutStretchEPK10QBoxLayout',
        CuteMixin._addressOf(box),
    )

  @staticmethod
  @overload(str, QBoxLayout)
  @overload(str, NoneType)
  def setBoxLayoutStretch(s: str, box: Optional[QBoxLayout]) -> bool:
    """
    Calls Qt's 'bool QFormBuilderExtra::setBoxLayoutStretch(const QString
    &a0, QBoxLayout *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#setBoxLayoutStretch

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    box : Optional[QBoxLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QFormBuilderExtra::setBoxLayoutStretch(const QString &a0,
    #      QBoxLayout *a1)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN17QFormBuilderExtra19setBoxLayoutStretchERK7QStringP10QBo'
        'xLayout',
        s, CuteMixin._addressOf(box),
    )

  @staticmethod
  @overload(QBoxLayout)
  @overload(NoneType)
  def clearBoxLayoutStretch(box: Optional[QBoxLayout]) -> None:
    """
    Calls Qt's 'void QFormBuilderExtra::clearBoxLayoutStretch(QBoxLayout
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#clearBoxLayoutStretch

    Parameters
    ----------

    box : Optional[QBoxLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFormBuilderExtra::clearBoxLayoutStretch(QBoxLayout *a0)
    Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN17QFormBuilderExtra21clearBoxLayoutStretchEP10QBoxLayout',
        CuteMixin._addressOf(box),
    )

  @staticmethod
  @overload(QGridLayout)
  @overload(NoneType)
  def gridLayoutRowStretch(grid: Optional[QGridLayout]) -> str:
    """
    Calls Qt's 'QString QFormBuilderExtra::gridLayoutRowStretch(const
    QGridLayout *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#gridLayoutRowStretch

    Parameters
    ----------

    grid : Optional[QGridLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFormBuilderExtra::gridLayoutRowStretch(const QGridLayout *a0)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN17QFormBuilderExtra20gridLayoutRowStretchEPK11QGridLayout',
        CuteMixin._addressOf(grid),
    )

  @staticmethod
  @overload(str, QGridLayout)
  @overload(str, NoneType)
  def setGridLayoutRowStretch(s: str, grid: Optional[QGridLayout]) -> bool:
    """
    Calls Qt's 'bool QFormBuilderExtra::setGridLayoutRowStretch(const QString
    &a0, QGridLayout *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#setGridLayoutRowStretch

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    grid : Optional[QGridLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QFormBuilderExtra::setGridLayoutRowStretch(const QString &a0,
    #      QGridLayout *a1)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN17QFormBuilderExtra23setGridLayoutRowStretchERK7QStringP1'
        '1QGridLayout',
        s, CuteMixin._addressOf(grid),
    )

  @staticmethod
  @overload(QGridLayout)
  @overload(NoneType)
  def clearGridLayoutRowStretch(grid: Optional[QGridLayout]) -> None:
    """
    Calls Qt's 'void QFormBuilderExtra::clearGridLayoutRowStretch(QGridLayout
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#clearGridLayoutRowStretch

    Parameters
    ----------

    grid : Optional[QGridLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFormBuilderExtra::clearGridLayoutRowStretch(QGridLayout *a0)
    Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN17QFormBuilderExtra25clearGridLayoutRowStretchEP11QGridLa'
        'yout',
        CuteMixin._addressOf(grid),
    )

  @staticmethod
  @overload(QGridLayout)
  @overload(NoneType)
  def gridLayoutColumnStretch(grid: Optional[QGridLayout]) -> str:
    """
    Calls Qt's 'QString QFormBuilderExtra::gridLayoutColumnStretch(const
    QGridLayout *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#gridLayoutColumnStretch

    Parameters
    ----------

    grid : Optional[QGridLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFormBuilderExtra::gridLayoutColumnStretch(const QGridLayout
    #      *a0)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN17QFormBuilderExtra23gridLayoutColumnStretchEPK11QGridLay'
        'out',
        CuteMixin._addressOf(grid),
    )

  @staticmethod
  @overload(str, QGridLayout)
  @overload(str, NoneType)
  def setGridLayoutColumnStretch(
      s: str,
      grid: Optional[QGridLayout],
  ) -> bool:
    """
    Calls Qt's 'bool QFormBuilderExtra::setGridLayoutColumnStretch(const
    QString &a0, QGridLayout *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#setGridLayoutColumnStretch

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    grid : Optional[QGridLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QFormBuilderExtra::setGridLayoutColumnStretch(const QString &a0,
    #      QGridLayout *a1)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN17QFormBuilderExtra26setGridLayoutColumnStretchERK7QStrin'
        'gP11QGridLayout',
        s, CuteMixin._addressOf(grid),
    )

  @staticmethod
  @overload(QGridLayout)
  @overload(NoneType)
  def clearGridLayoutColumnStretch(grid: Optional[QGridLayout]) -> None:
    """
    Calls Qt's 'void
    QFormBuilderExtra::clearGridLayoutColumnStretch(QGridLayout *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html

    Parameters
    ----------

    grid : Optional[QGridLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFormBuilderExtra::clearGridLayoutColumnStretch(QGridLayout *a0)
    Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN17QFormBuilderExtra28clearGridLayoutColumnStretchEP11QGri'
        'dLayout',
        CuteMixin._addressOf(grid),
    )

  @staticmethod
  @overload(QGridLayout)
  @overload(NoneType)
  def gridLayoutRowMinimumHeight(grid: Optional[QGridLayout]) -> str:
    """
    Calls Qt's 'QString QFormBuilderExtra::gridLayoutRowMinimumHeight(const
    QGridLayout *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#gridLayoutRowMinimumHeight

    Parameters
    ----------

    grid : Optional[QGridLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFormBuilderExtra::gridLayoutRowMinimumHeight(const
    #      QGridLayout *a0)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN17QFormBuilderExtra26gridLayoutRowMinimumHeightEPK11QGrid'
        'Layout',
        CuteMixin._addressOf(grid),
    )

  @staticmethod
  @overload(str, QGridLayout)
  @overload(str, NoneType)
  def setGridLayoutRowMinimumHeight(
      s: str,
      grid: Optional[QGridLayout],
  ) -> bool:
    """
    Calls Qt's 'bool QFormBuilderExtra::setGridLayoutRowMinimumHeight(const
    QString &a0, QGridLayout *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    grid : Optional[QGridLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QFormBuilderExtra::setGridLayoutRowMinimumHeight(const QString
    #      &a0, QGridLayout *a1)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN17QFormBuilderExtra29setGridLayoutRowMinimumHeightERK7QSt'
        'ringP11QGridLayout',
        s, CuteMixin._addressOf(grid),
    )

  @staticmethod
  @overload(QGridLayout)
  @overload(NoneType)
  def clearGridLayoutRowMinimumHeight(grid: Optional[QGridLayout]) -> None:
    """
    Calls Qt's 'void
    QFormBuilderExtra::clearGridLayoutRowMinimumHeight(QGridLayout *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html

    Parameters
    ----------

    grid : Optional[QGridLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFormBuilderExtra::clearGridLayoutRowMinimumHeight(QGridLayout
    #      *a0)
    Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN17QFormBuilderExtra31clearGridLayoutRowMinimumHeightEP11Q'
        'GridLayout',
        CuteMixin._addressOf(grid),
    )

  @staticmethod
  @overload(QGridLayout)
  @overload(NoneType)
  def gridLayoutColumnMinimumWidth(grid: Optional[QGridLayout]) -> str:
    """
    Calls Qt's 'QString QFormBuilderExtra::gridLayoutColumnMinimumWidth(const
    QGridLayout *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html

    Parameters
    ----------

    grid : Optional[QGridLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFormBuilderExtra::gridLayoutColumnMinimumWidth(const
    #      QGridLayout *a0)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN17QFormBuilderExtra28gridLayoutColumnMinimumWidthEPK11QGr'
        'idLayout',
        CuteMixin._addressOf(grid),
    )

  @staticmethod
  @overload(str, QGridLayout)
  @overload(str, NoneType)
  def setGridLayoutColumnMinimumWidth(
      s: str,
      grid: Optional[QGridLayout],
  ) -> bool:
    """
    Calls Qt's 'bool QFormBuilderExtra::setGridLayoutColumnMinimumWidth(const
    QString &a0, QGridLayout *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    grid : Optional[QGridLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QFormBuilderExtra::setGridLayoutColumnMinimumWidth(const QString
    #      &a0, QGridLayout *a1)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN17QFormBuilderExtra31setGridLayoutColumnMinimumWidthERK7Q'
        'StringP11QGridLayout',
        s, CuteMixin._addressOf(grid),
    )

  @staticmethod
  @overload(QGridLayout)
  @overload(NoneType)
  def clearGridLayoutColumnMinimumWidth(grid: Optional[QGridLayout]) -> None:
    """
    Calls Qt's 'void
    QFormBuilderExtra::clearGridLayoutColumnMinimumWidth(QGridLayout *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html

    Parameters
    ----------

    grid : Optional[QGridLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFormBuilderExtra::clearGridLayoutColumnMinimumWidth(QGridLayout
    #      *a0)
    Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN17QFormBuilderExtra33clearGridLayoutColumnMinimumWidthEP1'
        '1QGridLayout',
        CuteMixin._addressOf(grid),
    )

  @staticmethod
  @overload(DomPalette)
  @overload(NoneType)
  def loadPalette(dom: Optional[DomPalette]) -> QPalette:
    """
    Calls Qt's 'QPalette QFormBuilderExtra::loadPalette(const DomPalette
    *dom)'.

    Qt's own words: https://doc.qt.io/qt-6/qformbuilderextra.html#loadPalette

    Parameters
    ----------

    dom : Optional[DomPalette]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QPalette
      A new cute QPalette around the copy Qt gave back. Python owns it.
    """
    #  QPalette QFormBuilderExtra::loadPalette(const DomPalette *dom)
    address = Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN17QFormBuilderExtra11loadPaletteEPK10DomPalette',
        CuteMixin._addressOf(dom),
    )
    return QPalette._cuteOwning(address)

  @staticmethod
  @overload(QPalette, QPalette.ColorGroup, DomColorGroup)
  @overload(QPalette, QPalette.ColorGroup, NoneType)
  @overload(NoneType, QPalette.ColorGroup, DomColorGroup)
  @overload(NoneType, QPalette.ColorGroup, NoneType)
  def setupColorGroup(
      palette: Optional[QPalette],
      colorGroup: QPalette.ColorGroup,
      group: Optional[DomColorGroup],
  ) -> None:
    """
    Calls Qt's 'void QFormBuilderExtra::setupColorGroup(QPalette *palette,
    QPalette::ColorGroup colorGroup, const DomColorGroup *group)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#setupColorGroup

    Parameters
    ----------

    palette : Optional[QPalette]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    colorGroup : QPalette.ColorGroup
      Passed on as its number.

    group : Optional[DomColorGroup]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFormBuilderExtra::setupColorGroup(QPalette *palette,
    #      QPalette::ColorGroup colorGroup, const DomColorGroup *group)
    Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN17QFormBuilderExtra15setupColorGroupEP8QPaletteNS0_10Colo'
        'rGroupEPK13DomColorGroup',
        CuteMixin._addressOf(palette), colorGroup.value,
        CuteMixin._addressOf(group),
    )

  @staticmethod
  @overload(QPalette, QPalette.ColorGroup)
  def saveColorGroup(
      palette: QPalette,
      colorGroup: QPalette.ColorGroup,
  ) -> Optional[DomColorGroup]:
    """
    Calls Qt's 'DomColorGroup *QFormBuilderExtra::saveColorGroup(const
    QPalette &palette, QPalette::ColorGroup colorGroup)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#saveColorGroup

    Parameters
    ----------

    palette : QPalette
      Passed on as a value: Qt reads the C++ QPalette, which stays Python's
      own.

    colorGroup : QPalette.ColorGroup
      Passed on as its number.

    Returns
    -------

    Optional[DomColorGroup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomColorGroup *QFormBuilderExtra::saveColorGroup(const QPalette
    #      &palette, QPalette::ColorGroup colorGroup)
    address = Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN17QFormBuilderExtra14saveColorGroupERK8QPaletteNS0_10Colo'
        'rGroupE',
        CuteMixin._valueOf(palette), colorGroup.value,
    )
    from . import DomColorGroup
    return DomColorGroup._cuteAt(address)

  @staticmethod
  @overload(QPalette)
  def savePalette(palette: QPalette) -> Optional[DomPalette]:
    """
    Calls Qt's 'DomPalette *QFormBuilderExtra::savePalette(const QPalette
    &palette)'.

    Qt's own words: https://doc.qt.io/qt-6/qformbuilderextra.html#savePalette

    Parameters
    ----------

    palette : QPalette
      Passed on as a value: Qt reads the C++ QPalette, which stays Python's
      own.

    Returns
    -------

    Optional[DomPalette]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomPalette *QFormBuilderExtra::savePalette(const QPalette &palette)
    address = Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN17QFormBuilderExtra11savePaletteERK8QPalette',
        CuteMixin._valueOf(palette),
    )
    from . import DomPalette
    return DomPalette._cuteAt(address)

  @staticmethod
  @overload(DomBrush)
  @overload(NoneType)
  def setupBrush(brush: Optional[DomBrush]) -> QBrush:
    """
    Calls Qt's 'QBrush QFormBuilderExtra::setupBrush(const DomBrush *brush)'.

    Qt's own words: https://doc.qt.io/qt-6/qformbuilderextra.html#setupBrush

    Parameters
    ----------

    brush : Optional[DomBrush]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  QBrush QFormBuilderExtra::setupBrush(const DomBrush *brush)
    address = Rituals.callFrom(
        'QtDesigner', 'ritual_ZN17QFormBuilderExtra10setupBrushEPK8DomBrush',
        CuteMixin._addressOf(brush),
    )
    from ..QtGui import QBrush
    return QBrush._cuteOwning(address)

  @staticmethod
  @overload(QBrush)
  def saveBrush(br: QBrush) -> Optional[DomBrush]:
    """
    Calls Qt's 'DomBrush *QFormBuilderExtra::saveBrush(const QBrush &br)'.

    Qt's own words: https://doc.qt.io/qt-6/qformbuilderextra.html#saveBrush

    Parameters
    ----------

    br : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.

    Returns
    -------

    Optional[DomBrush]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomBrush *QFormBuilderExtra::saveBrush(const QBrush &br)
    address = Rituals.callFrom(
        'QtDesigner', 'ritual_ZN17QFormBuilderExtra9saveBrushERK6QBrush',
        CuteMixin._valueOf(br),
    )
    from . import DomBrush
    return DomBrush._cuteAt(address)

  @staticmethod
  @overload(QList[DomProperty], str)
  def propertyByName(
      properties: QList[DomProperty],
      needle: str,
  ) -> Optional[DomProperty]:
    """
    Calls Qt's 'DomProperty *QFormBuilderExtra::propertyByName(const
    QList<DomProperty *> &properties, QAnyStringView needle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#propertyByName

    Parameters
    ----------

    properties : QList[DomProperty]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    needle : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[DomProperty]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomProperty *QFormBuilderExtra::propertyByName(const QList<DomProperty
    #      *> &properties, QAnyStringView needle)
    address = Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN17QFormBuilderExtra14propertyByNameERK5QListIP11DomProper'
        'tyE14QAnyStringView',
        CuteMixin._valueOf(properties), needle,
    )
    from . import DomProperty
    return DomProperty._cuteAt(address)

  @staticmethod
  @overload(QWidget)
  @overload(NoneType)
  def isQFontComboBox(w: Optional[QWidget]) -> bool:
    """
    Calls Qt's 'bool QFormBuilderExtra::isQFontComboBox(const QWidget *w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#isQFontComboBox

    Parameters
    ----------

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QFormBuilderExtra::isQFontComboBox(const QWidget *w)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN17QFormBuilderExtra15isQFontComboBoxEPK7QWidget',
        CuteMixin._addressOf(w),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFormBuilderExtra'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFormBuilderExtra, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_pluginPaths = Field()
  m_customWidgets = Field()
  m_laidout = Field()
  m_actions = Field()
  m_actionGroups = Field()
  m_fullyQualifiedEnums = Field()
  m_saveVersion = Field()
  m_defaultMargin = Field()
  m_defaultSpacing = Field()
  m_workingDirectory = Field()
  m_errorString = Field()
  m_language = Field()
  m_buddies = Field()
  m_layoutWidget = Field()
  m_resourceBuilder = Field()
  m_textBuilder = Field()
  m_parentWidget = Field()
  m_parentWidgetIsSet = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pluginPaths.GET
  def _getM_pluginPaths(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QFormBuilderExtra::m_pluginPaths' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QFormBuilderExtra. It keeps this object alive
    while it is held.
    """
    #  reads the data member QStringList QFormBuilderExtra::m_pluginPaths
    address = self.uglySide.call(
        'ritual_get_17QFormBuilderExtra13m_pluginPaths',
    )
    return QStringList._cuteInside(address, self)

  @m_customWidgets.GET
  def _getM_customWidgets(self) -> QMap[str, QDesignerCustomWidgetInterface]:
    """
    Reads Qt's data member 'QMap<QString, QDesignerCustomWidgetInterface *>
    QFormBuilderExtra::m_customWidgets' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QFormBuilderExtra. It keeps this object alive while it is held.
    """
    #  reads the data member QMap<QString, QDesignerCustomWidgetInterface *>
    #      QFormBuilderExtra::m_customWidgets
    address = self.uglySide.call(
        'ritual_get_17QFormBuilderExtra15m_customWidgets',
    )
    from ..QtUiPlugin import QDesignerCustomWidgetInterface
    return QMap[str, QDesignerCustomWidgetInterface]._cuteInside(address, self)

  @m_laidout.GET
  def _getM_laidout(self) -> QHash[QObject, 'bool']:
    """
    Reads Qt's data member 'QHash<QObject *, bool>
    QFormBuilderExtra::m_laidout' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QFormBuilderExtra. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QObject *, bool>
    #      QFormBuilderExtra::m_laidout
    address = self.uglySide.call('ritual_get_17QFormBuilderExtra9m_laidout')
    from ..QtCore import QObject
    return QHash[QObject, 'bool']._cuteInside(address, self)

  @m_actions.GET
  def _getM_actions(self) -> QHash[str, QAction]:
    """
    Reads Qt's data member 'QHash<QString, QAction *>
    QFormBuilderExtra::m_actions' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QFormBuilderExtra. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QString, QAction *>
    #      QFormBuilderExtra::m_actions
    address = self.uglySide.call('ritual_get_17QFormBuilderExtra9m_actions')
    from ..QtGui import QAction
    return QHash[str, QAction]._cuteInside(address, self)

  @m_actionGroups.GET
  def _getM_actionGroups(self) -> QHash[str, QActionGroup]:
    """
    Reads Qt's data member 'QHash<QString, QActionGroup *>
    QFormBuilderExtra::m_actionGroups' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QFormBuilderExtra. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QString, QActionGroup *>
    #      QFormBuilderExtra::m_actionGroups
    address = self.uglySide.call(
        'ritual_get_17QFormBuilderExtra14m_actionGroups',
    )
    from ..QtGui import QActionGroup
    return QHash[str, QActionGroup]._cuteInside(address, self)

  @m_fullyQualifiedEnums.GET
  def _getM_fullyQualifiedEnums(self) -> bool:
    """
    Reads Qt's data member 'bool QFormBuilderExtra::m_fullyQualifiedEnums'.
    """
    #  reads the data member bool QFormBuilderExtra::m_fullyQualifiedEnums
    return self.uglySide.call(
        'ritual_get_17QFormBuilderExtra21m_fullyQualifiedEnums',
    )

  @m_saveVersion.GET
  def _getM_saveVersion(self) -> QVersionNumber:
    """
    Reads Qt's data member 'QVersionNumber QFormBuilderExtra::m_saveVersion'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QFormBuilderExtra. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVersionNumber QFormBuilderExtra::m_saveVersion
    address = self.uglySide.call(
        'ritual_get_17QFormBuilderExtra13m_saveVersion',
    )
    from ..QtCore import QVersionNumber
    return QVersionNumber._cuteInside(address, self)

  @m_defaultMargin.GET
  def _getM_defaultMargin(self) -> int:
    """
    Reads Qt's data member 'int QFormBuilderExtra::m_defaultMargin'.
    """
    #  reads the data member int QFormBuilderExtra::m_defaultMargin
    return self.uglySide.call(
        'ritual_get_17QFormBuilderExtra15m_defaultMargin',
    )

  @m_defaultSpacing.GET
  def _getM_defaultSpacing(self) -> int:
    """
    Reads Qt's data member 'int QFormBuilderExtra::m_defaultSpacing'.
    """
    #  reads the data member int QFormBuilderExtra::m_defaultSpacing
    return self.uglySide.call(
        'ritual_get_17QFormBuilderExtra16m_defaultSpacing',
    )

  @m_workingDirectory.GET
  def _getM_workingDirectory(self) -> QDir:
    """
    Reads Qt's data member 'QDir QFormBuilderExtra::m_workingDirectory' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QFormBuilderExtra. It keeps this object alive
    while it is held.
    """
    #  reads the data member QDir QFormBuilderExtra::m_workingDirectory
    address = self.uglySide.call(
        'ritual_get_17QFormBuilderExtra18m_workingDirectory',
    )
    from ..QtCore import QDir
    return QDir._cuteInside(address, self)

  @m_errorString.GET
  def _getM_errorString(self) -> str:
    """
    Reads Qt's data member 'QString QFormBuilderExtra::m_errorString'.
    """
    #  reads the data member QString QFormBuilderExtra::m_errorString
    return self.uglySide.call(
        'ritual_get_17QFormBuilderExtra13m_errorString',
    )

  @m_language.GET
  def _getM_language(self) -> str:
    """
    Reads Qt's data member 'QString QFormBuilderExtra::m_language'.
    """
    #  reads the data member QString QFormBuilderExtra::m_language
    return self.uglySide.call('ritual_get_17QFormBuilderExtra10m_language')

  @m_buddies.GET
  def _getM_buddies(self) -> QHash[QLabel, str]:
    """
    Reads Qt's data member 'QHash<QLabel *, QString>
    QFormBuilderExtra::m_buddies' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QFormBuilderExtra. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QLabel *, QString>
    #      QFormBuilderExtra::m_buddies
    address = self.uglySide.call('ritual_get_17QFormBuilderExtra9m_buddies')
    from ..QtWidgets import QLabel
    return QHash[QLabel, str]._cuteInside(address, self)

  @m_layoutWidget.GET
  def _getM_layoutWidget(self) -> bool:
    """
    Reads Qt's data member 'bool QFormBuilderExtra::m_layoutWidget'.
    """
    #  reads the data member bool QFormBuilderExtra::m_layoutWidget
    return self.uglySide.call(
        'ritual_get_17QFormBuilderExtra14m_layoutWidget',
    )

  @m_resourceBuilder.GET
  def _getM_resourceBuilder(self) -> Optional[QResourceBuilder]:
    """
    Reads Qt's data member 'QResourceBuilder *
    QFormBuilderExtra::m_resourceBuilder'.
    """
    #  reads the data member QResourceBuilder *
    #      QFormBuilderExtra::m_resourceBuilder
    address = self.uglySide.call(
        'ritual_get_17QFormBuilderExtra17m_resourceBuilder',
    )
    from . import QResourceBuilder
    return QResourceBuilder._cuteAt(address)

  @m_textBuilder.GET
  def _getM_textBuilder(self) -> Optional[QTextBuilder]:
    """
    Reads Qt's data member 'QTextBuilder * QFormBuilderExtra::m_textBuilder'.
    """
    #  reads the data member QTextBuilder * QFormBuilderExtra::m_textBuilder
    address = self.uglySide.call(
        'ritual_get_17QFormBuilderExtra13m_textBuilder',
    )
    from . import QTextBuilder
    return QTextBuilder._cuteAt(address)

  @m_parentWidget.GET
  def _getM_parentWidget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget>
    QFormBuilderExtra::m_parentWidget'.
    """
    #  reads the data member QPointer<QWidget>
    #      QFormBuilderExtra::m_parentWidget
    address = self.uglySide.call(
        'ritual_get_17QFormBuilderExtra14m_parentWidget',
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @m_parentWidgetIsSet.GET
  def _getM_parentWidgetIsSet(self) -> bool:
    """
    Reads Qt's data member 'bool QFormBuilderExtra::m_parentWidgetIsSet'.
    """
    #  reads the data member bool QFormBuilderExtra::m_parentWidgetIsSet
    return self.uglySide.call(
        'ritual_get_17QFormBuilderExtra19m_parentWidgetIsSet',
    )

  def parentWidget(self) -> Optional[QWidget]:
    """
    Calls Qt's 'const QPointer<QWidget> &QFormBuilderExtra::parentWidget()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#parentWidget

    Returns
    -------

    Optional[QWidget]
      The cute object standing for the object Qt points at, which stays Qt's;
      None when it points at none.
    """
    #  const QPointer<QWidget> &QFormBuilderExtra::parentWidget() const
    address = self.uglySide.call(
        'ritual_ZNK17QFormBuilderExtra12parentWidgetEv',
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  def parentWidgetIsSet(self) -> bool:
    """
    Calls Qt's 'bool QFormBuilderExtra::parentWidgetIsSet() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#parentWidgetIsSet
    """
    #  bool QFormBuilderExtra::parentWidgetIsSet() const
    return self.uglySide.call(
        'ritual_ZNK17QFormBuilderExtra17parentWidgetIsSetEv',
    )

  def processingLayoutWidget(self) -> bool:
    """
    Calls Qt's 'bool QFormBuilderExtra::processingLayoutWidget() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#processingLayoutWidget
    """
    #  bool QFormBuilderExtra::processingLayoutWidget() const
    return self.uglySide.call(
        'ritual_ZNK17QFormBuilderExtra22processingLayoutWidgetEv',
    )

  def resourceBuilder(self) -> Optional[QResourceBuilder]:
    """
    Calls Qt's 'QResourceBuilder *QFormBuilderExtra::resourceBuilder()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#resourceBuilder

    Returns
    -------

    Optional[QResourceBuilder]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QResourceBuilder *QFormBuilderExtra::resourceBuilder() const
    address = self.uglySide.call(
        'ritual_ZNK17QFormBuilderExtra15resourceBuilderEv',
    )
    from . import QResourceBuilder
    return QResourceBuilder._cuteAt(address)

  def textBuilder(self) -> Optional[QTextBuilder]:
    """
    Calls Qt's 'QTextBuilder *QFormBuilderExtra::textBuilder() const'.

    Qt's own words: https://doc.qt.io/qt-6/qformbuilderextra.html#textBuilder

    Returns
    -------

    Optional[QTextBuilder]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextBuilder *QFormBuilderExtra::textBuilder() const
    address = self.uglySide.call(
        'ritual_ZNK17QFormBuilderExtra11textBuilderEv',
    )
    from . import QTextBuilder
    return QTextBuilder._cuteAt(address)

  @overload(str)
  def customWidgetAddPageMethod(self, className: str) -> str:
    """
    Calls Qt's 'QString QFormBuilderExtra::customWidgetAddPageMethod(const
    QString &className) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#customWidgetAddPageMethod

    Parameters
    ----------

    className : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFormBuilderExtra::customWidgetAddPageMethod(const QString
    #      &className) const
    return self.uglySide.call(
        'ritual_ZNK17QFormBuilderExtra25customWidgetAddPageMethodERK7QStrin'
        'g',
        className,
    )

  @overload(str)
  def customWidgetBaseClass(self, className: str) -> str:
    """
    Calls Qt's 'QString QFormBuilderExtra::customWidgetBaseClass(const
    QString &className) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#customWidgetBaseClass

    Parameters
    ----------

    className : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFormBuilderExtra::customWidgetBaseClass(const QString
    #      &className) const
    return self.uglySide.call(
        'ritual_ZNK17QFormBuilderExtra21customWidgetBaseClassERK7QString',
        className,
    )

  @overload(str)
  def isCustomWidgetContainer(self, className: str) -> bool:
    """
    Calls Qt's 'bool QFormBuilderExtra::isCustomWidgetContainer(const QString
    &className) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#isCustomWidgetContainer

    Parameters
    ----------

    className : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QFormBuilderExtra::isCustomWidgetContainer(const QString
    #      &className) const
    return self.uglySide.call(
        'ritual_ZNK17QFormBuilderExtra23isCustomWidgetContainerERK7QString',
        className,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pluginPaths.SET
  def _setM_pluginPaths(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QFormBuilderExtra::m_pluginPaths'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_pluginPaths', value, QStringList)
    #  writes the data member QStringList QFormBuilderExtra::m_pluginPaths
    self.uglySide.call(
        'ritual_set_17QFormBuilderExtra13m_pluginPaths',
        self._valueOf(value),
    )

  @m_customWidgets.SET
  def _setM_customWidgets(
      self,
      value: QMap[str, QDesignerCustomWidgetInterface],
  ) -> None:
    """
    Writes Qt's data member 'QMap<QString, QDesignerCustomWidgetInterface *>
    QFormBuilderExtra::m_customWidgets'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtUiPlugin import QDesignerCustomWidgetInterface
    if isinstance(value, (list, tuple)):
      value = QMap[str, QDesignerCustomWidgetInterface](value)
    if not isinstance(value, QMap[str, QDesignerCustomWidgetInterface]):
      raise TypeException(
          'm_customWidgets', value, QMap[str, QDesignerCustomWidgetInterface])
    #  writes the data member QMap<QString, QDesignerCustomWidgetInterface *>
    #      QFormBuilderExtra::m_customWidgets
    self.uglySide.call(
        'ritual_set_17QFormBuilderExtra15m_customWidgets',
        self._valueOf(value),
    )

  @m_laidout.SET
  def _setM_laidout(self, value: QHash[QObject, 'bool']) -> None:
    """
    Writes Qt's data member 'QHash<QObject *, bool>
    QFormBuilderExtra::m_laidout'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if isinstance(value, (list, tuple)):
      value = QHash[QObject, 'bool'](value)
    if not isinstance(value, QHash[QObject, 'bool']):
      raise TypeException('m_laidout', value, QHash[QObject, 'bool'])
    #  writes the data member QHash<QObject *, bool>
    #      QFormBuilderExtra::m_laidout
    self.uglySide.call(
        'ritual_set_17QFormBuilderExtra9m_laidout', self._valueOf(value),
    )

  @m_actions.SET
  def _setM_actions(self, value: QHash[str, QAction]) -> None:
    """
    Writes Qt's data member 'QHash<QString, QAction *>
    QFormBuilderExtra::m_actions'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if isinstance(value, (list, tuple)):
      value = QHash[str, QAction](value)
    if not isinstance(value, QHash[str, QAction]):
      raise TypeException('m_actions', value, QHash[str, QAction])
    #  writes the data member QHash<QString, QAction *>
    #      QFormBuilderExtra::m_actions
    self.uglySide.call(
        'ritual_set_17QFormBuilderExtra9m_actions', self._valueOf(value),
    )

  @m_actionGroups.SET
  def _setM_actionGroups(self, value: QHash[str, QActionGroup]) -> None:
    """
    Writes Qt's data member 'QHash<QString, QActionGroup *>
    QFormBuilderExtra::m_actionGroups'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QActionGroup
    if isinstance(value, (list, tuple)):
      value = QHash[str, QActionGroup](value)
    if not isinstance(value, QHash[str, QActionGroup]):
      raise TypeException('m_actionGroups', value, QHash[str, QActionGroup])
    #  writes the data member QHash<QString, QActionGroup *>
    #      QFormBuilderExtra::m_actionGroups
    self.uglySide.call(
        'ritual_set_17QFormBuilderExtra14m_actionGroups',
        self._valueOf(value),
    )

  @m_fullyQualifiedEnums.SET
  def _setM_fullyQualifiedEnums(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QFormBuilderExtra::m_fullyQualifiedEnums'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_fullyQualifiedEnums', value, bool)
    #  writes the data member bool QFormBuilderExtra::m_fullyQualifiedEnums
    self.uglySide.call(
        'ritual_set_17QFormBuilderExtra21m_fullyQualifiedEnums', value,
    )

  @m_saveVersion.SET
  def _setM_saveVersion(self, value: QVersionNumber) -> None:
    """
    Writes Qt's data member 'QVersionNumber
    QFormBuilderExtra::m_saveVersion'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QVersionNumber
    if not isinstance(value, QVersionNumber):
      raise TypeException('m_saveVersion', value, QVersionNumber)
    #  writes the data member QVersionNumber QFormBuilderExtra::m_saveVersion
    self.uglySide.call(
        'ritual_set_17QFormBuilderExtra13m_saveVersion',
        self._valueOf(value),
    )

  @m_defaultMargin.SET
  def _setM_defaultMargin(self, value: int) -> None:
    """
    Writes Qt's data member 'int QFormBuilderExtra::m_defaultMargin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_defaultMargin', value, int)
    #  writes the data member int QFormBuilderExtra::m_defaultMargin
    self.uglySide.call(
        'ritual_set_17QFormBuilderExtra15m_defaultMargin', value,
    )

  @m_defaultSpacing.SET
  def _setM_defaultSpacing(self, value: int) -> None:
    """
    Writes Qt's data member 'int QFormBuilderExtra::m_defaultSpacing'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_defaultSpacing', value, int)
    #  writes the data member int QFormBuilderExtra::m_defaultSpacing
    self.uglySide.call(
        'ritual_set_17QFormBuilderExtra16m_defaultSpacing', value,
    )

  @m_workingDirectory.SET
  def _setM_workingDirectory(self, value: QDir) -> None:
    """
    Writes Qt's data member 'QDir QFormBuilderExtra::m_workingDirectory'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QDir
    if not isinstance(value, QDir):
      raise TypeException('m_workingDirectory', value, QDir)
    #  writes the data member QDir QFormBuilderExtra::m_workingDirectory
    self.uglySide.call(
        'ritual_set_17QFormBuilderExtra18m_workingDirectory',
        self._valueOf(value),
    )

  @m_errorString.SET
  def _setM_errorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QFormBuilderExtra::m_errorString'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_errorString', value, str)
    #  writes the data member QString QFormBuilderExtra::m_errorString
    self.uglySide.call(
        'ritual_set_17QFormBuilderExtra13m_errorString', value,
    )

  @m_language.SET
  def _setM_language(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QFormBuilderExtra::m_language'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_language', value, str)
    #  writes the data member QString QFormBuilderExtra::m_language
    self.uglySide.call('ritual_set_17QFormBuilderExtra10m_language', value)

  @m_buddies.SET
  def _setM_buddies(self, value: QHash[QLabel, str]) -> None:
    """
    Writes Qt's data member 'QHash<QLabel *, QString>
    QFormBuilderExtra::m_buddies'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtWidgets import QLabel
    if isinstance(value, (list, tuple)):
      value = QHash[QLabel, str](value)
    if not isinstance(value, QHash[QLabel, str]):
      raise TypeException('m_buddies', value, QHash[QLabel, str])
    #  writes the data member QHash<QLabel *, QString>
    #      QFormBuilderExtra::m_buddies
    self.uglySide.call(
        'ritual_set_17QFormBuilderExtra9m_buddies', self._valueOf(value),
    )

  @m_layoutWidget.SET
  def _setM_layoutWidget(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QFormBuilderExtra::m_layoutWidget'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_layoutWidget', value, bool)
    #  writes the data member bool QFormBuilderExtra::m_layoutWidget
    self.uglySide.call(
        'ritual_set_17QFormBuilderExtra14m_layoutWidget', value,
    )

  @m_resourceBuilder.SET
  def _setM_resourceBuilder(self, value: QResourceBuilder) -> None:
    """
    Writes Qt's data member 'QResourceBuilder *
    QFormBuilderExtra::m_resourceBuilder'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QResourceBuilder
    if not isinstance(value, (QResourceBuilder, NoneType)):
      raise TypeException(
          'm_resourceBuilder', value, QResourceBuilder, NoneType)
    #  writes the data member QResourceBuilder *
    #      QFormBuilderExtra::m_resourceBuilder
    self.uglySide.call(
        'ritual_set_17QFormBuilderExtra17m_resourceBuilder',
        self._addressOf(value),
    )

  @m_textBuilder.SET
  def _setM_textBuilder(self, value: QTextBuilder) -> None:
    """
    Writes Qt's data member 'QTextBuilder *
    QFormBuilderExtra::m_textBuilder'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QTextBuilder
    if not isinstance(value, (QTextBuilder, NoneType)):
      raise TypeException('m_textBuilder', value, QTextBuilder, NoneType)
    #  writes the data member QTextBuilder * QFormBuilderExtra::m_textBuilder
    self.uglySide.call(
        'ritual_set_17QFormBuilderExtra13m_textBuilder',
        self._addressOf(value),
    )

  @m_parentWidgetIsSet.SET
  def _setM_parentWidgetIsSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QFormBuilderExtra::m_parentWidgetIsSet'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_parentWidgetIsSet', value, bool)
    #  writes the data member bool QFormBuilderExtra::m_parentWidgetIsSet
    self.uglySide.call(
        'ritual_set_17QFormBuilderExtra19m_parentWidgetIsSet', value,
    )

  @overload(QWidget)
  @overload(NoneType)
  def setParentWidget(self, w: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QFormBuilderExtra::setParentWidget(const
    QPointer<QWidget> &w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#setParentWidget

    Parameters
    ----------

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFormBuilderExtra::setParentWidget(const QPointer<QWidget> &w)
    self.uglySide.call(
        'ritual_ZN17QFormBuilderExtra15setParentWidgetERK8QPointerI7QWidget'
        'E',
        self._addressOf(w),
    )

  @overload(bool)
  def setProcessingLayoutWidget(self, processing: bool) -> None:
    """
    Calls Qt's 'void QFormBuilderExtra::setProcessingLayoutWidget(bool
    processing)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#setProcessingLayoutWidget

    Parameters
    ----------

    processing : bool
      Passed on as it is.
    """
    #  void QFormBuilderExtra::setProcessingLayoutWidget(bool processing)
    self.uglySide.call(
        'ritual_ZN17QFormBuilderExtra25setProcessingLayoutWidgetEb',
        processing,
    )

  @overload(QResourceBuilder)
  @overload(NoneType)
  def setResourceBuilder(self, builder: Optional[QResourceBuilder]) -> None:
    """
    Calls Qt's 'void QFormBuilderExtra::setResourceBuilder(QResourceBuilder
    *builder)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#setResourceBuilder

    Parameters
    ----------

    builder : Optional[QResourceBuilder]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFormBuilderExtra::setResourceBuilder(QResourceBuilder *builder)
    self.uglySide.call(
        'ritual_ZN17QFormBuilderExtra18setResourceBuilderEP16QResourceBuild'
        'er',
        self._addressOf(builder),
    )

  @overload(QTextBuilder)
  @overload(NoneType)
  def setTextBuilder(self, builder: Optional[QTextBuilder]) -> None:
    """
    Calls Qt's 'void QFormBuilderExtra::setTextBuilder(QTextBuilder
    *builder)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#setTextBuilder

    Parameters
    ----------

    builder : Optional[QTextBuilder]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFormBuilderExtra::setTextBuilder(QTextBuilder *builder)
    self.uglySide.call(
        'ritual_ZN17QFormBuilderExtra14setTextBuilderEP12QTextBuilder',
        self._addressOf(builder),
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
    Notes what was given, for Qt's 'QFormBuilderExtra::QFormBuilderExtra()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#QFormBuilderExtra
    """
    #  QFormBuilderExtra::QFormBuilderExtra()
    self._noteCreation(QFormBuilderExtra, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN17QFormBuilderExtraC1Ev',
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
    Calls Qt's 'void QFormBuilderExtra::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qformbuilderextra.html#clear
    """
    #  void QFormBuilderExtra::clear()
    self.uglySide.call('ritual_ZN17QFormBuilderExtra5clearEv')

  @overload(QIODevice)
  @overload(NoneType)
  def readUi(self, dev: Optional[QIODevice]) -> Optional[DomUI]:
    """
    Calls Qt's 'DomUI *QFormBuilderExtra::readUi(QIODevice *dev)'.

    Qt's own words: https://doc.qt.io/qt-6/qformbuilderextra.html#readUi

    Parameters
    ----------

    dev : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[DomUI]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomUI *QFormBuilderExtra::readUi(QIODevice *dev)
    address = self.uglySide.call(
        'ritual_ZN17QFormBuilderExtra6readUiEP9QIODevice',
        self._addressOf(dev),
    )
    from . import DomUI
    return DomUI._cuteAt(address)

  @overload(QObject, str, QVariant)
  @overload(NoneType, str, QVariant)
  def applyPropertyInternally(
      self,
      o: Optional[QObject],
      propertyName: str,
      value: QVariant,
  ) -> bool:
    """
    Calls Qt's 'bool QFormBuilderExtra::applyPropertyInternally(QObject *o,
    const QString &propertyName, const QVariant &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#applyPropertyInternally

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    propertyName : str
      Passed on as it is: a QString is made of it for the call.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  bool QFormBuilderExtra::applyPropertyInternally(QObject *o, const
    #      QString &propertyName, const QVariant &value)
    return self.uglySide.call(
        'ritual_ZN17QFormBuilderExtra23applyPropertyInternallyEP7QObjectRK7'
        'QStringRK8QVariant',
        self._addressOf(o, 'QObject'), propertyName, self._valueOf(value),
    )

  def applyInternalProperties(self) -> None:
    """
    Calls Qt's 'void QFormBuilderExtra::applyInternalProperties() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#applyInternalProperties
    """
    #  void QFormBuilderExtra::applyInternalProperties() const
    self.uglySide.call(
        'ritual_ZNK17QFormBuilderExtra23applyInternalPropertiesEv',
    )

  @overload(str, DomCustomWidget)
  @overload(str, NoneType)
  def storeCustomWidgetData(
      self,
      className: str,
      d: Optional[DomCustomWidget],
  ) -> None:
    """
    Calls Qt's 'void QFormBuilderExtra::storeCustomWidgetData(const QString
    &className, const DomCustomWidget *d)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#storeCustomWidgetData

    Parameters
    ----------

    className : str
      Passed on as it is: a QString is made of it for the call.

    d : Optional[DomCustomWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFormBuilderExtra::storeCustomWidgetData(const QString
    #      &className, const DomCustomWidget *d)
    self.uglySide.call(
        'ritual_ZN17QFormBuilderExtra21storeCustomWidgetDataERK7QStringPK15'
        'DomCustomWidget',
        className, self._addressOf(d),
    )

  @overload(DomButtonGroups)
  @overload(NoneType)
  def registerButtonGroups(self, groups: Optional[DomButtonGroups]) -> None:
    """
    Calls Qt's 'void QFormBuilderExtra::registerButtonGroups(const
    DomButtonGroups *groups)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#registerButtonGroups

    Parameters
    ----------

    groups : Optional[DomButtonGroups]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFormBuilderExtra::registerButtonGroups(const DomButtonGroups
    #      *groups)
    self.uglySide.call(
        'ritual_ZN17QFormBuilderExtra20registerButtonGroupsEPK15DomButtonGr'
        'oups',
        self._addressOf(groups),
    )

  def clearResourceBuilder(self) -> None:
    """
    Calls Qt's 'void QFormBuilderExtra::clearResourceBuilder()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#clearResourceBuilder
    """
    #  void QFormBuilderExtra::clearResourceBuilder()
    self.uglySide.call(
        'ritual_ZN17QFormBuilderExtra20clearResourceBuilderEv',
    )

  def clearTextBuilder(self) -> None:
    """
    Calls Qt's 'void QFormBuilderExtra::clearTextBuilder()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderextra.html#clearTextBuilder
    """
    #  void QFormBuilderExtra::clearTextBuilder()
    self.uglySide.call('ritual_ZN17QFormBuilderExtra16clearTextBuilderEv')

  @staticmethod
  def buttonGroups(*__, **_) -> Never:
    """
    - Qt's 'const ButtonGroupHash &QFormBuilderExtra::buttonGroups() const':
      gives 'QHash<QString, std::pair<DomButtonGroup *, QButtonGroup *>>',
      which has no cute class yet.
    - Qt's 'ButtonGroupHash &QFormBuilderExtra::buttonGroups()': gives
      'QHash<QString, std::pair<DomButtonGroup *, QButtonGroup *>>', which
      has no cute class yet.
    """
    raise NotImplementedError(
        "'QFormBuilderExtra.buttonGroups' has no cute function yet. Qt's "
        "'const ButtonGroupHash &QFormBuilderExtra::buttonGroups() const': "
        "gives 'QHash<QString, std::pair<DomButtonGroup *, QButtonGroup "
        "*>>', which has no cute class yet. Qt's 'ButtonGroupHash "
        "&QFormBuilderExtra::buttonGroups()': gives 'QHash<QString, "
        "std::pair<DomButtonGroup *, QButtonGroup *>>', which has no cute "
        "class yet.")

  @staticmethod
  def setPixmapProperty(*__, **_) -> Never:
    """
    Qt's 'void QFormBuilderExtra::setPixmapProperty(DomProperty *p, const
    std::pair<QString, QString> &ip)': names 'std::pair<QString, QString>',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QFormBuilderExtra.setPixmapProperty' has no cute function yet. "
        "Qt's 'void QFormBuilderExtra::setPixmapProperty(DomProperty *p, "
        "const std::pair<QString, QString> &ip)': names 'std::pair<QString, "
        "QString>', which has no cute class yet.")
