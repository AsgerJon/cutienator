"""
QQuickSideBarPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qquicksidebar_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickSideBarPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QMap, QStandardPaths

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF, QRectF, QSize, QUrl, QVariant
  from ..QtQml import QQmlComponent
  from ..QtQuick import QQuickGeometryChange, QQuickItem
  from . import QQuickSideBar
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']
  QQmlComponent = WAIT['QQmlComponent']
  QQuickGeometryChange = WAIT['QQuickGeometryChange']
  QQuickItem = WAIT['QQuickItem']
  QQuickSideBar = WAIT['QQuickSideBar']
  QRectF = WAIT['QRectF']
  QUrl = WAIT['QUrl']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickSideBarPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickSideBarPrivate: a plain Python object standing
  in front of one C++ QQuickSideBarPrivate.

  What exists
  -----------

  Every function of Qt's QQuickSideBarPrivate that has a ritual and that
  Python can call so far, 28 names in all: 'q_func', 'get',
  'createDelegateItem', 'repopulate', 'buttonClicked', 'dialogFolder',
  'setDialogFolder', 'displayNameFromFolderPath', 'folderIconSource',
  'dialogIconSize', 'folderChanged', 'readSettings', 'writeSettings',
  'addFavorite', 'removeFavorite', 'showAddFavoriteDelegate',
  'setShowAddFavoriteDelegate', 'addFavoriteDelegateHovered',
  'setAddFavoriteDelegateHovered', 'addFavoriteIconUrl', 'initContextMenu',
  'handleContextMenuRequested', 'handleRemoveAction', 'getContentWidth',
  'getContentHeight', 'itemGeometryChanged', 'itemImplicitWidthChanged',
  'itemImplicitHeightChanged'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickSideBarPrivate that Python can
  read are attributes, 19 in all: 'dialog', 'buttonDelegate',
  'separatorDelegate', 'addFavoriteDelegate', 'contextMenu', 'menu',
  'removeAction', 'urlToBeRemoved', 'folderPaths', 'favoritePaths',
  'currentButtonClickedUrl', 'addFavoriteButtonImplicitSize',
  'separatorImplicitSize', 'folderPathsValid', 'favoritePathsValid',
  'repopulating', 'addFavoriteDelegateVisible', 'addFavoriteHovered',
  'showSeparator'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickSideBar *QQuickSideBarPrivate::q_func() const': takes
    in Python what 'QQuickSideBar *QQuickSideBarPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQuickSideBarPrivate is created at the first use, not by
    'QQuickSideBarPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickSideBarPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickSideBar)
  @overload(NoneType)
  def get(
      sidebar: Optional[QQuickSideBar],
  ) -> Optional[QQuickSideBarPrivate]:
    """
    Calls Qt's 'QQuickSideBarPrivate *QQuickSideBarPrivate::get(QQuickSideBar
    *sidebar)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicksidebarprivate.html#get

    Parameters
    ----------

    sidebar : Optional[QQuickSideBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickSideBarPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickSideBarPrivate *QQuickSideBarPrivate::get(QQuickSideBar
    #      *sidebar)
    address = Rituals.callFrom(
        'QtQuickDialogs2QuickImpl',
        'ritual_ZN20QQuickSideBarPrivate3getEP13QQuickSideBar',
        CuteMixin._addressOf(sidebar),
    )
    return QQuickSideBarPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickSideBarPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickSideBarPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  dialog = Field()
  buttonDelegate = Field()
  separatorDelegate = Field()
  addFavoriteDelegate = Field()
  contextMenu = Field()
  menu = Field()
  removeAction = Field()
  urlToBeRemoved = Field()
  folderPaths = Field()
  favoritePaths = Field()
  currentButtonClickedUrl = Field()
  addFavoriteButtonImplicitSize = Field()
  separatorImplicitSize = Field()
  folderPathsValid = Field()
  favoritePathsValid = Field()
  repopulating = Field()
  addFavoriteDelegateVisible = Field()
  addFavoriteHovered = Field()
  showSeparator = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dialog.GET
  def _getDialog(self) -> Optional[QQuickDialog]:
    """
    Reads Qt's data member 'QQuickDialog * QQuickSideBarPrivate::dialog'.
    """
    #  reads the data member QQuickDialog * QQuickSideBarPrivate::dialog
    address = self.uglySide.call('ritual_get_20QQuickSideBarPrivate6dialog')
    from ..QtQuickTemplates2 import QQuickDialog
    return QQuickDialog._cuteAt(address)

  @buttonDelegate.GET
  def _getButtonDelegate(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QQmlComponent *
    QQuickSideBarPrivate::buttonDelegate'.
    """
    #  reads the data member QQmlComponent *
    #      QQuickSideBarPrivate::buttonDelegate
    address = self.uglySide.call(
        'ritual_get_20QQuickSideBarPrivate14buttonDelegate',
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @separatorDelegate.GET
  def _getSeparatorDelegate(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QQmlComponent *
    QQuickSideBarPrivate::separatorDelegate'.
    """
    #  reads the data member QQmlComponent *
    #      QQuickSideBarPrivate::separatorDelegate
    address = self.uglySide.call(
        'ritual_get_20QQuickSideBarPrivate17separatorDelegate',
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @addFavoriteDelegate.GET
  def _getAddFavoriteDelegate(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QQmlComponent *
    QQuickSideBarPrivate::addFavoriteDelegate'.
    """
    #  reads the data member QQmlComponent *
    #      QQuickSideBarPrivate::addFavoriteDelegate
    address = self.uglySide.call(
        'ritual_get_20QQuickSideBarPrivate19addFavoriteDelegate',
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @contextMenu.GET
  def _getContextMenu(self) -> Optional[QQuickContextMenu]:
    """
    Reads Qt's data member 'QQuickContextMenu *
    QQuickSideBarPrivate::contextMenu'.
    """
    #  reads the data member QQuickContextMenu *
    #      QQuickSideBarPrivate::contextMenu
    address = self.uglySide.call(
        'ritual_get_20QQuickSideBarPrivate11contextMenu',
    )
    from ..QtQuickTemplates2 import QQuickContextMenu
    return QQuickContextMenu._cuteAt(address)

  @menu.GET
  def _getMenu(self) -> Optional[QQuickMenu]:
    """
    Reads Qt's data member 'QQuickMenu * QQuickSideBarPrivate::menu'.
    """
    #  reads the data member QQuickMenu * QQuickSideBarPrivate::menu
    address = self.uglySide.call('ritual_get_20QQuickSideBarPrivate4menu')
    from ..QtQuickTemplates2 import QQuickMenu
    return QQuickMenu._cuteAt(address)

  @removeAction.GET
  def _getRemoveAction(self) -> Optional[QQuickAction]:
    """
    Reads Qt's data member 'QQuickAction *
    QQuickSideBarPrivate::removeAction'.
    """
    #  reads the data member QQuickAction *
    #      QQuickSideBarPrivate::removeAction
    address = self.uglySide.call(
        'ritual_get_20QQuickSideBarPrivate12removeAction',
    )
    from ..QtQuickTemplates2 import QQuickAction
    return QQuickAction._cuteAt(address)

  @urlToBeRemoved.GET
  def _getUrlToBeRemoved(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQuickSideBarPrivate::urlToBeRemoved' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickSideBarPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QUrl QQuickSideBarPrivate::urlToBeRemoved
    address = self.uglySide.call(
        'ritual_get_20QQuickSideBarPrivate14urlToBeRemoved',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @folderPaths.GET
  def _getFolderPaths(self) -> QList[QStandardPaths.StandardLocation]:
    """
    Reads Qt's data member 'QList<QStandardPaths::StandardLocation>
    QQuickSideBarPrivate::folderPaths' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickSideBarPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QStandardPaths::StandardLocation>
    #      QQuickSideBarPrivate::folderPaths
    address = self.uglySide.call(
        'ritual_get_20QQuickSideBarPrivate11folderPaths',
    )
    return QList[QStandardPaths.StandardLocation]._cuteInside(address, self)

  @favoritePaths.GET
  def _getFavoritePaths(self) -> QList[QUrl]:
    """
    Reads Qt's data member 'QList<QUrl> QQuickSideBarPrivate::favoritePaths'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickSideBarPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QUrl> QQuickSideBarPrivate::favoritePaths
    address = self.uglySide.call(
        'ritual_get_20QQuickSideBarPrivate13favoritePaths',
    )
    from ..QtCore import QUrl
    return QList[QUrl]._cuteInside(address, self)

  @currentButtonClickedUrl.GET
  def _getCurrentButtonClickedUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl
    QQuickSideBarPrivate::currentButtonClickedUrl' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickSideBarPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QUrl
    #      QQuickSideBarPrivate::currentButtonClickedUrl
    address = self.uglySide.call(
        'ritual_get_20QQuickSideBarPrivate23currentButtonClickedUrl',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @addFavoriteButtonImplicitSize.GET
  def _getAddFavoriteButtonImplicitSize(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickSideBarPrivate::addFavoriteButtonImplicitSize'.
    """
    #  reads the data member qreal
    #      QQuickSideBarPrivate::addFavoriteButtonImplicitSize
    return self.uglySide.call(
        'ritual_get_20QQuickSideBarPrivate29addFavoriteButtonImplicitSize',
    )

  @separatorImplicitSize.GET
  def _getSeparatorImplicitSize(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickSideBarPrivate::separatorImplicitSize'.
    """
    #  reads the data member qreal
    #      QQuickSideBarPrivate::separatorImplicitSize
    return self.uglySide.call(
        'ritual_get_20QQuickSideBarPrivate21separatorImplicitSize',
    )

  @folderPathsValid.GET
  def _getFolderPathsValid(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickSideBarPrivate::folderPathsValid'.
    """
    #  reads the data member bool QQuickSideBarPrivate::folderPathsValid
    return self.uglySide.call(
        'ritual_get_20QQuickSideBarPrivate16folderPathsValid',
    )

  @favoritePathsValid.GET
  def _getFavoritePathsValid(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickSideBarPrivate::favoritePathsValid'.
    """
    #  reads the data member bool QQuickSideBarPrivate::favoritePathsValid
    return self.uglySide.call(
        'ritual_get_20QQuickSideBarPrivate18favoritePathsValid',
    )

  @repopulating.GET
  def _getRepopulating(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickSideBarPrivate::repopulating'.
    """
    #  reads the data member bool QQuickSideBarPrivate::repopulating
    return self.uglySide.call(
        'ritual_get_20QQuickSideBarPrivate12repopulating',
    )

  @addFavoriteDelegateVisible.GET
  def _getAddFavoriteDelegateVisible(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickSideBarPrivate::addFavoriteDelegateVisible'.
    """
    #  reads the data member bool
    #      QQuickSideBarPrivate::addFavoriteDelegateVisible
    return self.uglySide.call(
        'ritual_get_20QQuickSideBarPrivate26addFavoriteDelegateVisible',
    )

  @addFavoriteHovered.GET
  def _getAddFavoriteHovered(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickSideBarPrivate::addFavoriteHovered'.
    """
    #  reads the data member bool QQuickSideBarPrivate::addFavoriteHovered
    return self.uglySide.call(
        'ritual_get_20QQuickSideBarPrivate18addFavoriteHovered',
    )

  @showSeparator.GET
  def _getShowSeparator(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickSideBarPrivate::showSeparator'.
    """
    #  reads the data member bool QQuickSideBarPrivate::showSeparator
    return self.uglySide.call(
        'ritual_get_20QQuickSideBarPrivate13showSeparator',
    )

  def dialogFolder(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQuickSideBarPrivate::dialogFolder() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html#dialogFolder

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQuickSideBarPrivate::dialogFolder() const
    address = self.uglySide.call(
        'ritual_ZNK20QQuickSideBarPrivate12dialogFolderEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  @overload()
  def folderIconSource(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQuickSideBarPrivate::folderIconSource() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html#folderIconSource

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQuickSideBarPrivate::folderIconSource() const
    address = self.uglySide.call(
        'ritual_ZNK20QQuickSideBarPrivate16folderIconSourceEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  @overload(QStandardPaths.StandardLocation)
  def folderIconSource(
      self,
      stdLocation: QStandardPaths.StandardLocation,
  ) -> QUrl:
    """
    Calls Qt's 'QUrl
    QQuickSideBarPrivate::folderIconSource(QStandardPaths::StandardLocation
    stdLocation) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html#folderIconSource

    Parameters
    ----------

    stdLocation : QStandardPaths.StandardLocation
      Passed on as its number.

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQuickSideBarPrivate::folderIconSource(QStandardPaths::
    #      StandardLocation stdLocation) const
    address = self.uglySide.call(
        'ritual_ZNK20QQuickSideBarPrivate16folderIconSourceEN14QStandardPat'
        'hs16StandardLocationE',
        stdLocation.value,
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def dialogIconSize(self) -> QSize:
    """
    Calls Qt's 'QSize QQuickSideBarPrivate::dialogIconSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html#dialogIconSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QQuickSideBarPrivate::dialogIconSize() const
    address = self.uglySide.call(
        'ritual_ZNK20QQuickSideBarPrivate14dialogIconSizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def showAddFavoriteDelegate(self) -> bool:
    """
    Calls Qt's 'bool QQuickSideBarPrivate::showAddFavoriteDelegate() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html#showAddFavoriteDelegate
    """
    #  bool QQuickSideBarPrivate::showAddFavoriteDelegate() const
    return self.uglySide.call(
        'ritual_ZNK20QQuickSideBarPrivate23showAddFavoriteDelegateEv',
    )

  def addFavoriteDelegateHovered(self) -> bool:
    """
    Calls Qt's 'bool QQuickSideBarPrivate::addFavoriteDelegateHovered()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html
    """
    #  bool QQuickSideBarPrivate::addFavoriteDelegateHovered() const
    return self.uglySide.call(
        'ritual_ZNK20QQuickSideBarPrivate26addFavoriteDelegateHoveredEv',
    )

  def addFavoriteIconUrl(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQuickSideBarPrivate::addFavoriteIconUrl() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html#addFavoriteIconUrl

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQuickSideBarPrivate::addFavoriteIconUrl() const
    address = self.uglySide.call(
        'ritual_ZNK20QQuickSideBarPrivate18addFavoriteIconUrlEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def getContentWidth(self) -> float:
    """
    Calls Qt's 'qreal QQuickSideBarPrivate::getContentWidth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html#getContentWidth
    """
    #  qreal QQuickSideBarPrivate::getContentWidth() const
    ritual = 'ritual_ZNK20QQuickSideBarPrivate15getContentWidthEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QQuickSideBarPrivate15getContentWidthEv'
    return self.uglySide.call(ritual)

  def getContentHeight(self) -> float:
    """
    Calls Qt's 'qreal QQuickSideBarPrivate::getContentHeight() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html#getContentHeight
    """
    #  qreal QQuickSideBarPrivate::getContentHeight() const
    ritual = 'ritual_ZNK20QQuickSideBarPrivate16getContentHeightEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QQuickSideBarPrivate16getContentHeightEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dialog.SET
  def _setDialog(self, value: QQuickDialog) -> None:
    """
    Writes Qt's data member 'QQuickDialog * QQuickSideBarPrivate::dialog'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuickTemplates2 import QQuickDialog
    if not isinstance(value, (QQuickDialog, NoneType)):
      raise TypeException('dialog', value, QQuickDialog, NoneType)
    #  writes the data member QQuickDialog * QQuickSideBarPrivate::dialog
    self.uglySide.call(
        'ritual_set_20QQuickSideBarPrivate6dialog', self._addressOf(value),
    )

  @buttonDelegate.SET
  def _setButtonDelegate(self, value: QQmlComponent) -> None:
    """
    Writes Qt's data member 'QQmlComponent *
    QQuickSideBarPrivate::buttonDelegate'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQml import QQmlComponent
    if not isinstance(value, (QQmlComponent, NoneType)):
      raise TypeException('buttonDelegate', value, QQmlComponent, NoneType)
    #  writes the data member QQmlComponent *
    #      QQuickSideBarPrivate::buttonDelegate
    self.uglySide.call(
        'ritual_set_20QQuickSideBarPrivate14buttonDelegate',
        self._addressOf(value),
    )

  @separatorDelegate.SET
  def _setSeparatorDelegate(self, value: QQmlComponent) -> None:
    """
    Writes Qt's data member 'QQmlComponent *
    QQuickSideBarPrivate::separatorDelegate'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlComponent
    if not isinstance(value, (QQmlComponent, NoneType)):
      raise TypeException(
          'separatorDelegate', value, QQmlComponent, NoneType)
    #  writes the data member QQmlComponent *
    #      QQuickSideBarPrivate::separatorDelegate
    self.uglySide.call(
        'ritual_set_20QQuickSideBarPrivate17separatorDelegate',
        self._addressOf(value),
    )

  @addFavoriteDelegate.SET
  def _setAddFavoriteDelegate(self, value: QQmlComponent) -> None:
    """
    Writes Qt's data member 'QQmlComponent *
    QQuickSideBarPrivate::addFavoriteDelegate'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlComponent
    if not isinstance(value, (QQmlComponent, NoneType)):
      raise TypeException(
          'addFavoriteDelegate', value, QQmlComponent, NoneType)
    #  writes the data member QQmlComponent *
    #      QQuickSideBarPrivate::addFavoriteDelegate
    self.uglySide.call(
        'ritual_set_20QQuickSideBarPrivate19addFavoriteDelegate',
        self._addressOf(value),
    )

  @contextMenu.SET
  def _setContextMenu(self, value: QQuickContextMenu) -> None:
    """
    Writes Qt's data member 'QQuickContextMenu *
    QQuickSideBarPrivate::contextMenu'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuickTemplates2 import QQuickContextMenu
    if not isinstance(value, (QQuickContextMenu, NoneType)):
      raise TypeException('contextMenu', value, QQuickContextMenu, NoneType)
    #  writes the data member QQuickContextMenu *
    #      QQuickSideBarPrivate::contextMenu
    self.uglySide.call(
        'ritual_set_20QQuickSideBarPrivate11contextMenu',
        self._addressOf(value),
    )

  @menu.SET
  def _setMenu(self, value: QQuickMenu) -> None:
    """
    Writes Qt's data member 'QQuickMenu * QQuickSideBarPrivate::menu'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuickTemplates2 import QQuickMenu
    if not isinstance(value, (QQuickMenu, NoneType)):
      raise TypeException('menu', value, QQuickMenu, NoneType)
    #  writes the data member QQuickMenu * QQuickSideBarPrivate::menu
    self.uglySide.call(
        'ritual_set_20QQuickSideBarPrivate4menu', self._addressOf(value),
    )

  @removeAction.SET
  def _setRemoveAction(self, value: QQuickAction) -> None:
    """
    Writes Qt's data member 'QQuickAction *
    QQuickSideBarPrivate::removeAction'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuickTemplates2 import QQuickAction
    if not isinstance(value, (QQuickAction, NoneType)):
      raise TypeException('removeAction', value, QQuickAction, NoneType)
    #  writes the data member QQuickAction *
    #      QQuickSideBarPrivate::removeAction
    self.uglySide.call(
        'ritual_set_20QQuickSideBarPrivate12removeAction',
        self._addressOf(value),
    )

  @urlToBeRemoved.SET
  def _setUrlToBeRemoved(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQuickSideBarPrivate::urlToBeRemoved'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('urlToBeRemoved', value, QUrl)
    #  writes the data member QUrl QQuickSideBarPrivate::urlToBeRemoved
    self.uglySide.call(
        'ritual_set_20QQuickSideBarPrivate14urlToBeRemoved',
        self._valueOf(value),
    )

  @folderPaths.SET
  def _setFolderPaths(
      self,
      value: QList[QStandardPaths.StandardLocation],
  ) -> None:
    """
    Writes Qt's data member 'QList<QStandardPaths::StandardLocation>
    QQuickSideBarPrivate::folderPaths'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QStandardPaths.StandardLocation](value)
    if not isinstance(value, QList[QStandardPaths.StandardLocation]):
      raise TypeException(
          'folderPaths', value, QList[QStandardPaths.StandardLocation])
    #  writes the data member QList<QStandardPaths::StandardLocation>
    #      QQuickSideBarPrivate::folderPaths
    self.uglySide.call(
        'ritual_set_20QQuickSideBarPrivate11folderPaths',
        self._valueOf(value),
    )

  @favoritePaths.SET
  def _setFavoritePaths(self, value: QList[QUrl]) -> None:
    """
    Writes Qt's data member 'QList<QUrl>
    QQuickSideBarPrivate::favoritePaths'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if isinstance(value, (list, tuple)):
      value = QList[QUrl](value)
    if not isinstance(value, QList[QUrl]):
      raise TypeException('favoritePaths', value, QList[QUrl])
    #  writes the data member QList<QUrl> QQuickSideBarPrivate::favoritePaths
    self.uglySide.call(
        'ritual_set_20QQuickSideBarPrivate13favoritePaths',
        self._valueOf(value),
    )

  @currentButtonClickedUrl.SET
  def _setCurrentButtonClickedUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    QQuickSideBarPrivate::currentButtonClickedUrl'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('currentButtonClickedUrl', value, QUrl)
    #  writes the data member QUrl
    #      QQuickSideBarPrivate::currentButtonClickedUrl
    self.uglySide.call(
        'ritual_set_20QQuickSideBarPrivate23currentButtonClickedUrl',
        self._valueOf(value),
    )

  @addFavoriteButtonImplicitSize.SET
  def _setAddFavoriteButtonImplicitSize(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickSideBarPrivate::addFavoriteButtonImplicitSize'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('addFavoriteButtonImplicitSize', value, int, float)
    #  writes the data member qreal
    #      QQuickSideBarPrivate::addFavoriteButtonImplicitSize
    self.uglySide.call(
        'ritual_set_20QQuickSideBarPrivate29addFavoriteButtonImplicitSize',
        value,
    )

  @separatorImplicitSize.SET
  def _setSeparatorImplicitSize(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickSideBarPrivate::separatorImplicitSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('separatorImplicitSize', value, int, float)
    #  writes the data member qreal
    #      QQuickSideBarPrivate::separatorImplicitSize
    self.uglySide.call(
        'ritual_set_20QQuickSideBarPrivate21separatorImplicitSize', value,
    )

  @folderPathsValid.SET
  def _setFolderPathsValid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickSideBarPrivate::folderPathsValid'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('folderPathsValid', value, bool)
    #  writes the data member bool QQuickSideBarPrivate::folderPathsValid
    self.uglySide.call(
        'ritual_set_20QQuickSideBarPrivate16folderPathsValid', value,
    )

  @favoritePathsValid.SET
  def _setFavoritePathsValid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickSideBarPrivate::favoritePathsValid'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('favoritePathsValid', value, bool)
    #  writes the data member bool QQuickSideBarPrivate::favoritePathsValid
    self.uglySide.call(
        'ritual_set_20QQuickSideBarPrivate18favoritePathsValid', value,
    )

  @repopulating.SET
  def _setRepopulating(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickSideBarPrivate::repopulating'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('repopulating', value, bool)
    #  writes the data member bool QQuickSideBarPrivate::repopulating
    self.uglySide.call(
        'ritual_set_20QQuickSideBarPrivate12repopulating', value,
    )

  @addFavoriteDelegateVisible.SET
  def _setAddFavoriteDelegateVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickSideBarPrivate::addFavoriteDelegateVisible'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('addFavoriteDelegateVisible', value, bool)
    #  writes the data member bool
    #      QQuickSideBarPrivate::addFavoriteDelegateVisible
    self.uglySide.call(
        'ritual_set_20QQuickSideBarPrivate26addFavoriteDelegateVisible',
        value,
    )

  @addFavoriteHovered.SET
  def _setAddFavoriteHovered(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickSideBarPrivate::addFavoriteHovered'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('addFavoriteHovered', value, bool)
    #  writes the data member bool QQuickSideBarPrivate::addFavoriteHovered
    self.uglySide.call(
        'ritual_set_20QQuickSideBarPrivate18addFavoriteHovered', value,
    )

  @showSeparator.SET
  def _setShowSeparator(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickSideBarPrivate::showSeparator'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('showSeparator', value, bool)
    #  writes the data member bool QQuickSideBarPrivate::showSeparator
    self.uglySide.call(
        'ritual_set_20QQuickSideBarPrivate13showSeparator', value,
    )

  @overload(QUrl)
  def setDialogFolder(self, folder: QUrl) -> None:
    """
    Calls Qt's 'void QQuickSideBarPrivate::setDialogFolder(const QUrl
    &folder)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html#setDialogFolder

    Parameters
    ----------

    folder : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQuickSideBarPrivate::setDialogFolder(const QUrl &folder)
    self.uglySide.call(
        'ritual_ZN20QQuickSideBarPrivate15setDialogFolderERK4QUrl',
        self._valueOf(folder),
    )

  @overload(bool)
  def setShowAddFavoriteDelegate(self, show: bool) -> None:
    """
    Calls Qt's 'void QQuickSideBarPrivate::setShowAddFavoriteDelegate(bool
    show)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html

    Parameters
    ----------

    show : bool
      Passed on as it is.
    """
    #  void QQuickSideBarPrivate::setShowAddFavoriteDelegate(bool show)
    self.uglySide.call(
        'ritual_ZN20QQuickSideBarPrivate26setShowAddFavoriteDelegateEb',
        show,
    )

  @overload(bool)
  def setAddFavoriteDelegateHovered(self, hovered: bool) -> None:
    """
    Calls Qt's 'void QQuickSideBarPrivate::setAddFavoriteDelegateHovered(bool
    hovered)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html

    Parameters
    ----------

    hovered : bool
      Passed on as it is.
    """
    #  void QQuickSideBarPrivate::setAddFavoriteDelegateHovered(bool hovered)
    self.uglySide.call(
        'ritual_ZN20QQuickSideBarPrivate29setAddFavoriteDelegateHoveredEb',
        hovered,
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
    Notes what was given, for Qt's
    'QQuickSideBarPrivate::QQuickSideBarPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html#QQuickSideBarPrivate
    """
    #  QQuickSideBarPrivate::QQuickSideBarPrivate()
    self._noteCreation(QQuickSideBarPrivate, lambda: Rituals.callFrom(
        'QtQuickDialogs2QuickImpl', 'ritual_ZN20QQuickSideBarPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickSideBar]:
    """
    Calls Qt's 'QQuickSideBar *QQuickSideBarPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquicksidebarprivate.html#q_func

    Returns
    -------

    Optional[QQuickSideBar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickSideBar *QQuickSideBarPrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QQuickSideBarPrivate6q_funcEv')
    from . import QQuickSideBar
    return QQuickSideBar._cuteAt(address)

  @overload(QQmlComponent, QMap[str, QVariant])
  @overload(NoneType, QMap[str, QVariant])
  def createDelegateItem(
      self,
      component: Optional[QQmlComponent],
      initialProperties: QMap[str, QVariant],
  ) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem
    *QQuickSideBarPrivate::createDelegateItem(QQmlComponent *component, const
    QVariantMap &initialProperties)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html#createDelegateItem

    Parameters
    ----------

    component : Optional[QQmlComponent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    initialProperties : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickSideBarPrivate::createDelegateItem(QQmlComponent
    #      *component, const QVariantMap &initialProperties)
    address = self.uglySide.call(
        'ritual_ZN20QQuickSideBarPrivate18createDelegateItemEP13QQmlCompone'
        'ntRK4QMapI7QString8QVariantE',
        self._addressOf(component), self._valueOf(initialProperties),
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  def repopulate(self) -> None:
    """
    Calls Qt's 'void QQuickSideBarPrivate::repopulate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html#repopulate
    """
    #  void QQuickSideBarPrivate::repopulate()
    self.uglySide.call('ritual_ZN20QQuickSideBarPrivate10repopulateEv')

  def buttonClicked(self) -> None:
    """
    Calls Qt's 'void QQuickSideBarPrivate::buttonClicked()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html#buttonClicked
    """
    #  void QQuickSideBarPrivate::buttonClicked()
    self.uglySide.call('ritual_ZN20QQuickSideBarPrivate13buttonClickedEv')

  @overload(str)
  def displayNameFromFolderPath(self, filePath: str) -> str:
    """
    Calls Qt's 'QString QQuickSideBarPrivate::displayNameFromFolderPath(const
    QString &filePath)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html

    Parameters
    ----------

    filePath : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickSideBarPrivate::displayNameFromFolderPath(const QString
    #      &filePath)
    return self.uglySide.call(
        'ritual_ZN20QQuickSideBarPrivate25displayNameFromFolderPathERK7QStr'
        'ing',
        filePath,
    )

  def folderChanged(self) -> None:
    """
    Calls Qt's 'void QQuickSideBarPrivate::folderChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html#folderChanged
    """
    #  void QQuickSideBarPrivate::folderChanged()
    self.uglySide.call('ritual_ZN20QQuickSideBarPrivate13folderChangedEv')

  def readSettings(self) -> None:
    """
    Calls Qt's 'void QQuickSideBarPrivate::readSettings()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html#readSettings
    """
    #  void QQuickSideBarPrivate::readSettings()
    self.uglySide.call('ritual_ZN20QQuickSideBarPrivate12readSettingsEv')

  def writeSettings(self) -> None:
    """
    Calls Qt's 'void QQuickSideBarPrivate::writeSettings() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html#writeSettings
    """
    #  void QQuickSideBarPrivate::writeSettings() const
    self.uglySide.call('ritual_ZNK20QQuickSideBarPrivate13writeSettingsEv')

  @overload(QUrl)
  def addFavorite(self, favorite: QUrl) -> None:
    """
    Calls Qt's 'void QQuickSideBarPrivate::addFavorite(const QUrl
    &favorite)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html#addFavorite

    Parameters
    ----------

    favorite : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQuickSideBarPrivate::addFavorite(const QUrl &favorite)
    self.uglySide.call(
        'ritual_ZN20QQuickSideBarPrivate11addFavoriteERK4QUrl',
        self._valueOf(favorite),
    )

  @overload(QUrl)
  def removeFavorite(self, favorite: QUrl) -> None:
    """
    Calls Qt's 'void QQuickSideBarPrivate::removeFavorite(const QUrl
    &favorite)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html#removeFavorite

    Parameters
    ----------

    favorite : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQuickSideBarPrivate::removeFavorite(const QUrl &favorite)
    self.uglySide.call(
        'ritual_ZN20QQuickSideBarPrivate14removeFavoriteERK4QUrl',
        self._valueOf(favorite),
    )

  def initContextMenu(self) -> None:
    """
    Calls Qt's 'void QQuickSideBarPrivate::initContextMenu()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html#initContextMenu
    """
    #  void QQuickSideBarPrivate::initContextMenu()
    self.uglySide.call('ritual_ZN20QQuickSideBarPrivate15initContextMenuEv')

  @overload(QPointF)
  def handleContextMenuRequested(self, pos: QPointF) -> None:
    """
    Calls Qt's 'void QQuickSideBarPrivate::handleContextMenuRequested(QPointF
    pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QQuickSideBarPrivate::handleContextMenuRequested(QPointF pos)
    self.uglySide.call(
        'ritual_ZN20QQuickSideBarPrivate26handleContextMenuRequestedE7QPoin'
        'tF',
        self._valueOf(pos, 'QPointF'),
    )

  def handleRemoveAction(self) -> None:
    """
    Calls Qt's 'void QQuickSideBarPrivate::handleRemoveAction()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html#handleRemoveAction
    """
    #  void QQuickSideBarPrivate::handleRemoveAction()
    self.uglySide.call(
        'ritual_ZN20QQuickSideBarPrivate18handleRemoveActionEv',
    )

  @overload(QQuickItem, QQuickGeometryChange, QRectF)
  @overload(NoneType, QQuickGeometryChange, QRectF)
  def itemGeometryChanged(
      self,
      item: Optional[QQuickItem],
      change: QQuickGeometryChange,
      diff: QRectF,
  ) -> None:
    """
    Calls Qt's 'void QQuickSideBarPrivate::itemGeometryChanged(QQuickItem
    *item, QQuickGeometryChange change, const QRectF &diff)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html#itemGeometryChanged

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    change : QQuickGeometryChange
      Passed on as a value: Qt reads the C++ QQuickGeometryChange, which
      stays Python's own.

    diff : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuickSideBarPrivate::itemGeometryChanged(QQuickItem *item,
    #      QQuickGeometryChange change, const QRectF &diff)
    ritual = (
        'ritual_ZN20QQuickSideBarPrivate19itemGeometryChangedEP10QQuickItem'
        '20QQuickGeometryChangeRK6QRectF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QQuickSideBarPrivate19itemGeometryChangedEP10QQui'
          'ckItem20QQuickGeometryChangeRK6QRectF')
    self.uglySide.call(
        ritual,
        self._addressOf(item), self._valueOf(change), self._valueOf(diff),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def itemImplicitWidthChanged(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QQuickSideBarPrivate::itemImplicitWidthChanged(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html#itemImplicitWidthChanged

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickSideBarPrivate::itemImplicitWidthChanged(QQuickItem *item)
    ritual = (
        'ritual_ZN20QQuickSideBarPrivate24itemImplicitWidthChangedEP10QQuic'
        'kItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QQuickSideBarPrivate24itemImplicitWidthChangedEP1'
          '0QQuickItem')
    self.uglySide.call(ritual, self._addressOf(item))

  @overload(QQuickItem)
  @overload(NoneType)
  def itemImplicitHeightChanged(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QQuickSideBarPrivate::itemImplicitHeightChanged(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksidebarprivate.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickSideBarPrivate::itemImplicitHeightChanged(QQuickItem *item)
    ritual = (
        'ritual_ZN20QQuickSideBarPrivate25itemImplicitHeightChangedEP10QQui'
        'ckItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QQuickSideBarPrivate25itemImplicitHeightChangedEP'
          '10QQuickItem')
    self.uglySide.call(ritual, self._addressOf(item))
