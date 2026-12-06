"""
QTabWidgetEventFilter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qdesigner_tabwidget_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QTabWidgetEventFilter to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QEvent, QMetaObject, QPoint, QRect
  from ..QtWidgets import QMenu, QTabBar, QTabWidget
  from . import QDesignerFormWindowInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QMenu = WAIT['QMenu']
  QPoint = WAIT['QPoint']
  QRect = WAIT['QRect']
  QTabWidget = WAIT['QTabWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTabWidgetEventFilter(QObject):
  """
  The cute side of Qt's QTabWidgetEventFilter: a plain Python object standing
  in front of one C++ QTabWidgetEventFilter.

  It is built on the cute 'QObject', as Qt's QTabWidgetEventFilter is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QTabWidgetEventFilter that has a ritual and that
  Python can call so far, 13 names in all: 'metaObject', 'tr', 'install',
  'eventFilterOf', 'addTabWidgetContextMenuActions', 'addContextMenuActions',
  'eventFilter', 'formWindow', 'removeCurrentPage', 'addPage',
  'addPageAfter', 'pageFromPosition', 'tabBar'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QTabWidgetEventFilter
  that Python can read are attributes, 13 in all: 'm_tabWidget',
  'm_cachedTabBar', 'm_pressPoint', 'm_dropIndicator', 'm_dragIndex',
  'm_dragPage', 'm_dragLabel', 'm_dragIcon', 'm_mousePressed',
  'm_actionDeletePage', 'm_actionInsertPage', 'm_actionInsertPageAfter',
  'm_pagePromotionTaskMenu'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QTabWidgetEventFilter::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QTabWidgetEventFilter::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QTabWidgetEventFilter::~QTabWidgetEventFilter()': the destructor:
    Python never removes a C++ QTabWidgetEventFilter.
  - Qt's 'writes the data member QPointer<QTabBar>
    QTabWidgetEventFilter::m_cachedTabBar': a data member of a type Python
    has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 19 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QTabWidgetEventFilter is created at the first use, not by
    'QTabWidgetEventFilter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QTabWidgetEventFilter.
  - Qt tells when it has removed the C++ QTabWidgetEventFilter. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString QTabWidgetEventFilter::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qtabwidgeteventfilter.html#tr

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
    #  QString QTabWidgetEventFilter::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtDesigner', 'ritual_ZN21QTabWidgetEventFilter2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QTabWidget)
  @overload(NoneType)
  def install(tabWidget: Optional[QTabWidget]) -> None:
    """
    Calls Qt's 'void QTabWidgetEventFilter::install(QTabWidget *tabWidget)'.

    Qt's own words: https://doc.qt.io/qt-6/qtabwidgeteventfilter.html#install

    Parameters
    ----------

    tabWidget : Optional[QTabWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTabWidgetEventFilter::install(QTabWidget *tabWidget)
    Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN21QTabWidgetEventFilter7installEP10QTabWidget',
        CuteMixin._addressOf(tabWidget),
    )

  @staticmethod
  @overload(QTabWidget)
  @overload(NoneType)
  def eventFilterOf(
      tabWidget: Optional[QTabWidget],
  ) -> Optional[QTabWidgetEventFilter]:
    """
    Calls Qt's 'QTabWidgetEventFilter
    *QTabWidgetEventFilter::eventFilterOf(const QTabWidget *tabWidget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabwidgeteventfilter.html#eventFilterOf

    Parameters
    ----------

    tabWidget : Optional[QTabWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QTabWidgetEventFilter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTabWidgetEventFilter *QTabWidgetEventFilter::eventFilterOf(const
    #      QTabWidget *tabWidget)
    address = Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN21QTabWidgetEventFilter13eventFilterOfEPK10QTabWidget',
        CuteMixin._addressOf(tabWidget),
    )
    return QTabWidgetEventFilter._cuteAt(address)

  @staticmethod
  @overload(QTabWidget, QMenu)
  @overload(QTabWidget, NoneType)
  @overload(NoneType, QMenu)
  @overload(NoneType, NoneType)
  def addTabWidgetContextMenuActions(
      tabWidget: Optional[QTabWidget],
      popup: Optional[QMenu],
  ) -> Optional[QMenu]:
    """
    Calls Qt's 'QMenu
    *QTabWidgetEventFilter::addTabWidgetContextMenuActions(const QTabWidget
    *tabWidget, QMenu *popup)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabwidgeteventfilter.html

    Parameters
    ----------

    tabWidget : Optional[QTabWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    popup : Optional[QMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QMenu]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMenu *QTabWidgetEventFilter::addTabWidgetContextMenuActions(const
    #      QTabWidget *tabWidget, QMenu *popup)
    address = Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN21QTabWidgetEventFilter30addTabWidgetContextMenuActionsEP'
        'K10QTabWidgetP5QMenu',
        CuteMixin._addressOf(tabWidget), CuteMixin._addressOf(popup),
    )
    from ..QtWidgets import QMenu
    return QMenu._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTabWidgetEventFilter'

  #  A C++ QTabWidgetEventFilter Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QTabWidgetEventFilter'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTabWidgetEventFilter, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_tabWidget = Field()
  m_cachedTabBar = Field()
  m_pressPoint = Field()
  m_dropIndicator = Field()
  m_dragIndex = Field()
  m_dragPage = Field()
  m_dragLabel = Field()
  m_dragIcon = Field()
  m_mousePressed = Field()
  m_actionDeletePage = Field()
  m_actionInsertPage = Field()
  m_actionInsertPageAfter = Field()
  m_pagePromotionTaskMenu = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_tabWidget.GET
  def _getM_tabWidget(self) -> Optional[QTabWidget]:
    """
    Reads Qt's data member 'QTabWidget * QTabWidgetEventFilter::m_tabWidget'.
    """
    #  reads the data member QTabWidget * QTabWidgetEventFilter::m_tabWidget
    address = self.uglySide.call(
        'ritual_get_21QTabWidgetEventFilter11m_tabWidget',
    )
    from ..QtWidgets import QTabWidget
    return QTabWidget._cuteAt(address)

  @m_cachedTabBar.GET
  def _getM_cachedTabBar(self) -> Optional[QTabBar]:
    """
    Reads Qt's data member 'QPointer<QTabBar>
    QTabWidgetEventFilter::m_cachedTabBar'.
    """
    #  reads the data member QPointer<QTabBar>
    #      QTabWidgetEventFilter::m_cachedTabBar
    address = self.uglySide.call(
        'ritual_get_21QTabWidgetEventFilter14m_cachedTabBar',
    )
    from ..QtWidgets import QTabBar
    return QTabBar._cuteAt(address)

  @m_pressPoint.GET
  def _getM_pressPoint(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QTabWidgetEventFilter::m_pressPoint' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QTabWidgetEventFilter. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPoint QTabWidgetEventFilter::m_pressPoint
    address = self.uglySide.call(
        'ritual_get_21QTabWidgetEventFilter12m_pressPoint',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_dropIndicator.GET
  def _getM_dropIndicator(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QWidget *
    QTabWidgetEventFilter::m_dropIndicator'.
    """
    #  reads the data member QWidget * QTabWidgetEventFilter::m_dropIndicator
    address = self.uglySide.call(
        'ritual_get_21QTabWidgetEventFilter15m_dropIndicator',
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @m_dragIndex.GET
  def _getM_dragIndex(self) -> int:
    """
    Reads Qt's data member 'int QTabWidgetEventFilter::m_dragIndex'.
    """
    #  reads the data member int QTabWidgetEventFilter::m_dragIndex
    return self.uglySide.call(
        'ritual_get_21QTabWidgetEventFilter11m_dragIndex',
    )

  @m_dragPage.GET
  def _getM_dragPage(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QWidget * QTabWidgetEventFilter::m_dragPage'.
    """
    #  reads the data member QWidget * QTabWidgetEventFilter::m_dragPage
    address = self.uglySide.call(
        'ritual_get_21QTabWidgetEventFilter10m_dragPage',
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @m_dragLabel.GET
  def _getM_dragLabel(self) -> str:
    """
    Reads Qt's data member 'QString QTabWidgetEventFilter::m_dragLabel'.
    """
    #  reads the data member QString QTabWidgetEventFilter::m_dragLabel
    return self.uglySide.call(
        'ritual_get_21QTabWidgetEventFilter11m_dragLabel',
    )

  @m_dragIcon.GET
  def _getM_dragIcon(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QTabWidgetEventFilter::m_dragIcon' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QTabWidgetEventFilter. It keeps this object alive
    while it is held.
    """
    #  reads the data member QIcon QTabWidgetEventFilter::m_dragIcon
    address = self.uglySide.call(
        'ritual_get_21QTabWidgetEventFilter10m_dragIcon',
    )
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @m_mousePressed.GET
  def _getM_mousePressed(self) -> bool:
    """
    Reads Qt's data member 'bool QTabWidgetEventFilter::m_mousePressed'.
    """
    #  reads the data member bool QTabWidgetEventFilter::m_mousePressed
    return self.uglySide.call(
        'ritual_get_21QTabWidgetEventFilter14m_mousePressed',
    )

  @m_actionDeletePage.GET
  def _getM_actionDeletePage(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction *
    QTabWidgetEventFilter::m_actionDeletePage'.
    """
    #  reads the data member QAction *
    #      QTabWidgetEventFilter::m_actionDeletePage
    address = self.uglySide.call(
        'ritual_get_21QTabWidgetEventFilter18m_actionDeletePage',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @m_actionInsertPage.GET
  def _getM_actionInsertPage(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction *
    QTabWidgetEventFilter::m_actionInsertPage'.
    """
    #  reads the data member QAction *
    #      QTabWidgetEventFilter::m_actionInsertPage
    address = self.uglySide.call(
        'ritual_get_21QTabWidgetEventFilter18m_actionInsertPage',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @m_actionInsertPageAfter.GET
  def _getM_actionInsertPageAfter(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction *
    QTabWidgetEventFilter::m_actionInsertPageAfter'.
    """
    #  reads the data member QAction *
    #      QTabWidgetEventFilter::m_actionInsertPageAfter
    address = self.uglySide.call(
        'ritual_get_21QTabWidgetEventFilter23m_actionInsertPageAfter',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @m_pagePromotionTaskMenu.GET
  def _getM_pagePromotionTaskMenu(
      self,
  ) -> Optional[qdesigner_internal.PromotionTaskMenu]:
    """
    Reads Qt's data member 'qdesigner_internal::PromotionTaskMenu *
    QTabWidgetEventFilter::m_pagePromotionTaskMenu'.
    """
    #  reads the data member qdesigner_internal::PromotionTaskMenu *
    #      QTabWidgetEventFilter::m_pagePromotionTaskMenu
    address = self.uglySide.call(
        'ritual_get_21QTabWidgetEventFilter23m_pagePromotionTaskMenu',
    )
    return qdesigner_internal.PromotionTaskMenu._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QTabWidgetEventFilter::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabwidgeteventfilter.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QTabWidgetEventFilter::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QTabWidgetEventFilter10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def formWindow(self) -> Optional[QDesignerFormWindowInterface]:
    """
    Calls Qt's 'QDesignerFormWindowInterface
    *QTabWidgetEventFilter::formWindow() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabwidgeteventfilter.html#formWindow

    Returns
    -------

    Optional[QDesignerFormWindowInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDesignerFormWindowInterface *QTabWidgetEventFilter::formWindow()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK21QTabWidgetEventFilter10formWindowEv',
    )
    from . import QDesignerFormWindowInterface
    return QDesignerFormWindowInterface._cuteAt(address)

  @overload(QPoint, QRect)
  def pageFromPosition(self, pos: QPoint, rect: QRect) -> int:
    """
    Calls Qt's 'int QTabWidgetEventFilter::pageFromPosition(const QPoint
    &pos, QRect &rect) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabwidgeteventfilter.html#pageFromPosition

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    rect : QRect
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  int QTabWidgetEventFilter::pageFromPosition(const QPoint &pos, QRect
    #      &rect) const
    return self.uglySide.call(
        'ritual_ZNK21QTabWidgetEventFilter16pageFromPositionERK6QPointR5QRe'
        'ct',
        self._valueOf(pos), self._addressOf(rect),
    )

  def tabBar(self) -> Optional[QTabBar]:
    """
    Calls Qt's 'QTabBar *QTabWidgetEventFilter::tabBar() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtabwidgeteventfilter.html#tabBar

    Returns
    -------

    Optional[QTabBar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTabBar *QTabWidgetEventFilter::tabBar() const
    address = self.uglySide.call(
        'ritual_ZNK21QTabWidgetEventFilter6tabBarEv',
    )
    from ..QtWidgets import QTabBar
    return QTabBar._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_tabWidget.SET
  def _setM_tabWidget(self, value: QTabWidget) -> None:
    """
    Writes Qt's data member 'QTabWidget *
    QTabWidgetEventFilter::m_tabWidget'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtWidgets import QTabWidget
    if not isinstance(value, (QTabWidget, NoneType)):
      raise TypeException('m_tabWidget', value, QTabWidget, NoneType)
    #  writes the data member QTabWidget * QTabWidgetEventFilter::m_tabWidget
    self.uglySide.call(
        'ritual_set_21QTabWidgetEventFilter11m_tabWidget',
        self._addressOf(value),
    )

  @m_pressPoint.SET
  def _setM_pressPoint(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QTabWidgetEventFilter::m_pressPoint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_pressPoint', value, QPoint)
    #  writes the data member QPoint QTabWidgetEventFilter::m_pressPoint
    self.uglySide.call(
        'ritual_set_21QTabWidgetEventFilter12m_pressPoint',
        self._valueOf(value),
    )

  @m_dropIndicator.SET
  def _setM_dropIndicator(self, value: QWidget) -> None:
    """
    Writes Qt's data member 'QWidget *
    QTabWidgetEventFilter::m_dropIndicator'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QWidget
    if not isinstance(value, (QWidget, NoneType)):
      raise TypeException('m_dropIndicator', value, QWidget, NoneType)
    #  writes the data member QWidget *
    #      QTabWidgetEventFilter::m_dropIndicator
    self.uglySide.call(
        'ritual_set_21QTabWidgetEventFilter15m_dropIndicator',
        self._addressOf(value),
    )

  @m_dragIndex.SET
  def _setM_dragIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTabWidgetEventFilter::m_dragIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_dragIndex', value, int)
    #  writes the data member int QTabWidgetEventFilter::m_dragIndex
    self.uglySide.call(
        'ritual_set_21QTabWidgetEventFilter11m_dragIndex', value,
    )

  @m_dragPage.SET
  def _setM_dragPage(self, value: QWidget) -> None:
    """
    Writes Qt's data member 'QWidget * QTabWidgetEventFilter::m_dragPage'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QWidget
    if not isinstance(value, (QWidget, NoneType)):
      raise TypeException('m_dragPage', value, QWidget, NoneType)
    #  writes the data member QWidget * QTabWidgetEventFilter::m_dragPage
    self.uglySide.call(
        'ritual_set_21QTabWidgetEventFilter10m_dragPage',
        self._addressOf(value),
    )

  @m_dragLabel.SET
  def _setM_dragLabel(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QTabWidgetEventFilter::m_dragLabel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_dragLabel', value, str)
    #  writes the data member QString QTabWidgetEventFilter::m_dragLabel
    self.uglySide.call(
        'ritual_set_21QTabWidgetEventFilter11m_dragLabel', value,
    )

  @m_dragIcon.SET
  def _setM_dragIcon(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QTabWidgetEventFilter::m_dragIcon'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('m_dragIcon', value, QIcon)
    #  writes the data member QIcon QTabWidgetEventFilter::m_dragIcon
    self.uglySide.call(
        'ritual_set_21QTabWidgetEventFilter10m_dragIcon',
        self._valueOf(value),
    )

  @m_mousePressed.SET
  def _setM_mousePressed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTabWidgetEventFilter::m_mousePressed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mousePressed', value, bool)
    #  writes the data member bool QTabWidgetEventFilter::m_mousePressed
    self.uglySide.call(
        'ritual_set_21QTabWidgetEventFilter14m_mousePressed', value,
    )

  @m_actionDeletePage.SET
  def _setM_actionDeletePage(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction *
    QTabWidgetEventFilter::m_actionDeletePage'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('m_actionDeletePage', value, QAction, NoneType)
    #  writes the data member QAction *
    #      QTabWidgetEventFilter::m_actionDeletePage
    self.uglySide.call(
        'ritual_set_21QTabWidgetEventFilter18m_actionDeletePage',
        self._addressOf(value),
    )

  @m_actionInsertPage.SET
  def _setM_actionInsertPage(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction *
    QTabWidgetEventFilter::m_actionInsertPage'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('m_actionInsertPage', value, QAction, NoneType)
    #  writes the data member QAction *
    #      QTabWidgetEventFilter::m_actionInsertPage
    self.uglySide.call(
        'ritual_set_21QTabWidgetEventFilter18m_actionInsertPage',
        self._addressOf(value),
    )

  @m_actionInsertPageAfter.SET
  def _setM_actionInsertPageAfter(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction *
    QTabWidgetEventFilter::m_actionInsertPageAfter'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException(
          'm_actionInsertPageAfter', value, QAction, NoneType)
    #  writes the data member QAction *
    #      QTabWidgetEventFilter::m_actionInsertPageAfter
    self.uglySide.call(
        'ritual_set_21QTabWidgetEventFilter23m_actionInsertPageAfter',
        self._addressOf(value),
    )

  @m_pagePromotionTaskMenu.SET
  def _setM_pagePromotionTaskMenu(
      self,
      value: qdesigner_internal.PromotionTaskMenu,
  ) -> None:
    """
    Writes Qt's data member 'qdesigner_internal::PromotionTaskMenu *
    QTabWidgetEventFilter::m_pagePromotionTaskMenu'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (qdesigner_internal.PromotionTaskMenu, NoneType)):
      raise TypeException(
          'm_pagePromotionTaskMenu', value, qdesigner_internal.PromotionTaskMenu, NoneType)
    #  writes the data member qdesigner_internal::PromotionTaskMenu *
    #      QTabWidgetEventFilter::m_pagePromotionTaskMenu
    self.uglySide.call(
        'ritual_set_21QTabWidgetEventFilter23m_pagePromotionTaskMenu',
        self._addressOf(value),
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

  @overload(QTabWidget)
  @overload(NoneType)
  def __init__(self, parent: Optional[QTabWidget]) -> None:
    """
    Notes what was given, for Qt's
    'QTabWidgetEventFilter::QTabWidgetEventFilter(QTabWidget *parent)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabwidgeteventfilter.html#QTabWidgetEventFilter

    Parameters
    ----------

    parent : Optional[QTabWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QTabWidgetEventFilter::QTabWidgetEventFilter(QTabWidget *parent)
    self._noteCreation(QTabWidgetEventFilter, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN21QTabWidgetEventFilterC1EP10QTabWidget',
        self._addressOf(parent),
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

  @overload(QMenu)
  @overload(NoneType)
  def addContextMenuActions(self, popup: Optional[QMenu]) -> Optional[QMenu]:
    """
    Calls Qt's 'QMenu *QTabWidgetEventFilter::addContextMenuActions(QMenu
    *popup)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabwidgeteventfilter.html#addContextMenuActions

    Parameters
    ----------

    popup : Optional[QMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QMenu]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMenu *QTabWidgetEventFilter::addContextMenuActions(QMenu *popup)
    address = self.uglySide.call(
        'ritual_ZN21QTabWidgetEventFilter21addContextMenuActionsEP5QMenu',
        self._addressOf(popup),
    )
    from ..QtWidgets import QMenu
    return QMenu._cuteAt(address)

  @overload(QObject, QEvent)
  @overload(QObject, NoneType)
  @overload(NoneType, QEvent)
  @overload(NoneType, NoneType)
  def eventFilter(self, o: Optional[QObject], e: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QTabWidgetEventFilter::eventFilter(QObject *o, QEvent
    *e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabwidgeteventfilter.html#eventFilter

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QTabWidgetEventFilter::eventFilter(QObject *o, QEvent *e)
    ritual = (
        'ritual_ZN21QTabWidgetEventFilter11eventFilterEP7QObjectP6QEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QTabWidgetEventFilter11eventFilterEP7QObjectP6QEv'
          'ent')
    return self.uglySide.call(
        ritual, self._addressOf(o, 'QObject'), self._addressOf(e),
    )

  def removeCurrentPage(self) -> None:
    """
    Calls Qt's 'void QTabWidgetEventFilter::removeCurrentPage()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabwidgeteventfilter.html#removeCurrentPage
    """
    #  void QTabWidgetEventFilter::removeCurrentPage()
    self.uglySide.call(
        'ritual_ZN21QTabWidgetEventFilter17removeCurrentPageEv',
    )

  def addPage(self) -> None:
    """
    Calls Qt's 'void QTabWidgetEventFilter::addPage()'.

    Qt's own words: https://doc.qt.io/qt-6/qtabwidgeteventfilter.html#addPage
    """
    #  void QTabWidgetEventFilter::addPage()
    self.uglySide.call('ritual_ZN21QTabWidgetEventFilter7addPageEv')

  def addPageAfter(self) -> None:
    """
    Calls Qt's 'void QTabWidgetEventFilter::addPageAfter()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabwidgeteventfilter.html#addPageAfter
    """
    #  void QTabWidgetEventFilter::addPageAfter()
    self.uglySide.call('ritual_ZN21QTabWidgetEventFilter12addPageAfterEv')
