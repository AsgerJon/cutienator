"""
QPlatformNativeInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/qpa/qplatformnativeinterface.h, Qt 6.12.0. Changes made
#  here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QMap, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QMetaObject, QVariant
  from . import QBackingStore, QCursor, QOpenGLContext, QPlatformWindow
  from . import QScreen, QWindow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBackingStore = WAIT['QBackingStore']
  QByteArray = WAIT['QByteArray']
  QCursor = WAIT['QCursor']
  QOpenGLContext = WAIT['QOpenGLContext']
  QPlatformWindow = WAIT['QPlatformWindow']
  QScreen = WAIT['QScreen']
  QVariant = WAIT['QVariant']
  QWindow = WAIT['QWindow']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlatformNativeInterface(QObject):
  """
  The cute side of Qt's QPlatformNativeInterface: a plain Python object
  standing in front of one C++ QPlatformNativeInterface.

  It is built on the cute 'QObject', as Qt's QPlatformNativeInterface is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QPlatformNativeInterface that has a ritual and that
  Python can call so far, 18 names in all: 'metaObject', 'tr',
  'nativeResourceForIntegration', 'nativeResourceForContext',
  'nativeResourceForScreen', 'nativeResourceForWindow',
  'nativeResourceForBackingStore', 'nativeResourceForCursor',
  'nativeResourceFunctionForIntegration', 'nativeResourceFunctionForContext',
  'nativeResourceFunctionForScreen', 'nativeResourceFunctionForWindow',
  'nativeResourceFunctionForBackingStore', 'platformFunction',
  'windowProperties', 'windowProperty', 'setWindowProperty',
  'windowPropertyChanged'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QPlatformNativeInterface::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QPlatformNativeInterface::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 24 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QPlatformNativeInterface is created at the first use, not by
    'QPlatformNativeInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPlatformNativeInterface.
  - Qt tells when it has removed the C++ QPlatformNativeInterface. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - A class of a program built on QPlatformNativeInterface writes a function
    of '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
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
    Calls Qt's 'QString QPlatformNativeInterface::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformnativeinterface.html#tr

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
    #  QString QPlatformNativeInterface::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN24QPlatformNativeInterface2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformNativeInterface'
  #  The signals Qt declares in QPlatformNativeInterface, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('windowPropertyChanged',)

  #  A C++ QPlatformNativeInterface Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPlatformNativeInterface'

  #  The functions Qt calls itself that QPlatformNativeInterface is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'nativeResourceForIntegration': (
          ('_ZN24QPlatformNativeInterface28nativeResourceForIntegrationERK1'
           '0QByteArray',
           ('address', 'memory', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'nativeResourceForContext': (
          ('_ZN24QPlatformNativeInterface24nativeResourceForContextERK10QBy'
           'teArrayP14QOpenGLContext',
           ('address', 'memory', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
               ('address', 'address', 'QtGui:QOpenGLContext'),
           )),
      ),
      'nativeResourceForScreen': (
          ('_ZN24QPlatformNativeInterface23nativeResourceForScreenERK10QByt'
           'eArrayP7QScreen',
           ('address', 'memory', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
               ('address', 'address', 'QtGui:QScreen'),
           )),
      ),
      'nativeResourceForWindow': (
          ('_ZN24QPlatformNativeInterface23nativeResourceForWindowERK10QByt'
           'eArrayP7QWindow',
           ('address', 'memory', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
               ('address', 'address', 'QtGui:QWindow'),
           )),
      ),
      'nativeResourceForBackingStore': (
          ('_ZN24QPlatformNativeInterface29nativeResourceForBackingStoreERK'
           '10QByteArrayP13QBackingStore',
           ('address', 'memory', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
               ('address', 'address', 'QtGui:QBackingStore'),
           )),
      ),
      'nativeResourceForCursor': (
          ('_ZN24QPlatformNativeInterface23nativeResourceForCursorERK10QByt'
           'eArrayRK7QCursor',
           ('address', 'memory', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
               ('address', 'value', 'QtGui:QCursor'),
           )),
      ),
      'nativeResourceFunctionForIntegration': (
          ('_ZN24QPlatformNativeInterface36nativeResourceFunctionForIntegra'
           'tionERK10QByteArray',
           ('address', 'memory', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'nativeResourceFunctionForContext': (
          ('_ZN24QPlatformNativeInterface32nativeResourceFunctionForContext'
           'ERK10QByteArray',
           ('address', 'memory', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'nativeResourceFunctionForScreen': (
          ('_ZN24QPlatformNativeInterface31nativeResourceFunctionForScreenE'
           'RK10QByteArray',
           ('address', 'memory', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'nativeResourceFunctionForWindow': (
          ('_ZN24QPlatformNativeInterface31nativeResourceFunctionForWindowE'
           'RK10QByteArray',
           ('address', 'memory', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'nativeResourceFunctionForBackingStore': (
          ('_ZN24QPlatformNativeInterface37nativeResourceFunctionForBacking'
           'StoreERK10QByteArray',
           ('address', 'memory', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'platformFunction': (
          ('_ZNK24QPlatformNativeInterface16platformFunctionERK10QByteArray',
           ('address', 'memory', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'windowProperties': (
          ('_ZNK24QPlatformNativeInterface16windowPropertiesEP15QPlatformWi'
           'ndow',
           ('address', 'map', 'QMap|text|QtCore:QVariant'),
           (
               ('address', 'address', 'QtGui:QPlatformWindow'),
           )),
      ),
      'windowProperty': (
          ('_ZNK24QPlatformNativeInterface14windowPropertyEP15QPlatformWind'
           'owRK7QString',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('address', 'address', 'QtGui:QPlatformWindow'),
               ('address', 'text', ''),
           )),
          ('_ZNK24QPlatformNativeInterface14windowPropertyEP15QPlatformWind'
           'owRK7QStringRK8QVariant',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('address', 'address', 'QtGui:QPlatformWindow'),
               ('address', 'text', ''),
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
      'setWindowProperty': (
          ('_ZN24QPlatformNativeInterface17setWindowPropertyEP15QPlatformWi'
           'ndowRK7QStringRK8QVariant',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPlatformWindow'),
               ('address', 'text', ''),
               ('address', 'value', 'QtCore:QVariant'),
           )),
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
    Calls Qt's 'const QMetaObject *QPlatformNativeInterface::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformnativeinterface.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QPlatformNativeInterface::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK24QPlatformNativeInterface10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(QByteArray)
  def platformFunction(self, function: QByteArray) -> Optional[int]:
    """
    Calls Qt's 'QFunctionPointer
    QPlatformNativeInterface::platformFunction(const QByteArray &function)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformnativeinterface.html#platformFunction

    Parameters
    ----------

    function : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void (*)()', as a number; None when Qt
      gave back no address.
    """
    #  QFunctionPointer QPlatformNativeInterface::platformFunction(const
    #      QByteArray &function) const
    ritual = (
        'ritual_ZNK24QPlatformNativeInterface16platformFunctionERK10QByteAr'
        'ray')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK24QPlatformNativeInterface16platformFunctionERK10Q'
          'ByteArray')
    return self.uglySide.call(ritual, self._valueOf(function))

  @overload(QPlatformWindow)
  @overload(NoneType)
  def windowProperties(
      self,
      window: Optional[QPlatformWindow],
  ) -> QMap[str, QVariant]:
    """
    Calls Qt's 'QVariantMap
    QPlatformNativeInterface::windowProperties(QPlatformWindow *window)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformnativeinterface.html#windowProperties

    Parameters
    ----------

    window : Optional[QPlatformWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QMap[str, QVariant]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QVariantMap QPlatformNativeInterface::windowProperties(QPlatformWindow
    #      *window) const
    ritual = (
        'ritual_ZNK24QPlatformNativeInterface16windowPropertiesEP15QPlatfor'
        'mWindow')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK24QPlatformNativeInterface16windowPropertiesEP15QP'
          'latformWindow')
    address = self.uglySide.call(ritual, self._addressOf(window))
    from ..QtCore import QVariant
    return QMap[str, QVariant]._cuteOwning(address)

  @overload(QPlatformWindow, str)
  @overload(NoneType, str)
  def windowProperty(
      self,
      window: Optional[QPlatformWindow],
      name: str,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant
    QPlatformNativeInterface::windowProperty(QPlatformWindow *window, const
    QString &name) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformnativeinterface.html#windowProperty

    Parameters
    ----------

    window : Optional[QPlatformWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QPlatformNativeInterface::windowProperty(QPlatformWindow
    #      *window, const QString &name) const
    ritual = (
        'ritual_ZNK24QPlatformNativeInterface14windowPropertyEP15QPlatformW'
        'indowRK7QString')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK24QPlatformNativeInterface14windowPropertyEP15QPla'
          'tformWindowRK7QString')
    address = self.uglySide.call(ritual, self._addressOf(window), name)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QPlatformWindow, str, QVariant)
  @overload(NoneType, str, QVariant)
  def windowProperty(
      self,
      window: Optional[QPlatformWindow],
      name: str,
      defaultValue: QVariant,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant
    QPlatformNativeInterface::windowProperty(QPlatformWindow *window, const
    QString &name, const QVariant &defaultValue) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformnativeinterface.html#windowProperty

    Parameters
    ----------

    window : Optional[QPlatformWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : str
      Passed on as it is: a QString is made of it for the call.

    defaultValue : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QPlatformNativeInterface::windowProperty(QPlatformWindow
    #      *window, const QString &name, const QVariant &defaultValue) const
    ritual = (
        'ritual_ZNK24QPlatformNativeInterface14windowPropertyEP15QPlatformW'
        'indowRK7QStringRK8QVariant')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK24QPlatformNativeInterface14windowPropertyEP15QPla'
          'tformWindowRK7QStringRK8QVariant')
    address = self.uglySide.call(
        ritual, self._addressOf(window), name, self._valueOf(defaultValue),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QPlatformWindow, str, QVariant)
  @overload(NoneType, str, QVariant)
  def setWindowProperty(
      self,
      window: Optional[QPlatformWindow],
      name: str,
      value: QVariant,
  ) -> None:
    """
    Calls Qt's 'void
    QPlatformNativeInterface::setWindowProperty(QPlatformWindow *window,
    const QString &name, const QVariant &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformnativeinterface.html#setWindowProperty

    Parameters
    ----------

    window : Optional[QPlatformWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : str
      Passed on as it is: a QString is made of it for the call.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QPlatformNativeInterface::setWindowProperty(QPlatformWindow
    #      *window, const QString &name, const QVariant &value)
    ritual = (
        'ritual_ZN24QPlatformNativeInterface17setWindowPropertyEP15QPlatfor'
        'mWindowRK7QStringRK8QVariant')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QPlatformNativeInterface17setWindowPropertyEP15QP'
          'latformWindowRK7QStringRK8QVariant')
    self.uglySide.call(
        ritual, self._addressOf(window), name, self._valueOf(value),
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
    Notes what was given, for Qt's
    'QPlatformNativeInterface::QPlatformNativeInterface()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformnativeinterface.html
    """
    #  QPlatformNativeInterface::QPlatformNativeInterface()
    self._noteCreation(QPlatformNativeInterface, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN24QPlatformNativeInterfaceC1Ev',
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

  @overload(QByteArray)
  def nativeResourceForIntegration(
      self,
      resource: QByteArray,
  ) -> Optional[int]:
    """
    Calls Qt's 'void
    *QPlatformNativeInterface::nativeResourceForIntegration(const QByteArray
    &resource)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformnativeinterface.html

    Parameters
    ----------

    resource : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QPlatformNativeInterface::nativeResourceForIntegration(const
    #      QByteArray &resource)
    ritual = (
        'ritual_ZN24QPlatformNativeInterface28nativeResourceForIntegrationE'
        'RK10QByteArray')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QPlatformNativeInterface28nativeResourceForIntegr'
          'ationERK10QByteArray')
    return self.uglySide.call(ritual, self._valueOf(resource))

  @overload(QByteArray, QOpenGLContext)
  @overload(QByteArray, NoneType)
  def nativeResourceForContext(
      self,
      resource: QByteArray,
      context: Optional[QOpenGLContext],
  ) -> Optional[int]:
    """
    Calls Qt's 'void
    *QPlatformNativeInterface::nativeResourceForContext(const QByteArray
    &resource, QOpenGLContext *context)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformnativeinterface.html

    Parameters
    ----------

    resource : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    context : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QPlatformNativeInterface::nativeResourceForContext(const
    #      QByteArray &resource, QOpenGLContext *context)
    ritual = (
        'ritual_ZN24QPlatformNativeInterface24nativeResourceForContextERK10'
        'QByteArrayP14QOpenGLContext')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QPlatformNativeInterface24nativeResourceForContex'
          'tERK10QByteArrayP14QOpenGLContext')
    return self.uglySide.call(
        ritual, self._valueOf(resource), self._addressOf(context),
    )

  @overload(QByteArray, QScreen)
  @overload(QByteArray, NoneType)
  def nativeResourceForScreen(
      self,
      resource: QByteArray,
      screen: Optional[QScreen],
  ) -> Optional[int]:
    """
    Calls Qt's 'void *QPlatformNativeInterface::nativeResourceForScreen(const
    QByteArray &resource, QScreen *screen)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformnativeinterface.html

    Parameters
    ----------

    resource : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    screen : Optional[QScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QPlatformNativeInterface::nativeResourceForScreen(const
    #      QByteArray &resource, QScreen *screen)
    ritual = (
        'ritual_ZN24QPlatformNativeInterface23nativeResourceForScreenERK10Q'
        'ByteArrayP7QScreen')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QPlatformNativeInterface23nativeResourceForScreen'
          'ERK10QByteArrayP7QScreen')
    return self.uglySide.call(
        ritual, self._valueOf(resource), self._addressOf(screen),
    )

  @overload(QByteArray, QWindow)
  @overload(QByteArray, NoneType)
  def nativeResourceForWindow(
      self,
      resource: QByteArray,
      window: Optional[QWindow],
  ) -> Optional[int]:
    """
    Calls Qt's 'void *QPlatformNativeInterface::nativeResourceForWindow(const
    QByteArray &resource, QWindow *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformnativeinterface.html

    Parameters
    ----------

    resource : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QPlatformNativeInterface::nativeResourceForWindow(const
    #      QByteArray &resource, QWindow *window)
    ritual = (
        'ritual_ZN24QPlatformNativeInterface23nativeResourceForWindowERK10Q'
        'ByteArrayP7QWindow')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QPlatformNativeInterface23nativeResourceForWindow'
          'ERK10QByteArrayP7QWindow')
    return self.uglySide.call(
        ritual, self._valueOf(resource), self._addressOf(window),
    )

  @overload(QByteArray, QBackingStore)
  @overload(QByteArray, NoneType)
  def nativeResourceForBackingStore(
      self,
      resource: QByteArray,
      backingStore: Optional[QBackingStore],
  ) -> Optional[int]:
    """
    Calls Qt's 'void
    *QPlatformNativeInterface::nativeResourceForBackingStore(const QByteArray
    &resource, QBackingStore *backingStore)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformnativeinterface.html

    Parameters
    ----------

    resource : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    backingStore : Optional[QBackingStore]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QPlatformNativeInterface::nativeResourceForBackingStore(const
    #      QByteArray &resource, QBackingStore *backingStore)
    ritual = (
        'ritual_ZN24QPlatformNativeInterface29nativeResourceForBackingStore'
        'ERK10QByteArrayP13QBackingStore')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QPlatformNativeInterface29nativeResourceForBackin'
          'gStoreERK10QByteArrayP13QBackingStore')
    return self.uglySide.call(
        ritual, self._valueOf(resource), self._addressOf(backingStore),
    )

  @overload(QByteArray, QCursor)
  def nativeResourceForCursor(
      self,
      resource: QByteArray,
      cursor: QCursor,
  ) -> Optional[int]:
    """
    Calls Qt's 'void *QPlatformNativeInterface::nativeResourceForCursor(const
    QByteArray &resource, const QCursor &cursor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformnativeinterface.html

    Parameters
    ----------

    resource : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    cursor : QCursor
      Passed on as a value: Qt reads the C++ QCursor, which stays Python's
      own.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QPlatformNativeInterface::nativeResourceForCursor(const
    #      QByteArray &resource, const QCursor &cursor)
    ritual = (
        'ritual_ZN24QPlatformNativeInterface23nativeResourceForCursorERK10Q'
        'ByteArrayRK7QCursor')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QPlatformNativeInterface23nativeResourceForCursor'
          'ERK10QByteArrayRK7QCursor')
    return self.uglySide.call(
        ritual, self._valueOf(resource), self._valueOf(cursor),
    )

  @overload(QByteArray)
  def nativeResourceFunctionForIntegration(
      self,
      resource: QByteArray,
  ) -> Optional[int]:
    """
    Calls Qt's 'NativeResourceForIntegrationFunction
    QPlatformNativeInterface::nativeResourceFunctionForIntegration(const
    QByteArray &resource)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformnativeinterface.html

    Parameters
    ----------

    resource : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *(*)()', as a number; None when Qt
      gave back no address.
    """
    #  NativeResourceForIntegrationFunction
    #      QPlatformNativeInterface::nativeResourceFunctionForIntegration(
    #      const QByteArray &resource)
    ritual = (
        'ritual_ZN24QPlatformNativeInterface36nativeResourceFunctionForInte'
        'grationERK10QByteArray')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QPlatformNativeInterface36nativeResourceFunctionF'
          'orIntegrationERK10QByteArray')
    return self.uglySide.call(ritual, self._valueOf(resource))

  @overload(QByteArray)
  def nativeResourceFunctionForContext(
      self,
      resource: QByteArray,
  ) -> Optional[int]:
    """
    Calls Qt's 'NativeResourceForContextFunction
    QPlatformNativeInterface::nativeResourceFunctionForContext(const
    QByteArray &resource)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformnativeinterface.html

    Parameters
    ----------

    resource : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *(*)(QOpenGLContext *)', as a number;
      None when Qt gave back no address.
    """
    #  NativeResourceForContextFunction
    #      QPlatformNativeInterface::nativeResourceFunctionForContext(const
    #      QByteArray &resource)
    ritual = (
        'ritual_ZN24QPlatformNativeInterface32nativeResourceFunctionForCont'
        'extERK10QByteArray')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QPlatformNativeInterface32nativeResourceFunctionF'
          'orContextERK10QByteArray')
    return self.uglySide.call(ritual, self._valueOf(resource))

  @overload(QByteArray)
  def nativeResourceFunctionForScreen(
      self,
      resource: QByteArray,
  ) -> Optional[int]:
    """
    Calls Qt's 'NativeResourceForScreenFunction
    QPlatformNativeInterface::nativeResourceFunctionForScreen(const
    QByteArray &resource)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformnativeinterface.html

    Parameters
    ----------

    resource : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *(*)(QScreen *)', as a number; None
      when Qt gave back no address.
    """
    #  NativeResourceForScreenFunction
    #      QPlatformNativeInterface::nativeResourceFunctionForScreen(const
    #      QByteArray &resource)
    ritual = (
        'ritual_ZN24QPlatformNativeInterface31nativeResourceFunctionForScre'
        'enERK10QByteArray')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QPlatformNativeInterface31nativeResourceFunctionF'
          'orScreenERK10QByteArray')
    return self.uglySide.call(ritual, self._valueOf(resource))

  @overload(QByteArray)
  def nativeResourceFunctionForWindow(
      self,
      resource: QByteArray,
  ) -> Optional[int]:
    """
    Calls Qt's 'NativeResourceForWindowFunction
    QPlatformNativeInterface::nativeResourceFunctionForWindow(const
    QByteArray &resource)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformnativeinterface.html

    Parameters
    ----------

    resource : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *(*)(QWindow *)', as a number; None
      when Qt gave back no address.
    """
    #  NativeResourceForWindowFunction
    #      QPlatformNativeInterface::nativeResourceFunctionForWindow(const
    #      QByteArray &resource)
    ritual = (
        'ritual_ZN24QPlatformNativeInterface31nativeResourceFunctionForWind'
        'owERK10QByteArray')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QPlatformNativeInterface31nativeResourceFunctionF'
          'orWindowERK10QByteArray')
    return self.uglySide.call(ritual, self._valueOf(resource))

  @overload(QByteArray)
  def nativeResourceFunctionForBackingStore(
      self,
      resource: QByteArray,
  ) -> Optional[int]:
    """
    Calls Qt's 'NativeResourceForBackingStoreFunction
    QPlatformNativeInterface::nativeResourceFunctionForBackingStore(const
    QByteArray &resource)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformnativeinterface.html

    Parameters
    ----------

    resource : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *(*)(QBackingStore *)', as a number;
      None when Qt gave back no address.
    """
    #  NativeResourceForBackingStoreFunction
    #      QPlatformNativeInterface::nativeResourceFunctionForBackingStore(
    #      const QByteArray &resource)
    ritual = (
        'ritual_ZN24QPlatformNativeInterface37nativeResourceFunctionForBack'
        'ingStoreERK10QByteArray')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QPlatformNativeInterface37nativeResourceFunctionF'
          'orBackingStoreERK10QByteArray')
    return self.uglySide.call(ritual, self._valueOf(resource))

  @overload(QPlatformWindow, str)
  @overload(NoneType, str)
  def windowPropertyChanged(
      self,
      window: Optional[QPlatformWindow],
      propertyName: str,
  ) -> None:
    """
    Calls Qt's 'void
    QPlatformNativeInterface::windowPropertyChanged(QPlatformWindow *window,
    const QString &propertyName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformnativeinterface.html

    Parameters
    ----------

    window : Optional[QPlatformWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    propertyName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QPlatformNativeInterface::windowPropertyChanged(QPlatformWindow
    #      *window, const QString &propertyName)
    self.uglySide.call(
        'ritual_ZN24QPlatformNativeInterface21windowPropertyChangedEP15QPla'
        'tformWindowRK7QString',
        self._addressOf(window), propertyName,
    )
