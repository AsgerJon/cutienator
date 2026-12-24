"""
QOpenGLExtraFunctions binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qopenglextrafunctions.h, Qt 6.12.0. Changes made here are lost, save
#  'glVertexAttribIPointer', written by hand on 2026-12-15, and
#  'glDrawRangeElements', 'glTexImage3D', 'glTexSubImage3D',
#  'glCompressedTexImage3D', 'glCompressedTexSubImage3D', 'glGenQueries',
#  'glDeleteQueries', 'glGetQueryiv', 'glGetQueryObjectuiv',
#  'glGetBufferPointerv', 'glDrawBuffers', 'glUniformMatrix2x3fv',
#  'glUniformMatrix3x2fv', 'glUniformMatrix2x4fv', 'glUniformMatrix4x2fv',
#  'glUniformMatrix3x4fv', 'glUniformMatrix4x3fv', 'glDeleteVertexArrays',
#  'glGenVertexArrays', 'glGetIntegeri_v', 'glTransformFeedbackVaryings',
#  'glGetTransformFeedbackVarying', 'glGetVertexAttribIiv',
#  'glGetVertexAttribIuiv', 'glVertexAttribI4iv', 'glVertexAttribI4uiv',
#  'glGetUniformuiv', 'glGetFragDataLocation', 'glUniform1uiv',
#  'glUniform2uiv', 'glUniform3uiv', 'glUniform4uiv', 'glClearBufferiv',
#  'glClearBufferuiv', 'glClearBufferfv', 'glGetUniformIndices',
#  'glGetActiveUniformsiv', 'glGetUniformBlockIndex',
#  'glGetActiveUniformBlockiv', 'glGetActiveUniformBlockName',
#  'glDrawElementsInstanced', 'glGetInteger64v', 'glGetSynciv',
#  'glGetInteger64i_v', 'glGetBufferParameteri64v', 'glGenSamplers',
#  'glDeleteSamplers', 'glSamplerParameteriv', 'glSamplerParameterfv',
#  'glGetSamplerParameteriv', 'glGetSamplerParameterfv',
#  'glDeleteTransformFeedbacks', 'glGenTransformFeedbacks',
#  'glGetProgramBinary', 'glProgramBinary', 'glInvalidateFramebuffer',
#  'glInvalidateSubFramebuffer', 'glGetInternalformativ',
#  'glDrawArraysIndirect', 'glDrawElementsIndirect',
#  'glGetFramebufferParameteriv', 'glGetProgramInterfaceiv',
#  'glGetProgramResourceIndex', 'glGetProgramResourceName',
#  'glGetProgramResourceiv', 'glGetProgramResourceLocation',
#  'glCreateShaderProgramv', 'glDeleteProgramPipelines',
#  'glGenProgramPipelines', 'glGetProgramPipelineiv', 'glProgramUniform1iv',
#  'glProgramUniform2iv', 'glProgramUniform3iv', 'glProgramUniform4iv',
#  'glProgramUniform1uiv', 'glProgramUniform2uiv', 'glProgramUniform3uiv',
#  'glProgramUniform4uiv', 'glProgramUniform1fv', 'glProgramUniform2fv',
#  'glProgramUniform3fv', 'glProgramUniform4fv', 'glProgramUniformMatrix2fv',
#  'glProgramUniformMatrix3fv', 'glProgramUniformMatrix4fv',
#  'glProgramUniformMatrix2x3fv', 'glProgramUniformMatrix3x2fv',
#  'glProgramUniformMatrix2x4fv', 'glProgramUniformMatrix4x2fv',
#  'glProgramUniformMatrix3x4fv', 'glProgramUniformMatrix4x3fv',
#  'glGetProgramPipelineInfoLog', 'glGetBooleani_v', 'glGetMultisamplefv',
#  'glGetTexLevelParameteriv', 'glGetTexLevelParameterfv',
#  'glDebugMessageControl', 'glDebugMessageInsert', 'glGetDebugMessageLog',
#  'glPushDebugGroup', 'glObjectLabel', 'glGetObjectLabel',
#  'glObjectPtrLabel', 'glGetObjectPtrLabel', 'glGetPointerv',
#  'glDrawElementsBaseVertex', 'glDrawRangeElementsBaseVertex',
#  'glDrawElementsInstancedBaseVertex', 'glReadnPixels', 'glGetnUniformfv',
#  'glGetnUniformiv', 'glGetnUniformuiv', 'glTexParameterIiv',
#  'glTexParameterIuiv', 'glGetTexParameterIiv', 'glGetTexParameterIuiv',
#  'glSamplerParameterIiv', 'glSamplerParameterIuiv',
#  'glGetSamplerParameterIiv', 'glGetSamplerParameterIuiv', written by hand
#  on 2026-12-18, and '__init__', written by hand on 2026-12-19, and
#  'glDebugMessageCallback', written by hand on 2026-12-23, and
#  'glGetStringi', written by hand on 2026-12-24, and '__init__', written by
#  hand on 2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QOpenGLFunctions

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from . import QOpenGLContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpenGLContext = WAIT['QOpenGLContext']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpenGLExtraFunctions(QOpenGLFunctions):
  """
  The cute side of Qt's QOpenGLExtraFunctions: a plain Python object standing
  in front of one C++ QOpenGLExtraFunctions.

  It is built on the cute 'QOpenGLFunctions', as Qt's QOpenGLExtraFunctions
  is built on Qt's QOpenGLFunctions, and has everything that class has.

  C++ hands a QOpenGLExtraFunctions around as a copy, so every C++
  QOpenGLExtraFunctions behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpenGLExtraFunctions that has a ritual and that
  Python can call so far, 216 names in all: 'glReadBuffer',
  'glDrawRangeElements', 'glTexImage3D', 'glTexSubImage3D',
  'glCopyTexSubImage3D', 'glCompressedTexImage3D',
  'glCompressedTexSubImage3D', 'glGenQueries', 'glDeleteQueries',
  'glIsQuery', 'glBeginQuery', 'glEndQuery', 'glGetQueryiv',
  'glGetQueryObjectuiv', 'glUnmapBuffer', 'glGetBufferPointerv',
  'glDrawBuffers', 'glUniformMatrix2x3fv', 'glUniformMatrix3x2fv',
  'glUniformMatrix2x4fv', 'glUniformMatrix4x2fv', 'glUniformMatrix3x4fv',
  'glUniformMatrix4x3fv', 'glBlitFramebuffer',
  'glRenderbufferStorageMultisample', 'glFramebufferTextureLayer',
  'glMapBufferRange', 'glFlushMappedBufferRange', 'glBindVertexArray',
  'glDeleteVertexArrays', 'glGenVertexArrays', 'glIsVertexArray',
  'glGetIntegeri_v', 'glBeginTransformFeedback', 'glEndTransformFeedback',
  'glBindBufferRange', 'glBindBufferBase', 'glTransformFeedbackVaryings',
  'glGetTransformFeedbackVarying', 'glVertexAttribIPointer',
  'glGetVertexAttribIiv', 'glGetVertexAttribIuiv', 'glVertexAttribI4i',
  'glVertexAttribI4ui', 'glVertexAttribI4iv', 'glVertexAttribI4uiv',
  'glGetUniformuiv', 'glGetFragDataLocation', 'glUniform1ui', 'glUniform2ui',
  'glUniform3ui', 'glUniform4ui', 'glUniform1uiv', 'glUniform2uiv',
  'glUniform3uiv', 'glUniform4uiv', 'glClearBufferiv', 'glClearBufferuiv',
  'glClearBufferfv', 'glClearBufferfi', 'glGetStringi',
  'glCopyBufferSubData', 'glGetUniformIndices', 'glGetActiveUniformsiv',
  'glGetUniformBlockIndex', 'glGetActiveUniformBlockiv',
  'glGetActiveUniformBlockName', 'glUniformBlockBinding',
  'glDrawArraysInstanced', 'glDrawElementsInstanced', 'glFenceSync',
  'glIsSync', 'glDeleteSync', 'glClientWaitSync', 'glWaitSync',
  'glGetInteger64v', 'glGetSynciv', 'glGetInteger64i_v',
  'glGetBufferParameteri64v', 'glGenSamplers', 'glDeleteSamplers',
  'glIsSampler', 'glBindSampler', 'glSamplerParameteri',
  'glSamplerParameteriv', 'glSamplerParameterf', 'glSamplerParameterfv',
  'glGetSamplerParameteriv', 'glGetSamplerParameterfv',
  'glVertexAttribDivisor', 'glBindTransformFeedback',
  'glDeleteTransformFeedbacks', 'glGenTransformFeedbacks',
  'glIsTransformFeedback', 'glPauseTransformFeedback',
  'glResumeTransformFeedback', 'glGetProgramBinary', 'glProgramBinary',
  'glProgramParameteri', 'glInvalidateFramebuffer',
  'glInvalidateSubFramebuffer', 'glTexStorage2D', 'glTexStorage3D',
  'glGetInternalformativ', 'glDispatchCompute', 'glDispatchComputeIndirect',
  'glDrawArraysIndirect', 'glDrawElementsIndirect',
  'glFramebufferParameteri', 'glGetFramebufferParameteriv',
  'glGetProgramInterfaceiv', 'glGetProgramResourceIndex',
  'glGetProgramResourceName', 'glGetProgramResourceiv',
  'glGetProgramResourceLocation', 'glUseProgramStages',
  'glActiveShaderProgram', 'glCreateShaderProgramv', 'glBindProgramPipeline',
  'glDeleteProgramPipelines', 'glGenProgramPipelines', 'glIsProgramPipeline',
  'glGetProgramPipelineiv', 'glProgramUniform1i', 'glProgramUniform2i',
  'glProgramUniform3i', 'glProgramUniform4i', 'glProgramUniform1ui',
  'glProgramUniform2ui', 'glProgramUniform3ui', 'glProgramUniform4ui',
  'glProgramUniform1f', 'glProgramUniform2f', 'glProgramUniform3f',
  'glProgramUniform4f', 'glProgramUniform1iv', 'glProgramUniform2iv',
  'glProgramUniform3iv', 'glProgramUniform4iv', 'glProgramUniform1uiv',
  'glProgramUniform2uiv', 'glProgramUniform3uiv', 'glProgramUniform4uiv',
  'glProgramUniform1fv', 'glProgramUniform2fv', 'glProgramUniform3fv',
  'glProgramUniform4fv', 'glProgramUniformMatrix2fv',
  'glProgramUniformMatrix3fv', 'glProgramUniformMatrix4fv',
  'glProgramUniformMatrix2x3fv', 'glProgramUniformMatrix3x2fv',
  'glProgramUniformMatrix2x4fv', 'glProgramUniformMatrix4x2fv',
  'glProgramUniformMatrix3x4fv', 'glProgramUniformMatrix4x3fv',
  'glValidateProgramPipeline', 'glGetProgramPipelineInfoLog',
  'glBindImageTexture', 'glGetBooleani_v', 'glMemoryBarrier',
  'glMemoryBarrierByRegion', 'glTexStorage2DMultisample',
  'glGetMultisamplefv', 'glSampleMaski', 'glGetTexLevelParameteriv',
  'glGetTexLevelParameterfv', 'glBindVertexBuffer', 'glVertexAttribFormat',
  'glVertexAttribIFormat', 'glVertexAttribBinding', 'glVertexBindingDivisor',
  'glBlendBarrier', 'glCopyImageSubData', 'glDebugMessageControl',
  'glDebugMessageInsert', 'glDebugMessageCallback', 'glGetDebugMessageLog',
  'glPushDebugGroup', 'glPopDebugGroup', 'glObjectLabel', 'glGetObjectLabel',
  'glObjectPtrLabel', 'glGetObjectPtrLabel', 'glGetPointerv', 'glEnablei',
  'glDisablei', 'glBlendEquationi', 'glBlendEquationSeparatei',
  'glBlendFunci', 'glBlendFuncSeparatei', 'glColorMaski', 'glIsEnabledi',
  'glDrawElementsBaseVertex', 'glDrawRangeElementsBaseVertex',
  'glDrawElementsInstancedBaseVertex', 'glFramebufferTexture',
  'glPrimitiveBoundingBox', 'glGetGraphicsResetStatus', 'glReadnPixels',
  'glGetnUniformfv', 'glGetnUniformiv', 'glGetnUniformuiv',
  'glMinSampleShading', 'glPatchParameteri', 'glTexParameterIiv',
  'glTexParameterIuiv', 'glGetTexParameterIiv', 'glGetTexParameterIuiv',
  'glSamplerParameterIiv', 'glSamplerParameterIuiv',
  'glGetSamplerParameterIiv', 'glGetSamplerParameterIuiv', 'glTexBuffer',
  'glTexBufferRange', 'glTexStorage3DMultisample'. It can be made from
  Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLExtraFunctions::~QOpenGLExtraFunctions()': the destructor:
    Python removes its C++ QOpenGLExtraFunctions by it, and has no other use
    for it.

  What has no ritual
  ------------------

  3 of the 223 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QOpenGLExtraFunctions is created by 'QOpenGLExtraFunctions(...)'
    at once where it is handed a cute object, a list, a map or memory, which
    Qt reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - A function giving a QOpenGLExtraFunctions back gives a copy the ritual
    made for Python, in a new cute QOpenGLExtraFunctions.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLExtraFunctions'

  #  What C++ makes a QOpenGLExtraFunctions of, unasked, where a
  #  QOpenGLExtraFunctions is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QOpenGLExtraFunctions is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QOpenGLContext',)

  #  Qt's '~QOpenGLExtraFunctions()'. Naming it makes this a value class:
  #  Python owns every C++ QOpenGLExtraFunctions behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QOpenGLExtraFunctionsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpenGLExtraFunctions:
    """
    Gives a new QOpenGLExtraFunctions made by Qt's copy constructor: a C++
    QOpenGLExtraFunctions of its own, which Python owns, holding what this
    one holds.
    """
    return QOpenGLExtraFunctions(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLExtraFunctions:
    """As '__copy__': C++ copies a QOpenGLExtraFunctions whole."""
    return QOpenGLExtraFunctions(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLExtraFunctions::QOpenGLExtraFunctions()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#QOpenGLExtraFunctions
    """
    #  QOpenGLExtraFunctions::QOpenGLExtraFunctions()
    self._noteCreation(QOpenGLExtraFunctions, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QOpenGLExtraFunctionsC1Ev',
    ))

  @overload(QOpenGLContext)
  @overload(NoneType)
  def __init__(self, context: Optional[QOpenGLContext]) -> None:
    """
    Calls Qt's 'QOpenGLExtraFunctions::QOpenGLExtraFunctions(QOpenGLContext
    *context)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#QOpenGLExtraFunctions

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
    #  QOpenGLExtraFunctions::QOpenGLExtraFunctions(QOpenGLContext *context)
    self._noteCreation(QOpenGLExtraFunctions, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QOpenGLExtraFunctionsC1EP14QOpenGLContext',
        self._madeOnAddress(context),
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QOpenGLExtraFunctions) -> None:
    """
    Calls Qt's 'QOpenGLExtraFunctions::QOpenGLExtraFunctions(const
    QOpenGLExtraFunctions &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#QOpenGLExtraFunctions

    Parameters
    ----------

    other : QOpenGLExtraFunctions
      Passed on as a value: Qt reads the C++ QOpenGLExtraFunctions, which
      stays Python's own.
    """
    #  QOpenGLExtraFunctions::QOpenGLExtraFunctions(const
    #      QOpenGLExtraFunctions &other)
    self._noteCreation(QOpenGLExtraFunctions, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QOpenGLExtraFunctionsC1ERKS_',
        self._valueOf(other),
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

  @overload(int)
  def glReadBuffer(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glReadBuffer(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glReadBuffer

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glReadBuffer(GLenum mode)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions12glReadBufferEj', mode,
    )

  @overload(int, int, int, int, int, object)
  def glDrawRangeElements(
      self,
      mode: int,
      start: int,
      end: int,
      count: int,
      type: int,
      indices: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glDrawRangeElements(GLenum mode,
    GLuint start, GLuint end, GLsizei count, GLenum type, const void
    *indices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glDrawRangeElements

    Parameters
    ----------

    mode : int
      Passed on as it is.

    start : int
      Passed on as it is.

    end : int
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
    #  void QOpenGLExtraFunctions::glDrawRangeElements(GLenum mode, GLuint
    #      start, GLuint end, GLsizei count, GLenum type, const void
    #      *indices)
    indices = self._memoryOf(indices, None, False)
    if self._glUnbound(indices, 'glDrawRangeElements', 0x8895):
      self._memoryHolds(
          indices, count, self._glIndexBytes(type), 'glDrawRangeElements')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glDrawRangeElementsEjjjijPKv',
        mode, start, end, count, type, indices[0],
    )

  @overload(int, int, int, int, int, int, int, int, int, object)
  def glTexImage3D(
      self,
      target: int,
      level: int,
      internalformat: int,
      width: int,
      height: int,
      depth: int,
      border: int,
      format: int,
      type: int,
      pixels: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glTexImage3D(GLenum target, GLint
    level, GLint internalformat, GLsizei width, GLsizei height, GLsizei
    depth, GLint border, GLenum format, GLenum type, const void *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glTexImage3D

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

    depth : int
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
      'width' by 'height' by 'depth' in 'format' and 'type', its rows as GL's
      unpack state lays them out (GL is asked): GL reads so many there
      without a look, and a smaller one is refused. Qt is handed where it
      begins. An int is taken as an address and passed on as it is, as in
      C++. None is taken: GL reads nothing then. Where a pixel unpack buffer
      is bound, GL takes an offset into it instead: an int, or None for 0,
      and memory is refused.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLExtraFunctions::glTexImage3D(GLenum target, GLint level,
    #      GLint internalformat, GLsizei width, GLsizei height, GLsizei
    #      depth, GLint border, GLenum format, GLenum type, const void
    #      *pixels)
    pixels = self._memoryOf(pixels, None, False)
    self._glPixelsFit(
        pixels, 'glTexImage3D', False, width, height, depth, format, type,
        images=True, empty=True)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions12glTexImage3DEjiiiiiijjPKv',
        target, level, internalformat, width, height, depth, border, format,
        type, pixels[0],
    )

  @overload(int, int, int, int, int, int, int, int, int, int, object)
  def glTexSubImage3D(
      self,
      target: int,
      level: int,
      xoffset: int,
      yoffset: int,
      zoffset: int,
      width: int,
      height: int,
      depth: int,
      format: int,
      type: int,
      pixels: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glTexSubImage3D(GLenum target,
    GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei width,
    GLsizei height, GLsizei depth, GLenum format, GLenum type, const void
    *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glTexSubImage3D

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

    zoffset : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    pixels : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least the picture of
      'width' by 'height' by 'depth' in 'format' and 'type', its rows as GL's
      unpack state lays them out (GL is asked): GL reads so many there
      without a look, and a smaller one is refused. Qt is handed where it
      begins. An int is taken as an address and passed on as it is, as in
      C++. None is refused where GL reads anything. Where a pixel unpack
      buffer is bound, GL takes an offset into it instead: an int, or None
      for 0, and memory is refused.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLExtraFunctions::glTexSubImage3D(GLenum target, GLint
    #      level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei width,
    #      GLsizei height, GLsizei depth, GLenum format, GLenum type, const
    #      void *pixels)
    pixels = self._memoryOf(pixels, None, False)
    self._glPixelsFit(
        pixels, 'glTexSubImage3D', False, width, height, depth, format,
        type, images=True)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions15glTexSubImage3DEjiiiiiiijjPKv',
        target, level, xoffset, yoffset, zoffset, width, height, depth,
        format, type, pixels[0],
    )

  @overload(int, int, int, int, int, int, int, int, int)
  def glCopyTexSubImage3D(
      self,
      target: int,
      level: int,
      xoffset: int,
      yoffset: int,
      zoffset: int,
      x: int,
      y: int,
      width: int,
      height: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glCopyTexSubImage3D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLint
    x, GLint y, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glCopyTexSubImage3D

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

    zoffset : int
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
    #  void QOpenGLExtraFunctions::glCopyTexSubImage3D(GLenum target, GLint
    #      level, GLint xoffset, GLint yoffset, GLint zoffset, GLint x, GLint
    #      y, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glCopyTexSubImage3DEjiiiiiiii',
        target, level, xoffset, yoffset, zoffset, x, y, width, height,
    )

  @overload(int, int, int, int, int, int, int, int, object)
  def glCompressedTexImage3D(
      self,
      target: int,
      level: int,
      internalformat: int,
      width: int,
      height: int,
      depth: int,
      border: int,
      imageSize: int,
      data: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glCompressedTexImage3D(GLenum
    target, GLint level, GLenum internalformat, GLsizei width, GLsizei
    height, GLsizei depth, GLint border, GLsizei imageSize, const void
    *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glCompressedTexImage3D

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

    depth : int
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
    #  void QOpenGLExtraFunctions::glCompressedTexImage3D(GLenum target,
    #      GLint level, GLenum internalformat, GLsizei width, GLsizei height,
    #      GLsizei depth, GLint border, GLsizei imageSize, const void *data)
    data = self._memoryOf(data, None, False)
    if self._glUnbound(data, 'glCompressedTexImage3D', 0x88EF):
      self._memoryHolds(data, imageSize, 1, 'glCompressedTexImage3D', True)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions22glCompressedTexImage3DEjijiiiiiP'
        'Kv',
        target, level, internalformat, width, height, depth, border,
        imageSize, data[0],
    )

  @overload(int, int, int, int, int, int, int, int, int, int, object)
  def glCompressedTexSubImage3D(
      self,
      target: int,
      level: int,
      xoffset: int,
      yoffset: int,
      zoffset: int,
      width: int,
      height: int,
      depth: int,
      format: int,
      imageSize: int,
      data: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glCompressedTexSubImage3D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei
    width, GLsizei height, GLsizei depth, GLenum format, GLsizei imageSize,
    const void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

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

    zoffset : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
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
    #  void QOpenGLExtraFunctions::glCompressedTexSubImage3D(GLenum target,
    #      GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei
    #      width, GLsizei height, GLsizei depth, GLenum format, GLsizei
    #      imageSize, const void *data)
    data = self._memoryOf(data, None, False)
    if self._glUnbound(data, 'glCompressedTexSubImage3D', 0x88EF):
      self._memoryHolds(data, imageSize, 1, 'glCompressedTexSubImage3D')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions25glCompressedTexSubImage3DEjiiiii'
        'iijiPKv',
        target, level, xoffset, yoffset, zoffset, width, height, depth,
        format, imageSize, data[0],
    )

  @overload(int, object)
  def glGenQueries(self, n: int, ids: object) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGenQueries(GLsizei n, GLuint
    *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGenQueries

    Parameters
    ----------

    n : int
      Passed on as it is.

    ids : object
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
    #  void QOpenGLExtraFunctions::glGenQueries(GLsizei n, GLuint *ids)
    ids = self._memoryOf(ids, ctypes.c_uint, True)
    self._memoryHolds(ids, n, 4, 'glGenQueries')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions12glGenQueriesEiPj', n, ids[0],
    )

  @overload(int, object)
  def glDeleteQueries(self, n: int, ids: object) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glDeleteQueries(GLsizei n, const
    GLuint *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glDeleteQueries

    Parameters
    ----------

    n : int
      Passed on as it is.

    ids : object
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
    #  void QOpenGLExtraFunctions::glDeleteQueries(GLsizei n, const GLuint
    #      *ids)
    ids = self._memoryOf(ids, ctypes.c_uint, False)
    self._memoryHolds(ids, n, 4, 'glDeleteQueries')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions15glDeleteQueriesEiPKj', n, ids[0],
    )

  @overload(int)
  def glIsQuery(self, id: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLExtraFunctions::glIsQuery(GLuint id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glIsQuery

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLExtraFunctions::glIsQuery(GLuint id)
    return self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions9glIsQueryEj', id,
    )

  @overload(int, int)
  def glBeginQuery(self, target: int, id: int) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glBeginQuery(GLenum target,
    GLuint id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glBeginQuery

    Parameters
    ----------

    target : int
      Passed on as it is.

    id : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glBeginQuery(GLenum target, GLuint id)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions12glBeginQueryEjj', target, id,
    )

  @overload(int)
  def glEndQuery(self, target: int) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glEndQuery(GLenum target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glEndQuery

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glEndQuery(GLenum target)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions10glEndQueryEj', target,
    )

  @overload(int, int, object)
  def glGetQueryiv(self, target: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetQueryiv(GLenum target,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetQueryiv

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
    #  void QOpenGLExtraFunctions::glGetQueryiv(GLenum target, GLenum pname,
    #      GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('query', pname), 4, 'glGetQueryiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions12glGetQueryivEjjPi',
        target, pname, params[0],
    )

  @overload(int, int, object)
  def glGetQueryObjectuiv(self, id: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetQueryObjectuiv(GLuint id,
    GLenum pname, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetQueryObjectuiv

    Parameters
    ----------

    id : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least one
      unsigned int: GL writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is refused where
      GL writes anything. Where a query buffer is bound, GL takes an offset
      into it instead: an int, or None for 0, and memory is refused.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLExtraFunctions::glGetQueryObjectuiv(GLuint id, GLenum
    #      pname, GLuint *params)
    params = self._memoryOf(params, ctypes.c_uint, True)
    if self._glUnbound(params, 'glGetQueryObjectuiv', 0x9193):
      self._memoryHolds(params, 1, 4, 'glGetQueryObjectuiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glGetQueryObjectuivEjjPj',
        id, pname, params[0],
    )

  @overload(int)
  def glUnmapBuffer(self, target: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLExtraFunctions::glUnmapBuffer(GLenum
    target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glUnmapBuffer

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLExtraFunctions::glUnmapBuffer(GLenum target)
    return self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions13glUnmapBufferEj', target,
    )

  @overload(int, int, object)
  def glGetBufferPointerv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetBufferPointerv(GLenum
    target, GLenum pname, void **params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetBufferPointerv

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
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
    #  void QOpenGLExtraFunctions::glGetBufferPointerv(GLenum target, GLenum
    #      pname, void **params)
    params = self._memoryOf(params, ctypes.c_void_p, True)
    self._memoryHolds(
        params, 1, ctypes.sizeof(ctypes.c_void_p), 'glGetBufferPointerv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glGetBufferPointervEjjPPv',
        target, pname, params[0],
    )

  @overload(int, object)
  def glDrawBuffers(self, n: int, bufs: object) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glDrawBuffers(GLsizei n, const
    GLenum *bufs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glDrawBuffers

    Parameters
    ----------

    n : int
      Passed on as it is.

    bufs : object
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
    #  void QOpenGLExtraFunctions::glDrawBuffers(GLsizei n, const GLenum
    #      *bufs)
    bufs = self._memoryOf(bufs, ctypes.c_uint, False)
    self._memoryHolds(bufs, n, 4, 'glDrawBuffers')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions13glDrawBuffersEiPKj', n, bufs[0],
    )

  @overload(int, int, int, object)
  def glUniformMatrix2x3fv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glUniformMatrix2x3fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glUniformMatrix2x3fv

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
      bytearray, a memoryview or an array.array, of at least 6 floats for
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
    #  void QOpenGLExtraFunctions::glUniformMatrix2x3fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 6, 4, 'glUniformMatrix2x3fv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glUniformMatrix2x3fvEiihPKf',
        location, count, transpose, value[0],
    )

  @overload(int, int, int, object)
  def glUniformMatrix3x2fv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glUniformMatrix3x2fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glUniformMatrix3x2fv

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
      bytearray, a memoryview or an array.array, of at least 6 floats for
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
    #  void QOpenGLExtraFunctions::glUniformMatrix3x2fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 6, 4, 'glUniformMatrix3x2fv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glUniformMatrix3x2fvEiihPKf',
        location, count, transpose, value[0],
    )

  @overload(int, int, int, object)
  def glUniformMatrix2x4fv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glUniformMatrix2x4fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glUniformMatrix2x4fv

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
      bytearray, a memoryview or an array.array, of at least 8 floats for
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
    #  void QOpenGLExtraFunctions::glUniformMatrix2x4fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 8, 4, 'glUniformMatrix2x4fv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glUniformMatrix2x4fvEiihPKf',
        location, count, transpose, value[0],
    )

  @overload(int, int, int, object)
  def glUniformMatrix4x2fv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glUniformMatrix4x2fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glUniformMatrix4x2fv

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
      bytearray, a memoryview or an array.array, of at least 8 floats for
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
    #  void QOpenGLExtraFunctions::glUniformMatrix4x2fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 8, 4, 'glUniformMatrix4x2fv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glUniformMatrix4x2fvEiihPKf',
        location, count, transpose, value[0],
    )

  @overload(int, int, int, object)
  def glUniformMatrix3x4fv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glUniformMatrix3x4fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glUniformMatrix3x4fv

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
      bytearray, a memoryview or an array.array, of at least 12 floats for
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
    #  void QOpenGLExtraFunctions::glUniformMatrix3x4fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 12, 4, 'glUniformMatrix3x4fv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glUniformMatrix3x4fvEiihPKf',
        location, count, transpose, value[0],
    )

  @overload(int, int, int, object)
  def glUniformMatrix4x3fv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glUniformMatrix4x3fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glUniformMatrix4x3fv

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
      bytearray, a memoryview or an array.array, of at least 12 floats for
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
    #  void QOpenGLExtraFunctions::glUniformMatrix4x3fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 12, 4, 'glUniformMatrix4x3fv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glUniformMatrix4x3fvEiihPKf',
        location, count, transpose, value[0],
    )

  @overload(int, int, int, int, int, int, int, int, int, int)
  def glBlitFramebuffer(
      self,
      srcX0: int,
      srcY0: int,
      srcX1: int,
      srcY1: int,
      dstX0: int,
      dstY0: int,
      dstX1: int,
      dstY1: int,
      mask: int,
      filter: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glBlitFramebuffer(GLint srcX0,
    GLint srcY0, GLint srcX1, GLint srcY1, GLint dstX0, GLint dstY0, GLint
    dstX1, GLint dstY1, GLbitfield mask, GLenum filter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glBlitFramebuffer

    Parameters
    ----------

    srcX0 : int
      Passed on as it is.

    srcY0 : int
      Passed on as it is.

    srcX1 : int
      Passed on as it is.

    srcY1 : int
      Passed on as it is.

    dstX0 : int
      Passed on as it is.

    dstY0 : int
      Passed on as it is.

    dstX1 : int
      Passed on as it is.

    dstY1 : int
      Passed on as it is.

    mask : int
      Passed on as it is.

    filter : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glBlitFramebuffer(GLint srcX0, GLint
    #      srcY0, GLint srcX1, GLint srcY1, GLint dstX0, GLint dstY0, GLint
    #      dstX1, GLint dstY1, GLbitfield mask, GLenum filter)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions17glBlitFramebufferEiiiiiiiijj',
        srcX0, srcY0, srcX1, srcY1, dstX0, dstY0, dstX1, dstY1, mask, filter,
    )

  @overload(int, int, int, int, int)
  def glRenderbufferStorageMultisample(
      self,
      target: int,
      samples: int,
      internalformat: int,
      width: int,
      height: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLExtraFunctions::glRenderbufferStorageMultisample(GLenum target,
    GLsizei samples, GLenum internalformat, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    samples : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glRenderbufferStorageMultisample(GLenum
    #      target, GLsizei samples, GLenum internalformat, GLsizei width,
    #      GLsizei height)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions32glRenderbufferStorageMultisample'
        'Ejijii',
        target, samples, internalformat, width, height,
    )

  @overload(int, int, int, int, int)
  def glFramebufferTextureLayer(
      self,
      target: int,
      attachment: int,
      texture: int,
      level: int,
      layer: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glFramebufferTextureLayer(GLenum
    target, GLenum attachment, GLuint texture, GLint level, GLint layer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    attachment : int
      Passed on as it is.

    texture : int
      Passed on as it is.

    level : int
      Passed on as it is.

    layer : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glFramebufferTextureLayer(GLenum target,
    #      GLenum attachment, GLuint texture, GLint level, GLint layer)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions25glFramebufferTextureLayerEjjjii',
        target, attachment, texture, level, layer,
    )

  @overload(int, int, int, int)
  def glMapBufferRange(
      self,
      target: int,
      offset: int,
      length: int,
      access: int,
  ) -> Optional[int]:
    """
    Calls Qt's 'void *QOpenGLExtraFunctions::glMapBufferRange(GLenum target,
    GLintptr offset, GLsizeiptr length, GLbitfield access)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glMapBufferRange

    Parameters
    ----------

    target : int
      Passed on as it is.

    offset : int
      Passed on as it is.

    length : int
      Passed on as it is.

    access : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QOpenGLExtraFunctions::glMapBufferRange(GLenum target, GLintptr
    #      offset, GLsizeiptr length, GLbitfield access)
    return self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions16glMapBufferRangeEjllj',
        target, offset, length, access,
    )

  @overload(int, int, int)
  def glFlushMappedBufferRange(
      self,
      target: int,
      offset: int,
      length: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glFlushMappedBufferRange(GLenum
    target, GLintptr offset, GLsizeiptr length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    offset : int
      Passed on as it is.

    length : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glFlushMappedBufferRange(GLenum target,
    #      GLintptr offset, GLsizeiptr length)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions24glFlushMappedBufferRangeEjll',
        target, offset, length,
    )

  @overload(int)
  def glBindVertexArray(self, array: int) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glBindVertexArray(GLuint array)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glBindVertexArray

    Parameters
    ----------

    array : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glBindVertexArray(GLuint array)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions17glBindVertexArrayEj', array,
    )

  @overload(int, object)
  def glDeleteVertexArrays(self, n: int, arrays: object) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glDeleteVertexArrays(GLsizei n,
    const GLuint *arrays)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glDeleteVertexArrays

    Parameters
    ----------

    n : int
      Passed on as it is.

    arrays : object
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
    #  void QOpenGLExtraFunctions::glDeleteVertexArrays(GLsizei n, const
    #      GLuint *arrays)
    arrays = self._memoryOf(arrays, ctypes.c_uint, False)
    self._memoryHolds(arrays, n, 4, 'glDeleteVertexArrays')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glDeleteVertexArraysEiPKj',
        n, arrays[0],
    )

  @overload(int, object)
  def glGenVertexArrays(self, n: int, arrays: object) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGenVertexArrays(GLsizei n,
    GLuint *arrays)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGenVertexArrays

    Parameters
    ----------

    n : int
      Passed on as it is.

    arrays : object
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
    #  void QOpenGLExtraFunctions::glGenVertexArrays(GLsizei n, GLuint
    #      *arrays)
    arrays = self._memoryOf(arrays, ctypes.c_uint, True)
    self._memoryHolds(arrays, n, 4, 'glGenVertexArrays')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions17glGenVertexArraysEiPj',
        n, arrays[0],
    )

  @overload(int)
  def glIsVertexArray(self, array: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLExtraFunctions::glIsVertexArray(GLuint
    array)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glIsVertexArray

    Parameters
    ----------

    array : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLExtraFunctions::glIsVertexArray(GLuint array)
    return self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions15glIsVertexArrayEj', array,
    )

  @overload(int, int, object)
  def glGetIntegeri_v(self, target: int, index: int, data: object) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetIntegeri_v(GLenum target,
    GLuint index, GLint *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetIntegeri_v

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      ints as GL takes for the value of 'target' (measured for each value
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
    #  void QOpenGLExtraFunctions::glGetIntegeri_v(GLenum target, GLuint
    #      index, GLint *data)
    data = self._memoryOf(data, ctypes.c_int, True)
    self._memoryHolds(
        data, self._glCount('geti', target), 4, 'glGetIntegeri_v')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions15glGetIntegeri_vEjjPi',
        target, index, data[0],
    )

  @overload(int)
  def glBeginTransformFeedback(self, primitiveMode: int) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glBeginTransformFeedback(GLenum
    primitiveMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    primitiveMode : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glBeginTransformFeedback(GLenum
    #      primitiveMode)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions24glBeginTransformFeedbackEj',
        primitiveMode,
    )

  def glEndTransformFeedback(self) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glEndTransformFeedback()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glEndTransformFeedback
    """
    #  void QOpenGLExtraFunctions::glEndTransformFeedback()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions22glEndTransformFeedbackEv',
    )

  @overload(int, int, int, int, int)
  def glBindBufferRange(
      self,
      target: int,
      index: int,
      buffer: int,
      offset: int,
      size: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glBindBufferRange(GLenum target,
    GLuint index, GLuint buffer, GLintptr offset, GLsizeiptr size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glBindBufferRange

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.

    buffer : int
      Passed on as it is.

    offset : int
      Passed on as it is.

    size : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glBindBufferRange(GLenum target, GLuint
    #      index, GLuint buffer, GLintptr offset, GLsizeiptr size)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions17glBindBufferRangeEjjjll',
        target, index, buffer, offset, size,
    )

  @overload(int, int, int)
  def glBindBufferBase(self, target: int, index: int, buffer: int) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glBindBufferBase(GLenum target,
    GLuint index, GLuint buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glBindBufferBase

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.

    buffer : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glBindBufferBase(GLenum target, GLuint
    #      index, GLuint buffer)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions16glBindBufferBaseEjjj',
        target, index, buffer,
    )

  @overload(int, int, object, int)
  def glTransformFeedbackVaryings(
      self,
      program: int,
      count: int,
      varyings: object,
      bufferMode: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLExtraFunctions::glTransformFeedbackVaryings(GLuint program,
    GLsizei count, const GLchar *const *varyings, GLenum bufferMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    count : int
      Passed on as it is.

    varyings : object
      Texts Qt reads: a list of at least 'count' texts, each a str or bytes,
      made into texts of C for the call; or memory with the buffer protocol
      of at least 'count' addresses of texts of C. GL reads so many there
      without a look, and fewer are refused. An int is taken as an address
      and passed on as it is, as in C++. None is refused where GL reads
      anything.

    bufferMode : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLExtraFunctions::glTransformFeedbackVaryings(GLuint
    #      program, GLsizei count, const GLchar *const *varyings, GLenum
    #      bufferMode)
    varyings = self._memoryOf(varyings, ctypes.c_char_p, False)
    self._glTextsFit(varyings, count, None, 'glTransformFeedbackVaryings')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions27glTransformFeedbackVaryingsEjiPK'
        'PKcj',
        program, count, varyings[0], bufferMode,
    )

  @overload(int, int, int, object)
  def glGetTransformFeedbackVarying(
      self,
      program: int,
      index: int,
      bufSize: int,
      name: object,
  ) -> Tuple[int, int, int]:
    """
    Calls Qt's 'void
    QOpenGLExtraFunctions::glGetTransformFeedbackVarying(GLuint program,
    GLuint index, GLsizei bufSize, GLsizei *length, GLsizei *size, GLenum
    *type, GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    index : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    name : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'bufSize' bytes: GL writes up to so many there without a look, and a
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
    #  void QOpenGLExtraFunctions::glGetTransformFeedbackVarying(GLuint
    #      program, GLuint index, GLsizei bufSize, GLsizei *length, GLsizei
    #      *size, GLenum *type, GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, True)
    self._memoryHolds(name, bufSize, 1, 'glGetTransformFeedbackVarying')
    length = ctypes.c_int()
    size = ctypes.c_int()
    type = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions29glGetTransformFeedbackVaryingEjj'
        'iPiS0_PjPc',
        program, index, bufSize, ctypes.addressof(length),
        ctypes.addressof(size), ctypes.addressof(type), name[0],
    )
    return length.value, size.value, type.value

  @overload(int, int, int, int, object)
  def glVertexAttribIPointer(
      self,
      index: int,
      size: int,
      type: int,
      stride: int,
      pointer: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glVertexAttribIPointer(GLuint
    index, GLint size, GLenum type, GLsizei stride, const void *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glVertexAttribIPointer

    Parameters
    ----------

    index : int
      Passed on as it is.

    size : int
      Passed on as it is.

    type : int
      Passed on as it is.

    stride : int
      Passed on as it is.

    pointer : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address. Memory of Python is
      kept for OpenGL, which reads there as it draws, until it is told
      another place: the program needs to keep nothing.
    """
    from . import QOpenGLContext
    #  void QOpenGLExtraFunctions::glVertexAttribIPointer(GLuint index, GLint
    #      size, GLenum type, GLsizei stride, const void *pointer)
    pointer = self._memoryOf(pointer, None, False)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions22glVertexAttribIPointerEjijiPKv',
        index, size, type, stride, pointer[0],
    )
    QOpenGLContext._keepArray(index, pointer[1])

  @overload(int, int, object)
  def glGetVertexAttribIiv(
      self,
      index: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetVertexAttribIiv(GLuint
    index, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetVertexAttribIiv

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
    #  void QOpenGLExtraFunctions::glGetVertexAttribIiv(GLuint index, GLenum
    #      pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('vertexattrib', pname), 4,
        'glGetVertexAttribIiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glGetVertexAttribIivEjjPi',
        index, pname, params[0],
    )

  @overload(int, int, object)
  def glGetVertexAttribIuiv(
      self,
      index: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetVertexAttribIuiv(GLuint
    index, GLenum pname, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetVertexAttribIuiv

    Parameters
    ----------

    index : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      unsigned ints as GL takes for the value of 'pname' (measured for each
      value GL's headers name; 4 for one they do not): GL writes up to so
      many there without a look, and a smaller one is refused. Qt is handed
      where it begins. An int is taken as an address and passed on as it is,
      as in C++. None is refused where GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLExtraFunctions::glGetVertexAttribIuiv(GLuint index, GLenum
    #      pname, GLuint *params)
    params = self._memoryOf(params, ctypes.c_uint, True)
    self._memoryHolds(
        params, self._glCount('vertexattrib', pname), 4,
        'glGetVertexAttribIuiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions21glGetVertexAttribIuivEjjPj',
        index, pname, params[0],
    )

  @overload(int, int, int, int, int)
  def glVertexAttribI4i(
      self,
      index: int,
      x: int,
      y: int,
      z: int,
      w: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glVertexAttribI4i(GLuint index,
    GLint x, GLint y, GLint z, GLint w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glVertexAttribI4i

    Parameters
    ----------

    index : int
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
    #  void QOpenGLExtraFunctions::glVertexAttribI4i(GLuint index, GLint x,
    #      GLint y, GLint z, GLint w)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions17glVertexAttribI4iEjiiii',
        index, x, y, z, w,
    )

  @overload(int, int, int, int, int)
  def glVertexAttribI4ui(
      self,
      index: int,
      x: int,
      y: int,
      z: int,
      w: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glVertexAttribI4ui(GLuint index,
    GLuint x, GLuint y, GLuint z, GLuint w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glVertexAttribI4ui

    Parameters
    ----------

    index : int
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
    #  void QOpenGLExtraFunctions::glVertexAttribI4ui(GLuint index, GLuint x,
    #      GLuint y, GLuint z, GLuint w)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions18glVertexAttribI4uiEjjjjj',
        index, x, y, z, w,
    )

  @overload(int, object)
  def glVertexAttribI4iv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glVertexAttribI4iv(GLuint index,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glVertexAttribI4iv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 4 ints: GL reads
      so many there without a look, and a smaller one is refused. Qt is
      handed where it begins. A list or tuple of numbers is made into numbers
      as C has them for the call. An int is taken as an address and passed on
      as it is, as in C++. None is refused where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLExtraFunctions::glVertexAttribI4iv(GLuint index, const
    #      GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self._memoryHolds(v, 4, 4, 'glVertexAttribI4iv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions18glVertexAttribI4ivEjPKi',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribI4uiv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glVertexAttribI4uiv(GLuint index,
    const GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glVertexAttribI4uiv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 4 unsigned ints:
      GL reads so many there without a look, and a smaller one is refused. Qt
      is handed where it begins. A list or tuple of numbers is made into
      numbers as C has them for the call. An int is taken as an address and
      passed on as it is, as in C++. None is refused where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLExtraFunctions::glVertexAttribI4uiv(GLuint index, const
    #      GLuint *v)
    v = self._memoryOf(v, ctypes.c_uint, False)
    self._memoryHolds(v, 4, 4, 'glVertexAttribI4uiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glVertexAttribI4uivEjPKj',
        index, v[0],
    )

  @overload(int, int, object)
  def glGetUniformuiv(
      self,
      program: int,
      location: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetUniformuiv(GLuint program,
    GLint location, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetUniformuiv

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      unsigned ints as the uniform at 'location' has, by its type, asked of
      GL (16 for a matrix of 4 by 4): GL writes up to so many there without a
      look, and a smaller one is refused. Qt is handed where it begins. An
      int is taken as an address and passed on as it is, as in C++. None is
      refused where GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLExtraFunctions::glGetUniformuiv(GLuint program, GLint
    #      location, GLuint *params)
    params = self._memoryOf(params, ctypes.c_uint, True)
    self._memoryHolds(
        params, self._glUniformCount(program, location), 4,
        'glGetUniformuiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions15glGetUniformuivEjiPj',
        program, location, params[0],
    )

  @overload(int, object)
  def glGetFragDataLocation(self, program: int, name: object) -> int:
    """
    Calls Qt's 'GLint QOpenGLExtraFunctions::glGetFragDataLocation(GLuint
    program, const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetFragDataLocation

    Parameters
    ----------

    program : int
      Passed on as it is.

    name : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least a text ending in
      a zero byte (a str is taken, as its bytes in UTF-8 and a zero): GL
      reads so many there without a look, and a smaller one is refused. Qt is
      handed where it begins. A str is taken, as its bytes in UTF-8 with a
      zero byte after them. An int is taken as an address and passed on as it
      is, as in C++. None is refused where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  GLint QOpenGLExtraFunctions::glGetFragDataLocation(GLuint program,
    #      const GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    self._glTextFits(name, None, 'glGetFragDataLocation')
    return self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions21glGetFragDataLocationEjPKc',
        program, name[0],
    )

  @overload(int, int)
  def glUniform1ui(self, location: int, v0: int) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glUniform1ui(GLint location,
    GLuint v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glUniform1ui

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glUniform1ui(GLint location, GLuint v0)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions12glUniform1uiEij', location, v0,
    )

  @overload(int, int, int)
  def glUniform2ui(self, location: int, v0: int, v1: int) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glUniform2ui(GLint location,
    GLuint v0, GLuint v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glUniform2ui

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.

    v1 : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glUniform2ui(GLint location, GLuint v0,
    #      GLuint v1)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions12glUniform2uiEijj',
        location, v0, v1,
    )

  @overload(int, int, int, int)
  def glUniform3ui(self, location: int, v0: int, v1: int, v2: int) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glUniform3ui(GLint location,
    GLuint v0, GLuint v1, GLuint v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glUniform3ui

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.

    v1 : int
      Passed on as it is.

    v2 : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glUniform3ui(GLint location, GLuint v0,
    #      GLuint v1, GLuint v2)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions12glUniform3uiEijjj',
        location, v0, v1, v2,
    )

  @overload(int, int, int, int, int)
  def glUniform4ui(
      self,
      location: int,
      v0: int,
      v1: int,
      v2: int,
      v3: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glUniform4ui(GLint location,
    GLuint v0, GLuint v1, GLuint v2, GLuint v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glUniform4ui

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.

    v1 : int
      Passed on as it is.

    v2 : int
      Passed on as it is.

    v3 : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glUniform4ui(GLint location, GLuint v0,
    #      GLuint v1, GLuint v2, GLuint v3)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions12glUniform4uiEijjjj',
        location, v0, v1, v2, v3,
    )

  @overload(int, int, object)
  def glUniform1uiv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glUniform1uiv(GLint location,
    GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glUniform1uiv

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 1 unsigned ints
      for each of 'count': GL reads so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. A list or tuple
      of numbers is made into numbers as C has them for the call. An int is
      taken as an address and passed on as it is, as in C++. None is refused
      where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLExtraFunctions::glUniform1uiv(GLint location, GLsizei
    #      count, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self._memoryHolds(value, count * 1, 4, 'glUniform1uiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions13glUniform1uivEiiPKj',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform2uiv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glUniform2uiv(GLint location,
    GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glUniform2uiv

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 2 unsigned ints
      for each of 'count': GL reads so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. A list or tuple
      of numbers is made into numbers as C has them for the call. An int is
      taken as an address and passed on as it is, as in C++. None is refused
      where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLExtraFunctions::glUniform2uiv(GLint location, GLsizei
    #      count, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self._memoryHolds(value, count * 2, 4, 'glUniform2uiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions13glUniform2uivEiiPKj',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform3uiv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glUniform3uiv(GLint location,
    GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glUniform3uiv

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 3 unsigned ints
      for each of 'count': GL reads so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. A list or tuple
      of numbers is made into numbers as C has them for the call. An int is
      taken as an address and passed on as it is, as in C++. None is refused
      where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLExtraFunctions::glUniform3uiv(GLint location, GLsizei
    #      count, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self._memoryHolds(value, count * 3, 4, 'glUniform3uiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions13glUniform3uivEiiPKj',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform4uiv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glUniform4uiv(GLint location,
    GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glUniform4uiv

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 4 unsigned ints
      for each of 'count': GL reads so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. A list or tuple
      of numbers is made into numbers as C has them for the call. An int is
      taken as an address and passed on as it is, as in C++. None is refused
      where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLExtraFunctions::glUniform4uiv(GLint location, GLsizei
    #      count, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self._memoryHolds(value, count * 4, 4, 'glUniform4uiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions13glUniform4uivEiiPKj',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glClearBufferiv(
      self,
      buffer: int,
      drawbuffer: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glClearBufferiv(GLenum buffer,
    GLint drawbuffer, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glClearBufferiv

    Parameters
    ----------

    buffer : int
      Passed on as it is.

    drawbuffer : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least as many ints as
      GL takes for the value of 'buffer' (measured for each value GL's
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
    #  void QOpenGLExtraFunctions::glClearBufferiv(GLenum buffer, GLint
    #      drawbuffer, const GLint *value)
    value = self._memoryOf(value, ctypes.c_int, False)
    self._memoryHolds(
        value, self._glCount('clearbuffer', buffer), 4, 'glClearBufferiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions15glClearBufferivEjiPKi',
        buffer, drawbuffer, value[0],
    )

  @overload(int, int, object)
  def glClearBufferuiv(
      self,
      buffer: int,
      drawbuffer: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glClearBufferuiv(GLenum buffer,
    GLint drawbuffer, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glClearBufferuiv

    Parameters
    ----------

    buffer : int
      Passed on as it is.

    drawbuffer : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least as many unsigned
      ints as GL takes for the value of 'buffer' (measured for each value
      GL's headers name; 4 for one they do not): GL reads so many there
      without a look, and a smaller one is refused. Qt is handed where it
      begins. A list or tuple of numbers is made into numbers as C has them
      for the call. An int is taken as an address and passed on as it is, as
      in C++. None is refused where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLExtraFunctions::glClearBufferuiv(GLenum buffer, GLint
    #      drawbuffer, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self._memoryHolds(
        value, self._glCount('clearbuffer', buffer), 4, 'glClearBufferuiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions16glClearBufferuivEjiPKj',
        buffer, drawbuffer, value[0],
    )

  @overload(int, int, object)
  def glClearBufferfv(
      self,
      buffer: int,
      drawbuffer: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glClearBufferfv(GLenum buffer,
    GLint drawbuffer, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glClearBufferfv

    Parameters
    ----------

    buffer : int
      Passed on as it is.

    drawbuffer : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least as many floats
      as GL takes for the value of 'buffer' (measured for each value GL's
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
    #  void QOpenGLExtraFunctions::glClearBufferfv(GLenum buffer, GLint
    #      drawbuffer, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(
        value, self._glCount('clearbuffer', buffer), 4, 'glClearBufferfv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions15glClearBufferfvEjiPKf',
        buffer, drawbuffer, value[0],
    )

  @overload(int, int, float, int)
  def glClearBufferfi(
      self,
      buffer: int,
      drawbuffer: int,
      depth: float,
      stencil: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glClearBufferfi(GLenum buffer,
    GLint drawbuffer, GLfloat depth, GLint stencil)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glClearBufferfi

    Parameters
    ----------

    buffer : int
      Passed on as it is.

    drawbuffer : int
      Passed on as it is.

    depth : float
      Passed on as it is.

    stencil : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glClearBufferfi(GLenum buffer, GLint
    #      drawbuffer, GLfloat depth, GLint stencil)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions15glClearBufferfiEjifi',
        buffer, drawbuffer, depth, stencil,
    )

  @overload(int, int)
  def glGetStringi(self, name: int, index: int) -> Optional[str]:
    """
    Calls Qt's 'const GLubyte *QOpenGLExtraFunctions::glGetStringi(GLenum
    name, GLuint index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetStringi

    Parameters
    ----------

    name : int
      Passed on as it is.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[str]
      The text of OpenGL, or None where it has none to give.
    """
    #  const GLubyte *QOpenGLExtraFunctions::glGetStringi(GLenum name, GLuint
    #      index)
    address = self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions12glGetStringiEjj', name, index,
    )
    return self._textAt(address)

  @overload(int, int, int, int, int)
  def glCopyBufferSubData(
      self,
      readTarget: int,
      writeTarget: int,
      readOffset: int,
      writeOffset: int,
      size: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glCopyBufferSubData(GLenum
    readTarget, GLenum writeTarget, GLintptr readOffset, GLintptr
    writeOffset, GLsizeiptr size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glCopyBufferSubData

    Parameters
    ----------

    readTarget : int
      Passed on as it is.

    writeTarget : int
      Passed on as it is.

    readOffset : int
      Passed on as it is.

    writeOffset : int
      Passed on as it is.

    size : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glCopyBufferSubData(GLenum readTarget,
    #      GLenum writeTarget, GLintptr readOffset, GLintptr writeOffset,
    #      GLsizeiptr size)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glCopyBufferSubDataEjjlll',
        readTarget, writeTarget, readOffset, writeOffset, size,
    )

  @overload(int, int, object, object)
  def glGetUniformIndices(
      self,
      program: int,
      uniformCount: int,
      uniformNames: object,
      uniformIndices: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetUniformIndices(GLuint
    program, GLsizei uniformCount, const GLchar *const *uniformNames, GLuint
    *uniformIndices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetUniformIndices

    Parameters
    ----------

    program : int
      Passed on as it is.

    uniformCount : int
      Passed on as it is.

    uniformNames : object
      Texts Qt reads: a list of at least 'uniformCount' texts, each a str or
      bytes, made into texts of C for the call; or memory with the buffer
      protocol of at least 'uniformCount' addresses of texts of C. GL reads
      so many there without a look, and fewer are refused. An int is taken as
      an address and passed on as it is, as in C++. None is refused where GL
      reads anything.

    uniformIndices : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'uniformCount' unsigned ints: GL writes up to so many there without a
      look, and a smaller one is refused. Qt is handed where it begins. An
      int is taken as an address and passed on as it is, as in C++. None is
      refused where GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads or writes there, or None is given
      where it reads or writes anything.
    """
    #  void QOpenGLExtraFunctions::glGetUniformIndices(GLuint program,
    #      GLsizei uniformCount, const GLchar *const *uniformNames, GLuint
    #      *uniformIndices)
    uniformNames = self._memoryOf(uniformNames, ctypes.c_char_p, False)
    uniformIndices = self._memoryOf(uniformIndices, ctypes.c_uint, True)
    self._memoryHolds(uniformIndices, uniformCount, 4, 'glGetUniformIndices')
    self._glTextsFit(uniformNames, uniformCount, None, 'glGetUniformIndices')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glGetUniformIndicesEjiPKPKcPj',
        program, uniformCount, uniformNames[0], uniformIndices[0],
    )

  @overload(int, int, object, int, object)
  def glGetActiveUniformsiv(
      self,
      program: int,
      uniformCount: int,
      uniformIndices: object,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetActiveUniformsiv(GLuint
    program, GLsizei uniformCount, const GLuint *uniformIndices, GLenum
    pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetActiveUniformsiv

    Parameters
    ----------

    program : int
      Passed on as it is.

    uniformCount : int
      Passed on as it is.

    uniformIndices : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'uniformCount'
      unsigned ints: GL reads so many there without a look, and a smaller one
      is refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is refused where GL
      reads anything.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'uniformCount' ints: GL writes up to so many there without a look, and
      a smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is refused where
      GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads or writes there, or None is given
      where it reads or writes anything.
    """
    #  void QOpenGLExtraFunctions::glGetActiveUniformsiv(GLuint program,
    #      GLsizei uniformCount, const GLuint *uniformIndices, GLenum pname,
    #      GLint *params)
    uniformIndices = self._memoryOf(uniformIndices, ctypes.c_uint, False)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        uniformIndices, uniformCount, 4, 'glGetActiveUniformsiv')
    self._memoryHolds(params, uniformCount, 4, 'glGetActiveUniformsiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions21glGetActiveUniformsivEjiPKjjPi',
        program, uniformCount, uniformIndices[0], pname, params[0],
    )

  @overload(int, object)
  def glGetUniformBlockIndex(
      self,
      program: int,
      uniformBlockName: object,
  ) -> int:
    """
    Calls Qt's 'GLuint QOpenGLExtraFunctions::glGetUniformBlockIndex(GLuint
    program, const GLchar *uniformBlockName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetUniformBlockIndex

    Parameters
    ----------

    program : int
      Passed on as it is.

    uniformBlockName : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least a text ending in
      a zero byte (a str is taken, as its bytes in UTF-8 and a zero): GL
      reads so many there without a look, and a smaller one is refused. Qt is
      handed where it begins. A str is taken, as its bytes in UTF-8 with a
      zero byte after them. An int is taken as an address and passed on as it
      is, as in C++. None is refused where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  GLuint QOpenGLExtraFunctions::glGetUniformBlockIndex(GLuint program,
    #      const GLchar *uniformBlockName)
    uniformBlockName = self._memoryOf(uniformBlockName, ctypes.c_char, False)
    self._glTextFits(uniformBlockName, None, 'glGetUniformBlockIndex')
    return self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions22glGetUniformBlockIndexEjPKc',
        program, uniformBlockName[0],
    )

  @overload(int, int, int, object)
  def glGetActiveUniformBlockiv(
      self,
      program: int,
      uniformBlockIndex: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetActiveUniformBlockiv(GLuint
    program, GLuint uniformBlockIndex, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    uniformBlockIndex : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least one
      int, or for the indices of its uniforms as many as GL says the block
      has: GL writes up to so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. An int is taken as an address
      and passed on as it is, as in C++. None is refused where GL writes
      anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLExtraFunctions::glGetActiveUniformBlockiv(GLuint program,
    #      GLuint uniformBlockIndex, GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glActiveCount('uniformblock', (program,
        uniformBlockIndex), pname), 4, 'glGetActiveUniformBlockiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions25glGetActiveUniformBlockivEjjjPi',
        program, uniformBlockIndex, pname, params[0],
    )

  @overload(int, int, int, object)
  def glGetActiveUniformBlockName(
      self,
      program: int,
      uniformBlockIndex: int,
      bufSize: int,
      uniformBlockName: object,
  ) -> int:
    """
    Calls Qt's 'void
    QOpenGLExtraFunctions::glGetActiveUniformBlockName(GLuint program, GLuint
    uniformBlockIndex, GLsizei bufSize, GLsizei *length, GLchar
    *uniformBlockName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    uniformBlockIndex : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    uniformBlockName : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'bufSize' bytes: GL writes up to so many there without a look, and a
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
    #  void QOpenGLExtraFunctions::glGetActiveUniformBlockName(GLuint
    #      program, GLuint uniformBlockIndex, GLsizei bufSize, GLsizei
    #      *length, GLchar *uniformBlockName)
    uniformBlockName = self._memoryOf(uniformBlockName, ctypes.c_char, True)
    self._memoryHolds(
        uniformBlockName, bufSize, 1, 'glGetActiveUniformBlockName')
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions27glGetActiveUniformBlockNameEjjiP'
        'iPc',
        program, uniformBlockIndex, bufSize, ctypes.addressof(length),
        uniformBlockName[0],
    )
    return length.value

  @overload(int, int, int)
  def glUniformBlockBinding(
      self,
      program: int,
      uniformBlockIndex: int,
      uniformBlockBinding: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glUniformBlockBinding(GLuint
    program, GLuint uniformBlockIndex, GLuint uniformBlockBinding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glUniformBlockBinding

    Parameters
    ----------

    program : int
      Passed on as it is.

    uniformBlockIndex : int
      Passed on as it is.

    uniformBlockBinding : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glUniformBlockBinding(GLuint program,
    #      GLuint uniformBlockIndex, GLuint uniformBlockBinding)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions21glUniformBlockBindingEjjj',
        program, uniformBlockIndex, uniformBlockBinding,
    )

  @overload(int, int, int, int)
  def glDrawArraysInstanced(
      self,
      mode: int,
      first: int,
      count: int,
      instancecount: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glDrawArraysInstanced(GLenum
    mode, GLint first, GLsizei count, GLsizei instancecount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glDrawArraysInstanced

    Parameters
    ----------

    mode : int
      Passed on as it is.

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.

    instancecount : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glDrawArraysInstanced(GLenum mode, GLint
    #      first, GLsizei count, GLsizei instancecount)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions21glDrawArraysInstancedEjiii',
        mode, first, count, instancecount,
    )

  @overload(int, int, int, object, int)
  def glDrawElementsInstanced(
      self,
      mode: int,
      count: int,
      type: int,
      indices: object,
      instancecount: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glDrawElementsInstanced(GLenum
    mode, GLsizei count, GLenum type, const void *indices, GLsizei
    instancecount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glDrawElementsInstanced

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

    instancecount : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLExtraFunctions::glDrawElementsInstanced(GLenum mode,
    #      GLsizei count, GLenum type, const void *indices, GLsizei
    #      instancecount)
    indices = self._memoryOf(indices, None, False)
    if self._glUnbound(indices, 'glDrawElementsInstanced', 0x8895):
      self._memoryHolds(
          indices, count, self._glIndexBytes(type),
          'glDrawElementsInstanced')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions23glDrawElementsInstancedEjijPKvi',
        mode, count, type, indices[0], instancecount,
    )

  @overload(int, int)
  def glFenceSync(self, condition: int, flags: int) -> Optional[int]:
    """
    Calls Qt's 'GLsync QOpenGLExtraFunctions::glFenceSync(GLenum condition,
    GLbitfield flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glFenceSync

    Parameters
    ----------

    condition : int
      Passed on as it is.

    flags : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'GLsync', as a number; None when Qt gave
      back no address.
    """
    #  GLsync QOpenGLExtraFunctions::glFenceSync(GLenum condition, GLbitfield
    #      flags)
    return self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions11glFenceSyncEjj', condition, flags,
    )

  @overload(int)
  @overload(NoneType)
  def glIsSync(self, sync: Optional[int]) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLExtraFunctions::glIsSync(GLsync sync)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glIsSync

    Parameters
    ----------

    sync : Optional[int]
      The address of a 'struct __GLsync', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.
    """
    #  GLboolean QOpenGLExtraFunctions::glIsSync(GLsync sync)
    return self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions8glIsSyncEP8__GLsync', sync,
    )

  @overload(int)
  @overload(NoneType)
  def glDeleteSync(self, sync: Optional[int]) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glDeleteSync(GLsync sync)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glDeleteSync

    Parameters
    ----------

    sync : Optional[int]
      The address of a 'struct __GLsync', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLExtraFunctions::glDeleteSync(GLsync sync)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions12glDeleteSyncEP8__GLsync', sync,
    )

  @overload(int, int, int)
  @overload(NoneType, int, int)
  def glClientWaitSync(
      self,
      sync: Optional[int],
      flags: int,
      timeout: int,
  ) -> int:
    """
    Calls Qt's 'GLenum QOpenGLExtraFunctions::glClientWaitSync(GLsync sync,
    GLbitfield flags, GLuint64 timeout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glClientWaitSync

    Parameters
    ----------

    sync : Optional[int]
      The address of a 'struct __GLsync', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.

    flags : int
      Passed on as it is.

    timeout : int
      Passed on as it is.
    """
    #  GLenum QOpenGLExtraFunctions::glClientWaitSync(GLsync sync, GLbitfield
    #      flags, GLuint64 timeout)
    return self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions16glClientWaitSyncEP8__GLsyncjm',
        sync, flags, timeout,
    )

  @overload(int, int, int)
  @overload(NoneType, int, int)
  def glWaitSync(
      self,
      sync: Optional[int],
      flags: int,
      timeout: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glWaitSync(GLsync sync,
    GLbitfield flags, GLuint64 timeout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glWaitSync

    Parameters
    ----------

    sync : Optional[int]
      The address of a 'struct __GLsync', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.

    flags : int
      Passed on as it is.

    timeout : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glWaitSync(GLsync sync, GLbitfield flags,
    #      GLuint64 timeout)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions10glWaitSyncEP8__GLsyncjm',
        sync, flags, timeout,
    )

  @overload(int, object)
  def glGetInteger64v(self, pname: int, data: object) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetInteger64v(GLenum pname,
    GLint64 *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetInteger64v

    Parameters
    ----------

    pname : int
      Passed on as it is.

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      64-bit ints as GL takes for the value of 'pname' (measured for each
      value GL's headers name; 16 for one they do not): GL writes up to so
      many there without a look, and a smaller one is refused. Qt is handed
      where it begins. An int is taken as an address and passed on as it is,
      as in C++. None is refused where GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLExtraFunctions::glGetInteger64v(GLenum pname, GLint64
    #      *data)
    data = self._memoryOf(data, ctypes.c_longlong, True)
    self._memoryHolds(
        data, self._glCount('get', pname), 8, 'glGetInteger64v')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions15glGetInteger64vEjPl',
        pname, data[0],
    )

  @overload(int, int, int, object)
  @overload(NoneType, int, int, object)
  def glGetSynciv(
      self,
      sync: Optional[int],
      pname: int,
      bufSize: int,
      values: object,
  ) -> int:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetSynciv(GLsync sync, GLenum
    pname, GLsizei bufSize, GLsizei *length, GLint *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetSynciv

    Parameters
    ----------

    sync : Optional[int]
      The address of a 'struct __GLsync', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.

    pname : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    values : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'bufSize' ints: GL writes up to so many there without a look, and a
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
    #  void QOpenGLExtraFunctions::glGetSynciv(GLsync sync, GLenum pname,
    #      GLsizei bufSize, GLsizei *length, GLint *values)
    values = self._memoryOf(values, ctypes.c_int, True)
    self._memoryHolds(values, bufSize, 4, 'glGetSynciv')
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions11glGetSyncivEP8__GLsyncjiPiS2_',
        sync, pname, bufSize, ctypes.addressof(length), values[0],
    )
    return length.value

  @overload(int, int, object)
  def glGetInteger64i_v(self, target: int, index: int, data: object) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetInteger64i_v(GLenum target,
    GLuint index, GLint64 *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetInteger64i_v

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      64-bit ints as GL takes for the value of 'target' (measured for each
      value GL's headers name; 16 for one they do not): GL writes up to so
      many there without a look, and a smaller one is refused. Qt is handed
      where it begins. An int is taken as an address and passed on as it is,
      as in C++. None is refused where GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLExtraFunctions::glGetInteger64i_v(GLenum target, GLuint
    #      index, GLint64 *data)
    data = self._memoryOf(data, ctypes.c_longlong, True)
    self._memoryHolds(
        data, self._glCount('geti', target), 8, 'glGetInteger64i_v')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions17glGetInteger64i_vEjjPl',
        target, index, data[0],
    )

  @overload(int, int, object)
  def glGetBufferParameteri64v(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetBufferParameteri64v(GLenum
    target, GLenum pname, GLint64 *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      64-bit ints as GL takes for the value of 'pname' (measured for each
      value GL's headers name; 1 for one they do not): GL writes up to so
      many there without a look, and a smaller one is refused. Qt is handed
      where it begins. An int is taken as an address and passed on as it is,
      as in C++. None is refused where GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLExtraFunctions::glGetBufferParameteri64v(GLenum target,
    #      GLenum pname, GLint64 *params)
    params = self._memoryOf(params, ctypes.c_longlong, True)
    self._memoryHolds(
        params, self._glCount('bufferparameter', pname), 8,
        'glGetBufferParameteri64v')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions24glGetBufferParameteri64vEjjPl',
        target, pname, params[0],
    )

  @overload(int, object)
  def glGenSamplers(self, count: int, samplers: object) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGenSamplers(GLsizei count,
    GLuint *samplers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGenSamplers

    Parameters
    ----------

    count : int
      Passed on as it is.

    samplers : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least 'count'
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
    #  void QOpenGLExtraFunctions::glGenSamplers(GLsizei count, GLuint
    #      *samplers)
    samplers = self._memoryOf(samplers, ctypes.c_uint, True)
    self._memoryHolds(samplers, count, 4, 'glGenSamplers')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions13glGenSamplersEiPj',
        count, samplers[0],
    )

  @overload(int, object)
  def glDeleteSamplers(self, count: int, samplers: object) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glDeleteSamplers(GLsizei count,
    const GLuint *samplers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glDeleteSamplers

    Parameters
    ----------

    count : int
      Passed on as it is.

    samplers : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'count' unsigned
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
    #  void QOpenGLExtraFunctions::glDeleteSamplers(GLsizei count, const
    #      GLuint *samplers)
    samplers = self._memoryOf(samplers, ctypes.c_uint, False)
    self._memoryHolds(samplers, count, 4, 'glDeleteSamplers')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions16glDeleteSamplersEiPKj',
        count, samplers[0],
    )

  @overload(int)
  def glIsSampler(self, sampler: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLExtraFunctions::glIsSampler(GLuint
    sampler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glIsSampler

    Parameters
    ----------

    sampler : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLExtraFunctions::glIsSampler(GLuint sampler)
    return self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions11glIsSamplerEj', sampler,
    )

  @overload(int, int)
  def glBindSampler(self, unit: int, sampler: int) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glBindSampler(GLuint unit, GLuint
    sampler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glBindSampler

    Parameters
    ----------

    unit : int
      Passed on as it is.

    sampler : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glBindSampler(GLuint unit, GLuint sampler)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions13glBindSamplerEjj', unit, sampler,
    )

  @overload(int, int, int)
  def glSamplerParameteri(
      self,
      sampler: int,
      pname: int,
      param: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glSamplerParameteri(GLuint
    sampler, GLenum pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glSamplerParameteri

    Parameters
    ----------

    sampler : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glSamplerParameteri(GLuint sampler, GLenum
    #      pname, GLint param)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glSamplerParameteriEjji',
        sampler, pname, param,
    )

  @overload(int, int, object)
  def glSamplerParameteriv(
      self,
      sampler: int,
      pname: int,
      param: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glSamplerParameteriv(GLuint
    sampler, GLenum pname, const GLint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glSamplerParameteriv

    Parameters
    ----------

    sampler : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : object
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
    #  void QOpenGLExtraFunctions::glSamplerParameteriv(GLuint sampler,
    #      GLenum pname, const GLint *param)
    param = self._memoryOf(param, ctypes.c_int, False)
    self._memoryHolds(
        param, self._glCount('sampler', pname), 4, 'glSamplerParameteriv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glSamplerParameterivEjjPKi',
        sampler, pname, param[0],
    )

  @overload(int, int, float)
  def glSamplerParameterf(
      self,
      sampler: int,
      pname: int,
      param: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glSamplerParameterf(GLuint
    sampler, GLenum pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glSamplerParameterf

    Parameters
    ----------

    sampler : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glSamplerParameterf(GLuint sampler, GLenum
    #      pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glSamplerParameterfEjjf',
        sampler, pname, param,
    )

  @overload(int, int, object)
  def glSamplerParameterfv(
      self,
      sampler: int,
      pname: int,
      param: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glSamplerParameterfv(GLuint
    sampler, GLenum pname, const GLfloat *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glSamplerParameterfv

    Parameters
    ----------

    sampler : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : object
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
    #  void QOpenGLExtraFunctions::glSamplerParameterfv(GLuint sampler,
    #      GLenum pname, const GLfloat *param)
    param = self._memoryOf(param, ctypes.c_float, False)
    self._memoryHolds(
        param, self._glCount('sampler', pname), 4, 'glSamplerParameterfv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glSamplerParameterfvEjjPKf',
        sampler, pname, param[0],
    )

  @overload(int, int, object)
  def glGetSamplerParameteriv(
      self,
      sampler: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetSamplerParameteriv(GLuint
    sampler, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetSamplerParameteriv

    Parameters
    ----------

    sampler : int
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
    #  void QOpenGLExtraFunctions::glGetSamplerParameteriv(GLuint sampler,
    #      GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('sampler', pname), 4,
        'glGetSamplerParameteriv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions23glGetSamplerParameterivEjjPi',
        sampler, pname, params[0],
    )

  @overload(int, int, object)
  def glGetSamplerParameterfv(
      self,
      sampler: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetSamplerParameterfv(GLuint
    sampler, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetSamplerParameterfv

    Parameters
    ----------

    sampler : int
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
    #  void QOpenGLExtraFunctions::glGetSamplerParameterfv(GLuint sampler,
    #      GLenum pname, GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, True)
    self._memoryHolds(
        params, self._glCount('sampler', pname), 4,
        'glGetSamplerParameterfv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions23glGetSamplerParameterfvEjjPf',
        sampler, pname, params[0],
    )

  @overload(int, int)
  def glVertexAttribDivisor(self, index: int, divisor: int) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glVertexAttribDivisor(GLuint
    index, GLuint divisor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glVertexAttribDivisor

    Parameters
    ----------

    index : int
      Passed on as it is.

    divisor : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glVertexAttribDivisor(GLuint index, GLuint
    #      divisor)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions21glVertexAttribDivisorEjj',
        index, divisor,
    )

  @overload(int, int)
  def glBindTransformFeedback(self, target: int, id: int) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glBindTransformFeedback(GLenum
    target, GLuint id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glBindTransformFeedback

    Parameters
    ----------

    target : int
      Passed on as it is.

    id : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glBindTransformFeedback(GLenum target,
    #      GLuint id)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions23glBindTransformFeedbackEjj',
        target, id,
    )

  @overload(int, object)
  def glDeleteTransformFeedbacks(self, n: int, ids: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLExtraFunctions::glDeleteTransformFeedbacks(GLsizei n, const GLuint
    *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    ids : object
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
    #  void QOpenGLExtraFunctions::glDeleteTransformFeedbacks(GLsizei n,
    #      const GLuint *ids)
    ids = self._memoryOf(ids, ctypes.c_uint, False)
    self._memoryHolds(ids, n, 4, 'glDeleteTransformFeedbacks')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions26glDeleteTransformFeedbacksEiPKj',
        n, ids[0],
    )

  @overload(int, object)
  def glGenTransformFeedbacks(self, n: int, ids: object) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGenTransformFeedbacks(GLsizei
    n, GLuint *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGenTransformFeedbacks

    Parameters
    ----------

    n : int
      Passed on as it is.

    ids : object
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
    #  void QOpenGLExtraFunctions::glGenTransformFeedbacks(GLsizei n, GLuint
    #      *ids)
    ids = self._memoryOf(ids, ctypes.c_uint, True)
    self._memoryHolds(ids, n, 4, 'glGenTransformFeedbacks')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions23glGenTransformFeedbacksEiPj',
        n, ids[0],
    )

  @overload(int)
  def glIsTransformFeedback(self, id: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLExtraFunctions::glIsTransformFeedback(GLuint
    id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glIsTransformFeedback

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLExtraFunctions::glIsTransformFeedback(GLuint id)
    return self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions21glIsTransformFeedbackEj', id,
    )

  def glPauseTransformFeedback(self) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glPauseTransformFeedback()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html
    """
    #  void QOpenGLExtraFunctions::glPauseTransformFeedback()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions24glPauseTransformFeedbackEv',
    )

  def glResumeTransformFeedback(self) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glResumeTransformFeedback()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html
    """
    #  void QOpenGLExtraFunctions::glResumeTransformFeedback()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions25glResumeTransformFeedbackEv',
    )

  @overload(int, int, object)
  def glGetProgramBinary(
      self,
      program: int,
      bufSize: int,
      binary: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetProgramBinary(GLuint
    program, GLsizei bufSize, GLsizei *length, GLenum *binaryFormat, void
    *binary)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetProgramBinary

    Parameters
    ----------

    program : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    binary : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'bufSize' bytes: GL writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is refused where
      GL writes anything.

    Returns
    -------

    Tuple[int, int]
      What Qt left in 'length' and 'binaryFormat', in that order.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLExtraFunctions::glGetProgramBinary(GLuint program, GLsizei
    #      bufSize, GLsizei *length, GLenum *binaryFormat, void *binary)
    binary = self._memoryOf(binary, None, True)
    self._memoryHolds(binary, bufSize, 1, 'glGetProgramBinary')
    length = ctypes.c_int()
    binaryFormat = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions18glGetProgramBinaryEjiPiPjPv',
        program, bufSize, ctypes.addressof(length),
        ctypes.addressof(binaryFormat), binary[0],
    )
    return length.value, binaryFormat.value

  @overload(int, int, object, int)
  def glProgramBinary(
      self,
      program: int,
      binaryFormat: int,
      binary: object,
      length: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramBinary(GLuint program,
    GLenum binaryFormat, const void *binary, GLsizei length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glProgramBinary

    Parameters
    ----------

    program : int
      Passed on as it is.

    binaryFormat : int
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
    #  void QOpenGLExtraFunctions::glProgramBinary(GLuint program, GLenum
    #      binaryFormat, const void *binary, GLsizei length)
    binary = self._memoryOf(binary, None, False)
    self._memoryHolds(binary, length, 1, 'glProgramBinary')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions15glProgramBinaryEjjPKvi',
        program, binaryFormat, binary[0], length,
    )

  @overload(int, int, int)
  def glProgramParameteri(
      self,
      program: int,
      pname: int,
      value: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramParameteri(GLuint
    program, GLenum pname, GLint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glProgramParameteri

    Parameters
    ----------

    program : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    value : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glProgramParameteri(GLuint program, GLenum
    #      pname, GLint value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glProgramParameteriEjji',
        program, pname, value,
    )

  @overload(int, int, object)
  def glInvalidateFramebuffer(
      self,
      target: int,
      numAttachments: int,
      attachments: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glInvalidateFramebuffer(GLenum
    target, GLsizei numAttachments, const GLenum *attachments)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glInvalidateFramebuffer

    Parameters
    ----------

    target : int
      Passed on as it is.

    numAttachments : int
      Passed on as it is.

    attachments : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'numAttachments'
      unsigned ints: GL reads so many there without a look, and a smaller one
      is refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is refused where GL
      reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLExtraFunctions::glInvalidateFramebuffer(GLenum target,
    #      GLsizei numAttachments, const GLenum *attachments)
    attachments = self._memoryOf(attachments, ctypes.c_uint, False)
    self._memoryHolds(
        attachments, numAttachments, 4, 'glInvalidateFramebuffer')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions23glInvalidateFramebufferEjiPKj',
        target, numAttachments, attachments[0],
    )

  @overload(int, int, object, int, int, int, int)
  def glInvalidateSubFramebuffer(
      self,
      target: int,
      numAttachments: int,
      attachments: object,
      x: int,
      y: int,
      width: int,
      height: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glInvalidateSubFramebuffer(GLenum
    target, GLsizei numAttachments, const GLenum *attachments, GLint x, GLint
    y, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    numAttachments : int
      Passed on as it is.

    attachments : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'numAttachments'
      unsigned ints: GL reads so many there without a look, and a smaller one
      is refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is refused where GL
      reads anything.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLExtraFunctions::glInvalidateSubFramebuffer(GLenum target,
    #      GLsizei numAttachments, const GLenum *attachments, GLint x, GLint
    #      y, GLsizei width, GLsizei height)
    attachments = self._memoryOf(attachments, ctypes.c_uint, False)
    self._memoryHolds(
        attachments, numAttachments, 4, 'glInvalidateSubFramebuffer')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions26glInvalidateSubFramebufferEjiPKj'
        'iiii',
        target, numAttachments, attachments[0], x, y, width, height,
    )

  @overload(int, int, int, int, int)
  def glTexStorage2D(
      self,
      target: int,
      levels: int,
      internalformat: int,
      width: int,
      height: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glTexStorage2D(GLenum target,
    GLsizei levels, GLenum internalformat, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glTexStorage2D

    Parameters
    ----------

    target : int
      Passed on as it is.

    levels : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glTexStorage2D(GLenum target, GLsizei
    #      levels, GLenum internalformat, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions14glTexStorage2DEjijii',
        target, levels, internalformat, width, height,
    )

  @overload(int, int, int, int, int, int)
  def glTexStorage3D(
      self,
      target: int,
      levels: int,
      internalformat: int,
      width: int,
      height: int,
      depth: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glTexStorage3D(GLenum target,
    GLsizei levels, GLenum internalformat, GLsizei width, GLsizei height,
    GLsizei depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glTexStorage3D

    Parameters
    ----------

    target : int
      Passed on as it is.

    levels : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glTexStorage3D(GLenum target, GLsizei
    #      levels, GLenum internalformat, GLsizei width, GLsizei height,
    #      GLsizei depth)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions14glTexStorage3DEjijiii',
        target, levels, internalformat, width, height, depth,
    )

  @overload(int, int, int, int, object)
  def glGetInternalformativ(
      self,
      target: int,
      internalformat: int,
      pname: int,
      bufSize: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetInternalformativ(GLenum
    target, GLenum internalformat, GLenum pname, GLsizei bufSize, GLint
    *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetInternalformativ

    Parameters
    ----------

    target : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'bufSize' ints: GL writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is refused where
      GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLExtraFunctions::glGetInternalformativ(GLenum target,
    #      GLenum internalformat, GLenum pname, GLsizei bufSize, GLint
    #      *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(params, bufSize, 4, 'glGetInternalformativ')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions21glGetInternalformativEjjjiPi',
        target, internalformat, pname, bufSize, params[0],
    )

  @overload(int, int, int)
  def glDispatchCompute(
      self,
      num_groups_x: int,
      num_groups_y: int,
      num_groups_z: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glDispatchCompute(GLuint
    num_groups_x, GLuint num_groups_y, GLuint num_groups_z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glDispatchCompute

    Parameters
    ----------

    num_groups_x : int
      Passed on as it is.

    num_groups_y : int
      Passed on as it is.

    num_groups_z : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glDispatchCompute(GLuint num_groups_x,
    #      GLuint num_groups_y, GLuint num_groups_z)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions17glDispatchComputeEjjj',
        num_groups_x, num_groups_y, num_groups_z,
    )

  @overload(int)
  def glDispatchComputeIndirect(self, indirect: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLExtraFunctions::glDispatchComputeIndirect(GLintptr indirect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    indirect : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glDispatchComputeIndirect(GLintptr
    #      indirect)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions25glDispatchComputeIndirectEl',
        indirect,
    )

  @overload(int, object)
  def glDrawArraysIndirect(self, mode: int, indirect: object) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glDrawArraysIndirect(GLenum mode,
    const void *indirect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glDrawArraysIndirect

    Parameters
    ----------

    mode : int
      Passed on as it is.

    indirect : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 16 bytes: GL
      reads so many there without a look, and a smaller one is refused. Qt is
      handed where it begins. An int is taken as an address and passed on as
      it is, as in C++. None is refused where GL reads anything. Where a draw
      indirect buffer is bound, GL takes an offset into it instead: an int,
      or None for 0, and memory is refused.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLExtraFunctions::glDrawArraysIndirect(GLenum mode, const
    #      void *indirect)
    indirect = self._memoryOf(indirect, None, False)
    if self._glUnbound(indirect, 'glDrawArraysIndirect', 0x8F43):
      self._memoryHolds(indirect, 16, 1, 'glDrawArraysIndirect')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glDrawArraysIndirectEjPKv',
        mode, indirect[0],
    )

  @overload(int, int, object)
  def glDrawElementsIndirect(
      self,
      mode: int,
      type: int,
      indirect: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glDrawElementsIndirect(GLenum
    mode, GLenum type, const void *indirect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glDrawElementsIndirect

    Parameters
    ----------

    mode : int
      Passed on as it is.

    type : int
      Passed on as it is.

    indirect : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 20 bytes: GL
      reads so many there without a look, and a smaller one is refused. Qt is
      handed where it begins. An int is taken as an address and passed on as
      it is, as in C++. None is refused where GL reads anything. Where a draw
      indirect buffer is bound, GL takes an offset into it instead: an int,
      or None for 0, and memory is refused.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLExtraFunctions::glDrawElementsIndirect(GLenum mode, GLenum
    #      type, const void *indirect)
    indirect = self._memoryOf(indirect, None, False)
    if self._glUnbound(indirect, 'glDrawElementsIndirect', 0x8F43):
      self._memoryHolds(indirect, 20, 1, 'glDrawElementsIndirect')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions22glDrawElementsIndirectEjjPKv',
        mode, type, indirect[0],
    )

  @overload(int, int, int)
  def glFramebufferParameteri(
      self,
      target: int,
      pname: int,
      param: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glFramebufferParameteri(GLenum
    target, GLenum pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glFramebufferParameteri

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glFramebufferParameteri(GLenum target,
    #      GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions23glFramebufferParameteriEjji',
        target, pname, param,
    )

  @overload(int, int, object)
  def glGetFramebufferParameteriv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLExtraFunctions::glGetFramebufferParameteriv(GLenum target, GLenum
    pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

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
    #  void QOpenGLExtraFunctions::glGetFramebufferParameteriv(GLenum target,
    #      GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('framebuffer', pname), 4,
        'glGetFramebufferParameteriv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions27glGetFramebufferParameterivEjjPi',
        target, pname, params[0],
    )

  @overload(int, int, int, object)
  def glGetProgramInterfaceiv(
      self,
      program: int,
      programInterface: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetProgramInterfaceiv(GLuint
    program, GLenum programInterface, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetProgramInterfaceiv

    Parameters
    ----------

    program : int
      Passed on as it is.

    programInterface : int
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
    #  void QOpenGLExtraFunctions::glGetProgramInterfaceiv(GLuint program,
    #      GLenum programInterface, GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('interface', pname), 4,
        'glGetProgramInterfaceiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions23glGetProgramInterfaceivEjjjPi',
        program, programInterface, pname, params[0],
    )

  @overload(int, int, object)
  def glGetProgramResourceIndex(
      self,
      program: int,
      programInterface: int,
      name: object,
  ) -> int:
    """
    Calls Qt's 'GLuint
    QOpenGLExtraFunctions::glGetProgramResourceIndex(GLuint program, GLenum
    programInterface, const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    programInterface : int
      Passed on as it is.

    name : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least a text ending in
      a zero byte (a str is taken, as its bytes in UTF-8 and a zero): GL
      reads so many there without a look, and a smaller one is refused. Qt is
      handed where it begins. A str is taken, as its bytes in UTF-8 with a
      zero byte after them. An int is taken as an address and passed on as it
      is, as in C++. None is refused where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  GLuint QOpenGLExtraFunctions::glGetProgramResourceIndex(GLuint
    #      program, GLenum programInterface, const GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    self._glTextFits(name, None, 'glGetProgramResourceIndex')
    return self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions25glGetProgramResourceIndexEjjPKc',
        program, programInterface, name[0],
    )

  @overload(int, int, int, int, object)
  def glGetProgramResourceName(
      self,
      program: int,
      programInterface: int,
      index: int,
      bufSize: int,
      name: object,
  ) -> int:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetProgramResourceName(GLuint
    program, GLenum programInterface, GLuint index, GLsizei bufSize, GLsizei
    *length, GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    programInterface : int
      Passed on as it is.

    index : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    name : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'bufSize' bytes: GL writes up to so many there without a look, and a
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
    #  void QOpenGLExtraFunctions::glGetProgramResourceName(GLuint program,
    #      GLenum programInterface, GLuint index, GLsizei bufSize, GLsizei
    #      *length, GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, True)
    self._memoryHolds(name, bufSize, 1, 'glGetProgramResourceName')
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions24glGetProgramResourceNameEjjjiPiP'
        'c',
        program, programInterface, index, bufSize, ctypes.addressof(length),
        name[0],
    )
    return length.value

  @overload(int, int, int, int, object, int, object)
  def glGetProgramResourceiv(
      self,
      program: int,
      programInterface: int,
      index: int,
      propCount: int,
      props: object,
      bufSize: int,
      params: object,
  ) -> int:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetProgramResourceiv(GLuint
    program, GLenum programInterface, GLuint index, GLsizei propCount, const
    GLenum *props, GLsizei bufSize, GLsizei *length, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetProgramResourceiv

    Parameters
    ----------

    program : int
      Passed on as it is.

    programInterface : int
      Passed on as it is.

    index : int
      Passed on as it is.

    propCount : int
      Passed on as it is.

    props : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'propCount'
      unsigned ints: GL reads so many there without a look, and a smaller one
      is refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is refused where GL
      reads anything.

    bufSize : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'bufSize' ints: GL writes up to so many there without a look, and a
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
      The memory holds less than GL reads or writes there, or None is given
      where it reads or writes anything.
    """
    #  void QOpenGLExtraFunctions::glGetProgramResourceiv(GLuint program,
    #      GLenum programInterface, GLuint index, GLsizei propCount, const
    #      GLenum *props, GLsizei bufSize, GLsizei *length, GLint *params)
    props = self._memoryOf(props, ctypes.c_uint, False)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(props, propCount, 4, 'glGetProgramResourceiv')
    self._memoryHolds(params, bufSize, 4, 'glGetProgramResourceiv')
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions22glGetProgramResourceivEjjjiPKjiP'
        'iS2_',
        program, programInterface, index, propCount, props[0], bufSize,
        ctypes.addressof(length), params[0],
    )
    return length.value

  @overload(int, int, object)
  def glGetProgramResourceLocation(
      self,
      program: int,
      programInterface: int,
      name: object,
  ) -> int:
    """
    Calls Qt's 'GLint
    QOpenGLExtraFunctions::glGetProgramResourceLocation(GLuint program,
    GLenum programInterface, const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    programInterface : int
      Passed on as it is.

    name : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least a text ending in
      a zero byte (a str is taken, as its bytes in UTF-8 and a zero): GL
      reads so many there without a look, and a smaller one is refused. Qt is
      handed where it begins. A str is taken, as its bytes in UTF-8 with a
      zero byte after them. An int is taken as an address and passed on as it
      is, as in C++. None is refused where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  GLint QOpenGLExtraFunctions::glGetProgramResourceLocation(GLuint
    #      program, GLenum programInterface, const GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    self._glTextFits(name, None, 'glGetProgramResourceLocation')
    return self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions28glGetProgramResourceLocationEjjP'
        'Kc',
        program, programInterface, name[0],
    )

  @overload(int, int, int)
  def glUseProgramStages(
      self,
      pipeline: int,
      stages: int,
      program: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glUseProgramStages(GLuint
    pipeline, GLbitfield stages, GLuint program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glUseProgramStages

    Parameters
    ----------

    pipeline : int
      Passed on as it is.

    stages : int
      Passed on as it is.

    program : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glUseProgramStages(GLuint pipeline,
    #      GLbitfield stages, GLuint program)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions18glUseProgramStagesEjjj',
        pipeline, stages, program,
    )

  @overload(int, int)
  def glActiveShaderProgram(self, pipeline: int, program: int) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glActiveShaderProgram(GLuint
    pipeline, GLuint program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glActiveShaderProgram

    Parameters
    ----------

    pipeline : int
      Passed on as it is.

    program : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glActiveShaderProgram(GLuint pipeline,
    #      GLuint program)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions21glActiveShaderProgramEjj',
        pipeline, program,
    )

  @overload(int, int, object)
  def glCreateShaderProgramv(
      self,
      type: int,
      count: int,
      strings: object,
  ) -> int:
    """
    Calls Qt's 'GLuint QOpenGLExtraFunctions::glCreateShaderProgramv(GLenum
    type, GLsizei count, const GLchar *const *strings)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glCreateShaderProgramv

    Parameters
    ----------

    type : int
      Passed on as it is.

    count : int
      Passed on as it is.

    strings : object
      Texts Qt reads: a list of at least 'count' texts, each a str or bytes,
      made into texts of C for the call; or memory with the buffer protocol
      of at least 'count' addresses of texts of C. GL reads so many there
      without a look, and fewer are refused. An int is taken as an address
      and passed on as it is, as in C++. None is refused where GL reads
      anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  GLuint QOpenGLExtraFunctions::glCreateShaderProgramv(GLenum type,
    #      GLsizei count, const GLchar *const *strings)
    strings = self._memoryOf(strings, ctypes.c_char_p, False)
    self._glTextsFit(strings, count, None, 'glCreateShaderProgramv')
    return self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions22glCreateShaderProgramvEjiPKPKc',
        type, count, strings[0],
    )

  @overload(int)
  def glBindProgramPipeline(self, pipeline: int) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glBindProgramPipeline(GLuint
    pipeline)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glBindProgramPipeline

    Parameters
    ----------

    pipeline : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glBindProgramPipeline(GLuint pipeline)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions21glBindProgramPipelineEj',
        pipeline,
    )

  @overload(int, object)
  def glDeleteProgramPipelines(self, n: int, pipelines: object) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glDeleteProgramPipelines(GLsizei
    n, const GLuint *pipelines)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    pipelines : object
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
    #  void QOpenGLExtraFunctions::glDeleteProgramPipelines(GLsizei n, const
    #      GLuint *pipelines)
    pipelines = self._memoryOf(pipelines, ctypes.c_uint, False)
    self._memoryHolds(pipelines, n, 4, 'glDeleteProgramPipelines')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions24glDeleteProgramPipelinesEiPKj',
        n, pipelines[0],
    )

  @overload(int, object)
  def glGenProgramPipelines(self, n: int, pipelines: object) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGenProgramPipelines(GLsizei n,
    GLuint *pipelines)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGenProgramPipelines

    Parameters
    ----------

    n : int
      Passed on as it is.

    pipelines : object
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
    #  void QOpenGLExtraFunctions::glGenProgramPipelines(GLsizei n, GLuint
    #      *pipelines)
    pipelines = self._memoryOf(pipelines, ctypes.c_uint, True)
    self._memoryHolds(pipelines, n, 4, 'glGenProgramPipelines')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions21glGenProgramPipelinesEiPj',
        n, pipelines[0],
    )

  @overload(int)
  def glIsProgramPipeline(self, pipeline: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLExtraFunctions::glIsProgramPipeline(GLuint
    pipeline)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glIsProgramPipeline

    Parameters
    ----------

    pipeline : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLExtraFunctions::glIsProgramPipeline(GLuint pipeline)
    return self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glIsProgramPipelineEj', pipeline,
    )

  @overload(int, int, object)
  def glGetProgramPipelineiv(
      self,
      pipeline: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetProgramPipelineiv(GLuint
    pipeline, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetProgramPipelineiv

    Parameters
    ----------

    pipeline : int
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
    #  void QOpenGLExtraFunctions::glGetProgramPipelineiv(GLuint pipeline,
    #      GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('pipeline', pname), 4,
        'glGetProgramPipelineiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions22glGetProgramPipelineivEjjPi',
        pipeline, pname, params[0],
    )

  @overload(int, int, int)
  def glProgramUniform1i(self, program: int, location: int, v0: int) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniform1i(GLuint
    program, GLint location, GLint v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glProgramUniform1i

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform1i(GLuint program, GLint
    #      location, GLint v0)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions18glProgramUniform1iEjii',
        program, location, v0,
    )

  @overload(int, int, int, int)
  def glProgramUniform2i(
      self,
      program: int,
      location: int,
      v0: int,
      v1: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniform2i(GLuint
    program, GLint location, GLint v0, GLint v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glProgramUniform2i

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.

    v1 : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform2i(GLuint program, GLint
    #      location, GLint v0, GLint v1)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions18glProgramUniform2iEjiii',
        program, location, v0, v1,
    )

  @overload(int, int, int, int, int)
  def glProgramUniform3i(
      self,
      program: int,
      location: int,
      v0: int,
      v1: int,
      v2: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniform3i(GLuint
    program, GLint location, GLint v0, GLint v1, GLint v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glProgramUniform3i

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.

    v1 : int
      Passed on as it is.

    v2 : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform3i(GLuint program, GLint
    #      location, GLint v0, GLint v1, GLint v2)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions18glProgramUniform3iEjiiii',
        program, location, v0, v1, v2,
    )

  @overload(int, int, int, int, int, int)
  def glProgramUniform4i(
      self,
      program: int,
      location: int,
      v0: int,
      v1: int,
      v2: int,
      v3: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniform4i(GLuint
    program, GLint location, GLint v0, GLint v1, GLint v2, GLint v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glProgramUniform4i

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.

    v1 : int
      Passed on as it is.

    v2 : int
      Passed on as it is.

    v3 : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform4i(GLuint program, GLint
    #      location, GLint v0, GLint v1, GLint v2, GLint v3)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions18glProgramUniform4iEjiiiii',
        program, location, v0, v1, v2, v3,
    )

  @overload(int, int, int)
  def glProgramUniform1ui(
      self,
      program: int,
      location: int,
      v0: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniform1ui(GLuint
    program, GLint location, GLuint v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glProgramUniform1ui

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform1ui(GLuint program, GLint
    #      location, GLuint v0)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glProgramUniform1uiEjij',
        program, location, v0,
    )

  @overload(int, int, int, int)
  def glProgramUniform2ui(
      self,
      program: int,
      location: int,
      v0: int,
      v1: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniform2ui(GLuint
    program, GLint location, GLuint v0, GLuint v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glProgramUniform2ui

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.

    v1 : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform2ui(GLuint program, GLint
    #      location, GLuint v0, GLuint v1)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glProgramUniform2uiEjijj',
        program, location, v0, v1,
    )

  @overload(int, int, int, int, int)
  def glProgramUniform3ui(
      self,
      program: int,
      location: int,
      v0: int,
      v1: int,
      v2: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniform3ui(GLuint
    program, GLint location, GLuint v0, GLuint v1, GLuint v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glProgramUniform3ui

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.

    v1 : int
      Passed on as it is.

    v2 : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform3ui(GLuint program, GLint
    #      location, GLuint v0, GLuint v1, GLuint v2)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glProgramUniform3uiEjijjj',
        program, location, v0, v1, v2,
    )

  @overload(int, int, int, int, int, int)
  def glProgramUniform4ui(
      self,
      program: int,
      location: int,
      v0: int,
      v1: int,
      v2: int,
      v3: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniform4ui(GLuint
    program, GLint location, GLuint v0, GLuint v1, GLuint v2, GLuint v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glProgramUniform4ui

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.

    v1 : int
      Passed on as it is.

    v2 : int
      Passed on as it is.

    v3 : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform4ui(GLuint program, GLint
    #      location, GLuint v0, GLuint v1, GLuint v2, GLuint v3)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glProgramUniform4uiEjijjjj',
        program, location, v0, v1, v2, v3,
    )

  @overload(int, int, float)
  def glProgramUniform1f(
      self,
      program: int,
      location: int,
      v0: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniform1f(GLuint
    program, GLint location, GLfloat v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glProgramUniform1f

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : float
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform1f(GLuint program, GLint
    #      location, GLfloat v0)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions18glProgramUniform1fEjif',
        program, location, v0,
    )

  @overload(int, int, float, float)
  def glProgramUniform2f(
      self,
      program: int,
      location: int,
      v0: float,
      v1: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniform2f(GLuint
    program, GLint location, GLfloat v0, GLfloat v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glProgramUniform2f

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : float
      Passed on as it is.

    v1 : float
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform2f(GLuint program, GLint
    #      location, GLfloat v0, GLfloat v1)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions18glProgramUniform2fEjiff',
        program, location, v0, v1,
    )

  @overload(int, int, float, float, float)
  def glProgramUniform3f(
      self,
      program: int,
      location: int,
      v0: float,
      v1: float,
      v2: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniform3f(GLuint
    program, GLint location, GLfloat v0, GLfloat v1, GLfloat v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glProgramUniform3f

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : float
      Passed on as it is.

    v1 : float
      Passed on as it is.

    v2 : float
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform3f(GLuint program, GLint
    #      location, GLfloat v0, GLfloat v1, GLfloat v2)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions18glProgramUniform3fEjifff',
        program, location, v0, v1, v2,
    )

  @overload(int, int, float, float, float, float)
  def glProgramUniform4f(
      self,
      program: int,
      location: int,
      v0: float,
      v1: float,
      v2: float,
      v3: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniform4f(GLuint
    program, GLint location, GLfloat v0, GLfloat v1, GLfloat v2, GLfloat
    v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glProgramUniform4f

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : float
      Passed on as it is.

    v1 : float
      Passed on as it is.

    v2 : float
      Passed on as it is.

    v3 : float
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform4f(GLuint program, GLint
    #      location, GLfloat v0, GLfloat v1, GLfloat v2, GLfloat v3)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions18glProgramUniform4fEjiffff',
        program, location, v0, v1, v2, v3,
    )

  @overload(int, int, int, object)
  def glProgramUniform1iv(
      self,
      program: int,
      location: int,
      count: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniform1iv(GLuint
    program, GLint location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glProgramUniform1iv

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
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
    #  void QOpenGLExtraFunctions::glProgramUniform1iv(GLuint program, GLint
    #      location, GLsizei count, const GLint *value)
    value = self._memoryOf(value, ctypes.c_int, False)
    self._memoryHolds(value, count * 1, 4, 'glProgramUniform1iv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glProgramUniform1ivEjiiPKi',
        program, location, count, value[0],
    )

  @overload(int, int, int, object)
  def glProgramUniform2iv(
      self,
      program: int,
      location: int,
      count: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniform2iv(GLuint
    program, GLint location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glProgramUniform2iv

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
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
    #  void QOpenGLExtraFunctions::glProgramUniform2iv(GLuint program, GLint
    #      location, GLsizei count, const GLint *value)
    value = self._memoryOf(value, ctypes.c_int, False)
    self._memoryHolds(value, count * 2, 4, 'glProgramUniform2iv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glProgramUniform2ivEjiiPKi',
        program, location, count, value[0],
    )

  @overload(int, int, int, object)
  def glProgramUniform3iv(
      self,
      program: int,
      location: int,
      count: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniform3iv(GLuint
    program, GLint location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glProgramUniform3iv

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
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
    #  void QOpenGLExtraFunctions::glProgramUniform3iv(GLuint program, GLint
    #      location, GLsizei count, const GLint *value)
    value = self._memoryOf(value, ctypes.c_int, False)
    self._memoryHolds(value, count * 3, 4, 'glProgramUniform3iv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glProgramUniform3ivEjiiPKi',
        program, location, count, value[0],
    )

  @overload(int, int, int, object)
  def glProgramUniform4iv(
      self,
      program: int,
      location: int,
      count: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniform4iv(GLuint
    program, GLint location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glProgramUniform4iv

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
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
    #  void QOpenGLExtraFunctions::glProgramUniform4iv(GLuint program, GLint
    #      location, GLsizei count, const GLint *value)
    value = self._memoryOf(value, ctypes.c_int, False)
    self._memoryHolds(value, count * 4, 4, 'glProgramUniform4iv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glProgramUniform4ivEjiiPKi',
        program, location, count, value[0],
    )

  @overload(int, int, int, object)
  def glProgramUniform1uiv(
      self,
      program: int,
      location: int,
      count: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniform1uiv(GLuint
    program, GLint location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glProgramUniform1uiv

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 1 unsigned ints
      for each of 'count': GL reads so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. A list or tuple
      of numbers is made into numbers as C has them for the call. An int is
      taken as an address and passed on as it is, as in C++. None is refused
      where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform1uiv(GLuint program, GLint
    #      location, GLsizei count, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self._memoryHolds(value, count * 1, 4, 'glProgramUniform1uiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glProgramUniform1uivEjiiPKj',
        program, location, count, value[0],
    )

  @overload(int, int, int, object)
  def glProgramUniform2uiv(
      self,
      program: int,
      location: int,
      count: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniform2uiv(GLuint
    program, GLint location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glProgramUniform2uiv

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 2 unsigned ints
      for each of 'count': GL reads so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. A list or tuple
      of numbers is made into numbers as C has them for the call. An int is
      taken as an address and passed on as it is, as in C++. None is refused
      where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform2uiv(GLuint program, GLint
    #      location, GLsizei count, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self._memoryHolds(value, count * 2, 4, 'glProgramUniform2uiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glProgramUniform2uivEjiiPKj',
        program, location, count, value[0],
    )

  @overload(int, int, int, object)
  def glProgramUniform3uiv(
      self,
      program: int,
      location: int,
      count: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniform3uiv(GLuint
    program, GLint location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glProgramUniform3uiv

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 3 unsigned ints
      for each of 'count': GL reads so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. A list or tuple
      of numbers is made into numbers as C has them for the call. An int is
      taken as an address and passed on as it is, as in C++. None is refused
      where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform3uiv(GLuint program, GLint
    #      location, GLsizei count, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self._memoryHolds(value, count * 3, 4, 'glProgramUniform3uiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glProgramUniform3uivEjiiPKj',
        program, location, count, value[0],
    )

  @overload(int, int, int, object)
  def glProgramUniform4uiv(
      self,
      program: int,
      location: int,
      count: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniform4uiv(GLuint
    program, GLint location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glProgramUniform4uiv

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 4 unsigned ints
      for each of 'count': GL reads so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. A list or tuple
      of numbers is made into numbers as C has them for the call. An int is
      taken as an address and passed on as it is, as in C++. None is refused
      where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform4uiv(GLuint program, GLint
    #      location, GLsizei count, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self._memoryHolds(value, count * 4, 4, 'glProgramUniform4uiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glProgramUniform4uivEjiiPKj',
        program, location, count, value[0],
    )

  @overload(int, int, int, object)
  def glProgramUniform1fv(
      self,
      program: int,
      location: int,
      count: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniform1fv(GLuint
    program, GLint location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glProgramUniform1fv

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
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
    #  void QOpenGLExtraFunctions::glProgramUniform1fv(GLuint program, GLint
    #      location, GLsizei count, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 1, 4, 'glProgramUniform1fv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glProgramUniform1fvEjiiPKf',
        program, location, count, value[0],
    )

  @overload(int, int, int, object)
  def glProgramUniform2fv(
      self,
      program: int,
      location: int,
      count: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniform2fv(GLuint
    program, GLint location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glProgramUniform2fv

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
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
    #  void QOpenGLExtraFunctions::glProgramUniform2fv(GLuint program, GLint
    #      location, GLsizei count, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 2, 4, 'glProgramUniform2fv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glProgramUniform2fvEjiiPKf',
        program, location, count, value[0],
    )

  @overload(int, int, int, object)
  def glProgramUniform3fv(
      self,
      program: int,
      location: int,
      count: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniform3fv(GLuint
    program, GLint location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glProgramUniform3fv

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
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
    #  void QOpenGLExtraFunctions::glProgramUniform3fv(GLuint program, GLint
    #      location, GLsizei count, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 3, 4, 'glProgramUniform3fv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glProgramUniform3fvEjiiPKf',
        program, location, count, value[0],
    )

  @overload(int, int, int, object)
  def glProgramUniform4fv(
      self,
      program: int,
      location: int,
      count: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniform4fv(GLuint
    program, GLint location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glProgramUniform4fv

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    count : int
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
    #  void QOpenGLExtraFunctions::glProgramUniform4fv(GLuint program, GLint
    #      location, GLsizei count, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 4, 4, 'glProgramUniform4fv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glProgramUniform4fvEjiiPKf',
        program, location, count, value[0],
    )

  @overload(int, int, int, int, object)
  def glProgramUniformMatrix2fv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniformMatrix2fv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    program : int
      Passed on as it is.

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
    #  void QOpenGLExtraFunctions::glProgramUniformMatrix2fv(GLuint program,
    #      GLint location, GLsizei count, GLboolean transpose, const GLfloat
    #      *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 4, 4, 'glProgramUniformMatrix2fv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions25glProgramUniformMatrix2fvEjiihPK'
        'f',
        program, location, count, transpose, value[0],
    )

  @overload(int, int, int, int, object)
  def glProgramUniformMatrix3fv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniformMatrix3fv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    program : int
      Passed on as it is.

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
    #  void QOpenGLExtraFunctions::glProgramUniformMatrix3fv(GLuint program,
    #      GLint location, GLsizei count, GLboolean transpose, const GLfloat
    #      *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 9, 4, 'glProgramUniformMatrix3fv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions25glProgramUniformMatrix3fvEjiihPK'
        'f',
        program, location, count, transpose, value[0],
    )

  @overload(int, int, int, int, object)
  def glProgramUniformMatrix4fv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glProgramUniformMatrix4fv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    program : int
      Passed on as it is.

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
    #  void QOpenGLExtraFunctions::glProgramUniformMatrix4fv(GLuint program,
    #      GLint location, GLsizei count, GLboolean transpose, const GLfloat
    #      *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 16, 4, 'glProgramUniformMatrix4fv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions25glProgramUniformMatrix4fvEjiihPK'
        'f',
        program, location, count, transpose, value[0],
    )

  @overload(int, int, int, int, object)
  def glProgramUniformMatrix2x3fv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLExtraFunctions::glProgramUniformMatrix2x3fv(GLuint program, GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    transpose : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 6 floats for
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
    #  void QOpenGLExtraFunctions::glProgramUniformMatrix2x3fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 6, 4, 'glProgramUniformMatrix2x3fv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions27glProgramUniformMatrix2x3fvEjiih'
        'PKf',
        program, location, count, transpose, value[0],
    )

  @overload(int, int, int, int, object)
  def glProgramUniformMatrix3x2fv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLExtraFunctions::glProgramUniformMatrix3x2fv(GLuint program, GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    transpose : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 6 floats for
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
    #  void QOpenGLExtraFunctions::glProgramUniformMatrix3x2fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 6, 4, 'glProgramUniformMatrix3x2fv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions27glProgramUniformMatrix3x2fvEjiih'
        'PKf',
        program, location, count, transpose, value[0],
    )

  @overload(int, int, int, int, object)
  def glProgramUniformMatrix2x4fv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLExtraFunctions::glProgramUniformMatrix2x4fv(GLuint program, GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    transpose : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 8 floats for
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
    #  void QOpenGLExtraFunctions::glProgramUniformMatrix2x4fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 8, 4, 'glProgramUniformMatrix2x4fv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions27glProgramUniformMatrix2x4fvEjiih'
        'PKf',
        program, location, count, transpose, value[0],
    )

  @overload(int, int, int, int, object)
  def glProgramUniformMatrix4x2fv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLExtraFunctions::glProgramUniformMatrix4x2fv(GLuint program, GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    transpose : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 8 floats for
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
    #  void QOpenGLExtraFunctions::glProgramUniformMatrix4x2fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 8, 4, 'glProgramUniformMatrix4x2fv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions27glProgramUniformMatrix4x2fvEjiih'
        'PKf',
        program, location, count, transpose, value[0],
    )

  @overload(int, int, int, int, object)
  def glProgramUniformMatrix3x4fv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLExtraFunctions::glProgramUniformMatrix3x4fv(GLuint program, GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    transpose : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 12 floats for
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
    #  void QOpenGLExtraFunctions::glProgramUniformMatrix3x4fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 12, 4, 'glProgramUniformMatrix3x4fv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions27glProgramUniformMatrix3x4fvEjiih'
        'PKf',
        program, location, count, transpose, value[0],
    )

  @overload(int, int, int, int, object)
  def glProgramUniformMatrix4x3fv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLExtraFunctions::glProgramUniformMatrix4x3fv(GLuint program, GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    transpose : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 12 floats for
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
    #  void QOpenGLExtraFunctions::glProgramUniformMatrix4x3fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 12, 4, 'glProgramUniformMatrix4x3fv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions27glProgramUniformMatrix4x3fvEjiih'
        'PKf',
        program, location, count, transpose, value[0],
    )

  @overload(int)
  def glValidateProgramPipeline(self, pipeline: int) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glValidateProgramPipeline(GLuint
    pipeline)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    pipeline : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glValidateProgramPipeline(GLuint pipeline)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions25glValidateProgramPipelineEj',
        pipeline,
    )

  @overload(int, int, object)
  def glGetProgramPipelineInfoLog(
      self,
      pipeline: int,
      bufSize: int,
      infoLog: object,
  ) -> int:
    """
    Calls Qt's 'void
    QOpenGLExtraFunctions::glGetProgramPipelineInfoLog(GLuint pipeline,
    GLsizei bufSize, GLsizei *length, GLchar *infoLog)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    pipeline : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    infoLog : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'bufSize' bytes: GL writes up to so many there without a look, and a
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
    #  void QOpenGLExtraFunctions::glGetProgramPipelineInfoLog(GLuint
    #      pipeline, GLsizei bufSize, GLsizei *length, GLchar *infoLog)
    infoLog = self._memoryOf(infoLog, ctypes.c_char, True)
    self._memoryHolds(infoLog, bufSize, 1, 'glGetProgramPipelineInfoLog')
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions27glGetProgramPipelineInfoLogEjiPi'
        'Pc',
        pipeline, bufSize, ctypes.addressof(length), infoLog[0],
    )
    return length.value

  @overload(int, int, int, int, int, int, int)
  def glBindImageTexture(
      self,
      unit: int,
      texture: int,
      level: int,
      layered: int,
      layer: int,
      access: int,
      format: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glBindImageTexture(GLuint unit,
    GLuint texture, GLint level, GLboolean layered, GLint layer, GLenum
    access, GLenum format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glBindImageTexture

    Parameters
    ----------

    unit : int
      Passed on as it is.

    texture : int
      Passed on as it is.

    level : int
      Passed on as it is.

    layered : int
      Passed on as it is.

    layer : int
      Passed on as it is.

    access : int
      Passed on as it is.

    format : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glBindImageTexture(GLuint unit, GLuint
    #      texture, GLint level, GLboolean layered, GLint layer, GLenum
    #      access, GLenum format)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions18glBindImageTextureEjjihijj',
        unit, texture, level, layered, layer, access, format,
    )

  @overload(int, int, object)
  def glGetBooleani_v(self, target: int, index: int, data: object) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetBooleani_v(GLenum target,
    GLuint index, GLboolean *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetBooleani_v

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      bytes as GL takes for the value of 'target' (measured for each value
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
    #  void QOpenGLExtraFunctions::glGetBooleani_v(GLenum target, GLuint
    #      index, GLboolean *data)
    data = self._memoryOf(data, ctypes.c_ubyte, True)
    self._memoryHolds(
        data, self._glCount('geti', target), 1, 'glGetBooleani_v')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions15glGetBooleani_vEjjPh',
        target, index, data[0],
    )

  @overload(int)
  def glMemoryBarrier(self, barriers: int) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glMemoryBarrier(GLbitfield
    barriers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glMemoryBarrier

    Parameters
    ----------

    barriers : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glMemoryBarrier(GLbitfield barriers)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions15glMemoryBarrierEj', barriers,
    )

  @overload(int)
  def glMemoryBarrierByRegion(self, barriers: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLExtraFunctions::glMemoryBarrierByRegion(GLbitfield barriers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glMemoryBarrierByRegion

    Parameters
    ----------

    barriers : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glMemoryBarrierByRegion(GLbitfield
    #      barriers)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions23glMemoryBarrierByRegionEj',
        barriers,
    )

  @overload(int, int, int, int, int, int)
  def glTexStorage2DMultisample(
      self,
      target: int,
      samples: int,
      internalformat: int,
      width: int,
      height: int,
      fixedsamplelocations: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glTexStorage2DMultisample(GLenum
    target, GLsizei samples, GLenum internalformat, GLsizei width, GLsizei
    height, GLboolean fixedsamplelocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    samples : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    fixedsamplelocations : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glTexStorage2DMultisample(GLenum target,
    #      GLsizei samples, GLenum internalformat, GLsizei width, GLsizei
    #      height, GLboolean fixedsamplelocations)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions25glTexStorage2DMultisampleEjijiih',
        target, samples, internalformat, width, height, fixedsamplelocations,
    )

  @overload(int, int, object)
  def glGetMultisamplefv(self, pname: int, index: int, val: object) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetMultisamplefv(GLenum pname,
    GLuint index, GLfloat *val)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetMultisamplefv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    index : int
      Passed on as it is.

    val : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least 2
      floats: GL writes up to so many there without a look, and a smaller one
      is refused. Qt is handed where it begins. An int is taken as an address
      and passed on as it is, as in C++. None is refused where GL writes
      anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLExtraFunctions::glGetMultisamplefv(GLenum pname, GLuint
    #      index, GLfloat *val)
    val = self._memoryOf(val, ctypes.c_float, True)
    self._memoryHolds(val, 2, 4, 'glGetMultisamplefv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions18glGetMultisamplefvEjjPf',
        pname, index, val[0],
    )

  @overload(int, int)
  def glSampleMaski(self, maskNumber: int, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glSampleMaski(GLuint maskNumber,
    GLbitfield mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glSampleMaski

    Parameters
    ----------

    maskNumber : int
      Passed on as it is.

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glSampleMaski(GLuint maskNumber,
    #      GLbitfield mask)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions13glSampleMaskiEjj',
        maskNumber, mask,
    )

  @overload(int, int, int, object)
  def glGetTexLevelParameteriv(
      self,
      target: int,
      level: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetTexLevelParameteriv(GLenum
    target, GLint level, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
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
    #  void QOpenGLExtraFunctions::glGetTexLevelParameteriv(GLenum target,
    #      GLint level, GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('texlevel', pname), 4,
        'glGetTexLevelParameteriv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions24glGetTexLevelParameterivEjijPi',
        target, level, pname, params[0],
    )

  @overload(int, int, int, object)
  def glGetTexLevelParameterfv(
      self,
      target: int,
      level: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetTexLevelParameterfv(GLenum
    target, GLint level, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      floats as GL takes for the value of 'pname' (measured for each value
      GL's headers name; 1 for one they do not): GL writes up to so many
      there without a look, and a smaller one is refused. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, as in
      C++. None is refused where GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLExtraFunctions::glGetTexLevelParameterfv(GLenum target,
    #      GLint level, GLenum pname, GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, True)
    self._memoryHolds(
        params, self._glCount('texlevel', pname), 4,
        'glGetTexLevelParameterfv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions24glGetTexLevelParameterfvEjijPf',
        target, level, pname, params[0],
    )

  @overload(int, int, int, int)
  def glBindVertexBuffer(
      self,
      bindingindex: int,
      buffer: int,
      offset: int,
      stride: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glBindVertexBuffer(GLuint
    bindingindex, GLuint buffer, GLintptr offset, GLsizei stride)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glBindVertexBuffer

    Parameters
    ----------

    bindingindex : int
      Passed on as it is.

    buffer : int
      Passed on as it is.

    offset : int
      Passed on as it is.

    stride : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glBindVertexBuffer(GLuint bindingindex,
    #      GLuint buffer, GLintptr offset, GLsizei stride)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions18glBindVertexBufferEjjli',
        bindingindex, buffer, offset, stride,
    )

  @overload(int, int, int, int, int)
  def glVertexAttribFormat(
      self,
      attribindex: int,
      size: int,
      type: int,
      normalized: int,
      relativeoffset: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glVertexAttribFormat(GLuint
    attribindex, GLint size, GLenum type, GLboolean normalized, GLuint
    relativeoffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glVertexAttribFormat

    Parameters
    ----------

    attribindex : int
      Passed on as it is.

    size : int
      Passed on as it is.

    type : int
      Passed on as it is.

    normalized : int
      Passed on as it is.

    relativeoffset : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glVertexAttribFormat(GLuint attribindex,
    #      GLint size, GLenum type, GLboolean normalized, GLuint
    #      relativeoffset)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glVertexAttribFormatEjijhj',
        attribindex, size, type, normalized, relativeoffset,
    )

  @overload(int, int, int, int)
  def glVertexAttribIFormat(
      self,
      attribindex: int,
      size: int,
      type: int,
      relativeoffset: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glVertexAttribIFormat(GLuint
    attribindex, GLint size, GLenum type, GLuint relativeoffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glVertexAttribIFormat

    Parameters
    ----------

    attribindex : int
      Passed on as it is.

    size : int
      Passed on as it is.

    type : int
      Passed on as it is.

    relativeoffset : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glVertexAttribIFormat(GLuint attribindex,
    #      GLint size, GLenum type, GLuint relativeoffset)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions21glVertexAttribIFormatEjijj',
        attribindex, size, type, relativeoffset,
    )

  @overload(int, int)
  def glVertexAttribBinding(
      self,
      attribindex: int,
      bindingindex: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glVertexAttribBinding(GLuint
    attribindex, GLuint bindingindex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glVertexAttribBinding

    Parameters
    ----------

    attribindex : int
      Passed on as it is.

    bindingindex : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glVertexAttribBinding(GLuint attribindex,
    #      GLuint bindingindex)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions21glVertexAttribBindingEjj',
        attribindex, bindingindex,
    )

  @overload(int, int)
  def glVertexBindingDivisor(self, bindingindex: int, divisor: int) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glVertexBindingDivisor(GLuint
    bindingindex, GLuint divisor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glVertexBindingDivisor

    Parameters
    ----------

    bindingindex : int
      Passed on as it is.

    divisor : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glVertexBindingDivisor(GLuint
    #      bindingindex, GLuint divisor)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions22glVertexBindingDivisorEjj',
        bindingindex, divisor,
    )

  def glBlendBarrier(self) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glBlendBarrier()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glBlendBarrier
    """
    #  void QOpenGLExtraFunctions::glBlendBarrier()
    self.uglySide.call('ritual_ZN21QOpenGLExtraFunctions14glBlendBarrierEv')

  @overload(
      int, int, int, int, int, int, int, int, int, int, int, int, int, int,
      int,
  )
  def glCopyImageSubData(
      self,
      srcName: int,
      srcTarget: int,
      srcLevel: int,
      srcX: int,
      srcY: int,
      srcZ: int,
      dstName: int,
      dstTarget: int,
      dstLevel: int,
      dstX: int,
      dstY: int,
      dstZ: int,
      srcWidth: int,
      srcHeight: int,
      srcDepth: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glCopyImageSubData(GLuint
    srcName, GLenum srcTarget, GLint srcLevel, GLint srcX, GLint srcY, GLint
    srcZ, GLuint dstName, GLenum dstTarget, GLint dstLevel, GLint dstX, GLint
    dstY, GLint dstZ, GLsizei srcWidth, GLsizei srcHeight, GLsizei
    srcDepth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glCopyImageSubData

    Parameters
    ----------

    srcName : int
      Passed on as it is.

    srcTarget : int
      Passed on as it is.

    srcLevel : int
      Passed on as it is.

    srcX : int
      Passed on as it is.

    srcY : int
      Passed on as it is.

    srcZ : int
      Passed on as it is.

    dstName : int
      Passed on as it is.

    dstTarget : int
      Passed on as it is.

    dstLevel : int
      Passed on as it is.

    dstX : int
      Passed on as it is.

    dstY : int
      Passed on as it is.

    dstZ : int
      Passed on as it is.

    srcWidth : int
      Passed on as it is.

    srcHeight : int
      Passed on as it is.

    srcDepth : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glCopyImageSubData(GLuint srcName, GLenum
    #      srcTarget, GLint srcLevel, GLint srcX, GLint srcY, GLint srcZ,
    #      GLuint dstName, GLenum dstTarget, GLint dstLevel, GLint dstX,
    #      GLint dstY, GLint dstZ, GLsizei srcWidth, GLsizei srcHeight,
    #      GLsizei srcDepth)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions18glCopyImageSubDataEjjiiiijjiiiii'
        'ii',
        srcName, srcTarget, srcLevel, srcX, srcY, srcZ, dstName, dstTarget,
        dstLevel, dstX, dstY, dstZ, srcWidth, srcHeight, srcDepth,
    )

  @overload(int, int, int, int, object, int)
  def glDebugMessageControl(
      self,
      source: int,
      type: int,
      severity: int,
      count: int,
      ids: object,
      enabled: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glDebugMessageControl(GLenum
    source, GLenum type, GLenum severity, GLsizei count, const GLuint *ids,
    GLboolean enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glDebugMessageControl

    Parameters
    ----------

    source : int
      Passed on as it is.

    type : int
      Passed on as it is.

    severity : int
      Passed on as it is.

    count : int
      Passed on as it is.

    ids : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'count' unsigned
      ints: GL reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is refused where GL
      reads anything.

    enabled : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLExtraFunctions::glDebugMessageControl(GLenum source,
    #      GLenum type, GLenum severity, GLsizei count, const GLuint *ids,
    #      GLboolean enabled)
    ids = self._memoryOf(ids, ctypes.c_uint, False)
    self._memoryHolds(ids, count, 4, 'glDebugMessageControl')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions21glDebugMessageControlEjjjiPKjh',
        source, type, severity, count, ids[0], enabled,
    )

  @overload(int, int, int, int, int, object)
  def glDebugMessageInsert(
      self,
      source: int,
      type: int,
      id: int,
      severity: int,
      length: int,
      buf: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glDebugMessageInsert(GLenum
    source, GLenum type, GLuint id, GLenum severity, GLsizei length, const
    GLchar *buf)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glDebugMessageInsert

    Parameters
    ----------

    source : int
      Passed on as it is.

    type : int
      Passed on as it is.

    id : int
      Passed on as it is.

    severity : int
      Passed on as it is.

    length : int
      Passed on as it is.

    buf : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'length' bytes
      where it is 0 or more, and otherwise a text ending in a zero byte: GL
      reads so many there without a look, and a smaller one is refused. Qt is
      handed where it begins. A str is taken, as its bytes in UTF-8 with a
      zero byte after them. An int is taken as an address and passed on as it
      is, as in C++. None is refused where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLExtraFunctions::glDebugMessageInsert(GLenum source, GLenum
    #      type, GLuint id, GLenum severity, GLsizei length, const GLchar
    #      *buf)
    buf = self._memoryOf(buf, ctypes.c_char, False)
    self._glTextFits(buf, length, 'glDebugMessageInsert')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glDebugMessageInsertEjjjjiPKc',
        source, type, id, severity, length, buf[0],
    )

  @overload(int, object)
  @overload(NoneType, object)
  def glDebugMessageCallback(
      self,
      callback: Optional[int],
      userParam: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLExtraFunctions::glDebugMessageCallback(GLDEBUGPROC callback, const
    void *userParam)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glDebugMessageCallback

    Parameters
    ----------

    callback : Optional[int]
      The address of a 'void (*)(GLenum, GLenum, GLuint, GLenum, GLsizei,
      const GLchar *, const void *)', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    userParam : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLExtraFunctions::glDebugMessageCallback(GLDEBUGPROC
    #      callback, const void *userParam)
    #  OpenGL hands an int back as it is and never reads there.
    userParam = (userParam, None) if isinstance(
        userParam, int) else self._memoryOf(userParam, None, False)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions22glDebugMessageCallbackEPFvjjjjiP'
        'KcPKvES3_',
        self._anAddress(callback), userParam[0],
    )

  @overload(int, int, object, object, object, object, object, object)
  def glGetDebugMessageLog(
      self,
      count: int,
      bufSize: int,
      sources: object,
      types: object,
      ids: object,
      severities: object,
      lengths: object,
      messageLog: object,
  ) -> int:
    """
    Calls Qt's 'GLuint QOpenGLExtraFunctions::glGetDebugMessageLog(GLuint
    count, GLsizei bufSize, GLenum *sources, GLenum *types, GLuint *ids,
    GLenum *severities, GLsizei *lengths, GLchar *messageLog)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetDebugMessageLog

    Parameters
    ----------

    count : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    sources : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least 'count'
      unsigned ints: GL writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is taken: GL
      reads nothing then.

    types : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least 'count'
      unsigned ints: GL writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is taken: GL
      reads nothing then.

    ids : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least 'count'
      unsigned ints: GL writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is taken: GL
      reads nothing then.

    severities : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least 'count'
      unsigned ints: GL writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is taken: GL
      reads nothing then.

    lengths : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least 'count'
      ints: GL writes up to so many there without a look, and a smaller one
      is refused. Qt is handed where it begins. An int is taken as an address
      and passed on as it is, as in C++. None is taken: GL reads nothing
      then.

    messageLog : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'bufSize' bytes: GL writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is taken: GL
      reads nothing then.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  GLuint QOpenGLExtraFunctions::glGetDebugMessageLog(GLuint count,
    #      GLsizei bufSize, GLenum *sources, GLenum *types, GLuint *ids,
    #      GLenum *severities, GLsizei *lengths, GLchar *messageLog)
    sources = self._memoryOf(sources, ctypes.c_uint, True)
    types = self._memoryOf(types, ctypes.c_uint, True)
    ids = self._memoryOf(ids, ctypes.c_uint, True)
    severities = self._memoryOf(severities, ctypes.c_uint, True)
    lengths = self._memoryOf(lengths, ctypes.c_int, True)
    messageLog = self._memoryOf(messageLog, ctypes.c_char, True)
    self._memoryHolds(sources, count, 4, 'glGetDebugMessageLog', True)
    self._memoryHolds(types, count, 4, 'glGetDebugMessageLog', True)
    self._memoryHolds(ids, count, 4, 'glGetDebugMessageLog', True)
    self._memoryHolds(severities, count, 4, 'glGetDebugMessageLog', True)
    self._memoryHolds(lengths, count, 4, 'glGetDebugMessageLog', True)
    self._memoryHolds(messageLog, bufSize, 1, 'glGetDebugMessageLog', True)
    return self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glGetDebugMessageLogEjiPjS0_S0_S'
        '0_PiPc',
        count, bufSize, sources[0], types[0], ids[0], severities[0],
        lengths[0], messageLog[0],
    )

  @overload(int, int, int, object)
  def glPushDebugGroup(
      self,
      source: int,
      id: int,
      length: int,
      message: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glPushDebugGroup(GLenum source,
    GLuint id, GLsizei length, const GLchar *message)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glPushDebugGroup

    Parameters
    ----------

    source : int
      Passed on as it is.

    id : int
      Passed on as it is.

    length : int
      Passed on as it is.

    message : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'length' bytes
      where it is 0 or more, and otherwise a text ending in a zero byte: GL
      reads so many there without a look, and a smaller one is refused. Qt is
      handed where it begins. A str is taken, as its bytes in UTF-8 with a
      zero byte after them. An int is taken as an address and passed on as it
      is, as in C++. None is refused where GL reads anything.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLExtraFunctions::glPushDebugGroup(GLenum source, GLuint id,
    #      GLsizei length, const GLchar *message)
    message = self._memoryOf(message, ctypes.c_char, False)
    self._glTextFits(message, length, 'glPushDebugGroup')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions16glPushDebugGroupEjjiPKc',
        source, id, length, message[0],
    )

  def glPopDebugGroup(self) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glPopDebugGroup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glPopDebugGroup
    """
    #  void QOpenGLExtraFunctions::glPopDebugGroup()
    self.uglySide.call('ritual_ZN21QOpenGLExtraFunctions15glPopDebugGroupEv')

  @overload(int, int, int, object)
  def glObjectLabel(
      self,
      identifier: int,
      name: int,
      length: int,
      label: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glObjectLabel(GLenum identifier,
    GLuint name, GLsizei length, const GLchar *label)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glObjectLabel

    Parameters
    ----------

    identifier : int
      Passed on as it is.

    name : int
      Passed on as it is.

    length : int
      Passed on as it is.

    label : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'length' bytes
      where it is 0 or more, and otherwise a text ending in a zero byte: GL
      reads so many there without a look, and a smaller one is refused. Qt is
      handed where it begins. A str is taken, as its bytes in UTF-8 with a
      zero byte after them. An int is taken as an address and passed on as it
      is, as in C++. None is taken: GL reads nothing then.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLExtraFunctions::glObjectLabel(GLenum identifier, GLuint
    #      name, GLsizei length, const GLchar *label)
    label = self._memoryOf(label, ctypes.c_char, False)
    self._glTextFits(label, length, 'glObjectLabel', True)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions13glObjectLabelEjjiPKc',
        identifier, name, length, label[0],
    )

  @overload(int, int, int, object)
  def glGetObjectLabel(
      self,
      identifier: int,
      name: int,
      bufSize: int,
      label: object,
  ) -> int:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetObjectLabel(GLenum
    identifier, GLuint name, GLsizei bufSize, GLsizei *length, GLchar
    *label)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetObjectLabel

    Parameters
    ----------

    identifier : int
      Passed on as it is.

    name : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    label : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'bufSize' bytes: GL writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is taken: GL
      reads nothing then.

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
    #  void QOpenGLExtraFunctions::glGetObjectLabel(GLenum identifier, GLuint
    #      name, GLsizei bufSize, GLsizei *length, GLchar *label)
    label = self._memoryOf(label, ctypes.c_char, True)
    self._memoryHolds(label, bufSize, 1, 'glGetObjectLabel', True)
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions16glGetObjectLabelEjjiPiPc',
        identifier, name, bufSize, ctypes.addressof(length), label[0],
    )
    return length.value

  @overload(object, int, object)
  def glObjectPtrLabel(
      self,
      ptr: object,
      length: int,
      label: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glObjectPtrLabel(const void *ptr,
    GLsizei length, const GLchar *label)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glObjectPtrLabel

    Parameters
    ----------

    ptr : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    length : int
      Passed on as it is.

    label : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'length' bytes
      where it is 0 or more, and otherwise a text ending in a zero byte: GL
      reads so many there without a look, and a smaller one is refused. Qt is
      handed where it begins. A str is taken, as its bytes in UTF-8 with a
      zero byte after them. An int is taken as an address and passed on as it
      is, as in C++. None is taken: GL reads nothing then.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLExtraFunctions::glObjectPtrLabel(const void *ptr, GLsizei
    #      length, const GLchar *label)
    ptr = self._memoryOf(ptr, None, False)
    label = self._memoryOf(label, ctypes.c_char, False)
    self._glTextFits(label, length, 'glObjectPtrLabel', True)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions16glObjectPtrLabelEPKviPKc',
        ptr[0], length, label[0],
    )

  @overload(object, int, object)
  def glGetObjectPtrLabel(
      self,
      ptr: object,
      bufSize: int,
      label: object,
  ) -> int:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetObjectPtrLabel(const void
    *ptr, GLsizei bufSize, GLsizei *length, GLchar *label)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetObjectPtrLabel

    Parameters
    ----------

    ptr : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    bufSize : int
      Passed on as it is.

    label : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'bufSize' bytes: GL writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is taken: GL
      reads nothing then.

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
    #  void QOpenGLExtraFunctions::glGetObjectPtrLabel(const void *ptr,
    #      GLsizei bufSize, GLsizei *length, GLchar *label)
    ptr = self._memoryOf(ptr, None, False)
    label = self._memoryOf(label, ctypes.c_char, True)
    self._memoryHolds(label, bufSize, 1, 'glGetObjectPtrLabel', True)
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glGetObjectPtrLabelEPKviPiPc',
        ptr[0], bufSize, ctypes.addressof(length), label[0],
    )
    return length.value

  @overload(int, object)
  def glGetPointerv(self, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetPointerv(GLenum pname, void
    **params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetPointerv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : object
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
    #  void QOpenGLExtraFunctions::glGetPointerv(GLenum pname, void **params)
    params = self._memoryOf(params, ctypes.c_void_p, True)
    self._memoryHolds(
        params, 1, ctypes.sizeof(ctypes.c_void_p), 'glGetPointerv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions13glGetPointervEjPPv',
        pname, params[0],
    )

  @overload(int, int)
  def glEnablei(self, target: int, index: int) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glEnablei(GLenum target, GLuint
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glEnablei

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glEnablei(GLenum target, GLuint index)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions9glEnableiEjj', target, index,
    )

  @overload(int, int)
  def glDisablei(self, target: int, index: int) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glDisablei(GLenum target, GLuint
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glDisablei

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glDisablei(GLenum target, GLuint index)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions10glDisableiEjj', target, index,
    )

  @overload(int, int)
  def glBlendEquationi(self, buf: int, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glBlendEquationi(GLuint buf,
    GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glBlendEquationi

    Parameters
    ----------

    buf : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glBlendEquationi(GLuint buf, GLenum mode)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions16glBlendEquationiEjj', buf, mode,
    )

  @overload(int, int, int)
  def glBlendEquationSeparatei(
      self,
      buf: int,
      modeRGB: int,
      modeAlpha: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glBlendEquationSeparatei(GLuint
    buf, GLenum modeRGB, GLenum modeAlpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    buf : int
      Passed on as it is.

    modeRGB : int
      Passed on as it is.

    modeAlpha : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glBlendEquationSeparatei(GLuint buf,
    #      GLenum modeRGB, GLenum modeAlpha)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions24glBlendEquationSeparateiEjjj',
        buf, modeRGB, modeAlpha,
    )

  @overload(int, int, int)
  def glBlendFunci(self, buf: int, src: int, dst: int) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glBlendFunci(GLuint buf, GLenum
    src, GLenum dst)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glBlendFunci

    Parameters
    ----------

    buf : int
      Passed on as it is.

    src : int
      Passed on as it is.

    dst : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glBlendFunci(GLuint buf, GLenum src,
    #      GLenum dst)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions12glBlendFunciEjjj', buf, src, dst,
    )

  @overload(int, int, int, int, int)
  def glBlendFuncSeparatei(
      self,
      buf: int,
      srcRGB: int,
      dstRGB: int,
      srcAlpha: int,
      dstAlpha: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glBlendFuncSeparatei(GLuint buf,
    GLenum srcRGB, GLenum dstRGB, GLenum srcAlpha, GLenum dstAlpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glBlendFuncSeparatei

    Parameters
    ----------

    buf : int
      Passed on as it is.

    srcRGB : int
      Passed on as it is.

    dstRGB : int
      Passed on as it is.

    srcAlpha : int
      Passed on as it is.

    dstAlpha : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glBlendFuncSeparatei(GLuint buf, GLenum
    #      srcRGB, GLenum dstRGB, GLenum srcAlpha, GLenum dstAlpha)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glBlendFuncSeparateiEjjjjj',
        buf, srcRGB, dstRGB, srcAlpha, dstAlpha,
    )

  @overload(int, int, int, int, int)
  def glColorMaski(self, index: int, r: int, g: int, b: int, a: int) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glColorMaski(GLuint index,
    GLboolean r, GLboolean g, GLboolean b, GLboolean a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glColorMaski

    Parameters
    ----------

    index : int
      Passed on as it is.

    r : int
      Passed on as it is.

    g : int
      Passed on as it is.

    b : int
      Passed on as it is.

    a : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glColorMaski(GLuint index, GLboolean r,
    #      GLboolean g, GLboolean b, GLboolean a)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions12glColorMaskiEjhhhh',
        index, r, g, b, a,
    )

  @overload(int, int)
  def glIsEnabledi(self, target: int, index: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLExtraFunctions::glIsEnabledi(GLenum target,
    GLuint index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glIsEnabledi

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLExtraFunctions::glIsEnabledi(GLenum target, GLuint
    #      index)
    return self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions12glIsEnablediEjj', target, index,
    )

  @overload(int, int, int, object, int)
  def glDrawElementsBaseVertex(
      self,
      mode: int,
      count: int,
      type: int,
      indices: object,
      basevertex: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glDrawElementsBaseVertex(GLenum
    mode, GLsizei count, GLenum type, const void *indices, GLint
    basevertex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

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

    basevertex : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLExtraFunctions::glDrawElementsBaseVertex(GLenum mode,
    #      GLsizei count, GLenum type, const void *indices, GLint basevertex)
    indices = self._memoryOf(indices, None, False)
    if self._glUnbound(indices, 'glDrawElementsBaseVertex', 0x8895):
      self._memoryHolds(
          indices, count, self._glIndexBytes(type),
          'glDrawElementsBaseVertex')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions24glDrawElementsBaseVertexEjijPKvi',
        mode, count, type, indices[0], basevertex,
    )

  @overload(int, int, int, int, int, object, int)
  def glDrawRangeElementsBaseVertex(
      self,
      mode: int,
      start: int,
      end: int,
      count: int,
      type: int,
      indices: object,
      basevertex: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLExtraFunctions::glDrawRangeElementsBaseVertex(GLenum mode, GLuint
    start, GLuint end, GLsizei count, GLenum type, const void *indices, GLint
    basevertex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    start : int
      Passed on as it is.

    end : int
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

    basevertex : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLExtraFunctions::glDrawRangeElementsBaseVertex(GLenum mode,
    #      GLuint start, GLuint end, GLsizei count, GLenum type, const void
    #      *indices, GLint basevertex)
    indices = self._memoryOf(indices, None, False)
    if self._glUnbound(indices, 'glDrawRangeElementsBaseVertex', 0x8895):
      self._memoryHolds(
          indices, count, self._glIndexBytes(type),
          'glDrawRangeElementsBaseVertex')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions29glDrawRangeElementsBaseVertexEjj'
        'jijPKvi',
        mode, start, end, count, type, indices[0], basevertex,
    )

  @overload(int, int, int, object, int, int)
  def glDrawElementsInstancedBaseVertex(
      self,
      mode: int,
      count: int,
      type: int,
      indices: object,
      instancecount: int,
      basevertex: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLExtraFunctions::glDrawElementsInstancedBaseVertex(GLenum mode,
    GLsizei count, GLenum type, const void *indices, GLsizei instancecount,
    GLint basevertex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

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

    instancecount : int
      Passed on as it is.

    basevertex : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLExtraFunctions::glDrawElementsInstancedBaseVertex(GLenum
    #      mode, GLsizei count, GLenum type, const void *indices, GLsizei
    #      instancecount, GLint basevertex)
    indices = self._memoryOf(indices, None, False)
    if self._glUnbound(indices, 'glDrawElementsInstancedBaseVertex', 0x8895):
      self._memoryHolds(
          indices, count, self._glIndexBytes(type),
          'glDrawElementsInstancedBaseVertex')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions33glDrawElementsInstancedBaseVerte'
        'xEjijPKvii',
        mode, count, type, indices[0], instancecount, basevertex,
    )

  @overload(int, int, int, int)
  def glFramebufferTexture(
      self,
      target: int,
      attachment: int,
      texture: int,
      level: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glFramebufferTexture(GLenum
    target, GLenum attachment, GLuint texture, GLint level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glFramebufferTexture

    Parameters
    ----------

    target : int
      Passed on as it is.

    attachment : int
      Passed on as it is.

    texture : int
      Passed on as it is.

    level : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glFramebufferTexture(GLenum target, GLenum
    #      attachment, GLuint texture, GLint level)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glFramebufferTextureEjjji',
        target, attachment, texture, level,
    )

  @overload(float, float, float, float, float, float, float, float)
  def glPrimitiveBoundingBox(
      self,
      minX: float,
      minY: float,
      minZ: float,
      minW: float,
      maxX: float,
      maxY: float,
      maxZ: float,
      maxW: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glPrimitiveBoundingBox(GLfloat
    minX, GLfloat minY, GLfloat minZ, GLfloat minW, GLfloat maxX, GLfloat
    maxY, GLfloat maxZ, GLfloat maxW)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glPrimitiveBoundingBox

    Parameters
    ----------

    minX : float
      Passed on as it is.

    minY : float
      Passed on as it is.

    minZ : float
      Passed on as it is.

    minW : float
      Passed on as it is.

    maxX : float
      Passed on as it is.

    maxY : float
      Passed on as it is.

    maxZ : float
      Passed on as it is.

    maxW : float
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glPrimitiveBoundingBox(GLfloat minX,
    #      GLfloat minY, GLfloat minZ, GLfloat minW, GLfloat maxX, GLfloat
    #      maxY, GLfloat maxZ, GLfloat maxW)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions22glPrimitiveBoundingBoxEffffffff',
        minX, minY, minZ, minW, maxX, maxY, maxZ, maxW,
    )

  def glGetGraphicsResetStatus(self) -> int:
    """
    Calls Qt's 'GLenum QOpenGLExtraFunctions::glGetGraphicsResetStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html
    """
    #  GLenum QOpenGLExtraFunctions::glGetGraphicsResetStatus()
    return self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions24glGetGraphicsResetStatusEv',
    )

  @overload(int, int, int, int, int, int, int, object)
  def glReadnPixels(
      self,
      x: int,
      y: int,
      width: int,
      height: int,
      format: int,
      type: int,
      bufSize: int,
      data: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glReadnPixels(GLint x, GLint y,
    GLsizei width, GLsizei height, GLenum format, GLenum type, GLsizei
    bufSize, void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glReadnPixels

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

    bufSize : int
      Passed on as it is.

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'bufSize' bytes: GL writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is refused where
      GL writes anything. Where a pixel pack buffer is bound, GL takes an
      offset into it instead: an int, or None for 0, and memory is refused.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLExtraFunctions::glReadnPixels(GLint x, GLint y, GLsizei
    #      width, GLsizei height, GLenum format, GLenum type, GLsizei
    #      bufSize, void *data)
    data = self._memoryOf(data, None, True)
    if self._glUnbound(data, 'glReadnPixels', 0x88ED):
      self._memoryHolds(data, bufSize, 1, 'glReadnPixels')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions13glReadnPixelsEiiiijjiPv',
        x, y, width, height, format, type, bufSize, data[0],
    )

  @overload(int, int, int, object)
  def glGetnUniformfv(
      self,
      program: int,
      location: int,
      bufSize: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetnUniformfv(GLuint program,
    GLint location, GLsizei bufSize, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetnUniformfv

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'bufSize' bytes: GL writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is refused where
      GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLExtraFunctions::glGetnUniformfv(GLuint program, GLint
    #      location, GLsizei bufSize, GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, True)
    self._memoryHolds(params, bufSize, 1, 'glGetnUniformfv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions15glGetnUniformfvEjiiPf',
        program, location, bufSize, params[0],
    )

  @overload(int, int, int, object)
  def glGetnUniformiv(
      self,
      program: int,
      location: int,
      bufSize: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetnUniformiv(GLuint program,
    GLint location, GLsizei bufSize, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetnUniformiv

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'bufSize' bytes: GL writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is refused where
      GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLExtraFunctions::glGetnUniformiv(GLuint program, GLint
    #      location, GLsizei bufSize, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(params, bufSize, 1, 'glGetnUniformiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions15glGetnUniformivEjiiPi',
        program, location, bufSize, params[0],
    )

  @overload(int, int, int, object)
  def glGetnUniformuiv(
      self,
      program: int,
      location: int,
      bufSize: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetnUniformuiv(GLuint program,
    GLint location, GLsizei bufSize, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetnUniformuiv

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'bufSize' bytes: GL writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is refused where
      GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLExtraFunctions::glGetnUniformuiv(GLuint program, GLint
    #      location, GLsizei bufSize, GLuint *params)
    params = self._memoryOf(params, ctypes.c_uint, True)
    self._memoryHolds(params, bufSize, 1, 'glGetnUniformuiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions16glGetnUniformuivEjiiPj',
        program, location, bufSize, params[0],
    )

  @overload(float)
  def glMinSampleShading(self, value: float) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glMinSampleShading(GLfloat
    value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glMinSampleShading

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glMinSampleShading(GLfloat value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions18glMinSampleShadingEf', value,
    )

  @overload(int, int)
  def glPatchParameteri(self, pname: int, value: int) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glPatchParameteri(GLenum pname,
    GLint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glPatchParameteri

    Parameters
    ----------

    pname : int
      Passed on as it is.

    value : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glPatchParameteri(GLenum pname, GLint
    #      value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions17glPatchParameteriEji',
        pname, value,
    )

  @overload(int, int, object)
  def glTexParameterIiv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glTexParameterIiv(GLenum target,
    GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glTexParameterIiv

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
    #  void QOpenGLExtraFunctions::glTexParameterIiv(GLenum target, GLenum
    #      pname, const GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self._memoryHolds(
        params, self._glCount('texparameter', pname), 4, 'glTexParameterIiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions17glTexParameterIivEjjPKi',
        target, pname, params[0],
    )

  @overload(int, int, object)
  def glTexParameterIuiv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glTexParameterIuiv(GLenum target,
    GLenum pname, const GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glTexParameterIuiv

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least as many unsigned
      ints as GL takes for the value of 'pname' (measured for each value GL's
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
    #  void QOpenGLExtraFunctions::glTexParameterIuiv(GLenum target, GLenum
    #      pname, const GLuint *params)
    params = self._memoryOf(params, ctypes.c_uint, False)
    self._memoryHolds(
        params, self._glCount('texparameter', pname), 4,
        'glTexParameterIuiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions18glTexParameterIuivEjjPKj',
        target, pname, params[0],
    )

  @overload(int, int, object)
  def glGetTexParameterIiv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetTexParameterIiv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetTexParameterIiv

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
    #  void QOpenGLExtraFunctions::glGetTexParameterIiv(GLenum target, GLenum
    #      pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('texparameter', pname), 4,
        'glGetTexParameterIiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glGetTexParameterIivEjjPi',
        target, pname, params[0],
    )

  @overload(int, int, object)
  def glGetTexParameterIuiv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetTexParameterIuiv(GLenum
    target, GLenum pname, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetTexParameterIuiv

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      unsigned ints as GL takes for the value of 'pname' (measured for each
      value GL's headers name; 4 for one they do not): GL writes up to so
      many there without a look, and a smaller one is refused. Qt is handed
      where it begins. An int is taken as an address and passed on as it is,
      as in C++. None is refused where GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLExtraFunctions::glGetTexParameterIuiv(GLenum target,
    #      GLenum pname, GLuint *params)
    params = self._memoryOf(params, ctypes.c_uint, True)
    self._memoryHolds(
        params, self._glCount('texparameter', pname), 4,
        'glGetTexParameterIuiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions21glGetTexParameterIuivEjjPj',
        target, pname, params[0],
    )

  @overload(int, int, object)
  def glSamplerParameterIiv(
      self,
      sampler: int,
      pname: int,
      param: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glSamplerParameterIiv(GLuint
    sampler, GLenum pname, const GLint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glSamplerParameterIiv

    Parameters
    ----------

    sampler : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : object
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
    #  void QOpenGLExtraFunctions::glSamplerParameterIiv(GLuint sampler,
    #      GLenum pname, const GLint *param)
    param = self._memoryOf(param, ctypes.c_int, False)
    self._memoryHolds(
        param, self._glCount('sampler', pname), 4, 'glSamplerParameterIiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions21glSamplerParameterIivEjjPKi',
        sampler, pname, param[0],
    )

  @overload(int, int, object)
  def glSamplerParameterIuiv(
      self,
      sampler: int,
      pname: int,
      param: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glSamplerParameterIuiv(GLuint
    sampler, GLenum pname, const GLuint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glSamplerParameterIuiv

    Parameters
    ----------

    sampler : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least as many unsigned
      ints as GL takes for the value of 'pname' (measured for each value GL's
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
    #  void QOpenGLExtraFunctions::glSamplerParameterIuiv(GLuint sampler,
    #      GLenum pname, const GLuint *param)
    param = self._memoryOf(param, ctypes.c_uint, False)
    self._memoryHolds(
        param, self._glCount('sampler', pname), 4, 'glSamplerParameterIuiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions22glSamplerParameterIuivEjjPKj',
        sampler, pname, param[0],
    )

  @overload(int, int, object)
  def glGetSamplerParameterIiv(
      self,
      sampler: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetSamplerParameterIiv(GLuint
    sampler, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    sampler : int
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
    #  void QOpenGLExtraFunctions::glGetSamplerParameterIiv(GLuint sampler,
    #      GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('sampler', pname), 4,
        'glGetSamplerParameterIiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions24glGetSamplerParameterIivEjjPi',
        sampler, pname, params[0],
    )

  @overload(int, int, object)
  def glGetSamplerParameterIuiv(
      self,
      sampler: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetSamplerParameterIuiv(GLuint
    sampler, GLenum pname, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    sampler : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      unsigned ints as GL takes for the value of 'pname' (measured for each
      value GL's headers name; 4 for one they do not): GL writes up to so
      many there without a look, and a smaller one is refused. Qt is handed
      where it begins. An int is taken as an address and passed on as it is,
      as in C++. None is refused where GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLExtraFunctions::glGetSamplerParameterIuiv(GLuint sampler,
    #      GLenum pname, GLuint *params)
    params = self._memoryOf(params, ctypes.c_uint, True)
    self._memoryHolds(
        params, self._glCount('sampler', pname), 4,
        'glGetSamplerParameterIuiv')
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions25glGetSamplerParameterIuivEjjPj',
        sampler, pname, params[0],
    )

  @overload(int, int, int)
  def glTexBuffer(
      self,
      target: int,
      internalformat: int,
      buffer: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glTexBuffer(GLenum target, GLenum
    internalformat, GLuint buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glTexBuffer

    Parameters
    ----------

    target : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    buffer : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glTexBuffer(GLenum target, GLenum
    #      internalformat, GLuint buffer)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions11glTexBufferEjjj',
        target, internalformat, buffer,
    )

  @overload(int, int, int, int, int)
  def glTexBufferRange(
      self,
      target: int,
      internalformat: int,
      buffer: int,
      offset: int,
      size: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glTexBufferRange(GLenum target,
    GLenum internalformat, GLuint buffer, GLintptr offset, GLsizeiptr size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glTexBufferRange

    Parameters
    ----------

    target : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    buffer : int
      Passed on as it is.

    offset : int
      Passed on as it is.

    size : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glTexBufferRange(GLenum target, GLenum
    #      internalformat, GLuint buffer, GLintptr offset, GLsizeiptr size)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions16glTexBufferRangeEjjjll',
        target, internalformat, buffer, offset, size,
    )

  @overload(int, int, int, int, int, int, int)
  def glTexStorage3DMultisample(
      self,
      target: int,
      samples: int,
      internalformat: int,
      width: int,
      height: int,
      depth: int,
      fixedsamplelocations: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glTexStorage3DMultisample(GLenum
    target, GLsizei samples, GLenum internalformat, GLsizei width, GLsizei
    height, GLsizei depth, GLboolean fixedsamplelocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    samples : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.

    fixedsamplelocations : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glTexStorage3DMultisample(GLenum target,
    #      GLsizei samples, GLenum internalformat, GLsizei width, GLsizei
    #      height, GLsizei depth, GLboolean fixedsamplelocations)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions25glTexStorage3DMultisampleEjijiii'
        'h',
        target, samples, internalformat, width, height, depth,
        fixedsamplelocations,
    )
