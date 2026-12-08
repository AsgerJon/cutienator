"""
qdesigner_internal::ActionEditor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/actioneditor_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means qdesigner_internal::ActionEditor to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from ..QtWidgets import QWidget
from . import qdesigner_internal, QDesignerActionEditorInterface

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QItemSelection, QMetaObject
  from ..QtGui import QAction, QContextMenuEvent
  from ..QtWidgets import QMenu, QToolButton
  from . import QDesignerFormEditorInterface, QDesignerFormWindowInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAction = WAIT['QAction']
  QContextMenuEvent = WAIT['QContextMenuEvent']
  QDesignerFormEditorInterface = WAIT['QDesignerFormEditorInterface']
  QDesignerFormWindowInterface = WAIT['QDesignerFormWindowInterface']
  QItemSelection = WAIT['QItemSelection']
  QMenu = WAIT['QMenu']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ActionEditor(QDesignerActionEditorInterface):
  """
  The cute side of Qt's qdesigner_internal::ActionEditor: a plain Python
  object standing in front of one C++ qdesigner_internal::ActionEditor.

  It is built on the cute 'QDesignerActionEditorInterface', as Qt's
  qdesigner_internal::ActionEditor is built on Qt's
  QDesignerActionEditorInterface, and has everything that class has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::ActionEditor that has a ritual
  and that Python can call so far, 40 names in all: 'metaObject', 'tr',
  'formWindow', 'setFormWindow', 'core', 'actionNew', 'actionDelete',
  'filter', 'manageAction', 'unmanageAction', 'objectNamingMode',
  'setObjectNamingMode', 'actionTextToName', 'createConfigureMenuButton',
  'setFilter', 'mainContainerChanged', 'clearSelection', 'selectAction',
  'slotCurrentItemChanged', 'slotSelectionChanged', 'editAction',
  'editCurrentAction', 'navigateToSlotCurrentAction', 'slotActionChanged',
  'slotNewAction', 'slotDelete', 'resourceImageDropped',
  'slotContextMenuRequested', 'slotViewMode', 'slotSelectAssociatedWidget',
  'slotCopy', 'slotCut', 'slotPaste', 'itemActivated',
  'contextMenuRequested', 'deleteActions', 'copyActions', 'restoreSettings',
  'saveSettings', 'updateViewModeActions'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's
  qdesigner_internal::ActionEditor that Python can read are attributes, 18 in
  all: 'm_core', 'm_formWindow', 'm_actionGroups', 'm_actionView',
  'm_actionNew', 'm_actionEdit', 'm_actionNavigateToSlot', 'm_actionCopy',
  'm_actionCut', 'm_actionPaste', 'm_actionSelectAll', 'm_actionDelete',
  'm_viewModeGroup', 'm_iconViewAction', 'm_listViewAction', 'm_filter',
  'm_filterWidget', 'm_withinSelectAction'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *qdesigner_internal::ActionEditor::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int qdesigner_internal::ActionEditor::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'qdesigner_internal::ActionEditor::~ActionEditor()': the destructor:
    Python never removes a C++ qdesigner_internal::ActionEditor.
  - Qt's 'writes the data member QPointer<QDesignerFormWindowInterface>
    qdesigner_internal::ActionEditor::m_formWindow': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 46 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ qdesigner_internal::ActionEditor is created at the first use, not
    by 'qdesigner_internal::ActionEditor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ qdesigner_internal::ActionEditor.
  - Qt tells when it has removed the C++ qdesigner_internal::ActionEditor.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  """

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
    Calls Qt's 'QString qdesigner_internal::ActionEditor::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html#tr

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
    #  QString qdesigner_internal::ActionEditor::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal12ActionEditor2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def objectNamingMode() -> qdesigner_internal.ObjectNamingMode:
    """
    Calls Qt's 'ObjectNamingMode
    qdesigner_internal::ActionEditor::objectNamingMode()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html

    Returns
    -------

    qdesigner_internal.ObjectNamingMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'qdesigner_internal.ObjectNamingMode(number)' gives.
    """
    #  ObjectNamingMode qdesigner_internal::ActionEditor::objectNamingMode()
    return qdesigner_internal.ObjectNamingMode(Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal12ActionEditor16objectNamingModeEv',
    ))

  @staticmethod
  @overload(qdesigner_internal.ObjectNamingMode)
  def setObjectNamingMode(n: qdesigner_internal.ObjectNamingMode) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::ActionEditor::setObjectNamingMode(ObjectNamingMode
    n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html

    Parameters
    ----------

    n : qdesigner_internal.ObjectNamingMode
      Passed on as its number.
    """
    #  void qdesigner_internal::ActionEditor::setObjectNamingMode(
    #      ObjectNamingMode n)
    Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal12ActionEditor19setObjectNamingModeEN'
        'S_16ObjectNamingModeE',
        n.value,
    )

  @staticmethod
  @overload(str, str)
  def actionTextToName(text: str, prefix: str) -> str:
    """
    Calls Qt's 'QString
    qdesigner_internal::ActionEditor::actionTextToName(const QString &text,
    const QString &prefix)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    prefix : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString qdesigner_internal::ActionEditor::actionTextToName(const
    #      QString &text, const QString &prefix)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal12ActionEditor16actionTextToNameERK7Q'
        'StringS3_',
        text, prefix,
    )

  @staticmethod
  @overload(str, object)
  def createConfigureMenuButton(
      t: str,
      ptrToMenu: object,
  ) -> Optional[QToolButton]:
    """
    Calls Qt's 'QToolButton
    *qdesigner_internal::ActionEditor::createConfigureMenuButton(const
    QString &t, QMenu **ptrToMenu)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html

    Parameters
    ----------

    t : str
      Passed on as it is: a QString is made of it for the call.

    ptrToMenu : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    Optional[QToolButton]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QToolButton
    #      *qdesigner_internal::ActionEditor::createConfigureMenuButton(const
    #      QString &t, QMenu **ptrToMenu)
    ptrToMenu = CuteMixin._memoryOf(ptrToMenu, ctypes.c_void_p, True)
    address = Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal12ActionEditor25createConfigureMenuBu'
        'ttonERK7QStringPP5QMenu',
        t, ptrToMenu[0],
    )
    from ..QtWidgets import QToolButton
    return QToolButton._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::ActionEditor'
  #  The signals Qt declares in qdesigner_internal::ActionEditor, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('itemActivated', 'contextMenuRequested')

  #  A C++ qdesigner_internal::ActionEditor Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_qdesigner_internal_ActionEditor'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::ActionEditor, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_core = Field()
  m_formWindow = Field()
  m_actionGroups = Field()
  m_actionView = Field()
  m_actionNew = Field()
  m_actionEdit = Field()
  m_actionNavigateToSlot = Field()
  m_actionCopy = Field()
  m_actionCut = Field()
  m_actionPaste = Field()
  m_actionSelectAll = Field()
  m_actionDelete = Field()
  m_viewModeGroup = Field()
  m_iconViewAction = Field()
  m_listViewAction = Field()
  m_filter = Field()
  m_filterWidget = Field()
  m_withinSelectAction = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_core.GET
  def _getM_core(self) -> Optional[QDesignerFormEditorInterface]:
    """
    Reads Qt's data member 'QDesignerFormEditorInterface *
    qdesigner_internal::ActionEditor::m_core'.
    """
    #  reads the data member QDesignerFormEditorInterface *
    #      qdesigner_internal::ActionEditor::m_core
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal12ActionEditor6m_core',
    )
    from . import QDesignerFormEditorInterface
    return QDesignerFormEditorInterface._cuteAt(address)

  @m_formWindow.GET
  def _getM_formWindow(self) -> Optional[QDesignerFormWindowInterface]:
    """
    Reads Qt's data member 'QPointer<QDesignerFormWindowInterface>
    qdesigner_internal::ActionEditor::m_formWindow'.
    """
    #  reads the data member QPointer<QDesignerFormWindowInterface>
    #      qdesigner_internal::ActionEditor::m_formWindow
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal12ActionEditor12m_formWindow',
    )
    from . import QDesignerFormWindowInterface
    return QDesignerFormWindowInterface._cuteAt(address)

  @m_actionGroups.GET
  def _getM_actionGroups(self) -> Optional[QListWidget]:
    """
    Reads Qt's data member 'QListWidget *
    qdesigner_internal::ActionEditor::m_actionGroups'.
    """
    #  reads the data member QListWidget *
    #      qdesigner_internal::ActionEditor::m_actionGroups
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal12ActionEditor14m_actionGroups',
    )
    from ..QtWidgets import QListWidget
    return QListWidget._cuteAt(address)

  @m_actionView.GET
  def _getM_actionView(self) -> Optional[qdesigner_internal.ActionView]:
    """
    Reads Qt's data member 'qdesigner_internal::ActionView *
    qdesigner_internal::ActionEditor::m_actionView'.
    """
    #  reads the data member ActionView *
    #      qdesigner_internal::ActionEditor::m_actionView
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal12ActionEditor12m_actionView',
    )
    return qdesigner_internal.ActionView._cuteAt(address)

  @m_actionNew.GET
  def _getM_actionNew(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction *
    qdesigner_internal::ActionEditor::m_actionNew'.
    """
    #  reads the data member QAction *
    #      qdesigner_internal::ActionEditor::m_actionNew
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal12ActionEditor11m_actionNew',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @m_actionEdit.GET
  def _getM_actionEdit(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction *
    qdesigner_internal::ActionEditor::m_actionEdit'.
    """
    #  reads the data member QAction *
    #      qdesigner_internal::ActionEditor::m_actionEdit
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal12ActionEditor12m_actionEdit',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @m_actionNavigateToSlot.GET
  def _getM_actionNavigateToSlot(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction *
    qdesigner_internal::ActionEditor::m_actionNavigateToSlot'.
    """
    #  reads the data member QAction *
    #      qdesigner_internal::ActionEditor::m_actionNavigateToSlot
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal12ActionEditor22m_actionNavigateToS'
        'lot',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @m_actionCopy.GET
  def _getM_actionCopy(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction *
    qdesigner_internal::ActionEditor::m_actionCopy'.
    """
    #  reads the data member QAction *
    #      qdesigner_internal::ActionEditor::m_actionCopy
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal12ActionEditor12m_actionCopy',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @m_actionCut.GET
  def _getM_actionCut(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction *
    qdesigner_internal::ActionEditor::m_actionCut'.
    """
    #  reads the data member QAction *
    #      qdesigner_internal::ActionEditor::m_actionCut
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal12ActionEditor11m_actionCut',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @m_actionPaste.GET
  def _getM_actionPaste(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction *
    qdesigner_internal::ActionEditor::m_actionPaste'.
    """
    #  reads the data member QAction *
    #      qdesigner_internal::ActionEditor::m_actionPaste
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal12ActionEditor13m_actionPaste',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @m_actionSelectAll.GET
  def _getM_actionSelectAll(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction *
    qdesigner_internal::ActionEditor::m_actionSelectAll'.
    """
    #  reads the data member QAction *
    #      qdesigner_internal::ActionEditor::m_actionSelectAll
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal12ActionEditor17m_actionSelectAll',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @m_actionDelete.GET
  def _getM_actionDelete(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction *
    qdesigner_internal::ActionEditor::m_actionDelete'.
    """
    #  reads the data member QAction *
    #      qdesigner_internal::ActionEditor::m_actionDelete
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal12ActionEditor14m_actionDelete',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @m_viewModeGroup.GET
  def _getM_viewModeGroup(self) -> Optional[QActionGroup]:
    """
    Reads Qt's data member 'QActionGroup *
    qdesigner_internal::ActionEditor::m_viewModeGroup'.
    """
    #  reads the data member QActionGroup *
    #      qdesigner_internal::ActionEditor::m_viewModeGroup
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal12ActionEditor15m_viewModeGroup',
    )
    from ..QtGui import QActionGroup
    return QActionGroup._cuteAt(address)

  @m_iconViewAction.GET
  def _getM_iconViewAction(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction *
    qdesigner_internal::ActionEditor::m_iconViewAction'.
    """
    #  reads the data member QAction *
    #      qdesigner_internal::ActionEditor::m_iconViewAction
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal12ActionEditor16m_iconViewAction',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @m_listViewAction.GET
  def _getM_listViewAction(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction *
    qdesigner_internal::ActionEditor::m_listViewAction'.
    """
    #  reads the data member QAction *
    #      qdesigner_internal::ActionEditor::m_listViewAction
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal12ActionEditor16m_listViewAction',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @m_filter.GET
  def _getM_filter(self) -> str:
    """
    Reads Qt's data member 'QString
    qdesigner_internal::ActionEditor::m_filter'.
    """
    #  reads the data member QString
    #      qdesigner_internal::ActionEditor::m_filter
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal12ActionEditor8m_filter',
    )

  @m_filterWidget.GET
  def _getM_filterWidget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QWidget *
    qdesigner_internal::ActionEditor::m_filterWidget'.
    """
    #  reads the data member QWidget *
    #      qdesigner_internal::ActionEditor::m_filterWidget
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal12ActionEditor14m_filterWidget',
    )
    return QWidget._cuteAt(address)

  @m_withinSelectAction.GET
  def _getM_withinSelectAction(self) -> bool:
    """
    Reads Qt's data member 'bool
    qdesigner_internal::ActionEditor::m_withinSelectAction'.
    """
    #  reads the data member bool
    #      qdesigner_internal::ActionEditor::m_withinSelectAction
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal12ActionEditor20m_withinSelectActio'
        'n',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *qdesigner_internal::ActionEditor::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *qdesigner_internal::ActionEditor::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal12ActionEditor10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def formWindow(self) -> Optional[QDesignerFormWindowInterface]:
    """
    Calls Qt's 'QDesignerFormWindowInterface
    *qdesigner_internal::ActionEditor::formWindow() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html#formWindow

    Returns
    -------

    Optional[QDesignerFormWindowInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDesignerFormWindowInterface
    #      *qdesigner_internal::ActionEditor::formWindow() const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal12ActionEditor10formWindowEv',
    )
    from . import QDesignerFormWindowInterface
    return QDesignerFormWindowInterface._cuteAt(address)

  def core(self) -> Optional[QDesignerFormEditorInterface]:
    """
    Calls Qt's 'QDesignerFormEditorInterface
    *qdesigner_internal::ActionEditor::core() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html#core

    Returns
    -------

    Optional[QDesignerFormEditorInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDesignerFormEditorInterface *qdesigner_internal::ActionEditor::core()
    #      const
    ritual = 'ritual_ZNK18qdesigner_internal12ActionEditor4coreEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18qdesigner_internal12ActionEditor4coreEv'
    address = self.uglySide.call(ritual)
    from . import QDesignerFormEditorInterface
    return QDesignerFormEditorInterface._cuteAt(address)

  def actionNew(self) -> Optional[QAction]:
    """
    Calls Qt's 'QAction *qdesigner_internal::ActionEditor::actionNew()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html#actionNew

    Returns
    -------

    Optional[QAction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAction *qdesigner_internal::ActionEditor::actionNew() const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal12ActionEditor9actionNewEv',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  def actionDelete(self) -> Optional[QAction]:
    """
    Calls Qt's 'QAction *qdesigner_internal::ActionEditor::actionDelete()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html#actionDelete

    Returns
    -------

    Optional[QAction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAction *qdesigner_internal::ActionEditor::actionDelete() const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal12ActionEditor12actionDeleteEv',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  def filter(self) -> str:
    """
    Calls Qt's 'QString qdesigner_internal::ActionEditor::filter() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html#filter

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString qdesigner_internal::ActionEditor::filter() const
    return self.uglySide.call(
        'ritual_ZNK18qdesigner_internal12ActionEditor6filterEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_core.SET
  def _setM_core(self, value: QDesignerFormEditorInterface) -> None:
    """
    Writes Qt's data member 'QDesignerFormEditorInterface *
    qdesigner_internal::ActionEditor::m_core'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QDesignerFormEditorInterface
    if not isinstance(value, (QDesignerFormEditorInterface, NoneType)):
      raise TypeException(
          'm_core', value, QDesignerFormEditorInterface, NoneType)
    #  writes the data member QDesignerFormEditorInterface *
    #      qdesigner_internal::ActionEditor::m_core
    self.uglySide.call(
        'ritual_set_18qdesigner_internal12ActionEditor6m_core',
        self._addressOf(value),
    )

  @m_actionGroups.SET
  def _setM_actionGroups(self, value: QListWidget) -> None:
    """
    Writes Qt's data member 'QListWidget *
    qdesigner_internal::ActionEditor::m_actionGroups'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QListWidget
    if not isinstance(value, (QListWidget, NoneType)):
      raise TypeException('m_actionGroups', value, QListWidget, NoneType)
    #  writes the data member QListWidget *
    #      qdesigner_internal::ActionEditor::m_actionGroups
    self.uglySide.call(
        'ritual_set_18qdesigner_internal12ActionEditor14m_actionGroups',
        self._addressOf(value),
    )

  @m_actionView.SET
  def _setM_actionView(self, value: qdesigner_internal.ActionView) -> None:
    """
    Writes Qt's data member 'qdesigner_internal::ActionView *
    qdesigner_internal::ActionEditor::m_actionView'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (qdesigner_internal.ActionView, NoneType)):
      raise TypeException(
          'm_actionView', value, qdesigner_internal.ActionView, NoneType)
    #  writes the data member ActionView *
    #      qdesigner_internal::ActionEditor::m_actionView
    self.uglySide.call(
        'ritual_set_18qdesigner_internal12ActionEditor12m_actionView',
        self._addressOf(value),
    )

  @m_actionNew.SET
  def _setM_actionNew(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction *
    qdesigner_internal::ActionEditor::m_actionNew'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('m_actionNew', value, QAction, NoneType)
    #  writes the data member QAction *
    #      qdesigner_internal::ActionEditor::m_actionNew
    self.uglySide.call(
        'ritual_set_18qdesigner_internal12ActionEditor11m_actionNew',
        self._addressOf(value),
    )

  @m_actionEdit.SET
  def _setM_actionEdit(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction *
    qdesigner_internal::ActionEditor::m_actionEdit'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('m_actionEdit', value, QAction, NoneType)
    #  writes the data member QAction *
    #      qdesigner_internal::ActionEditor::m_actionEdit
    self.uglySide.call(
        'ritual_set_18qdesigner_internal12ActionEditor12m_actionEdit',
        self._addressOf(value),
    )

  @m_actionNavigateToSlot.SET
  def _setM_actionNavigateToSlot(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction *
    qdesigner_internal::ActionEditor::m_actionNavigateToSlot'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('m_actionNavigateToSlot', value, QAction, NoneType)
    #  writes the data member QAction *
    #      qdesigner_internal::ActionEditor::m_actionNavigateToSlot
    self.uglySide.call(
        'ritual_set_18qdesigner_internal12ActionEditor22m_actionNavigateToS'
        'lot',
        self._addressOf(value),
    )

  @m_actionCopy.SET
  def _setM_actionCopy(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction *
    qdesigner_internal::ActionEditor::m_actionCopy'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('m_actionCopy', value, QAction, NoneType)
    #  writes the data member QAction *
    #      qdesigner_internal::ActionEditor::m_actionCopy
    self.uglySide.call(
        'ritual_set_18qdesigner_internal12ActionEditor12m_actionCopy',
        self._addressOf(value),
    )

  @m_actionCut.SET
  def _setM_actionCut(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction *
    qdesigner_internal::ActionEditor::m_actionCut'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('m_actionCut', value, QAction, NoneType)
    #  writes the data member QAction *
    #      qdesigner_internal::ActionEditor::m_actionCut
    self.uglySide.call(
        'ritual_set_18qdesigner_internal12ActionEditor11m_actionCut',
        self._addressOf(value),
    )

  @m_actionPaste.SET
  def _setM_actionPaste(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction *
    qdesigner_internal::ActionEditor::m_actionPaste'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('m_actionPaste', value, QAction, NoneType)
    #  writes the data member QAction *
    #      qdesigner_internal::ActionEditor::m_actionPaste
    self.uglySide.call(
        'ritual_set_18qdesigner_internal12ActionEditor13m_actionPaste',
        self._addressOf(value),
    )

  @m_actionSelectAll.SET
  def _setM_actionSelectAll(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction *
    qdesigner_internal::ActionEditor::m_actionSelectAll'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('m_actionSelectAll', value, QAction, NoneType)
    #  writes the data member QAction *
    #      qdesigner_internal::ActionEditor::m_actionSelectAll
    self.uglySide.call(
        'ritual_set_18qdesigner_internal12ActionEditor17m_actionSelectAll',
        self._addressOf(value),
    )

  @m_actionDelete.SET
  def _setM_actionDelete(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction *
    qdesigner_internal::ActionEditor::m_actionDelete'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('m_actionDelete', value, QAction, NoneType)
    #  writes the data member QAction *
    #      qdesigner_internal::ActionEditor::m_actionDelete
    self.uglySide.call(
        'ritual_set_18qdesigner_internal12ActionEditor14m_actionDelete',
        self._addressOf(value),
    )

  @m_viewModeGroup.SET
  def _setM_viewModeGroup(self, value: QActionGroup) -> None:
    """
    Writes Qt's data member 'QActionGroup *
    qdesigner_internal::ActionEditor::m_viewModeGroup'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QActionGroup
    if not isinstance(value, (QActionGroup, NoneType)):
      raise TypeException('m_viewModeGroup', value, QActionGroup, NoneType)
    #  writes the data member QActionGroup *
    #      qdesigner_internal::ActionEditor::m_viewModeGroup
    self.uglySide.call(
        'ritual_set_18qdesigner_internal12ActionEditor15m_viewModeGroup',
        self._addressOf(value),
    )

  @m_iconViewAction.SET
  def _setM_iconViewAction(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction *
    qdesigner_internal::ActionEditor::m_iconViewAction'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('m_iconViewAction', value, QAction, NoneType)
    #  writes the data member QAction *
    #      qdesigner_internal::ActionEditor::m_iconViewAction
    self.uglySide.call(
        'ritual_set_18qdesigner_internal12ActionEditor16m_iconViewAction',
        self._addressOf(value),
    )

  @m_listViewAction.SET
  def _setM_listViewAction(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction *
    qdesigner_internal::ActionEditor::m_listViewAction'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('m_listViewAction', value, QAction, NoneType)
    #  writes the data member QAction *
    #      qdesigner_internal::ActionEditor::m_listViewAction
    self.uglySide.call(
        'ritual_set_18qdesigner_internal12ActionEditor16m_listViewAction',
        self._addressOf(value),
    )

  @m_filter.SET
  def _setM_filter(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    qdesigner_internal::ActionEditor::m_filter'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_filter', value, str)
    #  writes the data member QString
    #      qdesigner_internal::ActionEditor::m_filter
    self.uglySide.call(
        'ritual_set_18qdesigner_internal12ActionEditor8m_filter', value,
    )

  @m_filterWidget.SET
  def _setM_filterWidget(self, value: QWidget) -> None:
    """
    Writes Qt's data member 'QWidget *
    qdesigner_internal::ActionEditor::m_filterWidget'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QWidget, NoneType)):
      raise TypeException('m_filterWidget', value, QWidget, NoneType)
    #  writes the data member QWidget *
    #      qdesigner_internal::ActionEditor::m_filterWidget
    self.uglySide.call(
        'ritual_set_18qdesigner_internal12ActionEditor14m_filterWidget',
        self._addressOf(value),
    )

  @m_withinSelectAction.SET
  def _setM_withinSelectAction(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    qdesigner_internal::ActionEditor::m_withinSelectAction'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_withinSelectAction', value, bool)
    #  writes the data member bool
    #      qdesigner_internal::ActionEditor::m_withinSelectAction
    self.uglySide.call(
        'ritual_set_18qdesigner_internal12ActionEditor20m_withinSelectActio'
        'n',
        value,
    )

  @overload(QDesignerFormWindowInterface)
  @overload(NoneType)
  def setFormWindow(
      self,
      formWindow: Optional[QDesignerFormWindowInterface],
  ) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ActionEditor::setFormWindow(
    QDesignerFormWindowInterface *formWindow)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html#setFormWindow

    Parameters
    ----------

    formWindow : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::ActionEditor::setFormWindow(
    #      QDesignerFormWindowInterface *formWindow)
    ritual = (
        'ritual_ZN18qdesigner_internal12ActionEditor13setFormWindowEP28QDes'
        'ignerFormWindowInterface')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal12ActionEditor13setFormWindowEP'
          '28QDesignerFormWindowInterface')
    self.uglySide.call(ritual, self._addressOf(formWindow))

  @overload(str)
  def setFilter(self, filter: str) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ActionEditor::setFilter(const
    QString &filter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html#setFilter

    Parameters
    ----------

    filter : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void qdesigner_internal::ActionEditor::setFilter(const QString
    #      &filter)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal12ActionEditor9setFilterERK7QString',
        filter,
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

  @overload(QDesignerFormEditorInterface)
  @overload(NoneType)
  @overload(QDesignerFormEditorInterface, QWidget)
  @overload(QDesignerFormEditorInterface, NoneType)
  @overload(NoneType, QWidget)
  @overload(NoneType, NoneType)
  @overload(QDesignerFormEditorInterface, QWidget, Qt.WindowFlags)
  @overload(QDesignerFormEditorInterface, NoneType, Qt.WindowFlags)
  @overload(NoneType, QWidget, Qt.WindowFlags)
  @overload(NoneType, NoneType, Qt.WindowFlags)
  def __init__(
      self,
      core: Optional[QDesignerFormEditorInterface],
      parent: Optional[QWidget] = None,
      flags: Qt.WindowFlags = Qt.WindowFlags(),
  ) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::ActionEditor::ActionEditor(
    QDesignerFormEditorInterface *core, QWidget *parent, Qt::WindowFlags
    flags)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html#ActionEditor

    Parameters
    ----------

    core : Optional[QDesignerFormEditorInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    flags : Qt.WindowFlags
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.WindowFlags().
    """
    #  qdesigner_internal::ActionEditor::ActionEditor(
    #      QDesignerFormEditorInterface *core, QWidget *parent,
    #      Qt::WindowFlags flags)
    self._noteCreation(ActionEditor, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal12ActionEditorC1EP28QDesignerFormEdit'
        'orInterfaceP7QWidget6QFlagsIN2Qt10WindowTypeEE',
        self._addressOf(core), self._addressOf(parent), flags.value,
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

  @overload(QAction)
  @overload(NoneType)
  def manageAction(self, action: Optional[QAction]) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ActionEditor::manageAction(QAction
    *action)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html#manageAction

    Parameters
    ----------

    action : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::ActionEditor::manageAction(QAction *action)
    ritual = (
        'ritual_ZN18qdesigner_internal12ActionEditor12manageActionEP7QActio'
        'n')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal12ActionEditor12manageActionEP7'
          'QAction')
    self.uglySide.call(ritual, self._addressOf(action))

  @overload(QAction)
  @overload(NoneType)
  def unmanageAction(self, action: Optional[QAction]) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ActionEditor::unmanageAction(QAction
    *action)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html

    Parameters
    ----------

    action : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::ActionEditor::unmanageAction(QAction *action)
    ritual = (
        'ritual_ZN18qdesigner_internal12ActionEditor14unmanageActionEP7QAct'
        'ion')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal12ActionEditor14unmanageActionE'
          'P7QAction')
    self.uglySide.call(ritual, self._addressOf(action))

  def mainContainerChanged(self) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::ActionEditor::mainContainerChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html
    """
    #  void qdesigner_internal::ActionEditor::mainContainerChanged()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal12ActionEditor20mainContainerChangedE'
        'v',
    )

  def clearSelection(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ActionEditor::clearSelection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html
    """
    #  void qdesigner_internal::ActionEditor::clearSelection()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal12ActionEditor14clearSelectionEv',
    )

  @overload(QAction)
  @overload(NoneType)
  def selectAction(self, a: Optional[QAction]) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ActionEditor::selectAction(QAction
    *a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html#selectAction

    Parameters
    ----------

    a : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::ActionEditor::selectAction(QAction *a)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal12ActionEditor12selectActionEP7QActio'
        'n',
        self._addressOf(a),
    )

  @overload(QAction)
  @overload(NoneType)
  def slotCurrentItemChanged(self, item: Optional[QAction]) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::ActionEditor::slotCurrentItemChanged(QAction *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html

    Parameters
    ----------

    item : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::ActionEditor::slotCurrentItemChanged(QAction
    #      *item)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal12ActionEditor22slotCurrentItemChange'
        'dEP7QAction',
        self._addressOf(item),
    )

  @overload(QItemSelection, QItemSelection)
  def slotSelectionChanged(
      self,
      selected: QItemSelection,
      deselected: QItemSelection,
  ) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::ActionEditor::slotSelectionChanged(const
    QItemSelection &selected, const QItemSelection &deselected)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html

    Parameters
    ----------

    selected : QItemSelection
      Passed on as a value: Qt reads the C++ QItemSelection, which stays
      Python's own.

    deselected : QItemSelection
      Passed on as a value: Qt reads the C++ QItemSelection, which stays
      Python's own.
    """
    #  void qdesigner_internal::ActionEditor::slotSelectionChanged(const
    #      QItemSelection &selected, const QItemSelection &deselected)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal12ActionEditor20slotSelectionChangedE'
        'RK14QItemSelectionS3_',
        self._valueOf(selected), self._valueOf(deselected),
    )

  @overload(QAction)
  @overload(NoneType)
  @overload(QAction, int)
  @overload(NoneType, int)
  def editAction(self, item: Optional[QAction], column: int = -1) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ActionEditor::editAction(QAction
    *item, int column)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html#editAction

    Parameters
    ----------

    item : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    column : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  void qdesigner_internal::ActionEditor::editAction(QAction *item, int
    #      column)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal12ActionEditor10editActionEP7QActioni',
        self._addressOf(item), column,
    )

  def editCurrentAction(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ActionEditor::editCurrentAction()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html
    """
    #  void qdesigner_internal::ActionEditor::editCurrentAction()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal12ActionEditor17editCurrentActionEv',
    )

  def navigateToSlotCurrentAction(self) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::ActionEditor::navigateToSlotCurrentAction()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html
    """
    #  void qdesigner_internal::ActionEditor::navigateToSlotCurrentAction()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal12ActionEditor27navigateToSlotCurrent'
        'ActionEv',
    )

  def slotActionChanged(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ActionEditor::slotActionChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html
    """
    #  void qdesigner_internal::ActionEditor::slotActionChanged()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal12ActionEditor17slotActionChangedEv',
    )

  def slotNewAction(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ActionEditor::slotNewAction()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html#slotNewAction
    """
    #  void qdesigner_internal::ActionEditor::slotNewAction()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal12ActionEditor13slotNewActionEv',
    )

  def slotDelete(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ActionEditor::slotDelete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html#slotDelete
    """
    #  void qdesigner_internal::ActionEditor::slotDelete()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal12ActionEditor10slotDeleteEv',
    )

  @overload(str, QAction)
  @overload(str, NoneType)
  def resourceImageDropped(
      self,
      path: str,
      action: Optional[QAction],
  ) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::ActionEditor::resourceImageDropped(const QString
    &path, QAction *action)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    action : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::ActionEditor::resourceImageDropped(const
    #      QString &path, QAction *action)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal12ActionEditor20resourceImageDroppedE'
        'RK7QStringP7QAction',
        path, self._addressOf(action),
    )

  @overload(QContextMenuEvent, QAction)
  @overload(QContextMenuEvent, NoneType)
  @overload(NoneType, QAction)
  @overload(NoneType, NoneType)
  def slotContextMenuRequested(
      self,
      e: Optional[QContextMenuEvent],
      item: Optional[QAction],
  ) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::ActionEditor::slotContextMenuRequested(
    QContextMenuEvent *a0, QAction *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html

    Parameters
    ----------

    e : Optional[QContextMenuEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    item : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::ActionEditor::slotContextMenuRequested(
    #      QContextMenuEvent *a0, QAction *a1)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal12ActionEditor24slotContextMenuReques'
        'tedEP17QContextMenuEventP7QAction',
        self._addressOf(e), self._addressOf(item),
    )

  @overload(QAction)
  @overload(NoneType)
  def slotViewMode(self, a: Optional[QAction]) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ActionEditor::slotViewMode(QAction
    *a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html#slotViewMode

    Parameters
    ----------

    a : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::ActionEditor::slotViewMode(QAction *a)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal12ActionEditor12slotViewModeEP7QActio'
        'n',
        self._addressOf(a),
    )

  @overload(QWidget)
  @overload(NoneType)
  def slotSelectAssociatedWidget(self, w: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::ActionEditor::slotSelectAssociatedWidget(QWidget
    *w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html

    Parameters
    ----------

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::ActionEditor::slotSelectAssociatedWidget(
    #      QWidget *w)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal12ActionEditor26slotSelectAssociatedW'
        'idgetEP7QWidget',
        self._addressOf(w),
    )

  def slotCopy(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ActionEditor::slotCopy()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html#slotCopy
    """
    #  void qdesigner_internal::ActionEditor::slotCopy()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal12ActionEditor8slotCopyEv',
    )

  def slotCut(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ActionEditor::slotCut()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html#slotCut
    """
    #  void qdesigner_internal::ActionEditor::slotCut()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal12ActionEditor7slotCutEv',
    )

  def slotPaste(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ActionEditor::slotPaste()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html#slotPaste
    """
    #  void qdesigner_internal::ActionEditor::slotPaste()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal12ActionEditor9slotPasteEv',
    )

  @overload(QAction, int)
  @overload(NoneType, int)
  def itemActivated(self, item: Optional[QAction], column: int) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ActionEditor::itemActivated(QAction
    *item, int column)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html#itemActivated

    Parameters
    ----------

    item : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    column : int
      Passed on as it is.
    """
    #  void qdesigner_internal::ActionEditor::itemActivated(QAction *item,
    #      int column)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal12ActionEditor13itemActivatedEP7QActi'
        'oni',
        self._addressOf(item), column,
    )

  @overload(QMenu, QAction)
  @overload(QMenu, NoneType)
  @overload(NoneType, QAction)
  @overload(NoneType, NoneType)
  def contextMenuRequested(
      self,
      menu: Optional[QMenu],
      item: Optional[QAction],
  ) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::ActionEditor::contextMenuRequested(QMenu *menu,
    QAction *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html

    Parameters
    ----------

    menu : Optional[QMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    item : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::ActionEditor::contextMenuRequested(QMenu
    #      *menu, QAction *item)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal12ActionEditor20contextMenuRequestedE'
        'P5QMenuP7QAction',
        self._addressOf(menu), self._addressOf(item),
    )

  @overload(QDesignerFormWindowInterface, QList[QAction])
  @overload(NoneType, QList[QAction])
  def deleteActions(
      self,
      formWindow: Optional[QDesignerFormWindowInterface],
      actions: QList[QAction],
  ) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ActionEditor::deleteActions(
    QDesignerFormWindowInterface *formWindow, const ActionList &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html#deleteActions

    Parameters
    ----------

    formWindow : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    actions : QList[QAction]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void qdesigner_internal::ActionEditor::deleteActions(
    #      QDesignerFormWindowInterface *formWindow, const ActionList &a1)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal12ActionEditor13deleteActionsEP28QDes'
        'ignerFormWindowInterfaceRK5QListIP7QActionE',
        self._addressOf(formWindow), self._valueOf(actions),
    )

  @overload(QDesignerFormWindowInterface, QList[QAction])
  @overload(NoneType, QList[QAction])
  def copyActions(
      self,
      formWindow: Optional[QDesignerFormWindowInterface],
      actions: QList[QAction],
  ) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ActionEditor::copyActions(
    QDesignerFormWindowInterface *formWindow, const ActionList &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html#copyActions

    Parameters
    ----------

    formWindow : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    actions : QList[QAction]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void qdesigner_internal::ActionEditor::copyActions(
    #      QDesignerFormWindowInterface *formWindow, const ActionList &a1)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal12ActionEditor11copyActionsEP28QDesig'
        'nerFormWindowInterfaceRK5QListIP7QActionE',
        self._addressOf(formWindow), self._valueOf(actions),
    )

  def restoreSettings(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ActionEditor::restoreSettings()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html
    """
    #  void qdesigner_internal::ActionEditor::restoreSettings()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal12ActionEditor15restoreSettingsEv',
    )

  def saveSettings(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ActionEditor::saveSettings()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html#saveSettings
    """
    #  void qdesigner_internal::ActionEditor::saveSettings()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal12ActionEditor12saveSettingsEv',
    )

  def updateViewModeActions(self) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::ActionEditor::updateViewModeActions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actioneditor.html
    """
    #  void qdesigner_internal::ActionEditor::updateViewModeActions()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal12ActionEditor21updateViewModeActions'
        'Ev',
    )
