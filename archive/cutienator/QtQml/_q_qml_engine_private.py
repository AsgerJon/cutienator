"""
QQmlEnginePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlengine_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlEnginePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList
from . import QJSEnginePrivate, QQmlJS, QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaType, QObject, QUrl
  from . import QQmlContext, QQmlEngine, QQmlError, QQmlGadgetPtrWrapper
  from . import QQmlImageProviderBase
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaType = WAIT['QMetaType']
  QObject = WAIT['QObject']
  QQmlContext = WAIT['QQmlContext']
  QQmlEngine = WAIT['QQmlEngine']
  QQmlError = WAIT['QQmlError']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlEnginePrivate(QJSEnginePrivate):
  """
  The cute side of Qt's QQmlEnginePrivate: a plain Python object standing in
  front of one C++ QQmlEnginePrivate.

  It is built on the cute 'QJSEnginePrivate', as Qt's QQmlEnginePrivate is
  built on Qt's QJSEnginePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlEnginePrivate that has a ritual and that Python
  can call so far, 18 names in all: 'q_func', 'init',
  '_qt_property_translationLanguage_offset', 'imageProvider',
  'referenceScarceResources', 'dereferenceScarceResources',
  'offlineStorageDatabaseDirectory', 'sendQuit', 'sendExit', 'warning',
  'get', 'qmlErrorFromDiagnostics', 'designerMode', 'activateDesignerMode',
  'valueTypeInstance', 'executeRuntimeFunction', 'compilationUnitFromUrl',
  'cleanupScarceResources'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQmlEnginePrivate that Python can read
  are attributes, 15 in all: 'propertyCapture', 'rootContext', 'profiler',
  'outputWarningsToMsgLog', 'erroredBindings', 'inProgressCreations',
  'workerScriptEngine', 'baseUrl', 'activeObjectCreator',
  'scarceResourcesRefCount', 'offlineStoragePath', 'incubatorCount',
  'incubationController', 'singletonInstances', 'cachedValueTypeInstances';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQmlEngine *QQmlEnginePrivate::q_func() const': takes in
    Python what 'QQmlEngine *QQmlEnginePrivate::q_func()' takes.
  - Qt's 'QQmlEnginePrivate::~QQmlEnginePrivate()': the destructor: Python
    never removes a C++ QQmlEnginePrivate.
  - Qt's 'void QQmlEnginePrivate::incubate(QQmlIncubator &a0, const
    QQmlRefPointer<QQmlContextData> &a1)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
  - Qt's 'const QQmlEnginePrivate *QQmlEnginePrivate::get(const QQmlEngine
    *e)': takes in Python what 'QQmlEnginePrivate
    *QQmlEnginePrivate::get(QQmlEngine *e)' takes.
  - Qt's 'QQmlEnginePrivate *QQmlEnginePrivate::get(const
    QQmlRefPointer<QQmlContextData> &c)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
  - Qt's 'QQmlRefPointer<QQmlContextData>
    QQmlEnginePrivate::createBareContext(const
    QQmlRefPointer<QV4::ExecutableCompilationUnit> &unit, const
    QQmlRefPointer<QQmlContextData> &parentContext, int subComponentIndex)':
    names 'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no cute
    class yet.
  - Qt's 'QQmlRefPointer<QQmlContextData>
    QQmlEnginePrivate::createComponentRootContext(const
    QQmlRefPointer<QV4::ExecutableCompilationUnit> &unit, const
    QQmlRefPointer<QQmlContextData> &parentContex, int subComponentIndex)':
    names 'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no cute
    class yet.
  - Qt's 'void QQmlEnginePrivate::setInternalContext(QObject *This, const
    QQmlRefPointer<QQmlContextData> &context, QQmlContextData::QmlObjectKind
    kind)': names 'QQmlRefPointer<QQmlContextData>', which has no cute class
    yet.

  What has no ritual
  ------------------

  2 of the 38 functions Qt declares: 1 a template; 1 cannot be called and
  cannot be called through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QQmlEnginePrivate is created at the first use, not by
    'QQmlEnginePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlEnginePrivate.
  - Each name of Qt's QQmlEnginePrivate that has no cute function yet,
    'createBareContext', 'createComponentRootContext', 'incubate',
    'setInternalContext', 'singletonInstance', holds a function that raises
    'NotImplementedError', and its docstring says why.
  - Qt's QQmlEnginePrivate has static functions beside functions of the
    object at 'warning'. Through an object, as in C++, a call only a static
    function takes is handed to it, through the class.
  """

  #  The classes Qt writes inside QQmlEnginePrivate, each a class in here as
  #  in C++.

  class Incubator(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlEnginePrivate::Incubator: a plain Python object
    standing in front of one C++ QQmlEnginePrivate::Incubator.

    C++ hands a QQmlEnginePrivate::Incubator around as a copy, so every C++
    QQmlEnginePrivate::Incubator behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQmlEnginePrivate::Incubator yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlEnginePrivate::Incubator that Python can read are attributes, 1 in
    all: 'next'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlEnginePrivate::Incubator::~Incubator()': the destructor:
      Python removes its C++ QQmlEnginePrivate::Incubator by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QQmlEnginePrivate::Incubator is created at the first use, not
      by 'QQmlEnginePrivate::Incubator(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlEnginePrivate::Incubator back gives a copy the
      ritual made for Python, in a new cute QQmlEnginePrivate::Incubator.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlEnginePrivate::Incubator'

    #  Qt's '~QQmlEnginePrivate::Incubator()'. Naming it makes this a value
    #  class: Python owns every C++ QQmlEnginePrivate::Incubator behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QQmlEnginePrivate9IncubatorD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlEnginePrivate::Incubator, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    next = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @next.GET
    def _getNext(self) -> QIntrusiveListNode:
      """
      Reads Qt's data member 'QIntrusiveListNode
      QQmlEnginePrivate::Incubator::next' in place: what it gives stands for
      the member itself, and a change made through it changes this
      QQmlEnginePrivate::Incubator. It keeps this object alive while it is
      held.
      """
      #  reads the data member QIntrusiveListNode
      #      QQmlEnginePrivate::Incubator::next
      address = self.uglySide.call(
          'ritual_get_17QQmlEnginePrivate9Incubator4next',
      )
      from . import QIntrusiveListNode
      return QIntrusiveListNode._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @next.SET
    def _setNext(self, value: QIntrusiveListNode) -> None:
      """
      Writes Qt's data member 'QIntrusiveListNode
      QQmlEnginePrivate::Incubator::next'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from . import QIntrusiveListNode
      if not isinstance(value, QIntrusiveListNode):
        raise TypeException('next', value, QIntrusiveListNode)
      #  writes the data member QIntrusiveListNode
      #      QQmlEnginePrivate::Incubator::next
      self.uglySide.call(
          'ritual_set_17QQmlEnginePrivate9Incubator4next',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Incubator:
      """
      Gives a new QQmlEnginePrivate::Incubator made by Qt's copy constructor:
      a C++ QQmlEnginePrivate::Incubator of its own, which Python owns,
      holding what this one holds.
      """
      return QQmlEnginePrivate.Incubator(self)

    def __deepcopy__(self, memo: dict) -> Incubator:
      """As '__copy__': C++ copies a QQmlEnginePrivate::Incubator whole."""
      return QQmlEnginePrivate.Incubator(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlEnginePrivate::Incubator::Incubator()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlengineprivate-incubator.html#Incubator
      """
      #  QQmlEnginePrivate::Incubator::Incubator()
      self._noteCreation(
          QQmlEnginePrivate.Incubator, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN17QQmlEnginePrivate9IncubatorC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlEnginePrivate.Incubator) -> None:
      """
      Notes what was given, for Qt's
      'QQmlEnginePrivate::Incubator::Incubator(const
      QQmlEnginePrivate::Incubator &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlengineprivate-incubator.html#Incubator

      Parameters
      ----------

      other : QQmlEnginePrivate.Incubator
        Passed on as a value: Qt reads the C++ QQmlEnginePrivate::Incubator,
        which stays Python's own.
      """
      #  QQmlEnginePrivate::Incubator::Incubator(const
      #      QQmlEnginePrivate::Incubator &other)
      self._noteCreation(
          QQmlEnginePrivate.Incubator, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN17QQmlEnginePrivate9IncubatorC1ERKS0_',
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

  class SingletonInstances(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlEnginePrivate::SingletonInstances: a plain
    Python object standing in front of one C++
    QQmlEnginePrivate::SingletonInstances.

    C++ hands a QQmlEnginePrivate::SingletonInstances around as a copy, so
    every C++ QQmlEnginePrivate::SingletonInstances behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QQmlEnginePrivate::SingletonInstances that has a
    ritual and that Python can call so far, 1 name in all: 'clear'. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'void
      QQmlEnginePrivate::SingletonInstances::convertAndInsert(QV4::
      ExecutionEngine *engine, const
      QQmlType::SingletonInstanceInfo::ConstPtr &type, QJSValue *value)':
      names 'QQmlType::SingletonInstanceInfo::ConstPtr', which has no cute
      class yet.
    - Qt's 'QQmlEnginePrivate::SingletonInstances::~SingletonInstances()':
      the destructor: Python removes its C++
      QQmlEnginePrivate::SingletonInstances by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QQmlEnginePrivate::SingletonInstances is created at the first
      use, not by 'QQmlEnginePrivate::SingletonInstances(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlEnginePrivate::SingletonInstances back gives a
      copy the ritual made for Python, in a new cute
      QQmlEnginePrivate::SingletonInstances.
    - Each name of Qt's QQmlEnginePrivate::SingletonInstances that has no
      cute function yet, 'convertAndInsert', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlEnginePrivate::SingletonInstances'

    #  Qt's '~QQmlEnginePrivate::SingletonInstances()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QQmlEnginePrivate::SingletonInstances behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN17QQmlEnginePrivate18SingletonInstancesD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SingletonInstances:
      """
      Gives a new QQmlEnginePrivate::SingletonInstances made by Qt's copy
      constructor: a C++ QQmlEnginePrivate::SingletonInstances of its own,
      which Python owns, holding what this one holds.
      """
      return QQmlEnginePrivate.SingletonInstances(self)

    def __deepcopy__(self, memo: dict) -> SingletonInstances:
      """As '__copy__': C++ copies a QQmlEnginePrivate::SingletonInstances whole."""
      return QQmlEnginePrivate.SingletonInstances(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlEnginePrivate::SingletonInstances::SingletonInstances()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlengineprivate-singletoninstances.html
      """
      #  QQmlEnginePrivate::SingletonInstances::SingletonInstances()
      self._noteCreation(
          QQmlEnginePrivate.SingletonInstances, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN17QQmlEnginePrivate18SingletonInstancesC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlEnginePrivate.SingletonInstances) -> None:
      """
      Notes what was given, for Qt's
      'QQmlEnginePrivate::SingletonInstances::SingletonInstances(const
      QQmlEnginePrivate::SingletonInstances &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlengineprivate-singletoninstances.html

      Parameters
      ----------

      other : QQmlEnginePrivate.SingletonInstances
        Passed on as a value: Qt reads the C++
        QQmlEnginePrivate::SingletonInstances, which stays Python's own.
      """
      #  QQmlEnginePrivate::SingletonInstances::SingletonInstances(const
      #      QQmlEnginePrivate::SingletonInstances &other)
      self._noteCreation(
          QQmlEnginePrivate.SingletonInstances, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN17QQmlEnginePrivate18SingletonInstancesC1ERKS0_',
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

    def clear(self) -> None:
      """
      Calls Qt's 'void QQmlEnginePrivate::SingletonInstances::clear()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlengineprivate-singletoninstances.html#clear
      """
      #  void QQmlEnginePrivate::SingletonInstances::clear()
      self.uglySide.call(
          'ritual_ZN17QQmlEnginePrivate18SingletonInstances5clearEv',
      )

    @staticmethod
    def convertAndInsert(*__, **_) -> Never:
      """
      Qt's 'void
      QQmlEnginePrivate::SingletonInstances::convertAndInsert(QV4::
      ExecutionEngine *engine, const
      QQmlType::SingletonInstanceInfo::ConstPtr &type, QJSValue *value)':
      names 'QQmlType::SingletonInstanceInfo::ConstPtr', which has no cute
      class yet.
      """
      raise NotImplementedError(
          "'QQmlEnginePrivate.SingletonInstances.convertAndInsert' has no "
          "cute function yet. Qt's 'void "
          "QQmlEnginePrivate::SingletonInstances::convertAndInsert(QV4::Exec"
          "utionEngine *engine, const "
          "QQmlType::SingletonInstanceInfo::ConstPtr &type, QJSValue "
          "*value)': names 'QQmlType::SingletonInstanceInfo::ConstPtr', "
          "which has no cute class yet.")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _qt_property_translationLanguage_offset() -> int:
    """
    Calls Qt's 'size_t
    QQmlEnginePrivate::_qt_property_translationLanguage_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlengineprivate.html
    """
    #  size_t QQmlEnginePrivate::_qt_property_translationLanguage_offset()
    return Rituals.callFrom(
        'QtQml',
        'ritual_ZN17QQmlEnginePrivate39_qt_property_translationLanguage_off'
        'setEv',
    )

  @staticmethod
  @overload(QQmlEngine)
  @overload(NoneType)
  def get(e: Optional[QQmlEngine]) -> Optional[QQmlEnginePrivate]:
    """
    Calls Qt's 'QQmlEnginePrivate *QQmlEnginePrivate::get(QQmlEngine *e)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlengineprivate.html#get

    Parameters
    ----------

    e : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQmlEnginePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlEnginePrivate *QQmlEnginePrivate::get(QQmlEngine *e)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN17QQmlEnginePrivate3getEP10QQmlEngine',
        CuteMixin._addressOf(e),
    )
    return QQmlEnginePrivate._cuteAt(address)

  @staticmethod
  @overload(THIS)
  def get(p: Optional[QQmlEnginePrivate]) -> Optional[QQmlEngine]:
    """
    Calls Qt's 'QQmlEngine *QQmlEnginePrivate::get(QQmlEnginePrivate *p)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlengineprivate.html#get

    Parameters
    ----------

    p : Optional[QQmlEnginePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQmlEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlEngine *QQmlEnginePrivate::get(QQmlEnginePrivate *p)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN17QQmlEnginePrivate3getEPS_',
        CuteMixin._addressOf(p),
    )
    from . import QQmlEngine
    return QQmlEngine._cuteAt(address)

  @staticmethod
  @overload(WAIT['QV4.ExecutionEngine'])
  def get(e: Optional[QV4.ExecutionEngine]) -> Optional[QQmlEnginePrivate]:
    """
    Calls Qt's 'QQmlEnginePrivate
    *QQmlEnginePrivate::get(QV4::ExecutionEngine *e)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlengineprivate.html#get

    Parameters
    ----------

    e : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQmlEnginePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlEnginePrivate *QQmlEnginePrivate::get(QV4::ExecutionEngine *e)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN17QQmlEnginePrivate3getEPN3QV415ExecutionEngineE',
        CuteMixin._addressOf(e),
    )
    return QQmlEnginePrivate._cuteAt(address)

  @staticmethod
  @overload(QQmlContext)
  def get(c: Optional[QQmlContext]) -> Optional[QQmlEnginePrivate]:
    """
    Calls Qt's 'QQmlEnginePrivate *QQmlEnginePrivate::get(QQmlContext *c)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlengineprivate.html#get

    Parameters
    ----------

    c : Optional[QQmlContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQmlEnginePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlEnginePrivate *QQmlEnginePrivate::get(QQmlContext *c)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN17QQmlEnginePrivate3getEP11QQmlContext',
        CuteMixin._addressOf(c),
    )
    return QQmlEnginePrivate._cuteAt(address)

  @staticmethod
  @overload(str, QList[WAIT['QQmlJS.DiagnosticMessage']])
  def qmlErrorFromDiagnostics(
      fileName: str,
      diagnosticMessages: QList[QQmlJS.DiagnosticMessage],
  ) -> QList[QQmlError]:
    """
    Calls Qt's 'QList<QQmlError>
    QQmlEnginePrivate::qmlErrorFromDiagnostics(const QString &fileName, const
    QList<QQmlJS::DiagnosticMessage> &diagnosticMessages)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlengineprivate.html#qmlErrorFromDiagnostics

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    diagnosticMessages : QList[QQmlJS.DiagnosticMessage]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QList[QQmlError]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlError> QQmlEnginePrivate::qmlErrorFromDiagnostics(const
    #      QString &fileName, const QList<QQmlJS::DiagnosticMessage>
    #      &diagnosticMessages)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN17QQmlEnginePrivate23qmlErrorFromDiagnosticsERK7QStringRK'
        '5QListIN6QQmlJS17DiagnosticMessageEE',
        fileName, CuteMixin._valueOf(diagnosticMessages),
    )
    from . import QQmlError
    return QList[QQmlError]._cuteOwning(address)

  @staticmethod
  def designerMode() -> bool:
    """
    Calls Qt's 'bool QQmlEnginePrivate::designerMode()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlengineprivate.html#designerMode
    """
    #  bool QQmlEnginePrivate::designerMode()
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN17QQmlEnginePrivate12designerModeEv',
    )

  @staticmethod
  def activateDesignerMode() -> None:
    """
    Calls Qt's 'void QQmlEnginePrivate::activateDesignerMode()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlengineprivate.html#activateDesignerMode
    """
    #  void QQmlEnginePrivate::activateDesignerMode()
    Rituals.callFrom(
        'QtQml', 'ritual_ZN17QQmlEnginePrivate20activateDesignerModeEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlEnginePrivate'

  #  A C++ QQmlEnginePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlEnginePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlEnginePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  propertyCapture = Field()
  rootContext = Field()
  profiler = Field()
  outputWarningsToMsgLog = Field()
  erroredBindings = Field()
  inProgressCreations = Field()
  workerScriptEngine = Field()
  baseUrl = Field()
  activeObjectCreator = Field()
  scarceResourcesRefCount = Field()
  offlineStoragePath = Field()
  incubatorCount = Field()
  incubationController = Field()
  singletonInstances = Field()
  cachedValueTypeInstances = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @propertyCapture.GET
  def _getPropertyCapture(self) -> Optional[QQmlPropertyCapture]:
    """
    Reads Qt's data member 'QQmlPropertyCapture *
    QQmlEnginePrivate::propertyCapture'.
    """
    #  reads the data member QQmlPropertyCapture *
    #      QQmlEnginePrivate::propertyCapture
    address = self.uglySide.call(
        'ritual_get_17QQmlEnginePrivate15propertyCapture',
    )
    from . import QQmlPropertyCapture
    return QQmlPropertyCapture._cuteAt(address)

  @rootContext.GET
  def _getRootContext(self) -> Optional[QQmlContext]:
    """
    Reads Qt's data member 'QQmlContext * QQmlEnginePrivate::rootContext'.
    """
    #  reads the data member QQmlContext * QQmlEnginePrivate::rootContext
    address = self.uglySide.call(
        'ritual_get_17QQmlEnginePrivate11rootContext',
    )
    from . import QQmlContext
    return QQmlContext._cuteAt(address)

  @profiler.GET
  def _getProfiler(self) -> Optional[QQmlProfiler]:
    """
    Reads Qt's data member 'QQmlProfiler * QQmlEnginePrivate::profiler'.
    """
    #  reads the data member QQmlProfiler * QQmlEnginePrivate::profiler
    address = self.uglySide.call('ritual_get_17QQmlEnginePrivate8profiler')
    from . import QQmlProfiler
    return QQmlProfiler._cuteAt(address)

  @outputWarningsToMsgLog.GET
  def _getOutputWarningsToMsgLog(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlEnginePrivate::outputWarningsToMsgLog'.
    """
    #  reads the data member bool QQmlEnginePrivate::outputWarningsToMsgLog
    return self.uglySide.call(
        'ritual_get_17QQmlEnginePrivate22outputWarningsToMsgLog',
    )

  @erroredBindings.GET
  def _getErroredBindings(self) -> Optional[QQmlDelayedError]:
    """
    Reads Qt's data member 'QQmlDelayedError *
    QQmlEnginePrivate::erroredBindings'.
    """
    #  reads the data member QQmlDelayedError *
    #      QQmlEnginePrivate::erroredBindings
    address = self.uglySide.call(
        'ritual_get_17QQmlEnginePrivate15erroredBindings',
    )
    from . import QQmlDelayedError
    return QQmlDelayedError._cuteAt(address)

  @inProgressCreations.GET
  def _getInProgressCreations(self) -> int:
    """
    Reads Qt's data member 'int QQmlEnginePrivate::inProgressCreations'.
    """
    #  reads the data member int QQmlEnginePrivate::inProgressCreations
    return self.uglySide.call(
        'ritual_get_17QQmlEnginePrivate19inProgressCreations',
    )

  @workerScriptEngine.GET
  def _getWorkerScriptEngine(self) -> Optional[QThread]:
    """
    Reads Qt's data member 'QThread * QQmlEnginePrivate::workerScriptEngine'.
    """
    #  reads the data member QThread * QQmlEnginePrivate::workerScriptEngine
    address = self.uglySide.call(
        'ritual_get_17QQmlEnginePrivate18workerScriptEngine',
    )
    from ..QtCore import QThread
    return QThread._cuteAt(address)

  @baseUrl.GET
  def _getBaseUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQmlEnginePrivate::baseUrl' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQmlEnginePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QUrl QQmlEnginePrivate::baseUrl
    address = self.uglySide.call('ritual_get_17QQmlEnginePrivate7baseUrl')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @activeObjectCreator.GET
  def _getActiveObjectCreator(self) -> Optional[QQmlObjectCreator]:
    """
    Reads Qt's data member 'QQmlObjectCreator *
    QQmlEnginePrivate::activeObjectCreator'.
    """
    #  reads the data member QQmlObjectCreator *
    #      QQmlEnginePrivate::activeObjectCreator
    address = self.uglySide.call(
        'ritual_get_17QQmlEnginePrivate19activeObjectCreator',
    )
    from . import QQmlObjectCreator
    return QQmlObjectCreator._cuteAt(address)

  @scarceResourcesRefCount.GET
  def _getScarceResourcesRefCount(self) -> int:
    """
    Reads Qt's data member 'int QQmlEnginePrivate::scarceResourcesRefCount'.
    """
    #  reads the data member int QQmlEnginePrivate::scarceResourcesRefCount
    return self.uglySide.call(
        'ritual_get_17QQmlEnginePrivate23scarceResourcesRefCount',
    )

  @offlineStoragePath.GET
  def _getOfflineStoragePath(self) -> str:
    """
    Reads Qt's data member 'QString QQmlEnginePrivate::offlineStoragePath'.
    """
    #  reads the data member QString QQmlEnginePrivate::offlineStoragePath
    return self.uglySide.call(
        'ritual_get_17QQmlEnginePrivate18offlineStoragePath',
    )

  @incubatorCount.GET
  def _getIncubatorCount(self) -> int:
    """
    Reads Qt's data member 'unsigned int QQmlEnginePrivate::incubatorCount'.
    """
    #  reads the data member unsigned int QQmlEnginePrivate::incubatorCount
    return self.uglySide.call(
        'ritual_get_17QQmlEnginePrivate14incubatorCount',
    )

  @incubationController.GET
  def _getIncubationController(self) -> Optional[QQmlIncubationController]:
    """
    Reads Qt's data member 'QQmlIncubationController *
    QQmlEnginePrivate::incubationController'.
    """
    #  reads the data member QQmlIncubationController *
    #      QQmlEnginePrivate::incubationController
    address = self.uglySide.call(
        'ritual_get_17QQmlEnginePrivate20incubationController',
    )
    from . import QQmlIncubationController
    return QQmlIncubationController._cuteAt(address)

  @singletonInstances.GET
  def _getSingletonInstances(self) -> SingletonInstances:
    """
    Reads Qt's data member 'QQmlEnginePrivate::SingletonInstances
    QQmlEnginePrivate::singletonInstances' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlEnginePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member SingletonInstances
    #      QQmlEnginePrivate::singletonInstances
    address = self.uglySide.call(
        'ritual_get_17QQmlEnginePrivate18singletonInstances',
    )
    return QQmlEnginePrivate.SingletonInstances._cuteInside(address, self)

  @cachedValueTypeInstances.GET
  def _getCachedValueTypeInstances(self) -> QHash[int, QQmlGadgetPtrWrapper]:
    """
    Reads Qt's data member 'QHash<int, QQmlGadgetPtrWrapper *>
    QQmlEnginePrivate::cachedValueTypeInstances' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlEnginePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<int, QQmlGadgetPtrWrapper *>
    #      QQmlEnginePrivate::cachedValueTypeInstances
    address = self.uglySide.call(
        'ritual_get_17QQmlEnginePrivate24cachedValueTypeInstances',
    )
    from . import QQmlGadgetPtrWrapper
    return QHash[int, QQmlGadgetPtrWrapper]._cuteInside(address, self)

  @overload(str)
  def imageProvider(
      self,
      providerId: str,
  ) -> Optional[QQmlImageProviderBase]:
    """
    Calls Qt's 'QSharedPointer<QQmlImageProviderBase>
    QQmlEnginePrivate::imageProvider(const QString &providerId) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlengineprivate.html#imageProvider

    Parameters
    ----------

    providerId : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QQmlImageProviderBase]
      The cute object the QSharedPointer<QQmlImageProviderBase> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSharedPointer<QQmlImageProviderBase>
    #      QQmlEnginePrivate::imageProvider(const QString &providerId) const
    address = self.uglySide.call(
        'ritual_ZNK17QQmlEnginePrivate13imageProviderERK7QString',
        providerId,
    )
    from . import QQmlImageProviderBase
    return QQmlImageProviderBase._cuteShared(
        address,
        'QtQml',
        'QQmlEnginePrivate__qsp_QQmlImageProviderBase')

  def offlineStorageDatabaseDirectory(self) -> str:
    """
    Calls Qt's 'QString QQmlEnginePrivate::offlineStorageDatabaseDirectory()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlengineprivate.html

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlEnginePrivate::offlineStorageDatabaseDirectory() const
    return self.uglySide.call(
        'ritual_ZNK17QQmlEnginePrivate31offlineStorageDatabaseDirectoryEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @propertyCapture.SET
  def _setPropertyCapture(self, value: QQmlPropertyCapture) -> None:
    """
    Writes Qt's data member 'QQmlPropertyCapture *
    QQmlEnginePrivate::propertyCapture'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQmlPropertyCapture
    if not isinstance(value, (QQmlPropertyCapture, NoneType)):
      raise TypeException(
          'propertyCapture', value, QQmlPropertyCapture, NoneType)
    #  writes the data member QQmlPropertyCapture *
    #      QQmlEnginePrivate::propertyCapture
    self.uglySide.call(
        'ritual_set_17QQmlEnginePrivate15propertyCapture',
        self._addressOf(value),
    )

  @rootContext.SET
  def _setRootContext(self, value: QQmlContext) -> None:
    """
    Writes Qt's data member 'QQmlContext * QQmlEnginePrivate::rootContext'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlContext
    if not isinstance(value, (QQmlContext, NoneType)):
      raise TypeException('rootContext', value, QQmlContext, NoneType)
    #  writes the data member QQmlContext * QQmlEnginePrivate::rootContext
    self.uglySide.call(
        'ritual_set_17QQmlEnginePrivate11rootContext',
        self._addressOf(value),
    )

  @profiler.SET
  def _setProfiler(self, value: QQmlProfiler) -> None:
    """
    Writes Qt's data member 'QQmlProfiler * QQmlEnginePrivate::profiler'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlProfiler
    if not isinstance(value, (QQmlProfiler, NoneType)):
      raise TypeException('profiler', value, QQmlProfiler, NoneType)
    #  writes the data member QQmlProfiler * QQmlEnginePrivate::profiler
    self.uglySide.call(
        'ritual_set_17QQmlEnginePrivate8profiler', self._addressOf(value),
    )

  @outputWarningsToMsgLog.SET
  def _setOutputWarningsToMsgLog(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlEnginePrivate::outputWarningsToMsgLog'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('outputWarningsToMsgLog', value, bool)
    #  writes the data member bool QQmlEnginePrivate::outputWarningsToMsgLog
    self.uglySide.call(
        'ritual_set_17QQmlEnginePrivate22outputWarningsToMsgLog', value,
    )

  @erroredBindings.SET
  def _setErroredBindings(self, value: QQmlDelayedError) -> None:
    """
    Writes Qt's data member 'QQmlDelayedError *
    QQmlEnginePrivate::erroredBindings'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQmlDelayedError
    if not isinstance(value, (QQmlDelayedError, NoneType)):
      raise TypeException(
          'erroredBindings', value, QQmlDelayedError, NoneType)
    #  writes the data member QQmlDelayedError *
    #      QQmlEnginePrivate::erroredBindings
    self.uglySide.call(
        'ritual_set_17QQmlEnginePrivate15erroredBindings',
        self._addressOf(value),
    )

  @inProgressCreations.SET
  def _setInProgressCreations(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlEnginePrivate::inProgressCreations'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('inProgressCreations', value, int)
    #  writes the data member int QQmlEnginePrivate::inProgressCreations
    self.uglySide.call(
        'ritual_set_17QQmlEnginePrivate19inProgressCreations', value,
    )

  @workerScriptEngine.SET
  def _setWorkerScriptEngine(self, value: QThread) -> None:
    """
    Writes Qt's data member 'QThread *
    QQmlEnginePrivate::workerScriptEngine'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QThread
    if not isinstance(value, (QThread, NoneType)):
      raise TypeException('workerScriptEngine', value, QThread, NoneType)
    #  writes the data member QThread * QQmlEnginePrivate::workerScriptEngine
    self.uglySide.call(
        'ritual_set_17QQmlEnginePrivate18workerScriptEngine',
        self._addressOf(value),
    )

  @baseUrl.SET
  def _setBaseUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQmlEnginePrivate::baseUrl'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('baseUrl', value, QUrl)
    #  writes the data member QUrl QQmlEnginePrivate::baseUrl
    self.uglySide.call(
        'ritual_set_17QQmlEnginePrivate7baseUrl', self._valueOf(value),
    )

  @activeObjectCreator.SET
  def _setActiveObjectCreator(self, value: QQmlObjectCreator) -> None:
    """
    Writes Qt's data member 'QQmlObjectCreator *
    QQmlEnginePrivate::activeObjectCreator'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQmlObjectCreator
    if not isinstance(value, (QQmlObjectCreator, NoneType)):
      raise TypeException(
          'activeObjectCreator', value, QQmlObjectCreator, NoneType)
    #  writes the data member QQmlObjectCreator *
    #      QQmlEnginePrivate::activeObjectCreator
    self.uglySide.call(
        'ritual_set_17QQmlEnginePrivate19activeObjectCreator',
        self._addressOf(value),
    )

  @scarceResourcesRefCount.SET
  def _setScarceResourcesRefCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlEnginePrivate::scarceResourcesRefCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('scarceResourcesRefCount', value, int)
    #  writes the data member int QQmlEnginePrivate::scarceResourcesRefCount
    self.uglySide.call(
        'ritual_set_17QQmlEnginePrivate23scarceResourcesRefCount', value,
    )

  @offlineStoragePath.SET
  def _setOfflineStoragePath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlEnginePrivate::offlineStoragePath'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('offlineStoragePath', value, str)
    #  writes the data member QString QQmlEnginePrivate::offlineStoragePath
    self.uglySide.call(
        'ritual_set_17QQmlEnginePrivate18offlineStoragePath', value,
    )

  @incubatorCount.SET
  def _setIncubatorCount(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int QQmlEnginePrivate::incubatorCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('incubatorCount', value, int)
    #  writes the data member unsigned int QQmlEnginePrivate::incubatorCount
    self.uglySide.call(
        'ritual_set_17QQmlEnginePrivate14incubatorCount', value,
    )

  @incubationController.SET
  def _setIncubationController(
      self,
      value: QQmlIncubationController,
  ) -> None:
    """
    Writes Qt's data member 'QQmlIncubationController *
    QQmlEnginePrivate::incubationController'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQmlIncubationController
    if not isinstance(value, (QQmlIncubationController, NoneType)):
      raise TypeException(
          'incubationController', value, QQmlIncubationController, NoneType)
    #  writes the data member QQmlIncubationController *
    #      QQmlEnginePrivate::incubationController
    self.uglySide.call(
        'ritual_set_17QQmlEnginePrivate20incubationController',
        self._addressOf(value),
    )

  @singletonInstances.SET
  def _setSingletonInstances(self, value: SingletonInstances) -> None:
    """
    Writes Qt's data member 'QQmlEnginePrivate::SingletonInstances
    QQmlEnginePrivate::singletonInstances'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlEnginePrivate.SingletonInstances):
      raise TypeException(
          'singletonInstances', value, QQmlEnginePrivate.SingletonInstances)
    #  writes the data member SingletonInstances
    #      QQmlEnginePrivate::singletonInstances
    self.uglySide.call(
        'ritual_set_17QQmlEnginePrivate18singletonInstances',
        self._valueOf(value),
    )

  @cachedValueTypeInstances.SET
  def _setCachedValueTypeInstances(
      self,
      value: QHash[int, QQmlGadgetPtrWrapper],
  ) -> None:
    """
    Writes Qt's data member 'QHash<int, QQmlGadgetPtrWrapper *>
    QQmlEnginePrivate::cachedValueTypeInstances'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQmlGadgetPtrWrapper
    if isinstance(value, (list, tuple)):
      value = QHash[int, QQmlGadgetPtrWrapper](value)
    if not isinstance(value, QHash[int, QQmlGadgetPtrWrapper]):
      raise TypeException(
          'cachedValueTypeInstances', value, QHash[int, QQmlGadgetPtrWrapper])
    #  writes the data member QHash<int, QQmlGadgetPtrWrapper *>
    #      QQmlEnginePrivate::cachedValueTypeInstances
    self.uglySide.call(
        'ritual_set_17QQmlEnginePrivate24cachedValueTypeInstances',
        self._valueOf(value),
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
    Notes what was given, for Qt's 'QQmlEnginePrivate::QQmlEnginePrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlengineprivate.html#QQmlEnginePrivate
    """
    #  QQmlEnginePrivate::QQmlEnginePrivate()
    self._noteCreation(QQmlEnginePrivate, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN17QQmlEnginePrivateC1Ev',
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

  def q_func(self) -> Optional[QQmlEngine]:
    """
    Calls Qt's 'QQmlEngine *QQmlEnginePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlengineprivate.html#q_func

    Returns
    -------

    Optional[QQmlEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlEngine *QQmlEnginePrivate::q_func()
    address = self.uglySide.call('ritual_ZN17QQmlEnginePrivate6q_funcEv')
    from . import QQmlEngine
    return QQmlEngine._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QQmlEnginePrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlengineprivate.html#init
    """
    #  void QQmlEnginePrivate::init()
    self.uglySide.call('ritual_ZN17QQmlEnginePrivate4initEv')

  def referenceScarceResources(self) -> None:
    """
    Calls Qt's 'void QQmlEnginePrivate::referenceScarceResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlengineprivate.html#referenceScarceResources
    """
    #  void QQmlEnginePrivate::referenceScarceResources()
    self.uglySide.call(
        'ritual_ZN17QQmlEnginePrivate24referenceScarceResourcesEv',
    )

  def dereferenceScarceResources(self) -> None:
    """
    Calls Qt's 'void QQmlEnginePrivate::dereferenceScarceResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlengineprivate.html#dereferenceScarceResources
    """
    #  void QQmlEnginePrivate::dereferenceScarceResources()
    self.uglySide.call(
        'ritual_ZN17QQmlEnginePrivate26dereferenceScarceResourcesEv',
    )

  def sendQuit(self) -> None:
    """
    Calls Qt's 'void QQmlEnginePrivate::sendQuit()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlengineprivate.html#sendQuit
    """
    #  void QQmlEnginePrivate::sendQuit()
    self.uglySide.call('ritual_ZN17QQmlEnginePrivate8sendQuitEv')

  @overload()
  @overload(int)
  def sendExit(self, retCode: int = 0) -> None:
    """
    Calls Qt's 'void QQmlEnginePrivate::sendExit(int retCode)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlengineprivate.html#sendExit

    Parameters
    ----------

    retCode : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  void QQmlEnginePrivate::sendExit(int retCode)
    self.uglySide.call('ritual_ZN17QQmlEnginePrivate8sendExitEi', retCode)

  @overload(QQmlError)
  def warning(self, a0: QQmlError) -> None:
    """
    Calls Qt's 'void QQmlEnginePrivate::warning(const QQmlError &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlengineprivate.html#warning

    Parameters
    ----------

    a0 : QQmlError
      Passed on as a value: Qt reads the C++ QQmlError, which stays Python's
      own.
    """
    #  void QQmlEnginePrivate::warning(const QQmlError &a0)
    self.uglySide.call(
        'ritual_ZN17QQmlEnginePrivate7warningERK9QQmlError',
        self._valueOf(a0),
    )

  @overload(QList[QQmlError])
  def warning(self, a0: QList[QQmlError]) -> None:
    """
    Calls Qt's 'void QQmlEnginePrivate::warning(const QList<QQmlError> &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlengineprivate.html#warning

    Parameters
    ----------

    a0 : QList[QQmlError]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQmlEnginePrivate::warning(const QList<QQmlError> &a0)
    self.uglySide.call(
        'ritual_ZN17QQmlEnginePrivate7warningERK5QListI9QQmlErrorE',
        self._valueOf(a0),
    )

  @staticmethod
  @overload(QQmlEngine, QQmlError)
  @overload(NoneType, QQmlError)
  def warning(engine: Optional[QQmlEngine], error: QQmlError) -> None:
    """
    Calls Qt's 'void QQmlEnginePrivate::warning(QQmlEngine *a0, const
    QQmlError &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlengineprivate.html#warning

    Parameters
    ----------

    engine : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    error : QQmlError
      Passed on as a value: Qt reads the C++ QQmlError, which stays Python's
      own.
    """
    #  void QQmlEnginePrivate::warning(QQmlEngine *a0, const QQmlError &a1)
    Rituals.callFrom(
        'QtQml',
        'ritual_ZN17QQmlEnginePrivate7warningEP10QQmlEngineRK9QQmlError',
        CuteMixin._addressOf(engine), CuteMixin._valueOf(error),
    )

  @staticmethod
  @overload(QQmlEngine, QList[QQmlError])
  @overload(NoneType, QList[QQmlError])
  def warning(engine: Optional[QQmlEngine], error: QList[QQmlError]) -> None:
    """
    Calls Qt's 'void QQmlEnginePrivate::warning(QQmlEngine *a0, const
    QList<QQmlError> &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlengineprivate.html#warning

    Parameters
    ----------

    engine : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    error : QList[QQmlError]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQmlEnginePrivate::warning(QQmlEngine *a0, const QList<QQmlError>
    #      &a1)
    Rituals.callFrom(
        'QtQml',
        'ritual_ZN17QQmlEnginePrivate7warningEP10QQmlEngineRK5QListI9QQmlEr'
        'rorE',
        CuteMixin._addressOf(engine), CuteMixin._valueOf(error),
    )

  @staticmethod
  @overload(THIS, QQmlError)
  def warning(engine: Optional[QQmlEnginePrivate], error: QQmlError) -> None:
    """
    Calls Qt's 'void QQmlEnginePrivate::warning(QQmlEnginePrivate *a0, const
    QQmlError &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlengineprivate.html#warning

    Parameters
    ----------

    engine : Optional[QQmlEnginePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    error : QQmlError
      Passed on as a value: Qt reads the C++ QQmlError, which stays Python's
      own.
    """
    #  void QQmlEnginePrivate::warning(QQmlEnginePrivate *a0, const QQmlError
    #      &a1)
    Rituals.callFrom(
        'QtQml', 'ritual_ZN17QQmlEnginePrivate7warningEPS_RK9QQmlError',
        CuteMixin._addressOf(engine), CuteMixin._valueOf(error),
    )

  @staticmethod
  @overload(THIS, QList[QQmlError])
  def warning(
      engine: Optional[QQmlEnginePrivate],
      error: QList[QQmlError],
  ) -> None:
    """
    Calls Qt's 'void QQmlEnginePrivate::warning(QQmlEnginePrivate *a0, const
    QList<QQmlError> &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlengineprivate.html#warning

    Parameters
    ----------

    engine : Optional[QQmlEnginePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    error : QList[QQmlError]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQmlEnginePrivate::warning(QQmlEnginePrivate *a0, const
    #      QList<QQmlError> &a1)
    Rituals.callFrom(
        'QtQml',
        'ritual_ZN17QQmlEnginePrivate7warningEPS_RK5QListI9QQmlErrorE',
        CuteMixin._addressOf(engine), CuteMixin._valueOf(error),
    )

  @overload(QQmlEngine, QQmlError)
  @overload(NoneType, QQmlError)
  @overload(QQmlEngine, QList[QQmlError])
  @overload(NoneType, QList[QQmlError])
  @overload(THIS, QQmlError)
  @overload(THIS, QList[QQmlError])
  def warning(self, *args: object, **kwargs: object) -> None:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QQmlEnginePrivate.warning(...)',
    which calls one of:
    - Qt's 'static void QQmlEnginePrivate::warning(QQmlEngine *a0, const
      QQmlError &a1)'
    - Qt's 'static void QQmlEnginePrivate::warning(QQmlEngine *a0, const
      QList<QQmlError> &a1)'
    - Qt's 'static void QQmlEnginePrivate::warning(QQmlEnginePrivate *a0,
      const QQmlError &a1)'
    - Qt's 'static void QQmlEnginePrivate::warning(QQmlEnginePrivate *a0,
      const QList<QQmlError> &a1)'
    """
    return QQmlEnginePrivate.warning(*args, **kwargs)

  @overload(QMetaType)
  def valueTypeInstance(
      self,
      type: QMetaType,
  ) -> Optional[QQmlGadgetPtrWrapper]:
    """
    Calls Qt's 'QQmlGadgetPtrWrapper
    *QQmlEnginePrivate::valueTypeInstance(QMetaType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlengineprivate.html#valueTypeInstance

    Parameters
    ----------

    type : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    Returns
    -------

    Optional[QQmlGadgetPtrWrapper]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlGadgetPtrWrapper *QQmlEnginePrivate::valueTypeInstance(QMetaType
    #      type)
    address = self.uglySide.call(
        'ritual_ZN17QQmlEnginePrivate17valueTypeInstanceE9QMetaType',
        self._valueOf(type),
    )
    from . import QQmlGadgetPtrWrapper
    return QQmlGadgetPtrWrapper._cuteAt(address)

  @overload(QUrl, int, QObject)
  @overload(QUrl, int, NoneType)
  @overload(QUrl, int, QObject, int)
  @overload(QUrl, int, NoneType, int)
  @overload(QUrl, int, QObject, int, object)
  @overload(QUrl, int, NoneType, int, object)
  @overload(QUrl, int, QObject, int, object, QMetaType)
  @overload(QUrl, int, QObject, int, object, NoneType)
  @overload(QUrl, int, NoneType, int, object, QMetaType)
  @overload(QUrl, int, NoneType, int, object, NoneType)
  def executeRuntimeFunction(
      self,
      url: QUrl,
      functionIndex: int,
      thisObject: Optional[QObject],
      argc: int = 0,
      args: object = None,
      types: Optional[QMetaType] = None,
  ) -> None:
    """
    Calls Qt's 'void QQmlEnginePrivate::executeRuntimeFunction(const QUrl
    &url, qsizetype functionIndex, QObject *thisObject, int argc, void
    **args, QMetaType *types)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlengineprivate.html#executeRuntimeFunction

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    functionIndex : int
      Passed on as it is.

    thisObject : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    argc : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    args : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address. May be left out, as in Qt: it is then None.

    types : Optional[QMetaType]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QQmlEnginePrivate::executeRuntimeFunction(const QUrl &url,
    #      qsizetype functionIndex, QObject *thisObject, int argc, void
    #      **args, QMetaType *types)
    args = self._memoryOf(args, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN17QQmlEnginePrivate22executeRuntimeFunctionERK4QUrlxP7QOb'
        'jectiPPvP9QMetaType',
        self._valueOf(url), functionIndex, self._addressOf(thisObject,
        'QObject'), argc, args[0], self._addressOf(types),
    )

  @overload(WAIT['QV4.ExecutableCompilationUnit'], int, QObject)
  @overload(WAIT['QV4.ExecutableCompilationUnit'], int, NoneType)
  @overload(NoneType, int, QObject)
  @overload(NoneType, int, NoneType)
  @overload(WAIT['QV4.ExecutableCompilationUnit'], int, QObject, int)
  @overload(WAIT['QV4.ExecutableCompilationUnit'], int, NoneType, int)
  @overload(NoneType, int, QObject, int)
  @overload(NoneType, int, NoneType, int)
  @overload(WAIT['QV4.ExecutableCompilationUnit'], int, QObject, int, object)
  @overload(
      WAIT['QV4.ExecutableCompilationUnit'], int, NoneType, int, object,
  )
  @overload(NoneType, int, QObject, int, object)
  @overload(NoneType, int, NoneType, int, object)
  @overload(
      WAIT['QV4.ExecutableCompilationUnit'], int, QObject, int, object,
      QMetaType,
  )
  @overload(
      WAIT['QV4.ExecutableCompilationUnit'], int, QObject, int, object,
      NoneType,
  )
  @overload(
      WAIT['QV4.ExecutableCompilationUnit'], int, NoneType, int, object,
      QMetaType,
  )
  @overload(
      WAIT['QV4.ExecutableCompilationUnit'], int, NoneType, int, object,
      NoneType,
  )
  @overload(NoneType, int, QObject, int, object, QMetaType)
  @overload(NoneType, int, QObject, int, object, NoneType)
  @overload(NoneType, int, NoneType, int, object, QMetaType)
  @overload(NoneType, int, NoneType, int, object, NoneType)
  def executeRuntimeFunction(
      self,
      unit: Optional[QV4.ExecutableCompilationUnit],
      functionIndex: int,
      thisObject: Optional[QObject],
      argc: int = 0,
      args: object = None,
      types: Optional[QMetaType] = None,
  ) -> None:
    """
    Calls Qt's 'void QQmlEnginePrivate::executeRuntimeFunction(const
    QV4::ExecutableCompilationUnit *unit, qsizetype functionIndex, QObject
    *thisObject, int argc, void **args, QMetaType *types)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlengineprivate.html#executeRuntimeFunction

    Parameters
    ----------

    unit : Optional[QV4.ExecutableCompilationUnit]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    functionIndex : int
      Passed on as it is.

    thisObject : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    argc : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    args : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address. May be left out, as in Qt: it is then None.

    types : Optional[QMetaType]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QQmlEnginePrivate::executeRuntimeFunction(const
    #      QV4::ExecutableCompilationUnit *unit, qsizetype functionIndex,
    #      QObject *thisObject, int argc, void **args, QMetaType *types)
    args = self._memoryOf(args, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN17QQmlEnginePrivate22executeRuntimeFunctionEPKN3QV425Exec'
        'utableCompilationUnitExP7QObjectiPPvP9QMetaType',
        self._addressOf(unit), functionIndex, self._addressOf(thisObject,
        'QObject'), argc, args[0], self._addressOf(types),
    )

  @overload(QUrl)
  def compilationUnitFromUrl(
      self,
      url: QUrl,
  ) -> Optional[QV4.ExecutableCompilationUnit]:
    """
    Calls Qt's 'QV4::ExecutableCompilationUnit
    *QQmlEnginePrivate::compilationUnitFromUrl(const QUrl &url)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlengineprivate.html#compilationUnitFromUrl

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    Returns
    -------

    Optional[QV4.ExecutableCompilationUnit]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QV4::ExecutableCompilationUnit
    #      *QQmlEnginePrivate::compilationUnitFromUrl(const QUrl &url)
    address = self.uglySide.call(
        'ritual_ZN17QQmlEnginePrivate22compilationUnitFromUrlERK4QUrl',
        self._valueOf(url),
    )
    return QV4.ExecutableCompilationUnit._cuteAt(address)

  def cleanupScarceResources(self) -> None:
    """
    Calls Qt's 'void QQmlEnginePrivate::cleanupScarceResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlengineprivate.html#cleanupScarceResources
    """
    #  void QQmlEnginePrivate::cleanupScarceResources()
    self.uglySide.call(
        'ritual_ZN17QQmlEnginePrivate22cleanupScarceResourcesEv',
    )

  @staticmethod
  def createBareContext(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<QQmlContextData>
    QQmlEnginePrivate::createBareContext(const
    QQmlRefPointer<QV4::ExecutableCompilationUnit> &unit, const
    QQmlRefPointer<QQmlContextData> &parentContext, int subComponentIndex)':
    names 'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QQmlEnginePrivate.createBareContext' has no cute function yet. "
        "Qt's 'QQmlRefPointer<QQmlContextData> "
        "QQmlEnginePrivate::createBareContext(const "
        "QQmlRefPointer<QV4::ExecutableCompilationUnit> &unit, const "
        "QQmlRefPointer<QQmlContextData> &parentContext, int "
        "subComponentIndex)': names "
        "'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no "
        "cute class yet.")

  @staticmethod
  def createComponentRootContext(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<QQmlContextData>
    QQmlEnginePrivate::createComponentRootContext(const
    QQmlRefPointer<QV4::ExecutableCompilationUnit> &unit, const
    QQmlRefPointer<QQmlContextData> &parentContex, int subComponentIndex)':
    names 'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QQmlEnginePrivate.createComponentRootContext' has no cute "
        "function yet. Qt's 'QQmlRefPointer<QQmlContextData> "
        "QQmlEnginePrivate::createComponentRootContext(const "
        "QQmlRefPointer<QV4::ExecutableCompilationUnit> &unit, const "
        "QQmlRefPointer<QQmlContextData> &parentContex, int "
        "subComponentIndex)': names "
        "'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no "
        "cute class yet.")

  @staticmethod
  def incubate(*__, **_) -> Never:
    """
    Qt's 'void QQmlEnginePrivate::incubate(QQmlIncubator &a0, const
    QQmlRefPointer<QQmlContextData> &a1)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlEnginePrivate.incubate' has no cute function yet. Qt's 'void "
        "QQmlEnginePrivate::incubate(QQmlIncubator &a0, const "
        "QQmlRefPointer<QQmlContextData> &a1)': names "
        "'QQmlRefPointer<QQmlContextData>', which has no cute class yet.")

  @staticmethod
  def setInternalContext(*__, **_) -> Never:
    """
    Qt's 'void QQmlEnginePrivate::setInternalContext(QObject *This, const
    QQmlRefPointer<QQmlContextData> &context, QQmlContextData::QmlObjectKind
    kind)': names 'QQmlRefPointer<QQmlContextData>', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QQmlEnginePrivate.setInternalContext' has no cute function yet. "
        "Qt's 'void QQmlEnginePrivate::setInternalContext(QObject *This, "
        "const QQmlRefPointer<QQmlContextData> &context, "
        "QQmlContextData::QmlObjectKind kind)': names "
        "'QQmlRefPointer<QQmlContextData>', which has no cute class yet.")

  @staticmethod
  def singletonInstance(*__, **_) -> Never:
    """
    Qt's 'QQmlEnginePrivate::singletonInstance': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QQmlEnginePrivate.singletonInstance' has no cute function yet. "
        "Qt's 'QQmlEnginePrivate::singletonInstance': a template: a pattern "
        "and no single function.")
