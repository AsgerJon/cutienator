"""
QQmlContext binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/qqmlcontext.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QUrl, QVariant
  from . import QJSValue, QQmlContextPrivate, QQmlEngine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlContextPrivate = WAIT['QQmlContextPrivate']
  QQmlEngine = WAIT['QQmlEngine']
  QUrl = WAIT['QUrl']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlContext(QObject):
  """
  The cute side of Qt's QQmlContext: a plain Python object standing in front
  of one C++ QQmlContext.

  It is built on the cute 'QObject', as Qt's QQmlContext is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlContext that has a ritual and that Python can
  call so far, 20 names in all: 'metaObject', 'tr', 'd_func', 'isValid',
  'engine', 'parentContext', 'childContexts', 'contextObject',
  'setContextObject', 'contextProperty', 'setContextProperty',
  'setContextProperties', 'nameForObject', 'objectForName',
  'findObjectRecursively', 'findObjectsRecursively', 'resolvedUrl',
  'setBaseUrl', 'baseUrl', 'importedScript'. It can be made from Python, in 4
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQmlContext::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QQmlContext::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'const QQmlContextPrivate *QQmlContext::d_func() const': takes in
    Python what 'QQmlContextPrivate *QQmlContext::d_func()' takes.
  - Qt's 'QQmlContext::~QQmlContext()': the destructor: Python never removes
    a C++ QQmlContext.

  What has no ritual
  ------------------

  4 of the 33 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QQmlContext is created at the first use, not by
    'QQmlContext(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlContext.
  - Qt tells when it has removed the C++ QQmlContext. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

  #  The classes Qt writes inside QQmlContext, each a class in here as in
  #  C++.

  class PropertyPair(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlContext::PropertyPair: a plain Python object
    standing in front of one C++ QQmlContext::PropertyPair.

    C++ hands a QQmlContext::PropertyPair around as a copy, so every C++
    QQmlContext::PropertyPair behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQmlContext::PropertyPair yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlContext::PropertyPair that Python can read are attributes, 2 in all:
    'name', 'value'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlContext::PropertyPair::~PropertyPair()': the destructor:
      Python removes its C++ QQmlContext::PropertyPair by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QQmlContext::PropertyPair is created at the first use, not by
      'QQmlContext::PropertyPair(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlContext::PropertyPair back gives a copy the
      ritual made for Python, in a new cute QQmlContext::PropertyPair.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlContext::PropertyPair'

    #  Qt's '~QQmlContext::PropertyPair()'. Naming it makes this a value
    #  class: Python owns every C++ QQmlContext::PropertyPair behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QQmlContext12PropertyPairD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlContext::PropertyPair, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    name = Field()
    value = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString QQmlContext::PropertyPair::name'.
      """
      #  reads the data member QString QQmlContext::PropertyPair::name
      return self.uglySide.call(
          'ritual_get_11QQmlContext12PropertyPair4name',
      )

    @value.GET
    def _getValue(self) -> QVariant:
      """
      Reads Qt's data member 'QVariant QQmlContext::PropertyPair::value' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QQmlContext::PropertyPair. It keeps this object
      alive while it is held.
      """
      #  reads the data member QVariant QQmlContext::PropertyPair::value
      address = self.uglySide.call(
          'ritual_get_11QQmlContext12PropertyPair5value',
      )
      from ..QtCore import QVariant
      return QVariant._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QQmlContext::PropertyPair::name'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString QQmlContext::PropertyPair::name
      self.uglySide.call(
          'ritual_set_11QQmlContext12PropertyPair4name', value,
      )

    @value.SET
    def _setValue(self, value: QVariant) -> None:
      """
      Writes Qt's data member 'QVariant QQmlContext::PropertyPair::value'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QVariant
      if not isinstance(value, QVariant):
        raise TypeException('value', value, QVariant)
      #  writes the data member QVariant QQmlContext::PropertyPair::value
      self.uglySide.call(
          'ritual_set_11QQmlContext12PropertyPair5value',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PropertyPair:
      """
      Gives a new QQmlContext::PropertyPair made by Qt's copy constructor: a
      C++ QQmlContext::PropertyPair of its own, which Python owns, holding
      what this one holds.
      """
      return QQmlContext.PropertyPair(self)

    def __deepcopy__(self, memo: dict) -> PropertyPair:
      """As '__copy__': C++ copies a QQmlContext::PropertyPair whole."""
      return QQmlContext.PropertyPair(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlContext::PropertyPair::PropertyPair()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlcontext-propertypair.html#PropertyPair
      """
      #  QQmlContext::PropertyPair::PropertyPair()
      self._noteCreation(QQmlContext.PropertyPair, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN11QQmlContext12PropertyPairC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QQmlContext.PropertyPair) -> None:
      """
      Notes what was given, for Qt's
      'QQmlContext::PropertyPair::PropertyPair(const
      QQmlContext::PropertyPair &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlcontext-propertypair.html#PropertyPair

      Parameters
      ----------

      other : QQmlContext.PropertyPair
        Passed on as a value: Qt reads the C++ QQmlContext::PropertyPair,
        which stays Python's own.
      """
      #  QQmlContext::PropertyPair::PropertyPair(const
      #      QQmlContext::PropertyPair &other)
      self._noteCreation(QQmlContext.PropertyPair, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN11QQmlContext12PropertyPairC1ERKS0_',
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

  #  Qt's 'QList<QQmlContext::PropertyPair>': the list of
  #  QQmlContext::PropertyPair, which 'QList[PropertyPair]' gives. It is made
  #  here, so that there is one as soon as there can be a
  #  QQmlContext::PropertyPair.
  QList.createSpecialization(
      PropertyPair, 'value',
      make='ritual_list_make_QQmlContext__PropertyPair',
      add='ritual_list_add_QQmlContext__PropertyPair',
      size='ritual_list_size_QQmlContext__PropertyPair',
      at='ritual_list_at_QQmlContext__PropertyPair',
      drop='ritual_list_drop_QQmlContext__PropertyPair',
  )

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
    Calls Qt's 'QString QQmlContext::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontext.html#tr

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
    #  QString QQmlContext::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlContext2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlContext'

  #  What C++ makes a QQmlContext of, unasked, where a QQmlContext is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QQmlContext is taken makes one of it;
  #  see 'CuteSpace'.
  __implicit_from__ = ('QQmlEngine', 'QQmlContextPrivate',)

  #  A C++ QQmlContext Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlContext'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQmlContext::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontext.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQmlContext::metaObject() const
    address = self.uglySide.call('ritual_ZNK11QQmlContext10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QQmlContext::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontext.html#isValid
    """
    #  bool QQmlContext::isValid() const
    return self.uglySide.call('ritual_ZNK11QQmlContext7isValidEv')

  def engine(self) -> Optional[QQmlEngine]:
    """
    Calls Qt's 'QQmlEngine *QQmlContext::engine() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontext.html#engine

    Returns
    -------

    Optional[QQmlEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlEngine *QQmlContext::engine() const
    address = self.uglySide.call('ritual_ZNK11QQmlContext6engineEv')
    from . import QQmlEngine
    return QQmlEngine._cuteAt(address)

  def parentContext(self) -> Optional[QQmlContext]:
    """
    Calls Qt's 'QQmlContext *QQmlContext::parentContext() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontext.html#parentContext

    Returns
    -------

    Optional[QQmlContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlContext *QQmlContext::parentContext() const
    address = self.uglySide.call('ritual_ZNK11QQmlContext13parentContextEv')
    return QQmlContext._cuteAt(address)

  def childContexts(self) -> QList[QQmlContext]:
    """
    Calls Qt's 'QList<QQmlContext *> QQmlContext::childContexts() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontext.html#childContexts

    Returns
    -------

    QList[QQmlContext]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlContext *> QQmlContext::childContexts() const
    address = self.uglySide.call('ritual_ZNK11QQmlContext13childContextsEv')
    return QList[QQmlContext]._cuteOwning(address)

  def contextObject(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlContext::contextObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontext.html#contextObject

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlContext::contextObject() const
    address = self.uglySide.call('ritual_ZNK11QQmlContext13contextObjectEv')
    return QObject._cuteAt(address)

  @overload(str)
  def contextProperty(self, name: str) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlContext::contextProperty(const QString &a0)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontext.html#contextProperty

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlContext::contextProperty(const QString &a0) const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlContext15contextPropertyERK7QString', name,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QObject)
  @overload(NoneType)
  def nameForObject(self, object: Optional[QObject]) -> str:
    """
    Calls Qt's 'QString QQmlContext::nameForObject(const QObject *a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontext.html#nameForObject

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
    #  QString QQmlContext::nameForObject(const QObject *a0) const
    return self.uglySide.call(
        'ritual_ZNK11QQmlContext13nameForObjectEPK7QObject',
        self._addressOf(object, 'QObject'),
    )

  @overload(str)
  def objectForName(self, name: str) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlContext::objectForName(const QString &a0)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontext.html#objectForName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlContext::objectForName(const QString &a0) const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlContext13objectForNameERK7QString', name,
    )
    return QObject._cuteAt(address)

  @overload(str)
  def findObjectRecursively(self, id: str) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlContext::findObjectRecursively(const QString
    &id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontext.html#findObjectRecursively

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlContext::findObjectRecursively(const QString &id) const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlContext21findObjectRecursivelyERK7QString', id,
    )
    return QObject._cuteAt(address)

  @overload(str)
  def findObjectsRecursively(self, id: str) -> QList[QObject]:
    """
    Calls Qt's 'QList<QObject *> QQmlContext::findObjectsRecursively(const
    QString &id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontext.html#findObjectsRecursively

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QList[QObject]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QObject *> QQmlContext::findObjectsRecursively(const QString
    #      &id) const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlContext22findObjectsRecursivelyERK7QString', id,
    )
    return QList[QObject]._cuteOwning(address)

  @overload(QUrl)
  def resolvedUrl(self, src: QUrl) -> QUrl:
    """
    Calls Qt's 'QUrl QQmlContext::resolvedUrl(const QUrl &a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontext.html#resolvedUrl

    Parameters
    ----------

    src : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQmlContext::resolvedUrl(const QUrl &a0) const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlContext11resolvedUrlERK4QUrl', self._valueOf(src),
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def baseUrl(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQmlContext::baseUrl() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontext.html#baseUrl

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQmlContext::baseUrl() const
    address = self.uglySide.call('ritual_ZNK11QQmlContext7baseUrlEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  @overload(str)
  def importedScript(self, name: str) -> QJSValue:
    """
    Calls Qt's 'QJSValue QQmlContext::importedScript(const QString &name)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontext.html#importedScript

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QJSValue
      A new cute QJSValue around the copy Qt gave back. Python owns it.
    """
    #  QJSValue QQmlContext::importedScript(const QString &name) const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlContext14importedScriptERK7QString', name,
    )
    from . import QJSValue
    return QJSValue._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QObject)
  @overload(NoneType)
  def setContextObject(self, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQmlContext::setContextObject(QObject *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontext.html#setContextObject

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlContext::setContextObject(QObject *a0)
    self.uglySide.call(
        'ritual_ZN11QQmlContext16setContextObjectEP7QObject',
        self._addressOf(object, 'QObject'),
    )

  @overload(str, QObject)
  @overload(str, NoneType)
  def setContextProperty(self, name: str, value: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQmlContext::setContextProperty(const QString &a0,
    QObject *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontext.html#setContextProperty

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    value : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlContext::setContextProperty(const QString &a0, QObject *a1)
    self.uglySide.call(
        'ritual_ZN11QQmlContext18setContextPropertyERK7QStringP7QObject',
        name, self._addressOf(value, 'QObject'),
    )

  @overload(str, QVariant)
  def setContextProperty(self, name: str, value: QVariant) -> None:
    """
    Calls Qt's 'void QQmlContext::setContextProperty(const QString &a0, const
    QVariant &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontext.html#setContextProperty

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QQmlContext::setContextProperty(const QString &a0, const QVariant
    #      &a1)
    self.uglySide.call(
        'ritual_ZN11QQmlContext18setContextPropertyERK7QStringRK8QVariant',
        name, self._valueOf(value),
    )

  @overload(QList[PropertyPair])
  def setContextProperties(self, properties: QList[PropertyPair]) -> None:
    """
    Calls Qt's 'void QQmlContext::setContextProperties(const
    QList<PropertyPair> &properties)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontext.html#setContextProperties

    Parameters
    ----------

    properties : QList[PropertyPair]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQmlContext::setContextProperties(const QList<PropertyPair>
    #      &properties)
    self.uglySide.call(
        'ritual_ZN11QQmlContext20setContextPropertiesERK5QListINS_12Propert'
        'yPairEE',
        self._valueOf(properties),
    )

  @overload(QUrl)
  def setBaseUrl(self, baseUrl: QUrl) -> None:
    """
    Calls Qt's 'void QQmlContext::setBaseUrl(const QUrl &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontext.html#setBaseUrl

    Parameters
    ----------

    baseUrl : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQmlContext::setBaseUrl(const QUrl &a0)
    self.uglySide.call(
        'ritual_ZN11QQmlContext10setBaseUrlERK4QUrl', self._valueOf(baseUrl),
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
  @overload(NoneType)
  @overload(QQmlEngine, QObject)
  @overload(QQmlEngine, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      parent: Optional[QQmlEngine],
      objParent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QQmlContext::QQmlContext(QQmlEngine
    *parent, QObject *objParent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontext.html#QQmlContext

    Parameters
    ----------

    parent : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    objParent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlContext::QQmlContext(QQmlEngine *parent, QObject *objParent)
    self._noteCreation(QQmlContext, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlContextC1EP10QQmlEngineP7QObject',
        self._addressOf(parent), self._addressOf(objParent, 'QObject'),
    ))

  @overload(THIS)
  @overload(THIS, QObject)
  @overload(THIS, NoneType)
  def __init__(
      self,
      parent: Optional[QQmlContext],
      objParent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QQmlContext::QQmlContext(QQmlContext
    *parent, QObject *objParent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontext.html#QQmlContext

    Parameters
    ----------

    parent : Optional[QQmlContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    objParent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlContext::QQmlContext(QQmlContext *parent, QObject *objParent)
    self._noteCreation(QQmlContext, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlContextC1EPS_P7QObject',
        self._addressOf(parent), self._addressOf(objParent, 'QObject'),
    ))

  @overload(QQmlContextPrivate)
  @overload(QQmlContextPrivate, QObject)
  @overload(QQmlContextPrivate, NoneType)
  def __init__(
      self,
      dd: QQmlContextPrivate,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlContext::QQmlContext(QQmlContextPrivate &dd, QObject *parent)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontext.html#QQmlContext

    Parameters
    ----------

    dd : QQmlContextPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlContext::QQmlContext(QQmlContextPrivate &dd, QObject *parent)
    self._noteCreation(QQmlContext, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlContextC1ER18QQmlContextPrivateP7QObject',
        self._addressOf(dd), self._addressOf(parent, 'QObject'),
    ))

  @overload(QQmlEngine, bool)
  @overload(NoneType, bool)
  def __init__(self, a0: Optional[QQmlEngine], parent: bool) -> None:
    """
    Notes what was given, for Qt's 'QQmlContext::QQmlContext(QQmlEngine *a0,
    bool a1)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontext.html#QQmlContext

    Parameters
    ----------

    a0 : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : bool
      Passed on as it is.
    """
    #  QQmlContext::QQmlContext(QQmlEngine *a0, bool a1)
    self._noteCreation(QQmlContext, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlContextC1EP10QQmlEngineb',
        self._addressOf(a0), parent,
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

  def d_func(self) -> Optional[QQmlContextPrivate]:
    """
    Calls Qt's 'QQmlContextPrivate *QQmlContext::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontext.html#d_func

    Returns
    -------

    Optional[QQmlContextPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlContextPrivate *QQmlContext::d_func()
    address = self.uglySide.call('ritual_ZN11QQmlContext6d_funcEv')
    from . import QQmlContextPrivate
    return QQmlContextPrivate._cuteAt(address)


#  Qt's 'QList<QQmlContext *>': the list of QQmlContext, which
#  'QList[QQmlContext]' gives. It is made here, so that there is one as soon
#  as there can be a QQmlContext.
QList.createSpecialization(
    QQmlContext, 'address',
    make='ritual_list_make_QQmlContext_ptr',
    add='ritual_list_add_QQmlContext_ptr',
    size='ritual_list_size_QQmlContext_ptr',
    at='ritual_list_at_QQmlContext_ptr',
    drop='ritual_list_drop_QQmlContext_ptr',
)
