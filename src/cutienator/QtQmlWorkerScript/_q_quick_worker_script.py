"""
QQuickWorkerScript binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlWorkerScript/6.12.0/QtQmlWorkerScript/private/qquickworkerscript_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickWorkerScript to be private: it declares the class in a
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
from ..QtQml import QQmlParserStatus

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QEvent, QMetaObject, QUrl
  from ..QtQml import QJSValue, QQmlV4Function
  from . import QQuickWorkerScriptEngine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QJSValue = WAIT['QJSValue']
  QQmlV4Function = WAIT['QQmlV4Function']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickWorkerScript(QObject, QQmlParserStatus):
  """
  The cute side of Qt's QQuickWorkerScript: a plain Python object standing in
  front of one C++ QQuickWorkerScript.

  It is built on the cute 'QObject', as Qt's QQuickWorkerScript is built on
  Qt's QObject, and has everything that class has. It is built on the cute
  'QQmlParserStatus' as well, as Qt's QQuickWorkerScript is built on Qt's
  QQmlParserStatus too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickWorkerScript that has a ritual and that Python
  can call so far, 13 names in all: 'metaObject', 'tr', 'source',
  'setSource', 'ready', 'sendMessage', 'sourceChanged', 'readyChanged',
  'message', 'classBegin', 'componentComplete', 'event', 'engine'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickWorkerScript that Python can read are attributes, 5 in all:
  'm_source', 'm_engine', 'm_scriptId', 'm_componentComplete', 'm_ready'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickWorkerScript::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQuickWorkerScript::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuickWorkerScript::~QQuickWorkerScript()': the destructor: Python
    never removes a C++ QQuickWorkerScript.

  What has no ritual
  ------------------

  6 of the 23 functions Qt declares: 4 forbidden; 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickWorkerScript is created at the first use, not by
    'QQuickWorkerScript(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickWorkerScript.
  - Qt tells when it has removed the C++ QQuickWorkerScript. Every call on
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
    Calls Qt's 'QString QQuickWorkerScript::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickworkerscript.html#tr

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
    #  QString QQuickWorkerScript::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQmlWorkerScript', 'ritual_ZN18QQuickWorkerScript2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickWorkerScript'
  #  The signals Qt declares in QQuickWorkerScript, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('sourceChanged', 'readyChanged', 'message')

  #  Qt's QQuickWorkerScript is built on more than one class. The part of a
  #  C++ QQuickWorkerScript that belongs to a class after the first begins
  #  somewhere inside the object, and the ritual named for that class gives
  #  where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QQmlParserStatus': 'ritual_cast_QQuickWorkerScript_QQmlParserStatus',
  }

  #  What C++ makes a QQuickWorkerScript of, unasked, where a
  #  QQuickWorkerScript is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQuickWorkerScript is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ QQuickWorkerScript Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickWorkerScript'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickWorkerScript, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_source = Field()
  m_engine = Field()
  m_scriptId = Field()
  m_componentComplete = Field()
  m_ready = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.GET
  def _getM_source(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQuickWorkerScript::m_source' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQuickWorkerScript. It keeps this object alive while it is
    held.
    """
    #  reads the data member QUrl QQuickWorkerScript::m_source
    address = self.uglySide.call('ritual_get_18QQuickWorkerScript8m_source')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_engine.GET
  def _getM_engine(self) -> Optional[QQuickWorkerScriptEngine]:
    """
    Reads Qt's data member 'QQuickWorkerScriptEngine *
    QQuickWorkerScript::m_engine'.
    """
    #  reads the data member QQuickWorkerScriptEngine *
    #      QQuickWorkerScript::m_engine
    address = self.uglySide.call('ritual_get_18QQuickWorkerScript8m_engine')
    from . import QQuickWorkerScriptEngine
    return QQuickWorkerScriptEngine._cuteAt(address)

  @m_scriptId.GET
  def _getM_scriptId(self) -> int:
    """
    Reads Qt's data member 'int QQuickWorkerScript::m_scriptId'.
    """
    #  reads the data member int QQuickWorkerScript::m_scriptId
    return self.uglySide.call('ritual_get_18QQuickWorkerScript10m_scriptId')

  @m_componentComplete.GET
  def _getM_componentComplete(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickWorkerScript::m_componentComplete'.
    """
    #  reads the data member bool QQuickWorkerScript::m_componentComplete
    return self.uglySide.call(
        'ritual_get_18QQuickWorkerScript19m_componentComplete',
    )

  @m_ready.GET
  def _getM_ready(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickWorkerScript::m_ready'.
    """
    #  reads the data member bool QQuickWorkerScript::m_ready
    return self.uglySide.call('ritual_get_18QQuickWorkerScript7m_ready')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickWorkerScript::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickworkerscript.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickWorkerScript::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18QQuickWorkerScript10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def source(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQuickWorkerScript::source() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickworkerscript.html#source

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQuickWorkerScript::source() const
    address = self.uglySide.call('ritual_ZNK18QQuickWorkerScript6sourceEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def ready(self) -> bool:
    """
    Calls Qt's 'bool QQuickWorkerScript::ready() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickworkerscript.html#ready
    """
    #  bool QQuickWorkerScript::ready() const
    return self.uglySide.call('ritual_ZNK18QQuickWorkerScript5readyEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.SET
  def _setM_source(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQuickWorkerScript::m_source'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_source', value, QUrl)
    #  writes the data member QUrl QQuickWorkerScript::m_source
    self.uglySide.call(
        'ritual_set_18QQuickWorkerScript8m_source', self._valueOf(value),
    )

  @m_engine.SET
  def _setM_engine(self, value: QQuickWorkerScriptEngine) -> None:
    """
    Writes Qt's data member 'QQuickWorkerScriptEngine *
    QQuickWorkerScript::m_engine'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickWorkerScriptEngine
    if not isinstance(value, (QQuickWorkerScriptEngine, NoneType)):
      raise TypeException(
          'm_engine', value, QQuickWorkerScriptEngine, NoneType)
    #  writes the data member QQuickWorkerScriptEngine *
    #      QQuickWorkerScript::m_engine
    self.uglySide.call(
        'ritual_set_18QQuickWorkerScript8m_engine', self._addressOf(value),
    )

  @m_scriptId.SET
  def _setM_scriptId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickWorkerScript::m_scriptId'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_scriptId', value, int)
    #  writes the data member int QQuickWorkerScript::m_scriptId
    self.uglySide.call('ritual_set_18QQuickWorkerScript10m_scriptId', value)

  @m_componentComplete.SET
  def _setM_componentComplete(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickWorkerScript::m_componentComplete'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_componentComplete', value, bool)
    #  writes the data member bool QQuickWorkerScript::m_componentComplete
    self.uglySide.call(
        'ritual_set_18QQuickWorkerScript19m_componentComplete', value,
    )

  @m_ready.SET
  def _setM_ready(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickWorkerScript::m_ready'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_ready', value, bool)
    #  writes the data member bool QQuickWorkerScript::m_ready
    self.uglySide.call('ritual_set_18QQuickWorkerScript7m_ready', value)

  @overload(QUrl)
  def setSource(self, source: QUrl) -> None:
    """
    Calls Qt's 'void QQuickWorkerScript::setSource(const QUrl &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickworkerscript.html#setSource

    Parameters
    ----------

    source : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQuickWorkerScript::setSource(const QUrl &a0)
    self.uglySide.call(
        'ritual_ZN18QQuickWorkerScript9setSourceERK4QUrl',
        self._valueOf(source),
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuickWorkerScript::QQuickWorkerScript(QObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickworkerscript.html#QQuickWorkerScript

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickWorkerScript::QQuickWorkerScript(QObject *parent)
    self._noteCreation(QQuickWorkerScript, lambda: Rituals.callFrom(
        'QtQmlWorkerScript', 'ritual_ZN18QQuickWorkerScriptC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  @overload(QQmlV4Function)
  @overload(NoneType)
  def sendMessage(self, args: Optional[QQmlV4Function]) -> None:
    """
    Calls Qt's 'void QQuickWorkerScript::sendMessage(QQmlV4FunctionPtr a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickworkerscript.html#sendMessage

    Parameters
    ----------

    args : Optional[QQmlV4Function]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickWorkerScript::sendMessage(QQmlV4FunctionPtr a0)
    self.uglySide.call(
        'ritual_ZN18QQuickWorkerScript11sendMessageEP14QQmlV4Function',
        self._addressOf(args),
    )

  def sourceChanged(self) -> None:
    """
    Calls Qt's 'void QQuickWorkerScript::sourceChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickworkerscript.html#sourceChanged
    """
    #  void QQuickWorkerScript::sourceChanged()
    self.uglySide.call('ritual_ZN18QQuickWorkerScript13sourceChangedEv')

  def readyChanged(self) -> None:
    """
    Calls Qt's 'void QQuickWorkerScript::readyChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickworkerscript.html#readyChanged
    """
    #  void QQuickWorkerScript::readyChanged()
    self.uglySide.call('ritual_ZN18QQuickWorkerScript12readyChangedEv')

  @overload(QJSValue)
  def message(self, messageObject: QJSValue) -> None:
    """
    Calls Qt's 'void QQuickWorkerScript::message(const QJSValue
    &messageObject)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickworkerscript.html#message

    Parameters
    ----------

    messageObject : QJSValue
      Passed on as a value: Qt reads the C++ QJSValue, which stays Python's
      own.
    """
    #  void QQuickWorkerScript::message(const QJSValue &messageObject)
    self.uglySide.call(
        'ritual_ZN18QQuickWorkerScript7messageERK8QJSValue',
        self._valueOf(messageObject),
    )

  def classBegin(self) -> None:
    """
    Calls Qt's 'void QQuickWorkerScript::classBegin()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickworkerscript.html#classBegin
    """
    #  void QQuickWorkerScript::classBegin()
    ritual = 'ritual_ZN18QQuickWorkerScript10classBeginEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QQuickWorkerScript10classBeginEv'
    self.uglySide.call(ritual)

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuickWorkerScript::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickworkerscript.html#componentComplete
    """
    #  void QQuickWorkerScript::componentComplete()
    ritual = 'ritual_ZN18QQuickWorkerScript17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QQuickWorkerScript17componentCompleteEv'
    self.uglySide.call(ritual)

  @overload(QEvent)
  @overload(NoneType)
  def event(self, event: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QQuickWorkerScript::event(QEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickworkerscript.html#event

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickWorkerScript::event(QEvent *a0)
    ritual = 'ritual_ZN18QQuickWorkerScript5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QQuickWorkerScript5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(event))

  def engine(self) -> Optional[QQuickWorkerScriptEngine]:
    """
    Calls Qt's 'QQuickWorkerScriptEngine *QQuickWorkerScript::engine()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickworkerscript.html#engine

    Returns
    -------

    Optional[QQuickWorkerScriptEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickWorkerScriptEngine *QQuickWorkerScript::engine()
    address = self.uglySide.call('ritual_ZN18QQuickWorkerScript6engineEv')
    from . import QQuickWorkerScriptEngine
    return QQuickWorkerScriptEngine._cuteAt(address)
