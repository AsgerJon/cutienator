"""
QQuickWorkerScriptEngine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlWorkerScript/6.12.0/QtQmlWorkerScript/private/qquickworkerscript_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickWorkerScriptEngine to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import WAIT
from ..QtCore import QThread

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from . import QQuickWorkerScript
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickWorkerScript = WAIT['QQuickWorkerScript']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickWorkerScriptEngine(QThread):
  """
  The cute side of Qt's QQuickWorkerScriptEngine: a plain Python object
  standing in front of one C++ QQuickWorkerScriptEngine.

  It is built on the cute 'QThread', as Qt's QQuickWorkerScriptEngine is
  built on Qt's QThread, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickWorkerScriptEngine that has a ritual and that
  Python can call so far, 3 names in all: 'metaObject',
  'registerWorkerScript', 'run'. None can be made from Python: one comes out
  of a function of another class that gives one back. The data members of
  Qt's QQuickWorkerScriptEngine that Python can read are attributes, 1 in
  all: 'd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickWorkerScriptEngine::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQuickWorkerScriptEngine::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuickWorkerScriptEngine::~QQuickWorkerScriptEngine()': the
    destructor: Python never removes a C++ QQuickWorkerScriptEngine.
  - Qt's 'writes the data member QQuickWorkerScriptEnginePrivate *
    QQuickWorkerScriptEngine::d': a data member of a type Python has no way
    to hand over yet.

  What has no ritual
  ------------------

  7 of the 13 functions Qt declares: 3 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 2 not a gap;
  2 leans on 'QQuickWorkerScriptEngine.

  What to expect
  --------------

  - The C++ QQuickWorkerScriptEngine is created at the first use, not by
    'QQuickWorkerScriptEngine(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickWorkerScriptEngine.
  - Qt tells when it has removed the C++ QQuickWorkerScriptEngine. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickWorkerScriptEngine that has no cute function yet,
    '__init__', 'executeUrl', 'removeWorkerScript', 'sendMessage', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickWorkerScriptEngine'

  #  A C++ QQuickWorkerScriptEngine Python makes is of a C++ class of ours,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickWorkerScriptEngine'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickWorkerScriptEngine, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQuickWorkerScriptEnginePrivate *
    QQuickWorkerScriptEngine::d'.
    """
    #  reads the data member QQuickWorkerScriptEnginePrivate *
    #      QQuickWorkerScriptEngine::d
    return self.uglySide.call('ritual_get_24QQuickWorkerScriptEngine1d')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickWorkerScriptEngine::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickworkerscriptengine.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickWorkerScriptEngine::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickWorkerScriptEngine10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QQuickWorkerScriptEngine::QQuickWorkerScriptEngine(QQmlEngine
    *parent)': leans on
    'QQuickWorkerScriptEngine::qt_metacall(QMetaObject::Call, int, void**)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickWorkerScriptEngine.__init__' has no cute function yet. Qt's "
        "'QQuickWorkerScriptEngine::QQuickWorkerScriptEngine(QQmlEngine "
        "*parent)': leans on "
        "'QQuickWorkerScriptEngine::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  @overload(QQuickWorkerScript)
  @overload(NoneType)
  def registerWorkerScript(self, owner: Optional[QQuickWorkerScript]) -> int:
    """
    Calls Qt's 'int
    QQuickWorkerScriptEngine::registerWorkerScript(QQuickWorkerScript *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickworkerscriptengine.html#registerWorkerScript

    Parameters
    ----------

    owner : Optional[QQuickWorkerScript]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int QQuickWorkerScriptEngine::registerWorkerScript(QQuickWorkerScript
    #      *a0)
    return self.uglySide.call(
        'ritual_ZN24QQuickWorkerScriptEngine20registerWorkerScriptEP18QQuic'
        'kWorkerScript',
        self._addressOf(owner),
    )

  def run(self) -> None:
    """
    Calls Qt's 'void QQuickWorkerScriptEngine::run()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickworkerscriptengine.html#run
    """
    #  void QQuickWorkerScriptEngine::run()
    ritual = 'ritual_ZN24QQuickWorkerScriptEngine3runEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QQuickWorkerScriptEngine3runEv'
    self.uglySide.call(ritual)

  @staticmethod
  def executeUrl(*__, **_) -> Never:
    """
    Qt's 'void QQuickWorkerScriptEngine::executeUrl(int a0, const QUrl &a1)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: cannot initialize a parameter of type
    'QEvent *' with an rvalue of type 'WorkerLoadEvent *'.
    """
    raise NotImplementedError(
        "'QQuickWorkerScriptEngine.executeUrl' has no cute function yet. "
        "Qt's 'void QQuickWorkerScriptEngine::executeUrl(int a0, const QUrl "
        "&a1)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: cannot initialize a "
        "parameter of type 'QEvent *' with an rvalue of type "
        "'WorkerLoadEvent *'.")

  @staticmethod
  def removeWorkerScript(*__, **_) -> Never:
    """
    Qt's 'void QQuickWorkerScriptEngine::removeWorkerScript(int a0)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier
    'workerScriptExtension'.
    """
    raise NotImplementedError(
        "'QQuickWorkerScriptEngine.removeWorkerScript' has no cute function "
        "yet. Qt's 'void QQuickWorkerScriptEngine::removeWorkerScript(int "
        "a0)': Qt's library has no name for it, and its code in Qt's source "
        "does not compile apart from its file: use of undeclared identifier "
        "'workerScriptExtension'.")

  @staticmethod
  def sendMessage(*__, **_) -> Never:
    """
    Qt's 'void QQuickWorkerScriptEngine::sendMessage(int a0, const QByteArray
    &a1)': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: cannot initialize a parameter of type
    'QEvent *' with an rvalue of type 'WorkerDataEvent *'.
    """
    raise NotImplementedError(
        "'QQuickWorkerScriptEngine.sendMessage' has no cute function yet. "
        "Qt's 'void QQuickWorkerScriptEngine::sendMessage(int a0, const "
        "QByteArray &a1)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: cannot "
        "initialize a parameter of type 'QEvent *' with an rvalue of type "
        "'WorkerDataEvent *'.")
