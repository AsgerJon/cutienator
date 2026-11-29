"""
QOpenGLExtraFunctions binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qopenglextrafunctions.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QOpenGLFunctions

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from . import QOpenGLContext, QOpenGLExtraFunctionsPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpenGLContext = WAIT['QOpenGLContext']
  QOpenGLExtraFunctionsPrivate = WAIT['QOpenGLExtraFunctionsPrivate']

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
  Python can call so far, 174 names in all: 'd_func', 'glReadBuffer',
  'glCopyTexSubImage3D', 'glGenQueries', 'glDeleteQueries', 'glIsQuery',
  'glBeginQuery', 'glEndQuery', 'glGetQueryiv', 'glGetQueryObjectuiv',
  'glUnmapBuffer', 'glDrawBuffers', 'glUniformMatrix2x3fv',
  'glUniformMatrix3x2fv', 'glUniformMatrix2x4fv', 'glUniformMatrix4x2fv',
  'glUniformMatrix3x4fv', 'glUniformMatrix4x3fv', 'glBlitFramebuffer',
  'glRenderbufferStorageMultisample', 'glFramebufferTextureLayer',
  'glFlushMappedBufferRange', 'glBindVertexArray', 'glDeleteVertexArrays',
  'glGenVertexArrays', 'glIsVertexArray', 'glGetIntegeri_v',
  'glBeginTransformFeedback', 'glEndTransformFeedback', 'glBindBufferRange',
  'glBindBufferBase', 'glGetVertexAttribIiv', 'glGetVertexAttribIuiv',
  'glVertexAttribI4i', 'glVertexAttribI4ui', 'glVertexAttribI4iv',
  'glVertexAttribI4uiv', 'glGetUniformuiv', 'glUniform1ui', 'glUniform2ui',
  'glUniform3ui', 'glUniform4ui', 'glUniform1uiv', 'glUniform2uiv',
  'glUniform3uiv', 'glUniform4uiv', 'glClearBufferiv', 'glClearBufferuiv',
  'glClearBufferfv', 'glClearBufferfi', 'glCopyBufferSubData',
  'glGetActiveUniformsiv', 'glGetActiveUniformBlockiv',
  'glUniformBlockBinding', 'glDrawArraysInstanced', 'glGetInteger64v',
  'glGetInteger64i_v', 'glGetBufferParameteri64v', 'glGenSamplers',
  'glDeleteSamplers', 'glIsSampler', 'glBindSampler', 'glSamplerParameteri',
  'glSamplerParameteriv', 'glSamplerParameterf', 'glSamplerParameterfv',
  'glGetSamplerParameteriv', 'glGetSamplerParameterfv',
  'glVertexAttribDivisor', 'glBindTransformFeedback',
  'glDeleteTransformFeedbacks', 'glGenTransformFeedbacks',
  'glIsTransformFeedback', 'glPauseTransformFeedback',
  'glResumeTransformFeedback', 'glProgramParameteri',
  'glInvalidateFramebuffer', 'glInvalidateSubFramebuffer', 'glTexStorage2D',
  'glTexStorage3D', 'glGetInternalformativ', 'glDispatchCompute',
  'glDispatchComputeIndirect', 'glFramebufferParameteri',
  'glGetFramebufferParameteriv', 'glGetProgramInterfaceiv',
  'glGetProgramResourceiv', 'glUseProgramStages', 'glActiveShaderProgram',
  'glBindProgramPipeline', 'glDeleteProgramPipelines',
  'glGenProgramPipelines', 'glIsProgramPipeline', 'glGetProgramPipelineiv',
  'glProgramUniform1i', 'glProgramUniform2i', 'glProgramUniform3i',
  'glProgramUniform4i', 'glProgramUniform1ui', 'glProgramUniform2ui',
  'glProgramUniform3ui', 'glProgramUniform4ui', 'glProgramUniform1f',
  'glProgramUniform2f', 'glProgramUniform3f', 'glProgramUniform4f',
  'glProgramUniform1iv', 'glProgramUniform2iv', 'glProgramUniform3iv',
  'glProgramUniform4iv', 'glProgramUniform1uiv', 'glProgramUniform2uiv',
  'glProgramUniform3uiv', 'glProgramUniform4uiv', 'glProgramUniform1fv',
  'glProgramUniform2fv', 'glProgramUniform3fv', 'glProgramUniform4fv',
  'glProgramUniformMatrix2fv', 'glProgramUniformMatrix3fv',
  'glProgramUniformMatrix4fv', 'glProgramUniformMatrix2x3fv',
  'glProgramUniformMatrix3x2fv', 'glProgramUniformMatrix2x4fv',
  'glProgramUniformMatrix4x2fv', 'glProgramUniformMatrix3x4fv',
  'glProgramUniformMatrix4x3fv', 'glValidateProgramPipeline',
  'glBindImageTexture', 'glGetBooleani_v', 'glMemoryBarrier',
  'glMemoryBarrierByRegion', 'glTexStorage2DMultisample',
  'glGetMultisamplefv', 'glSampleMaski', 'glGetTexLevelParameteriv',
  'glGetTexLevelParameterfv', 'glBindVertexBuffer', 'glVertexAttribFormat',
  'glVertexAttribIFormat', 'glVertexAttribBinding', 'glVertexBindingDivisor',
  'glBlendBarrier', 'glCopyImageSubData', 'glDebugMessageControl',
  'glPopDebugGroup', 'glEnablei', 'glDisablei', 'glBlendEquationi',
  'glBlendEquationSeparatei', 'glBlendFunci', 'glBlendFuncSeparatei',
  'glColorMaski', 'glIsEnabledi', 'glFramebufferTexture',
  'glPrimitiveBoundingBox', 'glGetGraphicsResetStatus', 'glGetnUniformfv',
  'glGetnUniformiv', 'glGetnUniformuiv', 'glMinSampleShading',
  'glPatchParameteri', 'glTexParameterIiv', 'glTexParameterIuiv',
  'glGetTexParameterIiv', 'glGetTexParameterIuiv', 'glSamplerParameterIiv',
  'glSamplerParameterIuiv', 'glGetSamplerParameterIiv',
  'glGetSamplerParameterIuiv', 'glTexBuffer', 'glTexBufferRange',
  'glTexStorage3DMultisample', 'isInitialized'. It can be made from Python,
  in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QOpenGLExtraFunctionsPrivate *QOpenGLExtraFunctions::d_func()
    const': takes in Python what 'QOpenGLExtraFunctionsPrivate
    *QOpenGLExtraFunctions::d_func()' takes.
  - Qt's 'QOpenGLExtraFunctions::~QOpenGLExtraFunctions()': the destructor:
    Python removes its C++ QOpenGLExtraFunctions by it, and has no other use
    for it.
  - Qt's 'void QOpenGLExtraFunctions::glDrawRangeElements(GLenum mode, GLuint
    start, GLuint end, GLsizei count, GLenum type, const void *indices)':
    names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLExtraFunctions::glTexImage3D(GLenum target, GLint
    level, GLint internalformat, GLsizei width, GLsizei height, GLsizei
    depth, GLint border, GLenum format, GLenum type, const void *pixels)':
    names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLExtraFunctions::glTexSubImage3D(GLenum target, GLint
    level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei width,
    GLsizei height, GLsizei depth, GLenum format, GLenum type, const void
    *pixels)': names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLExtraFunctions::glCompressedTexImage3D(GLenum target,
    GLint level, GLenum internalformat, GLsizei width, GLsizei height,
    GLsizei depth, GLint border, GLsizei imageSize, const void *data)': names
    'void', which has no cute class yet.
  - Qt's 'void QOpenGLExtraFunctions::glCompressedTexSubImage3D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei
    width, GLsizei height, GLsizei depth, GLenum format, GLsizei imageSize,
    const void *data)': names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLExtraFunctions::glGetBufferPointerv(GLenum target,
    GLenum pname, void **params)': takes a type Python has no way to hand
    over yet.
  - Qt's 'void *QOpenGLExtraFunctions::glMapBufferRange(GLenum target,
    GLintptr offset, GLsizeiptr length, GLbitfield access)': gives 'void',
    which has no cute class yet.
  - Qt's 'void QOpenGLExtraFunctions::glTransformFeedbackVaryings(GLuint
    program, GLsizei count, const GLchar *const *varyings, GLenum
    bufferMode)': names 'GLchar *const', which has no cute class yet.
  - Qt's 'void QOpenGLExtraFunctions::glGetTransformFeedbackVarying(GLuint
    program, GLuint index, GLsizei bufSize, GLsizei *length, GLsizei *size,
    GLenum *type, GLchar *name)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
  - Qt's 'void QOpenGLExtraFunctions::glVertexAttribIPointer(GLuint index,
    GLint size, GLenum type, GLsizei stride, const void *pointer)': names
    'void', which has no cute class yet.
  - Qt's 'GLint QOpenGLExtraFunctions::glGetFragDataLocation(GLuint program,
    const GLchar *name)': takes the address of numbers, 'GLchar', whose size
    is not the same on every system.
  - Qt's 'const GLubyte *QOpenGLExtraFunctions::glGetStringi(GLenum name,
    GLuint index)': gives 'unsigned char', which has no cute class yet.
  - Qt's 'void QOpenGLExtraFunctions::glGetUniformIndices(GLuint program,
    GLsizei uniformCount, const GLchar *const *uniformNames, GLuint
    *uniformIndices)': names 'GLchar *const', which has no cute class yet.
  - Qt's 'GLuint QOpenGLExtraFunctions::glGetUniformBlockIndex(GLuint
    program, const GLchar *uniformBlockName)': takes the address of numbers,
    'GLchar', whose size is not the same on every system.
  - Qt's 'void QOpenGLExtraFunctions::glGetActiveUniformBlockName(GLuint
    program, GLuint uniformBlockIndex, GLsizei bufSize, GLsizei *length,
    GLchar *uniformBlockName)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
  - Qt's 'void QOpenGLExtraFunctions::glDrawElementsInstanced(GLenum mode,
    GLsizei count, GLenum type, const void *indices, GLsizei instancecount)':
    names 'void', which has no cute class yet.
  - Qt's 'GLsync QOpenGLExtraFunctions::glFenceSync(GLenum condition,
    GLbitfield flags)': gives a type Python has no way to take yet.
  - Qt's 'GLboolean QOpenGLExtraFunctions::glIsSync(GLsync sync)': names
    'struct __GLsync', which has no cute class yet.
  - Qt's 'void QOpenGLExtraFunctions::glDeleteSync(GLsync sync)': names
    'struct __GLsync', which has no cute class yet.
  - Qt's 'GLenum QOpenGLExtraFunctions::glClientWaitSync(GLsync sync,
    GLbitfield flags, GLuint64 timeout)': names 'struct __GLsync', which has
    no cute class yet.
  - Qt's 'void QOpenGLExtraFunctions::glWaitSync(GLsync sync, GLbitfield
    flags, GLuint64 timeout)': names 'struct __GLsync', which has no cute
    class yet.
  - Qt's 'void QOpenGLExtraFunctions::glGetSynciv(GLsync sync, GLenum pname,
    GLsizei bufSize, GLsizei *length, GLint *values)': names 'struct
    __GLsync', which has no cute class yet.
  - Qt's 'void QOpenGLExtraFunctions::glGetProgramBinary(GLuint program,
    GLsizei bufSize, GLsizei *length, GLenum *binaryFormat, void *binary)':
    names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLExtraFunctions::glProgramBinary(GLuint program, GLenum
    binaryFormat, const void *binary, GLsizei length)': names 'void', which
    has no cute class yet.
  - Qt's 'void QOpenGLExtraFunctions::glDrawArraysIndirect(GLenum mode, const
    void *indirect)': names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLExtraFunctions::glDrawElementsIndirect(GLenum mode,
    GLenum type, const void *indirect)': names 'void', which has no cute
    class yet.
  - Qt's 'GLuint QOpenGLExtraFunctions::glGetProgramResourceIndex(GLuint
    program, GLenum programInterface, const GLchar *name)': takes the address
    of numbers, 'GLchar', whose size is not the same on every system.
  - Qt's 'void QOpenGLExtraFunctions::glGetProgramResourceName(GLuint
    program, GLenum programInterface, GLuint index, GLsizei bufSize, GLsizei
    *length, GLchar *name)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
  - Qt's 'GLint QOpenGLExtraFunctions::glGetProgramResourceLocation(GLuint
    program, GLenum programInterface, const GLchar *name)': takes the address
    of numbers, 'GLchar', whose size is not the same on every system.
  - Qt's 'GLuint QOpenGLExtraFunctions::glCreateShaderProgramv(GLenum type,
    GLsizei count, const GLchar *const *strings)': names 'GLchar *const',
    which has no cute class yet.
  - Qt's 'void QOpenGLExtraFunctions::glGetProgramPipelineInfoLog(GLuint
    pipeline, GLsizei bufSize, GLsizei *length, GLchar *infoLog)': takes the
    address of numbers Qt writes, 'GLchar', and Python cannot know how many
    Qt writes there.
  - Qt's 'void QOpenGLExtraFunctions::glDebugMessageInsert(GLenum source,
    GLenum type, GLuint id, GLenum severity, GLsizei length, const GLchar
    *buf)': takes the address of numbers, 'GLchar', whose size is not the
    same on every system.
  - Qt's 'void QOpenGLExtraFunctions::glDebugMessageCallback(GLDEBUGPROC
    callback, const void *userParam)': takes a type Python has no way to hand
    over yet.
  - Qt's 'GLuint QOpenGLExtraFunctions::glGetDebugMessageLog(GLuint count,
    GLsizei bufSize, GLenum *sources, GLenum *types, GLuint *ids, GLenum
    *severities, GLsizei *lengths, GLchar *messageLog)': takes the address of
    numbers Qt writes, 'GLchar', and Python cannot know how many Qt writes
    there.
  - Qt's 'void QOpenGLExtraFunctions::glPushDebugGroup(GLenum source, GLuint
    id, GLsizei length, const GLchar *message)': takes the address of
    numbers, 'GLchar', whose size is not the same on every system.
  - Qt's 'void QOpenGLExtraFunctions::glObjectLabel(GLenum identifier, GLuint
    name, GLsizei length, const GLchar *label)': takes the address of
    numbers, 'GLchar', whose size is not the same on every system.
  - Qt's 'void QOpenGLExtraFunctions::glGetObjectLabel(GLenum identifier,
    GLuint name, GLsizei bufSize, GLsizei *length, GLchar *label)': takes the
    address of numbers Qt writes, 'GLchar', and Python cannot know how many
    Qt writes there.
  - Qt's 'void QOpenGLExtraFunctions::glObjectPtrLabel(const void *ptr,
    GLsizei length, const GLchar *label)': names 'void', which has no cute
    class yet.
  - Qt's 'void QOpenGLExtraFunctions::glGetObjectPtrLabel(const void *ptr,
    GLsizei bufSize, GLsizei *length, GLchar *label)': names 'void', which
    has no cute class yet.
  - Qt's 'void QOpenGLExtraFunctions::glGetPointerv(GLenum pname, void
    **params)': takes a type Python has no way to hand over yet.
  - Qt's 'void QOpenGLExtraFunctions::glDrawElementsBaseVertex(GLenum mode,
    GLsizei count, GLenum type, const void *indices, GLint basevertex)':
    names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLExtraFunctions::glDrawRangeElementsBaseVertex(GLenum
    mode, GLuint start, GLuint end, GLsizei count, GLenum type, const void
    *indices, GLint basevertex)': names 'void', which has no cute class yet.
  - Qt's 'void
    QOpenGLExtraFunctions::glDrawElementsInstancedBaseVertex(GLenum mode,
    GLsizei count, GLenum type, const void *indices, GLsizei instancecount,
    GLint basevertex)': names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLExtraFunctions::glReadnPixels(GLint x, GLint y, GLsizei
    width, GLsizei height, GLenum format, GLenum type, GLsizei bufSize, void
    *data)': names 'void', which has no cute class yet.

  What to expect
  --------------

  - The C++ QOpenGLExtraFunctions is created at the first use, not by
    'QOpenGLExtraFunctions(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLExtraFunctions back gives a copy the ritual
    made for Python, in a new cute QOpenGLExtraFunctions.
  - Each name of Qt's QOpenGLExtraFunctions that has no cute function yet,
    'glClientWaitSync', 'glCompressedTexImage3D',
    'glCompressedTexSubImage3D', 'glCreateShaderProgramv',
    'glDebugMessageCallback', 'glDebugMessageInsert', 'glDeleteSync',
    'glDrawArraysIndirect', 'glDrawElementsBaseVertex',
    'glDrawElementsIndirect', 'glDrawElementsInstanced',
    'glDrawElementsInstancedBaseVertex', 'glDrawRangeElements',
    'glDrawRangeElementsBaseVertex', 'glFenceSync',
    'glGetActiveUniformBlockName', 'glGetBufferPointerv',
    'glGetDebugMessageLog', 'glGetFragDataLocation', 'glGetObjectLabel',
    'glGetObjectPtrLabel', 'glGetPointerv', 'glGetProgramBinary',
    'glGetProgramPipelineInfoLog', 'glGetProgramResourceIndex',
    'glGetProgramResourceLocation', 'glGetProgramResourceName',
    'glGetStringi', 'glGetSynciv', 'glGetTransformFeedbackVarying',
    'glGetUniformBlockIndex', 'glGetUniformIndices', 'glIsSync',
    'glMapBufferRange', 'glObjectLabel', 'glObjectPtrLabel',
    'glProgramBinary', 'glPushDebugGroup', 'glReadnPixels', 'glTexImage3D',
    'glTexSubImage3D', 'glTransformFeedbackVaryings',
    'glVertexAttribIPointer', 'glWaitSync', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QOpenGLExtraFunctionsPrivate)
  @overload(NoneType)
  def isInitialized(d: Optional[QOpenGLExtraFunctionsPrivate]) -> bool:
    """
    Calls Qt's 'bool QOpenGLExtraFunctions::isInitialized(const
    QOpenGLExtraFunctionsPrivate *d)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#isInitialized

    Parameters
    ----------

    d : Optional[QOpenGLExtraFunctionsPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QOpenGLExtraFunctions::isInitialized(const
    #      QOpenGLExtraFunctionsPrivate *d)
    return Rituals.call(
        'ritual_ZN21QOpenGLExtraFunctions13isInitializedEPK28QOpenGLExtraFu'
        'nctionsPrivate',
        CuteMixin._addressOf(d),
    )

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
    self._noteCreation(QOpenGLExtraFunctions, lambda: Rituals.call(
        'ritual_ZN21QOpenGLExtraFunctionsC1Ev',
    ))

  @overload(QOpenGLContext)
  @overload(NoneType)
  def __init__(self, context: Optional[QOpenGLContext]) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLExtraFunctions::QOpenGLExtraFunctions(QOpenGLContext *context)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#QOpenGLExtraFunctions

    Parameters
    ----------

    context : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QOpenGLExtraFunctions::QOpenGLExtraFunctions(QOpenGLContext *context)
    self._noteCreation(QOpenGLExtraFunctions, lambda: Rituals.call(
        'ritual_ZN21QOpenGLExtraFunctionsC1EP14QOpenGLContext',
        self._addressOf(context),
    ))

  @overload(THIS)
  def __init__(self, other: QOpenGLExtraFunctions) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLExtraFunctions::QOpenGLExtraFunctions(const QOpenGLExtraFunctions
    &other)', which is called at the first use.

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
    self._noteCreation(QOpenGLExtraFunctions, lambda: Rituals.call(
        'ritual_ZN21QOpenGLExtraFunctionsC1ERKS_', self._valueOf(other),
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

  def d_func(self) -> Optional[QOpenGLExtraFunctionsPrivate]:
    """
    Calls Qt's 'QOpenGLExtraFunctionsPrivate
    *QOpenGLExtraFunctions::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglextrafunctions.html#d_func

    Returns
    -------

    Optional[QOpenGLExtraFunctionsPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGLExtraFunctionsPrivate *QOpenGLExtraFunctions::d_func()
    address = self.uglySide.call('ritual_ZN21QOpenGLExtraFunctions6d_funcEv')
    from . import QOpenGLExtraFunctionsPrivate
    return QOpenGLExtraFunctionsPrivate._cuteAt(address)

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

  @overload(int)
  def glGenQueries(self, n: int) -> int:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGenQueries(GLsizei n, GLuint
    *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGenQueries

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'ids', in that order.
    """
    #  void QOpenGLExtraFunctions::glGenQueries(GLsizei n, GLuint *ids)
    ids = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions12glGenQueriesEiPj',
        n, ctypes.addressof(ids),
    )
    return ids.value

  @overload(int, list)
  def glDeleteQueries(self, n: int, ids: list) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glDeleteQueries(GLsizei n, const
    GLuint *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glDeleteQueries

    Parameters
    ----------

    n : int
      Passed on as it is.

    ids : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glDeleteQueries(GLsizei n, const GLuint
    #      *ids)
    ids = (ctypes.c_uint * len(ids))(*ids)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions15glDeleteQueriesEiPKj',
        n, ctypes.addressof(ids),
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

  @overload(int, int)
  def glGetQueryiv(self, target: int, pname: int) -> int:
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

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetQueryiv(GLenum target, GLenum pname,
    #      GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions12glGetQueryivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetQueryObjectuiv(self, id: int, pname: int) -> int:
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

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetQueryObjectuiv(GLuint id, GLenum
    #      pname, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glGetQueryObjectuivEjjPj',
        id, pname, ctypes.addressof(params),
    )
    return params.value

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

  @overload(int, list)
  def glDrawBuffers(self, n: int, bufs: list) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glDrawBuffers(GLsizei n, const
    GLenum *bufs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glDrawBuffers

    Parameters
    ----------

    n : int
      Passed on as it is.

    bufs : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glDrawBuffers(GLsizei n, const GLenum
    #      *bufs)
    bufs = (ctypes.c_uint * len(bufs))(*bufs)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions13glDrawBuffersEiPKj',
        n, ctypes.addressof(bufs),
    )

  @overload(int, int, int, list)
  def glUniformMatrix2x3fv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glUniformMatrix2x3fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glUniformMatrix2x3fvEiihPKf',
        location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glUniformMatrix3x2fv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glUniformMatrix3x2fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glUniformMatrix3x2fvEiihPKf',
        location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glUniformMatrix2x4fv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glUniformMatrix2x4fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glUniformMatrix2x4fvEiihPKf',
        location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glUniformMatrix4x2fv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glUniformMatrix4x2fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glUniformMatrix4x2fvEiihPKf',
        location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glUniformMatrix3x4fv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glUniformMatrix3x4fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glUniformMatrix3x4fvEiihPKf',
        location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glUniformMatrix4x3fv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glUniformMatrix4x3fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glUniformMatrix4x3fvEiihPKf',
        location, count, transpose, ctypes.addressof(value),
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

  @overload(int, list)
  def glDeleteVertexArrays(self, n: int, arrays: list) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glDeleteVertexArrays(GLsizei n,
    const GLuint *arrays)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glDeleteVertexArrays

    Parameters
    ----------

    n : int
      Passed on as it is.

    arrays : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glDeleteVertexArrays(GLsizei n, const
    #      GLuint *arrays)
    arrays = (ctypes.c_uint * len(arrays))(*arrays)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glDeleteVertexArraysEiPKj',
        n, ctypes.addressof(arrays),
    )

  @overload(int)
  def glGenVertexArrays(self, n: int) -> int:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGenVertexArrays(GLsizei n,
    GLuint *arrays)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGenVertexArrays

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'arrays', in that order.
    """
    #  void QOpenGLExtraFunctions::glGenVertexArrays(GLsizei n, GLuint
    #      *arrays)
    arrays = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions17glGenVertexArraysEiPj',
        n, ctypes.addressof(arrays),
    )
    return arrays.value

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

  @overload(int, int)
  def glGetIntegeri_v(self, target: int, index: int) -> int:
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

    Returns
    -------

    int
      What Qt left in 'data', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetIntegeri_v(GLenum target, GLuint
    #      index, GLint *data)
    data = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions15glGetIntegeri_vEjjPi',
        target, index, ctypes.addressof(data),
    )
    return data.value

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

  @overload(int, int)
  def glGetVertexAttribIiv(self, index: int, pname: int) -> int:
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

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetVertexAttribIiv(GLuint index, GLenum
    #      pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glGetVertexAttribIivEjjPi',
        index, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetVertexAttribIuiv(self, index: int, pname: int) -> int:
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

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetVertexAttribIuiv(GLuint index, GLenum
    #      pname, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions21glGetVertexAttribIuivEjjPj',
        index, pname, ctypes.addressof(params),
    )
    return params.value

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

  @overload(int, list)
  def glVertexAttribI4iv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glVertexAttribI4iv(GLuint index,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glVertexAttribI4iv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glVertexAttribI4iv(GLuint index, const
    #      GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions18glVertexAttribI4ivEjPKi',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttribI4uiv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glVertexAttribI4uiv(GLuint index,
    const GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glVertexAttribI4uiv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glVertexAttribI4uiv(GLuint index, const
    #      GLuint *v)
    v = (ctypes.c_uint * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glVertexAttribI4uivEjPKj',
        index, ctypes.addressof(v),
    )

  @overload(int, int)
  def glGetUniformuiv(self, program: int, location: int) -> int:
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

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetUniformuiv(GLuint program, GLint
    #      location, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions15glGetUniformuivEjiPj',
        program, location, ctypes.addressof(params),
    )
    return params.value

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

  @overload(int, int, list)
  def glUniform1uiv(self, location: int, count: int, value: list) -> None:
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glUniform1uiv(GLint location, GLsizei
    #      count, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions13glUniform1uivEiiPKj',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform2uiv(self, location: int, count: int, value: list) -> None:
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glUniform2uiv(GLint location, GLsizei
    #      count, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions13glUniform2uivEiiPKj',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform3uiv(self, location: int, count: int, value: list) -> None:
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glUniform3uiv(GLint location, GLsizei
    #      count, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions13glUniform3uivEiiPKj',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform4uiv(self, location: int, count: int, value: list) -> None:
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glUniform4uiv(GLint location, GLsizei
    #      count, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions13glUniform4uivEiiPKj',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glClearBufferiv(
      self,
      buffer: int,
      drawbuffer: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glClearBufferiv(GLenum buffer, GLint
    #      drawbuffer, const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions15glClearBufferivEjiPKi',
        buffer, drawbuffer, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glClearBufferuiv(
      self,
      buffer: int,
      drawbuffer: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glClearBufferuiv(GLenum buffer, GLint
    #      drawbuffer, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions16glClearBufferuivEjiPKj',
        buffer, drawbuffer, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glClearBufferfv(
      self,
      buffer: int,
      drawbuffer: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glClearBufferfv(GLenum buffer, GLint
    #      drawbuffer, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions15glClearBufferfvEjiPKf',
        buffer, drawbuffer, ctypes.addressof(value),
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

  @overload(int, int, list, int)
  def glGetActiveUniformsiv(
      self,
      program: int,
      uniformCount: int,
      uniformIndices: list,
      pname: int,
  ) -> int:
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

    uniformIndices : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetActiveUniformsiv(GLuint program,
    #      GLsizei uniformCount, const GLuint *uniformIndices, GLenum pname,
    #      GLint *params)
    uniformIndices = (ctypes.c_uint * len(uniformIndices))(*uniformIndices)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions21glGetActiveUniformsivEjiPKjjPi',
        program, uniformCount, ctypes.addressof(uniformIndices), pname,
        ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int)
  def glGetActiveUniformBlockiv(
      self,
      program: int,
      uniformBlockIndex: int,
      pname: int,
  ) -> int:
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

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetActiveUniformBlockiv(GLuint program,
    #      GLuint uniformBlockIndex, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions25glGetActiveUniformBlockivEjjjPi',
        program, uniformBlockIndex, pname, ctypes.addressof(params),
    )
    return params.value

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

  @overload(int)
  def glGetInteger64v(self, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGetInteger64v(GLenum pname,
    GLint64 *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGetInteger64v

    Parameters
    ----------

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'data', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetInteger64v(GLenum pname, GLint64
    #      *data)
    data = ctypes.c_longlong()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions15glGetInteger64vEjPl',
        pname, ctypes.addressof(data),
    )
    return data.value

  @overload(int, int)
  def glGetInteger64i_v(self, target: int, index: int) -> int:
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

    Returns
    -------

    int
      What Qt left in 'data', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetInteger64i_v(GLenum target, GLuint
    #      index, GLint64 *data)
    data = ctypes.c_longlong()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions17glGetInteger64i_vEjjPl',
        target, index, ctypes.addressof(data),
    )
    return data.value

  @overload(int, int)
  def glGetBufferParameteri64v(self, target: int, pname: int) -> int:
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

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetBufferParameteri64v(GLenum target,
    #      GLenum pname, GLint64 *params)
    params = ctypes.c_longlong()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions24glGetBufferParameteri64vEjjPl',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glGenSamplers(self, count: int) -> int:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGenSamplers(GLsizei count,
    GLuint *samplers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGenSamplers

    Parameters
    ----------

    count : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'samplers', in that order.
    """
    #  void QOpenGLExtraFunctions::glGenSamplers(GLsizei count, GLuint
    #      *samplers)
    samplers = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions13glGenSamplersEiPj',
        count, ctypes.addressof(samplers),
    )
    return samplers.value

  @overload(int, list)
  def glDeleteSamplers(self, count: int, samplers: list) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glDeleteSamplers(GLsizei count,
    const GLuint *samplers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glDeleteSamplers

    Parameters
    ----------

    count : int
      Passed on as it is.

    samplers : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glDeleteSamplers(GLsizei count, const
    #      GLuint *samplers)
    samplers = (ctypes.c_uint * len(samplers))(*samplers)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions16glDeleteSamplersEiPKj',
        count, ctypes.addressof(samplers),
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

  @overload(int, int, list)
  def glSamplerParameteriv(
      self,
      sampler: int,
      pname: int,
      param: list,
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

    param : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glSamplerParameteriv(GLuint sampler,
    #      GLenum pname, const GLint *param)
    param = (ctypes.c_int * len(param))(*param)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glSamplerParameterivEjjPKi',
        sampler, pname, ctypes.addressof(param),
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

  @overload(int, int, list)
  def glSamplerParameterfv(
      self,
      sampler: int,
      pname: int,
      param: list,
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

    param : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glSamplerParameterfv(GLuint sampler,
    #      GLenum pname, const GLfloat *param)
    param = (ctypes.c_float * len(param))(*param)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glSamplerParameterfvEjjPKf',
        sampler, pname, ctypes.addressof(param),
    )

  @overload(int, int)
  def glGetSamplerParameteriv(self, sampler: int, pname: int) -> int:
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

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetSamplerParameteriv(GLuint sampler,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions23glGetSamplerParameterivEjjPi',
        sampler, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetSamplerParameterfv(self, sampler: int, pname: int) -> float:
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

    Returns
    -------

    float
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetSamplerParameterfv(GLuint sampler,
    #      GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions23glGetSamplerParameterfvEjjPf',
        sampler, pname, ctypes.addressof(params),
    )
    return params.value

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

  @overload(int, list)
  def glDeleteTransformFeedbacks(self, n: int, ids: list) -> None:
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

    ids : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glDeleteTransformFeedbacks(GLsizei n,
    #      const GLuint *ids)
    ids = (ctypes.c_uint * len(ids))(*ids)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions26glDeleteTransformFeedbacksEiPKj',
        n, ctypes.addressof(ids),
    )

  @overload(int)
  def glGenTransformFeedbacks(self, n: int) -> int:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGenTransformFeedbacks(GLsizei
    n, GLuint *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGenTransformFeedbacks

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'ids', in that order.
    """
    #  void QOpenGLExtraFunctions::glGenTransformFeedbacks(GLsizei n, GLuint
    #      *ids)
    ids = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions23glGenTransformFeedbacksEiPj',
        n, ctypes.addressof(ids),
    )
    return ids.value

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

  @overload(int, int, list)
  def glInvalidateFramebuffer(
      self,
      target: int,
      numAttachments: int,
      attachments: list,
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

    attachments : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glInvalidateFramebuffer(GLenum target,
    #      GLsizei numAttachments, const GLenum *attachments)
    attachments = (ctypes.c_uint * len(attachments))(*attachments)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions23glInvalidateFramebufferEjiPKj',
        target, numAttachments, ctypes.addressof(attachments),
    )

  @overload(int, int, list, int, int, int, int)
  def glInvalidateSubFramebuffer(
      self,
      target: int,
      numAttachments: int,
      attachments: list,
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

    attachments : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glInvalidateSubFramebuffer(GLenum target,
    #      GLsizei numAttachments, const GLenum *attachments, GLint x, GLint
    #      y, GLsizei width, GLsizei height)
    attachments = (ctypes.c_uint * len(attachments))(*attachments)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions26glInvalidateSubFramebufferEjiPKj'
        'iiii',
        target, numAttachments, ctypes.addressof(attachments), x, y, width,
        height,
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

  @overload(int, int, int, int)
  def glGetInternalformativ(
      self,
      target: int,
      internalformat: int,
      pname: int,
      bufSize: int,
  ) -> int:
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

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetInternalformativ(GLenum target,
    #      GLenum internalformat, GLenum pname, GLsizei bufSize, GLint
    #      *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions21glGetInternalformativEjjjiPi',
        target, internalformat, pname, bufSize, ctypes.addressof(params),
    )
    return params.value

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

  @overload(int, int)
  def glGetFramebufferParameteriv(self, target: int, pname: int) -> int:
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

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetFramebufferParameteriv(GLenum target,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions27glGetFramebufferParameterivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int)
  def glGetProgramInterfaceiv(
      self,
      program: int,
      programInterface: int,
      pname: int,
  ) -> int:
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

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetProgramInterfaceiv(GLuint program,
    #      GLenum programInterface, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions23glGetProgramInterfaceivEjjjPi',
        program, programInterface, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int, int, list, int)
  def glGetProgramResourceiv(
      self,
      program: int,
      programInterface: int,
      index: int,
      propCount: int,
      props: list,
      bufSize: int,
  ) -> Tuple[int, int]:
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

    props : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.

    bufSize : int
      Passed on as it is.

    Returns
    -------

    Tuple[int, int]
      What Qt left in 'length' and 'params', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetProgramResourceiv(GLuint program,
    #      GLenum programInterface, GLuint index, GLsizei propCount, const
    #      GLenum *props, GLsizei bufSize, GLsizei *length, GLint *params)
    props = (ctypes.c_uint * len(props))(*props)
    length = ctypes.c_int()
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions22glGetProgramResourceivEjjjiPKjiP'
        'iS2_',
        program, programInterface, index, propCount, ctypes.addressof(props),
        bufSize, ctypes.addressof(length), ctypes.addressof(params),
    )
    return length.value, params.value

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

  @overload(int, list)
  def glDeleteProgramPipelines(self, n: int, pipelines: list) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glDeleteProgramPipelines(GLsizei
    n, const GLuint *pipelines)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    pipelines : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glDeleteProgramPipelines(GLsizei n, const
    #      GLuint *pipelines)
    pipelines = (ctypes.c_uint * len(pipelines))(*pipelines)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions24glDeleteProgramPipelinesEiPKj',
        n, ctypes.addressof(pipelines),
    )

  @overload(int)
  def glGenProgramPipelines(self, n: int) -> int:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glGenProgramPipelines(GLsizei n,
    GLuint *pipelines)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glGenProgramPipelines

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'pipelines', in that order.
    """
    #  void QOpenGLExtraFunctions::glGenProgramPipelines(GLsizei n, GLuint
    #      *pipelines)
    pipelines = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions21glGenProgramPipelinesEiPj',
        n, ctypes.addressof(pipelines),
    )
    return pipelines.value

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

  @overload(int, int)
  def glGetProgramPipelineiv(self, pipeline: int, pname: int) -> int:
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

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetProgramPipelineiv(GLuint pipeline,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions22glGetProgramPipelineivEjjPi',
        pipeline, pname, ctypes.addressof(params),
    )
    return params.value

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

  @overload(int, int, int, list)
  def glProgramUniform1iv(
      self,
      program: int,
      location: int,
      count: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform1iv(GLuint program, GLint
    #      location, GLsizei count, const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glProgramUniform1ivEjiiPKi',
        program, location, count, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glProgramUniform2iv(
      self,
      program: int,
      location: int,
      count: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform2iv(GLuint program, GLint
    #      location, GLsizei count, const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glProgramUniform2ivEjiiPKi',
        program, location, count, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glProgramUniform3iv(
      self,
      program: int,
      location: int,
      count: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform3iv(GLuint program, GLint
    #      location, GLsizei count, const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glProgramUniform3ivEjiiPKi',
        program, location, count, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glProgramUniform4iv(
      self,
      program: int,
      location: int,
      count: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform4iv(GLuint program, GLint
    #      location, GLsizei count, const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glProgramUniform4ivEjiiPKi',
        program, location, count, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glProgramUniform1uiv(
      self,
      program: int,
      location: int,
      count: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform1uiv(GLuint program, GLint
    #      location, GLsizei count, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glProgramUniform1uivEjiiPKj',
        program, location, count, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glProgramUniform2uiv(
      self,
      program: int,
      location: int,
      count: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform2uiv(GLuint program, GLint
    #      location, GLsizei count, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glProgramUniform2uivEjiiPKj',
        program, location, count, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glProgramUniform3uiv(
      self,
      program: int,
      location: int,
      count: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform3uiv(GLuint program, GLint
    #      location, GLsizei count, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glProgramUniform3uivEjiiPKj',
        program, location, count, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glProgramUniform4uiv(
      self,
      program: int,
      location: int,
      count: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform4uiv(GLuint program, GLint
    #      location, GLsizei count, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glProgramUniform4uivEjiiPKj',
        program, location, count, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glProgramUniform1fv(
      self,
      program: int,
      location: int,
      count: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform1fv(GLuint program, GLint
    #      location, GLsizei count, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glProgramUniform1fvEjiiPKf',
        program, location, count, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glProgramUniform2fv(
      self,
      program: int,
      location: int,
      count: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform2fv(GLuint program, GLint
    #      location, GLsizei count, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glProgramUniform2fvEjiiPKf',
        program, location, count, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glProgramUniform3fv(
      self,
      program: int,
      location: int,
      count: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform3fv(GLuint program, GLint
    #      location, GLsizei count, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glProgramUniform3fvEjiiPKf',
        program, location, count, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glProgramUniform4fv(
      self,
      program: int,
      location: int,
      count: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glProgramUniform4fv(GLuint program, GLint
    #      location, GLsizei count, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions19glProgramUniform4fvEjiiPKf',
        program, location, count, ctypes.addressof(value),
    )

  @overload(int, int, int, int, list)
  def glProgramUniformMatrix2fv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glProgramUniformMatrix2fv(GLuint program,
    #      GLint location, GLsizei count, GLboolean transpose, const GLfloat
    #      *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions25glProgramUniformMatrix2fvEjiihPK'
        'f',
        program, location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, int, list)
  def glProgramUniformMatrix3fv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glProgramUniformMatrix3fv(GLuint program,
    #      GLint location, GLsizei count, GLboolean transpose, const GLfloat
    #      *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions25glProgramUniformMatrix3fvEjiihPK'
        'f',
        program, location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, int, list)
  def glProgramUniformMatrix4fv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glProgramUniformMatrix4fv(GLuint program,
    #      GLint location, GLsizei count, GLboolean transpose, const GLfloat
    #      *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions25glProgramUniformMatrix4fvEjiihPK'
        'f',
        program, location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, int, list)
  def glProgramUniformMatrix2x3fv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glProgramUniformMatrix2x3fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions27glProgramUniformMatrix2x3fvEjiih'
        'PKf',
        program, location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, int, list)
  def glProgramUniformMatrix3x2fv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glProgramUniformMatrix3x2fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions27glProgramUniformMatrix3x2fvEjiih'
        'PKf',
        program, location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, int, list)
  def glProgramUniformMatrix2x4fv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glProgramUniformMatrix2x4fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions27glProgramUniformMatrix2x4fvEjiih'
        'PKf',
        program, location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, int, list)
  def glProgramUniformMatrix4x2fv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glProgramUniformMatrix4x2fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions27glProgramUniformMatrix4x2fvEjiih'
        'PKf',
        program, location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, int, list)
  def glProgramUniformMatrix3x4fv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glProgramUniformMatrix3x4fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions27glProgramUniformMatrix3x4fvEjiih'
        'PKf',
        program, location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, int, list)
  def glProgramUniformMatrix4x3fv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: list,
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

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glProgramUniformMatrix4x3fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions27glProgramUniformMatrix4x3fvEjiih'
        'PKf',
        program, location, count, transpose, ctypes.addressof(value),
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

  @overload(int, int)
  def glGetBooleani_v(self, target: int, index: int) -> int:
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

    Returns
    -------

    int
      What Qt left in 'data', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetBooleani_v(GLenum target, GLuint
    #      index, GLboolean *data)
    data = ctypes.c_ubyte()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions15glGetBooleani_vEjjPh',
        target, index, ctypes.addressof(data),
    )
    return data.value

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

  @overload(int, int)
  def glGetMultisamplefv(self, pname: int, index: int) -> float:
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

    Returns
    -------

    float
      What Qt left in 'val', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetMultisamplefv(GLenum pname, GLuint
    #      index, GLfloat *val)
    val = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions18glGetMultisamplefvEjjPf',
        pname, index, ctypes.addressof(val),
    )
    return val.value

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

  @overload(int, int, int)
  def glGetTexLevelParameteriv(
      self,
      target: int,
      level: int,
      pname: int,
  ) -> int:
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

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetTexLevelParameteriv(GLenum target,
    #      GLint level, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions24glGetTexLevelParameterivEjijPi',
        target, level, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int)
  def glGetTexLevelParameterfv(
      self,
      target: int,
      level: int,
      pname: int,
  ) -> float:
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

    Returns
    -------

    float
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetTexLevelParameterfv(GLenum target,
    #      GLint level, GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions24glGetTexLevelParameterfvEjijPf',
        target, level, pname, ctypes.addressof(params),
    )
    return params.value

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

  @overload(int, int, int, int, list, int)
  def glDebugMessageControl(
      self,
      source: int,
      type: int,
      severity: int,
      count: int,
      ids: list,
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

    ids : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.

    enabled : int
      Passed on as it is.
    """
    #  void QOpenGLExtraFunctions::glDebugMessageControl(GLenum source,
    #      GLenum type, GLenum severity, GLsizei count, const GLuint *ids,
    #      GLboolean enabled)
    ids = (ctypes.c_uint * len(ids))(*ids)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions21glDebugMessageControlEjjjiPKjh',
        source, type, severity, count, ctypes.addressof(ids), enabled,
    )

  def glPopDebugGroup(self) -> None:
    """
    Calls Qt's 'void QOpenGLExtraFunctions::glPopDebugGroup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctions.html#glPopDebugGroup
    """
    #  void QOpenGLExtraFunctions::glPopDebugGroup()
    self.uglySide.call('ritual_ZN21QOpenGLExtraFunctions15glPopDebugGroupEv')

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

  @overload(int, int, int)
  def glGetnUniformfv(
      self,
      program: int,
      location: int,
      bufSize: int,
  ) -> float:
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

    Returns
    -------

    float
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetnUniformfv(GLuint program, GLint
    #      location, GLsizei bufSize, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions15glGetnUniformfvEjiiPf',
        program, location, bufSize, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int)
  def glGetnUniformiv(
      self,
      program: int,
      location: int,
      bufSize: int,
  ) -> int:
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

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetnUniformiv(GLuint program, GLint
    #      location, GLsizei bufSize, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions15glGetnUniformivEjiiPi',
        program, location, bufSize, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int)
  def glGetnUniformuiv(
      self,
      program: int,
      location: int,
      bufSize: int,
  ) -> int:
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

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetnUniformuiv(GLuint program, GLint
    #      location, GLsizei bufSize, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions16glGetnUniformuivEjiiPj',
        program, location, bufSize, ctypes.addressof(params),
    )
    return params.value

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

  @overload(int, int, list)
  def glTexParameterIiv(self, target: int, pname: int, params: list) -> None:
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

    params : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glTexParameterIiv(GLenum target, GLenum
    #      pname, const GLint *params)
    params = (ctypes.c_int * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions17glTexParameterIivEjjPKi',
        target, pname, ctypes.addressof(params),
    )

  @overload(int, int, list)
  def glTexParameterIuiv(
      self,
      target: int,
      pname: int,
      params: list,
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

    params : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glTexParameterIuiv(GLenum target, GLenum
    #      pname, const GLuint *params)
    params = (ctypes.c_uint * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions18glTexParameterIuivEjjPKj',
        target, pname, ctypes.addressof(params),
    )

  @overload(int, int)
  def glGetTexParameterIiv(self, target: int, pname: int) -> int:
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

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetTexParameterIiv(GLenum target, GLenum
    #      pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions20glGetTexParameterIivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexParameterIuiv(self, target: int, pname: int) -> int:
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

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetTexParameterIuiv(GLenum target,
    #      GLenum pname, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions21glGetTexParameterIuivEjjPj',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, list)
  def glSamplerParameterIiv(
      self,
      sampler: int,
      pname: int,
      param: list,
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

    param : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glSamplerParameterIiv(GLuint sampler,
    #      GLenum pname, const GLint *param)
    param = (ctypes.c_int * len(param))(*param)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions21glSamplerParameterIivEjjPKi',
        sampler, pname, ctypes.addressof(param),
    )

  @overload(int, int, list)
  def glSamplerParameterIuiv(
      self,
      sampler: int,
      pname: int,
      param: list,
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

    param : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLExtraFunctions::glSamplerParameterIuiv(GLuint sampler,
    #      GLenum pname, const GLuint *param)
    param = (ctypes.c_uint * len(param))(*param)
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions22glSamplerParameterIuivEjjPKj',
        sampler, pname, ctypes.addressof(param),
    )

  @overload(int, int)
  def glGetSamplerParameterIiv(self, sampler: int, pname: int) -> int:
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

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetSamplerParameterIiv(GLuint sampler,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions24glGetSamplerParameterIivEjjPi',
        sampler, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetSamplerParameterIuiv(self, sampler: int, pname: int) -> int:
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

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLExtraFunctions::glGetSamplerParameterIuiv(GLuint sampler,
    #      GLenum pname, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN21QOpenGLExtraFunctions25glGetSamplerParameterIuivEjjPj',
        sampler, pname, ctypes.addressof(params),
    )
    return params.value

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

  @staticmethod
  def glClientWaitSync(*__, **_) -> Never:
    """
    Qt's 'GLenum QOpenGLExtraFunctions::glClientWaitSync(GLsync sync,
    GLbitfield flags, GLuint64 timeout)': names 'struct __GLsync', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glClientWaitSync' has no cute function yet. "
        "Qt's 'GLenum QOpenGLExtraFunctions::glClientWaitSync(GLsync sync, "
        "GLbitfield flags, GLuint64 timeout)': names 'struct __GLsync', "
        "which has no cute class yet.")

  @staticmethod
  def glCompressedTexImage3D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glCompressedTexImage3D(GLenum target,
    GLint level, GLenum internalformat, GLsizei width, GLsizei height,
    GLsizei depth, GLint border, GLsizei imageSize, const void *data)': names
    'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glCompressedTexImage3D' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLExtraFunctions::glCompressedTexImage3D(GLenum target, GLint "
        "level, GLenum internalformat, GLsizei width, GLsizei height, "
        "GLsizei depth, GLint border, GLsizei imageSize, const void "
        "*data)': names 'void', which has no cute class yet.")

  @staticmethod
  def glCompressedTexSubImage3D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glCompressedTexSubImage3D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei
    width, GLsizei height, GLsizei depth, GLenum format, GLsizei imageSize,
    const void *data)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glCompressedTexSubImage3D' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLExtraFunctions::glCompressedTexSubImage3D(GLenum target, "
        "GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei "
        "width, GLsizei height, GLsizei depth, GLenum format, GLsizei "
        "imageSize, const void *data)': names 'void', which has no cute "
        "class yet.")

  @staticmethod
  def glCreateShaderProgramv(*__, **_) -> Never:
    """
    Qt's 'GLuint QOpenGLExtraFunctions::glCreateShaderProgramv(GLenum type,
    GLsizei count, const GLchar *const *strings)': names 'GLchar *const',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glCreateShaderProgramv' has no cute "
        "function yet. Qt's 'GLuint "
        "QOpenGLExtraFunctions::glCreateShaderProgramv(GLenum type, GLsizei "
        "count, const GLchar *const *strings)': names 'GLchar *const', "
        "which has no cute class yet.")

  @staticmethod
  def glDebugMessageCallback(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glDebugMessageCallback(GLDEBUGPROC
    callback, const void *userParam)': takes a type Python has no way to hand
    over yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glDebugMessageCallback' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLExtraFunctions::glDebugMessageCallback(GLDEBUGPROC "
        "callback, const void *userParam)': takes a type Python has no way "
        "to hand over yet.")

  @staticmethod
  def glDebugMessageInsert(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glDebugMessageInsert(GLenum source,
    GLenum type, GLuint id, GLenum severity, GLsizei length, const GLchar
    *buf)': takes the address of numbers, 'GLchar', whose size is not the
    same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glDebugMessageInsert' has no cute function "
        "yet. Qt's 'void QOpenGLExtraFunctions::glDebugMessageInsert(GLenum "
        "source, GLenum type, GLuint id, GLenum severity, GLsizei length, "
        "const GLchar *buf)': takes the address of numbers, 'GLchar', whose "
        "size is not the same on every system.")

  @staticmethod
  def glDeleteSync(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glDeleteSync(GLsync sync)': names
    'struct __GLsync', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glDeleteSync' has no cute function yet. "
        "Qt's 'void QOpenGLExtraFunctions::glDeleteSync(GLsync sync)': "
        "names 'struct __GLsync', which has no cute class yet.")

  @staticmethod
  def glDrawArraysIndirect(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glDrawArraysIndirect(GLenum mode, const
    void *indirect)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glDrawArraysIndirect' has no cute function "
        "yet. Qt's 'void QOpenGLExtraFunctions::glDrawArraysIndirect(GLenum "
        "mode, const void *indirect)': names 'void', which has no cute "
        "class yet.")

  @staticmethod
  def glDrawElementsBaseVertex(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glDrawElementsBaseVertex(GLenum mode,
    GLsizei count, GLenum type, const void *indices, GLint basevertex)':
    names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glDrawElementsBaseVertex' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLExtraFunctions::glDrawElementsBaseVertex(GLenum mode, "
        "GLsizei count, GLenum type, const void *indices, GLint "
        "basevertex)': names 'void', which has no cute class yet.")

  @staticmethod
  def glDrawElementsIndirect(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glDrawElementsIndirect(GLenum mode,
    GLenum type, const void *indirect)': names 'void', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glDrawElementsIndirect' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLExtraFunctions::glDrawElementsIndirect(GLenum mode, GLenum "
        "type, const void *indirect)': names 'void', which has no cute "
        "class yet.")

  @staticmethod
  def glDrawElementsInstanced(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glDrawElementsInstanced(GLenum mode,
    GLsizei count, GLenum type, const void *indices, GLsizei instancecount)':
    names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glDrawElementsInstanced' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLExtraFunctions::glDrawElementsInstanced(GLenum mode, "
        "GLsizei count, GLenum type, const void *indices, GLsizei "
        "instancecount)': names 'void', which has no cute class yet.")

  @staticmethod
  def glDrawElementsInstancedBaseVertex(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLExtraFunctions::glDrawElementsInstancedBaseVertex(GLenum mode,
    GLsizei count, GLenum type, const void *indices, GLsizei instancecount,
    GLint basevertex)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glDrawElementsInstancedBaseVertex' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLExtraFunctions::glDrawElementsInstancedBaseVertex(GLenum "
        "mode, GLsizei count, GLenum type, const void *indices, GLsizei "
        "instancecount, GLint basevertex)': names 'void', which has no cute "
        "class yet.")

  @staticmethod
  def glDrawRangeElements(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glDrawRangeElements(GLenum mode, GLuint
    start, GLuint end, GLsizei count, GLenum type, const void *indices)':
    names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glDrawRangeElements' has no cute function "
        "yet. Qt's 'void QOpenGLExtraFunctions::glDrawRangeElements(GLenum "
        "mode, GLuint start, GLuint end, GLsizei count, GLenum type, const "
        "void *indices)': names 'void', which has no cute class yet.")

  @staticmethod
  def glDrawRangeElementsBaseVertex(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glDrawRangeElementsBaseVertex(GLenum
    mode, GLuint start, GLuint end, GLsizei count, GLenum type, const void
    *indices, GLint basevertex)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glDrawRangeElementsBaseVertex' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLExtraFunctions::glDrawRangeElementsBaseVertex(GLenum mode, "
        "GLuint start, GLuint end, GLsizei count, GLenum type, const void "
        "*indices, GLint basevertex)': names 'void', which has no cute "
        "class yet.")

  @staticmethod
  def glFenceSync(*__, **_) -> Never:
    """
    Qt's 'GLsync QOpenGLExtraFunctions::glFenceSync(GLenum condition,
    GLbitfield flags)': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glFenceSync' has no cute function yet. Qt's "
        "'GLsync QOpenGLExtraFunctions::glFenceSync(GLenum condition, "
        "GLbitfield flags)': gives a type Python has no way to take yet.")

  @staticmethod
  def glGetActiveUniformBlockName(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glGetActiveUniformBlockName(GLuint
    program, GLuint uniformBlockIndex, GLsizei bufSize, GLsizei *length,
    GLchar *uniformBlockName)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glGetActiveUniformBlockName' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLExtraFunctions::glGetActiveUniformBlockName(GLuint program, "
        "GLuint uniformBlockIndex, GLsizei bufSize, GLsizei *length, GLchar "
        "*uniformBlockName)': takes the address of numbers Qt writes, "
        "'GLchar', and Python cannot know how many Qt writes there.")

  @staticmethod
  def glGetBufferPointerv(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glGetBufferPointerv(GLenum target,
    GLenum pname, void **params)': takes a type Python has no way to hand
    over yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glGetBufferPointerv' has no cute function "
        "yet. Qt's 'void QOpenGLExtraFunctions::glGetBufferPointerv(GLenum "
        "target, GLenum pname, void **params)': takes a type Python has no "
        "way to hand over yet.")

  @staticmethod
  def glGetDebugMessageLog(*__, **_) -> Never:
    """
    Qt's 'GLuint QOpenGLExtraFunctions::glGetDebugMessageLog(GLuint count,
    GLsizei bufSize, GLenum *sources, GLenum *types, GLuint *ids, GLenum
    *severities, GLsizei *lengths, GLchar *messageLog)': takes the address of
    numbers Qt writes, 'GLchar', and Python cannot know how many Qt writes
    there.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glGetDebugMessageLog' has no cute function "
        "yet. Qt's 'GLuint "
        "QOpenGLExtraFunctions::glGetDebugMessageLog(GLuint count, GLsizei "
        "bufSize, GLenum *sources, GLenum *types, GLuint *ids, GLenum "
        "*severities, GLsizei *lengths, GLchar *messageLog)': takes the "
        "address of numbers Qt writes, 'GLchar', and Python cannot know how "
        "many Qt writes there.")

  @staticmethod
  def glGetFragDataLocation(*__, **_) -> Never:
    """
    Qt's 'GLint QOpenGLExtraFunctions::glGetFragDataLocation(GLuint program,
    const GLchar *name)': takes the address of numbers, 'GLchar', whose size
    is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glGetFragDataLocation' has no cute function "
        "yet. Qt's 'GLint "
        "QOpenGLExtraFunctions::glGetFragDataLocation(GLuint program, const "
        "GLchar *name)': takes the address of numbers, 'GLchar', whose size "
        "is not the same on every system.")

  @staticmethod
  def glGetObjectLabel(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glGetObjectLabel(GLenum identifier,
    GLuint name, GLsizei bufSize, GLsizei *length, GLchar *label)': takes the
    address of numbers Qt writes, 'GLchar', and Python cannot know how many
    Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glGetObjectLabel' has no cute function yet. "
        "Qt's 'void QOpenGLExtraFunctions::glGetObjectLabel(GLenum "
        "identifier, GLuint name, GLsizei bufSize, GLsizei *length, GLchar "
        "*label)': takes the address of numbers Qt writes, 'GLchar', and "
        "Python cannot know how many Qt writes there.")

  @staticmethod
  def glGetObjectPtrLabel(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glGetObjectPtrLabel(const void *ptr,
    GLsizei bufSize, GLsizei *length, GLchar *label)': names 'void', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glGetObjectPtrLabel' has no cute function "
        "yet. Qt's 'void QOpenGLExtraFunctions::glGetObjectPtrLabel(const "
        "void *ptr, GLsizei bufSize, GLsizei *length, GLchar *label)': "
        "names 'void', which has no cute class yet.")

  @staticmethod
  def glGetPointerv(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glGetPointerv(GLenum pname, void
    **params)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glGetPointerv' has no cute function yet. "
        "Qt's 'void QOpenGLExtraFunctions::glGetPointerv(GLenum pname, void "
        "**params)': takes a type Python has no way to hand over yet.")

  @staticmethod
  def glGetProgramBinary(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glGetProgramBinary(GLuint program,
    GLsizei bufSize, GLsizei *length, GLenum *binaryFormat, void *binary)':
    names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glGetProgramBinary' has no cute function "
        "yet. Qt's 'void QOpenGLExtraFunctions::glGetProgramBinary(GLuint "
        "program, GLsizei bufSize, GLsizei *length, GLenum *binaryFormat, "
        "void *binary)': names 'void', which has no cute class yet.")

  @staticmethod
  def glGetProgramPipelineInfoLog(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glGetProgramPipelineInfoLog(GLuint
    pipeline, GLsizei bufSize, GLsizei *length, GLchar *infoLog)': takes the
    address of numbers Qt writes, 'GLchar', and Python cannot know how many
    Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glGetProgramPipelineInfoLog' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLExtraFunctions::glGetProgramPipelineInfoLog(GLuint "
        "pipeline, GLsizei bufSize, GLsizei *length, GLchar *infoLog)': "
        "takes the address of numbers Qt writes, 'GLchar', and Python "
        "cannot know how many Qt writes there.")

  @staticmethod
  def glGetProgramResourceIndex(*__, **_) -> Never:
    """
    Qt's 'GLuint QOpenGLExtraFunctions::glGetProgramResourceIndex(GLuint
    program, GLenum programInterface, const GLchar *name)': takes the address
    of numbers, 'GLchar', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glGetProgramResourceIndex' has no cute "
        "function yet. Qt's 'GLuint "
        "QOpenGLExtraFunctions::glGetProgramResourceIndex(GLuint program, "
        "GLenum programInterface, const GLchar *name)': takes the address "
        "of numbers, 'GLchar', whose size is not the same on every system.")

  @staticmethod
  def glGetProgramResourceLocation(*__, **_) -> Never:
    """
    Qt's 'GLint QOpenGLExtraFunctions::glGetProgramResourceLocation(GLuint
    program, GLenum programInterface, const GLchar *name)': takes the address
    of numbers, 'GLchar', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glGetProgramResourceLocation' has no cute "
        "function yet. Qt's 'GLint "
        "QOpenGLExtraFunctions::glGetProgramResourceLocation(GLuint "
        "program, GLenum programInterface, const GLchar *name)': takes the "
        "address of numbers, 'GLchar', whose size is not the same on every "
        "system.")

  @staticmethod
  def glGetProgramResourceName(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glGetProgramResourceName(GLuint
    program, GLenum programInterface, GLuint index, GLsizei bufSize, GLsizei
    *length, GLchar *name)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glGetProgramResourceName' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLExtraFunctions::glGetProgramResourceName(GLuint program, "
        "GLenum programInterface, GLuint index, GLsizei bufSize, GLsizei "
        "*length, GLchar *name)': takes the address of numbers Qt writes, "
        "'GLchar', and Python cannot know how many Qt writes there.")

  @staticmethod
  def glGetStringi(*__, **_) -> Never:
    """
    Qt's 'const GLubyte *QOpenGLExtraFunctions::glGetStringi(GLenum name,
    GLuint index)': gives 'unsigned char', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glGetStringi' has no cute function yet. "
        "Qt's 'const GLubyte *QOpenGLExtraFunctions::glGetStringi(GLenum "
        "name, GLuint index)': gives 'unsigned char', which has no cute "
        "class yet.")

  @staticmethod
  def glGetSynciv(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glGetSynciv(GLsync sync, GLenum pname,
    GLsizei bufSize, GLsizei *length, GLint *values)': names 'struct
    __GLsync', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glGetSynciv' has no cute function yet. Qt's "
        "'void QOpenGLExtraFunctions::glGetSynciv(GLsync sync, GLenum "
        "pname, GLsizei bufSize, GLsizei *length, GLint *values)': names "
        "'struct __GLsync', which has no cute class yet.")

  @staticmethod
  def glGetTransformFeedbackVarying(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glGetTransformFeedbackVarying(GLuint
    program, GLuint index, GLsizei bufSize, GLsizei *length, GLsizei *size,
    GLenum *type, GLchar *name)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glGetTransformFeedbackVarying' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLExtraFunctions::glGetTransformFeedbackVarying(GLuint "
        "program, GLuint index, GLsizei bufSize, GLsizei *length, GLsizei "
        "*size, GLenum *type, GLchar *name)': takes the address of numbers "
        "Qt writes, 'GLchar', and Python cannot know how many Qt writes "
        "there.")

  @staticmethod
  def glGetUniformBlockIndex(*__, **_) -> Never:
    """
    Qt's 'GLuint QOpenGLExtraFunctions::glGetUniformBlockIndex(GLuint
    program, const GLchar *uniformBlockName)': takes the address of numbers,
    'GLchar', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glGetUniformBlockIndex' has no cute "
        "function yet. Qt's 'GLuint "
        "QOpenGLExtraFunctions::glGetUniformBlockIndex(GLuint program, "
        "const GLchar *uniformBlockName)': takes the address of numbers, "
        "'GLchar', whose size is not the same on every system.")

  @staticmethod
  def glGetUniformIndices(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glGetUniformIndices(GLuint program,
    GLsizei uniformCount, const GLchar *const *uniformNames, GLuint
    *uniformIndices)': names 'GLchar *const', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glGetUniformIndices' has no cute function "
        "yet. Qt's 'void QOpenGLExtraFunctions::glGetUniformIndices(GLuint "
        "program, GLsizei uniformCount, const GLchar *const *uniformNames, "
        "GLuint *uniformIndices)': names 'GLchar *const', which has no cute "
        "class yet.")

  @staticmethod
  def glIsSync(*__, **_) -> Never:
    """
    Qt's 'GLboolean QOpenGLExtraFunctions::glIsSync(GLsync sync)': names
    'struct __GLsync', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glIsSync' has no cute function yet. Qt's "
        "'GLboolean QOpenGLExtraFunctions::glIsSync(GLsync sync)': names "
        "'struct __GLsync', which has no cute class yet.")

  @staticmethod
  def glMapBufferRange(*__, **_) -> Never:
    """
    Qt's 'void *QOpenGLExtraFunctions::glMapBufferRange(GLenum target,
    GLintptr offset, GLsizeiptr length, GLbitfield access)': gives 'void',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glMapBufferRange' has no cute function yet. "
        "Qt's 'void *QOpenGLExtraFunctions::glMapBufferRange(GLenum target, "
        "GLintptr offset, GLsizeiptr length, GLbitfield access)': gives "
        "'void', which has no cute class yet.")

  @staticmethod
  def glObjectLabel(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glObjectLabel(GLenum identifier, GLuint
    name, GLsizei length, const GLchar *label)': takes the address of
    numbers, 'GLchar', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glObjectLabel' has no cute function yet. "
        "Qt's 'void QOpenGLExtraFunctions::glObjectLabel(GLenum identifier, "
        "GLuint name, GLsizei length, const GLchar *label)': takes the "
        "address of numbers, 'GLchar', whose size is not the same on every "
        "system.")

  @staticmethod
  def glObjectPtrLabel(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glObjectPtrLabel(const void *ptr,
    GLsizei length, const GLchar *label)': names 'void', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glObjectPtrLabel' has no cute function yet. "
        "Qt's 'void QOpenGLExtraFunctions::glObjectPtrLabel(const void "
        "*ptr, GLsizei length, const GLchar *label)': names 'void', which "
        "has no cute class yet.")

  @staticmethod
  def glProgramBinary(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glProgramBinary(GLuint program, GLenum
    binaryFormat, const void *binary, GLsizei length)': names 'void', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glProgramBinary' has no cute function yet. "
        "Qt's 'void QOpenGLExtraFunctions::glProgramBinary(GLuint program, "
        "GLenum binaryFormat, const void *binary, GLsizei length)': names "
        "'void', which has no cute class yet.")

  @staticmethod
  def glPushDebugGroup(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glPushDebugGroup(GLenum source, GLuint
    id, GLsizei length, const GLchar *message)': takes the address of
    numbers, 'GLchar', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glPushDebugGroup' has no cute function yet. "
        "Qt's 'void QOpenGLExtraFunctions::glPushDebugGroup(GLenum source, "
        "GLuint id, GLsizei length, const GLchar *message)': takes the "
        "address of numbers, 'GLchar', whose size is not the same on every "
        "system.")

  @staticmethod
  def glReadnPixels(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glReadnPixels(GLint x, GLint y, GLsizei
    width, GLsizei height, GLenum format, GLenum type, GLsizei bufSize, void
    *data)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glReadnPixels' has no cute function yet. "
        "Qt's 'void QOpenGLExtraFunctions::glReadnPixels(GLint x, GLint y, "
        "GLsizei width, GLsizei height, GLenum format, GLenum type, GLsizei "
        "bufSize, void *data)': names 'void', which has no cute class yet.")

  @staticmethod
  def glTexImage3D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glTexImage3D(GLenum target, GLint
    level, GLint internalformat, GLsizei width, GLsizei height, GLsizei
    depth, GLint border, GLenum format, GLenum type, const void *pixels)':
    names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glTexImage3D' has no cute function yet. "
        "Qt's 'void QOpenGLExtraFunctions::glTexImage3D(GLenum target, "
        "GLint level, GLint internalformat, GLsizei width, GLsizei height, "
        "GLsizei depth, GLint border, GLenum format, GLenum type, const "
        "void *pixels)': names 'void', which has no cute class yet.")

  @staticmethod
  def glTexSubImage3D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glTexSubImage3D(GLenum target, GLint
    level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei width,
    GLsizei height, GLsizei depth, GLenum format, GLenum type, const void
    *pixels)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glTexSubImage3D' has no cute function yet. "
        "Qt's 'void QOpenGLExtraFunctions::glTexSubImage3D(GLenum target, "
        "GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei "
        "width, GLsizei height, GLsizei depth, GLenum format, GLenum type, "
        "const void *pixels)': names 'void', which has no cute class yet.")

  @staticmethod
  def glTransformFeedbackVaryings(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glTransformFeedbackVaryings(GLuint
    program, GLsizei count, const GLchar *const *varyings, GLenum
    bufferMode)': names 'GLchar *const', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glTransformFeedbackVaryings' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLExtraFunctions::glTransformFeedbackVaryings(GLuint program, "
        "GLsizei count, const GLchar *const *varyings, GLenum bufferMode)': "
        "names 'GLchar *const', which has no cute class yet.")

  @staticmethod
  def glVertexAttribIPointer(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glVertexAttribIPointer(GLuint index,
    GLint size, GLenum type, GLsizei stride, const void *pointer)': names
    'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glVertexAttribIPointer' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLExtraFunctions::glVertexAttribIPointer(GLuint index, GLint "
        "size, GLenum type, GLsizei stride, const void *pointer)': names "
        "'void', which has no cute class yet.")

  @staticmethod
  def glWaitSync(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLExtraFunctions::glWaitSync(GLsync sync, GLbitfield
    flags, GLuint64 timeout)': names 'struct __GLsync', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QOpenGLExtraFunctions.glWaitSync' has no cute function yet. Qt's "
        "'void QOpenGLExtraFunctions::glWaitSync(GLsync sync, GLbitfield "
        "flags, GLuint64 timeout)': names 'struct __GLsync', which has no "
        "cute class yet.")
