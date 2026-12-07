"""
QOpenGLContext binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qopenglcontext.h, Qt 6.12.0. Changes made here are lost, save
#  'nativeInterface', 'setTextureFunctions', written by hand on 2026-12-06
#  and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Never, Optional

  from ..QtCore import QByteArray, QMetaObject
  from . import QOpenGLContextGroup, QOpenGLContextPrivate
  from . import QOpenGLExtraFunctions, QOpenGLFunctions
  from . import QPlatformOpenGLContext, QScreen, QSurface, QSurfaceFormat
  from ..QtOpenGL import QOpenGLTextureHelper
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QScreen = WAIT['QScreen']
  QSurface = WAIT['QSurface']
  QSurfaceFormat = WAIT['QSurfaceFormat']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpenGLContext(QObject):
  """
  The cute side of Qt's QOpenGLContext: a plain Python object standing in
  front of one C++ QOpenGLContext.

  It is built on the cute 'QObject', as Qt's QOpenGLContext is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QOpenGLContext that has a ritual and that Python can
  call so far, 36 names in all: 'metaObject', 'tr', 'd_func', 'setFormat',
  'setShareContext', 'setScreen', 'create', 'isValid', 'format',
  'shareContext', 'shareGroup', 'screen', 'defaultFramebufferObject',
  'makeCurrent', 'doneCurrent', 'swapBuffers', 'getProcAddress', 'surface',
  'currentContext', 'areSharing', 'handle', 'shareHandle', 'functions',
  'extraFunctions', 'extensions', 'hasExtension', 'openGLModuleType',
  'isOpenGLES', 'supportsThreadedOpenGL', 'globalShareContext',
  'resolveInterface', 'aboutToBeDestroyed', 'textureFunctions', 'destroy',
  'nativeInterface', 'setTextureFunctions'. It can be made from Python, in 1
  way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QOpenGLContext::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QOpenGLContext::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'const QOpenGLContextPrivate *QOpenGLContext::d_func() const': takes
    in Python what 'QOpenGLContextPrivate *QOpenGLContext::d_func()' takes.
  - Qt's 'QOpenGLContext::~QOpenGLContext()': the destructor: Python never
    removes a C++ QOpenGLContext.

  What has no ritual
  ------------------

  2 of the 44 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QOpenGLContext is created at the first use, not by
    'QOpenGLContext(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOpenGLContext.
  - Qt tells when it has removed the C++ QOpenGLContext. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Qt's 'setTextureFunctions', which takes a std::function, is written
    by hand: it takes any function of Python, called with nothing, or
    None, as 'context.setTextureFunctions(helper, lambda: ...)'. Python
    holds the function as long as Qt keeps it; see 'setTextureFunctions'.
  - Qt's templates choosing a type at the call, 'nativeInterface', are
    written by hand: the type is an argument, as
    'nativeInterface<QNativeInterface::QEGLContext>()' is
    'nativeInterface(QNativeInterface.QEGLContext)'. It gives the cute
    object of that class standing for Qt's own native interface, or None
    where the context has none of that class. A class that is no native
    interface Qt declares for a QOpenGLContext is refused with 'TypeError',
    and never reaches C++.
  """

  #  The enums Qt writes inside QOpenGLContext, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class OpenGLModuleType(CuteNum):
    """
    The enum 'QOpenGLContext::OpenGLModuleType' of Qt, with the 2 names Qt
    gives in it.
    """

    LibGL = Kee[int](0)
    LibGLES = Kee[int](1)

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
    Calls Qt's 'QString QOpenGLContext::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#tr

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
    #  QString QOpenGLContext::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN14QOpenGLContext2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def currentContext() -> Optional[QOpenGLContext]:
    """
    Calls Qt's 'QOpenGLContext *QOpenGLContext::currentContext()'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#currentContext

    Returns
    -------

    Optional[QOpenGLContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGLContext *QOpenGLContext::currentContext()
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN14QOpenGLContext14currentContextEv',
    )
    return QOpenGLContext._cuteAt(address)

  @staticmethod
  @overload(THIS, THIS)
  @overload(THIS, NoneType)
  @overload(NoneType, THIS)
  @overload(NoneType, NoneType)
  def areSharing(
      first: Optional[QOpenGLContext],
      second: Optional[QOpenGLContext],
  ) -> bool:
    """
    Calls Qt's 'bool QOpenGLContext::areSharing(QOpenGLContext *first,
    QOpenGLContext *second)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#areSharing

    Parameters
    ----------

    first : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    second : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QOpenGLContext::areSharing(QOpenGLContext *first, QOpenGLContext
    #      *second)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN14QOpenGLContext10areSharingEPS_S0_',
        CuteMixin._addressOf(first), CuteMixin._addressOf(second),
    )

  @staticmethod
  def openGLModuleType() -> OpenGLModuleType:
    """
    Calls Qt's 'OpenGLModuleType QOpenGLContext::openGLModuleType()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcontext.html#openGLModuleType

    Returns
    -------

    OpenGLModuleType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'OpenGLModuleType(number)'
      gives.
    """
    #  OpenGLModuleType QOpenGLContext::openGLModuleType()
    return QOpenGLContext.OpenGLModuleType(Rituals.callFrom(
        'QtGui', 'ritual_ZN14QOpenGLContext16openGLModuleTypeEv',
    ))

  @staticmethod
  def supportsThreadedOpenGL() -> bool:
    """
    Calls Qt's 'bool QOpenGLContext::supportsThreadedOpenGL()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcontext.html#supportsThreadedOpenGL
    """
    #  bool QOpenGLContext::supportsThreadedOpenGL()
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN14QOpenGLContext22supportsThreadedOpenGLEv',
    )

  @staticmethod
  def globalShareContext() -> Optional[QOpenGLContext]:
    """
    Calls Qt's 'QOpenGLContext *QOpenGLContext::globalShareContext()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcontext.html#globalShareContext

    Returns
    -------

    Optional[QOpenGLContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGLContext *QOpenGLContext::globalShareContext()
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN14QOpenGLContext18globalShareContextEv',
    )
    return QOpenGLContext._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLContext'
  #  The signals Qt declares in QOpenGLContext, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('aboutToBeDestroyed',)

  #  A C++ QOpenGLContext Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QOpenGLContext'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QOpenGLContext::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QOpenGLContext::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QOpenGLContext10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QOpenGLContext::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#isValid
    """
    #  bool QOpenGLContext::isValid() const
    return self.uglySide.call('ritual_ZNK14QOpenGLContext7isValidEv')

  def format(self) -> QSurfaceFormat:
    """
    Calls Qt's 'QSurfaceFormat QOpenGLContext::format() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#format

    Returns
    -------

    QSurfaceFormat
      A new cute QSurfaceFormat around the copy Qt gave back. Python owns it.
    """
    #  QSurfaceFormat QOpenGLContext::format() const
    address = self.uglySide.call('ritual_ZNK14QOpenGLContext6formatEv')
    from . import QSurfaceFormat
    return QSurfaceFormat._cuteOwning(address)

  def shareContext(self) -> Optional[QOpenGLContext]:
    """
    Calls Qt's 'QOpenGLContext *QOpenGLContext::shareContext() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#shareContext

    Returns
    -------

    Optional[QOpenGLContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGLContext *QOpenGLContext::shareContext() const
    address = self.uglySide.call(
        'ritual_ZNK14QOpenGLContext12shareContextEv',
    )
    return QOpenGLContext._cuteAt(address)

  def shareGroup(self) -> Optional[QOpenGLContextGroup]:
    """
    Calls Qt's 'QOpenGLContextGroup *QOpenGLContext::shareGroup() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#shareGroup

    Returns
    -------

    Optional[QOpenGLContextGroup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGLContextGroup *QOpenGLContext::shareGroup() const
    address = self.uglySide.call('ritual_ZNK14QOpenGLContext10shareGroupEv')
    from . import QOpenGLContextGroup
    return QOpenGLContextGroup._cuteAt(address)

  def screen(self) -> Optional[QScreen]:
    """
    Calls Qt's 'QScreen *QOpenGLContext::screen() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#screen

    Returns
    -------

    Optional[QScreen]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScreen *QOpenGLContext::screen() const
    address = self.uglySide.call('ritual_ZNK14QOpenGLContext6screenEv')
    from . import QScreen
    return QScreen._cuteAt(address)

  def defaultFramebufferObject(self) -> int:
    """
    Calls Qt's 'GLuint QOpenGLContext::defaultFramebufferObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcontext.html#defaultFramebufferObject
    """
    #  GLuint QOpenGLContext::defaultFramebufferObject() const
    return self.uglySide.call(
        'ritual_ZNK14QOpenGLContext24defaultFramebufferObjectEv',
    )

  @overload(QByteArray)
  def getProcAddress(self, procName: QByteArray) -> Optional[int]:
    """
    Calls Qt's 'QFunctionPointer QOpenGLContext::getProcAddress(const
    QByteArray &procName) const'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#getProcAddress

    Parameters
    ----------

    procName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void (*)()', as a number; None when Qt
      gave back no address.
    """
    #  QFunctionPointer QOpenGLContext::getProcAddress(const QByteArray
    #      &procName) const
    return self.uglySide.call(
        'ritual_ZNK14QOpenGLContext14getProcAddressERK10QByteArray',
        self._valueOf(procName),
    )

  @overload(str)
  @overload(NoneType)
  def getProcAddress(self, procName: Optional[str]) -> Optional[int]:
    """
    Calls Qt's 'QFunctionPointer QOpenGLContext::getProcAddress(const char
    *procName) const'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#getProcAddress

    Parameters
    ----------

    procName : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void (*)()', as a number; None when Qt
      gave back no address.
    """
    #  QFunctionPointer QOpenGLContext::getProcAddress(const char *procName)
    #      const
    return self.uglySide.call(
        'ritual_ZNK14QOpenGLContext14getProcAddressEPKc',
        self._bytesOf(procName),
    )

  def surface(self) -> Optional[QSurface]:
    """
    Calls Qt's 'QSurface *QOpenGLContext::surface() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#surface

    Returns
    -------

    Optional[QSurface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSurface *QOpenGLContext::surface() const
    address = self.uglySide.call('ritual_ZNK14QOpenGLContext7surfaceEv')
    from . import QSurface
    return QSurface._cuteAt(address)

  def handle(self) -> Optional[QPlatformOpenGLContext]:
    """
    Calls Qt's 'QPlatformOpenGLContext *QOpenGLContext::handle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#handle

    Returns
    -------

    Optional[QPlatformOpenGLContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformOpenGLContext *QOpenGLContext::handle() const
    address = self.uglySide.call('ritual_ZNK14QOpenGLContext6handleEv')
    from . import QPlatformOpenGLContext
    return QPlatformOpenGLContext._cuteAt(address)

  def shareHandle(self) -> Optional[QPlatformOpenGLContext]:
    """
    Calls Qt's 'QPlatformOpenGLContext *QOpenGLContext::shareHandle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#shareHandle

    Returns
    -------

    Optional[QPlatformOpenGLContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformOpenGLContext *QOpenGLContext::shareHandle() const
    address = self.uglySide.call('ritual_ZNK14QOpenGLContext11shareHandleEv')
    from . import QPlatformOpenGLContext
    return QPlatformOpenGLContext._cuteAt(address)

  def functions(self) -> Optional[QOpenGLFunctions]:
    """
    Calls Qt's 'QOpenGLFunctions *QOpenGLContext::functions() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#functions

    Returns
    -------

    Optional[QOpenGLFunctions]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGLFunctions *QOpenGLContext::functions() const
    address = self.uglySide.call('ritual_ZNK14QOpenGLContext9functionsEv')
    from . import QOpenGLFunctions
    return QOpenGLFunctions._cuteAt(address)

  def extraFunctions(self) -> Optional[QOpenGLExtraFunctions]:
    """
    Calls Qt's 'QOpenGLExtraFunctions *QOpenGLContext::extraFunctions()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#extraFunctions

    Returns
    -------

    Optional[QOpenGLExtraFunctions]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGLExtraFunctions *QOpenGLContext::extraFunctions() const
    address = self.uglySide.call(
        'ritual_ZNK14QOpenGLContext14extraFunctionsEv',
    )
    from . import QOpenGLExtraFunctions
    return QOpenGLExtraFunctions._cuteAt(address)

  def extensions(self) -> QSet[QByteArray]:
    """
    Calls Qt's 'QSet<QByteArray> QOpenGLContext::extensions() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#extensions

    Returns
    -------

    QSet[QByteArray]
      A new cute set around the copy Qt gave back. Python owns it.
    """
    #  QSet<QByteArray> QOpenGLContext::extensions() const
    address = self.uglySide.call('ritual_ZNK14QOpenGLContext10extensionsEv')
    from ..QtCore import QByteArray
    return QSet[QByteArray]._cuteOwning(address)

  @overload(QByteArray)
  def hasExtension(self, extension: QByteArray) -> bool:
    """
    Calls Qt's 'bool QOpenGLContext::hasExtension(const QByteArray
    &extension) const'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#hasExtension

    Parameters
    ----------

    extension : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool QOpenGLContext::hasExtension(const QByteArray &extension) const
    return self.uglySide.call(
        'ritual_ZNK14QOpenGLContext12hasExtensionERK10QByteArray',
        self._valueOf(extension),
    )

  def isOpenGLES(self) -> bool:
    """
    Calls Qt's 'bool QOpenGLContext::isOpenGLES() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#isOpenGLES
    """
    #  bool QOpenGLContext::isOpenGLES() const
    return self.uglySide.call('ritual_ZNK14QOpenGLContext10isOpenGLESEv')

  @overload(str, int)
  @overload(NoneType, int)
  def resolveInterface(
      self,
      name: Optional[str],
      revision: int,
  ) -> Optional[int]:
    """
    Calls Qt's 'void *QOpenGLContext::resolveInterface(const char *name, int
    revision) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcontext.html#resolveInterface

    Parameters
    ----------

    name : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    revision : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QOpenGLContext::resolveInterface(const char *name, int revision)
    #      const
    return self.uglySide.call(
        'ritual_ZNK14QOpenGLContext16resolveInterfaceEPKci',
        self._bytesOf(name), revision,
    )

  def textureFunctions(self) -> Optional[QOpenGLTextureHelper]:
    """
    Calls Qt's 'QOpenGLTextureHelper *QOpenGLContext::textureFunctions()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcontext.html#textureFunctions

    Returns
    -------

    Optional[QOpenGLTextureHelper]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGLTextureHelper *QOpenGLContext::textureFunctions() const
    address = self.uglySide.call(
        'ritual_ZNK14QOpenGLContext16textureFunctionsEv',
    )
    from ..QtOpenGL import QOpenGLTextureHelper
    return QOpenGLTextureHelper._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSurfaceFormat)
  def setFormat(self, format: QSurfaceFormat) -> None:
    """
    Calls Qt's 'void QOpenGLContext::setFormat(const QSurfaceFormat
    &format)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#setFormat

    Parameters
    ----------

    format : QSurfaceFormat
      Passed on as a value: Qt reads the C++ QSurfaceFormat, which stays
      Python's own.
    """
    #  void QOpenGLContext::setFormat(const QSurfaceFormat &format)
    self.uglySide.call(
        'ritual_ZN14QOpenGLContext9setFormatERK14QSurfaceFormat',
        self._valueOf(format),
    )

  @overload(THIS)
  @overload(NoneType)
  def setShareContext(self, shareContext: Optional[QOpenGLContext]) -> None:
    """
    Calls Qt's 'void QOpenGLContext::setShareContext(QOpenGLContext
    *shareContext)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcontext.html#setShareContext

    Parameters
    ----------

    shareContext : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QOpenGLContext::setShareContext(QOpenGLContext *shareContext)
    self.uglySide.call(
        'ritual_ZN14QOpenGLContext15setShareContextEPS_',
        self._addressOf(shareContext),
    )

  @overload(QScreen)
  @overload(NoneType)
  def setScreen(self, screen: Optional[QScreen]) -> None:
    """
    Calls Qt's 'void QOpenGLContext::setScreen(QScreen *screen)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#setScreen

    Parameters
    ----------

    screen : Optional[QScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QOpenGLContext::setScreen(QScreen *screen)
    self.uglySide.call(
        'ritual_ZN14QOpenGLContext9setScreenEP7QScreen',
        self._addressOf(screen),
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
    Notes what was given, for Qt's 'QOpenGLContext::QOpenGLContext(QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#QOpenGLContext

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QOpenGLContext::QOpenGLContext(QObject *parent)
    self._noteCreation(QOpenGLContext, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QOpenGLContextC1EP7QObject',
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

  def d_func(self) -> Optional[QOpenGLContextPrivate]:
    """
    Calls Qt's 'QOpenGLContextPrivate *QOpenGLContext::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#d_func

    Returns
    -------

    Optional[QOpenGLContextPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGLContextPrivate *QOpenGLContext::d_func()
    address = self.uglySide.call('ritual_ZN14QOpenGLContext6d_funcEv')
    from . import QOpenGLContextPrivate
    return QOpenGLContextPrivate._cuteAt(address)

  def create(self) -> bool:
    """
    Calls Qt's 'bool QOpenGLContext::create()'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#create
    """
    #  bool QOpenGLContext::create()
    return self.uglySide.call('ritual_ZN14QOpenGLContext6createEv')

  @overload(QSurface)
  @overload(NoneType)
  def makeCurrent(self, surface: Optional[QSurface]) -> bool:
    """
    Calls Qt's 'bool QOpenGLContext::makeCurrent(QSurface *surface)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#makeCurrent

    Parameters
    ----------

    surface : Optional[QSurface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QOpenGLContext::makeCurrent(QSurface *surface)
    return self.uglySide.call(
        'ritual_ZN14QOpenGLContext11makeCurrentEP8QSurface',
        self._addressOf(surface, 'QSurface'),
    )

  def doneCurrent(self) -> None:
    """
    Calls Qt's 'void QOpenGLContext::doneCurrent()'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#doneCurrent
    """
    #  void QOpenGLContext::doneCurrent()
    self.uglySide.call('ritual_ZN14QOpenGLContext11doneCurrentEv')

  @overload(QSurface)
  @overload(NoneType)
  def swapBuffers(self, surface: Optional[QSurface]) -> None:
    """
    Calls Qt's 'void QOpenGLContext::swapBuffers(QSurface *surface)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#swapBuffers

    Parameters
    ----------

    surface : Optional[QSurface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QOpenGLContext::swapBuffers(QSurface *surface)
    self.uglySide.call(
        'ritual_ZN14QOpenGLContext11swapBuffersEP8QSurface',
        self._addressOf(surface, 'QSurface'),
    )

  def aboutToBeDestroyed(self) -> None:
    """
    Calls Qt's 'void QOpenGLContext::aboutToBeDestroyed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcontext.html#aboutToBeDestroyed
    """
    #  void QOpenGLContext::aboutToBeDestroyed()
    self.uglySide.call('ritual_ZN14QOpenGLContext18aboutToBeDestroyedEv')

  def destroy(self) -> None:
    """
    Calls Qt's 'void QOpenGLContext::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontext.html#destroy
    """
    #  void QOpenGLContext::destroy()
    self.uglySide.call('ritual_ZN14QOpenGLContext7destroyEv')

  def nativeInterface(self, cls: type) -> Optional[Any]:
    """
    Gives the native interface of one class that the context has, or None
    where it has none of that class, as Qt's template 'NativeInterface
    *QOpenGLContext::nativeInterface<NativeInterface>() const':
    'nativeInterface<QNativeInterface::QEGLContext>()' is
    'nativeInterface(QNativeInterface.QEGLContext)'. Written by hand, on
    the rituals of the template for each native interface Qt declares for
    a QOpenGLContext, written by hand on 2026-11-25.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcontext.html#nativeInterface

    Parameters
    ----------

    cls : type
      The cute class of a native interface Qt declares for a
      QOpenGLContext. In 'cutienator.QtGui.QNativeInterface' these are
      'QEGLContext' and 'QGLXContext'.

    Returns
    -------

    Optional[Any]
      The cute object of 'cls' standing for the native interface, which
      is Qt's own: Python never removes it. None where the context has no
      native interface of that class: none at all before 'create', and
      none of a way to OpenGL the context was not made by, as a
      QGLXContext where it was made by EGL. It is a part of what Qt made
      for the context on the platform, and goes with it at 'destroy': it
      is not to be used after that, as in C++.

    Raises
    ------

    TypeError
      'cls' is no cute class of a native interface Qt declares for a
      QOpenGLContext, which the C++ compiler refuses as well.

    NotImplementedError
      Qt declares that native interface on another system only, so the
      target file of this machine has no ritual for it.
    """
    #  The native interfaces Qt declares for a QOpenGLContext, each by the
    #  name C++ has for it, with the ritual of Qt's template for it.
    rituals = {
        'QNativeInterface::QCocoaGLContext': (
            'ritual_ZNK14QOpenGLContext15nativeInterfaceIN16QNativeInterface'
            '15QCocoaGLContextE'
            'NS1_7Private15NativeInterfaceIS2_EES_Lb1EEEPT_v'),
        'QNativeInterface::QWGLContext': (
            'ritual_ZNK14QOpenGLContext15nativeInterfaceIN16QNativeInterface'
            '11QWGLContextE'
            'NS1_7Private15NativeInterfaceIS2_EES_Lb1EEEPT_v'),
        'QNativeInterface::QGLXContext': (
            'ritual_ZNK14QOpenGLContext15nativeInterfaceIN16QNativeInterface'
            '11QGLXContextE'
            'NS1_7Private15NativeInterfaceIS2_EES_Lb1EEEPT_v'),
        'QNativeInterface::QEGLContext': (
            'ritual_ZNK14QOpenGLContext15nativeInterfaceIN16QNativeInterface'
            '11QEGLContextE'
            'NS1_7Private15NativeInterfaceIS2_EES_Lb1EEEPT_v'),
    }
    name = None
    if isinstance(cls, type):
      name = vars(cls).get('__qt_class__', None)
    if name not in rituals:
      infoSpec = """Qt's 'QOpenGLContext::nativeInterface' takes the cute
      class of a native interface Qt declares for a QOpenGLContext (%s),
      not %r."""
      known = ', '.join("'%s'" % key for key in rituals)
      raise TypeError(' '.join((infoSpec % (known, cls)).split()))
    address = self.uglySide.call(rituals[name])
    return cls._cuteAt(address)

  @overload(WAIT['QOpenGLTextureHelper'], object)
  @overload(NoneType, object)
  def setTextureFunctions(
      self,
      textureFuncs: Optional[QOpenGLTextureHelper],
      destroyCallback: Optional[Callable],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLContext::setTextureFunctions(
    QOpenGLTextureHelper *textureFuncs, std::function<void ()>
    destroyCallback)': hands the context the helper its textures use,
    and a function Qt calls when the context is destroyed, as
    'context.setTextureFunctions(helper, lambda: ...)'. Written by hand: a
    ritual written by hand hands Qt a std::function that calls the
    function of Python.

    Qt keeps the function with the context, and Python holds it exactly
    as long: Qt calls it once, at 'destroy', which removing the context
    calls too, and lets go of it then; it lets go of it uncalled when the
    context is handed another. What it raises is kept by
    'Rituals.keepException' and raised where Python next comes back from
    Qt, as from 'destroy'; while an exception is kept, it is not called.

    Qt's own words: Qt documents no internal function; see
    https://doc.qt.io/qt-6/qopenglcontext.html

    Parameters
    ----------

    textureFuncs : Optional[QOpenGLTextureHelper]
      Passed on as the address of its C++ object. None is passed on as no
      object. Python does not keep it alive: it is to live as long as the
      context holds it, as in C++.

    destroyCallback : Optional[Callable]
      Called with nothing. None is passed on as an empty std::function,
      which Qt does not call.

    Raises
    ------

    TypeException
      'destroyCallback' is neither None nor anything Python can call.

    TypeError
      'destroyCallback' cannot be called with nothing, which the C++
      compiler refuses. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    import inspect
    import itertools
    from collections.abc import Callable
    from worktoy.waitaminute import TypeException
    if destroyCallback is None:
      #  void QOpenGLContext::setTextureFunctions(QOpenGLTextureHelper
      #      *textureFuncs, std::function<void ()> destroyCallback)
      self.uglySide.call(
          'ritual_cute_open_g_l_context_set_texture_functions',
          self._addressOf(textureFuncs), None, None, None)
      return
    if not callable(destroyCallback):
      raise TypeException('destroyCallback', destroyCallback, Callable)
    try:
      signature = inspect.signature(destroyCallback)
    except (TypeError, ValueError):
      #  A callable Python cannot read the parameters of is taken as it is.
      signature = None
    if signature is not None:
      try:
        signature.bind()
      except TypeError as typeError:
        infoSpec = """Qt's 'QOpenGLContext::setTextureFunctions' takes a
        function it calls with nothing, and %r cannot be called so: %s."""
        info = infoSpec % (destroyCallback, typeError)
        raise TypeError(' '.join(info.split())) from typeError
    state = globals().get('__texture_callbacks__', None)
    if state is None:
      #  Made once and kept by the module, as C++ holds only addresses:
      #  each function by its key, the two functions of C every such
      #  std::function calls, and the next key.
      waiting = dict()

      def call(key: int) -> None:
        """Runs a function Qt calls at 'destroy' of a context."""
        try:
          #  As 'keepException' says: while one is kept, Qt asks no
          #  function of Python.
          if not Rituals.hasKeptException():
            waiting[key]()
        except BaseException as exception:
          Rituals.keepException(exception)

      def drop(key: int) -> None:
        """Lets go of a function Qt lets go of."""
        waiting.pop(key, None)

      shape = ctypes.CFUNCTYPE(None, ctypes.c_void_p)
      state = (waiting, shape(call), shape(drop), itertools.count(1))
      #  Of two threads asking at once, the second takes what the first
      #  made.
      state = globals().setdefault('__texture_callbacks__', state)
    waiting, call, drop, keys = state
    key = next(keys)
    waiting[key] = destroyCallback
    try:
      #  void QOpenGLContext::setTextureFunctions(QOpenGLTextureHelper
      #      *textureFuncs, std::function<void ()> destroyCallback)
      self.uglySide.call(
          'ritual_cute_open_g_l_context_set_texture_functions',
          self._addressOf(textureFuncs),
          ctypes.cast(call, ctypes.c_void_p).value,
          ctypes.cast(drop, ctypes.c_void_p).value, key)
    except NotImplementedError:
      #  No ritual here: Qt took nothing, and never lets go of it.
      waiting.pop(key, None)
      raise


#  Qt's 'QList<QOpenGLContext *>': the list of QOpenGLContext, which
#  'QList[QOpenGLContext]' gives. It is made here, so that there is one as
#  soon as there can be a QOpenGLContext.
QList.createSpecialization(
    QOpenGLContext, 'address',
    make='ritual_list_make_QOpenGLContext_ptr',
    add='ritual_list_add_QOpenGLContext_ptr',
    size='ritual_list_size_QOpenGLContext_ptr',
    at='ritual_list_at_QOpenGLContext_ptr',
    drop='ritual_list_drop_QOpenGLContext_ptr',
)
