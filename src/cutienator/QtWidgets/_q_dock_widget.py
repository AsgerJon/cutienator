"""
QDockWidget binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qdockwidget.h, Qt 6.12.0. Changes made here are lost, save
#  '_hasMainWindow', 'dockLocation', 'setDockLocation', written by hand on
#  2026-12-23, and '__checked_reads__', '__checked_writes__', written by hand
#  on 2026-12-23, and 'setTitleBarWidget', written by hand on 2026-12-24, and
#  '__said_by_address__', written by hand on 2026-12-26 (the ledger's P343),
#  and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, CuteFlags, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from . import QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QEvent, QMetaObject
  from ..QtGui import QAction, QCloseEvent, QPaintEvent
  from . import QStyleOptionDockWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCloseEvent = WAIT['QCloseEvent']
  QEvent = WAIT['QEvent']
  QPaintEvent = WAIT['QPaintEvent']
  QStyleOptionDockWidget = WAIT['QStyleOptionDockWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDockWidget(QWidget):
  """
  The cute side of Qt's QDockWidget: a plain Python object standing in front
  of one C++ QDockWidget.

  It is built on the cute 'QWidget', as Qt's QDockWidget is built on Qt's
  QWidget, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDockWidget that has a ritual and that Python can
  call so far, 26 names in all: 'metaObject', 'tr', 'widget', 'setWidget',
  'setFeatures', 'features', 'setFloating', 'isFloating', 'setAllowedAreas',
  'allowedAreas', 'setTitleBarWidget', 'titleBarWidget', 'setDockLocation',
  'dockLocation', 'isAreaAllowed', 'toggleViewAction', 'featuresChanged',
  'topLevelChanged', 'allowedAreasChanged', 'visibilityChanged',
  'dockLocationChanged', 'changeEvent', 'closeEvent', 'paintEvent', 'event',
  'initStyleOption'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QDockWidget::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QDockWidget::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QDockWidget::~QDockWidget()': the destructor: Python never removes
    a C++ QDockWidget.
  - Qt's 'QDebug operator<<(QDebug dbg, const QDockWidget *dockWidget)': an
    operator between other classes, written inside this one.

  What has no ritual
  ------------------

  6 of the 38 functions Qt declares: 4 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QDockWidget is created by 'QDockWidget(...)' at once, as Qt
    watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QDockWidget.
  - Qt tells when it has removed the C++ QDockWidget. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

  #  The enums Qt writes inside QDockWidget, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class DockWidgetFeature(CuteFlags):
    """
    The flags enum 'QDockWidget::DockWidgetFeature' of Qt, with the 7 names
    Qt gives in it. Qt names the type of its combinations
    'QDockWidget::DockWidgetFeatures'.
    """

    DockWidgetClosable = 0x1
    DockWidgetMovable = 0x2
    DockWidgetFloatable = 0x4
    DockWidgetVerticalTitleBar = 0x8
    DockWidgetFeatureMask = 0xf
    NoDockWidgetFeatures = 0x0
    Reserved = 0xff

  DockWidgetFeatures = DockWidgetFeature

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
    Calls Qt's 'QString QDockWidget::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidget.html#tr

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
    #  QString QDockWidget::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWidgets', 'ritual_ZN11QDockWidget2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDockWidget'

  #  C++ writes one into a QDebug by its address: the package that knows the
  #  type of that, and the class; see 'QDebug._byAddress'. By hand on
  #  2026-12-26 (the ledger's P343).
  __said_by_address__ = ('QtWidgets', 'QDockWidget')

  #  What is looked at first where one of these properties is read or written
  #  by its name; see 'CheckedProperties'.
  __checked_reads__ = ('dockLocation',)
  __checked_writes__ = ('dockLocation',)
  #  The signals Qt declares in QDockWidget, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = (
      'featuresChanged', 'topLevelChanged', 'allowedAreasChanged',
      'visibilityChanged', 'dockLocationChanged',
  )

  #  A C++ QDockWidget Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDockWidget'

  #  The functions Qt calls itself that QDockWidget is the first to declare.
  #  A class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'initStyleOption': (
          ('_ZNK11QDockWidget15initStyleOptionEP22QStyleOptionDockWidget',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtWidgets:QStyleOptionDockWidget'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QDockWidget::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidget.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QDockWidget::metaObject() const
    address = self.uglySide.call('ritual_ZNK11QDockWidget10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def widget(self) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget *QDockWidget::widget() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidget.html#widget

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *QDockWidget::widget() const
    address = self.uglySide.call('ritual_ZNK11QDockWidget6widgetEv')
    return QWidget._cuteAt(address)

  def features(self) -> DockWidgetFeatures:
    """
    Calls Qt's 'DockWidgetFeatures QDockWidget::features() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidget.html#features

    Returns
    -------

    DockWidgetFeatures
      The value standing for the combination Qt gave back.
    """
    #  DockWidgetFeatures QDockWidget::features() const
    return QDockWidget.DockWidgetFeatures(self.uglySide.call(
        'ritual_ZNK11QDockWidget8featuresEv',
    ))

  def isFloating(self) -> bool:
    """
    Calls Qt's 'bool QDockWidget::isFloating() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidget.html#isFloating
    """
    #  bool QDockWidget::isFloating() const
    return self.uglySide.call('ritual_ZNK11QDockWidget10isFloatingEv')

  def allowedAreas(self) -> Qt.DockWidgetAreas:
    """
    Calls Qt's 'Qt::DockWidgetAreas QDockWidget::allowedAreas() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidget.html#allowedAreas

    Returns
    -------

    Qt.DockWidgetAreas
      The value standing for the combination Qt gave back.
    """
    #  Qt::DockWidgetAreas QDockWidget::allowedAreas() const
    return Qt.DockWidgetAreas(self.uglySide.call(
        'ritual_ZNK11QDockWidget12allowedAreasEv',
    ))

  def titleBarWidget(self) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget *QDockWidget::titleBarWidget() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidget.html#titleBarWidget

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *QDockWidget::titleBarWidget() const
    address = self.uglySide.call('ritual_ZNK11QDockWidget14titleBarWidgetEv')
    return QWidget._cuteAt(address)

  def dockLocation(self) -> Qt.DockWidgetArea:
    """
    Calls Qt's 'Qt::DockWidgetArea QDockWidget::dockLocation() const'. One
    that is in no QMainWindow is in none of its areas: NoDockWidgetArea, by
    hand on 2026-12-23 (the ledger's P247).

    Qt's own words: https://doc.qt.io/qt-6/qdockwidget.html#dockLocation

    Returns
    -------

    Qt.DockWidgetArea
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.DockWidgetArea(number)' gives.
    """
    #  Qt::DockWidgetArea QDockWidget::dockLocation() const
    if not (QDockWidget.isFloating(self) or self._hasMainWindow()):
      return Qt.DockWidgetArea.NoDockWidgetArea
    return Qt.DockWidgetArea(self.uglySide.call(
        'ritual_ZNK11QDockWidget12dockLocationEv',
    ))

  @overload(Qt.DockWidgetArea)
  def isAreaAllowed(self, area: Qt.DockWidgetArea) -> bool:
    """
    Calls Qt's 'bool QDockWidget::isAreaAllowed(Qt::DockWidgetArea area)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidget.html#isAreaAllowed

    Parameters
    ----------

    area : Qt.DockWidgetArea
      Passed on as its number.
    """
    #  bool QDockWidget::isAreaAllowed(Qt::DockWidgetArea area) const
    return self.uglySide.call(
        'ritual_ZNK11QDockWidget13isAreaAllowedEN2Qt14DockWidgetAreaE',
        area.value,
    )

  def toggleViewAction(self) -> Optional[QAction]:
    """
    Calls Qt's 'QAction *QDockWidget::toggleViewAction() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidget.html#toggleViewAction

    Returns
    -------

    Optional[QAction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAction *QDockWidget::toggleViewAction() const
    address = self.uglySide.call(
        'ritual_ZNK11QDockWidget16toggleViewActionEv',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QWidget)
  @overload(NoneType)
  def setWidget(self, widget: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QDockWidget::setWidget(QWidget *widget)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidget.html#setWidget

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDockWidget::setWidget(QWidget *widget)
    self.uglySide.call(
        'ritual_ZN11QDockWidget9setWidgetEP7QWidget',
        self._addressOf(widget),
    )

  @overload(DockWidgetFeatures)
  def setFeatures(self, features: DockWidgetFeatures) -> None:
    """
    Calls Qt's 'void QDockWidget::setFeatures(DockWidgetFeatures features)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidget.html#setFeatures

    Parameters
    ----------

    features : DockWidgetFeatures
      Passed on as its number.
    """
    #  void QDockWidget::setFeatures(DockWidgetFeatures features)
    self.uglySide.call(
        'ritual_ZN11QDockWidget11setFeaturesE6QFlagsINS_17DockWidgetFeature'
        'EE',
        features.value,
    )

  @overload(bool)
  def setFloating(self, floating: bool) -> None:
    """
    Calls Qt's 'void QDockWidget::setFloating(bool floating)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidget.html#setFloating

    Parameters
    ----------

    floating : bool
      Passed on as it is.
    """
    #  void QDockWidget::setFloating(bool floating)
    self.uglySide.call('ritual_ZN11QDockWidget11setFloatingEb', floating)

  @overload(Qt.DockWidgetAreas)
  def setAllowedAreas(self, areas: Qt.DockWidgetAreas) -> None:
    """
    Calls Qt's 'void QDockWidget::setAllowedAreas(Qt::DockWidgetAreas
    areas)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidget.html#setAllowedAreas

    Parameters
    ----------

    areas : Qt.DockWidgetAreas
      Passed on as its number.
    """
    #  void QDockWidget::setAllowedAreas(Qt::DockWidgetAreas areas)
    self.uglySide.call(
        'ritual_ZN11QDockWidget15setAllowedAreasE6QFlagsIN2Qt14DockWidgetAr'
        'eaEE',
        areas.value,
    )

  @overload(QWidget)
  @overload(NoneType)
  def setTitleBarWidget(self, widget: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QDockWidget::setTitleBarWidget(QWidget *widget)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidget.html#setTitleBarWidget

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    ValueError
      It is a button Qt made for the title it draws itself (the ledger's
      P274).
    """
    #  void QDockWidget::setTitleBarWidget(QWidget *widget)
    self.uglySide.call(
        'ritual_ZN11QDockWidget17setTitleBarWidgetEP7QWidget',
        self._addressOf(widget),
    )

  @overload(Qt.DockWidgetArea)
  def setDockLocation(self, area: Qt.DockWidgetArea) -> None:
    """
    Calls Qt's 'void QDockWidget::setDockLocation(Qt::DockWidgetArea area)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidget.html#setDockLocation

    Parameters
    ----------

    area : Qt.DockWidgetArea
      Passed on as its number.

    Raises
    ------

    RuntimeError
      It is in no QMainWindow.
    """
    #  void QDockWidget::setDockLocation(Qt::DockWidgetArea area)
    floats = not area.value and not QDockWidget.isFloating(self)
    if not (floats or self._hasMainWindow()):
      infoSpec = """This %s is in no QMainWindow, and only one has areas to
      put it in: call 'addDockWidget' of the main window."""
      raise RuntimeError(' '.join((infoSpec % type(self).__name__).split()))
    self.uglySide.call(
        'ritual_ZN11QDockWidget15setDockLocationEN2Qt14DockWidgetAreaE',
        area.value,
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

  @overload(str)
  @overload(str, QWidget)
  @overload(str, NoneType)
  @overload(str, QWidget, Qt.WindowFlags)
  @overload(str, NoneType, Qt.WindowFlags)
  def __init__(
      self,
      title: str,
      parent: Optional[QWidget] = None,
      flags: Qt.WindowFlags = Qt.WindowFlags(),
  ) -> None:
    """
    Calls Qt's 'QDockWidget::QDockWidget(const QString &title, QWidget
    *parent, Qt::WindowFlags flags)' at once: Qt watches the object from then
    on.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidget.html#QDockWidget

    Parameters
    ----------

    title : str
      Passed on as it is: a QString is made of it for the call.

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    flags : Qt.WindowFlags
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.WindowFlags().
    """
    #  QDockWidget::QDockWidget(const QString &title, QWidget *parent,
    #      Qt::WindowFlags flags)
    self._noteCreation(QDockWidget, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN11QDockWidgetC1ERK7QStringP7QWidget6QFlagsIN2Qt10WindowTy'
        'peEE',
        title, self._addressOf(parent), flags.value,
    ))

  @overload()
  @overload(QWidget)
  @overload(NoneType)
  @overload(QWidget, Qt.WindowFlags)
  @overload(NoneType, Qt.WindowFlags)
  def __init__(
      self,
      parent: Optional[QWidget] = None,
      flags: Qt.WindowFlags = Qt.WindowFlags(),
  ) -> None:
    """
    Calls Qt's 'QDockWidget::QDockWidget(QWidget *parent, Qt::WindowFlags
    flags)' at once: Qt watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidget.html#QDockWidget

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    flags : Qt.WindowFlags
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.WindowFlags().
    """
    #  QDockWidget::QDockWidget(QWidget *parent, Qt::WindowFlags flags)
    self._noteCreation(QDockWidget, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN11QDockWidgetC1EP7QWidget6QFlagsIN2Qt10WindowTypeEE',
        self._addressOf(parent), flags.value,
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

  def _hasMainWindow(self) -> bool:
    """Says whether this dock widget is inside a QMainWindow, at any depth,
    where Qt looks for one without asking whether there is. By hand on
    2026-12-23 (the ledger's P247)."""
    from . import QMainWindow
    above = QWidget.parentWidget(self)
    while above is not None:
      if isinstance(above, QMainWindow):
        return True
      above = QWidget.parentWidget(above)
    return False

  @overload(DockWidgetFeatures)
  def featuresChanged(self, features: DockWidgetFeatures) -> None:
    """
    Calls Qt's 'void
    QDockWidget::featuresChanged(QDockWidget::DockWidgetFeatures features)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidget.html#featuresChanged

    Parameters
    ----------

    features : DockWidgetFeatures
      Passed on as its number.
    """
    #  void QDockWidget::featuresChanged(QDockWidget::DockWidgetFeatures
    #      features)
    self.uglySide.call(
        'ritual_ZN11QDockWidget15featuresChangedE6QFlagsINS_17DockWidgetFea'
        'tureEE',
        features.value,
    )

  @overload(bool)
  def topLevelChanged(self, topLevel: bool) -> None:
    """
    Calls Qt's 'void QDockWidget::topLevelChanged(bool topLevel)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidget.html#topLevelChanged

    Parameters
    ----------

    topLevel : bool
      Passed on as it is.
    """
    #  void QDockWidget::topLevelChanged(bool topLevel)
    self.uglySide.call('ritual_ZN11QDockWidget15topLevelChangedEb', topLevel)

  @overload(Qt.DockWidgetAreas)
  def allowedAreasChanged(self, allowedAreas: Qt.DockWidgetAreas) -> None:
    """
    Calls Qt's 'void QDockWidget::allowedAreasChanged(Qt::DockWidgetAreas
    allowedAreas)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockwidget.html#allowedAreasChanged

    Parameters
    ----------

    allowedAreas : Qt.DockWidgetAreas
      Passed on as its number.
    """
    #  void QDockWidget::allowedAreasChanged(Qt::DockWidgetAreas
    #      allowedAreas)
    self.uglySide.call(
        'ritual_ZN11QDockWidget19allowedAreasChangedE6QFlagsIN2Qt14DockWidg'
        'etAreaEE',
        allowedAreas.value,
    )

  @overload(bool)
  def visibilityChanged(self, visible: bool) -> None:
    """
    Calls Qt's 'void QDockWidget::visibilityChanged(bool visible)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidget.html#visibilityChanged

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QDockWidget::visibilityChanged(bool visible)
    self.uglySide.call(
        'ritual_ZN11QDockWidget17visibilityChangedEb', visible,
    )

  @overload(Qt.DockWidgetArea)
  def dockLocationChanged(self, area: Qt.DockWidgetArea) -> None:
    """
    Calls Qt's 'void QDockWidget::dockLocationChanged(Qt::DockWidgetArea
    area)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockwidget.html#dockLocationChanged

    Parameters
    ----------

    area : Qt.DockWidgetArea
      Passed on as its number.
    """
    #  void QDockWidget::dockLocationChanged(Qt::DockWidgetArea area)
    self.uglySide.call(
        'ritual_ZN11QDockWidget19dockLocationChangedEN2Qt14DockWidgetAreaE',
        area.value,
    )

  @overload(QEvent)
  def changeEvent(self, event: QEvent) -> None:
    """
    Calls Qt's 'void QDockWidget::changeEvent(QEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidget.html#changeEvent

    Parameters
    ----------

    event : QEvent
      Passed on as the address of its C++ object.
    """
    #  void QDockWidget::changeEvent(QEvent *event)
    ritual = 'ritual_ZN11QDockWidget11changeEventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QDockWidget11changeEventEP6QEvent'
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QCloseEvent)
  def closeEvent(self, event: QCloseEvent) -> None:
    """
    Calls Qt's 'void QDockWidget::closeEvent(QCloseEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidget.html#closeEvent

    Parameters
    ----------

    event : QCloseEvent
      Passed on as the address of its C++ object.
    """
    #  void QDockWidget::closeEvent(QCloseEvent *event)
    ritual = 'ritual_ZN11QDockWidget10closeEventEP11QCloseEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QDockWidget10closeEventEP11QCloseEvent'
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QPaintEvent)
  @overload(NoneType)
  def paintEvent(self, event: Optional[QPaintEvent]) -> None:
    """
    Calls Qt's 'void QDockWidget::paintEvent(QPaintEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidget.html#paintEvent

    Parameters
    ----------

    event : Optional[QPaintEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDockWidget::paintEvent(QPaintEvent *event)
    ritual = 'ritual_ZN11QDockWidget10paintEventEP11QPaintEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QDockWidget10paintEventEP11QPaintEvent'
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QEvent)
  def event(self, event: QEvent) -> bool:
    """
    Calls Qt's 'bool QDockWidget::event(QEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidget.html#event

    Parameters
    ----------

    event : QEvent
      Passed on as the address of its C++ object.
    """
    #  bool QDockWidget::event(QEvent *event)
    ritual = 'ritual_ZN11QDockWidget5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QDockWidget5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(event))

  @overload(QStyleOptionDockWidget)
  @overload(NoneType)
  def initStyleOption(
      self,
      option: Optional[QStyleOptionDockWidget],
  ) -> None:
    """
    Calls Qt's 'void QDockWidget::initStyleOption(QStyleOptionDockWidget
    *option) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidget.html#initStyleOption

    Parameters
    ----------

    option : Optional[QStyleOptionDockWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDockWidget::initStyleOption(QStyleOptionDockWidget *option)
    #      const
    ritual = (
        'ritual_ZNK11QDockWidget15initStyleOptionEP22QStyleOptionDockWidget')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QDockWidget15initStyleOptionEP22QStyleOptionDock'
          'Widget')
    self.uglySide.call(ritual, self._addressOf(option))


#  Qt's 'QList<QDockWidget *>': the list of QDockWidget, which
#  'QList[QDockWidget]' gives. It is made here, so that there is one as soon
#  as there can be a QDockWidget.
QList.createSpecialization(
    QDockWidget, 'address',
    make='ritual_list_make_QDockWidget_ptr',
    add='ritual_list_add_QDockWidget_ptr',
    size='ritual_list_size_QDockWidget_ptr',
    at='ritual_list_at_QDockWidget_ptr',
    drop='ritual_list_drop_QDockWidget_ptr',
)
