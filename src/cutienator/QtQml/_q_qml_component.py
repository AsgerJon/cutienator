"""
QQmlComponent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/qqmlcomponent.h, Qt 6.12.0. Changes made here are lost, save
#  'qmlAttachedProperties', written by hand on 2026-12-16, and '__init__',
#  written by hand on 2026-12-19, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QMap, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QMetaObject, QUrl, QVariant
  from . import QQmlComponentAttached
  from . import QQmlContext, QQmlEngine, QQmlError, QQmlIncubator
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QQmlContext = WAIT['QQmlContext']
  QQmlEngine = WAIT['QQmlEngine']
  QQmlIncubator = WAIT['QQmlIncubator']
  QUrl = WAIT['QUrl']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlComponent(QObject):
  """
  The cute side of Qt's QQmlComponent: a plain Python object standing in
  front of one C++ QQmlComponent.

  It is built on the cute 'QObject', as Qt's QQmlComponent is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlComponent that has a ritual and that Python can
  call so far, 26 names in all: 'metaObject', 'tr', 'status', 'isNull',
  'isReady', 'isError', 'isLoading', 'isBound', 'errors', 'errorString',
  'progress', 'url', 'create', 'createWithInitialProperties',
  'setInitialProperties', 'beginCreate', 'completeCreate', 'creationContext',
  'engine', 'loadUrl', 'loadFromModule', 'setData', 'statusChanged',
  'progressChanged', 'createObject', 'qmlAttachedProperties'. It can be made
  from Python, in 8 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQmlComponent::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QQmlComponent::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QQmlComponent::~QQmlComponent()': the destructor: Python never
    removes a C++ QQmlComponent.
  - Qt's 'void QQmlComponent::createObject(QQmlV4FunctionPtr a0)': not a gap:
    names 'QQmlV4Function', which Qt keeps out of its public API, and
    cutienator covers that alone.
  - Qt's 'void QQmlComponent::incubateObject(QQmlV4FunctionPtr a0)': not a
    gap: names 'QQmlV4Function', which Qt keeps out of its public API, and
    cutienator covers that alone.

  What has no ritual
  ------------------

  8 of the 49 functions Qt declares: 6 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QQmlComponent is created by 'QQmlComponent(...)' at once, as Qt
    watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlComponent.
  - Qt tells when it has removed the C++ QQmlComponent. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - What stands behind 'Component.onCompleted' of an object of QML is given
    by 'qmlAttachedPropertiesObject(QQmlComponent, made)'.
  """

  #  The enums Qt writes inside QQmlComponent, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class CompilationMode(CuteNum):
    """
    The enum 'QQmlComponent::CompilationMode' of Qt, with the 2 names Qt
    gives in it.
    """

    PreferSynchronous = Kee[int](0)
    Asynchronous = Kee[int](1)

  class Status(CuteNum):
    """
    The enum 'QQmlComponent::Status' of Qt, with the 4 names Qt gives in it.
    """

    Null = Kee[int](0)
    Ready = Kee[int](1)
    Loading = Kee[int](2)
    Error = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QObject)
  def qmlAttachedProperties(obj: QObject) -> QQmlComponentAttached:
    """
    Calls Qt's 'static QQmlComponentAttached
    *QQmlComponent::qmlAttachedProperties(QObject *obj)'. Written by hand on
    2026-12-16.

    It makes another one at each call, and QML does not know it: 'completed'
    never comes to it. A program calls
    'qmlAttachedPropertiesObject(QQmlComponent, obj)', which gives the one
    QML uses.

    Parameters
    ----------

    obj : QObject
      Passed on as the address of its C++ object, which stays whose it is.
      None is refused: Qt reads the object without looking.

    Returns
    -------

    QQmlComponentAttached
      The new one, a child of 'obj', which goes together with it.
    """
    from . import QQmlComponentAttached
    return QQmlComponentAttached._cuteMadeFor(obj)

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
    Calls Qt's 'QString QQmlComponent::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#tr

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
    #  QString QQmlComponent::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN13QQmlComponent2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlComponent'
  #  The package and the name of the class of its attached objects; see
  #  'qmlAttachedPropertiesObject'. Written by hand on 2026-12-16.
  __attached_class__ = ('QtQml', 'QQmlComponentAttached')
  #  The signals Qt declares in QQmlComponent, by name; 'MetaCute' makes each
  #  a 'Signal'.
  __qt_signals__ = ('statusChanged', 'progressChanged')

  #  What C++ makes a QQmlComponent of, unasked, where a QQmlComponent is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QQmlComponent is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQmlEngine', 'QObject',)

  #  A C++ QQmlComponent Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlComponent'

  #  The functions Qt calls itself that QQmlComponent is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'create': (
          ('_ZN13QQmlComponent6createEP11QQmlContext',
           ('address', 'address', 'QtCore:QObject'),
           (
               ('address', 'address', 'QtQml:QQmlContext'),
           )),
      ),
      'beginCreate': (
          ('_ZN13QQmlComponent11beginCreateEP11QQmlContext',
           ('address', 'address', 'QtCore:QObject'),
           (
               ('address', 'address', 'QtQml:QQmlContext'),
           )),
      ),
      'completeCreate': (
          ('_ZN13QQmlComponent14completeCreateEv',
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

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQmlComponent::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQmlComponent::metaObject() const
    address = self.uglySide.call('ritual_ZNK13QQmlComponent10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def status(self) -> Status:
    """
    Calls Qt's 'Status QQmlComponent::status() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#status

    Returns
    -------

    Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Status(number)' gives.
    """
    #  Status QQmlComponent::status() const
    return QQmlComponent.Status(self.uglySide.call(
        'ritual_ZNK13QQmlComponent6statusEv',
    ))

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QQmlComponent::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#isNull
    """
    #  bool QQmlComponent::isNull() const
    return self.uglySide.call('ritual_ZNK13QQmlComponent6isNullEv')

  def isReady(self) -> bool:
    """
    Calls Qt's 'bool QQmlComponent::isReady() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#isReady
    """
    #  bool QQmlComponent::isReady() const
    return self.uglySide.call('ritual_ZNK13QQmlComponent7isReadyEv')

  def isError(self) -> bool:
    """
    Calls Qt's 'bool QQmlComponent::isError() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#isError
    """
    #  bool QQmlComponent::isError() const
    return self.uglySide.call('ritual_ZNK13QQmlComponent7isErrorEv')

  def isLoading(self) -> bool:
    """
    Calls Qt's 'bool QQmlComponent::isLoading() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#isLoading
    """
    #  bool QQmlComponent::isLoading() const
    return self.uglySide.call('ritual_ZNK13QQmlComponent9isLoadingEv')

  def isBound(self) -> bool:
    """
    Calls Qt's 'bool QQmlComponent::isBound() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#isBound
    """
    #  bool QQmlComponent::isBound() const
    return self.uglySide.call('ritual_ZNK13QQmlComponent7isBoundEv')

  def errors(self) -> QList[QQmlError]:
    """
    Calls Qt's 'QList<QQmlError> QQmlComponent::errors() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#errors

    Returns
    -------

    QList[QQmlError]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlError> QQmlComponent::errors() const
    address = self.uglySide.call('ritual_ZNK13QQmlComponent6errorsEv')
    from . import QQmlError
    return QList[QQmlError]._cuteOwning(address)

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QQmlComponent::errorString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#errorString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlComponent::errorString() const
    return self.uglySide.call('ritual_ZNK13QQmlComponent11errorStringEv')

  def progress(self) -> float:
    """
    Calls Qt's 'qreal QQmlComponent::progress() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#progress
    """
    #  qreal QQmlComponent::progress() const
    return self.uglySide.call('ritual_ZNK13QQmlComponent8progressEv')

  def url(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQmlComponent::url() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#url

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQmlComponent::url() const
    address = self.uglySide.call('ritual_ZNK13QQmlComponent3urlEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def creationContext(self) -> Optional[QQmlContext]:
    """
    Calls Qt's 'QQmlContext *QQmlComponent::creationContext() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#creationContext

    Returns
    -------

    Optional[QQmlContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlContext *QQmlComponent::creationContext() const
    address = self.uglySide.call(
        'ritual_ZNK13QQmlComponent15creationContextEv',
    )
    from . import QQmlContext
    return QQmlContext._cuteAt(address)

  def engine(self) -> Optional[QQmlEngine]:
    """
    Calls Qt's 'QQmlEngine *QQmlComponent::engine() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#engine

    Returns
    -------

    Optional[QQmlEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlEngine *QQmlComponent::engine() const
    address = self.uglySide.call('ritual_ZNK13QQmlComponent6engineEv')
    from . import QQmlEngine
    return QQmlEngine._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QObject, QMap[str, QVariant])
  @overload(NoneType, QMap[str, QVariant])
  def setInitialProperties(
      self,
      component: Optional[QObject],
      properties: QMap[str, QVariant],
  ) -> None:
    """
    Calls Qt's 'void QQmlComponent::setInitialProperties(QObject *component,
    const QVariantMap &properties)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcomponent.html#setInitialProperties

    Parameters
    ----------

    component : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    properties : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  void QQmlComponent::setInitialProperties(QObject *component, const
    #      QVariantMap &properties)
    self.uglySide.call(
        'ritual_ZN13QQmlComponent20setInitialPropertiesEP7QObjectRK4QMapI7Q'
        'String8QVariantE',
        self._addressOf(component), self._valueOf(properties),
    )

  @overload(QByteArray, QUrl)
  def setData(self, data: QByteArray, baseUrl: QUrl) -> None:
    """
    Calls Qt's 'void QQmlComponent::setData(const QByteArray &data, const
    QUrl &baseUrl)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#setData

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    baseUrl : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQmlComponent::setData(const QByteArray &data, const QUrl
    #      &baseUrl)
    self.uglySide.call(
        'ritual_ZN13QQmlComponent7setDataERK10QByteArrayRK4QUrl',
        self._valueOf(data), self._valueOf(baseUrl),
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

  @overload(QQmlEngine)
  @overload(QQmlEngine, QObject)
  @overload(QQmlEngine, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      a0: Optional[QQmlEngine],
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Calls Qt's 'QQmlComponent::QQmlComponent(QQmlEngine *a0, QObject
    *parent)' at once: Qt watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#QQmlComponent

    Parameters
    ----------

    a0 : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object. It is kept until Qt removes it: what the component creates goes
      on using it after the component is gone.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlComponent::QQmlComponent(QQmlEngine *a0, QObject *parent)
    self._noteCreation(QQmlComponent, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN13QQmlComponentC1EP10QQmlEngineP7QObject',
        self._giveAddress(a0), self._addressOf(parent),
    ))

  @overload()
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Calls Qt's 'QQmlComponent::QQmlComponent(QObject *parent)' at once: Qt
    watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#QQmlComponent

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlComponent::QQmlComponent(QObject *parent)
    self._noteCreation(QQmlComponent, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN13QQmlComponentC1EP7QObject',
        self._addressOf(parent),
    ))

  @overload(QQmlEngine, str)
  @overload(NoneType, str)
  @overload(QQmlEngine, str, QObject)
  @overload(QQmlEngine, str, NoneType)
  @overload(NoneType, str, QObject)
  @overload(NoneType, str, NoneType)
  def __init__(
      self,
      engine: Optional[QQmlEngine],
      fileName: str,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Calls Qt's 'QQmlComponent::QQmlComponent(QQmlEngine *a0, const QString
    &fileName, QObject *parent)' at once: Qt watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#QQmlComponent

    Parameters
    ----------

    engine : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object. It is kept until Qt removes it: what the component creates goes
      on using it after the component is gone.

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlComponent::QQmlComponent(QQmlEngine *a0, const QString &fileName,
    #      QObject *parent)
    self._noteCreation(QQmlComponent, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN13QQmlComponentC1EP10QQmlEngineRK7QStringP7QObject',
        self._giveAddress(engine), fileName, self._addressOf(parent),
    ))

  @overload(QQmlEngine, str, CompilationMode)
  @overload(NoneType, str, CompilationMode)
  @overload(QQmlEngine, str, CompilationMode, QObject)
  @overload(QQmlEngine, str, CompilationMode, NoneType)
  @overload(NoneType, str, CompilationMode, QObject)
  @overload(NoneType, str, CompilationMode, NoneType)
  def __init__(
      self,
      engine: Optional[QQmlEngine],
      fileName: str,
      mode: CompilationMode,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Calls Qt's 'QQmlComponent::QQmlComponent(QQmlEngine *a0, const QString
    &fileName, CompilationMode mode, QObject *parent)' at once: Qt watches
    the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#QQmlComponent

    Parameters
    ----------

    engine : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object. It is kept until Qt removes it: what the component creates goes
      on using it after the component is gone.

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    mode : CompilationMode
      Passed on as its number.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlComponent::QQmlComponent(QQmlEngine *a0, const QString &fileName,
    #      CompilationMode mode, QObject *parent)
    self._noteCreation(QQmlComponent, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN13QQmlComponentC1EP10QQmlEngineRK7QStringNS_15Compilation'
        'ModeEP7QObject',
        self._giveAddress(engine), fileName, mode.value,
        self._addressOf(parent),
    ))

  @overload(QQmlEngine, QUrl)
  @overload(NoneType, QUrl)
  @overload(QQmlEngine, QUrl, QObject)
  @overload(QQmlEngine, QUrl, NoneType)
  @overload(NoneType, QUrl, QObject)
  @overload(NoneType, QUrl, NoneType)
  def __init__(
      self,
      engine: Optional[QQmlEngine],
      url: QUrl,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Calls Qt's 'QQmlComponent::QQmlComponent(QQmlEngine *a0, const QUrl &url,
    QObject *parent)' at once: Qt watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#QQmlComponent

    Parameters
    ----------

    engine : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object. It is kept until Qt removes it: what the component creates goes
      on using it after the component is gone.

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlComponent::QQmlComponent(QQmlEngine *a0, const QUrl &url, QObject
    #      *parent)
    self._noteCreation(QQmlComponent, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN13QQmlComponentC1EP10QQmlEngineRK4QUrlP7QObject',
        self._giveAddress(engine),
        self._valueOf(url),
        self._addressOf(parent),
    ))

  @overload(QQmlEngine, QUrl, CompilationMode)
  @overload(NoneType, QUrl, CompilationMode)
  @overload(QQmlEngine, QUrl, CompilationMode, QObject)
  @overload(QQmlEngine, QUrl, CompilationMode, NoneType)
  @overload(NoneType, QUrl, CompilationMode, QObject)
  @overload(NoneType, QUrl, CompilationMode, NoneType)
  def __init__(
      self,
      engine: Optional[QQmlEngine],
      url: QUrl,
      mode: CompilationMode,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Calls Qt's 'QQmlComponent::QQmlComponent(QQmlEngine *a0, const QUrl &url,
    CompilationMode mode, QObject *parent)' at once: Qt watches the object
    from then on.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#QQmlComponent

    Parameters
    ----------

    engine : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object. It is kept until Qt removes it: what the component creates goes
      on using it after the component is gone.

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    mode : CompilationMode
      Passed on as its number.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlComponent::QQmlComponent(QQmlEngine *a0, const QUrl &url,
    #      CompilationMode mode, QObject *parent)
    self._noteCreation(QQmlComponent, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN13QQmlComponentC1EP10QQmlEngineRK4QUrlNS_15CompilationMod'
        'eEP7QObject',
        self._giveAddress(engine), self._valueOf(url), mode.value,
        self._addressOf(parent),
    ))

  @overload(QQmlEngine, str, str)
  @overload(NoneType, str, str)
  @overload(QQmlEngine, str, str, QObject)
  @overload(QQmlEngine, str, str, NoneType)
  @overload(NoneType, str, str, QObject)
  @overload(NoneType, str, str, NoneType)
  def __init__(
      self,
      engine: Optional[QQmlEngine],
      uri: str,
      typeName: str,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Calls Qt's 'QQmlComponent::QQmlComponent(QQmlEngine *engine,
    QAnyStringView uri, QAnyStringView typeName, QObject *parent)' at once:
    Qt watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#QQmlComponent

    Parameters
    ----------

    engine : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object. It is kept until Qt removes it: what the component creates goes
      on using it after the component is gone.

    uri : str
      Passed on as it is: a QString is made of it for the call.

    typeName : str
      Passed on as it is: a QString is made of it for the call.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlComponent::QQmlComponent(QQmlEngine *engine, QAnyStringView uri,
    #      QAnyStringView typeName, QObject *parent)
    self._noteCreation(QQmlComponent, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN13QQmlComponentC1EP10QQmlEngine14QAnyStringViewS2_P7QObje'
        'ct',
        self._giveAddress(engine), uri, typeName, self._addressOf(parent),
    ))

  @overload(QQmlEngine, str, str, CompilationMode)
  @overload(NoneType, str, str, CompilationMode)
  @overload(QQmlEngine, str, str, CompilationMode, QObject)
  @overload(QQmlEngine, str, str, CompilationMode, NoneType)
  @overload(NoneType, str, str, CompilationMode, QObject)
  @overload(NoneType, str, str, CompilationMode, NoneType)
  def __init__(
      self,
      engine: Optional[QQmlEngine],
      uri: str,
      typeName: str,
      mode: CompilationMode,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Calls Qt's 'QQmlComponent::QQmlComponent(QQmlEngine *engine,
    QAnyStringView uri, QAnyStringView typeName, CompilationMode mode,
    QObject *parent)' at once: Qt watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#QQmlComponent

    Parameters
    ----------

    engine : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object. It is kept until Qt removes it: what the component creates goes
      on using it after the component is gone.

    uri : str
      Passed on as it is: a QString is made of it for the call.

    typeName : str
      Passed on as it is: a QString is made of it for the call.

    mode : CompilationMode
      Passed on as its number.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlComponent::QQmlComponent(QQmlEngine *engine, QAnyStringView uri,
    #      QAnyStringView typeName, CompilationMode mode, QObject *parent)
    self._noteCreation(QQmlComponent, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN13QQmlComponentC1EP10QQmlEngine14QAnyStringViewS2_NS_15Co'
        'mpilationModeEP7QObject',
        self._giveAddress(engine), uri, typeName, mode.value,
        self._addressOf(parent),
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

  @overload()
  @overload(QQmlContext)
  @overload(NoneType)
  def create(
      self,
      context: Optional[QQmlContext] = None,
  ) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlComponent::create(QQmlContext *context)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#create

    Parameters
    ----------

    context : Optional[QQmlContext]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlComponent::create(QQmlContext *context)
    ritual = 'ritual_ZN13QQmlComponent6createEP11QQmlContext'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QQmlComponent6createEP11QQmlContext'
    address = self.uglySide.call(ritual, self._addressOf(context))
    return QObject._cuteAt(address)

  @overload(QQmlIncubator)
  @overload(QQmlIncubator, QQmlContext)
  @overload(QQmlIncubator, NoneType)
  @overload(QQmlIncubator, QQmlContext, QQmlContext)
  @overload(QQmlIncubator, QQmlContext, NoneType)
  @overload(QQmlIncubator, NoneType, QQmlContext)
  @overload(QQmlIncubator, NoneType, NoneType)
  def create(
      self,
      incubator: QQmlIncubator,
      context: Optional[QQmlContext] = None,
      forContext: Optional[QQmlContext] = None,
  ) -> None:
    """
    Calls Qt's 'void QQmlComponent::create(QQmlIncubator &a0, QQmlContext
    *context, QQmlContext *forContext)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#create

    Parameters
    ----------

    incubator : QQmlIncubator
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    context : Optional[QQmlContext]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    forContext : Optional[QQmlContext]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QQmlComponent::create(QQmlIncubator &a0, QQmlContext *context,
    #      QQmlContext *forContext)
    self.uglySide.call(
        'ritual_ZN13QQmlComponent6createER13QQmlIncubatorP11QQmlContextS3_',
        self._addressOf(incubator), self._addressOf(context),
        self._addressOf(forContext),
    )

  @overload(QMap[str, QVariant])
  @overload(QMap[str, QVariant], QQmlContext)
  @overload(QMap[str, QVariant], NoneType)
  def createWithInitialProperties(
      self,
      initialProperties: QMap[str, QVariant],
      context: Optional[QQmlContext] = None,
  ) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlComponent::createWithInitialProperties(const
    QVariantMap &initialProperties, QQmlContext *context)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcomponent.html#createWithInitialProperties

    Parameters
    ----------

    initialProperties : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    context : Optional[QQmlContext]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlComponent::createWithInitialProperties(const QVariantMap
    #      &initialProperties, QQmlContext *context)
    address = self.uglySide.call(
        'ritual_ZN13QQmlComponent27createWithInitialPropertiesERK4QMapI7QSt'
        'ring8QVariantEP11QQmlContext',
        self._valueOf(initialProperties), self._addressOf(context),
    )
    return QObject._cuteAt(address)

  @overload(QQmlContext)
  @overload(NoneType)
  def beginCreate(self, context: Optional[QQmlContext]) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlComponent::beginCreate(QQmlContext *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#beginCreate

    Parameters
    ----------

    context : Optional[QQmlContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlComponent::beginCreate(QQmlContext *a0)
    ritual = 'ritual_ZN13QQmlComponent11beginCreateEP11QQmlContext'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QQmlComponent11beginCreateEP11QQmlContext'
    address = self.uglySide.call(ritual, self._addressOf(context))
    return QObject._cuteAt(address)

  def completeCreate(self) -> None:
    """
    Calls Qt's 'void QQmlComponent::completeCreate()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#completeCreate
    """
    #  void QQmlComponent::completeCreate()
    ritual = 'ritual_ZN13QQmlComponent14completeCreateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QQmlComponent14completeCreateEv'
    self.uglySide.call(ritual)

  @overload(QUrl)
  def loadUrl(self, url: QUrl) -> None:
    """
    Calls Qt's 'void QQmlComponent::loadUrl(const QUrl &url)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#loadUrl

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQmlComponent::loadUrl(const QUrl &url)
    self.uglySide.call(
        'ritual_ZN13QQmlComponent7loadUrlERK4QUrl', self._valueOf(url),
    )

  @overload(QUrl, CompilationMode)
  def loadUrl(self, url: QUrl, mode: CompilationMode) -> None:
    """
    Calls Qt's 'void QQmlComponent::loadUrl(const QUrl &url, CompilationMode
    mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#loadUrl

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    mode : CompilationMode
      Passed on as its number.
    """
    #  void QQmlComponent::loadUrl(const QUrl &url, CompilationMode mode)
    self.uglySide.call(
        'ritual_ZN13QQmlComponent7loadUrlERK4QUrlNS_15CompilationModeE',
        self._valueOf(url), mode.value,
    )

  @overload(str, str)
  @overload(str, str, CompilationMode)
  def loadFromModule(
      self,
      uri: str,
      typeName: str,
      mode: CompilationMode = CompilationMode.PreferSynchronous,
  ) -> None:
    """
    Calls Qt's 'void QQmlComponent::loadFromModule(QAnyStringView uri,
    QAnyStringView typeName, QQmlComponent::CompilationMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#loadFromModule

    Parameters
    ----------

    uri : str
      Passed on as it is: a QString is made of it for the call.

    typeName : str
      Passed on as it is: a QString is made of it for the call.

    mode : CompilationMode
      Passed on as its number. May be left out, as in Qt: it is then
      CompilationMode.PreferSynchronous.
    """
    #  void QQmlComponent::loadFromModule(QAnyStringView uri, QAnyStringView
    #      typeName, QQmlComponent::CompilationMode mode)
    self.uglySide.call(
        'ritual_ZN13QQmlComponent14loadFromModuleE14QAnyStringViewS0_NS_15C'
        'ompilationModeE',
        uri, typeName, mode.value,
    )

  @overload(Status)
  def statusChanged(self, a0: Status) -> None:
    """
    Calls Qt's 'void QQmlComponent::statusChanged(QQmlComponent::Status a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#statusChanged

    Parameters
    ----------

    a0 : Status
      Passed on as its number.
    """
    #  void QQmlComponent::statusChanged(QQmlComponent::Status a0)
    self.uglySide.call(
        'ritual_ZN13QQmlComponent13statusChangedENS_6StatusE', a0.value,
    )

  @overload(float)
  def progressChanged(self, a0: float) -> None:
    """
    Calls Qt's 'void QQmlComponent::progressChanged(qreal a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#progressChanged

    Parameters
    ----------

    a0 : float
      Passed on as it is.
    """
    #  void QQmlComponent::progressChanged(qreal a0)
    self.uglySide.call('ritual_ZN13QQmlComponent15progressChangedEd', a0)

  @overload()
  @overload(QObject)
  @overload(NoneType)
  @overload(QObject, QMap[str, QVariant])
  @overload(NoneType, QMap[str, QVariant])
  def createObject(
      self,
      parent: Optional[QObject] = None,
      properties: Optional[QMap[str, QVariant]] = None,
  ) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlComponent::createObject(QObject *parent, const
    QVariantMap &properties)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcomponent.html#createObject

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    properties : Optional[QMap[str, QVariant]]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit. May be left out, as in Qt: a new 'QMap[str,
      QVariant]()' is then passed on.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlComponent::createObject(QObject *parent, const
    #      QVariantMap &properties)
    if properties is None:
      from ..QtCore import QVariant
      properties = QMap[str, QVariant]()
    address = self.uglySide.call(
        'ritual_ZN13QQmlComponent12createObjectEP7QObjectRK4QMapI7QString8Q'
        'VariantE',
        self._addressOf(parent), self._valueOf(properties),
    )
    return QObject._cuteAt(address)
