"""
QScxmlStateMachine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/qscxmlstatemachine.h, Qt 6.12.0. Changes made here are lost, save
#  'bindableDataModel', 'bindableInitialValues', 'bindableInitialized',
#  'bindableInvokedServices', 'bindableLoader', 'bindableTableData', written
#  by hand on 2026-12-04, and '_checkStateFunction', 'onEntry', 'onExit',
#  written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QMap, QMetaObject, QObject, QStringList
from ..QtCore import QtPrivate
from . import QScxmlCompiler

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Never, Optional

  from ..QtCore import QBindable, QIODevice, QVariant
  from . import QScxmlDataModel, QScxmlError, QScxmlEvent
  from . import QScxmlInvokableService, QScxmlStateMachinePrivate
  from . import QScxmlTableData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QIODevice = WAIT['QIODevice']
  QScxmlDataModel = WAIT['QScxmlDataModel']
  QScxmlEvent = WAIT['QScxmlEvent']
  QScxmlInvokableService = WAIT['QScxmlInvokableService']
  QScxmlStateMachinePrivate = WAIT['QScxmlStateMachinePrivate']
  QScxmlTableData = WAIT['QScxmlTableData']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QScxmlStateMachine(QObject):
  """
  The cute side of Qt's QScxmlStateMachine: a plain Python object standing in
  front of one C++ QScxmlStateMachine.

  It is built on the cute 'QObject', as Qt's QScxmlStateMachine is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QScxmlStateMachine that has a ritual and that Python
  can call so far, 50 names in all: 'd_func', 'metaObject', 'tr', 'fromFile',
  'fromData', 'parseErrors', 'sessionId', 'isInvoked', 'isInitialized',
  'setDataModel', 'dataModel', 'setLoader', 'loader', 'isRunning',
  'setRunning', 'initialValues', 'setInitialValues', 'name', 'stateNames',
  'activeStateNames', 'isActive', 'connectToState', 'connectToEvent',
  'submitEvent', 'cancelDelayedEvent', 'isDispatchableTarget',
  'invokedServices', 'tableData', 'setTableData', 'runningChanged',
  'invokedServicesChanged', 'log', 'reachedStableState', 'finished',
  'dataModelChanged', 'initialValuesChanged', 'initializedChanged',
  'loaderChanged', 'tableDataChanged', 'start', 'stop', 'init',
  'connectToStateImpl', 'connectToEventImpl', 'bindableDataModel',
  'bindableInitialValues', 'bindableInitialized', 'bindableInvokedServices',
  'bindableLoader', 'bindableTableData'. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QScxmlStateMachinePrivate *QScxmlStateMachine::d_func()
    const': takes in Python what 'QScxmlStateMachinePrivate
    *QScxmlStateMachine::d_func()' takes.
  - Qt's 'void *QScxmlStateMachine::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QScxmlStateMachine::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'std::function<void (bool)> QScxmlStateMachine::onEntry(const
    QObject *receiver, const char *method)': its ritual is not called:
    'onEntry' is written by hand in Python for this form too, and gives a
    function of Python.
  - Qt's 'std::function<void (bool)> QScxmlStateMachine::onExit(const QObject
    *receiver, const char *method)': its ritual is not called: 'onExit' is
    written by hand in Python for this form too, and gives a function of
    Python.

  What has no ritual
  ------------------

  10 of the 70 functions Qt declares: 8 a template; 2 not a gap. Of the 8
  templates, the 4 of 'onEntry' and 'onExit' are written by hand in Python;
  the 4 taking a functor, of 'connectToState' and 'connectToEvent', are not
  written.

  What to expect
  --------------

  - The C++ QScxmlStateMachine is created at the first use, not by
    'QScxmlStateMachine(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QScxmlStateMachine.
  - Qt tells when it has removed the C++ QScxmlStateMachine. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QScxmlStateMachine that has no cute function yet,
    'bindableDataModel', 'bindableInitialValues', 'bindableInitialized',
    'bindableInvokedServices', 'bindableLoader', 'bindableTableData', holds
    a function that raises 'NotImplementedError', and its docstring says
    why.
  - Qt's templates giving a 'std::function', 'onEntry' and 'onExit', are
    written by hand, in Python as Qt's inline lines, and so is the form of
    each taking the name of a method: a 'std::function<void (bool)>' is a
    function of Python taking a bool. They are called as in C++:
    'onEntry(functor)', 'onEntry(receiver, "method")', and
    'onEntry(receiver, QTimer.stop)' for C++'s 'onEntry(receiver,
    &QTimer::stop)'. The form of 'connectToState' taking a functor is a
    template not written yet, so the function given is called by Python
    alone so far.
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
    Calls Qt's 'QString QScxmlStateMachine::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlstatemachine.html#tr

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
    #  QString QScxmlStateMachine::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtScxml', 'ritual_ZN18QScxmlStateMachine2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(str)
  def fromFile(fileName: str) -> Optional[QScxmlStateMachine]:
    """
    Calls Qt's 'QScxmlStateMachine *QScxmlStateMachine::fromFile(const
    QString &fileName)'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlstatemachine.html#fromFile

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QScxmlStateMachine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScxmlStateMachine *QScxmlStateMachine::fromFile(const QString
    #      &fileName)
    address = Rituals.callFrom(
        'QtScxml', 'ritual_ZN18QScxmlStateMachine8fromFileERK7QString',
        fileName,
    )
    return QScxmlStateMachine._cuteAt(address)

  @staticmethod
  @overload(QIODevice)
  @overload(NoneType)
  @overload(QIODevice, str)
  @overload(NoneType, str)
  def fromData(
      data: Optional[QIODevice],
      fileName: str = '',
  ) -> Optional[QScxmlStateMachine]:
    """
    Calls Qt's 'QScxmlStateMachine *QScxmlStateMachine::fromData(QIODevice
    *data, const QString &fileName)'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlstatemachine.html#fromData

    Parameters
    ----------

    data : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    fileName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    Returns
    -------

    Optional[QScxmlStateMachine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScxmlStateMachine *QScxmlStateMachine::fromData(QIODevice *data,
    #      const QString &fileName)
    address = Rituals.callFrom(
        'QtScxml',
        'ritual_ZN18QScxmlStateMachine8fromDataEP9QIODeviceRK7QString',
        CuteMixin._addressOf(data), fileName,
    )
    return QScxmlStateMachine._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlStateMachine'
  #  The signals Qt declares in QScxmlStateMachine, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'runningChanged', 'invokedServicesChanged', 'log',
      'reachedStableState', 'finished', 'dataModelChanged',
      'initialValuesChanged', 'initializedChanged', 'loaderChanged',
      'tableDataChanged',
  )

  #  What C++ makes a QScxmlStateMachine of, unasked, where a
  #  QScxmlStateMachine is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QScxmlStateMachine is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QScxmlStateMachinePrivate',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QScxmlStateMachine::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlstatemachine.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QScxmlStateMachine::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18QScxmlStateMachine10metaObjectEv',
    )
    return QMetaObject._cuteAt(address)

  def parseErrors(self) -> QList[QScxmlError]:
    """
    Calls Qt's 'QList<QScxmlError> QScxmlStateMachine::parseErrors() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#parseErrors

    Returns
    -------

    QList[QScxmlError]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QScxmlError> QScxmlStateMachine::parseErrors() const
    address = self.uglySide.call(
        'ritual_ZNK18QScxmlStateMachine11parseErrorsEv',
    )
    from . import QScxmlError
    return QList[QScxmlError]._cuteOwning(address)

  def sessionId(self) -> str:
    """
    Calls Qt's 'QString QScxmlStateMachine::sessionId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlstatemachine.html#sessionId

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QScxmlStateMachine::sessionId() const
    return self.uglySide.call('ritual_ZNK18QScxmlStateMachine9sessionIdEv')

  def isInvoked(self) -> bool:
    """
    Calls Qt's 'bool QScxmlStateMachine::isInvoked() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlstatemachine.html#isInvoked
    """
    #  bool QScxmlStateMachine::isInvoked() const
    return self.uglySide.call('ritual_ZNK18QScxmlStateMachine9isInvokedEv')

  def isInitialized(self) -> bool:
    """
    Calls Qt's 'bool QScxmlStateMachine::isInitialized() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#isInitialized
    """
    #  bool QScxmlStateMachine::isInitialized() const
    return self.uglySide.call(
        'ritual_ZNK18QScxmlStateMachine13isInitializedEv',
    )

  def dataModel(self) -> Optional[QScxmlDataModel]:
    """
    Calls Qt's 'QScxmlDataModel *QScxmlStateMachine::dataModel() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlstatemachine.html#dataModel

    Returns
    -------

    Optional[QScxmlDataModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScxmlDataModel *QScxmlStateMachine::dataModel() const
    address = self.uglySide.call(
        'ritual_ZNK18QScxmlStateMachine9dataModelEv',
    )
    from . import QScxmlDataModel
    return QScxmlDataModel._cuteAt(address)

  def loader(self) -> Optional[QScxmlCompiler.Loader]:
    """
    Calls Qt's 'QScxmlCompiler::Loader *QScxmlStateMachine::loader() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlstatemachine.html#loader

    Returns
    -------

    Optional[QScxmlCompiler.Loader]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScxmlCompiler::Loader *QScxmlStateMachine::loader() const
    address = self.uglySide.call('ritual_ZNK18QScxmlStateMachine6loaderEv')
    return QScxmlCompiler.Loader._cuteAt(address)

  def isRunning(self) -> bool:
    """
    Calls Qt's 'bool QScxmlStateMachine::isRunning() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlstatemachine.html#isRunning
    """
    #  bool QScxmlStateMachine::isRunning() const
    return self.uglySide.call('ritual_ZNK18QScxmlStateMachine9isRunningEv')

  def name(self) -> str:
    """
    Calls Qt's 'QString QScxmlStateMachine::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlstatemachine.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QScxmlStateMachine::name() const
    return self.uglySide.call('ritual_ZNK18QScxmlStateMachine4nameEv')

  @overload()
  @overload(bool)
  def stateNames(self, compress: bool = True) -> QStringList:
    """
    Calls Qt's 'QStringList QScxmlStateMachine::stateNames(bool compress)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlstatemachine.html#stateNames

    Parameters
    ----------

    compress : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QScxmlStateMachine::stateNames(bool compress) const
    address = self.uglySide.call(
        'ritual_ZNK18QScxmlStateMachine10stateNamesEb', compress,
    )
    return QStringList._cuteOwning(address)

  @overload()
  @overload(bool)
  def activeStateNames(self, compress: bool = True) -> QStringList:
    """
    Calls Qt's 'QStringList QScxmlStateMachine::activeStateNames(bool
    compress) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#activeStateNames

    Parameters
    ----------

    compress : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QScxmlStateMachine::activeStateNames(bool compress) const
    address = self.uglySide.call(
        'ritual_ZNK18QScxmlStateMachine16activeStateNamesEb', compress,
    )
    return QStringList._cuteOwning(address)

  @overload(str)
  def isActive(self, scxmlStateName: str) -> bool:
    """
    Calls Qt's 'bool QScxmlStateMachine::isActive(const QString
    &scxmlStateName) const'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlstatemachine.html#isActive

    Parameters
    ----------

    scxmlStateName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QScxmlStateMachine::isActive(const QString &scxmlStateName) const
    return self.uglySide.call(
        'ritual_ZNK18QScxmlStateMachine8isActiveERK7QString', scxmlStateName,
    )

  @overload(int)
  def isActive(self, stateIndex: int) -> bool:
    """
    Calls Qt's 'bool QScxmlStateMachine::isActive(int stateIndex) const'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlstatemachine.html#isActive

    Parameters
    ----------

    stateIndex : int
      Passed on as it is.
    """
    #  bool QScxmlStateMachine::isActive(int stateIndex) const
    return self.uglySide.call(
        'ritual_ZNK18QScxmlStateMachine8isActiveEi', stateIndex,
    )

  @overload(str)
  def isDispatchableTarget(self, target: str) -> bool:
    """
    Calls Qt's 'bool QScxmlStateMachine::isDispatchableTarget(const QString
    &target) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#isDispatchableTarget

    Parameters
    ----------

    target : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QScxmlStateMachine::isDispatchableTarget(const QString &target)
    #      const
    return self.uglySide.call(
        'ritual_ZNK18QScxmlStateMachine20isDispatchableTargetERK7QString',
        target,
    )

  def invokedServices(self) -> QList[QScxmlInvokableService]:
    """
    Calls Qt's 'QList<QScxmlInvokableService *>
    QScxmlStateMachine::invokedServices() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#invokedServices

    Returns
    -------

    QList[QScxmlInvokableService]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QScxmlInvokableService *> QScxmlStateMachine::invokedServices()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK18QScxmlStateMachine15invokedServicesEv',
    )
    from . import QScxmlInvokableService
    return QList[QScxmlInvokableService]._cuteOwning(address)

  def tableData(self) -> Optional[QScxmlTableData]:
    """
    Calls Qt's 'QScxmlTableData *QScxmlStateMachine::tableData() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlstatemachine.html#tableData

    Returns
    -------

    Optional[QScxmlTableData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScxmlTableData *QScxmlStateMachine::tableData() const
    address = self.uglySide.call(
        'ritual_ZNK18QScxmlStateMachine9tableDataEv',
    )
    from . import QScxmlTableData
    return QScxmlTableData._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QScxmlDataModel)
  @overload(NoneType)
  def setDataModel(self, model: Optional[QScxmlDataModel]) -> None:
    """
    Calls Qt's 'void QScxmlStateMachine::setDataModel(QScxmlDataModel
    *model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#setDataModel

    Parameters
    ----------

    model : Optional[QScxmlDataModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QScxmlStateMachine::setDataModel(QScxmlDataModel *model)
    self.uglySide.call(
        'ritual_ZN18QScxmlStateMachine12setDataModelEP15QScxmlDataModel',
        self._addressOf(model),
    )

  @overload(QScxmlCompiler.Loader)
  @overload(NoneType)
  def setLoader(self, loader: Optional[QScxmlCompiler.Loader]) -> None:
    """
    Calls Qt's 'void QScxmlStateMachine::setLoader(QScxmlCompiler::Loader
    *loader)'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlstatemachine.html#setLoader

    Parameters
    ----------

    loader : Optional[QScxmlCompiler.Loader]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QScxmlStateMachine::setLoader(QScxmlCompiler::Loader *loader)
    self.uglySide.call(
        'ritual_ZN18QScxmlStateMachine9setLoaderEPN14QScxmlCompiler6LoaderE',
        self._addressOf(loader),
    )

  @overload(bool)
  def setRunning(self, running: bool) -> None:
    """
    Calls Qt's 'void QScxmlStateMachine::setRunning(bool running)'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlstatemachine.html#setRunning

    Parameters
    ----------

    running : bool
      Passed on as it is.
    """
    #  void QScxmlStateMachine::setRunning(bool running)
    self.uglySide.call(
        'ritual_ZN18QScxmlStateMachine10setRunningEb', running,
    )

  @overload(QMap[str, QVariant])
  def setInitialValues(self, initialValues: QMap[str, QVariant]) -> None:
    """
    Calls Qt's 'void QScxmlStateMachine::setInitialValues(const QVariantMap
    &initialValues)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#setInitialValues

    Parameters
    ----------

    initialValues : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  void QScxmlStateMachine::setInitialValues(const QVariantMap
    #      &initialValues)
    self.uglySide.call(
        'ritual_ZN18QScxmlStateMachine16setInitialValuesERK4QMapI7QString8Q'
        'VariantE',
        self._valueOf(initialValues),
    )

  @overload(QScxmlTableData)
  @overload(NoneType)
  def setTableData(self, tableData: Optional[QScxmlTableData]) -> None:
    """
    Calls Qt's 'void QScxmlStateMachine::setTableData(QScxmlTableData
    *tableData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#setTableData

    Parameters
    ----------

    tableData : Optional[QScxmlTableData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QScxmlStateMachine::setTableData(QScxmlTableData *tableData)
    self.uglySide.call(
        'ritual_ZN18QScxmlStateMachine12setTableDataEP15QScxmlTableData',
        self._addressOf(tableData),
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

  @overload(QMetaObject)
  @overload(NoneType)
  @overload(QMetaObject, QObject)
  @overload(QMetaObject, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      metaObject: Optional[QMetaObject],
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlStateMachine::QScxmlStateMachine(const QMetaObject *metaObject,
    QObject *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#QScxmlStateMachine

    Parameters
    ----------

    metaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QScxmlStateMachine::QScxmlStateMachine(const QMetaObject *metaObject,
    #      QObject *parent)
    self._noteCreation(QScxmlStateMachine, lambda: Rituals.callFrom(
        'QtScxml',
        'ritual_ZN18QScxmlStateMachineC1EPK11QMetaObjectP7QObject',
        self._addressOf(metaObject, 'QMetaObject'), self._addressOf(parent,
        'QObject'),
    ))

  @overload(QScxmlStateMachinePrivate)
  @overload(QScxmlStateMachinePrivate, QObject)
  @overload(QScxmlStateMachinePrivate, NoneType)
  def __init__(
      self,
      dd: QScxmlStateMachinePrivate,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlStateMachine::QScxmlStateMachine(QScxmlStateMachinePrivate &dd,
    QObject *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#QScxmlStateMachine

    Parameters
    ----------

    dd : QScxmlStateMachinePrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QScxmlStateMachine::QScxmlStateMachine(QScxmlStateMachinePrivate &dd,
    #      QObject *parent)
    self._noteCreation(QScxmlStateMachine, lambda: Rituals.callFrom(
        'QtScxml',
        'ritual_ZN18QScxmlStateMachineC1ER25QScxmlStateMachinePrivateP7QObj'
        'ect',
        self._addressOf(dd), self._addressOf(parent, 'QObject'),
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

  def d_func(self) -> Optional[QScxmlStateMachinePrivate]:
    """
    Calls Qt's 'QScxmlStateMachinePrivate *QScxmlStateMachine::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlstatemachine.html#d_func

    Returns
    -------

    Optional[QScxmlStateMachinePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScxmlStateMachinePrivate *QScxmlStateMachine::d_func()
    address = self.uglySide.call('ritual_ZN18QScxmlStateMachine6d_funcEv')
    from . import QScxmlStateMachinePrivate
    return QScxmlStateMachinePrivate._cuteAt(address)

  def initialValues(self) -> QMap[str, QVariant]:
    """
    Calls Qt's 'QVariantMap QScxmlStateMachine::initialValues()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#initialValues

    Returns
    -------

    QMap[str, QVariant]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QVariantMap QScxmlStateMachine::initialValues()
    address = self.uglySide.call(
        'ritual_ZN18QScxmlStateMachine13initialValuesEv',
    )
    from ..QtCore import QVariant
    return QMap[str, QVariant]._cuteOwning(address)

  @overload(str, QObject, str)
  @overload(str, QObject, NoneType)
  @overload(str, NoneType, str)
  @overload(str, NoneType, NoneType)
  @overload(str, QObject, str, Qt.ConnectionType)
  @overload(str, QObject, NoneType, Qt.ConnectionType)
  @overload(str, NoneType, str, Qt.ConnectionType)
  @overload(str, NoneType, NoneType, Qt.ConnectionType)
  def connectToState(
      self,
      scxmlStateName: str,
      receiver: Optional[QObject],
      method: Optional[str],
      type: Qt.ConnectionType = Qt.ConnectionType.AutoConnection,
  ) -> QMetaObject.Connection:
    """
    Calls Qt's 'QMetaObject::Connection
    QScxmlStateMachine::connectToState(const QString &scxmlStateName, const
    QObject *receiver, const char *method, Qt::ConnectionType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#connectToState

    Parameters
    ----------

    scxmlStateName : str
      Passed on as it is: a QString is made of it for the call.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    method : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    type : Qt.ConnectionType
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ConnectionType.AutoConnection.

    Returns
    -------

    QMetaObject.Connection
      A new cute QMetaObject::Connection around the copy Qt gave back. Python
      owns it.
    """
    #  QMetaObject::Connection QScxmlStateMachine::connectToState(const
    #      QString &scxmlStateName, const QObject *receiver, const char
    #      *method, Qt::ConnectionType type)
    address = self.uglySide.call(
        'ritual_ZN18QScxmlStateMachine14connectToStateERK7QStringPK7QObject'
        'PKcN2Qt14ConnectionTypeE',
        scxmlStateName, self._addressOf(receiver, 'QObject'),
        self._bytesOf(method), type.value,
    )
    return QMetaObject.Connection._cuteOwning(address)

  @overload(str, QObject, str)
  @overload(str, QObject, NoneType)
  @overload(str, NoneType, str)
  @overload(str, NoneType, NoneType)
  @overload(str, QObject, str, Qt.ConnectionType)
  @overload(str, QObject, NoneType, Qt.ConnectionType)
  @overload(str, NoneType, str, Qt.ConnectionType)
  @overload(str, NoneType, NoneType, Qt.ConnectionType)
  def connectToEvent(
      self,
      scxmlEventSpec: str,
      receiver: Optional[QObject],
      method: Optional[str],
      type: Qt.ConnectionType = Qt.ConnectionType.AutoConnection,
  ) -> QMetaObject.Connection:
    """
    Calls Qt's 'QMetaObject::Connection
    QScxmlStateMachine::connectToEvent(const QString &scxmlEventSpec, const
    QObject *receiver, const char *method, Qt::ConnectionType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#connectToEvent

    Parameters
    ----------

    scxmlEventSpec : str
      Passed on as it is: a QString is made of it for the call.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    method : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    type : Qt.ConnectionType
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ConnectionType.AutoConnection.

    Returns
    -------

    QMetaObject.Connection
      A new cute QMetaObject::Connection around the copy Qt gave back. Python
      owns it.
    """
    #  QMetaObject::Connection QScxmlStateMachine::connectToEvent(const
    #      QString &scxmlEventSpec, const QObject *receiver, const char
    #      *method, Qt::ConnectionType type)
    address = self.uglySide.call(
        'ritual_ZN18QScxmlStateMachine14connectToEventERK7QStringPK7QObject'
        'PKcN2Qt14ConnectionTypeE',
        scxmlEventSpec, self._addressOf(receiver, 'QObject'),
        self._bytesOf(method), type.value,
    )
    return QMetaObject.Connection._cuteOwning(address)

  @overload(QScxmlEvent)
  @overload(NoneType)
  def submitEvent(self, event: Optional[QScxmlEvent]) -> None:
    """
    Calls Qt's 'void QScxmlStateMachine::submitEvent(QScxmlEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#submitEvent

    Parameters
    ----------

    event : Optional[QScxmlEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QScxmlStateMachine::submitEvent(QScxmlEvent *event)
    self.uglySide.call(
        'ritual_ZN18QScxmlStateMachine11submitEventEP11QScxmlEvent',
        self._addressOf(event),
    )

  @overload(str)
  def submitEvent(self, eventName: str) -> None:
    """
    Calls Qt's 'void QScxmlStateMachine::submitEvent(const QString
    &eventName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#submitEvent

    Parameters
    ----------

    eventName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QScxmlStateMachine::submitEvent(const QString &eventName)
    self.uglySide.call(
        'ritual_ZN18QScxmlStateMachine11submitEventERK7QString', eventName,
    )

  @overload(str, QVariant)
  def submitEvent(self, eventName: str, data: QVariant) -> None:
    """
    Calls Qt's 'void QScxmlStateMachine::submitEvent(const QString
    &eventName, const QVariant &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#submitEvent

    Parameters
    ----------

    eventName : str
      Passed on as it is: a QString is made of it for the call.

    data : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QScxmlStateMachine::submitEvent(const QString &eventName, const
    #      QVariant &data)
    self.uglySide.call(
        'ritual_ZN18QScxmlStateMachine11submitEventERK7QStringRK8QVariant',
        eventName, self._valueOf(data),
    )

  @overload(str)
  def cancelDelayedEvent(self, sendId: str) -> None:
    """
    Calls Qt's 'void QScxmlStateMachine::cancelDelayedEvent(const QString
    &sendId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#cancelDelayedEvent

    Parameters
    ----------

    sendId : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QScxmlStateMachine::cancelDelayedEvent(const QString &sendId)
    self.uglySide.call(
        'ritual_ZN18QScxmlStateMachine18cancelDelayedEventERK7QString',
        sendId,
    )

  @overload(bool)
  def runningChanged(self, running: bool) -> None:
    """
    Calls Qt's 'void QScxmlStateMachine::runningChanged(bool running)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#runningChanged

    Parameters
    ----------

    running : bool
      Passed on as it is.
    """
    #  void QScxmlStateMachine::runningChanged(bool running)
    self.uglySide.call(
        'ritual_ZN18QScxmlStateMachine14runningChangedEb', running,
    )

  @overload(QList[QScxmlInvokableService])
  def invokedServicesChanged(
      self,
      invokedServices: QList[QScxmlInvokableService],
  ) -> None:
    """
    Calls Qt's 'void QScxmlStateMachine::invokedServicesChanged(const
    QList<QScxmlInvokableService *> &invokedServices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#invokedServicesChanged

    Parameters
    ----------

    invokedServices : QList[QScxmlInvokableService]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QScxmlStateMachine::invokedServicesChanged(const
    #      QList<QScxmlInvokableService *> &invokedServices)
    self.uglySide.call(
        'ritual_ZN18QScxmlStateMachine22invokedServicesChangedERK5QListIP22'
        'QScxmlInvokableServiceE',
        self._valueOf(invokedServices),
    )

  @overload(str, str)
  def log(self, label: str, msg: str) -> None:
    """
    Calls Qt's 'void QScxmlStateMachine::log(const QString &label, const
    QString &msg)'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlstatemachine.html#log

    Parameters
    ----------

    label : str
      Passed on as it is: a QString is made of it for the call.

    msg : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QScxmlStateMachine::log(const QString &label, const QString &msg)
    self.uglySide.call(
        'ritual_ZN18QScxmlStateMachine3logERK7QStringS2_', label, msg,
    )

  def reachedStableState(self) -> None:
    """
    Calls Qt's 'void QScxmlStateMachine::reachedStableState()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#reachedStableState
    """
    #  void QScxmlStateMachine::reachedStableState()
    self.uglySide.call('ritual_ZN18QScxmlStateMachine18reachedStableStateEv')

  def finished(self) -> None:
    """
    Calls Qt's 'void QScxmlStateMachine::finished()'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlstatemachine.html#finished
    """
    #  void QScxmlStateMachine::finished()
    self.uglySide.call('ritual_ZN18QScxmlStateMachine8finishedEv')

  @overload(QScxmlDataModel)
  @overload(NoneType)
  def dataModelChanged(self, model: Optional[QScxmlDataModel]) -> None:
    """
    Calls Qt's 'void QScxmlStateMachine::dataModelChanged(QScxmlDataModel
    *model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#dataModelChanged

    Parameters
    ----------

    model : Optional[QScxmlDataModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QScxmlStateMachine::dataModelChanged(QScxmlDataModel *model)
    self.uglySide.call(
        'ritual_ZN18QScxmlStateMachine16dataModelChangedEP15QScxmlDataModel',
        self._addressOf(model),
    )

  @overload(QMap[str, QVariant])
  def initialValuesChanged(self, initialValues: QMap[str, QVariant]) -> None:
    """
    Calls Qt's 'void QScxmlStateMachine::initialValuesChanged(const
    QVariantMap &initialValues)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#initialValuesChanged

    Parameters
    ----------

    initialValues : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  void QScxmlStateMachine::initialValuesChanged(const QVariantMap
    #      &initialValues)
    self.uglySide.call(
        'ritual_ZN18QScxmlStateMachine20initialValuesChangedERK4QMapI7QStri'
        'ng8QVariantE',
        self._valueOf(initialValues),
    )

  @overload(bool)
  def initializedChanged(self, initialized: bool) -> None:
    """
    Calls Qt's 'void QScxmlStateMachine::initializedChanged(bool
    initialized)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#initializedChanged

    Parameters
    ----------

    initialized : bool
      Passed on as it is.
    """
    #  void QScxmlStateMachine::initializedChanged(bool initialized)
    self.uglySide.call(
        'ritual_ZN18QScxmlStateMachine18initializedChangedEb', initialized,
    )

  @overload(QScxmlCompiler.Loader)
  @overload(NoneType)
  def loaderChanged(self, loader: Optional[QScxmlCompiler.Loader]) -> None:
    """
    Calls Qt's 'void QScxmlStateMachine::loaderChanged(QScxmlCompiler::Loader
    *loader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#loaderChanged

    Parameters
    ----------

    loader : Optional[QScxmlCompiler.Loader]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QScxmlStateMachine::loaderChanged(QScxmlCompiler::Loader *loader)
    self.uglySide.call(
        'ritual_ZN18QScxmlStateMachine13loaderChangedEPN14QScxmlCompiler6Lo'
        'aderE',
        self._addressOf(loader),
    )

  @overload(QScxmlTableData)
  @overload(NoneType)
  def tableDataChanged(self, tableData: Optional[QScxmlTableData]) -> None:
    """
    Calls Qt's 'void QScxmlStateMachine::tableDataChanged(QScxmlTableData
    *tableData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#tableDataChanged

    Parameters
    ----------

    tableData : Optional[QScxmlTableData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QScxmlStateMachine::tableDataChanged(QScxmlTableData *tableData)
    self.uglySide.call(
        'ritual_ZN18QScxmlStateMachine16tableDataChangedEP15QScxmlTableData',
        self._addressOf(tableData),
    )

  def start(self) -> None:
    """
    Calls Qt's 'void QScxmlStateMachine::start()'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlstatemachine.html#start
    """
    #  void QScxmlStateMachine::start()
    self.uglySide.call('ritual_ZN18QScxmlStateMachine5startEv')

  def stop(self) -> None:
    """
    Calls Qt's 'void QScxmlStateMachine::stop()'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlstatemachine.html#stop
    """
    #  void QScxmlStateMachine::stop()
    self.uglySide.call('ritual_ZN18QScxmlStateMachine4stopEv')

  def init(self) -> bool:
    """
    Calls Qt's 'bool QScxmlStateMachine::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlstatemachine.html#init
    """
    #  bool QScxmlStateMachine::init()
    return self.uglySide.call('ritual_ZN18QScxmlStateMachine4initEv')

  @overload(str, QObject, object, WAIT['QtPrivate.QSlotObjectBase'])
  @overload(str, QObject, object, NoneType)
  @overload(str, NoneType, object, WAIT['QtPrivate.QSlotObjectBase'])
  @overload(str, NoneType, object, NoneType)
  @overload(
      str, QObject, object, WAIT['QtPrivate.QSlotObjectBase'],
      Qt.ConnectionType,
  )
  @overload(str, QObject, object, NoneType, Qt.ConnectionType)
  @overload(
      str, NoneType, object, WAIT['QtPrivate.QSlotObjectBase'],
      Qt.ConnectionType,
  )
  @overload(str, NoneType, object, NoneType, Qt.ConnectionType)
  def connectToStateImpl(
      self,
      scxmlStateName: str,
      receiver: Optional[QObject],
      slot: object,
      slotObj: Optional[QtPrivate.QSlotObjectBase],
      type: Qt.ConnectionType = Qt.ConnectionType.AutoConnection,
  ) -> QMetaObject.Connection:
    """
    Calls Qt's 'QMetaObject::Connection
    QScxmlStateMachine::connectToStateImpl(const QString &scxmlStateName,
    const QObject *receiver, void **slot, QtPrivate::QSlotObjectBase
    *slotObj, Qt::ConnectionType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#connectToStateImpl

    Parameters
    ----------

    scxmlStateName : str
      Passed on as it is: a QString is made of it for the call.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    slot : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    slotObj : Optional[QtPrivate.QSlotObjectBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : Qt.ConnectionType
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ConnectionType.AutoConnection.

    Returns
    -------

    QMetaObject.Connection
      A new cute QMetaObject::Connection around the copy Qt gave back. Python
      owns it.
    """
    #  QMetaObject::Connection QScxmlStateMachine::connectToStateImpl(const
    #      QString &scxmlStateName, const QObject *receiver, void **slot,
    #      QtPrivate::QSlotObjectBase *slotObj, Qt::ConnectionType type)
    slot = self._memoryOf(slot, ctypes.c_void_p, True)
    address = self.uglySide.call(
        'ritual_ZN18QScxmlStateMachine18connectToStateImplERK7QStringPK7QOb'
        'jectPPvPN9QtPrivate15QSlotObjectBaseEN2Qt14ConnectionTypeE',
        scxmlStateName, self._addressOf(receiver, 'QObject'), slot[0],
        self._addressOf(slotObj, 'QtPrivate::QSlotObjectBase'), type.value,
    )
    return QMetaObject.Connection._cuteOwning(address)

  @overload(str, QObject, object, WAIT['QtPrivate.QSlotObjectBase'])
  @overload(str, QObject, object, NoneType)
  @overload(str, NoneType, object, WAIT['QtPrivate.QSlotObjectBase'])
  @overload(str, NoneType, object, NoneType)
  @overload(
      str, QObject, object, WAIT['QtPrivate.QSlotObjectBase'],
      Qt.ConnectionType,
  )
  @overload(str, QObject, object, NoneType, Qt.ConnectionType)
  @overload(
      str, NoneType, object, WAIT['QtPrivate.QSlotObjectBase'],
      Qt.ConnectionType,
  )
  @overload(str, NoneType, object, NoneType, Qt.ConnectionType)
  def connectToEventImpl(
      self,
      scxmlEventSpec: str,
      receiver: Optional[QObject],
      slot: object,
      slotObj: Optional[QtPrivate.QSlotObjectBase],
      type: Qt.ConnectionType = Qt.ConnectionType.AutoConnection,
  ) -> QMetaObject.Connection:
    """
    Calls Qt's 'QMetaObject::Connection
    QScxmlStateMachine::connectToEventImpl(const QString &scxmlEventSpec,
    const QObject *receiver, void **slot, QtPrivate::QSlotObjectBase
    *slotObj, Qt::ConnectionType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#connectToEventImpl

    Parameters
    ----------

    scxmlEventSpec : str
      Passed on as it is: a QString is made of it for the call.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    slot : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    slotObj : Optional[QtPrivate.QSlotObjectBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : Qt.ConnectionType
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ConnectionType.AutoConnection.

    Returns
    -------

    QMetaObject.Connection
      A new cute QMetaObject::Connection around the copy Qt gave back. Python
      owns it.
    """
    #  QMetaObject::Connection QScxmlStateMachine::connectToEventImpl(const
    #      QString &scxmlEventSpec, const QObject *receiver, void **slot,
    #      QtPrivate::QSlotObjectBase *slotObj, Qt::ConnectionType type)
    slot = self._memoryOf(slot, ctypes.c_void_p, True)
    address = self.uglySide.call(
        'ritual_ZN18QScxmlStateMachine18connectToEventImplERK7QStringPK7QOb'
        'jectPPvPN9QtPrivate15QSlotObjectBaseEN2Qt14ConnectionTypeE',
        scxmlEventSpec, self._addressOf(receiver, 'QObject'), slot[0],
        self._addressOf(slotObj, 'QtPrivate::QSlotObjectBase'), type.value,
    )
    return QMetaObject.Connection._cuteOwning(address)

  def bindableDataModel(self) -> QBindable:
    """
    Gives the binding of the property 'dataModel', as Qt's
    'QBindable<QScxmlDataModel *> QScxmlStateMachine::bindableDataModel()'
    does; see 'QBindable'.
    """
    from ..QtCore import QBindable
    return QBindable(self, 'dataModel')

  def bindableInitialValues(self) -> QBindable:
    """
    Gives the binding of the property 'initialValues', as Qt's
    'QBindable<QVariantMap> QScxmlStateMachine::bindableInitialValues()'
    does; see 'QBindable'.
    """
    from ..QtCore import QBindable
    return QBindable(self, 'initialValues')

  def bindableInitialized(self) -> QBindable:
    """
    Gives the binding of the property 'initialized', as Qt's 'QBindable<bool>
    QScxmlStateMachine::bindableInitialized() const' does; see 'QBindable'.
    """
    from ..QtCore import QBindable
    return QBindable(self, 'initialized')

  def bindableInvokedServices(self) -> QBindable:
    """
    Gives the binding of the property 'invokedServices', as Qt's
    'QBindable<QList<QScxmlInvokableService *>>
    QScxmlStateMachine::bindableInvokedServices()' does; see 'QBindable'.
    """
    from ..QtCore import QBindable
    return QBindable(self, 'invokedServices')

  def bindableLoader(self) -> QBindable:
    """
    Gives the binding of the property 'loader', as Qt's
    'QBindable<QScxmlCompiler::Loader *>
    QScxmlStateMachine::bindableLoader()' does; see 'QBindable'.
    """
    from ..QtCore import QBindable
    return QBindable(self, 'loader')

  def bindableTableData(self) -> QBindable:
    """
    Gives the binding of the property 'tableData', as Qt's
    'QBindable<QScxmlTableData *> QScxmlStateMachine::bindableTableData()'
    does; see 'QBindable'.
    """
    from ..QtCore import QBindable
    return QBindable(self, 'tableData')

  @staticmethod
  @overload(QObject, str)
  @overload(NoneType, str)
  def onEntry(
      receiver: Optional[QObject],
      method: str,
  ) -> Callable[[bool], None]:
    """
    Gives a function that invokes a method of an object by its name when
    a state is entered, as Qt's 'std::function<void (bool)>
    QScxmlStateMachine::onEntry(const QObject *receiver, const char
    *method)': 'onEntry(receiver, "start")'. Written by hand, in Python
    as Qt's inline lines, on no ritual: a 'std::function' of C++ is a
    function of Python.

    The function given takes the bool Qt hands a function connected to a
    state, True as the state is entered and False as it is left. For
    True it has Qt invoke the method, as 'QMetaObject::invokeMethod(
    receiver, method)' does, with no arguments; for False it does
    nothing. Qt's own holds a QPointer to the receiver: once Qt has
    removed the receiver, and for None, nothing is invoked.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlstatemachine.html#onEntry

    Parameters
    ----------

    receiver : Optional[QObject]
      The object. The function given holds it.

    method : str
      The name of a method Qt can invoke: a slot or an invokable method
      taking nothing, as "start". For one Qt does not find, Qt says so
      on the console when the state is entered, as in C++.

    Returns
    -------

    Callable[[bool], None]
      The function.
    """
    from ..QtCore import QGenericArgument, QMetaObject

    def invokeOnEntry(isEnteringState: bool) -> None:
      """Invokes the method as a state is entered; see 'onEntry'."""
      if not isEnteringState or receiver is None:
        return
      if receiver.uglySide.isGone():
        return
      #  Qt's form of 'invokeMethod' taking no arguments is a template;
      #  the one of ten arguments, each left empty, invokes the same.
      QMetaObject.invokeMethod(
          receiver, method, *(QGenericArgument() for _ in range(10)))

    return invokeOnEntry

  @staticmethod
  @overload(QObject, object)
  @overload(NoneType, object)
  def onEntry(
      receiver: Optional[QObject],
      method: Callable,
  ) -> Callable[[bool], None]:
    """
    Gives a function that calls a function of the class of an object
    with that object when a state is entered, as Qt's template
    'std::function<void (bool)>
    QScxmlStateMachine::onEntry<PointerToMemberFunction>(const Object
    *receiver, PointerToMemberFunction method)': C++'s 'onEntry(timer,
    &QTimer::stop)' is 'onEntry(timer, QTimer.stop)'. Written by hand,
    in Python as Qt's inline lines, on no ritual.

    The function given takes the bool Qt hands a function connected to a
    state. For True it calls 'method(receiver)', as C++'s
    '(receiver->*method)()'; for False it does nothing. Qt's own holds a
    QPointer to the receiver: once Qt has removed the receiver, and for
    None, nothing is called.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#onEntry

    Parameters
    ----------

    receiver : Optional[QObject]
      The object. The function given holds it.

    method : Callable
      A function taking the object and nothing more, as a function of
      its class read through the class: 'QTimer.stop'.

    Returns
    -------

    Callable[[bool], None]
      The function.

    Raises
    ------

    TypeException
      'method' cannot be called.

    TypeError
      'method' does not take one argument, or is a function of a class
      'receiver' is not of, which the C++ compiler refuses.
    """
    QScxmlStateMachine._checkStateFunction(
        'onEntry', 'method', method, receiver)

    def callOnEntry(isEnteringState: bool) -> None:
      """Calls the method as a state is entered; see 'onEntry'."""
      if not isEnteringState or receiver is None:
        return
      if receiver.uglySide.isGone():
        return
      method(receiver)

    return callOnEntry

  @staticmethod
  @overload(object)
  def onEntry(functor: Callable) -> Callable[[bool], None]:
    """
    Gives a function that calls a function when a state is entered, as
    Qt's template 'std::function<void (bool)>
    QScxmlStateMachine::onEntry<Functor>(Functor functor)':
    'onEntry(lambda: print("entered"))'. Written by hand, in Python as
    Qt's inline lines, on no ritual.

    The function given takes the bool Qt hands a function connected to a
    state. For True it calls 'functor()'; for False it does nothing.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#onEntry

    Parameters
    ----------

    functor : Callable
      Any function of Python taking nothing. The function given holds
      it.

    Returns
    -------

    Callable[[bool], None]
      The function.

    Raises
    ------

    TypeException
      'functor' cannot be called.

    TypeError
      'functor' does not take no arguments, which the C++ compiler
      refuses.
    """
    QScxmlStateMachine._checkStateFunction(
        'onEntry', 'functor', functor, None)

    def runOnEntry(isEnteringState: bool) -> None:
      """Calls the functor as a state is entered; see 'onEntry'."""
      if isEnteringState:
        functor()

    return runOnEntry

  @staticmethod
  @overload(QObject, str)
  @overload(NoneType, str)
  def onExit(
      receiver: Optional[QObject],
      method: str,
  ) -> Callable[[bool], None]:
    """
    Gives a function that invokes a method of an object by its name when
    a state is left, as Qt's 'std::function<void (bool)>
    QScxmlStateMachine::onExit(const QObject *receiver, const char
    *method)': 'onExit(receiver, "stop")'. Written by hand, in Python as
    Qt's inline lines, on no ritual: a 'std::function' of C++ is a
    function of Python.

    The function given takes the bool Qt hands a function connected to a
    state, True as the state is entered and False as it is left. For
    False it has Qt invoke the method, as 'QMetaObject::invokeMethod(
    receiver, method)' does, with no arguments; for True it does
    nothing. Qt's own holds a QPointer to the receiver: once Qt has
    removed the receiver, and for None, nothing is invoked.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlstatemachine.html#onExit

    Parameters
    ----------

    receiver : Optional[QObject]
      The object. The function given holds it.

    method : str
      The name of a method Qt can invoke: a slot or an invokable method
      taking nothing, as "stop". For one Qt does not find, Qt says so on
      the console when the state is left, as in C++.

    Returns
    -------

    Callable[[bool], None]
      The function.
    """
    from ..QtCore import QGenericArgument, QMetaObject

    def invokeOnExit(isEnteringState: bool) -> None:
      """Invokes the method as a state is left; see 'onExit'."""
      if isEnteringState or receiver is None:
        return
      if receiver.uglySide.isGone():
        return
      #  Qt's form of 'invokeMethod' taking no arguments is a template;
      #  the one of ten arguments, each left empty, invokes the same.
      QMetaObject.invokeMethod(
          receiver, method, *(QGenericArgument() for _ in range(10)))

    return invokeOnExit

  @staticmethod
  @overload(QObject, object)
  @overload(NoneType, object)
  def onExit(
      receiver: Optional[QObject],
      method: Callable,
  ) -> Callable[[bool], None]:
    """
    Gives a function that calls a function of the class of an object
    with that object when a state is left, as Qt's template
    'std::function<void (bool)>
    QScxmlStateMachine::onExit<PointerToMemberFunction>(const Object
    *receiver, PointerToMemberFunction method)': C++'s 'onExit(timer,
    &QTimer::stop)' is 'onExit(timer, QTimer.stop)'. Written by hand, in
    Python as Qt's inline lines, on no ritual.

    The function given takes the bool Qt hands a function connected to a
    state. For False it calls 'method(receiver)', as C++'s
    '(receiver->*method)()'; for True it does nothing. Qt's own holds a
    QPointer to the receiver: once Qt has removed the receiver, and for
    None, nothing is called.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#onExit

    Parameters
    ----------

    receiver : Optional[QObject]
      The object. The function given holds it.

    method : Callable
      A function taking the object and nothing more, as a function of
      its class read through the class: 'QTimer.stop'.

    Returns
    -------

    Callable[[bool], None]
      The function.

    Raises
    ------

    TypeException
      'method' cannot be called.

    TypeError
      'method' does not take one argument, or is a function of a class
      'receiver' is not of, which the C++ compiler refuses.
    """
    QScxmlStateMachine._checkStateFunction(
        'onExit', 'method', method, receiver)

    def callOnExit(isEnteringState: bool) -> None:
      """Calls the method as a state is left; see 'onExit'."""
      if isEnteringState or receiver is None:
        return
      if receiver.uglySide.isGone():
        return
      method(receiver)

    return callOnExit

  @staticmethod
  @overload(object)
  def onExit(functor: Callable) -> Callable[[bool], None]:
    """
    Gives a function that calls a function when a state is left, as Qt's
    template 'std::function<void (bool)>
    QScxmlStateMachine::onExit<Functor>(Functor functor)':
    'onExit(lambda: print("left"))'. Written by hand, in Python as Qt's
    inline lines, on no ritual.

    The function given takes the bool Qt hands a function connected to a
    state. For False it calls 'functor()'; for True it does nothing.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstatemachine.html#onExit

    Parameters
    ----------

    functor : Callable
      Any function of Python taking nothing. The function given holds
      it.

    Returns
    -------

    Callable[[bool], None]
      The function.

    Raises
    ------

    TypeException
      'functor' cannot be called.

    TypeError
      'functor' does not take no arguments, which the C++ compiler
      refuses.
    """
    QScxmlStateMachine._checkStateFunction(
        'onExit', 'functor', functor, None)

    def runOnExit(isEnteringState: bool) -> None:
      """Calls the functor as a state is left; see 'onExit'."""
      if not isEnteringState:
        functor()

    return runOnExit

  @staticmethod
  def _checkStateFunction(
      taker: str,
      name: str,
      function: Any,
      receiver: Any,
  ) -> None:
    """
    Refuses, for 'onEntry' and 'onExit', a function that cannot be called
    as C++ calls it, as the C++ compiler refuses it: a 'functor' with
    nothing, a 'method' with its object and nothing more. A function
    Python cannot read the parameters of is taken as it is. Written by
    hand.

    A 'method' that is a function of a class, read through the class as
    'QTimer.stop', takes for the receiver an object of that class, as
    C++'s 'const Object *receiver' does: a function of the cute QTimer
    called with another object would run Qt's QTimer::stop on what is no
    QTimer. The class is the one the module of the function names by its
    '__qualname__'; where none is found, as for a function made inside
    another, the function is taken as it is. The receiver None is taken,
    as C++ takes 'nullptr'. 'receiver' is None for a 'functor'.

    Raises
    ------

    TypeException
      'function' cannot be called.

    TypeError
      'function' does not take what C++ calls it with, or is a function
      of a class 'receiver' is not of.
    """
    import inspect
    import sys
    from collections.abc import Callable
    from worktoy.waitaminute import TypeException
    if not callable(function):
      raise TypeException(name, function, Callable)
    owner = getattr(function, '__objclass__', None)
    path = str(getattr(function, '__qualname__', '')).split('.')[:-1]
    if owner is None and path and '<locals>' not in path:
      owner = sys.modules.get(str(getattr(function, '__module__', '')))
      for part in path:
        owner = getattr(owner, part, None)
    if getattr(function, '__self__', None) is not None:
      #  A bound method, as 'given.append', has its object already.
      owner = None
    if isinstance(owner, type) and receiver is not None:
      if not isinstance(receiver, owner):
        infoSpec = """Qt's 'QScxmlStateMachine::%s' calls the %s with
        the receiver, and %r is a function of '%s', which a '%s' is
        not."""
        info = infoSpec % (
            taker, name, function, owner.__name__,
            type(receiver).__name__)
        raise TypeError(' '.join(info.split()))
    try:
      signature = inspect.signature(function)
    except (TypeError, ValueError):
      return
    handed = (None,) if name == 'method' else ()
    try:
      signature.bind(*handed)
    except TypeError as typeError:
      infoSpec = """Qt's 'QScxmlStateMachine::%s' calls the %s with %s,
      which %r does not take: %s."""
      given = 'the receiver and nothing more' if handed else 'nothing'
      info = infoSpec % (taker, name, given, function, typeError)
      raise TypeError(' '.join(info.split())) from typeError
