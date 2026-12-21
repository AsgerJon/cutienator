"""
QFormBuilder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/formbuilder.h, Qt 6.12.0. Changes made here are lost, save
#  'widgetByName', written by hand on 2026-12-16, and '__doc__', 'create',
#  'createConnections', 'addItem', 'applyProperties', written by hand on
#  2026-12-21, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ._dom_children import domCheckWhole
from ..QtCore import QList, QStringList
from . import QAbstractFormBuilder

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Sequence

  from ..QtCore import QObject
  from ..QtGui import QAction, QActionGroup
  from ..QtWidgets import QLayout, QLayoutItem, QWidget
  from ..QtUiPlugin import QDesignerCustomWidgetInterface
  from . import DomAction, DomActionGroup, DomConnections, DomLayout
  from . import DomLayoutItem, DomProperty, DomUI, DomWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QLayout = WAIT['QLayout']
  QLayoutItem = WAIT['QLayoutItem']
  QObject = WAIT['QObject']
  QWidget = WAIT['QWidget']
  DomAction = WAIT['DomAction']
  DomActionGroup = WAIT['DomActionGroup']
  DomConnections = WAIT['DomConnections']
  DomLayout = WAIT['DomLayout']
  DomLayoutItem = WAIT['DomLayoutItem']
  DomUI = WAIT['DomUI']
  DomWidget = WAIT['DomWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFormBuilder(QAbstractFormBuilder):
  """
  The cute side of Qt's QFormBuilder: a plain Python object standing in front
  of one C++ QFormBuilder.

  It is built on the cute 'QAbstractFormBuilder', as Qt's QFormBuilder is
  built on Qt's QAbstractFormBuilder, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QFormBuilder that has a ritual and that Python can
  call so far, 13 names in all: 'pluginPaths', 'clearPluginPaths',
  'addPluginPath', 'setPluginPath', 'customWidgets', 'createWidget',
  'createLayout', 'updateCustomWidgets', 'widgetByName'; and, written by
  hand on 2026-12-21, the 4 taking a Dom class of Qt Designer, a class of
  the XML of a .ui file, as 'DomUI' or 'DomWidget': 'create',
  'createConnections', 'addItem', 'applyProperties'. What
  'QAbstractFormBuilder' says of those, and of the functions giving or
  taking a Dom class that a class of a program writes anew, holds here.
  It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFormBuilder::~QFormBuilder()': the destructor: Python never
    removes a C++ QFormBuilder.

  What has no ritual
  ------------------

  None of the 21 functions Qt declares.

  What to expect
  --------------

  - The C++ QFormBuilder is created at the first use, not by
    'QFormBuilder(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QFormBuilder.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QWidget, str)
  @overload(NoneType, str)
  def widgetByName(
      topLevel: Optional[QWidget],
      name: str,
  ) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget *QFormBuilder::widgetByName(QWidget *topLevel, const
    QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qformbuilder.html#widgetByName

    Parameters
    ----------

    topLevel : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *QFormBuilder::widgetByName(QWidget *topLevel, const QString
    #      &name)
    address = Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN12QFormBuilder12widgetByNameEP7QWidgetRK7QString',
        CuteMixin._lentAddressOf(topLevel), name,
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFormBuilder'

  #  A C++ QFormBuilder Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QFormBuilder'

  #  The functions Qt calls itself that QFormBuilder is the first to declare.
  #  A class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'updateCustomWidgets': (
          ('_ZN12QFormBuilder19updateCustomWidgetsEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def pluginPaths(self) -> QStringList:
    """
    Calls Qt's 'QStringList QFormBuilder::pluginPaths() const'.

    Qt's own words: https://doc.qt.io/qt-6/qformbuilder.html#pluginPaths

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QFormBuilder::pluginPaths() const
    address = self.uglySide.call('ritual_ZNK12QFormBuilder11pluginPathsEv')
    return QStringList._cuteOwning(address)

  def customWidgets(self) -> QList[QDesignerCustomWidgetInterface]:
    """
    Calls Qt's 'QList<QDesignerCustomWidgetInterface *>
    QFormBuilder::customWidgets() const'.

    Qt's own words: https://doc.qt.io/qt-6/qformbuilder.html#customWidgets

    Returns
    -------

    QList[QDesignerCustomWidgetInterface]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QDesignerCustomWidgetInterface *> QFormBuilder::customWidgets()
    #      const
    address = self.uglySide.call('ritual_ZNK12QFormBuilder13customWidgetsEv')
    from ..QtUiPlugin import QDesignerCustomWidgetInterface
    return QList[QDesignerCustomWidgetInterface]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QStringList)
  def setPluginPath(self, pluginPaths: QStringList) -> None:
    """
    Calls Qt's 'void QFormBuilder::setPluginPath(const QStringList
    &pluginPaths)'.

    Qt's own words: https://doc.qt.io/qt-6/qformbuilder.html#setPluginPath

    Parameters
    ----------

    pluginPaths : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QFormBuilder::setPluginPath(const QStringList &pluginPaths)
    self.uglySide.call(
        'ritual_ZN12QFormBuilder13setPluginPathERK5QListI7QStringE',
        self._valueOf(pluginPaths),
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
    Notes what was given, for Qt's 'QFormBuilder::QFormBuilder()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qformbuilder.html#QFormBuilder
    """
    #  QFormBuilder::QFormBuilder()
    self._noteCreation(QFormBuilder, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN12QFormBuilderC1Ev',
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

  def clearPluginPaths(self) -> None:
    """
    Calls Qt's 'void QFormBuilder::clearPluginPaths()'.

    Qt's own words: https://doc.qt.io/qt-6/qformbuilder.html#clearPluginPaths
    """
    #  void QFormBuilder::clearPluginPaths()
    self.uglySide.call('ritual_ZN12QFormBuilder16clearPluginPathsEv')

  @overload(str)
  def addPluginPath(self, pluginPath: str) -> None:
    """
    Calls Qt's 'void QFormBuilder::addPluginPath(const QString &pluginPath)'.

    Qt's own words: https://doc.qt.io/qt-6/qformbuilder.html#addPluginPath

    Parameters
    ----------

    pluginPath : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFormBuilder::addPluginPath(const QString &pluginPath)
    self.uglySide.call(
        'ritual_ZN12QFormBuilder13addPluginPathERK7QString', pluginPath,
    )

  @overload(str, QWidget, str)
  @overload(str, NoneType, str)
  def createWidget(
      self,
      widgetName: str,
      parentWidget: Optional[QWidget],
      name: str,
  ) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget *QFormBuilder::createWidget(const QString
    &widgetName, QWidget *parentWidget, const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qformbuilder.html#createWidget

    Parameters
    ----------

    widgetName : str
      Passed on as it is: a QString is made of it for the call.

    parentWidget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *QFormBuilder::createWidget(const QString &widgetName, QWidget
    #      *parentWidget, const QString &name)
    ritual = 'ritual_ZN12QFormBuilder12createWidgetERK7QStringP7QWidgetS2_'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN12QFormBuilder12createWidgetERK7QStringP7QWidgetS2_')
    address = self.uglySide.call(
        ritual, widgetName, self._addressOf(parentWidget), name,
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @overload(str, QObject, str)
  @overload(str, NoneType, str)
  def createLayout(
      self,
      layoutName: str,
      parent: Optional[QObject],
      name: str,
  ) -> Optional[QLayout]:
    """
    Calls Qt's 'QLayout *QFormBuilder::createLayout(const QString
    &layoutName, QObject *parent, const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qformbuilder.html#createLayout

    Parameters
    ----------

    layoutName : str
      Passed on as it is: a QString is made of it for the call.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QLayout]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLayout *QFormBuilder::createLayout(const QString &layoutName, QObject
    #      *parent, const QString &name)
    ritual = 'ritual_ZN12QFormBuilder12createLayoutERK7QStringP7QObjectS2_'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN12QFormBuilder12createLayoutERK7QStringP7QObjectS2_')
    address = self.uglySide.call(
        ritual, layoutName, self._addressOf(parent), name,
    )
    from ..QtWidgets import QLayout
    return QLayout._cuteAt(address)

  def updateCustomWidgets(self) -> None:
    """
    Calls Qt's 'void QFormBuilder::updateCustomWidgets()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilder.html#updateCustomWidgets
    """
    #  void QFormBuilder::updateCustomWidgets()
    ritual = 'ritual_ZN12QFormBuilder19updateCustomWidgetsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QFormBuilder19updateCustomWidgetsEv'
    self.uglySide.call(ritual)

  #  The functions below take a Dom class of Qt Designer's 'ui4_p.h',
  #  written by hand on 2026-12-21: QFormBuilder writes them anew, and each
  #  runs Qt's own of QFormBuilder, also where a class of the program wrote
  #  the name anew, as 'super().create(...)' asks. See
  #  'QAbstractFormBuilder', which says what each does and how Qt lends a
  #  Dom object to the one a program writes.

  @overload(DomUI, QWidget)
  @overload(DomUI, NoneType)
  def create(
      self,
      ui: DomUI,
      parentWidget: Optional[QWidget],
  ) -> Optional[QWidget]:
    """
    Calls Qt's own 'QWidget *QFormBuilder::create(DomUI *ui, QWidget
    *parentWidget)', which runs QAbstractFormBuilder's: makes the window
    of the form 'ui', under 'parentWidget'.

    Parameters
    ----------

    ui : DomUI
      The form, which Qt reads for the call alone.

    parentWidget : Optional[QWidget]
      The parent of the window, which stays the program's own, or None.

    Returns
    -------

    Optional[QWidget]
      The cute object standing for the window. None when Qt made none.
    """
    domCheckWhole(ui, 'create')
    #  QWidget *QFormBuilder::create(DomUI *ui, QWidget *parentWidget)
    address = self.uglySide.call(
        'ritual_own_ZN12QFormBuilder6createEP5DomUIP7QWidget',
        self._lentAddressOf(ui), self._lentAddressOf(parentWidget),
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @overload(DomWidget, QWidget)
  @overload(DomWidget, NoneType)
  def create(
      self,
      ui_widget: DomWidget,
      parentWidget: Optional[QWidget],
  ) -> Optional[QWidget]:
    """
    Calls Qt's own 'QWidget *QFormBuilder::create(DomWidget *ui_widget,
    QWidget *parentWidget)': makes the widget 'ui_widget' tells of, and
    those inside it, under 'parentWidget'; a plain QWidget holding a
    layout alone gets a margin of 0, as Qt Designer makes such.

    Parameters
    ----------

    ui_widget : DomWidget
      The widget of the form, which Qt reads for the call alone.

    parentWidget : Optional[QWidget]
      The parent of the widget, which stays the program's own, or None.

    Returns
    -------

    Optional[QWidget]
      The cute object standing for the widget. None when Qt made none.
    """
    domCheckWhole(ui_widget, 'create')
    #  QWidget *QFormBuilder::create(DomWidget *ui_widget, QWidget
    #      *parentWidget)
    address = self.uglySide.call(
        'ritual_own_ZN12QFormBuilder6createEP9DomWidgetP7QWidget',
        self._lentAddressOf(ui_widget), self._lentAddressOf(parentWidget),
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @overload(DomLayout, QLayout, QWidget)
  @overload(DomLayout, QLayout, NoneType)
  @overload(DomLayout, NoneType, QWidget)
  def create(
      self,
      ui_layout: DomLayout,
      layout: Optional[QLayout],
      parentWidget: Optional[QWidget],
  ) -> Optional[QLayout]:
    """
    Calls Qt's own 'QLayout *QFormBuilder::create(DomLayout *ui_layout,
    QLayout *layout, QWidget *parentWidget)': makes the layout 'ui_layout'
    tells of, inside 'layout', or else on 'parentWidget'. Not both are
    None: Qt reads one of them without looking.

    Parameters
    ----------

    ui_layout : DomLayout
      The layout of the form, which Qt reads for the call alone.

    layout : Optional[QLayout]
      The layout it goes inside, which stays the program's own, or None.

    parentWidget : Optional[QWidget]
      The widget it goes on, which stays the program's own, or None.

    Returns
    -------

    Optional[QLayout]
      The cute object standing for the layout. None when Qt made none.
    """
    domCheckWhole(ui_layout, 'create')
    #  QLayout *QFormBuilder::create(DomLayout *ui_layout, QLayout *layout,
    #      QWidget *parentWidget)
    address = self.uglySide.call(
        'ritual_own_ZN12QFormBuilder6createEP9DomLayoutP7QLayoutP7QWidget',
        self._lentAddressOf(ui_layout), self._lentAddressOf(layout),
        self._lentAddressOf(parentWidget),
    )
    from ..QtWidgets import QLayout
    return QLayout._cuteAt(address)

  @overload(DomLayoutItem, QLayout, QWidget)
  @overload(DomLayoutItem, QLayout, NoneType)
  def create(
      self,
      ui_layoutItem: DomLayoutItem,
      layout: QLayout,
      parentWidget: Optional[QWidget],
  ) -> Optional[QLayoutItem]:
    """
    Calls Qt's own 'QLayoutItem *QFormBuilder::create(DomLayoutItem
    *ui_layoutItem, QLayout *layout, QWidget *parentWidget)', which runs
    QAbstractFormBuilder's: makes the item of 'layout' 'ui_layoutItem'
    tells of, without adding it to 'layout'.

    Parameters
    ----------

    ui_layoutItem : DomLayoutItem
      The item of the form, which Qt reads for the call alone.

    layout : QLayout
      The layout the item is made for, which stays the program's own.

    parentWidget : Optional[QWidget]
      The widget a widget of the item goes on, or None.

    Returns
    -------

    Optional[QLayoutItem]
      The cute object standing for the new item, which nothing holds
      until it is added to a layout. None when Qt made none.
    """
    domCheckWhole(ui_layoutItem, 'create')
    #  QLayoutItem *QFormBuilder::create(DomLayoutItem *ui_layoutItem,
    #      QLayout *layout, QWidget *parentWidget)
    address = self.uglySide.call(
        'ritual_own_ZN12QFormBuilder6createEP13DomLayoutItemP7QLayoutP7QWi'
        'dget',
        self._lentAddressOf(ui_layoutItem), self._lentAddressOf(layout),
        self._lentAddressOf(parentWidget),
    )
    from ..QtWidgets import QLayoutItem
    return QLayoutItem._cuteAt(address)

  @overload(DomAction, QObject)
  @overload(DomAction, NoneType)
  def create(
      self,
      ui_action: DomAction,
      parent: Optional[QObject],
  ) -> Optional[QAction]:
    """
    Calls Qt's own 'QAction *QFormBuilder::create(DomAction *ui_action,
    QObject *parent)', which runs QAbstractFormBuilder's: makes the action
    'ui_action' tells of, under 'parent'.

    Parameters
    ----------

    ui_action : DomAction
      The action of the form, which Qt reads for the call alone.

    parent : Optional[QObject]
      The parent of the action, which stays the program's own, or None.

    Returns
    -------

    Optional[QAction]
      The cute object standing for the action. None when Qt made none.
    """
    domCheckWhole(ui_action, 'create')
    #  QAction *QFormBuilder::create(DomAction *ui_action, QObject *parent)
    address = self.uglySide.call(
        'ritual_own_ZN12QFormBuilder6createEP9DomActionP7QObject',
        self._lentAddressOf(ui_action), self._lentAddressOf(parent),
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @overload(DomActionGroup, QObject)
  @overload(DomActionGroup, NoneType)
  def create(
      self,
      ui_action_group: DomActionGroup,
      parent: Optional[QObject],
  ) -> Optional[QActionGroup]:
    """
    Calls Qt's own 'QActionGroup *QFormBuilder::create(DomActionGroup
    *ui_action_group, QObject *parent)', which runs QAbstractFormBuilder's:
    makes the group of actions 'ui_action_group' tells of, and its
    actions, under 'parent'.

    Parameters
    ----------

    ui_action_group : DomActionGroup
      The group of the form, which Qt reads for the call alone.

    parent : Optional[QObject]
      The parent of the group, which stays the program's own, or None.

    Returns
    -------

    Optional[QActionGroup]
      The cute object standing for the group. None when Qt made none.
    """
    domCheckWhole(ui_action_group, 'create')
    #  QActionGroup *QFormBuilder::create(DomActionGroup *ui_action_group,
    #      QObject *parent)
    address = self.uglySide.call(
        'ritual_own_ZN12QFormBuilder6createEP14DomActionGroupP7QObject',
        self._lentAddressOf(ui_action_group), self._lentAddressOf(parent),
    )
    from ..QtGui import QActionGroup
    return QActionGroup._cuteAt(address)

  @overload(DomConnections, QWidget)
  @overload(DomConnections, NoneType)
  @overload(NoneType, QWidget)
  @overload(NoneType, NoneType)
  def createConnections(
      self,
      connections: Optional[DomConnections],
      widget: Optional[QWidget],
  ) -> None:
    """
    Calls Qt's own 'void QFormBuilder::createConnections(DomConnections
    *connections, QWidget *widget)': connects each signal of the form to
    its slot, finding sender and receiver among 'widget' and its children
    by their names. Nothing for None.

    Parameters
    ----------

    connections : Optional[DomConnections]
      The connections of the form, which Qt reads for the call alone, or
      None.

    widget : Optional[QWidget]
      The window, which stays the program's own. None only with no
      connections: Qt reads it without looking.

    Raises
    ------

    TypeError
      'widget' is None, and 'connections' is not.
    """
    domCheckWhole(connections, 'createConnections')
    #  void QFormBuilder::createConnections(DomConnections *connections,
    #      QWidget *widget)
    if connections is not None and widget is None:
      infoSpec = """'QFormBuilder.createConnections' takes the window the
      connections are in, not None: Qt reads it without looking."""
      raise TypeError(' '.join(infoSpec.split()))
    self.uglySide.call(
        'ritual_own_ZN12QFormBuilder17createConnectionsEP14DomConnectionsP'
        '7QWidget',
        self._lentAddressOf(connections), self._lentAddressOf(widget),
    )

  @overload(DomLayoutItem, QLayoutItem, QLayout)
  def addItem(
      self,
      ui_item: DomLayoutItem,
      item: QLayoutItem,
      layout: QLayout,
  ) -> bool:
    """
    Calls Qt's own 'bool QFormBuilder::addItem(DomLayoutItem *ui_item,
    QLayoutItem *item, QLayout *layout)', which runs QAbstractFormBuilder's:
    adds 'item' to 'layout', in the row and column of 'ui_item' for a grid
    or a form.

    Parameters
    ----------

    ui_item : DomLayoutItem
      The item of the form, which Qt reads for the call alone.

    item : QLayoutItem
      The item, which 'layout' holds from here on.

    layout : QLayout
      The layout, which stays the program's own.

    Returns
    -------

    bool
      False when 'item' holds no widget, layout or spacer, and was not
      added.
    """
    domCheckWhole(ui_item, 'addItem')
    #  bool QFormBuilder::addItem(DomLayoutItem *ui_item, QLayoutItem *item,
    #      QLayout *layout)
    return self.uglySide.call(
        'ritual_own_ZN12QFormBuilder7addItemEP13DomLayoutItemP11QLayoutIte'
        'mP7QLayout',
        self._lentAddressOf(ui_item), self._addressOf(item),
        self._lentAddressOf(layout),
    )

  @overload(DomWidget, QWidget, QWidget)
  @overload(DomWidget, QWidget, NoneType)
  def addItem(
      self,
      ui_widget: DomWidget,
      widget: QWidget,
      parentWidget: Optional[QWidget],
  ) -> bool:
    """
    Calls Qt's own 'bool QFormBuilder::addItem(DomWidget *ui_widget, QWidget
    *widget, QWidget *parentWidget)', which runs QAbstractFormBuilder's:
    adds 'widget' to 'parentWidget' as a page, a tab, a dock or the like
    where the parent holds such. Nothing for no parent.

    Parameters
    ----------

    ui_widget : DomWidget
      The widget of the form, which Qt reads for the call alone.

    widget : QWidget
      The widget, which the parent holds from here on.

    parentWidget : Optional[QWidget]
      The parent, or None.

    Returns
    -------

    bool
      Whether Qt took it.
    """
    domCheckWhole(ui_widget, 'addItem')
    #  bool QFormBuilder::addItem(DomWidget *ui_widget, QWidget *widget,
    #      QWidget *parentWidget)
    return self.uglySide.call(
        'ritual_own_ZN12QFormBuilder7addItemEP9DomWidgetP7QWidgetS3_',
        self._lentAddressOf(ui_widget), self._addressOf(widget),
        self._lentAddressOf(parentWidget),
    )

  @overload(QObject, list)
  @overload(QObject, tuple)
  def applyProperties(
      self,
      o: QObject,
      properties: Sequence[DomProperty],
  ) -> None:
    """
    Calls Qt's own 'void QFormBuilder::applyProperties(QObject *o, const
    QList<DomProperty *> &properties)': sets each property of 'o' the list
    tells of, by its name, as a dynamic property where 'o' has none of
    that name.

    Parameters
    ----------

    o : QObject
      The object whose properties are set, which stays the program's own.

    properties : Sequence[DomProperty]
      Each a DomProperty, which Qt reads for the call alone.

    Raises
    ------

    TypeError
      None or an object of another class in 'properties'.
    """
    domCheckWhole(properties, 'applyProperties')
    #  void QFormBuilder::applyProperties(QObject *o, const
    #      QList<DomProperty *> &properties)
    listed = self._makePropertyList('applyProperties', properties)
    try:
      self.uglySide.call(
          'ritual_own_ZN12QFormBuilder15applyPropertiesEP7QObjectRK5QListIP'
          '11DomPropertyE',
          self._lentAddressOf(o), listed,
      )
    finally:
      Rituals.callFrom(
          'QtDesigner',
          'ritual_cute_q_abstract_form_builder_property_list_delete',
          listed,
      )
