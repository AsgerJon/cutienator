"""
QAbstractFormBuilder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/abstractformbuilder.h, Qt 6.12.0. Changes made here are lost,
#  save '__doc__', 'applyProperties', written by hand on 2026-12-12, and
#  'load', 'save', written by hand on 2026-12-15, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QDir, QIODevice, QMetaEnum, QObject, QVariant
  from ..QtGui import QAction, QActionGroup
  from ..QtWidgets import QLayout, QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAction = WAIT['QAction']
  QDir = WAIT['QDir']
  QIODevice = WAIT['QIODevice']
  QObject = WAIT['QObject']
  QVariant = WAIT['QVariant']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractFormBuilder(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAbstractFormBuilder: a plain Python object standing
  in front of one C++ QAbstractFormBuilder.

  What exists
  -----------

  Every function of Qt's QAbstractFormBuilder that has a ritual and that
  Python can call so far, 14 names in all: 'workingDirectory',
  'setWorkingDirectory', 'load', 'save', 'errorString', 'addMenuAction',
  'applyPropertyInternally', 'createWidget', 'createLayout', 'createAction',
  'createActionGroup', 'checkProperty', 'reset', 'toolBarAreaMetaEnum'. It
  can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAbstractFormBuilder::~QAbstractFormBuilder()': the destructor:
    Python never removes a C++ QAbstractFormBuilder.
  - Qt's 'void QAbstractFormBuilder::loadExtraInfo(DomWidget *ui_widget,
    QWidget *widget, QWidget *parentWidget)': not a gap: names 'DomWidget',
    which Qt keeps out of its public API, and cutienator covers that alone.
  - Qt's 'QWidget *QAbstractFormBuilder::create(DomUI *ui, QWidget
    *parentWidget)': not a gap: names 'DomUI', which Qt keeps out of its
    public API, and cutienator covers that alone.
  - Qt's 'QWidget *QAbstractFormBuilder::create(DomWidget *ui_widget, QWidget
    *parentWidget)': not a gap: names 'DomWidget', which Qt keeps out of its
    public API, and cutienator covers that alone.
  - Qt's 'QLayout *QAbstractFormBuilder::create(DomLayout *ui_layout, QLayout
    *layout, QWidget *parentWidget)': not a gap: names 'DomLayout', which Qt
    keeps out of its public API, and cutienator covers that alone.
  - Qt's 'QLayoutItem *QAbstractFormBuilder::create(DomLayoutItem
    *ui_layoutItem, QLayout *layout, QWidget *parentWidget)': not a gap:
    names 'DomLayoutItem', which Qt keeps out of its public API, and
    cutienator covers that alone.
  - Qt's 'QAction *QAbstractFormBuilder::create(DomAction *ui_action, QObject
    *parent)': not a gap: names 'DomAction', which Qt keeps out of its public
    API, and cutienator covers that alone.
  - Qt's 'QActionGroup *QAbstractFormBuilder::create(DomActionGroup
    *ui_action_group, QObject *parent)': not a gap: names 'DomActionGroup',
    which Qt keeps out of its public API, and cutienator covers that alone.
  - Qt's 'void QAbstractFormBuilder::applyProperties(QObject *o, const
    QList<DomProperty *> &properties)': not a gap: takes a list of
    'DomProperty', which Qt keeps out of its public API, and cutienator
    covers that alone; its stub says so.
  - Qt's 'void QAbstractFormBuilder::applyTabStops(QWidget *widget,
    DomTabStops *tabStops)': not a gap: names 'DomTabStops', which Qt keeps
    out of its public API, and cutienator covers that alone.
  - Qt's 'void QAbstractFormBuilder::createCustomWidgets(DomCustomWidgets
    *a0)': not a gap: names 'DomCustomWidgets', which Qt keeps out of its
    public API, and cutienator covers that alone.
  - Qt's 'void QAbstractFormBuilder::createConnections(DomConnections *a0,
    QWidget *a1)': not a gap: names 'DomConnections', which Qt keeps out of
    its public API, and cutienator covers that alone.
  - Qt's 'void QAbstractFormBuilder::createResources(DomResources *a0)': not
    a gap: names 'DomResources', which Qt keeps out of its public API, and
    cutienator covers that alone.
  - Qt's 'bool QAbstractFormBuilder::addItem(DomLayoutItem *ui_item,
    QLayoutItem *item, QLayout *layout)': not a gap: names 'DomLayoutItem',
    which Qt keeps out of its public API, and cutienator covers that alone.
  - Qt's 'bool QAbstractFormBuilder::addItem(DomWidget *ui_widget, QWidget
    *widget, QWidget *parentWidget)': not a gap: names 'DomWidget', which Qt
    keeps out of its public API, and cutienator covers that alone.
  - Qt's 'void QAbstractFormBuilder::saveExtraInfo(QWidget *widget, DomWidget
    *ui_widget, DomWidget *ui_parentWidget)': not a gap: names 'DomWidget',
    which Qt keeps out of its public API, and cutienator covers that alone.
  - Qt's 'void QAbstractFormBuilder::saveDom(DomUI *ui, QWidget *widget)':
    not a gap: names 'DomUI', which Qt keeps out of its public API, and
    cutienator covers that alone.
  - Qt's 'DomActionRef *QAbstractFormBuilder::createActionRefDom(QAction
    *action)': not a gap: gives 'DomActionRef', which Qt keeps out of its
    public API, and cutienator covers that alone.
  - Qt's 'DomWidget *QAbstractFormBuilder::createDom(QWidget *widget,
    DomWidget *ui_parentWidget, bool recursive)': not a gap: names
    'DomWidget', which Qt keeps out of its public API, and cutienator covers
    that alone.
  - Qt's 'DomLayout *QAbstractFormBuilder::createDom(QLayout *layout,
    DomLayout *ui_layout, DomWidget *ui_parentWidget)': not a gap: names
    'DomLayout', which Qt keeps out of its public API, and cutienator covers
    that alone.
  - Qt's 'DomLayoutItem *QAbstractFormBuilder::createDom(QLayoutItem *item,
    DomLayout *ui_parentLayout, DomWidget *ui_parentWidget)': not a gap:
    names 'DomLayout', which Qt keeps out of its public API, and cutienator
    covers that alone.
  - Qt's 'DomSpacer *QAbstractFormBuilder::createDom(QSpacerItem *spacer,
    DomLayout *ui_parentLayout, DomWidget *ui_parentWidget)': not a gap:
    names 'DomLayout', which Qt keeps out of its public API, and cutienator
    covers that alone.
  - Qt's 'DomAction *QAbstractFormBuilder::createDom(QAction *action)': not a
    gap: gives 'DomAction', which Qt keeps out of its public API, and
    cutienator covers that alone.
  - Qt's 'DomActionGroup *QAbstractFormBuilder::createDom(QActionGroup
    *actionGroup)': not a gap: gives 'DomActionGroup', which Qt keeps out of
    its public API, and cutienator covers that alone.
  - Qt's 'DomConnections *QAbstractFormBuilder::saveConnections()': not a
    gap: gives 'DomConnections', which Qt keeps out of its public API, and
    cutienator covers that alone.
  - Qt's 'DomCustomWidgets *QAbstractFormBuilder::saveCustomWidgets()': not a
    gap: gives 'DomCustomWidgets', which Qt keeps out of its public API, and
    cutienator covers that alone.
  - Qt's 'DomTabStops *QAbstractFormBuilder::saveTabStops()': not a gap:
    gives 'DomTabStops', which Qt keeps out of its public API, and cutienator
    covers that alone.
  - Qt's 'DomResources *QAbstractFormBuilder::saveResources()': not a gap:
    gives 'DomResources', which Qt keeps out of its public API, and
    cutienator covers that alone.
  - Qt's 'DomProperty *QAbstractFormBuilder::createProperty(QObject *object,
    const QString &propertyName, const QVariant &value)': not a gap: gives
    'DomProperty', which Qt keeps out of its public API, and cutienator
    covers that alone.
  - Qt's 'void QAbstractFormBuilder::layoutInfo(DomLayout *layout, QObject
    *parent, int *margin, int *spacing)': not a gap: names 'DomLayout', which
    Qt keeps out of its public API, and cutienator covers that alone.

  What has no ritual
  ------------------

  66 of the 82 functions Qt declares: 62 not a gap; 4 forbidden.

  What to expect
  --------------

  - The C++ QAbstractFormBuilder is created at the first use, not by
    'QAbstractFormBuilder(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractFormBuilder.
  - 'applyProperties' holds a function that raises 'NotImplementedError',
    and its docstring says why: it is no gap, taking a list of
    'DomProperty', which Qt keeps out of its public API, as the next point
    says.
  - A class of a program built on QAbstractFormBuilder cannot write anew a
    function of '__virtual_left_out__', and is refused when it does. Each
    takes or gives a class of the XML of a .ui file, 'DomUI', 'DomWidget',
    'DomLayout', 'DomProperty' and the like, of Qt's private header
    'ui4_p.h', which Qt keeps out of its public API, and cutienator covers
    that alone, since 2026-12-08; 'layoutInfo' and 'applyProperties' among
    them. The ritual file is ready for them, as Qt's public header declares
    the Dom classes without what is in them: the Cute++ class takes a
    Python function for each, handing a Dom object as its address, and a
    ritual runs Qt's own of each ('ritual_own_...'). Two roads would cover
    them, neither taken: each Dom object as its address, a whole number,
    as a Vulkan handle is one, 'memory' in '__virtual_functions__', with a
    cute function at each name running Qt's own, so that a Python function
    could do more around Qt's own and hand the address on, never reading
    it; or cute classes of the Dom classes on 'ui4_p.h', which Qt's public
    API alone rules out.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def toolBarAreaMetaEnum() -> QMetaEnum:
    """
    Calls Qt's 'QMetaEnum QAbstractFormBuilder::toolBarAreaMetaEnum()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractformbuilder.html#toolBarAreaMetaEnum

    Returns
    -------

    QMetaEnum
      A new cute QMetaEnum around the copy Qt gave back. Python owns it.
    """
    #  QMetaEnum QAbstractFormBuilder::toolBarAreaMetaEnum()
    address = Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN20QAbstractFormBuilder19toolBarAreaMetaEnumEv',
    )
    from ..QtCore import QMetaEnum
    return QMetaEnum._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractFormBuilder'

  #  A C++ QAbstractFormBuilder Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractFormBuilder'

  #  The functions Qt calls itself that QAbstractFormBuilder is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'loadExtraInfo': (
          'void QAbstractFormBuilder::loadExtraInfo(DomWidget *, QWidget '
          '*, QWidget *)',
      ),
      'create': (
          'QWidget *QAbstractFormBuilder::create(DomUI *, QWidget *)',
          'QWidget *QAbstractFormBuilder::create(DomWidget *, QWidget *)',
          'QLayout *QAbstractFormBuilder::create(DomLayout *, QLayout *, '
          'QWidget *)',
          'QLayoutItem *QAbstractFormBuilder::create(DomLayoutItem *, '
          'QLayout *, QWidget *)',
          'QAction *QAbstractFormBuilder::create(DomAction *, QObject *)',
          'QActionGroup *QAbstractFormBuilder::create(DomActionGroup *, '
          'QObject *)',
      ),
      'applyProperties': (
          'void QAbstractFormBuilder::applyProperties(QObject *, const '
          'QList<DomProperty *> &)',
      ),
      'applyTabStops': (
          'void QAbstractFormBuilder::applyTabStops(QWidget *, DomTabStops '
          '*)',
      ),
      'createCustomWidgets': (
          'void QAbstractFormBuilder::createCustomWidgets(DomCustomWidgets '
          '*)',
      ),
      'createConnections': (
          'void QAbstractFormBuilder::createConnections(DomConnections *, '
          'QWidget *)',
      ),
      'createResources': (
          'void QAbstractFormBuilder::createResources(DomResources *)',
      ),
      'addItem': (
          'bool QAbstractFormBuilder::addItem(DomLayoutItem *, QLayoutItem '
          '*, QLayout *)',
          'bool QAbstractFormBuilder::addItem(DomWidget *, QWidget *, '
          'QWidget *)',
      ),
      'saveExtraInfo': (
          'void QAbstractFormBuilder::saveExtraInfo(QWidget *, DomWidget '
          '*, DomWidget *)',
      ),
      'saveDom': (
          'void QAbstractFormBuilder::saveDom(DomUI *, QWidget *)',
      ),
      'createActionRefDom': (
          'DomActionRef *QAbstractFormBuilder::createActionRefDom(QAction '
          '*)',
      ),
      'createDom': (
          'DomWidget *QAbstractFormBuilder::createDom(QWidget *, DomWidget '
          '*, bool)',
          'DomLayout *QAbstractFormBuilder::createDom(QLayout *, DomLayout '
          '*, DomWidget *)',
          'DomLayoutItem *QAbstractFormBuilder::createDom(QLayoutItem *, '
          'DomLayout *, DomWidget *)',
          'DomSpacer *QAbstractFormBuilder::createDom(QSpacerItem *, '
          'DomLayout *, DomWidget *)',
          'DomAction *QAbstractFormBuilder::createDom(QAction *)',
          'DomActionGroup *QAbstractFormBuilder::createDom(QActionGroup *)',
      ),
      'saveConnections': (
          'DomConnections *QAbstractFormBuilder::saveConnections()',
      ),
      'saveCustomWidgets': (
          'DomCustomWidgets *QAbstractFormBuilder::saveCustomWidgets()',
      ),
      'saveTabStops': (
          'DomTabStops *QAbstractFormBuilder::saveTabStops()',
      ),
      'saveResources': (
          'DomResources *QAbstractFormBuilder::saveResources()',
      ),
      'computeProperties': (
          'QList<DomProperty *> '
          'QAbstractFormBuilder::computeProperties(QObject *)',
      ),
      'createProperty': (
          'DomProperty *QAbstractFormBuilder::createProperty(QObject *, '
          'const QString &, const QVariant &)',
      ),
      'layoutInfo': (
          'void QAbstractFormBuilder::layoutInfo(DomLayout *, QObject *, '
          'int *, int *)',
      ),
  }

  #  The functions Qt calls itself that QAbstractFormBuilder is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'load': (
          ('_ZN20QAbstractFormBuilder4loadEP9QIODeviceP7QWidget',
           ('address', 'address', 'QtWidgets:QWidget'),
           (
               ('address', 'address', 'QtCore:QIODevice'),
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
      ),
      'save': (
          ('_ZN20QAbstractFormBuilder4saveEP9QIODeviceP7QWidget',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QIODevice'),
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
      ),
      'addMenuAction': (
          ('_ZN20QAbstractFormBuilder13addMenuActionEP7QAction',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QAction'),
           )),
      ),
      'createWidget': (
          ('_ZN20QAbstractFormBuilder12createWidgetERK7QStringP7QWidgetS2_',
           ('address', 'address', 'QtWidgets:QWidget'),
           (
               ('address', 'text', ''),
               ('address', 'address', 'QtWidgets:QWidget'),
               ('address', 'text', ''),
           )),
      ),
      'createLayout': (
          ('_ZN20QAbstractFormBuilder12createLayoutERK7QStringP7QObjectS2_',
           ('address', 'address', 'QtWidgets:QLayout'),
           (
               ('address', 'text', ''),
               ('address', 'address', 'QtCore:QObject'),
               ('address', 'text', ''),
           )),
      ),
      'createAction': (
          ('_ZN20QAbstractFormBuilder12createActionEP7QObjectRK7QString',
           ('address', 'address', 'QtGui:QAction'),
           (
               ('address', 'address', 'QtCore:QObject'),
               ('address', 'text', ''),
           )),
      ),
      'createActionGroup': (
          ('_ZN20QAbstractFormBuilder17createActionGroupEP7QObjectRK7QStrin'
           'g',
           ('address', 'address', 'QtGui:QActionGroup'),
           (
               ('address', 'address', 'QtCore:QObject'),
               ('address', 'text', ''),
           )),
      ),
      'checkProperty': (
          ('_ZNK20QAbstractFormBuilder13checkPropertyEP7QObjectRK7QString',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
               ('address', 'text', ''),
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

  def workingDirectory(self) -> QDir:
    """
    Calls Qt's 'QDir QAbstractFormBuilder::workingDirectory() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractformbuilder.html#workingDirectory

    Returns
    -------

    QDir
      A new cute QDir around the copy Qt gave back. Python owns it.
    """
    #  QDir QAbstractFormBuilder::workingDirectory() const
    address = self.uglySide.call(
        'ritual_ZNK20QAbstractFormBuilder16workingDirectoryEv',
    )
    from ..QtCore import QDir
    return QDir._cuteOwning(address)

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QAbstractFormBuilder::errorString() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractformbuilder.html#errorString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractFormBuilder::errorString() const
    return self.uglySide.call(
        'ritual_ZNK20QAbstractFormBuilder11errorStringEv',
    )

  @overload(QObject, str)
  @overload(NoneType, str)
  def checkProperty(self, obj: Optional[QObject], prop: str) -> bool:
    """
    Calls Qt's 'bool QAbstractFormBuilder::checkProperty(QObject *obj, const
    QString &prop) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractformbuilder.html#checkProperty

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    prop : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QAbstractFormBuilder::checkProperty(QObject *obj, const QString
    #      &prop) const
    ritual = (
        'ritual_ZNK20QAbstractFormBuilder13checkPropertyEP7QObjectRK7QStrin'
        'g')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK20QAbstractFormBuilder13checkPropertyEP7QObjectRK7'
          'QString')
    return self.uglySide.call(ritual, self._addressOf(obj), prop)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QDir)
  def setWorkingDirectory(self, directory: QDir) -> None:
    """
    Calls Qt's 'void QAbstractFormBuilder::setWorkingDirectory(const QDir
    &directory)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractformbuilder.html#setWorkingDirectory

    Parameters
    ----------

    directory : QDir
      Passed on as a value: Qt reads the C++ QDir, which stays Python's own.
    """
    #  void QAbstractFormBuilder::setWorkingDirectory(const QDir &directory)
    self.uglySide.call(
        'ritual_ZN20QAbstractFormBuilder19setWorkingDirectoryERK4QDir',
        self._valueOf(directory),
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
    'QAbstractFormBuilder::QAbstractFormBuilder()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractformbuilder.html#QAbstractFormBuilder
    """
    #  QAbstractFormBuilder::QAbstractFormBuilder()
    self._noteCreation(QAbstractFormBuilder, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN20QAbstractFormBuilderC1Ev',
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

  @overload(QIODevice)
  @overload(NoneType)
  @overload(QIODevice, QWidget)
  @overload(QIODevice, NoneType)
  @overload(NoneType, QWidget)
  @overload(NoneType, NoneType)
  def load(
      self,
      dev: Optional[QIODevice],
      parentWidget: Optional[QWidget] = None,
  ) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget *QAbstractFormBuilder::load(QIODevice *dev, QWidget
    *parentWidget)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractformbuilder.html#load

    Parameters
    ----------

    dev : Optional[QIODevice]
      Passed on as the address of its C++ object, which Qt reads for the call
      alone: it stays Python's own. None is passed on as no object.

    parentWidget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *QAbstractFormBuilder::load(QIODevice *dev, QWidget
    #      *parentWidget)
    ritual = 'ritual_ZN20QAbstractFormBuilder4loadEP9QIODeviceP7QWidget'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QAbstractFormBuilder4loadEP9QIODeviceP7QWidget')
    address = self.uglySide.call(
        ritual, self._lentAddressOf(dev), self._addressOf(parentWidget),
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @overload(QIODevice, QWidget)
  @overload(QIODevice, NoneType)
  @overload(NoneType, QWidget)
  @overload(NoneType, NoneType)
  def save(
      self,
      dev: Optional[QIODevice],
      widget: Optional[QWidget],
  ) -> None:
    """
    Calls Qt's 'void QAbstractFormBuilder::save(QIODevice *dev, QWidget
    *widget)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractformbuilder.html#save

    Parameters
    ----------

    dev : Optional[QIODevice]
      Passed on as the address of its C++ object, which Qt writes into for
      the call alone: it stays Python's own. None is passed on as no object.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractFormBuilder::save(QIODevice *dev, QWidget *widget)
    ritual = 'ritual_ZN20QAbstractFormBuilder4saveEP9QIODeviceP7QWidget'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QAbstractFormBuilder4saveEP9QIODeviceP7QWidget')
    self.uglySide.call(
        ritual, self._lentAddressOf(dev), self._addressOf(widget),
    )

  @overload(QAction)
  @overload(NoneType)
  def addMenuAction(self, action: Optional[QAction]) -> None:
    """
    Calls Qt's 'void QAbstractFormBuilder::addMenuAction(QAction *action)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractformbuilder.html#addMenuAction

    Parameters
    ----------

    action : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractFormBuilder::addMenuAction(QAction *action)
    ritual = 'ritual_ZN20QAbstractFormBuilder13addMenuActionEP7QAction'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QAbstractFormBuilder13addMenuActionEP7QAction'
    self.uglySide.call(ritual, self._addressOf(action))

  @overload(QObject, str, QVariant)
  @overload(NoneType, str, QVariant)
  def applyPropertyInternally(
      self,
      o: Optional[QObject],
      propertyName: str,
      value: QVariant,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractFormBuilder::applyPropertyInternally(QObject
    *o, const QString &propertyName, const QVariant &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractformbuilder.html#applyPropertyInternally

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
    #  bool QAbstractFormBuilder::applyPropertyInternally(QObject *o, const
    #      QString &propertyName, const QVariant &value)
    return self.uglySide.call(
        'ritual_ZN20QAbstractFormBuilder23applyPropertyInternallyEP7QObject'
        'RK7QStringRK8QVariant',
        self._addressOf(o), propertyName, self._valueOf(value),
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
    Calls Qt's 'QWidget *QAbstractFormBuilder::createWidget(const QString
    &widgetName, QWidget *parentWidget, const QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractformbuilder.html#createWidget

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
    #  QWidget *QAbstractFormBuilder::createWidget(const QString &widgetName,
    #      QWidget *parentWidget, const QString &name)
    ritual = (
        'ritual_ZN20QAbstractFormBuilder12createWidgetERK7QStringP7QWidgetS'
        '2_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QAbstractFormBuilder12createWidgetERK7QStringP7QW'
          'idgetS2_')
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
    Calls Qt's 'QLayout *QAbstractFormBuilder::createLayout(const QString
    &layoutName, QObject *parent, const QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractformbuilder.html#createLayout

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
    #  QLayout *QAbstractFormBuilder::createLayout(const QString &layoutName,
    #      QObject *parent, const QString &name)
    ritual = (
        'ritual_ZN20QAbstractFormBuilder12createLayoutERK7QStringP7QObjectS'
        '2_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QAbstractFormBuilder12createLayoutERK7QStringP7QO'
          'bjectS2_')
    address = self.uglySide.call(
        ritual, layoutName, self._addressOf(parent), name,
    )
    from ..QtWidgets import QLayout
    return QLayout._cuteAt(address)

  @overload(QObject, str)
  @overload(NoneType, str)
  def createAction(
      self,
      parent: Optional[QObject],
      name: str,
  ) -> Optional[QAction]:
    """
    Calls Qt's 'QAction *QAbstractFormBuilder::createAction(QObject *parent,
    const QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractformbuilder.html#createAction

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QAction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAction *QAbstractFormBuilder::createAction(QObject *parent, const
    #      QString &name)
    ritual = (
        'ritual_ZN20QAbstractFormBuilder12createActionEP7QObjectRK7QString')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QAbstractFormBuilder12createActionEP7QObjectRK7QS'
          'tring')
    address = self.uglySide.call(ritual, self._addressOf(parent), name)
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @overload(QObject, str)
  @overload(NoneType, str)
  def createActionGroup(
      self,
      parent: Optional[QObject],
      name: str,
  ) -> Optional[QActionGroup]:
    """
    Calls Qt's 'QActionGroup *QAbstractFormBuilder::createActionGroup(QObject
    *parent, const QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractformbuilder.html#createActionGroup

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QActionGroup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QActionGroup *QAbstractFormBuilder::createActionGroup(QObject *parent,
    #      const QString &name)
    ritual = (
        'ritual_ZN20QAbstractFormBuilder17createActionGroupEP7QObjectRK7QSt'
        'ring')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QAbstractFormBuilder17createActionGroupEP7QObject'
          'RK7QString')
    address = self.uglySide.call(ritual, self._addressOf(parent), name)
    from ..QtGui import QActionGroup
    return QActionGroup._cuteAt(address)

  def reset(self) -> None:
    """
    Calls Qt's 'void QAbstractFormBuilder::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractformbuilder.html#reset
    """
    #  void QAbstractFormBuilder::reset()
    self.uglySide.call('ritual_ZN20QAbstractFormBuilder5resetEv')

  @staticmethod
  def applyProperties(*__, **_) -> Never:
    """
    Qt's 'void QAbstractFormBuilder::applyProperties(QObject *o, const
    QList<DomProperty *> &properties)': not a gap: takes a list of
    'DomProperty', a class of Qt's private header 'ui4_p.h' (a property of
    a widget as a .ui file writes it), which Qt keeps out of its public
    API, and cutienator covers that alone, since 2026-12-08, as every
    other function of QAbstractFormBuilder naming a Dom class. Written by
    hand on 2026-12-12: ClassGenerator wrote it as a list with no cute
    class, looking no further than 'QList<DomProperty *>'.

    Two roads would cover it, neither taken: the list as one of
    addresses, each DomProperty a whole number, which a program could only
    hand on to Qt's own function (its ritual, 'ritual_own_...', is in the
    ritual file; a list of such addresses is not); or cute classes of the
    Dom classes on 'ui4_p.h', which Qt's public API alone rules out.
    """
    raise NotImplementedError(
        "'QAbstractFormBuilder.applyProperties' has no cute function, and "
        "is no gap. Qt's 'void QAbstractFormBuilder::applyProperties("
        "QObject *o, const QList<DomProperty *> &properties)' takes a list "
        "of 'DomProperty', a class of Qt's private header 'ui4_p.h', which "
        "Qt keeps out of its public API, and cutienator covers that alone.")
