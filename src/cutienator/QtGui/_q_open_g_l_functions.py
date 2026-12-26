"""
QOpenGLFunctions binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qopenglfunctions.h, Qt 6.12.0. Changes made here are lost, save
#  'glVertexAttribPointer', written by hand on 2026-12-15, and
#  'glDeleteTextures', 'glGenTextures', 'glGetBooleanv', 'glGetFloatv',
#  'glGetIntegerv', 'glGetTexParameterfv', 'glGetTexParameteriv',
#  'glTexParameterfv', 'glTexParameteriv', 'glBufferData', 'glBufferSubData',
#  'glCompressedTexImage2D', 'glCompressedTexSubImage2D', 'glDeleteBuffers',
#  'glDeleteFramebuffers', 'glDeleteRenderbuffers', 'glGenBuffers',
#  'glGenFramebuffers', 'glGenRenderbuffers', 'glGetActiveAttrib',
#  'glGetActiveUniform', 'glGetAttachedShaders', 'glGetBufferParameteriv',
#  'glGetFramebufferAttachmentParameteriv', 'glGetProgramiv',
#  'glGetProgramInfoLog', 'glGetRenderbufferParameteriv', 'glGetShaderiv',
#  'glGetShaderInfoLog', 'glGetShaderPrecisionFormat', 'glGetShaderSource',
#  'glGetUniformfv', 'glGetUniformiv', 'glGetVertexAttribfv',
#  'glGetVertexAttribiv', 'glGetVertexAttribPointerv', 'glShaderBinary',
#  'glShaderSource', 'glUniform1fv', 'glUniform1iv', 'glUniform2fv',
#  'glUniform2iv', 'glUniform3fv', 'glUniform3iv', 'glUniform4fv',
#  'glUniform4iv', 'glUniformMatrix2fv', 'glUniformMatrix3fv',
#  'glUniformMatrix4fv', 'glVertexAttrib1fv', 'glVertexAttrib2fv',
#  'glVertexAttrib3fv', 'glVertexAttrib4fv', written by hand on 2026-12-18,
#  and '__init__', written by hand on 2026-12-19, and 'glGetString', written
#  by hand on 2026-12-24, and '__init__', written by hand on 2026-12-24, and
#  'glDrawElements', 'glReadPixels', 'glTexImage2D', 'glTexSubImage2D',
#  written by hand on 2026-12-26 (the ledger's P331), and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, GlMemory, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from . import QOpenGLContext, QOpenGLFunctionsPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpenGLContext = WAIT['QOpenGLContext']
  QOpenGLFunctionsPrivate = WAIT['QOpenGLFunctionsPrivate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpenGLFunctions(GlMemory, metaclass=MetaCute):
  """
  The cute side of Qt's QOpenGLFunctions: a plain Python object standing in
  front of one C++ QOpenGLFunctions.

  C++ hands a QOpenGLFunctions around as a copy, so every C++
  QOpenGLFunctions behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions that has a ritual and that Python
  can call so far, 146 names in all: 'openGLFeatures', 'hasOpenGLFeature',
  'initializeOpenGLFunctions', 'glBindTexture', 'glBlendFunc', 'glClear',
  'glClearColor', 'glClearStencil', 'glColorMask', 'glCopyTexImage2D',
  'glCopyTexSubImage2D', 'glCullFace', 'glDeleteTextures', 'glDepthFunc',
  'glDepthMask', 'glDisable', 'glDrawArrays', 'glDrawElements', 'glEnable',
  'glFinish', 'glFlush', 'glFrontFace', 'glGenTextures', 'glGetBooleanv',
  'glGetError', 'glGetFloatv', 'glGetIntegerv', 'glGetString',
  'glGetTexParameterfv', 'glGetTexParameteriv', 'glHint', 'glIsEnabled',
  'glIsTexture', 'glLineWidth', 'glPixelStorei', 'glPolygonOffset',
  'glReadPixels', 'glScissor', 'glStencilFunc', 'glStencilMask',
  'glStencilOp', 'glTexImage2D', 'glTexParameterf', 'glTexParameterfv',
  'glTexParameteri', 'glTexParameteriv', 'glTexSubImage2D', 'glViewport',
  'glActiveTexture', 'glAttachShader', 'glBindAttribLocation',
  'glBindBuffer', 'glBindFramebuffer', 'glBindRenderbuffer', 'glBlendColor',
  'glBlendEquation', 'glBlendEquationSeparate', 'glBlendFuncSeparate',
  'glBufferData', 'glBufferSubData', 'glCheckFramebufferStatus',
  'glClearDepthf', 'glCompileShader', 'glCompressedTexImage2D',
  'glCompressedTexSubImage2D', 'glCreateProgram', 'glCreateShader',
  'glDeleteBuffers', 'glDeleteFramebuffers', 'glDeleteProgram',
  'glDeleteRenderbuffers', 'glDeleteShader', 'glDepthRangef',
  'glDetachShader', 'glDisableVertexAttribArray',
  'glEnableVertexAttribArray', 'glFramebufferRenderbuffer',
  'glFramebufferTexture2D', 'glGenBuffers', 'glGenerateMipmap',
  'glGenFramebuffers', 'glGenRenderbuffers', 'glGetActiveAttrib',
  'glGetActiveUniform', 'glGetAttachedShaders', 'glGetAttribLocation',
  'glGetBufferParameteriv', 'glGetFramebufferAttachmentParameteriv',
  'glGetProgramiv', 'glGetProgramInfoLog', 'glGetRenderbufferParameteriv',
  'glGetShaderiv', 'glGetShaderInfoLog', 'glGetShaderPrecisionFormat',
  'glGetShaderSource', 'glGetUniformfv', 'glGetUniformiv',
  'glGetUniformLocation', 'glGetVertexAttribfv', 'glGetVertexAttribiv',
  'glGetVertexAttribPointerv', 'glIsBuffer', 'glIsFramebuffer',
  'glIsProgram', 'glIsRenderbuffer', 'glIsShader', 'glLinkProgram',
  'glReleaseShaderCompiler', 'glRenderbufferStorage', 'glSampleCoverage',
  'glShaderBinary', 'glShaderSource', 'glStencilFuncSeparate',
  'glStencilMaskSeparate', 'glStencilOpSeparate', 'glUniform1f',
  'glUniform1fv', 'glUniform1i', 'glUniform1iv', 'glUniform2f',
  'glUniform2fv', 'glUniform2i', 'glUniform2iv', 'glUniform3f',
  'glUniform3fv', 'glUniform3i', 'glUniform3iv', 'glUniform4f',
  'glUniform4fv', 'glUniform4i', 'glUniform4iv', 'glUniformMatrix2fv',
  'glUniformMatrix3fv', 'glUniformMatrix4fv', 'glUseProgram',
  'glValidateProgram', 'glVertexAttrib1f', 'glVertexAttrib1fv',
  'glVertexAttrib2f', 'glVertexAttrib2fv', 'glVertexAttrib3f',
  'glVertexAttrib3fv', 'glVertexAttrib4f', 'glVertexAttrib4fv',
  'glVertexAttribPointer', 'isInitialized'. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's QOpenGLFunctions that Python
  can read are attributes, 1 in all: 'd_ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLFunctions::~QOpenGLFunctions()': the destructor: Python
    removes its C++ QOpenGLFunctions by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QOpenGLFunctions is created by 'QOpenGLFunctions(...)' at once
    where it is handed a cute object, a list, a map or memory, which Qt reads
    as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions back gives a copy the ritual made
    for Python, in a new cute QOpenGLFunctions.
  """

  #  The enums Qt writes inside QOpenGLFunctions, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class OpenGLFeature(CuteFlags):
    """
    The flags enum 'QOpenGLFunctions::OpenGLFeature' of Qt, with the 18 names
    Qt gives in it. Qt names the type of its combinations
    'QOpenGLFunctions::OpenGLFeatures'.
    """

    Multitexture = 0x1
    Shaders = 0x2
    Buffers = 0x4
    Framebuffers = 0x8
    BlendColor = 0x10
    BlendEquation = 0x20
    BlendEquationSeparate = 0x40
    BlendFuncSeparate = 0x80
    BlendSubtract = 0x100
    CompressedTextures = 0x200
    Multisample = 0x400
    StencilSeparate = 0x800
    NPOTTextures = 0x1000
    NPOTTextureRepeat = 0x2000
    FixedFunctionPipeline = 0x4000
    TextureRGFormats = 0x8000
    MultipleRenderTargets = 0x10000
    BlendEquationAdvanced = 0x20000

  OpenGLFeatures = OpenGLFeature

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QOpenGLFunctionsPrivate)
  @overload(NoneType)
  def isInitialized(d: Optional[QOpenGLFunctionsPrivate]) -> bool:
    """
    Calls Qt's 'bool QOpenGLFunctions::isInitialized(const
    QOpenGLFunctionsPrivate *d)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#isInitialized

    Parameters
    ----------

    d : Optional[QOpenGLFunctionsPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QOpenGLFunctions::isInitialized(const QOpenGLFunctionsPrivate *d)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN16QOpenGLFunctions13isInitializedEPK23QOpenGLFunctionsPri'
        'vate',
        CuteMixin._addressOf(d),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions'

  #  Qt's '~QOpenGLFunctions()'. Naming it makes this a value class: Python
  #  owns every C++ QOpenGLFunctions behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QOpenGLFunctionsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLFunctions, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.GET
  def _getD_ptr(self) -> Optional[QOpenGLFunctionsPrivate]:
    """
    Reads Qt's data member 'QOpenGLFunctionsPrivate *
    QOpenGLFunctions::d_ptr'.
    """
    #  reads the data member QOpenGLFunctionsPrivate *
    #      QOpenGLFunctions::d_ptr
    address = self._callAs(
        'QOpenGLFunctions', 'ritual_get_16QOpenGLFunctions5d_ptr',
    )
    from . import QOpenGLFunctionsPrivate
    return QOpenGLFunctionsPrivate._cuteAt(address)

  def openGLFeatures(self) -> OpenGLFeatures:
    """
    Calls Qt's 'QOpenGLFunctions::OpenGLFeatures
    QOpenGLFunctions::openGLFeatures() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#openGLFeatures

    Returns
    -------

    OpenGLFeatures
      The value standing for the combination Qt gave back.
    """
    #  QOpenGLFunctions::OpenGLFeatures QOpenGLFunctions::openGLFeatures()
    #      const
    return QOpenGLFunctions.OpenGLFeatures(self._callAs(
        'QOpenGLFunctions', 'ritual_ZNK16QOpenGLFunctions14openGLFeaturesEv',
    ))

  @overload(OpenGLFeature)
  def hasOpenGLFeature(self, feature: OpenGLFeature) -> bool:
    """
    Calls Qt's 'bool
    QOpenGLFunctions::hasOpenGLFeature(QOpenGLFunctions::OpenGLFeature
    feature) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#hasOpenGLFeature

    Parameters
    ----------

    feature : OpenGLFeature
      Passed on as its number.
    """
    #  bool
    #      QOpenGLFunctions::hasOpenGLFeature(QOpenGLFunctions::OpenGLFeature
    #      feature) const
    return self._callAs(
        'QOpenGLFunctions',
        'ritual_ZNK16QOpenGLFunctions16hasOpenGLFeatureENS_13OpenGLFeatureE',
        feature.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.SET
  def _setD_ptr(self, value: QOpenGLFunctionsPrivate) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctionsPrivate *
    QOpenGLFunctions::d_ptr'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QOpenGLFunctionsPrivate
    if not isinstance(value, (QOpenGLFunctionsPrivate, NoneType)):
      raise TypeException('d_ptr', value, QOpenGLFunctionsPrivate, NoneType)
    #  writes the data member QOpenGLFunctionsPrivate *
    #      QOpenGLFunctions::d_ptr
    self._callAs(
        'QOpenGLFunctions', 'ritual_set_16QOpenGLFunctions5d_ptr',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpenGLFunctions:
    """
    Gives a new QOpenGLFunctions made by Qt's copy constructor: a C++
    QOpenGLFunctions of its own, which Python owns, holding what this one
    holds.
    """
    return QOpenGLFunctions(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions:
    """As '__copy__': C++ copies a QOpenGLFunctions whole."""
    return QOpenGLFunctions(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QOpenGLFunctions::QOpenGLFunctions()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#QOpenGLFunctions
    """
    #  QOpenGLFunctions::QOpenGLFunctions()
    self._noteCreation(QOpenGLFunctions, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QOpenGLFunctionsC1Ev',
    ))

  @overload(QOpenGLContext)
  @overload(NoneType)
  def __init__(self, context: Optional[QOpenGLContext]) -> None:
    """
    Calls Qt's 'QOpenGLFunctions::QOpenGLFunctions(QOpenGLContext *context)'
    at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#QOpenGLFunctions

    Parameters
    ----------

    context : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object. Qt goes on reading it, so the object made holds it for as long
      as it lives itself; the program may let go of it.

    Raises
    ------

    ValueError
      'create' of the context was not called, or gave False: it has no
      functions, and Qt read an address where there was none (the ledger's
      P272).
    """
    if context is not None:
      from . import QOpenGLContext as Context
      if Context.shareGroup(context) is None:
        infoSpec = """This %s was not created, and has no functions: call its
        'create' first."""
        info = infoSpec % type(context).__name__
        raise ValueError(' '.join(info.split()))
    #  QOpenGLFunctions::QOpenGLFunctions(QOpenGLContext *context)
    self._noteCreation(QOpenGLFunctions, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QOpenGLFunctionsC1EP14QOpenGLContext',
        self._madeOnAddress(context),
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions) -> None:
    """
    Calls Qt's 'QOpenGLFunctions::QOpenGLFunctions(const QOpenGLFunctions
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#QOpenGLFunctions

    Parameters
    ----------

    other : QOpenGLFunctions
      Passed on as a value: Qt reads the C++ QOpenGLFunctions, which stays
      Python's own.
    """
    #  QOpenGLFunctions::QOpenGLFunctions(const QOpenGLFunctions &other)
    self._noteCreation(QOpenGLFunctions, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QOpenGLFunctionsC1ERKS_',
        self._valueOf(other, 'QOpenGLFunctions'),
    ))
    self._getUglySide()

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

  def initializeOpenGLFunctions(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::initializeOpenGLFunctions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#initializeOpenGLFunctions
    """
    #  void QOpenGLFunctions::initializeOpenGLFunctions()
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions25initializeOpenGLFunctionsEv',
    )

  @overload(int, int)
  def glBindTexture(self, target: int, texture: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glBindTexture(GLenum target, GLuint
    texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glBindTexture

    Parameters
    ----------

    target : int
      Passed on as it is.

    texture : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glBindTexture(GLenum target, GLuint texture)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions13glBindTextureEjj',
        target, texture,
    )

  @overload(int, int)
  def glBlendFunc(self, sfactor: int, dfactor: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glBlendFunc(GLenum sfactor, GLenum
    dfactor)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glBlendFunc

    Parameters
    ----------

    sfactor : int
      Passed on as it is.

    dfactor : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glBlendFunc(GLenum sfactor, GLenum dfactor)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions11glBlendFuncEjj',
        sfactor, dfactor,
    )

  @overload(int)
  def glClear(self, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glClear(GLbitfield mask)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glClear

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glClear(GLbitfield mask)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions7glClearEj', mask,
    )

  @overload(float, float, float, float)
  def glClearColor(
      self,
      red: float,
      green: float,
      blue: float,
      alpha: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glClearColor(GLclampf red, GLclampf
    green, GLclampf blue, GLclampf alpha)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glClearColor

    Parameters
    ----------

    red : float
      Passed on as it is.

    green : float
      Passed on as it is.

    blue : float
      Passed on as it is.

    alpha : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glClearColor(GLclampf red, GLclampf green,
    #      GLclampf blue, GLclampf alpha)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions12glClearColorEffff',
        red, green, blue, alpha,
    )

  @overload(int)
  def glClearStencil(self, s: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glClearStencil(GLint s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glClearStencil

    Parameters
    ----------

    s : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glClearStencil(GLint s)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions14glClearStencilEi',
        s,
    )

  @overload(int, int, int, int)
  def glColorMask(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glColorMask(GLboolean red, GLboolean
    green, GLboolean blue, GLboolean alpha)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glColorMask

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.

    alpha : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glColorMask(GLboolean red, GLboolean green,
    #      GLboolean blue, GLboolean alpha)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions11glColorMaskEhhhh',
        red, green, blue, alpha,
    )

  @overload(int, int, int, int, int, int, int, int)
  def glCopyTexImage2D(
      self,
      target: int,
      level: int,
      internalformat: int,
      x: int,
      y: int,
      width: int,
      height: int,
      border: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glCopyTexImage2D(GLenum target, GLint
    level, GLenum internalformat, GLint x, GLint y, GLsizei width, GLsizei
    height, GLint border)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glCopyTexImage2D

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    border : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glCopyTexImage2D(GLenum target, GLint level,
    #      GLenum internalformat, GLint x, GLint y, GLsizei width, GLsizei
    #      height, GLint border)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions16glCopyTexImage2DEjijiiiii',
        target, level, internalformat, x, y, width, height, border,
    )

  @overload(int, int, int, int, int, int, int, int)
  def glCopyTexSubImage2D(
      self,
      target: int,
      level: int,
      xoffset: int,
      yoffset: int,
      x: int,
      y: int,
      width: int,
      height: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glCopyTexSubImage2D(GLenum target,
    GLint level, GLint xoffset, GLint yoffset, GLint x, GLint y, GLsizei
    width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glCopyTexSubImage2D

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
      Passed on as it is.

    xoffset : int
      Passed on as it is.

    yoffset : int
      Passed on as it is.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glCopyTexSubImage2D(GLenum target, GLint level,
    #      GLint xoffset, GLint yoffset, GLint x, GLint y, GLsizei width,
    #      GLsizei height)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions19glCopyTexSubImage2DEjiiiiiii',
        target, level, xoffset, yoffset, x, y, width, height,
    )

  @overload(int)
  def glCullFace(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glCullFace(GLenum mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glCullFace

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glCullFace(GLenum mode)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions10glCullFaceEj',
        mode,
    )

  @overload(int, object)
  def glDeleteTextures(self, n: int, textures: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glDeleteTextures(GLsizei n, const
    GLuint *textures)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glDeleteTextures

    Parameters
    ----------

    n : int
      Passed on as it is.

    textures : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'n' unsigned
      ints: GL reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is refused where GL
      reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions::glDeleteTextures(GLsizei n, const GLuint
    #      *textures)
    textures = self._memoryOf(textures, ctypes.c_uint, False)
    self._memoryHolds(textures, n, 4, 'glDeleteTextures')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions16glDeleteTexturesEiPKj',
        n, textures[0],
    )

  @overload(int)
  def glDepthFunc(self, func: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glDepthFunc(GLenum func)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glDepthFunc

    Parameters
    ----------

    func : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glDepthFunc(GLenum func)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions11glDepthFuncEj',
        func,
    )

  @overload(int)
  def glDepthMask(self, flag: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glDepthMask(GLboolean flag)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glDepthMask

    Parameters
    ----------

    flag : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glDepthMask(GLboolean flag)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions11glDepthMaskEh',
        flag,
    )

  @overload(int)
  def glDisable(self, cap: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glDisable(GLenum cap)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glDisable

    Parameters
    ----------

    cap : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glDisable(GLenum cap)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions9glDisableEj', cap,
    )

  @overload(int, int, int)
  def glDrawArrays(self, mode: int, first: int, count: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glDrawArrays(GLenum mode, GLint first,
    GLsizei count)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glDrawArrays

    Parameters
    ----------

    mode : int
      Passed on as it is.

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glDrawArrays(GLenum mode, GLint first, GLsizei
    #      count)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions12glDrawArraysEjii',
        mode, first, count,
    )

  @overload(int, int, int, object)
  def glDrawElements(
      self,
      mode: int,
      count: int,
      type: int,
      indices: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glDrawElements(GLenum mode, GLsizei
    count, GLenum type, const GLvoid *indices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glDrawElements

    Parameters
    ----------

    mode : int
      Passed on as it is.

    count : int
      Passed on as it is.

    type : int
      Passed on as it is.

    indices : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'count' indices,
      each of the bytes 'type' says: GL reads so many there without a look,
      and a smaller one is refused. Qt is handed where it begins. An int is
      taken as an address and passed on as it is, as in C++. None is refused
      where GL reads anything. Where an element buffer is bound, GL takes an
      offset into it instead: an int, or None for 0, and memory is refused.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLFunctions::glDrawElements(GLenum mode, GLsizei count,
    #      GLenum type, const GLvoid *indices)
    indices = self._memoryOf(indices, None, False)
    if self._glUnbound(indices, 'glDrawElements', 0x8895):
      self._memoryHolds(
          indices, count, self._glIndexBytes(type), 'glDrawElements')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions14glDrawElementsEjijPKv',
        mode, count, type, indices[0],
    )

  @overload(int)
  def glEnable(self, cap: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glEnable(GLenum cap)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glEnable

    Parameters
    ----------

    cap : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glEnable(GLenum cap)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions8glEnableEj', cap,
    )

  def glFinish(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glFinish()'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glFinish
    """
    #  void QOpenGLFunctions::glFinish()
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions8glFinishEv',
    )

  def glFlush(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glFlush()'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glFlush
    """
    #  void QOpenGLFunctions::glFlush()
    self._callAs('QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions7glFlushEv')

  @overload(int)
  def glFrontFace(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glFrontFace(GLenum mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glFrontFace

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glFrontFace(GLenum mode)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions11glFrontFaceEj',
        mode,
    )

  @overload(int, object)
  def glGenTextures(self, n: int, textures: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glGenTextures(GLsizei n, GLuint
    *textures)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glGenTextures

    Parameters
    ----------

    n : int
      Passed on as it is.

    textures : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least 'n'
      unsigned ints: GL writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is refused where
      GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions::glGenTextures(GLsizei n, GLuint *textures)
    textures = self._memoryOf(textures, ctypes.c_uint, True)
    self._memoryHolds(textures, n, 4, 'glGenTextures')
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions13glGenTexturesEiPj',
        n, textures[0],
    )

  @overload(int, object)
  def glGetBooleanv(self, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glGetBooleanv(GLenum pname, GLboolean
    *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glGetBooleanv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      bytes as GL takes for the value of 'pname' (measured for each value
      GL's headers name; 16 for one they do not): GL writes up to so many
      there without a look, and a smaller one is refused. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, as in
      C++. None is refused where GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions::glGetBooleanv(GLenum pname, GLboolean *params)
    params = self._memoryOf(params, ctypes.c_ubyte, True)
    self._memoryHolds(
        params, self._glCount('get', pname), 1, 'glGetBooleanv')
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions13glGetBooleanvEjPh',
        pname, params[0],
    )

  def glGetError(self) -> int:
    """
    Calls Qt's 'GLenum QOpenGLFunctions::glGetError()'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glGetError
    """
    #  GLenum QOpenGLFunctions::glGetError()
    return self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions10glGetErrorEv',
    )

  @overload(int, object)
  def glGetFloatv(self, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glGetFloatv(GLenum pname, GLfloat
    *params)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glGetFloatv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      floats as GL takes for the value of 'pname' (measured for each value
      GL's headers name; 16 for one they do not): GL writes up to so many
      there without a look, and a smaller one is refused. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, as in
      C++. None is refused where GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions::glGetFloatv(GLenum pname, GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, True)
    self._memoryHolds(params, self._glCount('get', pname), 4, 'glGetFloatv')
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions11glGetFloatvEjPf',
        pname, params[0],
    )

  @overload(int, object)
  def glGetIntegerv(self, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glGetIntegerv(GLenum pname, GLint
    *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glGetIntegerv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      ints as GL takes for the value of 'pname' (measured for each value GL's
      headers name; 16 for one they do not): GL writes up to so many there
      without a look, and a smaller one is refused. Qt is handed where it
      begins. An int is taken as an address and passed on as it is, as in
      C++. None is refused where GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions::glGetIntegerv(GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('get', pname), 4, 'glGetIntegerv')
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions13glGetIntegervEjPi',
        pname, params[0],
    )

  @overload(int)
  def glGetString(self, name: int) -> Optional[str]:
    """
    Calls Qt's 'const GLubyte *QOpenGLFunctions::glGetString(GLenum name)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glGetString

    Parameters
    ----------

    name : int
      Passed on as it is.

    Returns
    -------

    Optional[str]
      The text of OpenGL, or None where it has none to give.
    """
    #  const GLubyte *QOpenGLFunctions::glGetString(GLenum name)
    address = self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions11glGetStringEj',
        name,
    )
    return self._textAt(address)

  @overload(int, int, object)
  def glGetTexParameterfv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glGetTexParameterfv(GLenum target,
    GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glGetTexParameterfv

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      floats as GL takes for the value of 'pname' (measured for each value
      GL's headers name; 4 for one they do not): GL writes up to so many
      there without a look, and a smaller one is refused. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, as in
      C++. None is refused where GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions::glGetTexParameterfv(GLenum target, GLenum
    #      pname, GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, True)
    self._memoryHolds(
        params, self._glCount('texparameter', pname), 4,
        'glGetTexParameterfv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions19glGetTexParameterfvEjjPf',
        target, pname, params[0],
    )

  @overload(int, int, object)
  def glGetTexParameteriv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glGetTexParameteriv(GLenum target,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glGetTexParameteriv

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      ints as GL takes for the value of 'pname' (measured for each value GL's
      headers name; 4 for one they do not): GL writes up to so many there
      without a look, and a smaller one is refused. Qt is handed where it
      begins. An int is taken as an address and passed on as it is, as in
      C++. None is refused where GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions::glGetTexParameteriv(GLenum target, GLenum
    #      pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('texparameter', pname), 4,
        'glGetTexParameteriv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions19glGetTexParameterivEjjPi',
        target, pname, params[0],
    )

  @overload(int, int)
  def glHint(self, target: int, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glHint(GLenum target, GLenum mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glHint

    Parameters
    ----------

    target : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glHint(GLenum target, GLenum mode)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions6glHintEjj',
        target, mode,
    )

  @overload(int)
  def glIsEnabled(self, cap: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions::glIsEnabled(GLenum cap)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glIsEnabled

    Parameters
    ----------

    cap : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions::glIsEnabled(GLenum cap)
    return self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions11glIsEnabledEj',
        cap,
    )

  @overload(int)
  def glIsTexture(self, texture: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions::glIsTexture(GLuint texture)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glIsTexture

    Parameters
    ----------

    texture : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions::glIsTexture(GLuint texture)
    return self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions11glIsTextureEj',
        texture,
    )

  @overload(float)
  def glLineWidth(self, width: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glLineWidth(GLfloat width)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glLineWidth

    Parameters
    ----------

    width : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glLineWidth(GLfloat width)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions11glLineWidthEf',
        width,
    )

  @overload(int, int)
  def glPixelStorei(self, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glPixelStorei(GLenum pname, GLint
    param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glPixelStorei

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glPixelStorei(GLenum pname, GLint param)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions13glPixelStoreiEji',
        pname, param,
    )

  @overload(float, float)
  def glPolygonOffset(self, factor: float, units: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glPolygonOffset(GLfloat factor,
    GLfloat units)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glPolygonOffset

    Parameters
    ----------

    factor : float
      Passed on as it is.

    units : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glPolygonOffset(GLfloat factor, GLfloat units)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions15glPolygonOffsetEff',
        factor, units,
    )

  @overload(int, int, int, int, int, int, object)
  def glReadPixels(
      self,
      x: int,
      y: int,
      width: int,
      height: int,
      format: int,
      type: int,
      pixels: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glReadPixels(GLint x, GLint y, GLsizei
    width, GLsizei height, GLenum format, GLenum type, GLvoid *pixels)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glReadPixels

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    pixels : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least the
      picture of 'width' by 'height' in 'format' and 'type', its rows as GL's
      pack state lays them out (GL is asked): GL writes up to so many there
      without a look, and a smaller one is refused. Qt is handed where it
      begins. An int is taken as an address and passed on as it is, as in
      C++. None is refused where GL writes anything. Where a pixel pack
      buffer is bound, GL takes an offset into it instead: an int, or None
      for 0, and memory is refused.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLFunctions::glReadPixels(GLint x, GLint y, GLsizei width,
    #      GLsizei height, GLenum format, GLenum type, GLvoid *pixels)
    pixels = self._memoryOf(pixels, None, True)
    self._glPixelsFit(
        pixels, 'glReadPixels', True, width, height, 1, format, type)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions12glReadPixelsEiiiijjPv',
        x, y, width, height, format, type, pixels[0],
    )

  @overload(int, int, int, int)
  def glScissor(self, x: int, y: int, width: int, height: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glScissor(GLint x, GLint y, GLsizei
    width, GLsizei height)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glScissor

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glScissor(GLint x, GLint y, GLsizei width,
    #      GLsizei height)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions9glScissorEiiii',
        x, y, width, height,
    )

  @overload(int, int, int)
  def glStencilFunc(self, func: int, ref: int, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glStencilFunc(GLenum func, GLint ref,
    GLuint mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glStencilFunc

    Parameters
    ----------

    func : int
      Passed on as it is.

    ref : int
      Passed on as it is.

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glStencilFunc(GLenum func, GLint ref, GLuint
    #      mask)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions13glStencilFuncEjij',
        func, ref, mask,
    )

  @overload(int)
  def glStencilMask(self, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glStencilMask(GLuint mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glStencilMask

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glStencilMask(GLuint mask)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions13glStencilMaskEj',
        mask,
    )

  @overload(int, int, int)
  def glStencilOp(self, fail: int, zfail: int, zpass: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glStencilOp(GLenum fail, GLenum zfail,
    GLenum zpass)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glStencilOp

    Parameters
    ----------

    fail : int
      Passed on as it is.

    zfail : int
      Passed on as it is.

    zpass : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glStencilOp(GLenum fail, GLenum zfail, GLenum
    #      zpass)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions11glStencilOpEjjj',
        fail, zfail, zpass,
    )

  @overload(int, int, int, int, int, int, int, int, object)
  def glTexImage2D(
      self,
      target: int,
      level: int,
      internalformat: int,
      width: int,
      height: int,
      border: int,
      format: int,
      type: int,
      pixels: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glTexImage2D(GLenum target, GLint
    level, GLint internalformat, GLsizei width, GLsizei height, GLint border,
    GLenum format, GLenum type, const GLvoid *pixels)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glTexImage2D

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    border : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    pixels : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least the picture of
      'width' by 'height' in 'format' and 'type', its rows as GL's unpack
      state lays them out (GL is asked): GL reads so many there without a
      look, and a smaller one is refused. Qt is handed where it begins. An
      int is taken as an address and passed on as it is, as in C++. None is
      taken: GL reads nothing then. Where a pixel unpack buffer is bound, GL
      takes an offset into it instead: an int, or None for 0, and memory is
      refused.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLFunctions::glTexImage2D(GLenum target, GLint level, GLint
    #      internalformat, GLsizei width, GLsizei height, GLint border,
    #      GLenum format, GLenum type, const GLvoid *pixels)
    pixels = self._memoryOf(pixels, None, False)
    self._glPixelsFit(
        pixels, 'glTexImage2D', False, width, height, 1, format, type,
        empty=True)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions12glTexImage2DEjiiiiijjPKv',
        target, level, internalformat, width, height, border, format, type,
        pixels[0],
    )

  @overload(int, int, float)
  def glTexParameterf(self, target: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glTexParameterf(GLenum target, GLenum
    pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glTexParameterf

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glTexParameterf(GLenum target, GLenum pname,
    #      GLfloat param)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions15glTexParameterfEjjf',
        target, pname, param,
    )

  @overload(int, int, object)
  def glTexParameterfv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glTexParameterfv(GLenum target, GLenum
    pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glTexParameterfv

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least as many floats
      as GL takes for the value of 'pname' (measured for each value GL's
      headers name; 4 for one they do not): GL reads so many there without a
      look, and a smaller one is refused. Qt is handed where it begins. A
      list or tuple of numbers is made into numbers as C has them for the
      call. An int is taken as an address and passed on as it is, as in C++.
      None is refused where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions::glTexParameterfv(GLenum target, GLenum pname,
    #      const GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, False)
    self._memoryHolds(
        params, self._glCount('texparameter', pname), 4, 'glTexParameterfv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions16glTexParameterfvEjjPKf',
        target, pname, params[0],
    )

  @overload(int, int, int)
  def glTexParameteri(self, target: int, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glTexParameteri(GLenum target, GLenum
    pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glTexParameteri

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glTexParameteri(GLenum target, GLenum pname,
    #      GLint param)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions15glTexParameteriEjji',
        target, pname, param,
    )

  @overload(int, int, object)
  def glTexParameteriv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glTexParameteriv(GLenum target, GLenum
    pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glTexParameteriv

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least as many ints as
      GL takes for the value of 'pname' (measured for each value GL's headers
      name; 4 for one they do not): GL reads so many there without a look,
      and a smaller one is refused. Qt is handed where it begins. A list or
      tuple of numbers is made into numbers as C has them for the call. An
      int is taken as an address and passed on as it is, as in C++. None is
      refused where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions::glTexParameteriv(GLenum target, GLenum pname,
    #      const GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self._memoryHolds(
        params, self._glCount('texparameter', pname), 4, 'glTexParameteriv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions16glTexParameterivEjjPKi',
        target, pname, params[0],
    )

  @overload(int, int, int, int, int, int, int, int, object)
  def glTexSubImage2D(
      self,
      target: int,
      level: int,
      xoffset: int,
      yoffset: int,
      width: int,
      height: int,
      format: int,
      type: int,
      pixels: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glTexSubImage2D(GLenum target, GLint
    level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei height,
    GLenum format, GLenum type, const GLvoid *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glTexSubImage2D

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
      Passed on as it is.

    xoffset : int
      Passed on as it is.

    yoffset : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    pixels : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least the picture of
      'width' by 'height' in 'format' and 'type', its rows as GL's unpack
      state lays them out (GL is asked): GL reads so many there without a
      look, and a smaller one is refused. Qt is handed where it begins. An
      int is taken as an address and passed on as it is, as in C++. None is
      refused where GL reads anything. Where a pixel unpack buffer is bound,
      GL takes an offset into it instead: an int, or None for 0, and memory
      is refused.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLFunctions::glTexSubImage2D(GLenum target, GLint level,
    #      GLint xoffset, GLint yoffset, GLsizei width, GLsizei height,
    #      GLenum format, GLenum type, const GLvoid *pixels)
    pixels = self._memoryOf(pixels, None, False)
    self._glPixelsFit(
        pixels, 'glTexSubImage2D', False, width, height, 1, format, type)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions15glTexSubImage2DEjiiiiijjPKv',
        target, level, xoffset, yoffset, width, height, format, type,
        pixels[0],
    )

  @overload(int, int, int, int)
  def glViewport(self, x: int, y: int, width: int, height: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glViewport(GLint x, GLint y, GLsizei
    width, GLsizei height)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glViewport

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glViewport(GLint x, GLint y, GLsizei width,
    #      GLsizei height)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions10glViewportEiiii',
        x, y, width, height,
    )

  @overload(int)
  def glActiveTexture(self, texture: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glActiveTexture(GLenum texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glActiveTexture

    Parameters
    ----------

    texture : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glActiveTexture(GLenum texture)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions15glActiveTextureEj',
        texture,
    )

  @overload(int, int)
  def glAttachShader(self, program: int, shader: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glAttachShader(GLuint program, GLuint
    shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glAttachShader

    Parameters
    ----------

    program : int
      Passed on as it is.

    shader : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glAttachShader(GLuint program, GLuint shader)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions14glAttachShaderEjj',
        program, shader,
    )

  @overload(int, int, str)
  @overload(int, int, NoneType)
  def glBindAttribLocation(
      self,
      program: int,
      index: int,
      name: Optional[str],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glBindAttribLocation(GLuint program,
    GLuint index, const char *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glBindAttribLocation

    Parameters
    ----------

    program : int
      Passed on as it is.

    index : int
      Passed on as it is.

    name : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  void QOpenGLFunctions::glBindAttribLocation(GLuint program, GLuint
    #      index, const char *name)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions20glBindAttribLocationEjjPKc',
        program, index, self._bytesOf(name),
    )

  @overload(int, int)
  def glBindBuffer(self, target: int, buffer: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glBindBuffer(GLenum target, GLuint
    buffer)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glBindBuffer

    Parameters
    ----------

    target : int
      Passed on as it is.

    buffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glBindBuffer(GLenum target, GLuint buffer)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions12glBindBufferEjj',
        target, buffer,
    )

  @overload(int, int)
  def glBindFramebuffer(self, target: int, framebuffer: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glBindFramebuffer(GLenum target,
    GLuint framebuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glBindFramebuffer

    Parameters
    ----------

    target : int
      Passed on as it is.

    framebuffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glBindFramebuffer(GLenum target, GLuint
    #      framebuffer)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions17glBindFramebufferEjj',
        target, framebuffer,
    )

  @overload(int, int)
  def glBindRenderbuffer(self, target: int, renderbuffer: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glBindRenderbuffer(GLenum target,
    GLuint renderbuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glBindRenderbuffer

    Parameters
    ----------

    target : int
      Passed on as it is.

    renderbuffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glBindRenderbuffer(GLenum target, GLuint
    #      renderbuffer)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions18glBindRenderbufferEjj',
        target, renderbuffer,
    )

  @overload(float, float, float, float)
  def glBlendColor(
      self,
      red: float,
      green: float,
      blue: float,
      alpha: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glBlendColor(GLclampf red, GLclampf
    green, GLclampf blue, GLclampf alpha)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glBlendColor

    Parameters
    ----------

    red : float
      Passed on as it is.

    green : float
      Passed on as it is.

    blue : float
      Passed on as it is.

    alpha : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glBlendColor(GLclampf red, GLclampf green,
    #      GLclampf blue, GLclampf alpha)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions12glBlendColorEffff',
        red, green, blue, alpha,
    )

  @overload(int)
  def glBlendEquation(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glBlendEquation(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glBlendEquation

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glBlendEquation(GLenum mode)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions15glBlendEquationEj',
        mode,
    )

  @overload(int, int)
  def glBlendEquationSeparate(self, modeRGB: int, modeAlpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glBlendEquationSeparate(GLenum
    modeRGB, GLenum modeAlpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glBlendEquationSeparate

    Parameters
    ----------

    modeRGB : int
      Passed on as it is.

    modeAlpha : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glBlendEquationSeparate(GLenum modeRGB, GLenum
    #      modeAlpha)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions23glBlendEquationSeparateEjj',
        modeRGB, modeAlpha,
    )

  @overload(int, int, int, int)
  def glBlendFuncSeparate(
      self,
      srcRGB: int,
      dstRGB: int,
      srcAlpha: int,
      dstAlpha: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glBlendFuncSeparate(GLenum srcRGB,
    GLenum dstRGB, GLenum srcAlpha, GLenum dstAlpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glBlendFuncSeparate

    Parameters
    ----------

    srcRGB : int
      Passed on as it is.

    dstRGB : int
      Passed on as it is.

    srcAlpha : int
      Passed on as it is.

    dstAlpha : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glBlendFuncSeparate(GLenum srcRGB, GLenum
    #      dstRGB, GLenum srcAlpha, GLenum dstAlpha)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions19glBlendFuncSeparateEjjjj',
        srcRGB, dstRGB, srcAlpha, dstAlpha,
    )

  @overload(int, int, object, int)
  def glBufferData(
      self,
      target: int,
      size: int,
      data: object,
      usage: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glBufferData(GLenum target,
    qopengl_GLsizeiptr size, const void *data, GLenum usage)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glBufferData

    Parameters
    ----------

    target : int
      Passed on as it is.

    size : int
      Passed on as it is.

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'size' bytes: GL
      reads so many there without a look, and a smaller one is refused. Qt is
      handed where it begins. An int is taken as an address and passed on as
      it is, as in C++. None is taken: GL reads nothing then.

    usage : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions::glBufferData(GLenum target, qopengl_GLsizeiptr
    #      size, const void *data, GLenum usage)
    data = self._memoryOf(data, None, False)
    self._memoryHolds(data, size, 1, 'glBufferData', True)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions12glBufferDataEjlPKvj',
        target, size, data[0], usage,
    )

  @overload(int, int, int, object)
  def glBufferSubData(
      self,
      target: int,
      offset: int,
      size: int,
      data: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glBufferSubData(GLenum target,
    qopengl_GLintptr offset, qopengl_GLsizeiptr size, const void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glBufferSubData

    Parameters
    ----------

    target : int
      Passed on as it is.

    offset : int
      Passed on as it is.

    size : int
      Passed on as it is.

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'size' bytes: GL
      reads so many there without a look, and a smaller one is refused. Qt is
      handed where it begins. An int is taken as an address and passed on as
      it is, as in C++. None is refused where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions::glBufferSubData(GLenum target, qopengl_GLintptr
    #      offset, qopengl_GLsizeiptr size, const void *data)
    data = self._memoryOf(data, None, False)
    self._memoryHolds(data, size, 1, 'glBufferSubData')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions15glBufferSubDataEjllPKv',
        target, offset, size, data[0],
    )

  @overload(int)
  def glCheckFramebufferStatus(self, target: int) -> int:
    """
    Calls Qt's 'GLenum QOpenGLFunctions::glCheckFramebufferStatus(GLenum
    target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glCheckFramebufferStatus

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  GLenum QOpenGLFunctions::glCheckFramebufferStatus(GLenum target)
    return self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions24glCheckFramebufferStatusEj',
        target,
    )

  @overload(float)
  def glClearDepthf(self, depth: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glClearDepthf(GLclampf depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glClearDepthf

    Parameters
    ----------

    depth : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glClearDepthf(GLclampf depth)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions13glClearDepthfEf',
        depth,
    )

  @overload(int)
  def glCompileShader(self, shader: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glCompileShader(GLuint shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glCompileShader

    Parameters
    ----------

    shader : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glCompileShader(GLuint shader)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions15glCompileShaderEj',
        shader,
    )

  @overload(int, int, int, int, int, int, int, object)
  def glCompressedTexImage2D(
      self,
      target: int,
      level: int,
      internalformat: int,
      width: int,
      height: int,
      border: int,
      imageSize: int,
      data: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glCompressedTexImage2D(GLenum target,
    GLint level, GLenum internalformat, GLsizei width, GLsizei height, GLint
    border, GLsizei imageSize, const void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glCompressedTexImage2D

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    border : int
      Passed on as it is.

    imageSize : int
      Passed on as it is.

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'imageSize'
      bytes: GL reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. An int is taken as an address
      and passed on as it is, as in C++. None is taken: GL reads nothing
      then. Where a pixel unpack buffer is bound, GL takes an offset into it
      instead: an int, or None for 0, and memory is refused.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLFunctions::glCompressedTexImage2D(GLenum target, GLint
    #      level, GLenum internalformat, GLsizei width, GLsizei height, GLint
    #      border, GLsizei imageSize, const void *data)
    data = self._memoryOf(data, None, False)
    if self._glUnbound(data, 'glCompressedTexImage2D', 0x88EF):
      self._memoryHolds(data, imageSize, 1, 'glCompressedTexImage2D', True)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions22glCompressedTexImage2DEjijiiiiPKv',
        target, level, internalformat, width, height, border, imageSize,
        data[0],
    )

  @overload(int, int, int, int, int, int, int, int, object)
  def glCompressedTexSubImage2D(
      self,
      target: int,
      level: int,
      xoffset: int,
      yoffset: int,
      width: int,
      height: int,
      format: int,
      imageSize: int,
      data: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glCompressedTexSubImage2D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei
    height, GLenum format, GLsizei imageSize, const void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glCompressedTexSubImage2D

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
      Passed on as it is.

    xoffset : int
      Passed on as it is.

    yoffset : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    format : int
      Passed on as it is.

    imageSize : int
      Passed on as it is.

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'imageSize'
      bytes: GL reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. An int is taken as an address
      and passed on as it is, as in C++. None is refused where GL reads
      anything. Where a pixel unpack buffer is bound, GL takes an offset into
      it instead: an int, or None for 0, and memory is refused.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLFunctions::glCompressedTexSubImage2D(GLenum target, GLint
    #      level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei
    #      height, GLenum format, GLsizei imageSize, const void *data)
    data = self._memoryOf(data, None, False)
    if self._glUnbound(data, 'glCompressedTexSubImage2D', 0x88EF):
      self._memoryHolds(data, imageSize, 1, 'glCompressedTexSubImage2D')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions25glCompressedTexSubImage2DEjiiiiijiPKv',
        target, level, xoffset, yoffset, width, height, format, imageSize,
        data[0],
    )

  def glCreateProgram(self) -> int:
    """
    Calls Qt's 'GLuint QOpenGLFunctions::glCreateProgram()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glCreateProgram
    """
    #  GLuint QOpenGLFunctions::glCreateProgram()
    return self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions15glCreateProgramEv',
    )

  @overload(int)
  def glCreateShader(self, type: int) -> int:
    """
    Calls Qt's 'GLuint QOpenGLFunctions::glCreateShader(GLenum type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glCreateShader

    Parameters
    ----------

    type : int
      Passed on as it is.
    """
    #  GLuint QOpenGLFunctions::glCreateShader(GLenum type)
    return self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions14glCreateShaderEj',
        type,
    )

  @overload(int, object)
  def glDeleteBuffers(self, n: int, buffers: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glDeleteBuffers(GLsizei n, const
    GLuint *buffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glDeleteBuffers

    Parameters
    ----------

    n : int
      Passed on as it is.

    buffers : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'n' unsigned
      ints: GL reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is refused where GL
      reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions::glDeleteBuffers(GLsizei n, const GLuint
    #      *buffers)
    buffers = self._memoryOf(buffers, ctypes.c_uint, False)
    self._memoryHolds(buffers, n, 4, 'glDeleteBuffers')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions15glDeleteBuffersEiPKj',
        n, buffers[0],
    )

  @overload(int, object)
  def glDeleteFramebuffers(self, n: int, framebuffers: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glDeleteFramebuffers(GLsizei n, const
    GLuint *framebuffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glDeleteFramebuffers

    Parameters
    ----------

    n : int
      Passed on as it is.

    framebuffers : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'n' unsigned
      ints: GL reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is refused where GL
      reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions::glDeleteFramebuffers(GLsizei n, const GLuint
    #      *framebuffers)
    framebuffers = self._memoryOf(framebuffers, ctypes.c_uint, False)
    self._memoryHolds(framebuffers, n, 4, 'glDeleteFramebuffers')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions20glDeleteFramebuffersEiPKj',
        n, framebuffers[0],
    )

  @overload(int)
  def glDeleteProgram(self, program: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glDeleteProgram(GLuint program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glDeleteProgram

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glDeleteProgram(GLuint program)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions15glDeleteProgramEj',
        program,
    )

  @overload(int, object)
  def glDeleteRenderbuffers(self, n: int, renderbuffers: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glDeleteRenderbuffers(GLsizei n, const
    GLuint *renderbuffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glDeleteRenderbuffers

    Parameters
    ----------

    n : int
      Passed on as it is.

    renderbuffers : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'n' unsigned
      ints: GL reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is refused where GL
      reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions::glDeleteRenderbuffers(GLsizei n, const GLuint
    #      *renderbuffers)
    renderbuffers = self._memoryOf(renderbuffers, ctypes.c_uint, False)
    self._memoryHolds(renderbuffers, n, 4, 'glDeleteRenderbuffers')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions21glDeleteRenderbuffersEiPKj',
        n, renderbuffers[0],
    )

  @overload(int)
  def glDeleteShader(self, shader: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glDeleteShader(GLuint shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glDeleteShader

    Parameters
    ----------

    shader : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glDeleteShader(GLuint shader)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions14glDeleteShaderEj',
        shader,
    )

  @overload(float, float)
  def glDepthRangef(self, zNear: float, zFar: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glDepthRangef(GLclampf zNear, GLclampf
    zFar)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glDepthRangef

    Parameters
    ----------

    zNear : float
      Passed on as it is.

    zFar : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glDepthRangef(GLclampf zNear, GLclampf zFar)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions13glDepthRangefEff',
        zNear, zFar,
    )

  @overload(int, int)
  def glDetachShader(self, program: int, shader: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glDetachShader(GLuint program, GLuint
    shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glDetachShader

    Parameters
    ----------

    program : int
      Passed on as it is.

    shader : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glDetachShader(GLuint program, GLuint shader)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions14glDetachShaderEjj',
        program, shader,
    )

  @overload(int)
  def glDisableVertexAttribArray(self, index: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glDisableVertexAttribArray(GLuint
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glDisableVertexAttribArray

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glDisableVertexAttribArray(GLuint index)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions26glDisableVertexAttribArrayEj',
        index,
    )

  @overload(int)
  def glEnableVertexAttribArray(self, index: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glEnableVertexAttribArray(GLuint
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glEnableVertexAttribArray

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glEnableVertexAttribArray(GLuint index)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions25glEnableVertexAttribArrayEj',
        index,
    )

  @overload(int, int, int, int)
  def glFramebufferRenderbuffer(
      self,
      target: int,
      attachment: int,
      renderbuffertarget: int,
      renderbuffer: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glFramebufferRenderbuffer(GLenum
    target, GLenum attachment, GLenum renderbuffertarget, GLuint
    renderbuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glFramebufferRenderbuffer

    Parameters
    ----------

    target : int
      Passed on as it is.

    attachment : int
      Passed on as it is.

    renderbuffertarget : int
      Passed on as it is.

    renderbuffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glFramebufferRenderbuffer(GLenum target, GLenum
    #      attachment, GLenum renderbuffertarget, GLuint renderbuffer)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions25glFramebufferRenderbufferEjjjj',
        target, attachment, renderbuffertarget, renderbuffer,
    )

  @overload(int, int, int, int, int)
  def glFramebufferTexture2D(
      self,
      target: int,
      attachment: int,
      textarget: int,
      texture: int,
      level: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glFramebufferTexture2D(GLenum target,
    GLenum attachment, GLenum textarget, GLuint texture, GLint level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glFramebufferTexture2D

    Parameters
    ----------

    target : int
      Passed on as it is.

    attachment : int
      Passed on as it is.

    textarget : int
      Passed on as it is.

    texture : int
      Passed on as it is.

    level : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glFramebufferTexture2D(GLenum target, GLenum
    #      attachment, GLenum textarget, GLuint texture, GLint level)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions22glFramebufferTexture2DEjjjji',
        target, attachment, textarget, texture, level,
    )

  @overload(int, object)
  def glGenBuffers(self, n: int, buffers: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glGenBuffers(GLsizei n, GLuint
    *buffers)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glGenBuffers

    Parameters
    ----------

    n : int
      Passed on as it is.

    buffers : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least 'n'
      unsigned ints: GL writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is refused where
      GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions::glGenBuffers(GLsizei n, GLuint *buffers)
    buffers = self._memoryOf(buffers, ctypes.c_uint, True)
    self._memoryHolds(buffers, n, 4, 'glGenBuffers')
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions12glGenBuffersEiPj',
        n, buffers[0],
    )

  @overload(int)
  def glGenerateMipmap(self, target: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glGenerateMipmap(GLenum target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glGenerateMipmap

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glGenerateMipmap(GLenum target)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions16glGenerateMipmapEj',
        target,
    )

  @overload(int, object)
  def glGenFramebuffers(self, n: int, framebuffers: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glGenFramebuffers(GLsizei n, GLuint
    *framebuffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glGenFramebuffers

    Parameters
    ----------

    n : int
      Passed on as it is.

    framebuffers : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least 'n'
      unsigned ints: GL writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is refused where
      GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions::glGenFramebuffers(GLsizei n, GLuint
    #      *framebuffers)
    framebuffers = self._memoryOf(framebuffers, ctypes.c_uint, True)
    self._memoryHolds(framebuffers, n, 4, 'glGenFramebuffers')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions17glGenFramebuffersEiPj',
        n, framebuffers[0],
    )

  @overload(int, object)
  def glGenRenderbuffers(self, n: int, renderbuffers: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glGenRenderbuffers(GLsizei n, GLuint
    *renderbuffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glGenRenderbuffers

    Parameters
    ----------

    n : int
      Passed on as it is.

    renderbuffers : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least 'n'
      unsigned ints: GL writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is refused where
      GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions::glGenRenderbuffers(GLsizei n, GLuint
    #      *renderbuffers)
    renderbuffers = self._memoryOf(renderbuffers, ctypes.c_uint, True)
    self._memoryHolds(renderbuffers, n, 4, 'glGenRenderbuffers')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions18glGenRenderbuffersEiPj',
        n, renderbuffers[0],
    )

  @overload(int, int, int, object)
  def glGetActiveAttrib(
      self,
      program: int,
      index: int,
      bufsize: int,
      name: object,
  ) -> Tuple[int, int, int]:
    """
    Calls Qt's 'void QOpenGLFunctions::glGetActiveAttrib(GLuint program,
    GLuint index, GLsizei bufsize, GLsizei *length, GLint *size, GLenum
    *type, char *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glGetActiveAttrib

    Parameters
    ----------

    program : int
      Passed on as it is.

    index : int
      Passed on as it is.

    bufsize : int
      Passed on as it is.

    name : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'bufsize' bytes: GL writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is refused where
      GL writes anything.

    Returns
    -------

    Tuple[int, int, int]
      What Qt left in 'length', 'size' and 'type', in that order.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions::glGetActiveAttrib(GLuint program, GLuint index,
    #      GLsizei bufsize, GLsizei *length, GLint *size, GLenum *type, char
    #      *name)
    name = self._memoryOf(name, ctypes.c_char, True)
    self._memoryHolds(name, bufsize, 1, 'glGetActiveAttrib')
    length = ctypes.c_int()
    size = ctypes.c_int()
    type = ctypes.c_uint()
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions17glGetActiveAttribEjjiPiS0_PjPc',
        program, index, bufsize, ctypes.addressof(length),
        ctypes.addressof(size), ctypes.addressof(type), name[0],
    )
    return length.value, size.value, type.value

  @overload(int, int, int, object)
  def glGetActiveUniform(
      self,
      program: int,
      index: int,
      bufsize: int,
      name: object,
  ) -> Tuple[int, int, int]:
    """
    Calls Qt's 'void QOpenGLFunctions::glGetActiveUniform(GLuint program,
    GLuint index, GLsizei bufsize, GLsizei *length, GLint *size, GLenum
    *type, char *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glGetActiveUniform

    Parameters
    ----------

    program : int
      Passed on as it is.

    index : int
      Passed on as it is.

    bufsize : int
      Passed on as it is.

    name : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'bufsize' bytes: GL writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is refused where
      GL writes anything.

    Returns
    -------

    Tuple[int, int, int]
      What Qt left in 'length', 'size' and 'type', in that order.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions::glGetActiveUniform(GLuint program, GLuint
    #      index, GLsizei bufsize, GLsizei *length, GLint *size, GLenum
    #      *type, char *name)
    name = self._memoryOf(name, ctypes.c_char, True)
    self._memoryHolds(name, bufsize, 1, 'glGetActiveUniform')
    length = ctypes.c_int()
    size = ctypes.c_int()
    type = ctypes.c_uint()
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions18glGetActiveUniformEjjiPiS0_PjPc',
        program, index, bufsize, ctypes.addressof(length),
        ctypes.addressof(size), ctypes.addressof(type), name[0],
    )
    return length.value, size.value, type.value

  @overload(int, int, object)
  def glGetAttachedShaders(
      self,
      program: int,
      maxcount: int,
      shaders: object,
  ) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions::glGetAttachedShaders(GLuint program,
    GLsizei maxcount, GLsizei *count, GLuint *shaders)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glGetAttachedShaders

    Parameters
    ----------

    program : int
      Passed on as it is.

    maxcount : int
      Passed on as it is.

    shaders : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'maxcount' unsigned ints: GL writes up to so many there without a look,
      and a smaller one is refused. Qt is handed where it begins. An int is
      taken as an address and passed on as it is, as in C++. None is refused
      where GL writes anything.

    Returns
    -------

    int
      What Qt left in 'count', in that order.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions::glGetAttachedShaders(GLuint program, GLsizei
    #      maxcount, GLsizei *count, GLuint *shaders)
    shaders = self._memoryOf(shaders, ctypes.c_uint, True)
    self._memoryHolds(shaders, maxcount, 4, 'glGetAttachedShaders')
    count = ctypes.c_int()
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions20glGetAttachedShadersEjiPiPj',
        program, maxcount, ctypes.addressof(count), shaders[0],
    )
    return count.value

  @overload(int, str)
  @overload(int, NoneType)
  def glGetAttribLocation(self, program: int, name: Optional[str]) -> int:
    """
    Calls Qt's 'GLint QOpenGLFunctions::glGetAttribLocation(GLuint program,
    const char *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glGetAttribLocation

    Parameters
    ----------

    program : int
      Passed on as it is.

    name : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  GLint QOpenGLFunctions::glGetAttribLocation(GLuint program, const char
    #      *name)
    return self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions19glGetAttribLocationEjPKc',
        program, self._bytesOf(name),
    )

  @overload(int, int, object)
  def glGetBufferParameteriv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glGetBufferParameteriv(GLenum target,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glGetBufferParameteriv

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      ints as GL takes for the value of 'pname' (measured for each value GL's
      headers name; 1 for one they do not): GL writes up to so many there
      without a look, and a smaller one is refused. Qt is handed where it
      begins. An int is taken as an address and passed on as it is, as in
      C++. None is refused where GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions::glGetBufferParameteriv(GLenum target, GLenum
    #      pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('bufferparameter', pname), 4,
        'glGetBufferParameteriv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions22glGetBufferParameterivEjjPi',
        target, pname, params[0],
    )

  @overload(int, int, int, object)
  def glGetFramebufferAttachmentParameteriv(
      self,
      target: int,
      attachment: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions::glGetFramebufferAttachmentParameteriv(GLenum target,
    GLenum attachment, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    attachment : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      ints as GL takes for the value of 'pname' (measured for each value GL's
      headers name; 1 for one they do not): GL writes up to so many there
      without a look, and a smaller one is refused. Qt is handed where it
      begins. An int is taken as an address and passed on as it is, as in
      C++. None is refused where GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions::glGetFramebufferAttachmentParameteriv(GLenum
    #      target, GLenum attachment, GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('attachment', pname), 4,
        'glGetFramebufferAttachmentParameteriv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions37glGetFramebufferAttachmentParameteriv'
        'EjjjPi',
        target, attachment, pname, params[0],
    )

  @overload(int, int, object)
  def glGetProgramiv(self, program: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glGetProgramiv(GLuint program, GLenum
    pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glGetProgramiv

    Parameters
    ----------

    program : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      ints as GL takes for the value of 'pname' (measured for each value GL's
      headers name; 3 for one they do not): GL writes up to so many there
      without a look, and a smaller one is refused. Qt is handed where it
      begins. An int is taken as an address and passed on as it is, as in
      C++. None is refused where GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions::glGetProgramiv(GLuint program, GLenum pname,
    #      GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('program', pname), 4, 'glGetProgramiv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions14glGetProgramivEjjPi',
        program, pname, params[0],
    )

  @overload(int, int, object)
  def glGetProgramInfoLog(
      self,
      program: int,
      bufsize: int,
      infolog: object,
  ) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions::glGetProgramInfoLog(GLuint program,
    GLsizei bufsize, GLsizei *length, char *infolog)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glGetProgramInfoLog

    Parameters
    ----------

    program : int
      Passed on as it is.

    bufsize : int
      Passed on as it is.

    infolog : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'bufsize' bytes: GL writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is refused where
      GL writes anything.

    Returns
    -------

    int
      What Qt left in 'length', in that order.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions::glGetProgramInfoLog(GLuint program, GLsizei
    #      bufsize, GLsizei *length, char *infolog)
    infolog = self._memoryOf(infolog, ctypes.c_char, True)
    self._memoryHolds(infolog, bufsize, 1, 'glGetProgramInfoLog')
    length = ctypes.c_int()
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions19glGetProgramInfoLogEjiPiPc',
        program, bufsize, ctypes.addressof(length), infolog[0],
    )
    return length.value

  @overload(int, int, object)
  def glGetRenderbufferParameteriv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glGetRenderbufferParameteriv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glGetRenderbufferParameteriv

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      ints as GL takes for the value of 'pname' (measured for each value GL's
      headers name; 1 for one they do not): GL writes up to so many there
      without a look, and a smaller one is refused. Qt is handed where it
      begins. An int is taken as an address and passed on as it is, as in
      C++. None is refused where GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions::glGetRenderbufferParameteriv(GLenum target,
    #      GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('renderbuffer', pname), 4,
        'glGetRenderbufferParameteriv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions28glGetRenderbufferParameterivEjjPi',
        target, pname, params[0],
    )

  @overload(int, int, object)
  def glGetShaderiv(self, shader: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glGetShaderiv(GLuint shader, GLenum
    pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glGetShaderiv

    Parameters
    ----------

    shader : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      ints as GL takes for the value of 'pname' (measured for each value GL's
      headers name; 1 for one they do not): GL writes up to so many there
      without a look, and a smaller one is refused. Qt is handed where it
      begins. An int is taken as an address and passed on as it is, as in
      C++. None is refused where GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions::glGetShaderiv(GLuint shader, GLenum pname,
    #      GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('shader', pname), 4, 'glGetShaderiv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions13glGetShaderivEjjPi',
        shader, pname, params[0],
    )

  @overload(int, int, object)
  def glGetShaderInfoLog(
      self,
      shader: int,
      bufsize: int,
      infolog: object,
  ) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions::glGetShaderInfoLog(GLuint shader,
    GLsizei bufsize, GLsizei *length, char *infolog)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glGetShaderInfoLog

    Parameters
    ----------

    shader : int
      Passed on as it is.

    bufsize : int
      Passed on as it is.

    infolog : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'bufsize' bytes: GL writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is refused where
      GL writes anything.

    Returns
    -------

    int
      What Qt left in 'length', in that order.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions::glGetShaderInfoLog(GLuint shader, GLsizei
    #      bufsize, GLsizei *length, char *infolog)
    infolog = self._memoryOf(infolog, ctypes.c_char, True)
    self._memoryHolds(infolog, bufsize, 1, 'glGetShaderInfoLog')
    length = ctypes.c_int()
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions18glGetShaderInfoLogEjiPiPc',
        shader, bufsize, ctypes.addressof(length), infolog[0],
    )
    return length.value

  @overload(int, int, object)
  def glGetShaderPrecisionFormat(
      self,
      shadertype: int,
      precisiontype: int,
      range: object,
  ) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions::glGetShaderPrecisionFormat(GLenum
    shadertype, GLenum precisiontype, GLint *range, GLint *precision)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glGetShaderPrecisionFormat

    Parameters
    ----------

    shadertype : int
      Passed on as it is.

    precisiontype : int
      Passed on as it is.

    range : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least 2 ints:
      GL writes up to so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. An int is taken as an address
      and passed on as it is, as in C++. None is refused where GL writes
      anything.

    Returns
    -------

    int
      What Qt left in 'precision', in that order.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions::glGetShaderPrecisionFormat(GLenum shadertype,
    #      GLenum precisiontype, GLint *range, GLint *precision)
    range = self._memoryOf(range, ctypes.c_int, True)
    self._memoryHolds(range, 2, 4, 'glGetShaderPrecisionFormat')
    precision = ctypes.c_int()
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions26glGetShaderPrecisionFormatEjjPiS0_',
        shadertype, precisiontype, range[0], ctypes.addressof(precision),
    )
    return precision.value

  @overload(int, int, object)
  def glGetShaderSource(
      self,
      shader: int,
      bufsize: int,
      source: object,
  ) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions::glGetShaderSource(GLuint shader,
    GLsizei bufsize, GLsizei *length, char *source)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glGetShaderSource

    Parameters
    ----------

    shader : int
      Passed on as it is.

    bufsize : int
      Passed on as it is.

    source : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'bufsize' bytes: GL writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is refused where
      GL writes anything.

    Returns
    -------

    int
      What Qt left in 'length', in that order.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions::glGetShaderSource(GLuint shader, GLsizei
    #      bufsize, GLsizei *length, char *source)
    source = self._memoryOf(source, ctypes.c_char, True)
    self._memoryHolds(source, bufsize, 1, 'glGetShaderSource')
    length = ctypes.c_int()
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions17glGetShaderSourceEjiPiPc',
        shader, bufsize, ctypes.addressof(length), source[0],
    )
    return length.value

  @overload(int, int, object)
  def glGetUniformfv(
      self,
      program: int,
      location: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glGetUniformfv(GLuint program, GLint
    location, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glGetUniformfv

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      floats as the uniform at 'location' has, by its type, asked of GL (16
      for a matrix of 4 by 4): GL writes up to so many there without a look,
      and a smaller one is refused. Qt is handed where it begins. An int is
      taken as an address and passed on as it is, as in C++. None is refused
      where GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions::glGetUniformfv(GLuint program, GLint location,
    #      GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, True)
    self._memoryHolds(
        params, self._glUniformCount(program, location), 4, 'glGetUniformfv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions14glGetUniformfvEjiPf',
        program, location, params[0],
    )

  @overload(int, int, object)
  def glGetUniformiv(
      self,
      program: int,
      location: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glGetUniformiv(GLuint program, GLint
    location, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glGetUniformiv

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      ints as the uniform at 'location' has, by its type, asked of GL (16 for
      a matrix of 4 by 4): GL writes up to so many there without a look, and
      a smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is refused where
      GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions::glGetUniformiv(GLuint program, GLint location,
    #      GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glUniformCount(program, location), 4, 'glGetUniformiv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions14glGetUniformivEjiPi',
        program, location, params[0],
    )

  @overload(int, str)
  @overload(int, NoneType)
  def glGetUniformLocation(self, program: int, name: Optional[str]) -> int:
    """
    Calls Qt's 'GLint QOpenGLFunctions::glGetUniformLocation(GLuint program,
    const char *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glGetUniformLocation

    Parameters
    ----------

    program : int
      Passed on as it is.

    name : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  GLint QOpenGLFunctions::glGetUniformLocation(GLuint program, const
    #      char *name)
    return self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions20glGetUniformLocationEjPKc',
        program, self._bytesOf(name),
    )

  @overload(int, int, object)
  def glGetVertexAttribfv(
      self,
      index: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glGetVertexAttribfv(GLuint index,
    GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glGetVertexAttribfv

    Parameters
    ----------

    index : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      floats as GL takes for the value of 'pname' (measured for each value
      GL's headers name; 4 for one they do not): GL writes up to so many
      there without a look, and a smaller one is refused. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, as in
      C++. None is refused where GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions::glGetVertexAttribfv(GLuint index, GLenum pname,
    #      GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, True)
    self._memoryHolds(
        params, self._glCount('vertexattrib', pname), 4,
        'glGetVertexAttribfv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions19glGetVertexAttribfvEjjPf',
        index, pname, params[0],
    )

  @overload(int, int, object)
  def glGetVertexAttribiv(
      self,
      index: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glGetVertexAttribiv(GLuint index,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glGetVertexAttribiv

    Parameters
    ----------

    index : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      ints as GL takes for the value of 'pname' (measured for each value GL's
      headers name; 4 for one they do not): GL writes up to so many there
      without a look, and a smaller one is refused. Qt is handed where it
      begins. An int is taken as an address and passed on as it is, as in
      C++. None is refused where GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions::glGetVertexAttribiv(GLuint index, GLenum pname,
    #      GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('vertexattrib', pname), 4,
        'glGetVertexAttribiv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions19glGetVertexAttribivEjjPi',
        index, pname, params[0],
    )

  @overload(int, int, object)
  def glGetVertexAttribPointerv(
      self,
      index: int,
      pname: int,
      pointer: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glGetVertexAttribPointerv(GLuint
    index, GLenum pname, void **pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glGetVertexAttribPointerv

    Parameters
    ----------

    index : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    pointer : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least one
      address: GL writes up to so many there without a look, and a smaller
      one is refused. Qt is handed where it begins. An int is taken as an
      address and passed on as it is, as in C++. None is refused where GL
      writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions::glGetVertexAttribPointerv(GLuint index, GLenum
    #      pname, void **pointer)
    pointer = self._memoryOf(pointer, ctypes.c_void_p, True)
    self._memoryHolds(
        pointer, 1, ctypes.sizeof(ctypes.c_void_p),
        'glGetVertexAttribPointerv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions25glGetVertexAttribPointervEjjPPv',
        index, pname, pointer[0],
    )

  @overload(int)
  def glIsBuffer(self, buffer: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions::glIsBuffer(GLuint buffer)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glIsBuffer

    Parameters
    ----------

    buffer : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions::glIsBuffer(GLuint buffer)
    return self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions10glIsBufferEj',
        buffer,
    )

  @overload(int)
  def glIsFramebuffer(self, framebuffer: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions::glIsFramebuffer(GLuint
    framebuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glIsFramebuffer

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions::glIsFramebuffer(GLuint framebuffer)
    return self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions15glIsFramebufferEj',
        framebuffer,
    )

  @overload(int)
  def glIsProgram(self, program: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions::glIsProgram(GLuint program)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glIsProgram

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions::glIsProgram(GLuint program)
    return self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions11glIsProgramEj',
        program,
    )

  @overload(int)
  def glIsRenderbuffer(self, renderbuffer: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions::glIsRenderbuffer(GLuint
    renderbuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glIsRenderbuffer

    Parameters
    ----------

    renderbuffer : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions::glIsRenderbuffer(GLuint renderbuffer)
    return self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions16glIsRenderbufferEj',
        renderbuffer,
    )

  @overload(int)
  def glIsShader(self, shader: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions::glIsShader(GLuint shader)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glIsShader

    Parameters
    ----------

    shader : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions::glIsShader(GLuint shader)
    return self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions10glIsShaderEj',
        shader,
    )

  @overload(int)
  def glLinkProgram(self, program: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glLinkProgram(GLuint program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glLinkProgram

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glLinkProgram(GLuint program)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions13glLinkProgramEj',
        program,
    )

  def glReleaseShaderCompiler(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glReleaseShaderCompiler()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glReleaseShaderCompiler
    """
    #  void QOpenGLFunctions::glReleaseShaderCompiler()
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions23glReleaseShaderCompilerEv',
    )

  @overload(int, int, int, int)
  def glRenderbufferStorage(
      self,
      target: int,
      internalformat: int,
      width: int,
      height: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glRenderbufferStorage(GLenum target,
    GLenum internalformat, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glRenderbufferStorage

    Parameters
    ----------

    target : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glRenderbufferStorage(GLenum target, GLenum
    #      internalformat, GLsizei width, GLsizei height)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions21glRenderbufferStorageEjjii',
        target, internalformat, width, height,
    )

  @overload(float, int)
  def glSampleCoverage(self, value: float, invert: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glSampleCoverage(GLclampf value,
    GLboolean invert)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glSampleCoverage

    Parameters
    ----------

    value : float
      Passed on as it is.

    invert : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glSampleCoverage(GLclampf value, GLboolean
    #      invert)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions16glSampleCoverageEfh',
        value, invert,
    )

  @overload(int, object, int, object, int)
  def glShaderBinary(
      self,
      n: int,
      shaders: object,
      binaryformat: int,
      binary: object,
      length: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glShaderBinary(GLint n, const GLuint
    *shaders, GLenum binaryformat, const void *binary, GLint length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glShaderBinary

    Parameters
    ----------

    n : int
      Passed on as it is.

    shaders : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'n' unsigned
      ints: GL reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is refused where GL
      reads anything.

    binaryformat : int
      Passed on as it is.

    binary : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'length' bytes:
      GL reads so many there without a look, and a smaller one is refused. Qt
      is handed where it begins. An int is taken as an address and passed on
      as it is, as in C++. None is refused where GL reads anything.

    length : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions::glShaderBinary(GLint n, const GLuint *shaders,
    #      GLenum binaryformat, const void *binary, GLint length)
    shaders = self._memoryOf(shaders, ctypes.c_uint, False)
    binary = self._memoryOf(binary, None, False)
    self._memoryHolds(shaders, n, 4, 'glShaderBinary')
    self._memoryHolds(binary, length, 1, 'glShaderBinary')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions14glShaderBinaryEiPKjjPKvi',
        n, shaders[0], binaryformat, binary[0], length,
    )

  @overload(int, int, object, object)
  def glShaderSource(
      self,
      shader: int,
      count: int,
      string: object,
      length: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glShaderSource(GLuint shader, GLsizei
    count, const char **string, const GLint *length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glShaderSource

    Parameters
    ----------

    shader : int
      Passed on as it is.

    count : int
      Passed on as it is.

    string : object
      Texts Qt reads: a list of at least 'count' texts, each a str or bytes,
      made into texts of C for the call, none shorter than its length in
      'length' where that is 0 or more; or memory with the buffer protocol of
      at least 'count' addresses of texts of C. GL reads so many there
      without a look, and fewer are refused. An int is taken as an address
      and passed on as it is, as in C++. None is refused where GL reads
      anything.

    length : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'count' ints: GL
      reads so many there without a look, and a smaller one is refused. Qt is
      handed where it begins. A list or tuple of numbers is made into numbers
      as C has them for the call. An int is taken as an address and passed on
      as it is, as in C++. None is taken: GL reads nothing then.

    Raises
    ------

    ValueError
      The memory holds less than GL reads or writes there, or None is given
      where it reads or writes anything.
    """
    #  void QOpenGLFunctions::glShaderSource(GLuint shader, GLsizei count,
    #      const char **string, const GLint *length)
    string = self._memoryOf(string, ctypes.c_char_p, False)
    length = self._memoryOf(length, ctypes.c_int, False)
    self._memoryHolds(length, count, 4, 'glShaderSource', True)
    self._glTextsFit(string, count, length, 'glShaderSource')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions14glShaderSourceEjiPPKcPKi',
        shader, count, string[0], length[0],
    )

  @overload(int, int, int, int)
  def glStencilFuncSeparate(
      self,
      face: int,
      func: int,
      ref: int,
      mask: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glStencilFuncSeparate(GLenum face,
    GLenum func, GLint ref, GLuint mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glStencilFuncSeparate

    Parameters
    ----------

    face : int
      Passed on as it is.

    func : int
      Passed on as it is.

    ref : int
      Passed on as it is.

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glStencilFuncSeparate(GLenum face, GLenum func,
    #      GLint ref, GLuint mask)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions21glStencilFuncSeparateEjjij',
        face, func, ref, mask,
    )

  @overload(int, int)
  def glStencilMaskSeparate(self, face: int, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glStencilMaskSeparate(GLenum face,
    GLuint mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glStencilMaskSeparate

    Parameters
    ----------

    face : int
      Passed on as it is.

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glStencilMaskSeparate(GLenum face, GLuint mask)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions21glStencilMaskSeparateEjj',
        face, mask,
    )

  @overload(int, int, int, int)
  def glStencilOpSeparate(
      self,
      face: int,
      fail: int,
      zfail: int,
      zpass: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glStencilOpSeparate(GLenum face,
    GLenum fail, GLenum zfail, GLenum zpass)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glStencilOpSeparate

    Parameters
    ----------

    face : int
      Passed on as it is.

    fail : int
      Passed on as it is.

    zfail : int
      Passed on as it is.

    zpass : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glStencilOpSeparate(GLenum face, GLenum fail,
    #      GLenum zfail, GLenum zpass)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions19glStencilOpSeparateEjjjj',
        face, fail, zfail, zpass,
    )

  @overload(int, float)
  def glUniform1f(self, location: int, x: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glUniform1f(GLint location, GLfloat
    x)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glUniform1f

    Parameters
    ----------

    location : int
      Passed on as it is.

    x : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glUniform1f(GLint location, GLfloat x)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions11glUniform1fEif',
        location, x,
    )

  @overload(int, int, object)
  def glUniform1fv(self, location: int, count: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glUniform1fv(GLint location, GLsizei
    count, const GLfloat *v)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glUniform1fv

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 1 floats for
      each of 'count': GL reads so many there without a look, and a smaller
      one is refused. Qt is handed where it begins. A list or tuple of
      numbers is made into numbers as C has them for the call. An int is
      taken as an address and passed on as it is, as in C++. None is refused
      where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions::glUniform1fv(GLint location, GLsizei count,
    #      const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self._memoryHolds(v, count * 1, 4, 'glUniform1fv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions12glUniform1fvEiiPKf',
        location, count, v[0],
    )

  @overload(int, int)
  def glUniform1i(self, location: int, x: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glUniform1i(GLint location, GLint x)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glUniform1i

    Parameters
    ----------

    location : int
      Passed on as it is.

    x : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glUniform1i(GLint location, GLint x)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions11glUniform1iEii',
        location, x,
    )

  @overload(int, int, object)
  def glUniform1iv(self, location: int, count: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glUniform1iv(GLint location, GLsizei
    count, const GLint *v)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glUniform1iv

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 1 ints for each
      of 'count': GL reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is refused where GL
      reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions::glUniform1iv(GLint location, GLsizei count,
    #      const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self._memoryHolds(v, count * 1, 4, 'glUniform1iv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions12glUniform1ivEiiPKi',
        location, count, v[0],
    )

  @overload(int, float, float)
  def glUniform2f(self, location: int, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glUniform2f(GLint location, GLfloat x,
    GLfloat y)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glUniform2f

    Parameters
    ----------

    location : int
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glUniform2f(GLint location, GLfloat x, GLfloat
    #      y)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions11glUniform2fEiff',
        location, x, y,
    )

  @overload(int, int, object)
  def glUniform2fv(self, location: int, count: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glUniform2fv(GLint location, GLsizei
    count, const GLfloat *v)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glUniform2fv

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 2 floats for
      each of 'count': GL reads so many there without a look, and a smaller
      one is refused. Qt is handed where it begins. A list or tuple of
      numbers is made into numbers as C has them for the call. An int is
      taken as an address and passed on as it is, as in C++. None is refused
      where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions::glUniform2fv(GLint location, GLsizei count,
    #      const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self._memoryHolds(v, count * 2, 4, 'glUniform2fv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions12glUniform2fvEiiPKf',
        location, count, v[0],
    )

  @overload(int, int, int)
  def glUniform2i(self, location: int, x: int, y: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glUniform2i(GLint location, GLint x,
    GLint y)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glUniform2i

    Parameters
    ----------

    location : int
      Passed on as it is.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glUniform2i(GLint location, GLint x, GLint y)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions11glUniform2iEiii',
        location, x, y,
    )

  @overload(int, int, object)
  def glUniform2iv(self, location: int, count: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glUniform2iv(GLint location, GLsizei
    count, const GLint *v)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glUniform2iv

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 2 ints for each
      of 'count': GL reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is refused where GL
      reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions::glUniform2iv(GLint location, GLsizei count,
    #      const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self._memoryHolds(v, count * 2, 4, 'glUniform2iv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions12glUniform2ivEiiPKi',
        location, count, v[0],
    )

  @overload(int, float, float, float)
  def glUniform3f(self, location: int, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glUniform3f(GLint location, GLfloat x,
    GLfloat y, GLfloat z)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glUniform3f

    Parameters
    ----------

    location : int
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glUniform3f(GLint location, GLfloat x, GLfloat
    #      y, GLfloat z)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions11glUniform3fEifff',
        location, x, y, z,
    )

  @overload(int, int, object)
  def glUniform3fv(self, location: int, count: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glUniform3fv(GLint location, GLsizei
    count, const GLfloat *v)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glUniform3fv

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 3 floats for
      each of 'count': GL reads so many there without a look, and a smaller
      one is refused. Qt is handed where it begins. A list or tuple of
      numbers is made into numbers as C has them for the call. An int is
      taken as an address and passed on as it is, as in C++. None is refused
      where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions::glUniform3fv(GLint location, GLsizei count,
    #      const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self._memoryHolds(v, count * 3, 4, 'glUniform3fv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions12glUniform3fvEiiPKf',
        location, count, v[0],
    )

  @overload(int, int, int, int)
  def glUniform3i(self, location: int, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glUniform3i(GLint location, GLint x,
    GLint y, GLint z)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glUniform3i

    Parameters
    ----------

    location : int
      Passed on as it is.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glUniform3i(GLint location, GLint x, GLint y,
    #      GLint z)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions11glUniform3iEiiii',
        location, x, y, z,
    )

  @overload(int, int, object)
  def glUniform3iv(self, location: int, count: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glUniform3iv(GLint location, GLsizei
    count, const GLint *v)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glUniform3iv

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 3 ints for each
      of 'count': GL reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is refused where GL
      reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions::glUniform3iv(GLint location, GLsizei count,
    #      const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self._memoryHolds(v, count * 3, 4, 'glUniform3iv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions12glUniform3ivEiiPKi',
        location, count, v[0],
    )

  @overload(int, float, float, float, float)
  def glUniform4f(
      self,
      location: int,
      x: float,
      y: float,
      z: float,
      w: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glUniform4f(GLint location, GLfloat x,
    GLfloat y, GLfloat z, GLfloat w)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glUniform4f

    Parameters
    ----------

    location : int
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.

    w : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glUniform4f(GLint location, GLfloat x, GLfloat
    #      y, GLfloat z, GLfloat w)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions11glUniform4fEiffff',
        location, x, y, z, w,
    )

  @overload(int, int, object)
  def glUniform4fv(self, location: int, count: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glUniform4fv(GLint location, GLsizei
    count, const GLfloat *v)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glUniform4fv

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 4 floats for
      each of 'count': GL reads so many there without a look, and a smaller
      one is refused. Qt is handed where it begins. A list or tuple of
      numbers is made into numbers as C has them for the call. An int is
      taken as an address and passed on as it is, as in C++. None is refused
      where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions::glUniform4fv(GLint location, GLsizei count,
    #      const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self._memoryHolds(v, count * 4, 4, 'glUniform4fv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions12glUniform4fvEiiPKf',
        location, count, v[0],
    )

  @overload(int, int, int, int, int)
  def glUniform4i(
      self,
      location: int,
      x: int,
      y: int,
      z: int,
      w: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glUniform4i(GLint location, GLint x,
    GLint y, GLint z, GLint w)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glUniform4i

    Parameters
    ----------

    location : int
      Passed on as it is.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.

    w : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glUniform4i(GLint location, GLint x, GLint y,
    #      GLint z, GLint w)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions11glUniform4iEiiiii',
        location, x, y, z, w,
    )

  @overload(int, int, object)
  def glUniform4iv(self, location: int, count: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glUniform4iv(GLint location, GLsizei
    count, const GLint *v)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glUniform4iv

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 4 ints for each
      of 'count': GL reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is refused where GL
      reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions::glUniform4iv(GLint location, GLsizei count,
    #      const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self._memoryHolds(v, count * 4, 4, 'glUniform4iv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions12glUniform4ivEiiPKi',
        location, count, v[0],
    )

  @overload(int, int, int, object)
  def glUniformMatrix2fv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glUniformMatrix2fv(GLint location,
    GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glUniformMatrix2fv

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    transpose : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 4 floats for
      each of 'count': GL reads so many there without a look, and a smaller
      one is refused. Qt is handed where it begins. A list or tuple of
      numbers is made into numbers as C has them for the call. An int is
      taken as an address and passed on as it is, as in C++. None is refused
      where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions::glUniformMatrix2fv(GLint location, GLsizei
    #      count, GLboolean transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 4, 4, 'glUniformMatrix2fv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions18glUniformMatrix2fvEiihPKf',
        location, count, transpose, value[0],
    )

  @overload(int, int, int, object)
  def glUniformMatrix3fv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glUniformMatrix3fv(GLint location,
    GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glUniformMatrix3fv

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    transpose : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 9 floats for
      each of 'count': GL reads so many there without a look, and a smaller
      one is refused. Qt is handed where it begins. A list or tuple of
      numbers is made into numbers as C has them for the call. An int is
      taken as an address and passed on as it is, as in C++. None is refused
      where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions::glUniformMatrix3fv(GLint location, GLsizei
    #      count, GLboolean transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 9, 4, 'glUniformMatrix3fv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions18glUniformMatrix3fvEiihPKf',
        location, count, transpose, value[0],
    )

  @overload(int, int, int, object)
  def glUniformMatrix4fv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glUniformMatrix4fv(GLint location,
    GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glUniformMatrix4fv

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    transpose : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 16 floats for
      each of 'count': GL reads so many there without a look, and a smaller
      one is refused. Qt is handed where it begins. A list or tuple of
      numbers is made into numbers as C has them for the call. An int is
      taken as an address and passed on as it is, as in C++. None is refused
      where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions::glUniformMatrix4fv(GLint location, GLsizei
    #      count, GLboolean transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 16, 4, 'glUniformMatrix4fv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions18glUniformMatrix4fvEiihPKf',
        location, count, transpose, value[0],
    )

  @overload(int)
  def glUseProgram(self, program: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glUseProgram(GLuint program)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions.html#glUseProgram

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glUseProgram(GLuint program)
    self._callAs(
        'QOpenGLFunctions', 'ritual_ZN16QOpenGLFunctions12glUseProgramEj',
        program,
    )

  @overload(int)
  def glValidateProgram(self, program: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glValidateProgram(GLuint program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glValidateProgram

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glValidateProgram(GLuint program)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions17glValidateProgramEj',
        program,
    )

  @overload(int, float)
  def glVertexAttrib1f(self, indx: int, x: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glVertexAttrib1f(GLuint indx, GLfloat
    x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glVertexAttrib1f

    Parameters
    ----------

    indx : int
      Passed on as it is.

    x : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glVertexAttrib1f(GLuint indx, GLfloat x)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions16glVertexAttrib1fEjf',
        indx, x,
    )

  @overload(int, object)
  def glVertexAttrib1fv(self, indx: int, values: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glVertexAttrib1fv(GLuint indx, const
    GLfloat *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glVertexAttrib1fv

    Parameters
    ----------

    indx : int
      Passed on as it is.

    values : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least one float: GL
      reads so many there without a look, and a smaller one is refused. Qt is
      handed where it begins. A list or tuple of numbers is made into numbers
      as C has them for the call. An int is taken as an address and passed on
      as it is, as in C++. None is refused where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions::glVertexAttrib1fv(GLuint indx, const GLfloat
    #      *values)
    values = self._memoryOf(values, ctypes.c_float, False)
    self._memoryHolds(values, 1, 4, 'glVertexAttrib1fv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions17glVertexAttrib1fvEjPKf',
        indx, values[0],
    )

  @overload(int, float, float)
  def glVertexAttrib2f(self, indx: int, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glVertexAttrib2f(GLuint indx, GLfloat
    x, GLfloat y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glVertexAttrib2f

    Parameters
    ----------

    indx : int
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glVertexAttrib2f(GLuint indx, GLfloat x,
    #      GLfloat y)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions16glVertexAttrib2fEjff',
        indx, x, y,
    )

  @overload(int, object)
  def glVertexAttrib2fv(self, indx: int, values: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glVertexAttrib2fv(GLuint indx, const
    GLfloat *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glVertexAttrib2fv

    Parameters
    ----------

    indx : int
      Passed on as it is.

    values : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 2 floats: GL
      reads so many there without a look, and a smaller one is refused. Qt is
      handed where it begins. A list or tuple of numbers is made into numbers
      as C has them for the call. An int is taken as an address and passed on
      as it is, as in C++. None is refused where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions::glVertexAttrib2fv(GLuint indx, const GLfloat
    #      *values)
    values = self._memoryOf(values, ctypes.c_float, False)
    self._memoryHolds(values, 2, 4, 'glVertexAttrib2fv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions17glVertexAttrib2fvEjPKf',
        indx, values[0],
    )

  @overload(int, float, float, float)
  def glVertexAttrib3f(
      self,
      indx: int,
      x: float,
      y: float,
      z: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glVertexAttrib3f(GLuint indx, GLfloat
    x, GLfloat y, GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glVertexAttrib3f

    Parameters
    ----------

    indx : int
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glVertexAttrib3f(GLuint indx, GLfloat x,
    #      GLfloat y, GLfloat z)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions16glVertexAttrib3fEjfff',
        indx, x, y, z,
    )

  @overload(int, object)
  def glVertexAttrib3fv(self, indx: int, values: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glVertexAttrib3fv(GLuint indx, const
    GLfloat *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glVertexAttrib3fv

    Parameters
    ----------

    indx : int
      Passed on as it is.

    values : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 3 floats: GL
      reads so many there without a look, and a smaller one is refused. Qt is
      handed where it begins. A list or tuple of numbers is made into numbers
      as C has them for the call. An int is taken as an address and passed on
      as it is, as in C++. None is refused where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions::glVertexAttrib3fv(GLuint indx, const GLfloat
    #      *values)
    values = self._memoryOf(values, ctypes.c_float, False)
    self._memoryHolds(values, 3, 4, 'glVertexAttrib3fv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions17glVertexAttrib3fvEjPKf',
        indx, values[0],
    )

  @overload(int, float, float, float, float)
  def glVertexAttrib4f(
      self,
      indx: int,
      x: float,
      y: float,
      z: float,
      w: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glVertexAttrib4f(GLuint indx, GLfloat
    x, GLfloat y, GLfloat z, GLfloat w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glVertexAttrib4f

    Parameters
    ----------

    indx : int
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.

    w : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions::glVertexAttrib4f(GLuint indx, GLfloat x,
    #      GLfloat y, GLfloat z, GLfloat w)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions16glVertexAttrib4fEjffff',
        indx, x, y, z, w,
    )

  @overload(int, object)
  def glVertexAttrib4fv(self, indx: int, values: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glVertexAttrib4fv(GLuint indx, const
    GLfloat *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glVertexAttrib4fv

    Parameters
    ----------

    indx : int
      Passed on as it is.

    values : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 4 floats: GL
      reads so many there without a look, and a smaller one is refused. Qt is
      handed where it begins. A list or tuple of numbers is made into numbers
      as C has them for the call. An int is taken as an address and passed on
      as it is, as in C++. None is refused where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions::glVertexAttrib4fv(GLuint indx, const GLfloat
    #      *values)
    values = self._memoryOf(values, ctypes.c_float, False)
    self._memoryHolds(values, 4, 4, 'glVertexAttrib4fv')
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions17glVertexAttrib4fvEjPKf',
        indx, values[0],
    )

  @overload(int, int, int, int, int, object)
  def glVertexAttribPointer(
      self,
      indx: int,
      size: int,
      type: int,
      normalized: int,
      stride: int,
      ptr: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions::glVertexAttribPointer(GLuint indx,
    GLint size, GLenum type, GLboolean normalized, GLsizei stride, const void
    *ptr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions.html#glVertexAttribPointer

    Parameters
    ----------

    indx : int
      Passed on as it is.

    size : int
      Passed on as it is.

    type : int
      Passed on as it is.

    normalized : int
      Passed on as it is.

    stride : int
      Passed on as it is.

    ptr : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address. Memory of Python is
      kept for OpenGL, which reads there as it draws, until it is told
      another place: the program needs to keep nothing.
    """
    from . import QOpenGLContext
    #  void QOpenGLFunctions::glVertexAttribPointer(GLuint indx, GLint size,
    #      GLenum type, GLboolean normalized, GLsizei stride, const void
    #      *ptr)
    ptr = self._memoryOf(ptr, None, False)
    self._callAs(
        'QOpenGLFunctions',
        'ritual_ZN16QOpenGLFunctions21glVertexAttribPointerEjijhiPKv',
        indx, size, type, normalized, stride, ptr[0],
    )
    QOpenGLContext._keepArray(indx, ptr[1])
