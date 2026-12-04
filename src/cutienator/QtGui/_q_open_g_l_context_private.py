"""
QOpenGLContextPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qopenglcontext_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QOpenGLContextPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
  from . import QOpenGLContext, QPlatformOpenGLContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QOpenGLContext = WAIT['QOpenGLContext']
  QPlatformOpenGLContext = WAIT['QPlatformOpenGLContext']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpenGLContextPrivate(QObjectPrivate):
  """
  The cute side of Qt's QOpenGLContextPrivate: a plain Python object standing
  in front of one C++ QOpenGLContextPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QOpenGLContextPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QOpenGLContextPrivate that has a ritual and that
  Python can call so far, 8 names in all: 'q_func', 'adopt',
  'setCurrentContext', 'maxTextureSize', 'get', 'toggleMakeCurrentTracker',
  'cleanMakeCurrentTracker', '_q_screenDestroyed'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QOpenGLContextPrivate that Python can read are attributes, 20 in all:
  'requestedFormat', 'platformGLContext', 'shareContext', 'shareGroup',
  'screen', 'surface', 'functions', 'extensionNames', 'textureFunctions',
  'versionFunctions', 'vaoHelper', 'vaoHelperDestroyCallback',
  'max_texture_size', 'workaround_brokenFBOReadBack',
  'workaround_brokenTexSubImage', 'workaround_missingPrecisionQualifiers',
  'active_engine', 'qgl_current_fbo_invalid', 'qgl_current_fbo',
  'defaultFboRedirect'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QOpenGLContext *QOpenGLContextPrivate::q_func() const': takes
    in Python what 'QOpenGLContext *QOpenGLContextPrivate::q_func()' takes.
  - Qt's 'QOpenGLContextPrivate::~QOpenGLContextPrivate()': the destructor:
    Python never removes a C++ QOpenGLContextPrivate.
  - Qt's 'writes the data member
    QOpenGLVertexArrayObjectHelperDestroyCallback_t
    QOpenGLContextPrivate::vaoHelperDestroyCallback': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QOpenGLContextPrivate is created at the first use, not by
    'QOpenGLContextPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOpenGLContextPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QOpenGLContext)
  @overload(NoneType)
  def setCurrentContext(
      context: Optional[QOpenGLContext],
  ) -> Optional[QOpenGLContext]:
    """
    Calls Qt's 'QOpenGLContext
    *QOpenGLContextPrivate::setCurrentContext(QOpenGLContext *context)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcontextprivate.html#setCurrentContext

    Parameters
    ----------

    context : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QOpenGLContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGLContext
    #      *QOpenGLContextPrivate::setCurrentContext(QOpenGLContext *context)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN21QOpenGLContextPrivate17setCurrentContextEP14QOpenGLCont'
        'ext', CuteMixin._addressOf(context))
    from . import QOpenGLContext
    return QOpenGLContext._cuteAt(address)

  @staticmethod
  @overload(QOpenGLContext)
  @overload(NoneType)
  def get(
      context: Optional[QOpenGLContext],
  ) -> Optional[QOpenGLContextPrivate]:
    """
    Calls Qt's 'QOpenGLContextPrivate
    *QOpenGLContextPrivate::get(QOpenGLContext *context)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontextprivate.html#get

    Parameters
    ----------

    context : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QOpenGLContextPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGLContextPrivate *QOpenGLContextPrivate::get(QOpenGLContext
    #      *context)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN21QOpenGLContextPrivate3getEP14QOpenGLContext',
        CuteMixin._addressOf(context))
    return QOpenGLContextPrivate._cuteAt(address)

  @staticmethod
  @overload(QOpenGLContext, bool)
  @overload(NoneType, bool)
  def toggleMakeCurrentTracker(
      context: Optional[QOpenGLContext],
      value: bool,
  ) -> bool:
    """
    Calls Qt's 'bool
    QOpenGLContextPrivate::toggleMakeCurrentTracker(QOpenGLContext *context,
    bool value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcontextprivate.html

    Parameters
    ----------

    context : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    value : bool
      Passed on as it is.
    """
    #  bool QOpenGLContextPrivate::toggleMakeCurrentTracker(QOpenGLContext
    #      *context, bool value)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN21QOpenGLContextPrivate24toggleMakeCurrentTrackerEP14QOpe'
        'nGLContextb', CuteMixin._addressOf(context), value)

  @staticmethod
  @overload(QOpenGLContext)
  @overload(NoneType)
  def cleanMakeCurrentTracker(context: Optional[QOpenGLContext]) -> None:
    """
    Calls Qt's 'void
    QOpenGLContextPrivate::cleanMakeCurrentTracker(QOpenGLContext *context)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcontextprivate.html#cleanMakeCurrentTracker

    Parameters
    ----------

    context : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QOpenGLContextPrivate::cleanMakeCurrentTracker(QOpenGLContext
    #      *context)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN21QOpenGLContextPrivate23cleanMakeCurrentTrackerEP14QOpen'
        'GLContext', CuteMixin._addressOf(context))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLContextPrivate'

  #  A C++ QOpenGLContextPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QOpenGLContextPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLContextPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  requestedFormat = Field()
  platformGLContext = Field()
  shareContext = Field()
  shareGroup = Field()
  screen = Field()
  surface = Field()
  functions = Field()
  extensionNames = Field()
  textureFunctions = Field()
  versionFunctions = Field()
  vaoHelper = Field()
  vaoHelperDestroyCallback = Field()
  max_texture_size = Field()
  workaround_brokenFBOReadBack = Field()
  workaround_brokenTexSubImage = Field()
  workaround_missingPrecisionQualifiers = Field()
  active_engine = Field()
  qgl_current_fbo_invalid = Field()
  qgl_current_fbo = Field()
  defaultFboRedirect = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @requestedFormat.GET
  def _getRequestedFormat(self) -> QSurfaceFormat:
    """
    Reads Qt's data member 'QSurfaceFormat
    QOpenGLContextPrivate::requestedFormat' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QOpenGLContextPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSurfaceFormat
    #      QOpenGLContextPrivate::requestedFormat
    address = self.uglySide.call(
        'ritual_get_21QOpenGLContextPrivate15requestedFormat',
    )
    from . import QSurfaceFormat
    return QSurfaceFormat._cuteInside(address, self)

  @platformGLContext.GET
  def _getPlatformGLContext(self) -> Optional[QPlatformOpenGLContext]:
    """
    Reads Qt's data member 'QPlatformOpenGLContext *
    QOpenGLContextPrivate::platformGLContext'.
    """
    #  reads the data member QPlatformOpenGLContext *
    #      QOpenGLContextPrivate::platformGLContext
    address = self.uglySide.call(
        'ritual_get_21QOpenGLContextPrivate17platformGLContext',
    )
    from . import QPlatformOpenGLContext
    return QPlatformOpenGLContext._cuteAt(address)

  @shareContext.GET
  def _getShareContext(self) -> Optional[QOpenGLContext]:
    """
    Reads Qt's data member 'QOpenGLContext *
    QOpenGLContextPrivate::shareContext'.
    """
    #  reads the data member QOpenGLContext *
    #      QOpenGLContextPrivate::shareContext
    address = self.uglySide.call(
        'ritual_get_21QOpenGLContextPrivate12shareContext',
    )
    from . import QOpenGLContext
    return QOpenGLContext._cuteAt(address)

  @shareGroup.GET
  def _getShareGroup(self) -> Optional[QOpenGLContextGroup]:
    """
    Reads Qt's data member 'QOpenGLContextGroup *
    QOpenGLContextPrivate::shareGroup'.
    """
    #  reads the data member QOpenGLContextGroup *
    #      QOpenGLContextPrivate::shareGroup
    address = self.uglySide.call(
        'ritual_get_21QOpenGLContextPrivate10shareGroup',
    )
    from . import QOpenGLContextGroup
    return QOpenGLContextGroup._cuteAt(address)

  @screen.GET
  def _getScreen(self) -> Optional[QScreen]:
    """
    Reads Qt's data member 'QScreen * QOpenGLContextPrivate::screen'.
    """
    #  reads the data member QScreen * QOpenGLContextPrivate::screen
    address = self.uglySide.call('ritual_get_21QOpenGLContextPrivate6screen')
    from . import QScreen
    return QScreen._cuteAt(address)

  @surface.GET
  def _getSurface(self) -> Optional[QSurface]:
    """
    Reads Qt's data member 'QSurface * QOpenGLContextPrivate::surface'.
    """
    #  reads the data member QSurface * QOpenGLContextPrivate::surface
    address = self.uglySide.call(
        'ritual_get_21QOpenGLContextPrivate7surface',
    )
    from . import QSurface
    return QSurface._cuteAt(address)

  @functions.GET
  def _getFunctions(self) -> Optional[QOpenGLFunctions]:
    """
    Reads Qt's data member 'QOpenGLFunctions *
    QOpenGLContextPrivate::functions'.
    """
    #  reads the data member QOpenGLFunctions *
    #      QOpenGLContextPrivate::functions
    address = self.uglySide.call(
        'ritual_get_21QOpenGLContextPrivate9functions',
    )
    from . import QOpenGLFunctions
    return QOpenGLFunctions._cuteAt(address)

  @extensionNames.GET
  def _getExtensionNames(self) -> QSet[QByteArray]:
    """
    Reads Qt's data member 'QSet<QByteArray>
    QOpenGLContextPrivate::extensionNames' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QOpenGLContextPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QByteArray>
    #      QOpenGLContextPrivate::extensionNames
    address = self.uglySide.call(
        'ritual_get_21QOpenGLContextPrivate14extensionNames',
    )
    from ..QtCore import QByteArray
    return QSet[QByteArray]._cuteInside(address, self)

  @textureFunctions.GET
  def _getTextureFunctions(self) -> Optional[QOpenGLTextureHelper]:
    """
    Reads Qt's data member 'QOpenGLTextureHelper *
    QOpenGLContextPrivate::textureFunctions'.
    """
    #  reads the data member QOpenGLTextureHelper *
    #      QOpenGLContextPrivate::textureFunctions
    address = self.uglySide.call(
        'ritual_get_21QOpenGLContextPrivate16textureFunctions',
    )
    from ..QtOpenGL import QOpenGLTextureHelper
    return QOpenGLTextureHelper._cuteAt(address)

  @versionFunctions.GET
  def _getVersionFunctions(
      self,
  ) -> Optional[QOpenGLContextVersionFunctionHelper]:
    """
    Reads Qt's data member 'QOpenGLContextVersionFunctionHelper *
    QOpenGLContextPrivate::versionFunctions'.
    """
    #  reads the data member QOpenGLContextVersionFunctionHelper *
    #      QOpenGLContextPrivate::versionFunctions
    address = self.uglySide.call(
        'ritual_get_21QOpenGLContextPrivate16versionFunctions',
    )
    from . import QOpenGLContextVersionFunctionHelper
    return QOpenGLContextVersionFunctionHelper._cuteAt(address)

  @vaoHelper.GET
  def _getVaoHelper(self) -> Optional[QOpenGLVertexArrayObjectHelper]:
    """
    Reads Qt's data member 'QOpenGLVertexArrayObjectHelper *
    QOpenGLContextPrivate::vaoHelper'.
    """
    #  reads the data member QOpenGLVertexArrayObjectHelper *
    #      QOpenGLContextPrivate::vaoHelper
    address = self.uglySide.call(
        'ritual_get_21QOpenGLContextPrivate9vaoHelper',
    )
    from ..QtOpenGL import QOpenGLVertexArrayObjectHelper
    return QOpenGLVertexArrayObjectHelper._cuteAt(address)

  @vaoHelperDestroyCallback.GET
  def _getVaoHelperDestroyCallback(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QOpenGLContextPrivate::QOpenGLVertexArrayObjectHelperDestroyCallback_t
    QOpenGLContextPrivate::vaoHelperDestroyCallback'.
    """
    #  reads the data member QOpenGLVertexArrayObjectHelperDestroyCallback_t
    #      QOpenGLContextPrivate::vaoHelperDestroyCallback
    return self.uglySide.call(
        'ritual_get_21QOpenGLContextPrivate24vaoHelperDestroyCallback',
    )

  @max_texture_size.GET
  def _getMax_texture_size(self) -> int:
    """
    Reads Qt's data member 'GLint QOpenGLContextPrivate::max_texture_size'.
    """
    #  reads the data member GLint QOpenGLContextPrivate::max_texture_size
    return self.uglySide.call(
        'ritual_get_21QOpenGLContextPrivate16max_texture_size',
    )

  @workaround_brokenFBOReadBack.GET
  def _getWorkaround_brokenFBOReadBack(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpenGLContextPrivate::workaround_brokenFBOReadBack'.
    """
    #  reads the data member bool
    #      QOpenGLContextPrivate::workaround_brokenFBOReadBack
    return self.uglySide.call(
        'ritual_get_21QOpenGLContextPrivate28workaround_brokenFBOReadBack',
    )

  @workaround_brokenTexSubImage.GET
  def _getWorkaround_brokenTexSubImage(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpenGLContextPrivate::workaround_brokenTexSubImage'.
    """
    #  reads the data member bool
    #      QOpenGLContextPrivate::workaround_brokenTexSubImage
    return self.uglySide.call(
        'ritual_get_21QOpenGLContextPrivate28workaround_brokenTexSubImage',
    )

  @workaround_missingPrecisionQualifiers.GET
  def _getWorkaround_missingPrecisionQualifiers(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpenGLContextPrivate::workaround_missingPrecisionQualifiers'.
    """
    #  reads the data member bool
    #      QOpenGLContextPrivate::workaround_missingPrecisionQualifiers
    return self.uglySide.call(
        'ritual_get_21QOpenGLContextPrivate37workaround_missingPrecisionQua'
        'lifiers',
    )

  @active_engine.GET
  def _getActive_engine(self) -> Optional[QPaintEngineEx]:
    """
    Reads Qt's data member 'QPaintEngineEx *
    QOpenGLContextPrivate::active_engine'.
    """
    #  reads the data member QPaintEngineEx *
    #      QOpenGLContextPrivate::active_engine
    address = self.uglySide.call(
        'ritual_get_21QOpenGLContextPrivate13active_engine',
    )
    from . import QPaintEngineEx
    return QPaintEngineEx._cuteAt(address)

  @qgl_current_fbo_invalid.GET
  def _getQgl_current_fbo_invalid(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpenGLContextPrivate::qgl_current_fbo_invalid'.
    """
    #  reads the data member bool
    #      QOpenGLContextPrivate::qgl_current_fbo_invalid
    return self.uglySide.call(
        'ritual_get_21QOpenGLContextPrivate23qgl_current_fbo_invalid',
    )

  @qgl_current_fbo.GET
  def _getQgl_current_fbo(self) -> Optional[QOpenGLFramebufferObject]:
    """
    Reads Qt's data member 'QOpenGLFramebufferObject *
    QOpenGLContextPrivate::qgl_current_fbo'.
    """
    #  reads the data member QOpenGLFramebufferObject *
    #      QOpenGLContextPrivate::qgl_current_fbo
    address = self.uglySide.call(
        'ritual_get_21QOpenGLContextPrivate15qgl_current_fbo',
    )
    from ..QtOpenGL import QOpenGLFramebufferObject
    return QOpenGLFramebufferObject._cuteAt(address)

  @defaultFboRedirect.GET
  def _getDefaultFboRedirect(self) -> int:
    """
    Reads Qt's data member 'GLuint
    QOpenGLContextPrivate::defaultFboRedirect'.
    """
    #  reads the data member GLuint QOpenGLContextPrivate::defaultFboRedirect
    return self.uglySide.call(
        'ritual_get_21QOpenGLContextPrivate18defaultFboRedirect',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @requestedFormat.SET
  def _setRequestedFormat(self, value: QSurfaceFormat) -> None:
    """
    Writes Qt's data member 'QSurfaceFormat
    QOpenGLContextPrivate::requestedFormat'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSurfaceFormat
    if not isinstance(value, QSurfaceFormat):
      raise TypeException('requestedFormat', value, QSurfaceFormat)
    #  writes the data member QSurfaceFormat
    #      QOpenGLContextPrivate::requestedFormat
    self.uglySide.call(
        'ritual_set_21QOpenGLContextPrivate15requestedFormat',
        self._valueOf(value),
    )

  @platformGLContext.SET
  def _setPlatformGLContext(self, value: QPlatformOpenGLContext) -> None:
    """
    Writes Qt's data member 'QPlatformOpenGLContext *
    QOpenGLContextPrivate::platformGLContext'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QPlatformOpenGLContext
    if not isinstance(value, (QPlatformOpenGLContext, NoneType)):
      raise TypeException(
          'platformGLContext', value, QPlatformOpenGLContext, NoneType)
    #  writes the data member QPlatformOpenGLContext *
    #      QOpenGLContextPrivate::platformGLContext
    self.uglySide.call(
        'ritual_set_21QOpenGLContextPrivate17platformGLContext',
        self._addressOf(value),
    )

  @shareContext.SET
  def _setShareContext(self, value: QOpenGLContext) -> None:
    """
    Writes Qt's data member 'QOpenGLContext *
    QOpenGLContextPrivate::shareContext'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QOpenGLContext
    if not isinstance(value, (QOpenGLContext, NoneType)):
      raise TypeException('shareContext', value, QOpenGLContext, NoneType)
    #  writes the data member QOpenGLContext *
    #      QOpenGLContextPrivate::shareContext
    self.uglySide.call(
        'ritual_set_21QOpenGLContextPrivate12shareContext',
        self._addressOf(value),
    )

  @shareGroup.SET
  def _setShareGroup(self, value: QOpenGLContextGroup) -> None:
    """
    Writes Qt's data member 'QOpenGLContextGroup *
    QOpenGLContextPrivate::shareGroup'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QOpenGLContextGroup
    if not isinstance(value, (QOpenGLContextGroup, NoneType)):
      raise TypeException('shareGroup', value, QOpenGLContextGroup, NoneType)
    #  writes the data member QOpenGLContextGroup *
    #      QOpenGLContextPrivate::shareGroup
    self.uglySide.call(
        'ritual_set_21QOpenGLContextPrivate10shareGroup',
        self._addressOf(value),
    )

  @screen.SET
  def _setScreen(self, value: QScreen) -> None:
    """
    Writes Qt's data member 'QScreen * QOpenGLContextPrivate::screen'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QScreen
    if not isinstance(value, (QScreen, NoneType)):
      raise TypeException('screen', value, QScreen, NoneType)
    #  writes the data member QScreen * QOpenGLContextPrivate::screen
    self.uglySide.call(
        'ritual_set_21QOpenGLContextPrivate6screen', self._addressOf(value),
    )

  @surface.SET
  def _setSurface(self, value: QSurface) -> None:
    """
    Writes Qt's data member 'QSurface * QOpenGLContextPrivate::surface'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSurface
    if not isinstance(value, (QSurface, NoneType)):
      raise TypeException('surface', value, QSurface, NoneType)
    #  writes the data member QSurface * QOpenGLContextPrivate::surface
    self.uglySide.call(
        'ritual_set_21QOpenGLContextPrivate7surface',
        self._addressOf(value, 'QSurface'),
    )

  @functions.SET
  def _setFunctions(self, value: QOpenGLFunctions) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions *
    QOpenGLContextPrivate::functions'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QOpenGLFunctions
    if not isinstance(value, (QOpenGLFunctions, NoneType)):
      raise TypeException('functions', value, QOpenGLFunctions, NoneType)
    #  writes the data member QOpenGLFunctions *
    #      QOpenGLContextPrivate::functions
    self.uglySide.call(
        'ritual_set_21QOpenGLContextPrivate9functions',
        self._addressOf(value, 'QOpenGLFunctions'),
    )

  @extensionNames.SET
  def _setExtensionNames(self, value: QSet[QByteArray]) -> None:
    """
    Writes Qt's data member 'QSet<QByteArray>
    QOpenGLContextPrivate::extensionNames'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QSet[QByteArray](value)
    if not isinstance(value, QSet[QByteArray]):
      raise TypeException('extensionNames', value, QSet[QByteArray])
    #  writes the data member QSet<QByteArray>
    #      QOpenGLContextPrivate::extensionNames
    self.uglySide.call(
        'ritual_set_21QOpenGLContextPrivate14extensionNames',
        self._valueOf(value),
    )

  @textureFunctions.SET
  def _setTextureFunctions(self, value: QOpenGLTextureHelper) -> None:
    """
    Writes Qt's data member 'QOpenGLTextureHelper *
    QOpenGLContextPrivate::textureFunctions'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtOpenGL import QOpenGLTextureHelper
    if not isinstance(value, (QOpenGLTextureHelper, NoneType)):
      raise TypeException(
          'textureFunctions', value, QOpenGLTextureHelper, NoneType)
    #  writes the data member QOpenGLTextureHelper *
    #      QOpenGLContextPrivate::textureFunctions
    self.uglySide.call(
        'ritual_set_21QOpenGLContextPrivate16textureFunctions',
        self._addressOf(value),
    )

  @versionFunctions.SET
  def _setVersionFunctions(
      self,
      value: QOpenGLContextVersionFunctionHelper,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLContextVersionFunctionHelper *
    QOpenGLContextPrivate::versionFunctions'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLContextVersionFunctionHelper
    if not isinstance(value, (QOpenGLContextVersionFunctionHelper, NoneType)):
      raise TypeException(
          'versionFunctions', value, QOpenGLContextVersionFunctionHelper, NoneType)
    #  writes the data member QOpenGLContextVersionFunctionHelper *
    #      QOpenGLContextPrivate::versionFunctions
    self.uglySide.call(
        'ritual_set_21QOpenGLContextPrivate16versionFunctions',
        self._addressOf(value),
    )

  @vaoHelper.SET
  def _setVaoHelper(self, value: QOpenGLVertexArrayObjectHelper) -> None:
    """
    Writes Qt's data member 'QOpenGLVertexArrayObjectHelper *
    QOpenGLContextPrivate::vaoHelper'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtOpenGL import QOpenGLVertexArrayObjectHelper
    if not isinstance(value, (QOpenGLVertexArrayObjectHelper, NoneType)):
      raise TypeException(
          'vaoHelper', value, QOpenGLVertexArrayObjectHelper, NoneType)
    #  writes the data member QOpenGLVertexArrayObjectHelper *
    #      QOpenGLContextPrivate::vaoHelper
    self.uglySide.call(
        'ritual_set_21QOpenGLContextPrivate9vaoHelper',
        self._addressOf(value),
    )

  @max_texture_size.SET
  def _setMax_texture_size(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint QOpenGLContextPrivate::max_texture_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('max_texture_size', value, int)
    #  writes the data member GLint QOpenGLContextPrivate::max_texture_size
    self.uglySide.call(
        'ritual_set_21QOpenGLContextPrivate16max_texture_size', value,
    )

  @workaround_brokenFBOReadBack.SET
  def _setWorkaround_brokenFBOReadBack(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpenGLContextPrivate::workaround_brokenFBOReadBack'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('workaround_brokenFBOReadBack', value, bool)
    #  writes the data member bool
    #      QOpenGLContextPrivate::workaround_brokenFBOReadBack
    self.uglySide.call(
        'ritual_set_21QOpenGLContextPrivate28workaround_brokenFBOReadBack',
        value,
    )

  @workaround_brokenTexSubImage.SET
  def _setWorkaround_brokenTexSubImage(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpenGLContextPrivate::workaround_brokenTexSubImage'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('workaround_brokenTexSubImage', value, bool)
    #  writes the data member bool
    #      QOpenGLContextPrivate::workaround_brokenTexSubImage
    self.uglySide.call(
        'ritual_set_21QOpenGLContextPrivate28workaround_brokenTexSubImage',
        value,
    )

  @workaround_missingPrecisionQualifiers.SET
  def _setWorkaround_missingPrecisionQualifiers(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpenGLContextPrivate::workaround_missingPrecisionQualifiers'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException(
          'workaround_missingPrecisionQualifiers', value, bool)
    #  writes the data member bool
    #      QOpenGLContextPrivate::workaround_missingPrecisionQualifiers
    self.uglySide.call(
        'ritual_set_21QOpenGLContextPrivate37workaround_missingPrecisionQua'
        'lifiers',
        value,
    )

  @active_engine.SET
  def _setActive_engine(self, value: QPaintEngineEx) -> None:
    """
    Writes Qt's data member 'QPaintEngineEx *
    QOpenGLContextPrivate::active_engine'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QPaintEngineEx
    if not isinstance(value, (QPaintEngineEx, NoneType)):
      raise TypeException('active_engine', value, QPaintEngineEx, NoneType)
    #  writes the data member QPaintEngineEx *
    #      QOpenGLContextPrivate::active_engine
    self.uglySide.call(
        'ritual_set_21QOpenGLContextPrivate13active_engine',
        self._addressOf(value),
    )

  @qgl_current_fbo_invalid.SET
  def _setQgl_current_fbo_invalid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpenGLContextPrivate::qgl_current_fbo_invalid'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('qgl_current_fbo_invalid', value, bool)
    #  writes the data member bool
    #      QOpenGLContextPrivate::qgl_current_fbo_invalid
    self.uglySide.call(
        'ritual_set_21QOpenGLContextPrivate23qgl_current_fbo_invalid', value,
    )

  @qgl_current_fbo.SET
  def _setQgl_current_fbo(self, value: QOpenGLFramebufferObject) -> None:
    """
    Writes Qt's data member 'QOpenGLFramebufferObject *
    QOpenGLContextPrivate::qgl_current_fbo'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtOpenGL import QOpenGLFramebufferObject
    if not isinstance(value, (QOpenGLFramebufferObject, NoneType)):
      raise TypeException(
          'qgl_current_fbo', value, QOpenGLFramebufferObject, NoneType)
    #  writes the data member QOpenGLFramebufferObject *
    #      QOpenGLContextPrivate::qgl_current_fbo
    self.uglySide.call(
        'ritual_set_21QOpenGLContextPrivate15qgl_current_fbo',
        self._addressOf(value),
    )

  @defaultFboRedirect.SET
  def _setDefaultFboRedirect(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint
    QOpenGLContextPrivate::defaultFboRedirect'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('defaultFboRedirect', value, int)
    #  writes the data member GLuint
    #      QOpenGLContextPrivate::defaultFboRedirect
    self.uglySide.call(
        'ritual_set_21QOpenGLContextPrivate18defaultFboRedirect', value,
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
    'QOpenGLContextPrivate::QOpenGLContextPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcontextprivate.html#QOpenGLContextPrivate
    """
    #  QOpenGLContextPrivate::QOpenGLContextPrivate()
    self._noteCreation(QOpenGLContextPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QOpenGLContextPrivateC1Ev'))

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

  def q_func(self) -> Optional[QOpenGLContext]:
    """
    Calls Qt's 'QOpenGLContext *QOpenGLContextPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontextprivate.html#q_func

    Returns
    -------

    Optional[QOpenGLContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGLContext *QOpenGLContextPrivate::q_func()
    address = self.uglySide.call('ritual_ZN21QOpenGLContextPrivate6q_funcEv')
    from . import QOpenGLContext
    return QOpenGLContext._cuteAt(address)

  @overload(QPlatformOpenGLContext)
  @overload(NoneType)
  def adopt(self, context: Optional[QPlatformOpenGLContext]) -> None:
    """
    Calls Qt's 'void QOpenGLContextPrivate::adopt(QPlatformOpenGLContext
    *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcontextprivate.html#adopt

    Parameters
    ----------

    context : Optional[QPlatformOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QOpenGLContextPrivate::adopt(QPlatformOpenGLContext *a0)
    self.uglySide.call(
        'ritual_ZN21QOpenGLContextPrivate5adoptEP22QPlatformOpenGLContext',
        self._addressOf(context),
    )

  def maxTextureSize(self) -> int:
    """
    Calls Qt's 'int QOpenGLContextPrivate::maxTextureSize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcontextprivate.html#maxTextureSize
    """
    #  int QOpenGLContextPrivate::maxTextureSize()
    return self.uglySide.call(
        'ritual_ZN21QOpenGLContextPrivate14maxTextureSizeEv',
    )

  @overload(QObject)
  @overload(NoneType)
  def _q_screenDestroyed(self, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QOpenGLContextPrivate::_q_screenDestroyed(QObject
    *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcontextprivate.html#_q_screenDestroyed

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QOpenGLContextPrivate::_q_screenDestroyed(QObject *object)
    self.uglySide.call(
        'ritual_ZN21QOpenGLContextPrivate18_q_screenDestroyedEP7QObject',
        self._addressOf(object, 'QObject'),
    )
