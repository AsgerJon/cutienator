"""
QQmlPrivate::AOTCompiledContext binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QtMsgType
from . import QQmlPrivate, QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QDateTime, QLoggingCategory, QMetaObject, QMetaType
  from ..QtCore import QObject, QVariant
  from . import QJSPrimitiveValue, QJSValue, QQmlEngine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QJSPrimitiveValue = WAIT['QJSPrimitiveValue']
  QLoggingCategory = WAIT['QLoggingCategory']
  QMetaObject = WAIT['QMetaObject']
  QMetaType = WAIT['QMetaType']
  QObject = WAIT['QObject']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class AOTCompiledContext(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPrivate::AOTCompiledContext: a plain Python
  object standing in front of one C++ QQmlPrivate::AOTCompiledContext.

  C++ hands a QQmlPrivate::AOTCompiledContext around as a copy, so every C++
  QQmlPrivate::AOTCompiledContext behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQmlPrivate::AOTCompiledContext that has a ritual
  and that Python can call so far, 55 names in all: 'thisObject',
  'qmlEngine', 'jsMetaType', 'setInstructionPointer', 'setLocals',
  'setReturnValueUndefined', 'mark', 'captureLookup',
  'captureQmlContextPropertyLookup', 'captureTranslation',
  'translationContext', 'lookupResultMetaType', 'storeNameSloppy',
  'javaScriptGlobalProperty', 'resolveLoggingCategory', 'writeToConsole',
  'constructValueType', 'constructDateTime', 'callQmlContextPropertyLookup',
  'initCallQmlContextPropertyLookup', 'loadContextIdLookup',
  'initLoadContextIdLookup', 'callObjectPropertyLookup',
  'initCallObjectPropertyLookup', 'initCallObjectPropertyLookupAsVariant',
  'loadGlobalLookup', 'initLoadGlobalLookup',
  'loadScopeObjectPropertyLookup', 'writeBackScopeObjectPropertyLookup',
  'initLoadScopeObjectPropertyLookup', 'loadSingletonLookup',
  'initLoadSingletonLookup', 'loadAttachedLookup', 'initLoadAttachedLookup',
  'loadTypeLookup', 'initLoadTypeLookup', 'getObjectLookup',
  'writeBackObjectLookup', 'initGetObjectLookup',
  'initGetObjectLookupAsVariant', 'getValueLookup', 'writeBackValueLookup',
  'initGetValueLookup', 'getEnumLookup', 'initGetEnumLookup',
  'setObjectLookup', 'initSetObjectLookup', 'initSetObjectLookupAsVariant',
  'setValueLookup', 'initSetValueLookup', 'initSetValueLookupAsVariant',
  'callValueLookup', 'initCallValueLookup', 'setObjectImplicitDestructible',
  'setImplicitDestructible'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QQmlPrivate::AOTCompiledContext that
  Python can read are attributes, 3 in all: 'qmlContext', 'qmlScopeObject',
  'engine'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlPrivate::AOTCompiledContext::~AOTCompiledContext()': the
    destructor: Python removes its C++ QQmlPrivate::AOTCompiledContext by it,
    and has no other use for it.

  What has no ritual
  ------------------

  2 of the 65 functions Qt declares: 2 a template.

  What to expect
  --------------

  - The C++ QQmlPrivate::AOTCompiledContext is created at the first use, not
    by 'QQmlPrivate::AOTCompiledContext(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPrivate::AOTCompiledContext back gives a copy the
    ritual made for Python, in a new cute QQmlPrivate::AOTCompiledContext.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QObject, WAIT['QV4.MarkStack'])
  @overload(QObject, NoneType)
  @overload(NoneType, WAIT['QV4.MarkStack'])
  @overload(NoneType, NoneType)
  def mark(
      object: Optional[QObject],
      markStack: Optional[QV4.MarkStack],
  ) -> None:
    """
    Calls Qt's 'void QQmlPrivate::AOTCompiledContext::mark(QObject *object,
    QV4::MarkStack *markStack)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html#mark

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    markStack : Optional[QV4.MarkStack]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlPrivate::AOTCompiledContext::mark(QObject *object,
    #      QV4::MarkStack *markStack)
    Rituals.callFrom(
        'QtQml',
        'ritual_ZN11QQmlPrivate18AOTCompiledContext4markEP7QObjectPN3QV49Ma'
        'rkStackE',
        CuteMixin._addressOf(object, 'QObject'),
        CuteMixin._addressOf(markStack),
    )

  @staticmethod
  @overload(QVariant, WAIT['QV4.MarkStack'])
  @overload(QVariant, NoneType)
  def mark(variant: QVariant, markStack: Optional[QV4.MarkStack]) -> None:
    """
    Calls Qt's 'void QQmlPrivate::AOTCompiledContext::mark(const QVariant
    &variant, QV4::MarkStack *markStack)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html#mark

    Parameters
    ----------

    variant : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    markStack : Optional[QV4.MarkStack]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlPrivate::AOTCompiledContext::mark(const QVariant &variant,
    #      QV4::MarkStack *markStack)
    Rituals.callFrom(
        'QtQml',
        'ritual_ZN11QQmlPrivate18AOTCompiledContext4markERK8QVariantPN3QV49'
        'MarkStackE',
        CuteMixin._valueOf(variant), CuteMixin._addressOf(markStack),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPrivate::AOTCompiledContext'

  #  Qt's '~QQmlPrivate::AOTCompiledContext()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlPrivate::AOTCompiledContext behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QQmlPrivate18AOTCompiledContextD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlPrivate::AOTCompiledContext, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  qmlContext = Field()
  qmlScopeObject = Field()
  engine = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @qmlContext.GET
  def _getQmlContext(self) -> Optional[QQmlContextData]:
    """
    Reads Qt's data member 'QQmlContextData *
    QQmlPrivate::AOTCompiledContext::qmlContext'.
    """
    #  reads the data member QQmlContextData *
    #      QQmlPrivate::AOTCompiledContext::qmlContext
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate18AOTCompiledContext10qmlContext',
    )
    from . import QQmlContextData
    return QQmlContextData._cuteAt(address)

  @qmlScopeObject.GET
  def _getQmlScopeObject(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject *
    QQmlPrivate::AOTCompiledContext::qmlScopeObject'.
    """
    #  reads the data member QObject *
    #      QQmlPrivate::AOTCompiledContext::qmlScopeObject
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate18AOTCompiledContext14qmlScopeObject',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @engine.GET
  def _getEngine(self) -> Optional[QJSEngine]:
    """
    Reads Qt's data member 'QJSEngine *
    QQmlPrivate::AOTCompiledContext::engine'.
    """
    #  reads the data member QJSEngine *
    #      QQmlPrivate::AOTCompiledContext::engine
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate18AOTCompiledContext6engine',
    )
    from . import QJSEngine
    return QJSEngine._cuteAt(address)

  def thisObject(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlPrivate::AOTCompiledContext::thisObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html#thisObject

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlPrivate::AOTCompiledContext::thisObject() const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext10thisObjectEv',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  def qmlEngine(self) -> Optional[QQmlEngine]:
    """
    Calls Qt's 'QQmlEngine *QQmlPrivate::AOTCompiledContext::qmlEngine()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html#qmlEngine

    Returns
    -------

    Optional[QQmlEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlEngine *QQmlPrivate::AOTCompiledContext::qmlEngine() const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext9qmlEngineEv',
    )
    from . import QQmlEngine
    return QQmlEngine._cuteAt(address)

  @overload(int)
  def jsMetaType(self, index: int) -> QJSValue:
    """
    Calls Qt's 'QJSValue QQmlPrivate::AOTCompiledContext::jsMetaType(int
    index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html#jsMetaType

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QJSValue
      A new cute QJSValue around the copy Qt gave back. Python owns it.
    """
    #  QJSValue QQmlPrivate::AOTCompiledContext::jsMetaType(int index) const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext10jsMetaTypeEi', index,
    )
    from . import QJSValue
    return QJSValue._cuteOwning(address)

  @overload(int, QObject)
  @overload(int, NoneType)
  def captureLookup(self, index: int, object: Optional[QObject]) -> bool:
    """
    Calls Qt's 'bool QQmlPrivate::AOTCompiledContext::captureLookup(uint
    index, QObject *object) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html#captureLookup

    Parameters
    ----------

    index : int
      Passed on as it is.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlPrivate::AOTCompiledContext::captureLookup(uint index,
    #      QObject *object) const
    return self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext13captureLookupEjP7QObj'
        'ect',
        index, self._addressOf(object, 'QObject'),
    )

  @overload(int)
  def captureQmlContextPropertyLookup(self, index: int) -> bool:
    """
    Calls Qt's 'bool
    QQmlPrivate::AOTCompiledContext::captureQmlContextPropertyLookup(uint
    index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  bool QQmlPrivate::AOTCompiledContext::captureQmlContextPropertyLookup(
    #      uint index) const
    return self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext31captureQmlContextProp'
        'ertyLookupEj',
        index,
    )

  def translationContext(self) -> str:
    """
    Calls Qt's 'QString QQmlPrivate::AOTCompiledContext::translationContext()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlPrivate::AOTCompiledContext::translationContext() const
    return self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext18translationContextEv',
    )

  @overload(int)
  def lookupResultMetaType(self, index: int) -> QMetaType:
    """
    Calls Qt's 'QMetaType
    QQmlPrivate::AOTCompiledContext::lookupResultMetaType(uint index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QQmlPrivate::AOTCompiledContext::lookupResultMetaType(uint
    #      index) const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext20lookupResultMetaTypeE'
        'j',
        index,
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteOwning(address)

  @overload(int)
  def javaScriptGlobalProperty(self, nameIndex: int) -> QJSValue:
    """
    Calls Qt's 'QJSValue
    QQmlPrivate::AOTCompiledContext::javaScriptGlobalProperty(uint nameIndex)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    nameIndex : int
      Passed on as it is.

    Returns
    -------

    QJSValue
      A new cute QJSValue around the copy Qt gave back. Python owns it.
    """
    #  QJSValue
    #      QQmlPrivate::AOTCompiledContext::javaScriptGlobalProperty(uint
    #      nameIndex) const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext24javaScriptGlobalPrope'
        'rtyEj',
        nameIndex,
    )
    from . import QJSValue
    return QJSValue._cuteOwning(address)

  @overload(QObject)
  @overload(NoneType)
  def resolveLoggingCategory(
      self,
      wrapper: Optional[QObject],
  ) -> Tuple[Optional[QLoggingCategory], bool]:
    """
    Calls Qt's 'const QLoggingCategory
    *QQmlPrivate::AOTCompiledContext::resolveLoggingCategory(QObject
    *wrapper, bool *ok) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    wrapper : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Tuple[Optional[QLoggingCategory], bool]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object. Then what Qt left in 'ok'.
    """
    #  const QLoggingCategory
    #      *QQmlPrivate::AOTCompiledContext::resolveLoggingCategory(QObject
    #      *wrapper, bool *ok) const
    ok = ctypes.c_bool()
    address = self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext22resolveLoggingCategor'
        'yEP7QObjectPb',
        self._addressOf(wrapper, 'QObject'), ctypes.addressof(ok),
    )
    from ..QtCore import QLoggingCategory
    given = QLoggingCategory._cuteAt(address)
    return given, ok.value

  @overload(QMetaType, QMetaObject, int, object)
  @overload(QMetaType, NoneType, int, object)
  def constructValueType(
      self,
      resultMetaType: QMetaType,
      resultMetaObject: Optional[QMetaObject],
      ctorIndex: int,
      args: object,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant
    QQmlPrivate::AOTCompiledContext::constructValueType(QMetaType
    resultMetaType, const QMetaObject *resultMetaObject, int ctorIndex, void
    **args) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    resultMetaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    resultMetaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    ctorIndex : int
      Passed on as it is.

    args : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlPrivate::AOTCompiledContext::constructValueType(QMetaType
    #      resultMetaType, const QMetaObject *resultMetaObject, int
    #      ctorIndex, void **args) const
    args = self._memoryOf(args, ctypes.c_void_p, True)
    address = self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext18constructValueTypeE9Q'
        'MetaTypePK11QMetaObjectiPPv',
        self._valueOf(resultMetaType), self._addressOf(resultMetaObject,
        'QMetaObject'), ctorIndex, args[0],
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(float)
  def constructDateTime(self, timestamp: float) -> QDateTime:
    """
    Calls Qt's 'QDateTime
    QQmlPrivate::AOTCompiledContext::constructDateTime(double timestamp)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    timestamp : float
      Passed on as it is.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QQmlPrivate::AOTCompiledContext::constructDateTime(double
    #      timestamp) const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext17constructDateTimeEd',
        timestamp,
    )
    from ..QtCore import QDateTime
    return QDateTime._cuteOwning(address)

  @overload(str)
  def constructDateTime(self, string: str) -> QDateTime:
    """
    Calls Qt's 'QDateTime
    QQmlPrivate::AOTCompiledContext::constructDateTime(const QString &string)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    string : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QQmlPrivate::AOTCompiledContext::constructDateTime(const
    #      QString &string) const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext17constructDateTimeERK7'
        'QString',
        string,
    )
    from ..QtCore import QDateTime
    return QDateTime._cuteOwning(address)

  @overload(QJSPrimitiveValue)
  def constructDateTime(self, arg: QJSPrimitiveValue) -> QDateTime:
    """
    Calls Qt's 'QDateTime
    QQmlPrivate::AOTCompiledContext::constructDateTime(const
    QJSPrimitiveValue &arg) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    arg : QJSPrimitiveValue
      Passed on as a value: Qt reads the C++ QJSPrimitiveValue, which stays
      Python's own.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QQmlPrivate::AOTCompiledContext::constructDateTime(const
    #      QJSPrimitiveValue &arg) const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext17constructDateTimeERK1'
        '7QJSPrimitiveValue',
        self._valueOf(arg),
    )
    from ..QtCore import QDateTime
    return QDateTime._cuteOwning(address)

  @overload(float, float)
  @overload(float, float, float)
  @overload(float, float, float, float)
  @overload(float, float, float, float, float)
  @overload(float, float, float, float, float, float)
  @overload(float, float, float, float, float, float, float)
  def constructDateTime(
      self,
      year: float,
      month: float,
      day: float = 1.0,
      hours: float = 0.0,
      minutes: float = 0.0,
      seconds: float = 0.0,
      msecs: float = 0.0,
  ) -> QDateTime:
    """
    Calls Qt's 'QDateTime
    QQmlPrivate::AOTCompiledContext::constructDateTime(double year, double
    month, double day, double hours, double minutes, double seconds, double
    msecs) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    year : float
      Passed on as it is.

    month : float
      Passed on as it is.

    day : float
      Passed on as it is. May be left out, as in Qt: it is then 1.0.

    hours : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.

    minutes : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.

    seconds : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.

    msecs : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QQmlPrivate::AOTCompiledContext::constructDateTime(double
    #      year, double month, double day, double hours, double minutes,
    #      double seconds, double msecs) const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext17constructDateTimeEddd'
        'dddd',
        year, month, day, hours, minutes, seconds, msecs,
    )
    from ..QtCore import QDateTime
    return QDateTime._cuteOwning(address)

  @overload(int, object, int)
  def callQmlContextPropertyLookup(
      self,
      index: int,
      args: object,
      argc: int,
  ) -> bool:
    """
    Calls Qt's 'bool
    QQmlPrivate::AOTCompiledContext::callQmlContextPropertyLookup(uint index,
    void **args, int argc) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    args : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    argc : int
      Passed on as it is.
    """
    #  bool
    #      QQmlPrivate::AOTCompiledContext::callQmlContextPropertyLookup(uint
    #      index, void **args, int argc) const
    args = self._memoryOf(args, ctypes.c_void_p, True)
    return self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext28callQmlContextPropert'
        'yLookupEjPPvi',
        index, args[0], argc,
    )

  @overload(int, object)
  def loadContextIdLookup(self, index: int, target: object) -> bool:
    """
    Calls Qt's 'bool
    QQmlPrivate::AOTCompiledContext::loadContextIdLookup(uint index, void
    *target) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    target : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QQmlPrivate::AOTCompiledContext::loadContextIdLookup(uint index,
    #      void *target) const
    target = self._memoryOf(target, None, True)
    return self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext19loadContextIdLookupEj'
        'Pv',
        index, target[0],
    )

  @overload(int, QObject, object, int)
  @overload(int, NoneType, object, int)
  def callObjectPropertyLookup(
      self,
      index: int,
      object: Optional[QObject],
      args: object,
      argc: int,
  ) -> bool:
    """
    Calls Qt's 'bool
    QQmlPrivate::AOTCompiledContext::callObjectPropertyLookup(uint index,
    QObject *object, void **args, int argc) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    args : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    argc : int
      Passed on as it is.
    """
    #  bool QQmlPrivate::AOTCompiledContext::callObjectPropertyLookup(uint
    #      index, QObject *object, void **args, int argc) const
    args = self._memoryOf(args, ctypes.c_void_p, True)
    return self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext24callObjectPropertyLoo'
        'kupEjP7QObjectPPvi',
        index, self._addressOf(object, 'QObject'), args[0], argc,
    )

  @overload(int, object)
  def loadGlobalLookup(self, index: int, target: object) -> bool:
    """
    Calls Qt's 'bool QQmlPrivate::AOTCompiledContext::loadGlobalLookup(uint
    index, void *target) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    target : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QQmlPrivate::AOTCompiledContext::loadGlobalLookup(uint index,
    #      void *target) const
    target = self._memoryOf(target, None, True)
    return self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext16loadGlobalLookupEjPv',
        index, target[0],
    )

  @overload(int, object)
  def loadScopeObjectPropertyLookup(
      self,
      index: int,
      target: object,
  ) -> bool:
    """
    Calls Qt's 'bool
    QQmlPrivate::AOTCompiledContext::loadScopeObjectPropertyLookup(uint
    index, void *target) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    target : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QQmlPrivate::AOTCompiledContext::loadScopeObjectPropertyLookup(
    #      uint index, void *target) const
    target = self._memoryOf(target, None, True)
    return self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext29loadScopeObjectProper'
        'tyLookupEjPv',
        index, target[0],
    )

  @overload(int, object)
  def writeBackScopeObjectPropertyLookup(
      self,
      index: int,
      source: object,
  ) -> bool:
    """
    Calls Qt's 'bool
    QQmlPrivate::AOTCompiledContext::writeBackScopeObjectPropertyLookup(uint
    index, void *source) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    source : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QQmlPrivate::AOTCompiledContext::
    #      writeBackScopeObjectPropertyLookup(uint index, void *source) const
    source = self._memoryOf(source, None, True)
    return self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext34writeBackScopeObjectP'
        'ropertyLookupEjPv',
        index, source[0],
    )

  @overload(int, object)
  def loadSingletonLookup(self, index: int, target: object) -> bool:
    """
    Calls Qt's 'bool
    QQmlPrivate::AOTCompiledContext::loadSingletonLookup(uint index, void
    *target) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    target : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QQmlPrivate::AOTCompiledContext::loadSingletonLookup(uint index,
    #      void *target) const
    target = self._memoryOf(target, None, True)
    return self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext19loadSingletonLookupEj'
        'Pv',
        index, target[0],
    )

  @overload(int, QObject, object)
  @overload(int, NoneType, object)
  def loadAttachedLookup(
      self,
      index: int,
      object: Optional[QObject],
      target: object,
  ) -> bool:
    """
    Calls Qt's 'bool QQmlPrivate::AOTCompiledContext::loadAttachedLookup(uint
    index, QObject *object, void *target) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    target : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QQmlPrivate::AOTCompiledContext::loadAttachedLookup(uint index,
    #      QObject *object, void *target) const
    target = self._memoryOf(target, None, True)
    return self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext18loadAttachedLookupEjP'
        '7QObjectPv',
        index, self._addressOf(object, 'QObject'), target[0],
    )

  @overload(int, object)
  def loadTypeLookup(self, index: int, target: object) -> bool:
    """
    Calls Qt's 'bool QQmlPrivate::AOTCompiledContext::loadTypeLookup(uint
    index, void *target) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html#loadTypeLookup

    Parameters
    ----------

    index : int
      Passed on as it is.

    target : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QQmlPrivate::AOTCompiledContext::loadTypeLookup(uint index, void
    #      *target) const
    target = self._memoryOf(target, None, True)
    return self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext14loadTypeLookupEjPv',
        index, target[0],
    )

  @overload(int, QObject, object)
  @overload(int, NoneType, object)
  def getObjectLookup(
      self,
      index: int,
      object: Optional[QObject],
      target: object,
  ) -> bool:
    """
    Calls Qt's 'bool QQmlPrivate::AOTCompiledContext::getObjectLookup(uint
    index, QObject *object, void *target) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    target : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QQmlPrivate::AOTCompiledContext::getObjectLookup(uint index,
    #      QObject *object, void *target) const
    target = self._memoryOf(target, None, True)
    return self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext15getObjectLookupEjP7QO'
        'bjectPv',
        index, self._addressOf(object, 'QObject'), target[0],
    )

  @overload(int, QObject, object)
  @overload(int, NoneType, object)
  def writeBackObjectLookup(
      self,
      index: int,
      object: Optional[QObject],
      source: object,
  ) -> bool:
    """
    Calls Qt's 'bool
    QQmlPrivate::AOTCompiledContext::writeBackObjectLookup(uint index,
    QObject *object, void *source) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    source : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QQmlPrivate::AOTCompiledContext::writeBackObjectLookup(uint
    #      index, QObject *object, void *source) const
    source = self._memoryOf(source, None, True)
    return self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext21writeBackObjectLookup'
        'EjP7QObjectPv',
        index, self._addressOf(object, 'QObject'), source[0],
    )

  @overload(int, object, object)
  def getValueLookup(
      self,
      index: int,
      value: object,
      target: object,
  ) -> bool:
    """
    Calls Qt's 'bool QQmlPrivate::AOTCompiledContext::getValueLookup(uint
    index, void *value, void *target) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html#getValueLookup

    Parameters
    ----------

    index : int
      Passed on as it is.

    value : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    target : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QQmlPrivate::AOTCompiledContext::getValueLookup(uint index, void
    #      *value, void *target) const
    value = self._memoryOf(value, None, True)
    target = self._memoryOf(target, None, True)
    return self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext14getValueLookupEjPvS1_',
        index, value[0], target[0],
    )

  @overload(int, object, object)
  def writeBackValueLookup(
      self,
      index: int,
      value: object,
      source: object,
  ) -> bool:
    """
    Calls Qt's 'bool
    QQmlPrivate::AOTCompiledContext::writeBackValueLookup(uint index, void
    *value, void *source) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    value : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    source : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QQmlPrivate::AOTCompiledContext::writeBackValueLookup(uint index,
    #      void *value, void *source) const
    value = self._memoryOf(value, None, True)
    source = self._memoryOf(source, None, True)
    return self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext20writeBackValueLookupE'
        'jPvS1_',
        index, value[0], source[0],
    )

  @overload(int, object)
  def getEnumLookup(self, index: int, target: object) -> bool:
    """
    Calls Qt's 'bool QQmlPrivate::AOTCompiledContext::getEnumLookup(uint
    index, void *target) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html#getEnumLookup

    Parameters
    ----------

    index : int
      Passed on as it is.

    target : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QQmlPrivate::AOTCompiledContext::getEnumLookup(uint index, void
    #      *target) const
    target = self._memoryOf(target, None, True)
    return self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext13getEnumLookupEjPv',
        index, target[0],
    )

  @overload(int, object, object, int)
  def callValueLookup(
      self,
      index: int,
      target: object,
      args: object,
      argc: int,
  ) -> bool:
    """
    Calls Qt's 'bool QQmlPrivate::AOTCompiledContext::callValueLookup(uint
    index, void *target, void **args, int argc) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    target : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    args : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    argc : int
      Passed on as it is.
    """
    #  bool QQmlPrivate::AOTCompiledContext::callValueLookup(uint index, void
    #      *target, void **args, int argc) const
    target = self._memoryOf(target, None, True)
    args = self._memoryOf(args, ctypes.c_void_p, True)
    return self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext15callValueLookupEjPvPS'
        '1_i',
        index, target[0], args[0], argc,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @qmlContext.SET
  def _setQmlContext(self, value: QQmlContextData) -> None:
    """
    Writes Qt's data member 'QQmlContextData *
    QQmlPrivate::AOTCompiledContext::qmlContext'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQmlContextData
    if not isinstance(value, (QQmlContextData, NoneType)):
      raise TypeException('qmlContext', value, QQmlContextData, NoneType)
    #  writes the data member QQmlContextData *
    #      QQmlPrivate::AOTCompiledContext::qmlContext
    self.uglySide.call(
        'ritual_set_11QQmlPrivate18AOTCompiledContext10qmlContext',
        self._addressOf(value),
    )

  @qmlScopeObject.SET
  def _setQmlScopeObject(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject *
    QQmlPrivate::AOTCompiledContext::qmlScopeObject'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('qmlScopeObject', value, QObject, NoneType)
    #  writes the data member QObject *
    #      QQmlPrivate::AOTCompiledContext::qmlScopeObject
    self.uglySide.call(
        'ritual_set_11QQmlPrivate18AOTCompiledContext14qmlScopeObject',
        self._addressOf(value, 'QObject'),
    )

  @engine.SET
  def _setEngine(self, value: QJSEngine) -> None:
    """
    Writes Qt's data member 'QJSEngine *
    QQmlPrivate::AOTCompiledContext::engine'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QJSEngine
    if not isinstance(value, (QJSEngine, NoneType)):
      raise TypeException('engine', value, QJSEngine, NoneType)
    #  writes the data member QJSEngine *
    #      QQmlPrivate::AOTCompiledContext::engine
    self.uglySide.call(
        'ritual_set_11QQmlPrivate18AOTCompiledContext6engine',
        self._addressOf(value),
    )

  @overload(int)
  def setInstructionPointer(self, offset: int) -> None:
    """
    Calls Qt's 'void
    QQmlPrivate::AOTCompiledContext::setInstructionPointer(int offset)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    offset : int
      Passed on as it is.
    """
    #  void QQmlPrivate::AOTCompiledContext::setInstructionPointer(int
    #      offset) const
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext21setInstructionPointer'
        'Ei',
        offset,
    )

  @overload(WAIT['QQmlPrivate.AOTTrackedLocalsStorage'])
  @overload(NoneType)
  def setLocals(
      self,
      locals: Optional[QQmlPrivate.AOTTrackedLocalsStorage],
  ) -> None:
    """
    Calls Qt's 'void QQmlPrivate::AOTCompiledContext::setLocals(const
    AOTTrackedLocalsStorage *locals) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html#setLocals

    Parameters
    ----------

    locals : Optional[QQmlPrivate.AOTTrackedLocalsStorage]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlPrivate::AOTCompiledContext::setLocals(const
    #      AOTTrackedLocalsStorage *locals) const
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext9setLocalsEPKNS_23AOTTr'
        'ackedLocalsStorageE',
        self._addressOf(locals),
    )

  def setReturnValueUndefined(self) -> None:
    """
    Calls Qt's 'void
    QQmlPrivate::AOTCompiledContext::setReturnValueUndefined() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html
    """
    #  void QQmlPrivate::AOTCompiledContext::setReturnValueUndefined() const
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext23setReturnValueUndefin'
        'edEv',
    )

  @overload(int, QObject, object)
  @overload(int, NoneType, object)
  def setObjectLookup(
      self,
      index: int,
      object: Optional[QObject],
      value: object,
  ) -> bool:
    """
    Calls Qt's 'bool QQmlPrivate::AOTCompiledContext::setObjectLookup(uint
    index, QObject *object, void *value) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    value : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QQmlPrivate::AOTCompiledContext::setObjectLookup(uint index,
    #      QObject *object, void *value) const
    value = self._memoryOf(value, None, True)
    return self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext15setObjectLookupEjP7QO'
        'bjectPv',
        index, self._addressOf(object, 'QObject'), value[0],
    )

  @overload(int, object, object)
  def setValueLookup(
      self,
      index: int,
      target: object,
      value: object,
  ) -> bool:
    """
    Calls Qt's 'bool QQmlPrivate::AOTCompiledContext::setValueLookup(uint
    index, void *target, void *value) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html#setValueLookup

    Parameters
    ----------

    index : int
      Passed on as it is.

    target : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    value : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QQmlPrivate::AOTCompiledContext::setValueLookup(uint index, void
    #      *target, void *value) const
    target = self._memoryOf(target, None, True)
    value = self._memoryOf(value, None, True)
    return self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext14setValueLookupEjPvS1_',
        index, target[0], value[0],
    )

  @overload(QObject)
  @overload(NoneType)
  def setObjectImplicitDestructible(self, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void
    QQmlPrivate::AOTCompiledContext::setObjectImplicitDestructible(QObject
    *object) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlPrivate::AOTCompiledContext::setObjectImplicitDestructible(
    #      QObject *object) const
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext29setObjectImplicitDest'
        'ructibleEP7QObject',
        self._addressOf(object, 'QObject'),
    )

  @overload(QObject)
  @overload(NoneType)
  def setImplicitDestructible(self, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void
    QQmlPrivate::AOTCompiledContext::setImplicitDestructible(QObject *object)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlPrivate::AOTCompiledContext::setImplicitDestructible(QObject
    #      *object) const
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext23setImplicitDestructib'
        'leEP7QObject',
        self._addressOf(object, 'QObject'),
    )

  @overload(QVariant)
  def setImplicitDestructible(self, variant: QVariant) -> None:
    """
    Calls Qt's 'void
    QQmlPrivate::AOTCompiledContext::setImplicitDestructible(const QVariant
    &variant) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    variant : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QQmlPrivate::AOTCompiledContext::setImplicitDestructible(const
    #      QVariant &variant) const
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext23setImplicitDestructib'
        'leERK8QVariant',
        self._valueOf(variant),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> AOTCompiledContext:
    """
    Gives a new QQmlPrivate::AOTCompiledContext made by Qt's copy
    constructor: a C++ QQmlPrivate::AOTCompiledContext of its own, which
    Python owns, holding what this one holds.
    """
    return AOTCompiledContext(self)

  def __deepcopy__(self, memo: dict) -> AOTCompiledContext:
    """As '__copy__': C++ copies a QQmlPrivate::AOTCompiledContext whole."""
    return AOTCompiledContext(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::AOTCompiledContext::AOTCompiledContext()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html
    """
    #  QQmlPrivate::AOTCompiledContext::AOTCompiledContext()
    self._noteCreation(AOTCompiledContext, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate18AOTCompiledContextC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: AOTCompiledContext) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::AOTCompiledContext::AOTCompiledContext(const
    QQmlPrivate::AOTCompiledContext &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    other : AOTCompiledContext
      Passed on as a value: Qt reads the C++ QQmlPrivate::AOTCompiledContext,
      which stays Python's own.
    """
    #  QQmlPrivate::AOTCompiledContext::AOTCompiledContext(const
    #      QQmlPrivate::AOTCompiledContext &other)
    self._noteCreation(AOTCompiledContext, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate18AOTCompiledContextC1ERKS0_',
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

  def captureTranslation(self) -> None:
    """
    Calls Qt's 'void QQmlPrivate::AOTCompiledContext::captureTranslation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html
    """
    #  void QQmlPrivate::AOTCompiledContext::captureTranslation() const
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext18captureTranslationEv',
    )

  @overload(int, object, QMetaType)
  def storeNameSloppy(
      self,
      nameIndex: int,
      value: object,
      type: QMetaType,
  ) -> None:
    """
    Calls Qt's 'void QQmlPrivate::AOTCompiledContext::storeNameSloppy(uint
    nameIndex, void *value, QMetaType type) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    nameIndex : int
      Passed on as it is.

    value : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    type : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  void QQmlPrivate::AOTCompiledContext::storeNameSloppy(uint nameIndex,
    #      void *value, QMetaType type) const
    value = self._memoryOf(value, None, True)
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext15storeNameSloppyEjPv9Q'
        'MetaType',
        nameIndex, value[0], self._valueOf(type),
    )

  @overload(QtMsgType, str, QLoggingCategory)
  @overload(QtMsgType, str, NoneType)
  def writeToConsole(
      self,
      type: QtMsgType,
      message: str,
      loggingCategory: Optional[QLoggingCategory],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlPrivate::AOTCompiledContext::writeToConsole(QtMsgType type, const
    QString &message, const QLoggingCategory *loggingCategory) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html#writeToConsole

    Parameters
    ----------

    type : QtMsgType
      Passed on as its number.

    message : str
      Passed on as it is: a QString is made of it for the call.

    loggingCategory : Optional[QLoggingCategory]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlPrivate::AOTCompiledContext::writeToConsole(QtMsgType type,
    #      const QString &message, const QLoggingCategory *loggingCategory)
    #      const
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext14writeToConsoleE9QtMsg'
        'TypeRK7QStringPK16QLoggingCategory',
        type.value, message, self._addressOf(loggingCategory),
    )

  @overload(int, int)
  def initCallQmlContextPropertyLookup(
      self,
      index: int,
      relativeMethodIndex: int,
  ) -> None:
    """
    Calls Qt's 'void
    QQmlPrivate::AOTCompiledContext::initCallQmlContextPropertyLookup(uint
    index, int relativeMethodIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    relativeMethodIndex : int
      Passed on as it is.
    """
    #  void
    #      QQmlPrivate::AOTCompiledContext::initCallQmlContextPropertyLookup(
    #      uint index, int relativeMethodIndex) const
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext32initCallQmlContextPro'
        'pertyLookupEji',
        index, relativeMethodIndex,
    )

  @overload(int)
  def initLoadContextIdLookup(self, index: int) -> None:
    """
    Calls Qt's 'void
    QQmlPrivate::AOTCompiledContext::initLoadContextIdLookup(uint index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QQmlPrivate::AOTCompiledContext::initLoadContextIdLookup(uint
    #      index) const
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext23initLoadContextIdLook'
        'upEj',
        index,
    )

  @overload(int, QObject, int)
  @overload(int, NoneType, int)
  def initCallObjectPropertyLookup(
      self,
      index: int,
      object: Optional[QObject],
      relativeMethodIndex: int,
  ) -> None:
    """
    Calls Qt's 'void
    QQmlPrivate::AOTCompiledContext::initCallObjectPropertyLookup(uint index,
    QObject *object, int relativeMethodIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    relativeMethodIndex : int
      Passed on as it is.
    """
    #  void
    #      QQmlPrivate::AOTCompiledContext::initCallObjectPropertyLookup(uint
    #      index, QObject *object, int relativeMethodIndex) const
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext28initCallObjectPropert'
        'yLookupEjP7QObjecti',
        index, self._addressOf(object, 'QObject'), relativeMethodIndex,
    )

  @overload(int, QObject)
  @overload(int, NoneType)
  def initCallObjectPropertyLookupAsVariant(
      self,
      index: int,
      object: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlPrivate::AOTCompiledContext::initCallObjectPropertyLookupAsVariant(
    uint index, QObject *object) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlPrivate::AOTCompiledContext::
    #      initCallObjectPropertyLookupAsVariant(uint index, QObject *object)
    #      const
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext37initCallObjectPropert'
        'yLookupAsVariantEjP7QObject',
        index, self._addressOf(object, 'QObject'),
    )

  @overload(int, QMetaType)
  def initLoadGlobalLookup(self, index: int, type: QMetaType) -> None:
    """
    Calls Qt's 'void
    QQmlPrivate::AOTCompiledContext::initLoadGlobalLookup(uint index,
    QMetaType type) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    type : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  void QQmlPrivate::AOTCompiledContext::initLoadGlobalLookup(uint index,
    #      QMetaType type) const
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext20initLoadGlobalLookupE'
        'j9QMetaType',
        index, self._valueOf(type),
    )

  @overload(int)
  def initLoadScopeObjectPropertyLookup(self, index: int) -> None:
    """
    Calls Qt's 'void
    QQmlPrivate::AOTCompiledContext::initLoadScopeObjectPropertyLookup(uint
    index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QQmlPrivate::AOTCompiledContext::
    #      initLoadScopeObjectPropertyLookup(uint index) const
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext33initLoadScopeObjectPr'
        'opertyLookupEj',
        index,
    )

  @overload(int, int)
  def initLoadSingletonLookup(
      self,
      index: int,
      importNamespace: int,
  ) -> None:
    """
    Calls Qt's 'void
    QQmlPrivate::AOTCompiledContext::initLoadSingletonLookup(uint index, uint
    importNamespace) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    importNamespace : int
      Passed on as it is.
    """
    #  void QQmlPrivate::AOTCompiledContext::initLoadSingletonLookup(uint
    #      index, uint importNamespace) const
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext23initLoadSingletonLook'
        'upEjj',
        index, importNamespace,
    )

  @overload(int, int, QObject)
  @overload(int, int, NoneType)
  def initLoadAttachedLookup(
      self,
      index: int,
      importNamespace: int,
      object: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlPrivate::AOTCompiledContext::initLoadAttachedLookup(uint index, uint
    importNamespace, QObject *object) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    importNamespace : int
      Passed on as it is.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlPrivate::AOTCompiledContext::initLoadAttachedLookup(uint
    #      index, uint importNamespace, QObject *object) const
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext22initLoadAttachedLooku'
        'pEjjP7QObject',
        index, importNamespace, self._addressOf(object, 'QObject'),
    )

  @overload(int, int)
  def initLoadTypeLookup(self, index: int, importNamespace: int) -> None:
    """
    Calls Qt's 'void QQmlPrivate::AOTCompiledContext::initLoadTypeLookup(uint
    index, uint importNamespace) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    importNamespace : int
      Passed on as it is.
    """
    #  void QQmlPrivate::AOTCompiledContext::initLoadTypeLookup(uint index,
    #      uint importNamespace) const
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext18initLoadTypeLookupEjj',
        index, importNamespace,
    )

  @overload(int, QObject)
  @overload(int, NoneType)
  def initGetObjectLookup(
      self,
      index: int,
      object: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlPrivate::AOTCompiledContext::initGetObjectLookup(uint index, QObject
    *object) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlPrivate::AOTCompiledContext::initGetObjectLookup(uint index,
    #      QObject *object) const
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext19initGetObjectLookupEj'
        'P7QObject',
        index, self._addressOf(object, 'QObject'),
    )

  @overload(int, QObject)
  @overload(int, NoneType)
  def initGetObjectLookupAsVariant(
      self,
      index: int,
      object: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlPrivate::AOTCompiledContext::initGetObjectLookupAsVariant(uint index,
    QObject *object) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      QQmlPrivate::AOTCompiledContext::initGetObjectLookupAsVariant(uint
    #      index, QObject *object) const
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext28initGetObjectLookupAs'
        'VariantEjP7QObject',
        index, self._addressOf(object, 'QObject'),
    )

  @overload(int, QMetaObject)
  @overload(int, NoneType)
  def initGetValueLookup(
      self,
      index: int,
      metaObject: Optional[QMetaObject],
  ) -> None:
    """
    Calls Qt's 'void QQmlPrivate::AOTCompiledContext::initGetValueLookup(uint
    index, const QMetaObject *metaObject) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    metaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlPrivate::AOTCompiledContext::initGetValueLookup(uint index,
    #      const QMetaObject *metaObject) const
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext18initGetValueLookupEjP'
        'K11QMetaObject',
        index, self._addressOf(metaObject, 'QMetaObject'),
    )

  @overload(int, QMetaObject, str, str)
  @overload(int, QMetaObject, str, NoneType)
  @overload(int, QMetaObject, NoneType, str)
  @overload(int, QMetaObject, NoneType, NoneType)
  @overload(int, NoneType, str, str)
  @overload(int, NoneType, str, NoneType)
  @overload(int, NoneType, NoneType, str)
  @overload(int, NoneType, NoneType, NoneType)
  def initGetEnumLookup(
      self,
      index: int,
      metaObject: Optional[QMetaObject],
      enumerator: Optional[str],
      enumValue: Optional[str],
  ) -> None:
    """
    Calls Qt's 'void QQmlPrivate::AOTCompiledContext::initGetEnumLookup(uint
    index, const QMetaObject *metaObject, const char *enumerator, const char
    *enumValue) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    metaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    enumerator : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    enumValue : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  void QQmlPrivate::AOTCompiledContext::initGetEnumLookup(uint index,
    #      const QMetaObject *metaObject, const char *enumerator, const char
    #      *enumValue) const
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext17initGetEnumLookupEjPK'
        '11QMetaObjectPKcS5_',
        index, self._addressOf(metaObject, 'QMetaObject'),
        self._bytesOf(enumerator), self._bytesOf(enumValue),
    )

  @overload(int, QObject)
  @overload(int, NoneType)
  def initSetObjectLookup(
      self,
      index: int,
      object: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlPrivate::AOTCompiledContext::initSetObjectLookup(uint index, QObject
    *object) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlPrivate::AOTCompiledContext::initSetObjectLookup(uint index,
    #      QObject *object) const
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext19initSetObjectLookupEj'
        'P7QObject',
        index, self._addressOf(object, 'QObject'),
    )

  @overload(int, QObject)
  @overload(int, NoneType)
  def initSetObjectLookupAsVariant(
      self,
      index: int,
      object: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlPrivate::AOTCompiledContext::initSetObjectLookupAsVariant(uint index,
    QObject *object) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      QQmlPrivate::AOTCompiledContext::initSetObjectLookupAsVariant(uint
    #      index, QObject *object) const
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext28initSetObjectLookupAs'
        'VariantEjP7QObject',
        index, self._addressOf(object, 'QObject'),
    )

  @overload(int, QMetaObject)
  @overload(int, NoneType)
  def initSetValueLookup(
      self,
      index: int,
      metaObject: Optional[QMetaObject],
  ) -> None:
    """
    Calls Qt's 'void QQmlPrivate::AOTCompiledContext::initSetValueLookup(uint
    index, const QMetaObject *metaObject) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    metaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlPrivate::AOTCompiledContext::initSetValueLookup(uint index,
    #      const QMetaObject *metaObject) const
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext18initSetValueLookupEjP'
        'K11QMetaObject',
        index, self._addressOf(metaObject, 'QMetaObject'),
    )

  @overload(int, QMetaObject)
  @overload(int, NoneType)
  def initSetValueLookupAsVariant(
      self,
      index: int,
      metaObject: Optional[QMetaObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlPrivate::AOTCompiledContext::initSetValueLookupAsVariant(uint index,
    const QMetaObject *metaObject) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    metaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlPrivate::AOTCompiledContext::initSetValueLookupAsVariant(uint
    #      index, const QMetaObject *metaObject) const
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext27initSetValueLookupAsV'
        'ariantEjPK11QMetaObject',
        index, self._addressOf(metaObject, 'QMetaObject'),
    )

  @overload(int, QMetaObject, int)
  @overload(int, NoneType, int)
  def initCallValueLookup(
      self,
      index: int,
      metaObject: Optional[QMetaObject],
      relativeMethodIndex: int,
  ) -> None:
    """
    Calls Qt's 'void
    QQmlPrivate::AOTCompiledContext::initCallValueLookup(uint index, const
    QMetaObject *metaObject, int relativeMethodIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledcontext.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    metaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    relativeMethodIndex : int
      Passed on as it is.
    """
    #  void QQmlPrivate::AOTCompiledContext::initCallValueLookup(uint index,
    #      const QMetaObject *metaObject, int relativeMethodIndex) const
    self.uglySide.call(
        'ritual_ZNK11QQmlPrivate18AOTCompiledContext19initCallValueLookupEj'
        'PK11QMetaObjecti',
        index, self._addressOf(metaObject, 'QMetaObject'),
        relativeMethodIndex,
    )
