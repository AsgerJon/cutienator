"""
QDesignerComponents binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/qdesigner_components.h, Qt 6.12.0. Changes made here are lost,
#  save '_cuteComponentsCore', 'createActionEditor', 'createResourceEditor',
#  'defaultPluginPaths', 'initializePlugins', written by hand on 2026-12-07
#  and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional

  from ..QtCore import QStringList
  from ..QtWidgets import QWidget
  from . import QDesignerActionEditorInterface
  from . import QDesignerFormEditorInterface


class QDesignerComponents(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDesignerComponents: a plain Python object standing
  in front of one C++ QDesignerComponents.

  C++ hands a QDesignerComponents around as a copy, so every C++
  QDesignerComponents behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDesignerComponents that has a ritual and that
  Python can call so far, 4 names in all: 'createActionEditor',
  'createResourceEditor', 'defaultPluginPaths', 'initializePlugins'. It can
  be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDesignerComponents::~QDesignerComponents()': the destructor:
    Python removes its C++ QDesignerComponents by it, and has no other use
    for it.

  What has no ritual
  ------------------

  8 of the 15 functions Qt declares: 8 cannot be called and cannot be
  called through the meta-object and cannot be copied. Qt's library of
  QDesignerComponents, 'libQt6DesignerComponents', is a part of Qt that no
  ritual folder stands for, so the target file of QtDesigner is not joined
  to it, and each of the 8 makes a class only that library has
  ('qdesigner_internal::FormEditor', 'WidgetBox', 'PropertyEditor',
  'ObjectInspector', 'TaskMenuComponent', 'SignalSlotEditorWindow') or
  loads its resources.

  What to expect
  --------------

  - The C++ QDesignerComponents is created at the first use, not by
    'QDesignerComponents(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDesignerComponents back gives a copy the ritual made
    for Python, in a new cute QDesignerComponents.
  - 'createActionEditor', 'createResourceEditor', 'defaultPluginPaths' and
    'initializePlugins' are written by hand, on rituals holding a copy of
    Qt's code, which calls only what QtDesigner's own library offers. A
    wrong argument is refused with 'TypeException', and None for the core,
    which Qt's code reads without asking. 'createActionEditor' and
    'createResourceEditor' refuse with 'RuntimeError' a core that has no
    settings manager, or no extension manager for 'createResourceEditor',
    which Qt's code would read; 'initializePlugins' refuses so a core
    whose widget database or widget factory of Qt's own classes lacks
    what Qt's code reads, as the ritual
    'ritual_cute_components_plugins_lack' finds. What the two create
    functions make with no parent is Python's, removed by Qt's
    'deleteLater' when the program lets go of it; 'createActionEditor'
    gives a 'qdesigner_internal.ActionEditor'.
  - Each name of Qt's QDesignerComponents that has no cute function yet,
    'createFormEditor', 'createFormEditorWithPluginPaths',
    'createObjectInspector', 'createPropertyEditor',
    'createSignalSlotEditor', 'createTaskMenu', 'createWidgetBox',
    'initializeResources', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDesignerComponents'

  #  Qt's '~QDesignerComponents()'. Naming it makes this a value class:
  #  Python owns every C++ QDesignerComponents behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QDesignerComponentsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _cuteComponentsCore(
      name: str,
      core: Any,
      *parentAndNeeds: Any,
  ) -> None:
    """
    Refuses, before C++, what the functions of QDesignerComponents
    written by hand on 2026-12-07 cannot hand Qt's copied code: a 'core'
    that is no QDesignerFormEditorInterface, None included, since Qt's
    code reads it without asking; a 'parent', the first of
    'parentAndNeeds' where the function takes one, that is no QWidget
    and not None; and a core lacking one of what the rest of
    'parentAndNeeds' names, as 'settingsManager', which Qt's code reads
    from the core without asking.

    Raises
    ------

    TypeException
      'core' or 'parent' is of a class Qt does not take there.

    RuntimeError
      The core gives None for one of the names.
    """
    from worktoy.waitaminute import TypeException
    from . import QDesignerFormEditorInterface
    if not isinstance(core, QDesignerFormEditorInterface):
      raise TypeException('core', core, QDesignerFormEditorInterface)
    if not parentAndNeeds:
      return
    parent, needs = parentAndNeeds[0], parentAndNeeds[1:]
    from ..QtWidgets import QWidget
    if not isinstance(parent, (QWidget, type(None))):
      raise TypeException('parent', parent, QWidget, type(None))
    for need in needs:
      if getattr(core, need)() is not None:
        continue
      infoSpec = """'QDesignerComponents.%s' needs a core whose '%s()'
      gives an object: Qt's code reads it without asking, and a core
      made by 'QDesignerFormEditorInterface()' has none until it is
      set."""
      raise RuntimeError(' '.join((infoSpec % (name, need)).split()))

  def __copy__(self) -> QDesignerComponents:
    """
    Gives a new QDesignerComponents made by Qt's copy constructor: a C++
    QDesignerComponents of its own, which Python owns, holding what this one
    holds.
    """
    return QDesignerComponents(self)

  def __deepcopy__(self, memo: dict) -> QDesignerComponents:
    """As '__copy__': C++ copies a QDesignerComponents whole."""
    return QDesignerComponents(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QDesignerComponents::QDesignerComponents()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignercomponents.html#QDesignerComponents
    """
    #  QDesignerComponents::QDesignerComponents()
    self._noteCreation(QDesignerComponents, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN19QDesignerComponentsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QDesignerComponents) -> None:
    """
    Notes what was given, for Qt's
    'QDesignerComponents::QDesignerComponents(const QDesignerComponents
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignercomponents.html#QDesignerComponents

    Parameters
    ----------

    other : QDesignerComponents
      Passed on as a value: Qt reads the C++ QDesignerComponents, which stays
      Python's own.
    """
    #  QDesignerComponents::QDesignerComponents(const QDesignerComponents
    #      &other)
    self._noteCreation(QDesignerComponents, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN19QDesignerComponentsC1ERKS_',
        self._valueOf(other),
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

  @staticmethod
  def createActionEditor(
      core: QDesignerFormEditorInterface,
      parent: Optional[QWidget],
  ) -> QDesignerActionEditorInterface:
    """
    Calls Qt's 'QDesignerActionEditorInterface
    *QDesignerComponents::createActionEditor(QDesignerFormEditorInterface
    *core, QWidget *parent)', whose code is copied into its ritual: Qt's
    library of QDesignerComponents is not joined to the target file of
    QtDesigner, and the code only makes Qt's ActionEditor of QtDesigner's
    own library. Written by hand on 2026-12-07.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignercomponents.html#createActionEditor

    Parameters
    ----------

    core : QDesignerFormEditorInterface
      Passed on as the address of its C++ object. The editor reads its
      settings manager as it is made and as it goes, and keeps the core.

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QDesignerActionEditorInterface
      The cute object standing for the new editor, a
      'qdesigner_internal.ActionEditor', the cute class of what Qt's
      code makes: its functions are Qt's ActionEditor's, where those of
      QDesignerActionEditorInterface are abstract methods. Made with no
      parent, it is Python's, and removed by Qt's 'deleteLater' when the
      program lets go of it; with one, its parent removes it.

    Raises
    ------

    TypeException
      'core' is no QDesignerFormEditorInterface, or 'parent' is no QWidget
      and not None.

    RuntimeError
      The core has no settings manager, which Qt's code would read
      without asking.
    """
    #  QDesignerActionEditorInterface
    #      *QDesignerComponents::createActionEditor(
    #      QDesignerFormEditorInterface *core, QWidget *parent)
    QDesignerComponents._cuteComponentsCore(
        'createActionEditor', core, parent, 'settingsManager')
    address = Rituals.callFrom(
        'QtDesigner', 'ritual_cute_components_create_action_editor',
        CuteMixin._addressOf(core), CuteMixin._addressOf(parent),
    )
    #  Qt's code makes a 'qdesigner_internal::ActionEditor', and the cute
    #  class of that name is asked for it: '_findRealClass' does not find
    #  a class of a namespace by the name its meta object gives.
    from . import qdesigner_internal
    return qdesigner_internal.ActionEditor._cuteTaken(address)

  @staticmethod
  def createFormEditor(*__, **_) -> Never:
    """
    Qt's 'QDesignerFormEditorInterface
    *QDesignerComponents::createFormEditor(QObject *parent)': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QDesignerComponents.createFormEditor' has no cute function yet. "
        "Qt's 'QDesignerFormEditorInterface "
        "*QDesignerComponents::createFormEditor(QObject *parent)': cannot "
        "be called and cannot be called through the meta-object and cannot "
        "be copied: no header file has its code, Qt's source does not mark "
        "it or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def createFormEditorWithPluginPaths(*__, **_) -> Never:
    """
    Qt's 'QDesignerFormEditorInterface
    *QDesignerComponents::createFormEditorWithPluginPaths(const QStringList
    &pluginPaths, QObject *parent)': cannot be called and cannot be called
    through the meta-object and cannot be copied: no header file has its
    code, Qt's source does not mark it or its class for use from outside Qt
    or writes it 'inline' or nowhere, and it is no signal, slot or invokable
    function giving back nothing, of a class built on QObject, and Qt's
    source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QDesignerComponents.createFormEditorWithPluginPaths' has no cute "
        "function yet. Qt's 'QDesignerFormEditorInterface "
        "*QDesignerComponents::createFormEditorWithPluginPaths(const "
        "QStringList &pluginPaths, QObject *parent)': cannot be called and "
        "cannot be called through the meta-object and cannot be copied: no "
        "header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def createObjectInspector(*__, **_) -> Never:
    """
    Qt's 'QDesignerObjectInspectorInterface
    *QDesignerComponents::createObjectInspector(QDesignerFormEditorInterface
    *core, QWidget *parent)': cannot be called and cannot be called through
    the meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QDesignerComponents.createObjectInspector' has no cute function "
        "yet. Qt's 'QDesignerObjectInspectorInterface "
        "*QDesignerComponents::createObjectInspector(QDesignerFormEditorInte"
        "rface *core, QWidget *parent)': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def createPropertyEditor(*__, **_) -> Never:
    """
    Qt's 'QDesignerPropertyEditorInterface
    *QDesignerComponents::createPropertyEditor(QDesignerFormEditorInterface
    *core, QWidget *parent)': cannot be called and cannot be called through
    the meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QDesignerComponents.createPropertyEditor' has no cute function "
        "yet. Qt's 'QDesignerPropertyEditorInterface "
        "*QDesignerComponents::createPropertyEditor(QDesignerFormEditorInter"
        "face *core, QWidget *parent)': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def createResourceEditor(
      core: QDesignerFormEditorInterface,
      parent: Optional[QWidget],
  ) -> QWidget:
    """
    Calls Qt's 'QWidget
    *QDesignerComponents::createResourceEditor(QDesignerFormEditorInterface
    *core, QWidget *parent)', whose code is copied into its ritual: Qt's
    library of QDesignerComponents is not joined to the target file of
    QtDesigner, and the code only asks the core's language extension for
    a resource browser and else makes Qt's QtResourceView of QtDesigner's
    own library. Written by hand on 2026-12-07.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignercomponents.html#createResourceEditor

    Parameters
    ----------

    core : QDesignerFormEditorInterface
      Passed on as the address of its C++ object. Qt asks its extension
      manager for a language extension and its settings manager for the
      settings of the view, and keeps the core.

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QWidget
      The cute object standing for the new widget, of the cute class of
      what it is: a QtResourceView, or what the language extension made.
      Made with no parent, it is Python's, and removed by Qt's
      'deleteLater' when the program lets go of it; with one, its parent
      removes it.

    Raises
    ------

    TypeException
      'core' is no QDesignerFormEditorInterface, or 'parent' is no QWidget
      and not None.

    RuntimeError
      The core has no extension manager or no settings manager, which
      Qt's code would read without asking.
    """
    #  QWidget *QDesignerComponents::createResourceEditor(
    #      QDesignerFormEditorInterface *core, QWidget *parent)
    QDesignerComponents._cuteComponentsCore(
        'createResourceEditor', core, parent, 'extensionManager',
        'settingsManager')
    address = Rituals.callFrom(
        'QtDesigner', 'ritual_cute_components_create_resource_editor',
        CuteMixin._addressOf(core), CuteMixin._addressOf(parent),
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteTaken(address)

  @staticmethod
  def createSignalSlotEditor(*__, **_) -> Never:
    """
    Qt's 'QWidget
    *QDesignerComponents::createSignalSlotEditor(QDesignerFormEditorInterface
    *core, QWidget *parent)': cannot be called and cannot be called through
    the meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QDesignerComponents.createSignalSlotEditor' has no cute function "
        "yet. Qt's 'QWidget "
        "*QDesignerComponents::createSignalSlotEditor(QDesignerFormEditorInt"
        "erface *core, QWidget *parent)': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def createTaskMenu(*__, **_) -> Never:
    """
    Qt's 'QObject
    *QDesignerComponents::createTaskMenu(QDesignerFormEditorInterface *core,
    QObject *parent)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QDesignerComponents.createTaskMenu' has no cute function yet. "
        "Qt's 'QObject "
        "*QDesignerComponents::createTaskMenu(QDesignerFormEditorInterface "
        "*core, QObject *parent)': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def createWidgetBox(*__, **_) -> Never:
    """
    Qt's 'QDesignerWidgetBoxInterface
    *QDesignerComponents::createWidgetBox(QDesignerFormEditorInterface *core,
    QWidget *parent)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QDesignerComponents.createWidgetBox' has no cute function yet. "
        "Qt's 'QDesignerWidgetBoxInterface "
        "*QDesignerComponents::createWidgetBox(QDesignerFormEditorInterface "
        "*core, QWidget *parent)': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def defaultPluginPaths() -> QStringList:
    """
    Calls Qt's 'QStringList QDesignerComponents::defaultPluginPaths()',
    whose code is copied into its ritual: Qt's library of
    QDesignerComponents is not joined to the target file of QtDesigner,
    and the code only asks Qt's 'QDesignerPluginManager::
    defaultPluginPaths()' of QtDesigner's own library. Written by hand on
    2026-12-07.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignercomponents.html#defaultPluginPaths

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QDesignerComponents::defaultPluginPaths()
    address = Rituals.callFrom(
        'QtDesigner', 'ritual_cute_components_default_plugin_paths',
    )
    from ..QtCore import QStringList
    return QStringList._cuteOwning(address)

  @staticmethod
  def initializePlugins(core: QDesignerFormEditorInterface) -> None:
    """
    Calls Qt's 'void
    QDesignerComponents::initializePlugins(QDesignerFormEditorInterface
    *core)', whose code is copied into its ritual: Qt's library of
    QDesignerComponents is not joined to the target file of QtDesigner,
    and the code only calls Qt's 'QDesignerIntegration::
    initializePlugins' of QtDesigner's own library. Written by hand on
    2026-12-07.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignercomponents.html#initializePlugins

    Parameters
    ----------

    core : QDesignerFormEditorInterface
      Passed on as the address of its C++ object. Qt loads the plugins
      into its widget database and its widget factory, where they are
      Qt's own ('qdesigner_internal.WidgetDataBase' and
      'qdesigner_internal.WidgetFactory'); a core with neither is left
      as it is.

    Raises
    ------

    TypeException
      'core' is no QDesignerFormEditorInterface. Qt reads it without
      asking, so None is refused too.

    RuntimeError
      Qt's code would read something missing without asking, as the
      ritual 'ritual_cute_components_plugins_lack' finds: the widget
      database of Qt's own class, or the widget factory of Qt's own
      class, has no core or a core with no plugin manager; or the
      database's core has no extension manager, or no widget factory
      of Qt's own class, which Qt takes it to have; or that factory,
      making the widgets of plugins, has a core with no widget
      database, no introspection or no extension manager.
    """
    #  void QDesignerComponents::initializePlugins(
    #      QDesignerFormEditorInterface *core)
    QDesignerComponents._cuteComponentsCore('initializePlugins', core)
    lack = Rituals.callFrom(
        'QtDesigner', 'ritual_cute_components_plugins_lack',
        CuteMixin._addressOf(core),
    )
    if lack:
      lacking = {
          1: "widget database, Qt's WidgetDataBase, has no core or a "
             "core with no plugin manager",
          2: "widget database, Qt's WidgetDataBase, has a core whose "
             "widget factory is no WidgetFactory of Qt's own",
          3: "widget database, Qt's WidgetDataBase, has a core with no "
             "extension manager",
          4: "widget factory, Qt's WidgetFactory, has no core or a core "
             "with no plugin manager",
          5: "widget factory, Qt's WidgetFactory, makes the widgets of "
             "plugins for the widget database, and has a core with no "
             "widget database, no introspection or no extension manager",
      }
      infoSpec = """'QDesignerComponents.initializePlugins' cannot load
      the plugins into this core: its %s, which Qt's code reads without
      asking."""
      raise RuntimeError(' '.join((infoSpec % lacking[lack]).split()))
    Rituals.callFrom(
        'QtDesigner', 'ritual_cute_components_initialize_plugins',
        CuteMixin._addressOf(core),
    )

  @staticmethod
  def initializeResources(*__, **_) -> Never:
    """
    Qt's 'void QDesignerComponents::initializeResources()': cannot be called
    and cannot be called through the meta-object and cannot be copied: no
    header file has its code, Qt's source does not mark it or its class for
    use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QDesignerComponents.initializeResources' has no cute function "
        "yet. Qt's 'void QDesignerComponents::initializeResources()': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")
