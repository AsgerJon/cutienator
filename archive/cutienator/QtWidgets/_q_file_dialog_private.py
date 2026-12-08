"""
QFileDialogPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qfiledialog_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QFileDialogPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QDir, QList, QStringList
from . import QDialog, QDialogPrivate, QFileDialog

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QModelIndex, QPoint, QUrl
  from ..QtGui import QAction, QKeyEvent, QPlatformDialogHelper
  from ..QtGui import QPlatformFileDialogHelper
  from . import QAbstractItemView, QFileDialogArgs, QLineEdit
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAction = WAIT['QAction']
  QFileDialogArgs = WAIT['QFileDialogArgs']
  QKeyEvent = WAIT['QKeyEvent']
  QModelIndex = WAIT['QModelIndex']
  QPlatformDialogHelper = WAIT['QPlatformDialogHelper']
  QPoint = WAIT['QPoint']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFileDialogPrivate(QDialogPrivate):
  """
  The cute side of Qt's QFileDialogPrivate: a plain Python object standing in
  front of one C++ QFileDialogPrivate.

  It is built on the cute 'QDialogPrivate', as Qt's QFileDialogPrivate is
  built on Qt's QDialogPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QFileDialogPrivate that has a ritual and that Python
  can call so far, 81 names in all: 'q_func', 'platformFileDialogHelper',
  'createToolButtons', 'createMenuActions', 'createWidgets', 'init',
  'itemViewKeyboardEvent', 'getEnvironmentVariable', 'typedFiles',
  'userSelectedFiles', 'addDefaultSuffixToFiles', 'addDefaultSuffixToUrls',
  'removeDirectory', 'setLabelTextControl', 'updateLookInLabel',
  'updateFileNameLabel', 'updateFileTypeLabel', 'updateOkButtonText',
  'updateCancelButtonText', 'mapToSource', 'mapFromSource', 'rootPath',
  'lineEdit', 'maxNameLength', 'basename', 'filterForMode', 'currentView',
  'toInternal', 'saveSettings', 'restoreFromSettings', 'restoreWidgetState',
  'setLastVisitedDirectory', 'retranslateWindowTitle', 'retranslateStrings',
  'emitFilesSelected', 'saveHistorySelection', 'goHome', 'pathChanged',
  'navigate', 'navigateBackward', 'navigateForward', 'navigateToParent',
  'createDirectory', 'showListView', 'showDetailsView', 'showContextMenu',
  'renameCurrent', 'deleteCurrent', 'showHidden', 'showHeader',
  'updateOkButton', 'currentChanged', 'enterDirectory', 'emitUrlSelected',
  'emitUrlsSelected', 'nativeCurrentChanged', 'nativeEnterDirectory',
  'goToDirectory', 'useNameFilter', 'selectionChanged', 'goToUrl',
  'autoCompleteFileName', 'rowsInserted', 'fileRenamed', 'canBeNativeDialog',
  'setVisible', 'usingWidgets', 'setDirectory_sys', 'directory_sys',
  'selectFile_sys', 'selectedFiles_sys', 'setFilter_sys',
  'selectMimeTypeFilter_sys', 'selectedMimeTypeFilter_sys',
  'selectNameFilter_sys', 'selectedNameFilter_sys', 'initHelper',
  'helperPrepareShow', 'helperDone', 'itemNotFound', 'itemAlreadyExists'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QFileDialogPrivate that Python can read are attributes, 20 in all:
  'proxyModel', 'watching', 'model', 'completer', 'setWindowTitle',
  'currentHistory', 'currentHistoryLocation', 'renameAction', 'deleteAction',
  'showHiddenAction', 'newFolderAction', 'useDefaultCaption', 'acceptLabel',
  'receiverToDisconnectOnClose', 'memberToDisconnectOnClose',
  'signalToDisconnectOnClose', 'options', 'splitterState', 'headerData',
  'sidebarUrls'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QFileDialog *QFileDialogPrivate::q_func() const': takes in
    Python what 'QFileDialog *QFileDialogPrivate::q_func()' takes.
  - Qt's 'QFileDialogPrivate::~QFileDialogPrivate()': the destructor: Python
    never removes a C++ QFileDialogPrivate.
  - Qt's 'writes the data member QPointer<QObject>
    QFileDialogPrivate::receiverToDisconnectOnClose': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member QSharedPointer<QFileDialogOptions>
    QFileDialogPrivate::options': a data member of a type Python has no way
    to hand over yet.

  What has no ritual
  ------------------

  7 of the 91 functions Qt declares: 4 forbidden; 3 Qt's library has no name
  for it, and its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QFileDialogPrivate is created at the first use, not by
    'QFileDialogPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QFileDialogPrivate.
  - Each name of Qt's QFileDialogPrivate that has no cute function yet,
    'rootIndex', 'select', 'setRootIndex', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QFileDialogPrivate, each a class in here as
  #  in C++.

  class HistoryItem(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QFileDialogPrivate::HistoryItem: a plain Python
    object standing in front of one C++ QFileDialogPrivate::HistoryItem.

    C++ hands a QFileDialogPrivate::HistoryItem around as a copy, so every
    C++ QFileDialogPrivate::HistoryItem behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QFileDialogPrivate::HistoryItem yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QFileDialogPrivate::HistoryItem that Python can read are attributes, 2 in
    all: 'path', 'selection'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QFileDialogPrivate::HistoryItem::~HistoryItem()': the destructor:
      Python removes its C++ QFileDialogPrivate::HistoryItem by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QFileDialogPrivate::HistoryItem is created at the first use,
      not by 'QFileDialogPrivate::HistoryItem(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QFileDialogPrivate::HistoryItem back gives a copy
      the ritual made for Python, in a new cute
      QFileDialogPrivate::HistoryItem.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QFileDialogPrivate::HistoryItem'

    #  Qt's '~QFileDialogPrivate::HistoryItem()'. Naming it makes this a
    #  value class: Python owns every C++ QFileDialogPrivate::HistoryItem
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18QFileDialogPrivate11HistoryItemD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QFileDialogPrivate::HistoryItem, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    path = Field()
    selection = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @path.GET
    def _getPath(self) -> str:
      """
      Reads Qt's data member 'QString QFileDialogPrivate::HistoryItem::path'.
      """
      #  reads the data member QString QFileDialogPrivate::HistoryItem::path
      return self.uglySide.call(
          'ritual_get_18QFileDialogPrivate11HistoryItem4path',
      )

    @selection.GET
    def _getSelection(self) -> QList[QPersistentModelIndex]:
      """
      Reads Qt's data member 'QFileDialogPrivate::PersistentModelIndexList
      QFileDialogPrivate::HistoryItem::selection' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QFileDialogPrivate::HistoryItem. It keeps this object alive while it is
      held.
      """
      #  reads the data member PersistentModelIndexList
      #      QFileDialogPrivate::HistoryItem::selection
      address = self.uglySide.call(
          'ritual_get_18QFileDialogPrivate11HistoryItem9selection',
      )
      from ..QtCore import QPersistentModelIndex
      return QList[QPersistentModelIndex]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @path.SET
    def _setPath(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QFileDialogPrivate::HistoryItem::path'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('path', value, str)
      #  writes the data member QString QFileDialogPrivate::HistoryItem::path
      self.uglySide.call(
          'ritual_set_18QFileDialogPrivate11HistoryItem4path', value,
      )

    @selection.SET
    def _setSelection(self, value: QList[QPersistentModelIndex]) -> None:
      """
      Writes Qt's data member 'QFileDialogPrivate::PersistentModelIndexList
      QFileDialogPrivate::HistoryItem::selection'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPersistentModelIndex
      if isinstance(value, (list, tuple)):
        value = QList[QPersistentModelIndex](value)
      if not isinstance(value, QList[QPersistentModelIndex]):
        raise TypeException('selection', value, QList[QPersistentModelIndex])
      #  writes the data member PersistentModelIndexList
      #      QFileDialogPrivate::HistoryItem::selection
      self.uglySide.call(
          'ritual_set_18QFileDialogPrivate11HistoryItem9selection',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> HistoryItem:
      """
      Gives a new QFileDialogPrivate::HistoryItem made by Qt's copy
      constructor: a C++ QFileDialogPrivate::HistoryItem of its own, which
      Python owns, holding what this one holds.
      """
      return QFileDialogPrivate.HistoryItem(self)

    def __deepcopy__(self, memo: dict) -> HistoryItem:
      """As '__copy__': C++ copies a QFileDialogPrivate::HistoryItem whole."""
      return QFileDialogPrivate.HistoryItem(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QFileDialogPrivate::HistoryItem::HistoryItem()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qfiledialogprivate-historyitem.html#HistoryItem
      """
      #  QFileDialogPrivate::HistoryItem::HistoryItem()
      self._noteCreation(
          QFileDialogPrivate.HistoryItem, lambda: Rituals.callFrom(
              'QtWidgets', 'ritual_ZN18QFileDialogPrivate11HistoryItemC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QFileDialogPrivate.HistoryItem) -> None:
      """
      Notes what was given, for Qt's
      'QFileDialogPrivate::HistoryItem::HistoryItem(const
      QFileDialogPrivate::HistoryItem &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qfiledialogprivate-historyitem.html#HistoryItem

      Parameters
      ----------

      other : QFileDialogPrivate.HistoryItem
        Passed on as a value: Qt reads the C++
        QFileDialogPrivate::HistoryItem, which stays Python's own.
      """
      #  QFileDialogPrivate::HistoryItem::HistoryItem(const
      #      QFileDialogPrivate::HistoryItem &other)
      self._noteCreation(
          QFileDialogPrivate.HistoryItem, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN18QFileDialogPrivate11HistoryItemC1ERKS0_',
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

  #  Qt's 'QList<QFileDialogPrivate::HistoryItem>': the list of
  #  QFileDialogPrivate::HistoryItem, which 'QList[HistoryItem]' gives. It is
  #  made here, so that there is one as soon as there can be a
  #  QFileDialogPrivate::HistoryItem.
  QList.createSpecialization(
      HistoryItem, 'value',
      make='ritual_list_make_QFileDialogPrivate__HistoryItem',
      add='ritual_list_add_QFileDialogPrivate__HistoryItem',
      size='ritual_list_size_QFileDialogPrivate__HistoryItem',
      at='ritual_list_at_QFileDialogPrivate__HistoryItem',
      drop='ritual_list_drop_QFileDialogPrivate__HistoryItem',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  def maxNameLength(path: str) -> int:
    """
    Calls Qt's 'long QFileDialogPrivate::maxNameLength(const QString &path)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#maxNameLength

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  long QFileDialogPrivate::maxNameLength(const QString &path)
    return Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN18QFileDialogPrivate13maxNameLengthERK7QString',
        path,
    )

  @staticmethod
  @overload(str)
  def toInternal(path: str) -> str:
    """
    Calls Qt's 'QString QFileDialogPrivate::toInternal(const QString &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialogprivate.html#toInternal

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileDialogPrivate::toInternal(const QString &path)
    return Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QFileDialogPrivate10toInternalERK7QString',
        path,
    )

  @staticmethod
  @overload(QUrl)
  def setLastVisitedDirectory(dir: QUrl) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::setLastVisitedDirectory(const QUrl
    &dir)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#setLastVisitedDirectory

    Parameters
    ----------

    dir : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QFileDialogPrivate::setLastVisitedDirectory(const QUrl &dir)
    Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN18QFileDialogPrivate23setLastVisitedDirectoryERK4QUrl',
        CuteMixin._valueOf(dir),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFileDialogPrivate'

  #  A C++ QFileDialogPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QFileDialogPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFileDialogPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  proxyModel = Field()
  watching = Field()
  model = Field()
  completer = Field()
  setWindowTitle = Field()
  currentHistory = Field()
  currentHistoryLocation = Field()
  renameAction = Field()
  deleteAction = Field()
  showHiddenAction = Field()
  newFolderAction = Field()
  useDefaultCaption = Field()
  acceptLabel = Field()
  receiverToDisconnectOnClose = Field()
  memberToDisconnectOnClose = Field()
  signalToDisconnectOnClose = Field()
  options = Field()
  splitterState = Field()
  headerData = Field()
  sidebarUrls = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @proxyModel.GET
  def _getProxyModel(self) -> Optional[QAbstractProxyModel]:
    """
    Reads Qt's data member 'QAbstractProxyModel *
    QFileDialogPrivate::proxyModel'.
    """
    #  reads the data member QAbstractProxyModel *
    #      QFileDialogPrivate::proxyModel
    address = self.uglySide.call(
        'ritual_get_18QFileDialogPrivate10proxyModel',
    )
    from ..QtCore import QAbstractProxyModel
    return QAbstractProxyModel._cuteAt(address)

  @watching.GET
  def _getWatching(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QFileDialogPrivate::watching' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QFileDialogPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QStringList QFileDialogPrivate::watching
    address = self.uglySide.call('ritual_get_18QFileDialogPrivate8watching')
    return QStringList._cuteInside(address, self)

  @model.GET
  def _getModel(self) -> Optional[QFileSystemModel]:
    """
    Reads Qt's data member 'QFileSystemModel * QFileDialogPrivate::model'.
    """
    #  reads the data member QFileSystemModel * QFileDialogPrivate::model
    address = self.uglySide.call('ritual_get_18QFileDialogPrivate5model')
    from ..QtGui import QFileSystemModel
    return QFileSystemModel._cuteAt(address)

  @completer.GET
  def _getCompleter(self) -> Optional[QFSCompleter]:
    """
    Reads Qt's data member 'QFSCompleter * QFileDialogPrivate::completer'.
    """
    #  reads the data member QFSCompleter * QFileDialogPrivate::completer
    address = self.uglySide.call('ritual_get_18QFileDialogPrivate9completer')
    from . import QFSCompleter
    return QFSCompleter._cuteAt(address)

  @setWindowTitle.GET
  def _getSetWindowTitle(self) -> str:
    """
    Reads Qt's data member 'QString QFileDialogPrivate::setWindowTitle'.
    """
    #  reads the data member QString QFileDialogPrivate::setWindowTitle
    return self.uglySide.call(
        'ritual_get_18QFileDialogPrivate14setWindowTitle',
    )

  @currentHistory.GET
  def _getCurrentHistory(self) -> QList[HistoryItem]:
    """
    Reads Qt's data member 'QList<QFileDialogPrivate::HistoryItem>
    QFileDialogPrivate::currentHistory' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QFileDialogPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<HistoryItem>
    #      QFileDialogPrivate::currentHistory
    address = self.uglySide.call(
        'ritual_get_18QFileDialogPrivate14currentHistory',
    )
    return QList[QFileDialogPrivate.HistoryItem]._cuteInside(address, self)

  @currentHistoryLocation.GET
  def _getCurrentHistoryLocation(self) -> int:
    """
    Reads Qt's data member 'int QFileDialogPrivate::currentHistoryLocation'.
    """
    #  reads the data member int QFileDialogPrivate::currentHistoryLocation
    return self.uglySide.call(
        'ritual_get_18QFileDialogPrivate22currentHistoryLocation',
    )

  @renameAction.GET
  def _getRenameAction(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction * QFileDialogPrivate::renameAction'.
    """
    #  reads the data member QAction * QFileDialogPrivate::renameAction
    address = self.uglySide.call(
        'ritual_get_18QFileDialogPrivate12renameAction',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @deleteAction.GET
  def _getDeleteAction(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction * QFileDialogPrivate::deleteAction'.
    """
    #  reads the data member QAction * QFileDialogPrivate::deleteAction
    address = self.uglySide.call(
        'ritual_get_18QFileDialogPrivate12deleteAction',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @showHiddenAction.GET
  def _getShowHiddenAction(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction * QFileDialogPrivate::showHiddenAction'.
    """
    #  reads the data member QAction * QFileDialogPrivate::showHiddenAction
    address = self.uglySide.call(
        'ritual_get_18QFileDialogPrivate16showHiddenAction',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @newFolderAction.GET
  def _getNewFolderAction(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction * QFileDialogPrivate::newFolderAction'.
    """
    #  reads the data member QAction * QFileDialogPrivate::newFolderAction
    address = self.uglySide.call(
        'ritual_get_18QFileDialogPrivate15newFolderAction',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @useDefaultCaption.GET
  def _getUseDefaultCaption(self) -> bool:
    """
    Reads Qt's data member 'bool QFileDialogPrivate::useDefaultCaption'.
    """
    #  reads the data member bool QFileDialogPrivate::useDefaultCaption
    return self.uglySide.call(
        'ritual_get_18QFileDialogPrivate17useDefaultCaption',
    )

  @acceptLabel.GET
  def _getAcceptLabel(self) -> str:
    """
    Reads Qt's data member 'QString QFileDialogPrivate::acceptLabel'.
    """
    #  reads the data member QString QFileDialogPrivate::acceptLabel
    return self.uglySide.call('ritual_get_18QFileDialogPrivate11acceptLabel')

  @receiverToDisconnectOnClose.GET
  def _getReceiverToDisconnectOnClose(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QPointer<QObject>
    QFileDialogPrivate::receiverToDisconnectOnClose'.
    """
    #  reads the data member QPointer<QObject>
    #      QFileDialogPrivate::receiverToDisconnectOnClose
    address = self.uglySide.call(
        'ritual_get_18QFileDialogPrivate27receiverToDisconnectOnClose',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @memberToDisconnectOnClose.GET
  def _getMemberToDisconnectOnClose(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QFileDialogPrivate::memberToDisconnectOnClose' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QFileDialogPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QFileDialogPrivate::memberToDisconnectOnClose
    address = self.uglySide.call(
        'ritual_get_18QFileDialogPrivate25memberToDisconnectOnClose',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @signalToDisconnectOnClose.GET
  def _getSignalToDisconnectOnClose(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QFileDialogPrivate::signalToDisconnectOnClose' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QFileDialogPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QFileDialogPrivate::signalToDisconnectOnClose
    address = self.uglySide.call(
        'ritual_get_18QFileDialogPrivate25signalToDisconnectOnClose',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @options.GET
  def _getOptions(self) -> Optional[QFileDialogOptions]:
    """
    Reads Qt's data member 'QSharedPointer<QFileDialogOptions>
    QFileDialogPrivate::options'.
    """
    #  reads the data member QSharedPointer<QFileDialogOptions>
    #      QFileDialogPrivate::options
    address = self.uglySide.call('ritual_get_18QFileDialogPrivate7options')
    from ..QtGui import QFileDialogOptions
    return QFileDialogOptions._cuteShared(
        address,
        'QtWidgets',
        'QFileDialogPrivate__qsp_QFileDialogOptions')

  @splitterState.GET
  def _getSplitterState(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QFileDialogPrivate::splitterState' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QFileDialogPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QFileDialogPrivate::splitterState
    address = self.uglySide.call(
        'ritual_get_18QFileDialogPrivate13splitterState',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @headerData.GET
  def _getHeaderData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QFileDialogPrivate::headerData' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QFileDialogPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QFileDialogPrivate::headerData
    address = self.uglySide.call(
        'ritual_get_18QFileDialogPrivate10headerData',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @sidebarUrls.GET
  def _getSidebarUrls(self) -> QList[QUrl]:
    """
    Reads Qt's data member 'QList<QUrl> QFileDialogPrivate::sidebarUrls' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QFileDialogPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QUrl> QFileDialogPrivate::sidebarUrls
    address = self.uglySide.call(
        'ritual_get_18QFileDialogPrivate11sidebarUrls',
    )
    from ..QtCore import QUrl
    return QList[QUrl]._cuteInside(address, self)

  def platformFileDialogHelper(self) -> Optional[QPlatformFileDialogHelper]:
    """
    Calls Qt's 'QPlatformFileDialogHelper
    *QFileDialogPrivate::platformFileDialogHelper() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#platformFileDialogHelper

    Returns
    -------

    Optional[QPlatformFileDialogHelper]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformFileDialogHelper
    #      *QFileDialogPrivate::platformFileDialogHelper() const
    address = self.uglySide.call(
        'ritual_ZNK18QFileDialogPrivate24platformFileDialogHelperEv',
    )
    from ..QtGui import QPlatformFileDialogHelper
    return QPlatformFileDialogHelper._cuteAt(address)

  def typedFiles(self) -> QStringList:
    """
    Calls Qt's 'QStringList QFileDialogPrivate::typedFiles() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialogprivate.html#typedFiles

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QFileDialogPrivate::typedFiles() const
    address = self.uglySide.call(
        'ritual_ZNK18QFileDialogPrivate10typedFilesEv',
    )
    return QStringList._cuteOwning(address)

  def userSelectedFiles(self) -> QList[QUrl]:
    """
    Calls Qt's 'QList<QUrl> QFileDialogPrivate::userSelectedFiles() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#userSelectedFiles

    Returns
    -------

    QList[QUrl]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QUrl> QFileDialogPrivate::userSelectedFiles() const
    address = self.uglySide.call(
        'ritual_ZNK18QFileDialogPrivate17userSelectedFilesEv',
    )
    from ..QtCore import QUrl
    return QList[QUrl]._cuteOwning(address)

  @overload(QStringList)
  def addDefaultSuffixToFiles(self, filesToFix: QStringList) -> QStringList:
    """
    Calls Qt's 'QStringList QFileDialogPrivate::addDefaultSuffixToFiles(const
    QStringList &filesToFix) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#addDefaultSuffixToFiles

    Parameters
    ----------

    filesToFix : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QFileDialogPrivate::addDefaultSuffixToFiles(const
    #      QStringList &filesToFix) const
    address = self.uglySide.call(
        'ritual_ZNK18QFileDialogPrivate23addDefaultSuffixToFilesERK5QListI7'
        'QStringE',
        self._valueOf(filesToFix),
    )
    return QStringList._cuteOwning(address)

  @overload(QList[QUrl])
  def addDefaultSuffixToUrls(self, urlsToFix: QList[QUrl]) -> QList[QUrl]:
    """
    Calls Qt's 'QList<QUrl> QFileDialogPrivate::addDefaultSuffixToUrls(const
    QList<QUrl> &urlsToFix) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#addDefaultSuffixToUrls

    Parameters
    ----------

    urlsToFix : QList[QUrl]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QList[QUrl]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QUrl> QFileDialogPrivate::addDefaultSuffixToUrls(const
    #      QList<QUrl> &urlsToFix) const
    address = self.uglySide.call(
        'ritual_ZNK18QFileDialogPrivate22addDefaultSuffixToUrlsERK5QListI4Q'
        'UrlE',
        self._valueOf(urlsToFix),
    )
    from ..QtCore import QUrl
    return QList[QUrl]._cuteOwning(address)

  @overload(QModelIndex)
  def mapToSource(self, index: QModelIndex) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QFileDialogPrivate::mapToSource(const QModelIndex
    &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#mapToSource

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QFileDialogPrivate::mapToSource(const QModelIndex &index)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK18QFileDialogPrivate11mapToSourceERK11QModelIndex',
        self._valueOf(index),
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(QModelIndex)
  def mapFromSource(self, index: QModelIndex) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QFileDialogPrivate::mapFromSource(const
    QModelIndex &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#mapFromSource

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QFileDialogPrivate::mapFromSource(const QModelIndex
    #      &index) const
    address = self.uglySide.call(
        'ritual_ZNK18QFileDialogPrivate13mapFromSourceERK11QModelIndex',
        self._valueOf(index),
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  def rootPath(self) -> str:
    """
    Calls Qt's 'QString QFileDialogPrivate::rootPath() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialogprivate.html#rootPath

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileDialogPrivate::rootPath() const
    return self.uglySide.call('ritual_ZNK18QFileDialogPrivate8rootPathEv')

  def lineEdit(self) -> Optional[QLineEdit]:
    """
    Calls Qt's 'QLineEdit *QFileDialogPrivate::lineEdit() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialogprivate.html#lineEdit

    Returns
    -------

    Optional[QLineEdit]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLineEdit *QFileDialogPrivate::lineEdit() const
    address = self.uglySide.call('ritual_ZNK18QFileDialogPrivate8lineEditEv')
    from . import QLineEdit
    return QLineEdit._cuteAt(address)

  @overload(str)
  def basename(self, path: str) -> str:
    """
    Calls Qt's 'QString QFileDialogPrivate::basename(const QString &path)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialogprivate.html#basename

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileDialogPrivate::basename(const QString &path) const
    return self.uglySide.call(
        'ritual_ZNK18QFileDialogPrivate8basenameERK7QString', path,
    )

  @overload(QDir.Filters)
  def filterForMode(self, filters: QDir.Filters) -> QDir.Filters:
    """
    Calls Qt's 'QDir::Filters QFileDialogPrivate::filterForMode(QDir::Filters
    filters) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#filterForMode

    Parameters
    ----------

    filters : QDir.Filters
      Passed on as its number.

    Returns
    -------

    QDir.Filters
      The value standing for the combination Qt gave back.
    """
    #  QDir::Filters QFileDialogPrivate::filterForMode(QDir::Filters filters)
    #      const
    return QDir.Filters(self.uglySide.call(
        'ritual_ZNK18QFileDialogPrivate13filterForModeE6QFlagsIN4QDir6Filte'
        'rEE',
        filters.value,
    ))

  def currentView(self) -> Optional[QAbstractItemView]:
    """
    Calls Qt's 'QAbstractItemView *QFileDialogPrivate::currentView() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#currentView

    Returns
    -------

    Optional[QAbstractItemView]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractItemView *QFileDialogPrivate::currentView() const
    address = self.uglySide.call(
        'ritual_ZNK18QFileDialogPrivate11currentViewEv',
    )
    from . import QAbstractItemView
    return QAbstractItemView._cuteAt(address)

  def canBeNativeDialog(self) -> bool:
    """
    Calls Qt's 'bool QFileDialogPrivate::canBeNativeDialog() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#canBeNativeDialog
    """
    #  bool QFileDialogPrivate::canBeNativeDialog() const
    ritual = 'ritual_ZNK18QFileDialogPrivate17canBeNativeDialogEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QFileDialogPrivate17canBeNativeDialogEv'
    return self.uglySide.call(ritual)

  def usingWidgets(self) -> bool:
    """
    Calls Qt's 'bool QFileDialogPrivate::usingWidgets() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#usingWidgets
    """
    #  bool QFileDialogPrivate::usingWidgets() const
    return self.uglySide.call(
        'ritual_ZNK18QFileDialogPrivate12usingWidgetsEv',
    )

  def directory_sys(self) -> QUrl:
    """
    Calls Qt's 'QUrl QFileDialogPrivate::directory_sys() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#directory_sys

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QFileDialogPrivate::directory_sys() const
    address = self.uglySide.call(
        'ritual_ZNK18QFileDialogPrivate13directory_sysEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def selectedFiles_sys(self) -> QList[QUrl]:
    """
    Calls Qt's 'QList<QUrl> QFileDialogPrivate::selectedFiles_sys() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#selectedFiles_sys

    Returns
    -------

    QList[QUrl]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QUrl> QFileDialogPrivate::selectedFiles_sys() const
    address = self.uglySide.call(
        'ritual_ZNK18QFileDialogPrivate17selectedFiles_sysEv',
    )
    from ..QtCore import QUrl
    return QList[QUrl]._cuteOwning(address)

  def selectedMimeTypeFilter_sys(self) -> str:
    """
    Calls Qt's 'QString QFileDialogPrivate::selectedMimeTypeFilter_sys()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#selectedMimeTypeFilter_sys

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileDialogPrivate::selectedMimeTypeFilter_sys() const
    return self.uglySide.call(
        'ritual_ZNK18QFileDialogPrivate26selectedMimeTypeFilter_sysEv',
    )

  def selectedNameFilter_sys(self) -> str:
    """
    Calls Qt's 'QString QFileDialogPrivate::selectedNameFilter_sys() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#selectedNameFilter_sys

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileDialogPrivate::selectedNameFilter_sys() const
    return self.uglySide.call(
        'ritual_ZNK18QFileDialogPrivate22selectedNameFilter_sysEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @proxyModel.SET
  def _setProxyModel(self, value: QAbstractProxyModel) -> None:
    """
    Writes Qt's data member 'QAbstractProxyModel *
    QFileDialogPrivate::proxyModel'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QAbstractProxyModel
    if not isinstance(value, (QAbstractProxyModel, NoneType)):
      raise TypeException('proxyModel', value, QAbstractProxyModel, NoneType)
    #  writes the data member QAbstractProxyModel *
    #      QFileDialogPrivate::proxyModel
    self.uglySide.call(
        'ritual_set_18QFileDialogPrivate10proxyModel',
        self._addressOf(value),
    )

  @watching.SET
  def _setWatching(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QFileDialogPrivate::watching'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('watching', value, QStringList)
    #  writes the data member QStringList QFileDialogPrivate::watching
    self.uglySide.call(
        'ritual_set_18QFileDialogPrivate8watching', self._valueOf(value),
    )

  @model.SET
  def _setModel(self, value: QFileSystemModel) -> None:
    """
    Writes Qt's data member 'QFileSystemModel * QFileDialogPrivate::model'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFileSystemModel
    if not isinstance(value, (QFileSystemModel, NoneType)):
      raise TypeException('model', value, QFileSystemModel, NoneType)
    #  writes the data member QFileSystemModel * QFileDialogPrivate::model
    self.uglySide.call(
        'ritual_set_18QFileDialogPrivate5model', self._addressOf(value),
    )

  @completer.SET
  def _setCompleter(self, value: QFSCompleter) -> None:
    """
    Writes Qt's data member 'QFSCompleter * QFileDialogPrivate::completer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QFSCompleter
    if not isinstance(value, (QFSCompleter, NoneType)):
      raise TypeException('completer', value, QFSCompleter, NoneType)
    #  writes the data member QFSCompleter * QFileDialogPrivate::completer
    self.uglySide.call(
        'ritual_set_18QFileDialogPrivate9completer', self._addressOf(value),
    )

  @setWindowTitle.SET
  def _setSetWindowTitle(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QFileDialogPrivate::setWindowTitle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('setWindowTitle', value, str)
    #  writes the data member QString QFileDialogPrivate::setWindowTitle
    self.uglySide.call(
        'ritual_set_18QFileDialogPrivate14setWindowTitle', value,
    )

  @currentHistory.SET
  def _setCurrentHistory(self, value: QList[HistoryItem]) -> None:
    """
    Writes Qt's data member 'QList<QFileDialogPrivate::HistoryItem>
    QFileDialogPrivate::currentHistory'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QFileDialogPrivate.HistoryItem](value)
    if not isinstance(value, QList[QFileDialogPrivate.HistoryItem]):
      raise TypeException(
          'currentHistory', value, QList[QFileDialogPrivate.HistoryItem])
    #  writes the data member QList<HistoryItem>
    #      QFileDialogPrivate::currentHistory
    self.uglySide.call(
        'ritual_set_18QFileDialogPrivate14currentHistory',
        self._valueOf(value),
    )

  @currentHistoryLocation.SET
  def _setCurrentHistoryLocation(self, value: int) -> None:
    """
    Writes Qt's data member 'int QFileDialogPrivate::currentHistoryLocation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentHistoryLocation', value, int)
    #  writes the data member int QFileDialogPrivate::currentHistoryLocation
    self.uglySide.call(
        'ritual_set_18QFileDialogPrivate22currentHistoryLocation', value,
    )

  @renameAction.SET
  def _setRenameAction(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction * QFileDialogPrivate::renameAction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('renameAction', value, QAction, NoneType)
    #  writes the data member QAction * QFileDialogPrivate::renameAction
    self.uglySide.call(
        'ritual_set_18QFileDialogPrivate12renameAction',
        self._addressOf(value),
    )

  @deleteAction.SET
  def _setDeleteAction(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction * QFileDialogPrivate::deleteAction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('deleteAction', value, QAction, NoneType)
    #  writes the data member QAction * QFileDialogPrivate::deleteAction
    self.uglySide.call(
        'ritual_set_18QFileDialogPrivate12deleteAction',
        self._addressOf(value),
    )

  @showHiddenAction.SET
  def _setShowHiddenAction(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction * QFileDialogPrivate::showHiddenAction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('showHiddenAction', value, QAction, NoneType)
    #  writes the data member QAction * QFileDialogPrivate::showHiddenAction
    self.uglySide.call(
        'ritual_set_18QFileDialogPrivate16showHiddenAction',
        self._addressOf(value),
    )

  @newFolderAction.SET
  def _setNewFolderAction(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction * QFileDialogPrivate::newFolderAction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('newFolderAction', value, QAction, NoneType)
    #  writes the data member QAction * QFileDialogPrivate::newFolderAction
    self.uglySide.call(
        'ritual_set_18QFileDialogPrivate15newFolderAction',
        self._addressOf(value),
    )

  @useDefaultCaption.SET
  def _setUseDefaultCaption(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QFileDialogPrivate::useDefaultCaption'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('useDefaultCaption', value, bool)
    #  writes the data member bool QFileDialogPrivate::useDefaultCaption
    self.uglySide.call(
        'ritual_set_18QFileDialogPrivate17useDefaultCaption', value,
    )

  @acceptLabel.SET
  def _setAcceptLabel(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QFileDialogPrivate::acceptLabel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('acceptLabel', value, str)
    #  writes the data member QString QFileDialogPrivate::acceptLabel
    self.uglySide.call('ritual_set_18QFileDialogPrivate11acceptLabel', value)

  @memberToDisconnectOnClose.SET
  def _setMemberToDisconnectOnClose(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QFileDialogPrivate::memberToDisconnectOnClose'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('memberToDisconnectOnClose', value, QByteArray)
    #  writes the data member QByteArray
    #      QFileDialogPrivate::memberToDisconnectOnClose
    self.uglySide.call(
        'ritual_set_18QFileDialogPrivate25memberToDisconnectOnClose',
        self._valueOf(value),
    )

  @signalToDisconnectOnClose.SET
  def _setSignalToDisconnectOnClose(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QFileDialogPrivate::signalToDisconnectOnClose'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('signalToDisconnectOnClose', value, QByteArray)
    #  writes the data member QByteArray
    #      QFileDialogPrivate::signalToDisconnectOnClose
    self.uglySide.call(
        'ritual_set_18QFileDialogPrivate25signalToDisconnectOnClose',
        self._valueOf(value),
    )

  @splitterState.SET
  def _setSplitterState(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QFileDialogPrivate::splitterState'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('splitterState', value, QByteArray)
    #  writes the data member QByteArray QFileDialogPrivate::splitterState
    self.uglySide.call(
        'ritual_set_18QFileDialogPrivate13splitterState',
        self._valueOf(value),
    )

  @headerData.SET
  def _setHeaderData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QFileDialogPrivate::headerData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('headerData', value, QByteArray)
    #  writes the data member QByteArray QFileDialogPrivate::headerData
    self.uglySide.call(
        'ritual_set_18QFileDialogPrivate10headerData', self._valueOf(value),
    )

  @sidebarUrls.SET
  def _setSidebarUrls(self, value: QList[QUrl]) -> None:
    """
    Writes Qt's data member 'QList<QUrl> QFileDialogPrivate::sidebarUrls'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if isinstance(value, (list, tuple)):
      value = QList[QUrl](value)
    if not isinstance(value, QList[QUrl]):
      raise TypeException('sidebarUrls', value, QList[QUrl])
    #  writes the data member QList<QUrl> QFileDialogPrivate::sidebarUrls
    self.uglySide.call(
        'ritual_set_18QFileDialogPrivate11sidebarUrls', self._valueOf(value),
    )

  @overload(QFileDialog.DialogLabel, str)
  def setLabelTextControl(
      self,
      label: QFileDialog.DialogLabel,
      text: str,
  ) -> None:
    """
    Calls Qt's 'void
    QFileDialogPrivate::setLabelTextControl(QFileDialog::DialogLabel label,
    const QString &text)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#setLabelTextControl

    Parameters
    ----------

    label : QFileDialog.DialogLabel
      Passed on as its number.

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFileDialogPrivate::setLabelTextControl(QFileDialog::DialogLabel
    #      label, const QString &text)
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate19setLabelTextControlEN11QFileDialog1'
        '1DialogLabelERK7QString',
        label.value, text,
    )

  @overload(bool)
  def setVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::setVisible(bool visible)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialogprivate.html#setVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QFileDialogPrivate::setVisible(bool visible)
    ritual = 'ritual_ZN18QFileDialogPrivate10setVisibleEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QFileDialogPrivate10setVisibleEb'
    self.uglySide.call(ritual, visible)

  @overload(QUrl)
  def setDirectory_sys(self, directory: QUrl) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::setDirectory_sys(const QUrl
    &directory)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#setDirectory_sys

    Parameters
    ----------

    directory : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QFileDialogPrivate::setDirectory_sys(const QUrl &directory)
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate16setDirectory_sysERK4QUrl',
        self._valueOf(directory),
    )

  def setFilter_sys(self) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::setFilter_sys()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#setFilter_sys
    """
    #  void QFileDialogPrivate::setFilter_sys()
    self.uglySide.call('ritual_ZN18QFileDialogPrivate13setFilter_sysEv')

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
    Notes what was given, for Qt's
    'QFileDialogPrivate::QFileDialogPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#QFileDialogPrivate
    """
    #  QFileDialogPrivate::QFileDialogPrivate()
    self._noteCreation(QFileDialogPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QFileDialogPrivateC1Ev',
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

  def q_func(self) -> Optional[QFileDialog]:
    """
    Calls Qt's 'QFileDialog *QFileDialogPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialogprivate.html#q_func

    Returns
    -------

    Optional[QFileDialog]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QFileDialog *QFileDialogPrivate::q_func()
    address = self.uglySide.call('ritual_ZN18QFileDialogPrivate6q_funcEv')
    return QFileDialog._cuteAt(address)

  def createToolButtons(self) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::createToolButtons()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#createToolButtons
    """
    #  void QFileDialogPrivate::createToolButtons()
    self.uglySide.call('ritual_ZN18QFileDialogPrivate17createToolButtonsEv')

  def createMenuActions(self) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::createMenuActions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#createMenuActions
    """
    #  void QFileDialogPrivate::createMenuActions()
    self.uglySide.call('ritual_ZN18QFileDialogPrivate17createMenuActionsEv')

  def createWidgets(self) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::createWidgets()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#createWidgets
    """
    #  void QFileDialogPrivate::createWidgets()
    self.uglySide.call('ritual_ZN18QFileDialogPrivate13createWidgetsEv')

  @overload(QFileDialogArgs)
  def init(self, args: QFileDialogArgs) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::init(const QFileDialogArgs &args)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialogprivate.html#init

    Parameters
    ----------

    args : QFileDialogArgs
      Passed on as a value: Qt reads the C++ QFileDialogArgs, which stays
      Python's own.
    """
    #  void QFileDialogPrivate::init(const QFileDialogArgs &args)
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate4initERK15QFileDialogArgs',
        self._valueOf(args),
    )

  @overload(QKeyEvent)
  @overload(NoneType)
  def itemViewKeyboardEvent(self, event: Optional[QKeyEvent]) -> bool:
    """
    Calls Qt's 'bool QFileDialogPrivate::itemViewKeyboardEvent(QKeyEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#itemViewKeyboardEvent

    Parameters
    ----------

    event : Optional[QKeyEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QFileDialogPrivate::itemViewKeyboardEvent(QKeyEvent *event)
    return self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate21itemViewKeyboardEventEP9QKeyEvent',
        self._addressOf(event),
    )

  @overload(str)
  def getEnvironmentVariable(self, string: str) -> str:
    """
    Calls Qt's 'QString QFileDialogPrivate::getEnvironmentVariable(const
    QString &string)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#getEnvironmentVariable

    Parameters
    ----------

    string : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileDialogPrivate::getEnvironmentVariable(const QString
    #      &string)
    return self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate22getEnvironmentVariableERK7QString',
        string,
    )

  @overload(str)
  def removeDirectory(self, path: str) -> bool:
    """
    Calls Qt's 'bool QFileDialogPrivate::removeDirectory(const QString
    &path)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#removeDirectory

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QFileDialogPrivate::removeDirectory(const QString &path)
    return self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate15removeDirectoryERK7QString', path,
    )

  def updateLookInLabel(self) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::updateLookInLabel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#updateLookInLabel
    """
    #  void QFileDialogPrivate::updateLookInLabel()
    self.uglySide.call('ritual_ZN18QFileDialogPrivate17updateLookInLabelEv')

  def updateFileNameLabel(self) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::updateFileNameLabel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#updateFileNameLabel
    """
    #  void QFileDialogPrivate::updateFileNameLabel()
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate19updateFileNameLabelEv',
    )

  def updateFileTypeLabel(self) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::updateFileTypeLabel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#updateFileTypeLabel
    """
    #  void QFileDialogPrivate::updateFileTypeLabel()
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate19updateFileTypeLabelEv',
    )

  @overload()
  @overload(bool)
  def updateOkButtonText(self, saveAsOnFolder: bool = False) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::updateOkButtonText(bool
    saveAsOnFolder)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#updateOkButtonText

    Parameters
    ----------

    saveAsOnFolder : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QFileDialogPrivate::updateOkButtonText(bool saveAsOnFolder)
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate18updateOkButtonTextEb',
        saveAsOnFolder,
    )

  def updateCancelButtonText(self) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::updateCancelButtonText()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#updateCancelButtonText
    """
    #  void QFileDialogPrivate::updateCancelButtonText()
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate22updateCancelButtonTextEv',
    )

  def saveSettings(self) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::saveSettings()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#saveSettings
    """
    #  void QFileDialogPrivate::saveSettings()
    self.uglySide.call('ritual_ZN18QFileDialogPrivate12saveSettingsEv')

  def restoreFromSettings(self) -> bool:
    """
    Calls Qt's 'bool QFileDialogPrivate::restoreFromSettings()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#restoreFromSettings
    """
    #  bool QFileDialogPrivate::restoreFromSettings()
    return self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate19restoreFromSettingsEv',
    )

  @overload(QStringList, int)
  def restoreWidgetState(
      self,
      history: QStringList,
      splitterPosition: int,
  ) -> Tuple[bool, QStringList]:
    """
    Calls Qt's 'bool QFileDialogPrivate::restoreWidgetState(QStringList
    &history, int splitterPosition)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#restoreWidgetState

    Parameters
    ----------

    history : QStringList
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    splitterPosition : int
      Passed on as it is.

    Returns
    -------

    Tuple[bool, QStringList]
      What Qt gave back. Then what Qt left in 'history'.
    """
    #  bool QFileDialogPrivate::restoreWidgetState(QStringList &history, int
    #      splitterPosition)
    given = self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate18restoreWidgetStateER5QListI7QString'
        'Ei',
        self._valueOf(history), splitterPosition,
    )
    return given, history

  def retranslateWindowTitle(self) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::retranslateWindowTitle()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#retranslateWindowTitle
    """
    #  void QFileDialogPrivate::retranslateWindowTitle()
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate22retranslateWindowTitleEv',
    )

  def retranslateStrings(self) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::retranslateStrings()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#retranslateStrings
    """
    #  void QFileDialogPrivate::retranslateStrings()
    self.uglySide.call('ritual_ZN18QFileDialogPrivate18retranslateStringsEv')

  @overload(QStringList)
  def emitFilesSelected(self, files: QStringList) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::emitFilesSelected(const QStringList
    &files)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#emitFilesSelected

    Parameters
    ----------

    files : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QFileDialogPrivate::emitFilesSelected(const QStringList &files)
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate17emitFilesSelectedERK5QListI7QString'
        'E',
        self._valueOf(files),
    )

  def saveHistorySelection(self) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::saveHistorySelection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#saveHistorySelection
    """
    #  void QFileDialogPrivate::saveHistorySelection()
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate20saveHistorySelectionEv',
    )

  def goHome(self) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::goHome()'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialogprivate.html#goHome
    """
    #  void QFileDialogPrivate::goHome()
    self.uglySide.call('ritual_ZN18QFileDialogPrivate6goHomeEv')

  @overload(str)
  def pathChanged(self, newPath: str) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::pathChanged(const QString &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#pathChanged

    Parameters
    ----------

    newPath : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFileDialogPrivate::pathChanged(const QString &a0)
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate11pathChangedERK7QString', newPath,
    )

  @overload(HistoryItem)
  def navigate(self, historyItem: HistoryItem) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::navigate(HistoryItem &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialogprivate.html#navigate

    Parameters
    ----------

    historyItem : HistoryItem
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QFileDialogPrivate::navigate(HistoryItem &a0)
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate8navigateERNS_11HistoryItemE',
        self._addressOf(historyItem),
    )

  def navigateBackward(self) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::navigateBackward()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#navigateBackward
    """
    #  void QFileDialogPrivate::navigateBackward()
    self.uglySide.call('ritual_ZN18QFileDialogPrivate16navigateBackwardEv')

  def navigateForward(self) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::navigateForward()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#navigateForward
    """
    #  void QFileDialogPrivate::navigateForward()
    self.uglySide.call('ritual_ZN18QFileDialogPrivate15navigateForwardEv')

  def navigateToParent(self) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::navigateToParent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#navigateToParent
    """
    #  void QFileDialogPrivate::navigateToParent()
    self.uglySide.call('ritual_ZN18QFileDialogPrivate16navigateToParentEv')

  def createDirectory(self) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::createDirectory()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#createDirectory
    """
    #  void QFileDialogPrivate::createDirectory()
    self.uglySide.call('ritual_ZN18QFileDialogPrivate15createDirectoryEv')

  def showListView(self) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::showListView()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#showListView
    """
    #  void QFileDialogPrivate::showListView()
    self.uglySide.call('ritual_ZN18QFileDialogPrivate12showListViewEv')

  def showDetailsView(self) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::showDetailsView()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#showDetailsView
    """
    #  void QFileDialogPrivate::showDetailsView()
    self.uglySide.call('ritual_ZN18QFileDialogPrivate15showDetailsViewEv')

  @overload(QPoint)
  def showContextMenu(self, position: QPoint) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::showContextMenu(const QPoint
    &position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#showContextMenu

    Parameters
    ----------

    position : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void QFileDialogPrivate::showContextMenu(const QPoint &position)
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate15showContextMenuERK6QPoint',
        self._valueOf(position),
    )

  def renameCurrent(self) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::renameCurrent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#renameCurrent
    """
    #  void QFileDialogPrivate::renameCurrent()
    self.uglySide.call('ritual_ZN18QFileDialogPrivate13renameCurrentEv')

  def deleteCurrent(self) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::deleteCurrent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#deleteCurrent
    """
    #  void QFileDialogPrivate::deleteCurrent()
    self.uglySide.call('ritual_ZN18QFileDialogPrivate13deleteCurrentEv')

  def showHidden(self) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::showHidden()'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialogprivate.html#showHidden
    """
    #  void QFileDialogPrivate::showHidden()
    self.uglySide.call('ritual_ZN18QFileDialogPrivate10showHiddenEv')

  @overload(QAction)
  @overload(NoneType)
  def showHeader(self, action: Optional[QAction]) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::showHeader(QAction *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialogprivate.html#showHeader

    Parameters
    ----------

    action : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFileDialogPrivate::showHeader(QAction *a0)
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate10showHeaderEP7QAction',
        self._addressOf(action),
    )

  def updateOkButton(self) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::updateOkButton()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#updateOkButton
    """
    #  void QFileDialogPrivate::updateOkButton()
    self.uglySide.call('ritual_ZN18QFileDialogPrivate14updateOkButtonEv')

  @overload(QModelIndex)
  def currentChanged(self, index: QModelIndex) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::currentChanged(const QModelIndex
    &index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#currentChanged

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QFileDialogPrivate::currentChanged(const QModelIndex &index)
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate14currentChangedERK11QModelIndex',
        self._valueOf(index),
    )

  @overload(QModelIndex)
  def enterDirectory(self, index: QModelIndex) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::enterDirectory(const QModelIndex
    &index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#enterDirectory

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QFileDialogPrivate::enterDirectory(const QModelIndex &index)
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate14enterDirectoryERK11QModelIndex',
        self._valueOf(index),
    )

  @overload(QUrl)
  def emitUrlSelected(self, file: QUrl) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::emitUrlSelected(const QUrl &file)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#emitUrlSelected

    Parameters
    ----------

    file : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QFileDialogPrivate::emitUrlSelected(const QUrl &file)
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate15emitUrlSelectedERK4QUrl',
        self._valueOf(file),
    )

  @overload(QList[QUrl])
  def emitUrlsSelected(self, files: QList[QUrl]) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::emitUrlsSelected(const QList<QUrl>
    &files)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#emitUrlsSelected

    Parameters
    ----------

    files : QList[QUrl]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QFileDialogPrivate::emitUrlsSelected(const QList<QUrl> &files)
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate16emitUrlsSelectedERK5QListI4QUrlE',
        self._valueOf(files),
    )

  @overload(QUrl)
  def nativeCurrentChanged(self, file: QUrl) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::nativeCurrentChanged(const QUrl
    &file)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#nativeCurrentChanged

    Parameters
    ----------

    file : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QFileDialogPrivate::nativeCurrentChanged(const QUrl &file)
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate20nativeCurrentChangedERK4QUrl',
        self._valueOf(file),
    )

  @overload(QUrl)
  def nativeEnterDirectory(self, directory: QUrl) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::nativeEnterDirectory(const QUrl
    &directory)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#nativeEnterDirectory

    Parameters
    ----------

    directory : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QFileDialogPrivate::nativeEnterDirectory(const QUrl &directory)
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate20nativeEnterDirectoryERK4QUrl',
        self._valueOf(directory),
    )

  @overload(str)
  def goToDirectory(self, path: str) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::goToDirectory(const QString &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#goToDirectory

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFileDialogPrivate::goToDirectory(const QString &a0)
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate13goToDirectoryERK7QString', path,
    )

  @overload(int)
  def useNameFilter(self, index: int) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::useNameFilter(int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#useNameFilter

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QFileDialogPrivate::useNameFilter(int index)
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate13useNameFilterEi', index,
    )

  def selectionChanged(self) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::selectionChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#selectionChanged
    """
    #  void QFileDialogPrivate::selectionChanged()
    self.uglySide.call('ritual_ZN18QFileDialogPrivate16selectionChangedEv')

  @overload(QUrl)
  def goToUrl(self, url: QUrl) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::goToUrl(const QUrl &url)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialogprivate.html#goToUrl

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QFileDialogPrivate::goToUrl(const QUrl &url)
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate7goToUrlERK4QUrl', self._valueOf(url),
    )

  @overload(str)
  def autoCompleteFileName(self, text: str) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::autoCompleteFileName(const QString
    &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#autoCompleteFileName

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFileDialogPrivate::autoCompleteFileName(const QString &a0)
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate20autoCompleteFileNameERK7QString',
        text,
    )

  @overload(QModelIndex)
  def rowsInserted(self, parent: QModelIndex) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::rowsInserted(const QModelIndex
    &parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#rowsInserted

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QFileDialogPrivate::rowsInserted(const QModelIndex &parent)
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate12rowsInsertedERK11QModelIndex',
        self._valueOf(parent),
    )

  @overload(str, str, str)
  def fileRenamed(self, path: str, oldName: str, newName: str) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::fileRenamed(const QString &path,
    const QString &oldName, const QString &newName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#fileRenamed

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    oldName : str
      Passed on as it is: a QString is made of it for the call.

    newName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFileDialogPrivate::fileRenamed(const QString &path, const
    #      QString &oldName, const QString &newName)
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate11fileRenamedERK7QStringS2_S2_',
        path, oldName, newName,
    )

  @overload(QUrl)
  def selectFile_sys(self, filename: QUrl) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::selectFile_sys(const QUrl
    &filename)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#selectFile_sys

    Parameters
    ----------

    filename : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QFileDialogPrivate::selectFile_sys(const QUrl &filename)
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate14selectFile_sysERK4QUrl',
        self._valueOf(filename),
    )

  @overload(str)
  def selectMimeTypeFilter_sys(self, filter: str) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::selectMimeTypeFilter_sys(const
    QString &filter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#selectMimeTypeFilter_sys

    Parameters
    ----------

    filter : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFileDialogPrivate::selectMimeTypeFilter_sys(const QString
    #      &filter)
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate24selectMimeTypeFilter_sysERK7QString',
        filter,
    )

  @overload(str)
  def selectNameFilter_sys(self, filter: str) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::selectNameFilter_sys(const QString
    &filter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#selectNameFilter_sys

    Parameters
    ----------

    filter : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFileDialogPrivate::selectNameFilter_sys(const QString &filter)
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate20selectNameFilter_sysERK7QString',
        filter,
    )

  @overload(QPlatformDialogHelper)
  @overload(NoneType)
  def initHelper(self, h: Optional[QPlatformDialogHelper]) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::initHelper(QPlatformDialogHelper
    *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialogprivate.html#initHelper

    Parameters
    ----------

    h : Optional[QPlatformDialogHelper]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFileDialogPrivate::initHelper(QPlatformDialogHelper *a0)
    ritual = (
        'ritual_ZN18QFileDialogPrivate10initHelperEP21QPlatformDialogHelper')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QFileDialogPrivate10initHelperEP21QPlatformDialog'
          'Helper')
    self.uglySide.call(ritual, self._addressOf(h))

  @overload(QPlatformDialogHelper)
  @overload(NoneType)
  def helperPrepareShow(self, a0: Optional[QPlatformDialogHelper]) -> None:
    """
    Calls Qt's 'void
    QFileDialogPrivate::helperPrepareShow(QPlatformDialogHelper *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#helperPrepareShow

    Parameters
    ----------

    a0 : Optional[QPlatformDialogHelper]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFileDialogPrivate::helperPrepareShow(QPlatformDialogHelper *a0)
    ritual = (
        'ritual_ZN18QFileDialogPrivate17helperPrepareShowEP21QPlatformDialo'
        'gHelper')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QFileDialogPrivate17helperPrepareShowEP21QPlatfor'
          'mDialogHelper')
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(QDialog.DialogCode, QPlatformDialogHelper)
  @overload(QDialog.DialogCode, NoneType)
  def helperDone(
      self,
      code: QDialog.DialogCode,
      a1: Optional[QPlatformDialogHelper],
  ) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::helperDone(QDialog::DialogCode a0,
    QPlatformDialogHelper *a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialogprivate.html#helperDone

    Parameters
    ----------

    code : QDialog.DialogCode
      Passed on as its number.

    a1 : Optional[QPlatformDialogHelper]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFileDialogPrivate::helperDone(QDialog::DialogCode a0,
    #      QPlatformDialogHelper *a1)
    ritual = (
        'ritual_ZN18QFileDialogPrivate10helperDoneEN7QDialog10DialogCodeEP2'
        '1QPlatformDialogHelper')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QFileDialogPrivate10helperDoneEN7QDialog10DialogC'
          'odeEP21QPlatformDialogHelper')
    self.uglySide.call(ritual, code.value, self._addressOf(a1))

  @overload(str, QFileDialog.FileMode)
  def itemNotFound(self, fileName: str, mode: QFileDialog.FileMode) -> None:
    """
    Calls Qt's 'void QFileDialogPrivate::itemNotFound(const QString
    &fileName, QFileDialog::FileMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#itemNotFound

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    mode : QFileDialog.FileMode
      Passed on as its number.
    """
    #  void QFileDialogPrivate::itemNotFound(const QString &fileName,
    #      QFileDialog::FileMode mode)
    self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate12itemNotFoundERK7QStringN11QFileDial'
        'og8FileModeE',
        fileName, mode.value,
    )

  @overload(str)
  def itemAlreadyExists(self, fileName: str) -> bool:
    """
    Calls Qt's 'bool QFileDialogPrivate::itemAlreadyExists(const QString
    &fileName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogprivate.html#itemAlreadyExists

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QFileDialogPrivate::itemAlreadyExists(const QString &fileName)
    return self.uglySide.call(
        'ritual_ZN18QFileDialogPrivate17itemAlreadyExistsERK7QString',
        fileName,
    )

  @staticmethod
  def rootIndex(*__, **_) -> Never:
    """
    Qt's 'QModelIndex QFileDialogPrivate::rootIndex() const': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: member access into incomplete type 'Ui_QFileDialog'.
    """
    raise NotImplementedError(
        "'QFileDialogPrivate.rootIndex' has no cute function yet. Qt's "
        "'QModelIndex QFileDialogPrivate::rootIndex() const': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: member access into incomplete type "
        "'Ui_QFileDialog'.")

  @staticmethod
  def select(*__, **_) -> Never:
    """
    Qt's 'QModelIndex QFileDialogPrivate::select(const QModelIndex &index)
    const': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: member access into incomplete type
    'Ui_QFileDialog'.
    """
    raise NotImplementedError(
        "'QFileDialogPrivate.select' has no cute function yet. Qt's "
        "'QModelIndex QFileDialogPrivate::select(const QModelIndex &index) "
        "const': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: member access into "
        "incomplete type 'Ui_QFileDialog'.")

  @staticmethod
  def setRootIndex(*__, **_) -> Never:
    """
    Qt's 'void QFileDialogPrivate::setRootIndex(const QModelIndex &index)
    const': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: member access into incomplete type
    'Ui_QFileDialog'.
    """
    raise NotImplementedError(
        "'QFileDialogPrivate.setRootIndex' has no cute function yet. Qt's "
        "'void QFileDialogPrivate::setRootIndex(const QModelIndex &index) "
        "const': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: member access into "
        "incomplete type 'Ui_QFileDialog'.")
