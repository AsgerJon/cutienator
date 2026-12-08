"""
QQuickAbstractDialog binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickDialogs2/6.12.0/QtQuickDialogs2/private/qquickabstractdialog_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickAbstractDialog to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QObject
from ..QtQml import QQmlParserStatus
from ..QtQuickDialogs2Utils import QQuickDialogType
from ..QtQuickTemplates2 import QQuickPopup

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QPlatformDialogHelper, QWindow
  from ..QtQuick import QQuickItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPlatformDialogHelper = WAIT['QPlatformDialogHelper']
  QWindow = WAIT['QWindow']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickAbstractDialog(QObject, QQmlParserStatus):
  """
  The cute side of Qt's QQuickAbstractDialog: a plain Python object standing
  in front of one C++ QQuickAbstractDialog.

  It is built on the cute 'QObject', as Qt's QQuickAbstractDialog is built on
  Qt's QObject, and has everything that class has. It is built on the cute
  'QQmlParserStatus' as well, as Qt's QQuickAbstractDialog is built on Qt's
  QQmlParserStatus too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickAbstractDialog that has a ritual and that
  Python can call so far, 45 names in all: 'metaObject', 'tr', 'handle',
  'parentWindow', 'setParentWindow', 'resetParentWindow', 'title',
  'setTitle', 'flags', 'setFlags', 'modality', 'setModality', 'isVisible',
  'setVisible', 'result', 'setResult', 'popupType', 'setPopupType',
  'resetPopupType', 'open', 'close', 'accept', 'reject', 'done', 'accepted',
  'rejected', 'parentWindowChanged', 'titleChanged', 'flagsChanged',
  'modalityChanged', 'visibleChanged', 'resultChanged', 'popupTypeChanged',
  'classBegin', 'componentComplete', 'create', 'destroy', 'useNativeDialog',
  'onCreate', 'onShow', 'onHide', 'dialogCode', 'findParentItem',
  'windowForOpen', 'deferredOpen'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickAbstractDialog that Python can
  read are attributes, 13 in all: 'm_result', 'm_parentWindow', 'm_title',
  'm_flags', 'm_modality', 'm_type', 'm_data', 'm_popupType',
  'm_visibleRequested', 'm_visible', 'm_complete',
  'm_parentWindowExplicitlySet', 'm_firstShow'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickAbstractDialog::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickAbstractDialog::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'void QQuickAbstractDialog::qt_qmlMarker_anonymous()': one of Qt's
    own inner workings.
  - Qt's 'QQuickAbstractDialog::~QQuickAbstractDialog()': the destructor:
    Python never removes a C++ QQuickAbstractDialog.
  - Qt's 'QQmlListProperty<QObject> QQuickAbstractDialog::data()': gives a
    type Python has no way to take yet.

  What has no ritual
  ------------------

  2 of the 53 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickAbstractDialog is created at the first use, not by
    'QQuickAbstractDialog(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickAbstractDialog.
  - Qt tells when it has removed the C++ QQuickAbstractDialog. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickAbstractDialog that has no cute function yet,
    'data', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The enums Qt writes inside QQuickAbstractDialog, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class CreateOptions(CuteNum, scoped=True):
    """
    The enum 'QQuickAbstractDialog::CreateOptions' of Qt, with the 2 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    TryAllDialogTypes = Kee[int](0)
    DontTryNativeDialog = Kee[int](1)

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QQuickAbstractDialog::QmlIsAnonymous' of Qt, with the 1 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    yes = Kee[int](1)

  class StandardCode(CuteNum):
    """
    The enum 'QQuickAbstractDialog::StandardCode' of Qt, with the 2 names Qt
    gives in it.
    """

    Rejected = Kee[int](0)
    Accepted = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QQuickAbstractDialog::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickabstractdialog.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickAbstractDialog::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuickDialogs2', 'ritual_ZN20QQuickAbstractDialog2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickAbstractDialog'
  #  The signals Qt declares in QQuickAbstractDialog, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'accepted', 'rejected', 'parentWindowChanged', 'titleChanged',
      'flagsChanged', 'modalityChanged', 'visibleChanged', 'resultChanged',
      'popupTypeChanged',
  )

  #  Qt's QQuickAbstractDialog is built on more than one class. The part of a
  #  C++ QQuickAbstractDialog that belongs to a class after the first begins
  #  somewhere inside the object, and the ritual named for that class gives
  #  where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QQmlParserStatus':
          'ritual_cast_QQuickAbstractDialog_QQmlParserStatus',
  }

  #  A C++ QQuickAbstractDialog Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickAbstractDialog'

  #  The functions Qt calls itself that QQuickAbstractDialog is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'accept': (
          ('_ZN20QQuickAbstractDialog6acceptEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'reject': (
          ('_ZN20QQuickAbstractDialog6rejectEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'done': (
          ('_ZN20QQuickAbstractDialog4doneEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'useNativeDialog': (
          ('_ZNK20QQuickAbstractDialog15useNativeDialogEv',
           ('bool', 'number', ''),
           ()),
      ),
      'onCreate': (
          ('_ZN20QQuickAbstractDialog8onCreateEP21QPlatformDialogHelper',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPlatformDialogHelper'),
           )),
      ),
      'onShow': (
          ('_ZN20QQuickAbstractDialog6onShowEP21QPlatformDialogHelper',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPlatformDialogHelper'),
           )),
      ),
      'onHide': (
          ('_ZN20QQuickAbstractDialog6onHideEP21QPlatformDialogHelper',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPlatformDialogHelper'),
           )),
      ),
      'dialogCode': (
          ('_ZNK20QQuickAbstractDialog10dialogCodeEv',
           ('int', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickAbstractDialog, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_result = Field()
  m_parentWindow = Field()
  m_title = Field()
  m_flags = Field()
  m_modality = Field()
  m_type = Field()
  m_data = Field()
  m_popupType = Field()
  m_visibleRequested = Field()
  m_visible = Field()
  m_complete = Field()
  m_parentWindowExplicitlySet = Field()
  m_firstShow = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_result.GET
  def _getM_result(self) -> int:
    """
    Reads Qt's data member 'int QQuickAbstractDialog::m_result'.
    """
    #  reads the data member int QQuickAbstractDialog::m_result
    return self.uglySide.call('ritual_get_20QQuickAbstractDialog8m_result')

  @m_parentWindow.GET
  def _getM_parentWindow(self) -> Optional[QWindow]:
    """
    Reads Qt's data member 'QWindow * QQuickAbstractDialog::m_parentWindow'.
    """
    #  reads the data member QWindow * QQuickAbstractDialog::m_parentWindow
    address = self.uglySide.call(
        'ritual_get_20QQuickAbstractDialog14m_parentWindow',
    )
    from ..QtGui import QWindow
    return QWindow._cuteAt(address)

  @m_title.GET
  def _getM_title(self) -> str:
    """
    Reads Qt's data member 'QString QQuickAbstractDialog::m_title'.
    """
    #  reads the data member QString QQuickAbstractDialog::m_title
    return self.uglySide.call('ritual_get_20QQuickAbstractDialog7m_title')

  @m_flags.GET
  def _getM_flags(self) -> Qt.WindowFlags:
    """
    Reads Qt's data member 'Qt::WindowFlags QQuickAbstractDialog::m_flags'.
    """
    #  reads the data member Qt::WindowFlags QQuickAbstractDialog::m_flags
    return Qt.WindowFlags(self.uglySide.call(
        'ritual_get_20QQuickAbstractDialog7m_flags',
    ))

  @m_modality.GET
  def _getM_modality(self) -> Qt.WindowModality:
    """
    Reads Qt's data member 'Qt::WindowModality
    QQuickAbstractDialog::m_modality'.
    """
    #  reads the data member Qt::WindowModality
    #      QQuickAbstractDialog::m_modality
    return Qt.WindowModality(self.uglySide.call(
        'ritual_get_20QQuickAbstractDialog10m_modality',
    ))

  @m_type.GET
  def _getM_type(self) -> QQuickDialogType:
    """
    Reads Qt's data member 'QQuickDialogType QQuickAbstractDialog::m_type'.
    """
    #  reads the data member QQuickDialogType QQuickAbstractDialog::m_type
    return QQuickDialogType(self.uglySide.call(
        'ritual_get_20QQuickAbstractDialog6m_type',
    ))

  @m_data.GET
  def _getM_data(self) -> QList[QObject]:
    """
    Reads Qt's data member 'QList<QObject *> QQuickAbstractDialog::m_data' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickAbstractDialog. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QObject *> QQuickAbstractDialog::m_data
    address = self.uglySide.call('ritual_get_20QQuickAbstractDialog6m_data')
    return QList[QObject]._cuteInside(address, self)

  @m_popupType.GET
  def _getM_popupType(self) -> QQuickPopup.PopupType:
    """
    Reads Qt's data member 'QQuickPopup::PopupType
    QQuickAbstractDialog::m_popupType'.
    """
    #  reads the data member QQuickPopup::PopupType
    #      QQuickAbstractDialog::m_popupType
    return QQuickPopup.PopupType(self.uglySide.call(
        'ritual_get_20QQuickAbstractDialog11m_popupType',
    ))

  @m_visibleRequested.GET
  def _getM_visibleRequested(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickAbstractDialog::m_visibleRequested'.
    """
    #  reads the data member bool QQuickAbstractDialog::m_visibleRequested
    return self.uglySide.call(
        'ritual_get_20QQuickAbstractDialog18m_visibleRequested',
    )

  @m_visible.GET
  def _getM_visible(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickAbstractDialog::m_visible'.
    """
    #  reads the data member bool QQuickAbstractDialog::m_visible
    return self.uglySide.call('ritual_get_20QQuickAbstractDialog9m_visible')

  @m_complete.GET
  def _getM_complete(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickAbstractDialog::m_complete'.
    """
    #  reads the data member bool QQuickAbstractDialog::m_complete
    return self.uglySide.call(
        'ritual_get_20QQuickAbstractDialog10m_complete',
    )

  @m_parentWindowExplicitlySet.GET
  def _getM_parentWindowExplicitlySet(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickAbstractDialog::m_parentWindowExplicitlySet'.
    """
    #  reads the data member bool
    #      QQuickAbstractDialog::m_parentWindowExplicitlySet
    return self.uglySide.call(
        'ritual_get_20QQuickAbstractDialog27m_parentWindowExplicitlySet',
    )

  @m_firstShow.GET
  def _getM_firstShow(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickAbstractDialog::m_firstShow'.
    """
    #  reads the data member bool QQuickAbstractDialog::m_firstShow
    return self.uglySide.call(
        'ritual_get_20QQuickAbstractDialog11m_firstShow',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickAbstractDialog::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractdialog.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickAbstractDialog::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20QQuickAbstractDialog10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def handle(self) -> Optional[QPlatformDialogHelper]:
    """
    Calls Qt's 'QPlatformDialogHelper *QQuickAbstractDialog::handle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickabstractdialog.html#handle

    Returns
    -------

    Optional[QPlatformDialogHelper]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformDialogHelper *QQuickAbstractDialog::handle() const
    address = self.uglySide.call('ritual_ZNK20QQuickAbstractDialog6handleEv')
    from ..QtGui import QPlatformDialogHelper
    return QPlatformDialogHelper._cuteAt(address)

  def parentWindow(self) -> Optional[QWindow]:
    """
    Calls Qt's 'QWindow *QQuickAbstractDialog::parentWindow() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractdialog.html#parentWindow

    Returns
    -------

    Optional[QWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWindow *QQuickAbstractDialog::parentWindow() const
    address = self.uglySide.call(
        'ritual_ZNK20QQuickAbstractDialog12parentWindowEv',
    )
    from ..QtGui import QWindow
    return QWindow._cuteAt(address)

  def title(self) -> str:
    """
    Calls Qt's 'QString QQuickAbstractDialog::title() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickabstractdialog.html#title

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickAbstractDialog::title() const
    return self.uglySide.call('ritual_ZNK20QQuickAbstractDialog5titleEv')

  def flags(self) -> Qt.WindowFlags:
    """
    Calls Qt's 'Qt::WindowFlags QQuickAbstractDialog::flags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickabstractdialog.html#flags

    Returns
    -------

    Qt.WindowFlags
      The value standing for the combination Qt gave back.
    """
    #  Qt::WindowFlags QQuickAbstractDialog::flags() const
    return Qt.WindowFlags(self.uglySide.call(
        'ritual_ZNK20QQuickAbstractDialog5flagsEv',
    ))

  def modality(self) -> Qt.WindowModality:
    """
    Calls Qt's 'Qt::WindowModality QQuickAbstractDialog::modality() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickabstractdialog.html#modality

    Returns
    -------

    Qt.WindowModality
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.WindowModality(number)' gives.
    """
    #  Qt::WindowModality QQuickAbstractDialog::modality() const
    return Qt.WindowModality(self.uglySide.call(
        'ritual_ZNK20QQuickAbstractDialog8modalityEv',
    ))

  def isVisible(self) -> bool:
    """
    Calls Qt's 'bool QQuickAbstractDialog::isVisible() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractdialog.html#isVisible
    """
    #  bool QQuickAbstractDialog::isVisible() const
    return self.uglySide.call('ritual_ZNK20QQuickAbstractDialog9isVisibleEv')

  def result(self) -> int:
    """
    Calls Qt's 'int QQuickAbstractDialog::result() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickabstractdialog.html#result
    """
    #  int QQuickAbstractDialog::result() const
    return self.uglySide.call('ritual_ZNK20QQuickAbstractDialog6resultEv')

  def popupType(self) -> QQuickPopup.PopupType:
    """
    Calls Qt's 'QQuickPopup::PopupType QQuickAbstractDialog::popupType()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractdialog.html#popupType

    Returns
    -------

    QQuickPopup.PopupType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQuickPopup.PopupType(number)' gives.
    """
    #  QQuickPopup::PopupType QQuickAbstractDialog::popupType() const
    return QQuickPopup.PopupType(self.uglySide.call(
        'ritual_ZNK20QQuickAbstractDialog9popupTypeEv',
    ))

  def useNativeDialog(self) -> bool:
    """
    Calls Qt's 'bool QQuickAbstractDialog::useNativeDialog() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractdialog.html#useNativeDialog
    """
    #  bool QQuickAbstractDialog::useNativeDialog() const
    ritual = 'ritual_ZNK20QQuickAbstractDialog15useNativeDialogEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QQuickAbstractDialog15useNativeDialogEv'
    return self.uglySide.call(ritual)

  def dialogCode(self) -> int:
    """
    Calls Qt's 'int QQuickAbstractDialog::dialogCode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractdialog.html#dialogCode
    """
    #  int QQuickAbstractDialog::dialogCode() const
    ritual = 'ritual_ZNK20QQuickAbstractDialog10dialogCodeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QQuickAbstractDialog10dialogCodeEv'
    return self.uglySide.call(ritual)

  def findParentItem(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QQuickAbstractDialog::findParentItem() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractdialog.html#findParentItem

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickAbstractDialog::findParentItem() const
    address = self.uglySide.call(
        'ritual_ZNK20QQuickAbstractDialog14findParentItemEv',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  def windowForOpen(self) -> Optional[QWindow]:
    """
    Calls Qt's 'QWindow *QQuickAbstractDialog::windowForOpen() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractdialog.html#windowForOpen

    Returns
    -------

    Optional[QWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWindow *QQuickAbstractDialog::windowForOpen() const
    address = self.uglySide.call(
        'ritual_ZNK20QQuickAbstractDialog13windowForOpenEv',
    )
    from ..QtGui import QWindow
    return QWindow._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_result.SET
  def _setM_result(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickAbstractDialog::m_result'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_result', value, int)
    #  writes the data member int QQuickAbstractDialog::m_result
    self.uglySide.call('ritual_set_20QQuickAbstractDialog8m_result', value)

  @m_parentWindow.SET
  def _setM_parentWindow(self, value: QWindow) -> None:
    """
    Writes Qt's data member 'QWindow * QQuickAbstractDialog::m_parentWindow'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QWindow
    if not isinstance(value, (QWindow, NoneType)):
      raise TypeException('m_parentWindow', value, QWindow, NoneType)
    #  writes the data member QWindow * QQuickAbstractDialog::m_parentWindow
    self.uglySide.call(
        'ritual_set_20QQuickAbstractDialog14m_parentWindow',
        self._addressOf(value),
    )

  @m_title.SET
  def _setM_title(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickAbstractDialog::m_title'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_title', value, str)
    #  writes the data member QString QQuickAbstractDialog::m_title
    self.uglySide.call('ritual_set_20QQuickAbstractDialog7m_title', value)

  @m_flags.SET
  def _setM_flags(self, value: Qt.WindowFlags) -> None:
    """
    Writes Qt's data member 'Qt::WindowFlags QQuickAbstractDialog::m_flags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.WindowFlags):
      raise TypeException('m_flags', value, Qt.WindowFlags)
    #  writes the data member Qt::WindowFlags QQuickAbstractDialog::m_flags
    self.uglySide.call(
        'ritual_set_20QQuickAbstractDialog7m_flags', value.value,
    )

  @m_modality.SET
  def _setM_modality(self, value: Qt.WindowModality) -> None:
    """
    Writes Qt's data member 'Qt::WindowModality
    QQuickAbstractDialog::m_modality'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.WindowModality):
      raise TypeException('m_modality', value, Qt.WindowModality)
    #  writes the data member Qt::WindowModality
    #      QQuickAbstractDialog::m_modality
    self.uglySide.call(
        'ritual_set_20QQuickAbstractDialog10m_modality', value.value,
    )

  @m_type.SET
  def _setM_type(self, value: QQuickDialogType) -> None:
    """
    Writes Qt's data member 'QQuickDialogType QQuickAbstractDialog::m_type'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickDialogType):
      raise TypeException('m_type', value, QQuickDialogType)
    #  writes the data member QQuickDialogType QQuickAbstractDialog::m_type
    self.uglySide.call(
        'ritual_set_20QQuickAbstractDialog6m_type', value.value,
    )

  @m_data.SET
  def _setM_data(self, value: QList[QObject]) -> None:
    """
    Writes Qt's data member 'QList<QObject *> QQuickAbstractDialog::m_data'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QObject](value)
    if not isinstance(value, QList[QObject]):
      raise TypeException('m_data', value, QList[QObject])
    #  writes the data member QList<QObject *> QQuickAbstractDialog::m_data
    self.uglySide.call(
        'ritual_set_20QQuickAbstractDialog6m_data', self._valueOf(value),
    )

  @m_popupType.SET
  def _setM_popupType(self, value: QQuickPopup.PopupType) -> None:
    """
    Writes Qt's data member 'QQuickPopup::PopupType
    QQuickAbstractDialog::m_popupType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickPopup.PopupType):
      raise TypeException('m_popupType', value, QQuickPopup.PopupType)
    #  writes the data member QQuickPopup::PopupType
    #      QQuickAbstractDialog::m_popupType
    self.uglySide.call(
        'ritual_set_20QQuickAbstractDialog11m_popupType', value.value,
    )

  @m_visibleRequested.SET
  def _setM_visibleRequested(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickAbstractDialog::m_visibleRequested'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_visibleRequested', value, bool)
    #  writes the data member bool QQuickAbstractDialog::m_visibleRequested
    self.uglySide.call(
        'ritual_set_20QQuickAbstractDialog18m_visibleRequested', value,
    )

  @m_visible.SET
  def _setM_visible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickAbstractDialog::m_visible'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_visible', value, bool)
    #  writes the data member bool QQuickAbstractDialog::m_visible
    self.uglySide.call('ritual_set_20QQuickAbstractDialog9m_visible', value)

  @m_complete.SET
  def _setM_complete(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickAbstractDialog::m_complete'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_complete', value, bool)
    #  writes the data member bool QQuickAbstractDialog::m_complete
    self.uglySide.call(
        'ritual_set_20QQuickAbstractDialog10m_complete', value,
    )

  @m_parentWindowExplicitlySet.SET
  def _setM_parentWindowExplicitlySet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickAbstractDialog::m_parentWindowExplicitlySet'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_parentWindowExplicitlySet', value, bool)
    #  writes the data member bool
    #      QQuickAbstractDialog::m_parentWindowExplicitlySet
    self.uglySide.call(
        'ritual_set_20QQuickAbstractDialog27m_parentWindowExplicitlySet',
        value,
    )

  @m_firstShow.SET
  def _setM_firstShow(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickAbstractDialog::m_firstShow'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_firstShow', value, bool)
    #  writes the data member bool QQuickAbstractDialog::m_firstShow
    self.uglySide.call(
        'ritual_set_20QQuickAbstractDialog11m_firstShow', value,
    )

  @overload(QWindow)
  @overload(NoneType)
  def setParentWindow(self, window: Optional[QWindow]) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::setParentWindow(QWindow *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractdialog.html#setParentWindow

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickAbstractDialog::setParentWindow(QWindow *window)
    self.uglySide.call(
        'ritual_ZN20QQuickAbstractDialog15setParentWindowEP7QWindow',
        self._addressOf(window),
    )

  @overload(str)
  def setTitle(self, title: str) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::setTitle(const QString &title)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickabstractdialog.html#setTitle

    Parameters
    ----------

    title : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickAbstractDialog::setTitle(const QString &title)
    self.uglySide.call(
        'ritual_ZN20QQuickAbstractDialog8setTitleERK7QString', title,
    )

  @overload(Qt.WindowFlags)
  def setFlags(self, flags: Qt.WindowFlags) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::setFlags(Qt::WindowFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickabstractdialog.html#setFlags

    Parameters
    ----------

    flags : Qt.WindowFlags
      Passed on as its number.
    """
    #  void QQuickAbstractDialog::setFlags(Qt::WindowFlags flags)
    self.uglySide.call(
        'ritual_ZN20QQuickAbstractDialog8setFlagsE6QFlagsIN2Qt10WindowTypeE'
        'E',
        flags.value,
    )

  @overload(Qt.WindowModality)
  def setModality(self, modality: Qt.WindowModality) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::setModality(Qt::WindowModality
    modality)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractdialog.html#setModality

    Parameters
    ----------

    modality : Qt.WindowModality
      Passed on as its number.
    """
    #  void QQuickAbstractDialog::setModality(Qt::WindowModality modality)
    self.uglySide.call(
        'ritual_ZN20QQuickAbstractDialog11setModalityEN2Qt14WindowModalityE',
        modality.value,
    )

  @overload(bool)
  def setVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::setVisible(bool visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractdialog.html#setVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QQuickAbstractDialog::setVisible(bool visible)
    self.uglySide.call(
        'ritual_ZN20QQuickAbstractDialog10setVisibleEb', visible,
    )

  @overload(int)
  def setResult(self, result: int) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::setResult(int result)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractdialog.html#setResult

    Parameters
    ----------

    result : int
      Passed on as it is.
    """
    #  void QQuickAbstractDialog::setResult(int result)
    self.uglySide.call('ritual_ZN20QQuickAbstractDialog9setResultEi', result)

  @overload(QQuickPopup.PopupType)
  def setPopupType(self, popupType: QQuickPopup.PopupType) -> None:
    """
    Calls Qt's 'void
    QQuickAbstractDialog::setPopupType(QQuickPopup::PopupType popupType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractdialog.html#setPopupType

    Parameters
    ----------

    popupType : QQuickPopup.PopupType
      Passed on as its number.
    """
    #  void QQuickAbstractDialog::setPopupType(QQuickPopup::PopupType
    #      popupType)
    self.uglySide.call(
        'ritual_ZN20QQuickAbstractDialog12setPopupTypeEN11QQuickPopup9Popup'
        'TypeE',
        popupType.value,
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

  @overload(QQuickDialogType)
  @overload(QQuickDialogType, QObject)
  @overload(QQuickDialogType, NoneType)
  def __init__(
      self,
      type: QQuickDialogType,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuickAbstractDialog::QQuickAbstractDialog(QQuickDialogType type,
    QObject *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractdialog.html#QQuickAbstractDialog

    Parameters
    ----------

    type : QQuickDialogType
      Passed on as its number.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickAbstractDialog::QQuickAbstractDialog(QQuickDialogType type,
    #      QObject *parent)
    self._noteCreation(QQuickAbstractDialog, lambda: Rituals.callFrom(
        'QtQuickDialogs2',
        'ritual_ZN20QQuickAbstractDialogC1E16QQuickDialogTypeP7QObject',
        type.value, self._addressOf(parent, 'QObject'),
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

  def resetParentWindow(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::resetParentWindow()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractdialog.html#resetParentWindow
    """
    #  void QQuickAbstractDialog::resetParentWindow()
    self.uglySide.call(
        'ritual_ZN20QQuickAbstractDialog17resetParentWindowEv',
    )

  def resetPopupType(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::resetPopupType()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractdialog.html#resetPopupType
    """
    #  void QQuickAbstractDialog::resetPopupType()
    self.uglySide.call('ritual_ZN20QQuickAbstractDialog14resetPopupTypeEv')

  def open(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::open()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickabstractdialog.html#open
    """
    #  void QQuickAbstractDialog::open()
    self.uglySide.call('ritual_ZN20QQuickAbstractDialog4openEv')

  def close(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::close()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickabstractdialog.html#close
    """
    #  void QQuickAbstractDialog::close()
    self.uglySide.call('ritual_ZN20QQuickAbstractDialog5closeEv')

  def accept(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::accept()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickabstractdialog.html#accept
    """
    #  void QQuickAbstractDialog::accept()
    ritual = 'ritual_ZN20QQuickAbstractDialog6acceptEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QQuickAbstractDialog6acceptEv'
    self.uglySide.call(ritual)

  def reject(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::reject()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickabstractdialog.html#reject
    """
    #  void QQuickAbstractDialog::reject()
    ritual = 'ritual_ZN20QQuickAbstractDialog6rejectEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QQuickAbstractDialog6rejectEv'
    self.uglySide.call(ritual)

  @overload(int)
  def done(self, result: int) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::done(int result)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickabstractdialog.html#done

    Parameters
    ----------

    result : int
      Passed on as it is.
    """
    #  void QQuickAbstractDialog::done(int result)
    ritual = 'ritual_ZN20QQuickAbstractDialog4doneEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QQuickAbstractDialog4doneEi'
    self.uglySide.call(ritual, result)

  def accepted(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::accepted()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickabstractdialog.html#accepted
    """
    #  void QQuickAbstractDialog::accepted()
    self.uglySide.call('ritual_ZN20QQuickAbstractDialog8acceptedEv')

  def rejected(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::rejected()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickabstractdialog.html#rejected
    """
    #  void QQuickAbstractDialog::rejected()
    self.uglySide.call('ritual_ZN20QQuickAbstractDialog8rejectedEv')

  def parentWindowChanged(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::parentWindowChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractdialog.html#parentWindowChanged
    """
    #  void QQuickAbstractDialog::parentWindowChanged()
    self.uglySide.call(
        'ritual_ZN20QQuickAbstractDialog19parentWindowChangedEv',
    )

  def titleChanged(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::titleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractdialog.html#titleChanged
    """
    #  void QQuickAbstractDialog::titleChanged()
    self.uglySide.call('ritual_ZN20QQuickAbstractDialog12titleChangedEv')

  def flagsChanged(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::flagsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractdialog.html#flagsChanged
    """
    #  void QQuickAbstractDialog::flagsChanged()
    self.uglySide.call('ritual_ZN20QQuickAbstractDialog12flagsChangedEv')

  def modalityChanged(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::modalityChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractdialog.html#modalityChanged
    """
    #  void QQuickAbstractDialog::modalityChanged()
    self.uglySide.call('ritual_ZN20QQuickAbstractDialog15modalityChangedEv')

  def visibleChanged(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::visibleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractdialog.html#visibleChanged
    """
    #  void QQuickAbstractDialog::visibleChanged()
    self.uglySide.call('ritual_ZN20QQuickAbstractDialog14visibleChangedEv')

  def resultChanged(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::resultChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractdialog.html#resultChanged
    """
    #  void QQuickAbstractDialog::resultChanged()
    self.uglySide.call('ritual_ZN20QQuickAbstractDialog13resultChangedEv')

  def popupTypeChanged(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::popupTypeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractdialog.html#popupTypeChanged
    """
    #  void QQuickAbstractDialog::popupTypeChanged()
    self.uglySide.call('ritual_ZN20QQuickAbstractDialog16popupTypeChangedEv')

  def classBegin(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::classBegin()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractdialog.html#classBegin
    """
    #  void QQuickAbstractDialog::classBegin()
    ritual = 'ritual_ZN20QQuickAbstractDialog10classBeginEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QQuickAbstractDialog10classBeginEv'
    self.uglySide.call(ritual)

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractdialog.html#componentComplete
    """
    #  void QQuickAbstractDialog::componentComplete()
    ritual = 'ritual_ZN20QQuickAbstractDialog17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QQuickAbstractDialog17componentCompleteEv'
    self.uglySide.call(ritual)

  @overload()
  @overload(CreateOptions)
  def create(
      self,
      createOptions: CreateOptions = CreateOptions.TryAllDialogTypes,
  ) -> bool:
    """
    Calls Qt's 'bool QQuickAbstractDialog::create(CreateOptions a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickabstractdialog.html#create

    Parameters
    ----------

    createOptions : CreateOptions
      Passed on as its number. May be left out, as in Qt: it is then
      CreateOptions.TryAllDialogTypes.
    """
    #  bool QQuickAbstractDialog::create(CreateOptions a0)
    return self.uglySide.call(
        'ritual_ZN20QQuickAbstractDialog6createENS_13CreateOptionsE',
        createOptions.value,
    )

  def destroy(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickabstractdialog.html#destroy
    """
    #  void QQuickAbstractDialog::destroy()
    self.uglySide.call('ritual_ZN20QQuickAbstractDialog7destroyEv')

  @overload(QPlatformDialogHelper)
  @overload(NoneType)
  def onCreate(self, dialog: Optional[QPlatformDialogHelper]) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::onCreate(QPlatformDialogHelper
    *dialog)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickabstractdialog.html#onCreate

    Parameters
    ----------

    dialog : Optional[QPlatformDialogHelper]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickAbstractDialog::onCreate(QPlatformDialogHelper *dialog)
    ritual = (
        'ritual_ZN20QQuickAbstractDialog8onCreateEP21QPlatformDialogHelper')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QQuickAbstractDialog8onCreateEP21QPlatformDialogH'
          'elper')
    self.uglySide.call(ritual, self._addressOf(dialog))

  @overload(QPlatformDialogHelper)
  @overload(NoneType)
  def onShow(self, dialog: Optional[QPlatformDialogHelper]) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::onShow(QPlatformDialogHelper
    *dialog)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickabstractdialog.html#onShow

    Parameters
    ----------

    dialog : Optional[QPlatformDialogHelper]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickAbstractDialog::onShow(QPlatformDialogHelper *dialog)
    ritual = (
        'ritual_ZN20QQuickAbstractDialog6onShowEP21QPlatformDialogHelper')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QQuickAbstractDialog6onShowEP21QPlatformDialogHel'
          'per')
    self.uglySide.call(ritual, self._addressOf(dialog))

  @overload(QPlatformDialogHelper)
  @overload(NoneType)
  def onHide(self, dialog: Optional[QPlatformDialogHelper]) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::onHide(QPlatformDialogHelper
    *dialog)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickabstractdialog.html#onHide

    Parameters
    ----------

    dialog : Optional[QPlatformDialogHelper]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickAbstractDialog::onHide(QPlatformDialogHelper *dialog)
    ritual = (
        'ritual_ZN20QQuickAbstractDialog6onHideEP21QPlatformDialogHelper')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QQuickAbstractDialog6onHideEP21QPlatformDialogHel'
          'per')
    self.uglySide.call(ritual, self._addressOf(dialog))

  @overload(QWindow)
  @overload(NoneType)
  def deferredOpen(self, window: Optional[QWindow]) -> None:
    """
    Calls Qt's 'void QQuickAbstractDialog::deferredOpen(QWindow *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractdialog.html#deferredOpen

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickAbstractDialog::deferredOpen(QWindow *window)
    self.uglySide.call(
        'ritual_ZN20QQuickAbstractDialog12deferredOpenEP7QWindow',
        self._addressOf(window),
    )

  @staticmethod
  def data(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QObject> QQuickAbstractDialog::data()': gives a
    type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQuickAbstractDialog.data' has no cute function yet. Qt's "
        "'QQmlListProperty<QObject> QQuickAbstractDialog::data()': gives a "
        "type Python has no way to take yet.")
