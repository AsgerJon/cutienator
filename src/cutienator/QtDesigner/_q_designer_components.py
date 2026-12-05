"""
QDesignerComponents binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/qdesigner_components.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QDesignerComponents(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDesignerComponents: a plain Python object standing
  in front of one C++ QDesignerComponents.

  C++ hands a QDesignerComponents around as a copy, so every C++
  QDesignerComponents behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QDesignerComponents yet. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDesignerComponents::~QDesignerComponents()': the destructor:
    Python removes its C++ QDesignerComponents by it, and has no other use
    for it.

  What has no ritual
  ------------------

  12 of the 15 functions Qt declares: 12 cannot be called and cannot be
  called through the meta-object and cannot be copied.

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
  - Each name of Qt's QDesignerComponents that has no cute function yet,
    'createActionEditor', 'createFormEditor',
    'createFormEditorWithPluginPaths', 'createObjectInspector',
    'createPropertyEditor', 'createResourceEditor', 'createSignalSlotEditor',
    'createTaskMenu', 'createWidgetBox', 'defaultPluginPaths',
    'initializePlugins', 'initializeResources', holds a function that raises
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
  def createActionEditor(*__, **_) -> Never:
    """
    Qt's 'QDesignerActionEditorInterface
    *QDesignerComponents::createActionEditor(QDesignerFormEditorInterface
    *core, QWidget *parent)': cannot be called and cannot be called through
    the meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QDesignerComponents.createActionEditor' has no cute function yet. "
        "Qt's 'QDesignerActionEditorInterface "
        "*QDesignerComponents::createActionEditor(QDesignerFormEditorInterfa"
        "ce *core, QWidget *parent)': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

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
  def createResourceEditor(*__, **_) -> Never:
    """
    Qt's 'QWidget
    *QDesignerComponents::createResourceEditor(QDesignerFormEditorInterface
    *core, QWidget *parent)': cannot be called and cannot be called through
    the meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QDesignerComponents.createResourceEditor' has no cute function "
        "yet. Qt's 'QWidget "
        "*QDesignerComponents::createResourceEditor(QDesignerFormEditorInter"
        "face *core, QWidget *parent)': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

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
  def defaultPluginPaths(*__, **_) -> Never:
    """
    Qt's 'QStringList QDesignerComponents::defaultPluginPaths()': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QDesignerComponents.defaultPluginPaths' has no cute function yet. "
        "Qt's 'QStringList QDesignerComponents::defaultPluginPaths()': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def initializePlugins(*__, **_) -> Never:
    """
    Qt's 'void
    QDesignerComponents::initializePlugins(QDesignerFormEditorInterface
    *core)': cannot be called and cannot be called through the meta-object
    and cannot be copied: no header file has its code, Qt's source does not
    mark it or its class for use from outside Qt or writes it 'inline' or
    nowhere, and it is no signal, slot or invokable function giving back
    nothing, of a class built on QObject, and Qt's source has no code for it
    that could be told from the rest.
    """
    raise NotImplementedError(
        "'QDesignerComponents.initializePlugins' has no cute function yet. "
        "Qt's 'void "
        "QDesignerComponents::initializePlugins(QDesignerFormEditorInterface"
        " *core)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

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
