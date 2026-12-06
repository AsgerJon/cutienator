"""
QJSEngine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/qjsengine.h, Qt 6.12.0. Changes made here are lost, save
#  '_castFrom', '_findSource', '_findTargetType', '_refuseWide',
#  '_takeFrom', 'coerceValue', 'fromManagedValue', 'fromPrimitiveValue',
#  'fromScriptValue', 'fromVariant', 'toManagedValue', 'toPrimitiveValue',
#  'toScriptValue', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from . import QJSValue, QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional, Tuple

  from ..QtCore import QDate, QDateTime, QMetaObject, QMetaType, QVariant
  from . import QJSEnginePrivate, QJSManagedValue, QJSPrimitiveValue
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDateTime = WAIT['QDateTime']
  QJSEnginePrivate = WAIT['QJSEnginePrivate']
  QJSManagedValue = WAIT['QJSManagedValue']
  QJSPrimitiveValue = WAIT['QJSPrimitiveValue']
  QMetaObject = WAIT['QMetaObject']
  QMetaType = WAIT['QMetaType']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QJSEngine(QObject):
  """
  The cute side of Qt's QJSEngine: a plain Python object standing in front of
  one C++ QJSEngine.

  It is built on the cute 'QObject', as Qt's QJSEngine is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QJSEngine that has a ritual and that Python can call
  so far, 38 names in all: 'metaObject', 'tr', 'globalObject', 'evaluate',
  'importModule', 'registerModule', 'newObject', 'newSymbol', 'newArray',
  'newQObject', 'newQMetaObject', 'newErrorObject', 'collectGarbage',
  'setObjectOwnership', 'objectOwnership', 'installExtensions',
  'setInterrupted', 'isInterrupted', 'handle', 'throwError', 'hasError',
  'catchError', 'uiLanguage', 'setUiLanguage', 'uiLanguageChanged',
  'createPrimitive', 'create', 'convertPrimitive', 'convertManaged',
  'convertV2', 'convertString', 'convertVariant', 'convertMetaType',
  'convertQObjectToString', 'convertDateTimeToString',
  'convertDateTimeToNumber', 'convertDateTimeToDate', 'd_func'. It can be
  made from Python, in 3 ways; see '__init__'. The data members of Qt's
  QJSEngine that Python can read are attributes, 1 in all: 'm_v4Engine'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QJSEngine::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QJSEngine::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QJSEngine::~QJSEngine()': the destructor: Python never removes a
    C++ QJSEngine.
  - Qt's 'QJSManagedValue QJSEngine::createManaged(QMetaType type, const void
    *ptr)': gives a type Python has no way to take yet.
  - Qt's 'const QJSEnginePrivate *QJSEngine::d_func() const': takes in Python
    what 'QJSEnginePrivate *QJSEngine::d_func()' takes.

  What has no ritual
  ------------------

  13 of the 62 functions Qt declares: 9 a template; 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QJSEngine is created at the first use, not by 'QJSEngine(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QJSEngine.
  - Qt tells when it has removed the C++ QJSEngine. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Each name of Qt's QJSEngine that has no cute function yet,
    'createManaged', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  - Qt's templates choosing a type at the call, 'fromManagedValue',
    'fromPrimitiveValue', 'fromScriptValue', 'fromVariant', are written by
    hand: the type is an argument, as 'fromScriptValue<QColor>(v)' is
    'fromScriptValue(v, QColor)'.
  - Qt's templates taking the type from the argument, 'toManagedValue',
    'toPrimitiveValue', 'toScriptValue', are written by hand: the type is
    that of the value given, as C++ takes it, so 'toScriptValue(5)' is
    'toScriptValue<int>(5)'. 'coerceValue' takes the type it gives as an
    argument besides: 'coerceValue<QDate, QString>(d)' is
    'coerceValue(d, str)'.
  """

  #  The enums Qt writes inside QJSEngine, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Extension(CuteFlags, number='unsigned int'):
    """
    The flags enum 'QJSEngine::Extension' of Qt, with the 4 names Qt gives in
    it. Qt names the type of its combinations 'QJSEngine::Extensions'.
    """

    TranslationExtension = 0x1
    ConsoleExtension = 0x2
    GarbageCollectionExtension = 0x4
    AllExtensions = 0xffffffff

  Extensions = Extension

  class ObjectOwnership(CuteNum):
    """
    The enum 'QJSEngine::ObjectOwnership' of Qt, with the 2 names Qt gives in
    it.
    """

    CppOwnership = Kee[int](0)
    JavaScriptOwnership = Kee[int](1)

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
    Calls Qt's 'QString QJSEngine::tr(const char *s, const char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#tr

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
    #  QString QJSEngine::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN9QJSEngine2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QObject, ObjectOwnership)
  @overload(NoneType, ObjectOwnership)
  def setObjectOwnership(
      object: Optional[QObject],
      ownership: ObjectOwnership,
  ) -> None:
    """
    Calls Qt's 'void QJSEngine::setObjectOwnership(QObject *a0,
    ObjectOwnership a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#setObjectOwnership

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    ownership : ObjectOwnership
      Passed on as its number.
    """
    #  void QJSEngine::setObjectOwnership(QObject *a0, ObjectOwnership a1)
    Rituals.callFrom(
        'QtQml',
        'ritual_ZN9QJSEngine18setObjectOwnershipEP7QObjectNS_15ObjectOwners'
        'hipE',
        CuteMixin._addressOf(object, 'QObject'), ownership.value,
    )

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  def objectOwnership(object: Optional[QObject]) -> ObjectOwnership:
    """
    Calls Qt's 'ObjectOwnership QJSEngine::objectOwnership(QObject *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#objectOwnership

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    ObjectOwnership
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ObjectOwnership(number)'
      gives.
    """
    #  ObjectOwnership QJSEngine::objectOwnership(QObject *a0)
    return QJSEngine.ObjectOwnership(Rituals.callFrom(
        'QtQml', 'ritual_ZN9QJSEngine15objectOwnershipEP7QObject',
        CuteMixin._addressOf(object, 'QObject'),
    ))

  @staticmethod
  @overload(QJSPrimitiveValue, QMetaType, object)
  def convertPrimitive(
      value: QJSPrimitiveValue,
      type: QMetaType,
      ptr: object,
  ) -> bool:
    """
    Calls Qt's 'bool QJSEngine::convertPrimitive(const QJSPrimitiveValue
    &value, QMetaType type, void *ptr)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#convertPrimitive

    Parameters
    ----------

    value : QJSPrimitiveValue
      Passed on as a value: Qt reads the C++ QJSPrimitiveValue, which stays
      Python's own.

    type : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    ptr : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QJSEngine::convertPrimitive(const QJSPrimitiveValue &value,
    #      QMetaType type, void *ptr)
    ptr = CuteMixin._memoryOf(ptr, None, True)
    return Rituals.callFrom(
        'QtQml',
        'ritual_ZN9QJSEngine16convertPrimitiveERK17QJSPrimitiveValue9QMetaT'
        'ypePv',
        CuteMixin._valueOf(value), CuteMixin._valueOf(type), ptr[0],
    )

  @staticmethod
  @overload(QJSManagedValue, int, object)
  def convertManaged(value: QJSManagedValue, type: int, ptr: object) -> bool:
    """
    Calls Qt's 'bool QJSEngine::convertManaged(const QJSManagedValue &value,
    int type, void *ptr)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#convertManaged

    Parameters
    ----------

    value : QJSManagedValue
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    type : int
      Passed on as it is.

    ptr : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QJSEngine::convertManaged(const QJSManagedValue &value, int type,
    #      void *ptr)
    ptr = CuteMixin._memoryOf(ptr, None, True)
    return Rituals.callFrom(
        'QtQml',
        'ritual_ZN9QJSEngine14convertManagedERK15QJSManagedValueiPv',
        CuteMixin._addressOf(value), type, ptr[0],
    )

  @staticmethod
  @overload(QJSManagedValue, QMetaType, object)
  def convertManaged(
      value: QJSManagedValue,
      type: QMetaType,
      ptr: object,
  ) -> bool:
    """
    Calls Qt's 'bool QJSEngine::convertManaged(const QJSManagedValue &value,
    QMetaType type, void *ptr)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#convertManaged

    Parameters
    ----------

    value : QJSManagedValue
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    type : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    ptr : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QJSEngine::convertManaged(const QJSManagedValue &value, QMetaType
    #      type, void *ptr)
    ptr = CuteMixin._memoryOf(ptr, None, True)
    return Rituals.callFrom(
        'QtQml',
        'ritual_ZN9QJSEngine14convertManagedERK15QJSManagedValue9QMetaTypeP'
        'v',
        CuteMixin._addressOf(value), CuteMixin._valueOf(type), ptr[0],
    )

  @staticmethod
  @overload(QJSValue, QMetaType, object)
  def convertV2(value: QJSValue, metaType: QMetaType, ptr: object) -> bool:
    """
    Calls Qt's 'bool QJSEngine::convertV2(const QJSValue &value, QMetaType
    metaType, void *ptr)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#convertV2

    Parameters
    ----------

    value : QJSValue
      Passed on as a value: Qt reads the C++ QJSValue, which stays Python's
      own.

    metaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    ptr : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QJSEngine::convertV2(const QJSValue &value, QMetaType metaType,
    #      void *ptr)
    ptr = CuteMixin._memoryOf(ptr, None, True)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN9QJSEngine9convertV2ERK8QJSValue9QMetaTypePv',
        CuteMixin._valueOf(value), CuteMixin._valueOf(metaType), ptr[0],
    )

  @staticmethod
  @overload(str, QMetaType, object)
  def convertString(string: str, metaType: QMetaType, ptr: object) -> bool:
    """
    Calls Qt's 'bool QJSEngine::convertString(const QString &string,
    QMetaType metaType, void *ptr)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#convertString

    Parameters
    ----------

    string : str
      Passed on as it is: a QString is made of it for the call.

    metaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    ptr : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QJSEngine::convertString(const QString &string, QMetaType
    #      metaType, void *ptr)
    ptr = CuteMixin._memoryOf(ptr, None, True)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN9QJSEngine13convertStringERK7QString9QMetaTypePv',
        string, CuteMixin._valueOf(metaType), ptr[0],
    )

  @staticmethod
  @overload(QDateTime)
  def convertDateTimeToDate(dateTime: QDateTime) -> QDate:
    """
    Calls Qt's 'QDate QJSEngine::convertDateTimeToDate(const QDateTime
    &dateTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsengine.html#convertDateTimeToDate

    Parameters
    ----------

    dateTime : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.

    Returns
    -------

    QDate
      A new cute QDate around the copy Qt gave back. Python owns it.
    """
    #  QDate QJSEngine::convertDateTimeToDate(const QDateTime &dateTime)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN9QJSEngine21convertDateTimeToDateERK9QDateTime',
        CuteMixin._valueOf(dateTime),
    )
    from ..QtCore import QDate
    return QDate._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QJSEngine'

  #  The number of Qt's meta-type 'QObject *', in which the readers have
  #  Qt write a QObject (by hand, 2026-12-06).
  __qobject_star__ = 39
  #  The signals Qt declares in QJSEngine, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = ('uiLanguageChanged',)

  #  What C++ makes a QJSEngine of, unasked, where a QJSEngine is taken: the
  #  one argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QJSEngine is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QJSEnginePrivate',)

  #  A C++ QJSEngine Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QJSEngine'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QJSEngine, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_v4Engine = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_v4Engine.GET
  def _getM_v4Engine(self) -> Optional[QV4.ExecutionEngine]:
    """
    Reads Qt's data member 'QV4::ExecutionEngine * QJSEngine::m_v4Engine'.
    """
    #  reads the data member QV4::ExecutionEngine * QJSEngine::m_v4Engine
    address = self.uglySide.call('ritual_get_9QJSEngine10m_v4Engine')
    return QV4.ExecutionEngine._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QJSEngine::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QJSEngine::metaObject() const
    address = self.uglySide.call('ritual_ZNK9QJSEngine10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def globalObject(self) -> QJSValue:
    """
    Calls Qt's 'QJSValue QJSEngine::globalObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#globalObject

    Returns
    -------

    QJSValue
      A new cute QJSValue around the copy Qt gave back. Python owns it.
    """
    #  QJSValue QJSEngine::globalObject() const
    address = self.uglySide.call('ritual_ZNK9QJSEngine12globalObjectEv')
    return QJSValue._cuteOwning(address)

  def isInterrupted(self) -> bool:
    """
    Calls Qt's 'bool QJSEngine::isInterrupted() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#isInterrupted
    """
    #  bool QJSEngine::isInterrupted() const
    return self.uglySide.call('ritual_ZNK9QJSEngine13isInterruptedEv')

  def handle(self) -> Optional[QV4.ExecutionEngine]:
    """
    Calls Qt's 'QV4::ExecutionEngine *QJSEngine::handle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#handle

    Returns
    -------

    Optional[QV4.ExecutionEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QV4::ExecutionEngine *QJSEngine::handle() const
    address = self.uglySide.call('ritual_ZNK9QJSEngine6handleEv')
    return QV4.ExecutionEngine._cuteAt(address)

  def hasError(self) -> bool:
    """
    Calls Qt's 'bool QJSEngine::hasError() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#hasError
    """
    #  bool QJSEngine::hasError() const
    return self.uglySide.call('ritual_ZNK9QJSEngine8hasErrorEv')

  def uiLanguage(self) -> str:
    """
    Calls Qt's 'QString QJSEngine::uiLanguage() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#uiLanguage

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QJSEngine::uiLanguage() const
    return self.uglySide.call('ritual_ZNK9QJSEngine10uiLanguageEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_v4Engine.SET
  def _setM_v4Engine(self, value: QV4.ExecutionEngine) -> None:
    """
    Writes Qt's data member 'QV4::ExecutionEngine * QJSEngine::m_v4Engine'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.ExecutionEngine, NoneType)):
      raise TypeException('m_v4Engine', value, QV4.ExecutionEngine, NoneType)
    #  writes the data member QV4::ExecutionEngine * QJSEngine::m_v4Engine
    self.uglySide.call(
        'ritual_set_9QJSEngine10m_v4Engine', self._addressOf(value),
    )

  @overload(bool)
  def setInterrupted(self, interrupted: bool) -> None:
    """
    Calls Qt's 'void QJSEngine::setInterrupted(bool interrupted)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#setInterrupted

    Parameters
    ----------

    interrupted : bool
      Passed on as it is.
    """
    #  void QJSEngine::setInterrupted(bool interrupted)
    self.uglySide.call('ritual_ZN9QJSEngine14setInterruptedEb', interrupted)

  @overload(str)
  def setUiLanguage(self, language: str) -> None:
    """
    Calls Qt's 'void QJSEngine::setUiLanguage(const QString &language)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#setUiLanguage

    Parameters
    ----------

    language : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QJSEngine::setUiLanguage(const QString &language)
    self.uglySide.call(
        'ritual_ZN9QJSEngine13setUiLanguageERK7QString', language,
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
    Notes what was given, for Qt's 'QJSEngine::QJSEngine()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#QJSEngine
    """
    #  QJSEngine::QJSEngine()
    self._noteCreation(QJSEngine, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN9QJSEngineC1Ev',
    ))

  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject]) -> None:
    """
    Notes what was given, for Qt's 'QJSEngine::QJSEngine(QObject *parent)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#QJSEngine

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QJSEngine::QJSEngine(QObject *parent)
    self._noteCreation(QJSEngine, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN9QJSEngineC1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(QJSEnginePrivate)
  @overload(QJSEnginePrivate, QObject)
  @overload(QJSEnginePrivate, NoneType)
  def __init__(
      self,
      dd: QJSEnginePrivate,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QJSEngine::QJSEngine(QJSEnginePrivate
    &dd, QObject *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#QJSEngine

    Parameters
    ----------

    dd : QJSEnginePrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QJSEngine::QJSEngine(QJSEnginePrivate &dd, QObject *parent)
    self._noteCreation(QJSEngine, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN9QJSEngineC1ER16QJSEnginePrivateP7QObject',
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

  @overload(str)
  @overload(str, str)
  @overload(str, str, int)
  @overload(str, str, int, int)
  @overload(str, str, int, NoneType)
  def evaluate(
      self,
      program: str,
      fileName: str = '',
      lineNumber: int = 1,
      exceptionStackTrace: Optional[int] = None,
  ) -> QJSValue:
    """
    Calls Qt's 'QJSValue QJSEngine::evaluate(const QString &program, const
    QString &fileName, int lineNumber, QStringList *exceptionStackTrace)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#evaluate

    Parameters
    ----------

    program : str
      Passed on as it is: a QString is made of it for the call.

    fileName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    lineNumber : int
      Passed on as it is. May be left out, as in Qt: it is then 1.

    exceptionStackTrace : Optional[int]
      The address of a 'QStringList', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.
      May be left out, as in Qt: it is then None.

    Returns
    -------

    QJSValue
      A new cute QJSValue around the copy Qt gave back. Python owns it.
    """
    #  QJSValue QJSEngine::evaluate(const QString &program, const QString
    #      &fileName, int lineNumber, QStringList *exceptionStackTrace)
    address = self.uglySide.call(
        'ritual_ZN9QJSEngine8evaluateERK7QStringS2_iP5QListIS0_E',
        program, fileName, lineNumber, exceptionStackTrace,
    )
    return QJSValue._cuteOwning(address)

  @overload(str)
  def importModule(self, fileName: str) -> QJSValue:
    """
    Calls Qt's 'QJSValue QJSEngine::importModule(const QString &fileName)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#importModule

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QJSValue
      A new cute QJSValue around the copy Qt gave back. Python owns it.
    """
    #  QJSValue QJSEngine::importModule(const QString &fileName)
    address = self.uglySide.call(
        'ritual_ZN9QJSEngine12importModuleERK7QString', fileName,
    )
    return QJSValue._cuteOwning(address)

  @overload(str, QJSValue)
  def registerModule(self, moduleName: str, value: QJSValue) -> bool:
    """
    Calls Qt's 'bool QJSEngine::registerModule(const QString &moduleName,
    const QJSValue &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#registerModule

    Parameters
    ----------

    moduleName : str
      Passed on as it is: a QString is made of it for the call.

    value : QJSValue
      Passed on as a value: Qt reads the C++ QJSValue, which stays Python's
      own.
    """
    #  bool QJSEngine::registerModule(const QString &moduleName, const
    #      QJSValue &value)
    return self.uglySide.call(
        'ritual_ZN9QJSEngine14registerModuleERK7QStringRK8QJSValue',
        moduleName, self._valueOf(value),
    )

  def newObject(self) -> QJSValue:
    """
    Calls Qt's 'QJSValue QJSEngine::newObject()'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#newObject

    Returns
    -------

    QJSValue
      A new cute QJSValue around the copy Qt gave back. Python owns it.
    """
    #  QJSValue QJSEngine::newObject()
    address = self.uglySide.call('ritual_ZN9QJSEngine9newObjectEv')
    return QJSValue._cuteOwning(address)

  @overload(str)
  def newSymbol(self, name: str) -> QJSValue:
    """
    Calls Qt's 'QJSValue QJSEngine::newSymbol(const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#newSymbol

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QJSValue
      A new cute QJSValue around the copy Qt gave back. Python owns it.
    """
    #  QJSValue QJSEngine::newSymbol(const QString &name)
    address = self.uglySide.call(
        'ritual_ZN9QJSEngine9newSymbolERK7QString', name,
    )
    return QJSValue._cuteOwning(address)

  @overload()
  @overload(int)
  def newArray(self, length: int = 0) -> QJSValue:
    """
    Calls Qt's 'QJSValue QJSEngine::newArray(uint length)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#newArray

    Parameters
    ----------

    length : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Returns
    -------

    QJSValue
      A new cute QJSValue around the copy Qt gave back. Python owns it.
    """
    #  QJSValue QJSEngine::newArray(uint length)
    address = self.uglySide.call('ritual_ZN9QJSEngine8newArrayEj', length)
    return QJSValue._cuteOwning(address)

  @overload(QObject)
  @overload(NoneType)
  def newQObject(self, object: Optional[QObject]) -> QJSValue:
    """
    Calls Qt's 'QJSValue QJSEngine::newQObject(QObject *object)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#newQObject

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QJSValue
      A new cute QJSValue around the copy Qt gave back. Python owns it.
    """
    #  QJSValue QJSEngine::newQObject(QObject *object)
    address = self.uglySide.call(
        'ritual_ZN9QJSEngine10newQObjectEP7QObject',
        self._addressOf(object, 'QObject'),
    )
    return QJSValue._cuteOwning(address)

  @overload(QMetaObject)
  @overload(NoneType)
  def newQMetaObject(self, metaObject: Optional[QMetaObject]) -> QJSValue:
    """
    Calls Qt's 'QJSValue QJSEngine::newQMetaObject(const QMetaObject
    *metaObject)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#newQMetaObject

    Parameters
    ----------

    metaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QJSValue
      A new cute QJSValue around the copy Qt gave back. Python owns it.
    """
    #  QJSValue QJSEngine::newQMetaObject(const QMetaObject *metaObject)
    address = self.uglySide.call(
        'ritual_ZN9QJSEngine14newQMetaObjectEPK11QMetaObject',
        self._addressOf(metaObject, 'QMetaObject'),
    )
    return QJSValue._cuteOwning(address)

  @overload(QJSValue.ErrorType)
  @overload(QJSValue.ErrorType, str)
  def newErrorObject(
      self,
      errorType: QJSValue.ErrorType,
      message: str = '',
  ) -> QJSValue:
    """
    Calls Qt's 'QJSValue QJSEngine::newErrorObject(QJSValue::ErrorType
    errorType, const QString &message)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#newErrorObject

    Parameters
    ----------

    errorType : QJSValue.ErrorType
      Passed on as its number.

    message : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    Returns
    -------

    QJSValue
      A new cute QJSValue around the copy Qt gave back. Python owns it.
    """
    #  QJSValue QJSEngine::newErrorObject(QJSValue::ErrorType errorType,
    #      const QString &message)
    address = self.uglySide.call(
        'ritual_ZN9QJSEngine14newErrorObjectEN8QJSValue9ErrorTypeERK7QStrin'
        'g',
        errorType.value, message,
    )
    return QJSValue._cuteOwning(address)

  def collectGarbage(self) -> None:
    """
    Calls Qt's 'void QJSEngine::collectGarbage()'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#collectGarbage
    """
    #  void QJSEngine::collectGarbage()
    self.uglySide.call('ritual_ZN9QJSEngine14collectGarbageEv')

  @overload(Extensions, QJSValue)
  def installExtensions(
      self,
      extensions: Extensions,
      object: QJSValue,
  ) -> None:
    """
    Calls Qt's 'void QJSEngine::installExtensions(Extensions extensions,
    const QJSValue &object)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#installExtensions

    Parameters
    ----------

    extensions : Extensions
      Passed on as its number.

    object : QJSValue
      Passed on as a value: Qt reads the C++ QJSValue, which stays Python's
      own.
    """
    #  void QJSEngine::installExtensions(Extensions extensions, const
    #      QJSValue &object)
    self.uglySide.call(
        'ritual_ZN9QJSEngine17installExtensionsE6QFlagsINS_9ExtensionEERK8Q'
        'JSValue',
        extensions.value, self._valueOf(object),
    )

  @overload(str)
  def throwError(self, message: str) -> None:
    """
    Calls Qt's 'void QJSEngine::throwError(const QString &message)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#throwError

    Parameters
    ----------

    message : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QJSEngine::throwError(const QString &message)
    self.uglySide.call('ritual_ZN9QJSEngine10throwErrorERK7QString', message)

  @overload(QJSValue.ErrorType)
  @overload(QJSValue.ErrorType, str)
  def throwError(
      self,
      errorType: QJSValue.ErrorType,
      message: str = '',
  ) -> None:
    """
    Calls Qt's 'void QJSEngine::throwError(QJSValue::ErrorType errorType,
    const QString &message)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#throwError

    Parameters
    ----------

    errorType : QJSValue.ErrorType
      Passed on as its number.

    message : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void QJSEngine::throwError(QJSValue::ErrorType errorType, const
    #      QString &message)
    self.uglySide.call(
        'ritual_ZN9QJSEngine10throwErrorEN8QJSValue9ErrorTypeERK7QString',
        errorType.value, message,
    )

  @overload(QJSValue)
  def throwError(self, error: QJSValue) -> None:
    """
    Calls Qt's 'void QJSEngine::throwError(const QJSValue &error)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#throwError

    Parameters
    ----------

    error : QJSValue
      Passed on as a value: Qt reads the C++ QJSValue, which stays Python's
      own.
    """
    #  void QJSEngine::throwError(const QJSValue &error)
    self.uglySide.call(
        'ritual_ZN9QJSEngine10throwErrorERK8QJSValue', self._valueOf(error),
    )

  def catchError(self) -> QJSValue:
    """
    Calls Qt's 'QJSValue QJSEngine::catchError()'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#catchError

    Returns
    -------

    QJSValue
      A new cute QJSValue around the copy Qt gave back. Python owns it.
    """
    #  QJSValue QJSEngine::catchError()
    address = self.uglySide.call('ritual_ZN9QJSEngine10catchErrorEv')
    return QJSValue._cuteOwning(address)

  def uiLanguageChanged(self) -> None:
    """
    Calls Qt's 'void QJSEngine::uiLanguageChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#uiLanguageChanged
    """
    #  void QJSEngine::uiLanguageChanged()
    self.uglySide.call('ritual_ZN9QJSEngine17uiLanguageChangedEv')

  @overload(QMetaType, object)
  def createPrimitive(
      self,
      type: QMetaType,
      ptr: object,
  ) -> QJSPrimitiveValue:
    """
    Calls Qt's 'QJSPrimitiveValue QJSEngine::createPrimitive(QMetaType type,
    const void *ptr)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#createPrimitive

    Parameters
    ----------

    type : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    ptr : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    Returns
    -------

    QJSPrimitiveValue
      A new cute QJSPrimitiveValue around the copy Qt gave back. Python owns
      it.
    """
    #  QJSPrimitiveValue QJSEngine::createPrimitive(QMetaType type, const
    #      void *ptr)
    ptr = self._memoryOf(ptr, None, False)
    address = self.uglySide.call(
        'ritual_ZN9QJSEngine15createPrimitiveE9QMetaTypePKv',
        self._valueOf(type), ptr[0],
    )
    from . import QJSPrimitiveValue
    return QJSPrimitiveValue._cuteOwning(address)

  @overload(QMetaType, object)
  def create(self, type: QMetaType, ptr: object) -> QJSValue:
    """
    Calls Qt's 'QJSValue QJSEngine::create(QMetaType type, const void *ptr)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#create

    Parameters
    ----------

    type : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    ptr : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    Returns
    -------

    QJSValue
      A new cute QJSValue around the copy Qt gave back. Python owns it.
    """
    #  QJSValue QJSEngine::create(QMetaType type, const void *ptr)
    ptr = self._memoryOf(ptr, None, False)
    address = self.uglySide.call(
        'ritual_ZN9QJSEngine6createE9QMetaTypePKv',
        self._valueOf(type), ptr[0],
    )
    return QJSValue._cuteOwning(address)

  @overload(QVariant, QMetaType, object)
  def convertVariant(
      self,
      value: QVariant,
      metaType: QMetaType,
      ptr: object,
  ) -> bool:
    """
    Calls Qt's 'bool QJSEngine::convertVariant(const QVariant &value,
    QMetaType metaType, void *ptr)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#convertVariant

    Parameters
    ----------

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    metaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    ptr : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QJSEngine::convertVariant(const QVariant &value, QMetaType
    #      metaType, void *ptr)
    ptr = self._memoryOf(ptr, None, True)
    return self.uglySide.call(
        'ritual_ZN9QJSEngine14convertVariantERK8QVariant9QMetaTypePv',
        self._valueOf(value), self._valueOf(metaType), ptr[0],
    )

  @overload(QMetaType, object, QMetaType, object)
  def convertMetaType(
      self,
      fromType: QMetaType,
      from_: object,
      toType: QMetaType,
      to: object,
  ) -> bool:
    """
    Calls Qt's 'bool QJSEngine::convertMetaType(QMetaType fromType, const
    void *from, QMetaType toType, void *to)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#convertMetaType

    Parameters
    ----------

    fromType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    from_ : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    toType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    to : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QJSEngine::convertMetaType(QMetaType fromType, const void *from,
    #      QMetaType toType, void *to)
    from_ = self._memoryOf(from_, None, False)
    to = self._memoryOf(to, None, True)
    return self.uglySide.call(
        'ritual_ZN9QJSEngine15convertMetaTypeE9QMetaTypePKvS0_Pv',
        self._valueOf(fromType), from_[0], self._valueOf(toType), to[0],
    )

  @overload(QObject)
  @overload(NoneType)
  def convertQObjectToString(self, object: Optional[QObject]) -> str:
    """
    Calls Qt's 'QString QJSEngine::convertQObjectToString(QObject *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsengine.html#convertQObjectToString

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QJSEngine::convertQObjectToString(QObject *object)
    return self.uglySide.call(
        'ritual_ZN9QJSEngine22convertQObjectToStringEP7QObject',
        self._addressOf(object, 'QObject'),
    )

  @overload(QDateTime)
  def convertDateTimeToString(self, dateTime: QDateTime) -> str:
    """
    Calls Qt's 'QString QJSEngine::convertDateTimeToString(const QDateTime
    &dateTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsengine.html#convertDateTimeToString

    Parameters
    ----------

    dateTime : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QJSEngine::convertDateTimeToString(const QDateTime &dateTime)
    return self.uglySide.call(
        'ritual_ZN9QJSEngine23convertDateTimeToStringERK9QDateTime',
        self._valueOf(dateTime),
    )

  @overload(QDateTime)
  def convertDateTimeToNumber(self, dateTime: QDateTime) -> float:
    """
    Calls Qt's 'double QJSEngine::convertDateTimeToNumber(const QDateTime
    &dateTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsengine.html#convertDateTimeToNumber

    Parameters
    ----------

    dateTime : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.
    """
    #  double QJSEngine::convertDateTimeToNumber(const QDateTime &dateTime)
    return self.uglySide.call(
        'ritual_ZN9QJSEngine23convertDateTimeToNumberERK9QDateTime',
        self._valueOf(dateTime),
    )

  def d_func(self) -> Optional[QJSEnginePrivate]:
    """
    Calls Qt's 'QJSEnginePrivate *QJSEngine::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#d_func

    Returns
    -------

    Optional[QJSEnginePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QJSEnginePrivate *QJSEngine::d_func()
    address = self.uglySide.call('ritual_ZN9QJSEngine6d_funcEv')
    from . import QJSEnginePrivate
    return QJSEnginePrivate._cuteAt(address)

  @overload(object, type)
  def coerceValue(self, from_: Any, cls: type) -> Any:
    """
    Gives a value as a value of another class, the way QML coerces it, as
    Qt's template 'To QJSEngine::coerceValue<From, To>(const From &from)':
    'From' is the type of the value given, as C++ takes it from the
    argument, and 'To' is an argument, so 'coerceValue<QDate,
    QString>(d)' is 'coerceValue(d, str)'. Written by hand, in Qt's
    order: a value of a class of C++ that is of 'cls' already, as a copy
    (a tuple is a list here, and a bytearray is bytes); to and from a
    QJSValue, a QJSManagedValue and a QJSPrimitiveValue by
    'toScriptValue', 'fromScriptValue' and their like; from a QVariant by
    'fromVariant' and to one by 'QVariant.fromValue'; the text of a
    QObject for str; a QDateTime, QDate or QTime to one another, to str
    and to float, as JavaScript has dates; an int to float, and a float
    to int as JavaScript makes one ('toInteger'); then 'convertString'
    for text, else 'convertMetaType', then Qt's 'QMetaType.convert'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#coerceValue

    Parameters
    ----------

    from_ : Any
      The value. See 'toScriptValue' for the type it is taken as.

    cls : type
      The class of the value wanted: a class of Qt, or bool, int, float,
      str, bytes, list or dict.

    Returns
    -------

    Any
      The value of 'cls'; see 'fromScriptValue' for what comes back.

    Raises
    ------

    TypeError
      Qt has no QMetaType of the type of the value or of 'cls', or no way
      gives a value of the class (C++ gives an empty one). So for a
      QVariant of a value Qt cannot copy, which C++ does not compile.

    OverflowError
      As 'toScriptValue'.
    """
    from ..QtCore import QDate, QDateTime, QMetaType, QTime, QTimeZone
    from ..QtCore import QVariant
    from . import QJSManagedValue, QJSPrimitiveValue
    #  'std::is_base_of_v<To, From>': classes of C++ alone, so no number
    #  and no QObject, which C++ holds by its address. A tuple is taken
    #  as a list is, and a bytearray as bytes are. A specialization, as
    #  QStringList, has no constructor taking one of itself: Qt copies it
    #  by its QMetaType.
    own = {str: str, bytes: (bytes, bytearray), list: (list, tuple),
           dict: dict}
    if cls in (str, bytes, list, dict):
      if isinstance(from_, own[cls]):
        return cls(from_)
    elif isinstance(getattr(cls, '__qt_class__', None), str) and (
        isinstance(from_, cls) and not isinstance(from_, QObject)):
      rituals = ('__list_rituals__', '__map_rituals__', '__set_rituals__')
      if any(getattr(cls, name, None) for name in rituals):
        return QVariant.fromValue(from_).value(cls)
      return cls(from_)
    if cls is QJSValue:
      return self.toScriptValue(from_)
    if isinstance(from_, QJSValue):
      return self.fromScriptValue(from_, cls)
    if cls is QJSManagedValue:
      return self.toManagedValue(from_)
    if isinstance(from_, QJSManagedValue):
      return self.fromManagedValue(from_, cls)
    if cls is QJSPrimitiveValue:
      return self.toPrimitiveValue(from_)
    if isinstance(from_, QJSPrimitiveValue):
      return self.fromPrimitiveValue(from_, cls)
    if isinstance(from_, QVariant):
      return self.fromVariant(from_, cls)
    if cls is QVariant:
      QJSEngine._refuseWide(from_)
      box = QVariant.fromValue(from_)
      if not box.isValid():
        infoSpec = """Qt cannot copy a '%s', so no QVariant holds one; C++
        does not compile it either."""
        info = infoSpec % type(from_).__name__
        raise TypeError(' '.join(info.split()))
      return box
    if cls is str and isinstance(from_, QObject):
      return self.convertQObjectToString(from_)
    #  A date or a time, as the QDateTime Qt makes its text and its
    #  number of.
    stamp = None
    if isinstance(from_, QDateTime):
      stamp = from_.toLocalTime()
      if cls is QDate:
        return QJSEngine.convertDateTimeToDate(stamp)
      if cls is QTime:
        return stamp.time()
    elif isinstance(from_, QDate):
      stamp = from_.startOfDay(QTimeZone(QTimeZone.Initialization.UTC))
      if cls is QDateTime:
        return stamp
      if cls is QTime:
        return stamp.toLocalTime().time()
    elif isinstance(from_, QTime):
      day = QDate(1971, 4, 1) if from_.isValid() else QDate()
      if cls is QDate:
        return day
      stamp = QDateTime(
          day, from_, QTimeZone(QTimeZone.Initialization.LocalTime))
      if cls is QDateTime:
        return stamp
    if stamp is not None and cls is str:
      return self.convertDateTimeToString(stamp)
    if stamp is not None and cls is float:
      return self.convertDateTimeToNumber(stamp)
    source, place, held = QJSEngine._findSource(from_)
    if cls is float and source.name() == 'int':
      return float(from_)
    if cls is int and source.name() == 'double':
      return QJSPrimitiveValue(from_).toInteger()
    target = QJSEngine._findTargetType(cls)
    made = target.create()
    try:
      if source.name() == 'QString':
        text = QVariant.fromValue(from_).toString()
        done = QJSEngine.convertString(text, target, made)
      else:
        done = self.convertMetaType(source, place, target, made)
      if not done:
        done = QMetaType.convert(source, place, target, made)
      if not done:
        infoSpec = """QML cannot make a '%s' of the '%s' given."""
        info = infoSpec % (cls.__name__, source.name())
        raise TypeError(' '.join(info.split()))
      return QJSEngine._takeFrom(target, made, cls)
    finally:
      target.destroy(made)

  @staticmethod
  def createManaged(*__, **_) -> Never:
    """
    Qt's 'QJSManagedValue QJSEngine::createManaged(QMetaType type, const void
    *ptr)': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QJSEngine.createManaged' has no cute function yet. Qt's "
        "'QJSManagedValue QJSEngine::createManaged(QMetaType type, const "
        "void *ptr)': gives a type Python has no way to take yet.")

  def fromManagedValue(self, value: QJSManagedValue, cls: type) -> Any:
    """
    Gives a JavaScript value as a value of a class, as Qt's template 'T
    QJSEngine::fromManagedValue<T>(const QJSManagedValue &)':
    'fromManagedValue<QColor>(v)' is 'fromManagedValue(v, QColor)'.
    Written by hand: as Qt's 'qjsvalue_cast', by 'convertManaged' into a
    new value of the class, else by QVariant. See 'fromScriptValue' for
    what comes back.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#fromManagedValue
    """
    return self._castFrom(QJSEngine.convertManaged, value, cls)

  def fromPrimitiveValue(self, value: QJSPrimitiveValue, cls: type) -> Any:
    """
    Gives a primitive JavaScript value as a value of a class, as Qt's
    template 'T QJSEngine::fromPrimitiveValue<T>(const QJSPrimitiveValue
    &)': 'fromPrimitiveValue<int>(v)' is 'fromPrimitiveValue(v, int)'.
    Written by hand, as Qt's: int, bool, float, str and QVariant by
    'toInteger', 'toBoolean', 'toDouble', 'toString' and 'toVariant'; a
    QObject class gives None (a primitive value is no object); anything
    else as 'qjsvalue_cast', by 'convertPrimitive'.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsengine.html#fromPrimitiveValue
    """
    from ..QtCore import QVariant
    plain = {int: 'toInteger', bool: 'toBoolean', float: 'toDouble',
             str: 'toString', QVariant: 'toVariant'}
    if cls in plain:
      return getattr(value, plain[cls])()
    if isinstance(cls, type) and issubclass(cls, QObject):
      return None
    return self._castFrom(QJSEngine.convertPrimitive, value, cls)

  def fromScriptValue(self, value: QJSValue, cls: type) -> Any:
    """
    Gives a JavaScript value as a value of a class, as Qt's template 'T
    QJSEngine::fromScriptValue<T>(const QJSValue &)':
    'fromScriptValue<QColor>(v)' is 'fromScriptValue(v, QColor)'. Written
    by hand: a template is no single function the generator can call.

    As Qt's 'qjsvalue_cast': Qt's 'convertV2' writes a new value of the
    class, made by its QMetaType ('QMetaType.fromType'); where it cannot,
    the QVariant of the value is converted ('QVariant.value(cls)').

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#fromScriptValue

    What comes back
    ---------------

    - bool, int, float, str, bytes, list, dict for what Python has as
      its own, as 'QVariant.value' gives them.
    - A copy, of its cute class, of a value of a class of Qt. Python owns
      it.
    - The cute object of a QObject, for a QObject class.
    - The QVariant of the value, for QVariant.

    Raises
    ------

    TypeError
      Neither way gives a value of the class (C++ gives an empty one).
    """
    return self._castFrom(QJSEngine.convertV2, value, cls)

  def fromVariant(self, value: QVariant, cls: type) -> Any:
    """
    Gives what a QVariant holds as a value of a class, the way QML
    converts it, as Qt's template 'T QJSEngine::fromVariant<T>(const
    QVariant &)': 'fromVariant<QColor>(v)' is 'fromVariant(v, QColor)'.
    Written by hand, in Qt's order: QVariant as it is; what the box holds,
    where it is of the class; a QJSValue, QJSManagedValue or
    QJSPrimitiveValue made of it; the text of a QObject for str; a whole
    number of a double as JavaScript makes one ('toInteger'); a box
    holding a QJSValue, QJSManagedValue or QJSPrimitiveValue through its
    reader; then 'convertString' or 'convertVariant', then Qt's
    'QMetaType.convert'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#fromVariant

    Raises
    ------

    TypeError
      No way gives a value of the class (C++ gives an empty one).
    """
    from ..cute._signal import POINTER_TO_QOBJECT
    from ..QtCore import QMetaType, QVariant
    from . import QJSManagedValue, QJSPrimitiveValue
    if cls is QVariant:
      return QVariant(value)
    source = QMetaType(value.typeId())
    target = QJSEngine._findTargetType(cls)
    if source.id() == target.id():
      return value.value(cls)
    if cls is QJSValue:
      return self.create(
          QMetaType.fromType(QVariant), CuteMixin._valueOf(value))
    if cls is QJSManagedValue:
      return QJSManagedValue(value, self)
    if cls is QJSPrimitiveValue:
      return self.createPrimitive(
          QMetaType.fromType(QVariant), CuteMixin._valueOf(value))
    pointsAtObject = source.flags().value & POINTER_TO_QOBJECT
    if cls is str and pointsAtObject:
      return self.convertQObjectToString(value.value(QObject))
    if cls is float and source.id() == QMetaType.fromType(int).id():
      return float(value.value(int))
    if cls is int and source.id() == QMetaType.fromType(float).id():
      return QJSPrimitiveValue(value.value(float)).toInteger()
    if isinstance(cls, type) and issubclass(cls, QObject) and (
        pointsAtObject):
      return value.value(cls)
    for reader, held in ((self.fromScriptValue, QJSValue),
                         (self.fromManagedValue, QJSManagedValue),
                         (self.fromPrimitiveValue, QJSPrimitiveValue)):
      if source.id() == QMetaType.fromType(held).id():
        return reader(value.value(held), cls)
    place = target.create()
    try:
      if source.id() == QMetaType.fromType(str).id():
        done = QJSEngine.convertString(value.value(str), target, place)
      else:
        done = self.convertVariant(value, target, place)
      if not done:
        done = QMetaType.convert(
            source, value.constData(), target, place)
      if not done:
        infoSpec = """QML cannot make a '%s' of the '%s' the QVariant
        holds."""
        info = infoSpec % (cls.__name__, value.typeName())
        raise TypeError(' '.join(info.split()))
      return QJSEngine._takeFrom(target, place, cls)
    finally:
      target.destroy(place)

  @staticmethod
  def _findTargetType(cls: type) -> QMetaType:
    """Gives the QMetaType Qt writes a value of 'cls' as: that of
    'QObject *' for a QObject class, as C++ asks for 'T *' there, else
    'QMetaType.fromType'. Written by hand."""
    from ..QtCore import QMetaType
    if isinstance(cls, type) and issubclass(cls, QObject):
      return QMetaType(QJSEngine.__qobject_star__)
    return QMetaType.fromType(cls)

  @staticmethod
  def _takeFrom(target: QMetaType, place: int, cls: type) -> Any:
    """Gives the value of 'cls' Qt wrote at 'place', a copy by way of a
    QVariant. Written by hand."""
    from ..QtCore import QVariant
    box = QVariant._cuteOwning(Rituals.callFrom(
        'QtCore', 'ritual_cute_variant_of', target.id(), place))
    return box.value(cls)

  @staticmethod
  def _castFrom(convert: Any, value: Any, cls: type) -> Any:
    """Gives a JavaScript value as a value of 'cls', as Qt's
    'qjsvalue_cast': 'convert' writes a new value of the class made by
    its QMetaType, else the QVariant of the value is converted. Written
    by hand, for the readers of QJSEngine."""
    from ..QtCore import QVariant
    if cls is QVariant:
      return value.toVariant()
    target = QJSEngine._findTargetType(cls)
    place = target.create()
    try:
      if convert(value, target, place):
        return QJSEngine._takeFrom(target, place, cls)
    finally:
      target.destroy(place)
    return value.toVariant().value(cls)

  @staticmethod
  def _refuseWide(value: Any) -> None:
    """Refuses an int that no 'qlonglong' holds, the value itself or one
    in a list, a tuple or a dict in it: 'QVariant.fromValue' takes such
    an int as another number. Written by hand, for 'toScriptValue' and
    its like.

    Raises
    ------

    OverflowError
      There is such an int."""
    from ..cute import CuteNumber, qint64
    if isinstance(value, dict):
      value = [*value.values()]
    if isinstance(value, (list, tuple)):
      for each in value:
        QJSEngine._refuseWide(each)
    elif isinstance(value, int) and not isinstance(
        value, (bool, CuteNumber)):
      qint64(value)

  @staticmethod
  def _findSource(value: Any) -> Tuple[QMetaType, int, Any]:
    """Gives what Qt reads a value by, as C++ takes 'T' from the
    argument: the QMetaType of its type, the address of the value, and
    what holds the value until Qt has read it. A value of a class of Qt,
    a QVariant too, is read where it is, as C++ reads 'const T &': no
    copy is made, so one Qt cannot copy goes as well. A QObject, and a
    value Python has as its own, is read in the QVariant
    'QVariant.fromValue' makes of it. Written by hand, for
    'toScriptValue' and its like.

    Raises
    ------

    TypeError
      Qt has no QVariant of such a value: its type has no QMetaType.

    OverflowError
      An int in the value is one that no 'qlonglong' holds."""
    from ..QtCore import QMetaType, QVariant
    QJSEngine._refuseWide(value)
    qtClass = getattr(type(value), '__qt_class__', None)
    if isinstance(qtClass, str) and not isinstance(value, QObject):
      target = QMetaType.fromType(type(value))
      return target, value._addressAs(qtClass), value
    held = QVariant.fromValue(value)
    return held.metaType(), held.constData(), held

  def toManagedValue(self, value: Any) -> QJSManagedValue:
    """
    Gives a value as a JavaScript value the engine manages, as Qt's
    template 'QJSManagedValue QJSEngine::toManagedValue<T>(const T
    &value)'. Written by hand, as Qt's: 'createManaged' with the QMetaType
    and the address of the value. See 'toScriptValue' for the type the
    value is taken as.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#toManagedValue

    Parameters
    ----------

    value : Any
      The value.

    Returns
    -------

    QJSManagedValue
      A new cute QJSManagedValue around the one Qt gave back. Python never
      removes it, as it removes no C++ QJSManagedValue.

    Raises
    ------

    TypeError
      Qt has no QMetaType of the type of the value, as of None.

    OverflowError
      As 'toScriptValue'.
    """
    from . import QJSManagedValue
    target, place, held = QJSEngine._findSource(value)
    #  QJSManagedValue QJSEngine::createManaged(QMetaType type, const void
    #      *ptr)
    address = self.uglySide.call(
        'ritual_ZN9QJSEngine13createManagedE9QMetaTypePKv',
        self._valueOf(target), place,
    )
    return QJSManagedValue._cuteTaken(address)

  def toPrimitiveValue(self, value: Any) -> QJSPrimitiveValue:
    """
    Gives a value as a primitive JavaScript value, as Qt's template
    'QJSPrimitiveValue QJSEngine::toPrimitiveValue<T>(const T &value)'.
    Written by hand, as Qt's: a QJSPrimitiveValue made of the value
    itself where it is taken as 'int', 'bool', 'double' or 'QString';
    else 'createPrimitive' with the QMetaType and the address of the
    value. See 'toScriptValue' for the type the value is taken as.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#toPrimitiveValue

    Parameters
    ----------

    value : Any
      The value.

    Returns
    -------

    QJSPrimitiveValue
      A new cute QJSPrimitiveValue. Python owns it.

    Raises
    ------

    TypeError
      Qt has no QMetaType of the type of the value, as of None.

    OverflowError
      As 'toScriptValue'.
    """
    from . import QJSPrimitiveValue
    target, place, held = QJSEngine._findSource(value)
    fitting = ('int', 'bool', 'double', 'QString')
    #  'held' is the value itself for a value of a class of Qt, as a
    #  QVariant: only what Python has as its own is one of the four.
    if held is not value and target.name() in fitting:
      return QJSPrimitiveValue(held.value())
    return self.createPrimitive(target, place)

  def toScriptValue(self, value: Any) -> QJSValue:
    """
    Gives a value as a JavaScript value, as Qt's template 'QJSValue
    QJSEngine::toScriptValue<T>(const T &value)'. Written by hand, as
    Qt's: 'create' with the QMetaType and the address of the value. C++
    takes 'T' from the argument, and so does Python: it is the type of the
    value given, so 'toScriptValue(5)' is 'toScriptValue<int>(5)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsengine.html#toScriptValue

    What the value is taken as
    --------------------------

    - bool, float, str, bytes: 'bool', 'double', 'QString', 'QByteArray'.
    - int: 'int', or 'qlonglong' where it does not fit in one, as C++
      types a literal. One of cutienator's sized numbers, as 'quint8' or
      'qint64': the type of C++ it stands for.
    - A value of a class of Qt, as a QColor or a 'QList[int]': its class.
      Qt reads it where it is, as C++ reads 'const T &'.
    - A QObject: 'QObject *', the object by its address.
    - A list or a tuple (of text alone as a 'QStringList') and a dict
      with text keys: 'QVariantList' and 'QVariantMap'.
    - A QVariant: 'QVariant', which the engine opens: the JavaScript
      value is that of what it holds.

    Parameters
    ----------

    value : Any
      The value.

    Returns
    -------

    QJSValue
      A new cute QJSValue around the copy Qt gave back. Python owns it.

    Raises
    ------

    TypeError
      Qt has no QMetaType of the type of the value, as of None or of a
      member of an enum.

    OverflowError
      The value is an int that no 'qlonglong' holds, or holds one in a
      list or a dict; a 'quint64' is taken as 'qulonglong'.
    """
    target, place, held = QJSEngine._findSource(value)
    return self.create(target, place)
