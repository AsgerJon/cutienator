"""
QOpenGLFunctions_4_3_Core binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/qopenglfunctions_4_3_core.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QAbstractOpenGLFunctions

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtGui import QOpenGLContext
  from . import QOpenGLVersionProfile
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpenGLContext = WAIT['QOpenGLContext']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpenGLFunctions_4_3_Core(QAbstractOpenGLFunctions):
  """
  The cute side of Qt's QOpenGLFunctions_4_3_Core: a plain Python object
  standing in front of one C++ QOpenGLFunctions_4_3_Core.

  It is built on the cute 'QAbstractOpenGLFunctions', as Qt's
  QOpenGLFunctions_4_3_Core is built on Qt's QAbstractOpenGLFunctions, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_4_3_Core that has a ritual and that
  Python can call so far, 389 names in all: 'initializeOpenGLFunctions',
  'glViewport', 'glDepthRange', 'glIsEnabled', 'glGetTexLevelParameteriv',
  'glGetTexLevelParameterfv', 'glGetTexParameteriv', 'glGetTexParameterfv',
  'glGetIntegerv', 'glGetFloatv', 'glGetError', 'glGetDoublev',
  'glGetBooleanv', 'glReadBuffer', 'glPixelStorei', 'glPixelStoref',
  'glDepthFunc', 'glStencilOp', 'glStencilFunc', 'glLogicOp', 'glBlendFunc',
  'glFlush', 'glFinish', 'glEnable', 'glDisable', 'glDepthMask',
  'glColorMask', 'glStencilMask', 'glClearDepth', 'glClearStencil',
  'glClearColor', 'glClear', 'glDrawBuffer', 'glTexParameteriv',
  'glTexParameteri', 'glTexParameterfv', 'glTexParameterf', 'glScissor',
  'glPolygonMode', 'glPointSize', 'glLineWidth', 'glHint', 'glFrontFace',
  'glCullFace', 'glIsTexture', 'glGenTextures', 'glDeleteTextures',
  'glBindTexture', 'glCopyTexSubImage2D', 'glCopyTexSubImage1D',
  'glCopyTexImage2D', 'glCopyTexImage1D', 'glPolygonOffset', 'glDrawArrays',
  'glCopyTexSubImage3D', 'glBlendEquation', 'glBlendColor',
  'glSampleCoverage', 'glActiveTexture', 'glPointParameteriv',
  'glPointParameteri', 'glPointParameterfv', 'glPointParameterf',
  'glMultiDrawArrays', 'glBlendFuncSeparate', 'glGetBufferParameteriv',
  'glUnmapBuffer', 'glIsBuffer', 'glGenBuffers', 'glDeleteBuffers',
  'glBindBuffer', 'glGetQueryObjectuiv', 'glGetQueryObjectiv',
  'glGetQueryiv', 'glEndQuery', 'glBeginQuery', 'glIsQuery',
  'glDeleteQueries', 'glGenQueries', 'glValidateProgram',
  'glUniformMatrix4fv', 'glUniformMatrix3fv', 'glUniformMatrix2fv',
  'glUniform4iv', 'glUniform3iv', 'glUniform2iv', 'glUniform1iv',
  'glUniform4fv', 'glUniform3fv', 'glUniform2fv', 'glUniform1fv',
  'glUniform4i', 'glUniform3i', 'glUniform2i', 'glUniform1i', 'glUniform4f',
  'glUniform3f', 'glUniform2f', 'glUniform1f', 'glUseProgram',
  'glLinkProgram', 'glIsShader', 'glIsProgram', 'glGetVertexAttribiv',
  'glGetVertexAttribfv', 'glGetVertexAttribdv', 'glGetUniformiv',
  'glGetUniformfv', 'glGetShaderiv', 'glGetProgramiv',
  'glGetAttachedShaders', 'glEnableVertexAttribArray',
  'glDisableVertexAttribArray', 'glDetachShader', 'glDeleteShader',
  'glDeleteProgram', 'glCreateShader', 'glCreateProgram', 'glCompileShader',
  'glAttachShader', 'glStencilMaskSeparate', 'glStencilFuncSeparate',
  'glStencilOpSeparate', 'glDrawBuffers', 'glBlendEquationSeparate',
  'glUniformMatrix4x3fv', 'glUniformMatrix3x4fv', 'glUniformMatrix4x2fv',
  'glUniformMatrix2x4fv', 'glUniformMatrix3x2fv', 'glUniformMatrix2x3fv',
  'glIsVertexArray', 'glGenVertexArrays', 'glDeleteVertexArrays',
  'glBindVertexArray', 'glFlushMappedBufferRange',
  'glFramebufferTextureLayer', 'glRenderbufferStorageMultisample',
  'glBlitFramebuffer', 'glGenerateMipmap',
  'glGetFramebufferAttachmentParameteriv', 'glFramebufferRenderbuffer',
  'glFramebufferTexture3D', 'glFramebufferTexture2D',
  'glFramebufferTexture1D', 'glCheckFramebufferStatus', 'glGenFramebuffers',
  'glDeleteFramebuffers', 'glBindFramebuffer', 'glIsFramebuffer',
  'glGetRenderbufferParameteriv', 'glRenderbufferStorage',
  'glGenRenderbuffers', 'glDeleteRenderbuffers', 'glBindRenderbuffer',
  'glIsRenderbuffer', 'glClearBufferfi', 'glClearBufferfv',
  'glClearBufferuiv', 'glClearBufferiv', 'glGetTexParameterIuiv',
  'glGetTexParameterIiv', 'glTexParameterIuiv', 'glTexParameterIiv',
  'glUniform4uiv', 'glUniform3uiv', 'glUniform2uiv', 'glUniform1uiv',
  'glUniform4ui', 'glUniform3ui', 'glUniform2ui', 'glUniform1ui',
  'glGetUniformuiv', 'glGetVertexAttribIuiv', 'glGetVertexAttribIiv',
  'glEndConditionalRender', 'glBeginConditionalRender', 'glClampColor',
  'glBindBufferBase', 'glBindBufferRange', 'glEndTransformFeedback',
  'glBeginTransformFeedback', 'glIsEnabledi', 'glDisablei', 'glEnablei',
  'glGetIntegeri_v', 'glGetBooleani_v', 'glColorMaski',
  'glCopyBufferSubData', 'glUniformBlockBinding',
  'glGetActiveUniformBlockiv', 'glGetActiveUniformsiv',
  'glPrimitiveRestartIndex', 'glTexBuffer', 'glDrawArraysInstanced',
  'glSampleMaski', 'glGetMultisamplefv', 'glTexImage3DMultisample',
  'glTexImage2DMultisample', 'glGetInteger64v', 'glProvokingVertex',
  'glFramebufferTexture', 'glGetBufferParameteri64v', 'glGetInteger64i_v',
  'glVertexAttribP4uiv', 'glVertexAttribP4ui', 'glVertexAttribP3uiv',
  'glVertexAttribP3ui', 'glVertexAttribP2uiv', 'glVertexAttribP2ui',
  'glVertexAttribP1uiv', 'glVertexAttribP1ui', 'glGetQueryObjectui64v',
  'glGetQueryObjecti64v', 'glQueryCounter', 'glGetSamplerParameterIuiv',
  'glGetSamplerParameterfv', 'glGetSamplerParameterIiv',
  'glGetSamplerParameteriv', 'glSamplerParameterIuiv',
  'glSamplerParameterIiv', 'glSamplerParameterfv', 'glSamplerParameterf',
  'glSamplerParameteriv', 'glSamplerParameteri', 'glBindSampler',
  'glIsSampler', 'glDeleteSamplers', 'glGenSamplers',
  'glVertexAttribDivisor', 'glGetQueryIndexediv', 'glEndQueryIndexed',
  'glBeginQueryIndexed', 'glDrawTransformFeedbackStream',
  'glDrawTransformFeedback', 'glResumeTransformFeedback',
  'glPauseTransformFeedback', 'glIsTransformFeedback',
  'glGenTransformFeedbacks', 'glDeleteTransformFeedbacks',
  'glBindTransformFeedback', 'glPatchParameterfv', 'glPatchParameteri',
  'glGetProgramStageiv', 'glGetUniformSubroutineuiv',
  'glUniformSubroutinesuiv', 'glGetActiveSubroutineUniformiv',
  'glGetUniformdv', 'glUniformMatrix4x3dv', 'glUniformMatrix4x2dv',
  'glUniformMatrix3x4dv', 'glUniformMatrix3x2dv', 'glUniformMatrix2x4dv',
  'glUniformMatrix2x3dv', 'glUniformMatrix4dv', 'glUniformMatrix3dv',
  'glUniformMatrix2dv', 'glUniform4dv', 'glUniform3dv', 'glUniform2dv',
  'glUniform1dv', 'glUniform4d', 'glUniform3d', 'glUniform2d', 'glUniform1d',
  'glBlendFuncSeparatei', 'glBlendFunci', 'glBlendEquationSeparatei',
  'glBlendEquationi', 'glMinSampleShading', 'glGetDoublei_v',
  'glGetFloati_v', 'glDepthRangeIndexed', 'glDepthRangeArrayv',
  'glScissorIndexedv', 'glScissorIndexed', 'glScissorArrayv',
  'glViewportIndexedfv', 'glViewportIndexedf', 'glViewportArrayv',
  'glGetVertexAttribLdv', 'glVertexAttribL4dv', 'glVertexAttribL3dv',
  'glVertexAttribL2dv', 'glVertexAttribL1dv', 'glVertexAttribL4d',
  'glVertexAttribL3d', 'glVertexAttribL2d', 'glVertexAttribL1d',
  'glValidateProgramPipeline', 'glProgramUniformMatrix4x3dv',
  'glProgramUniformMatrix3x4dv', 'glProgramUniformMatrix4x2dv',
  'glProgramUniformMatrix2x4dv', 'glProgramUniformMatrix3x2dv',
  'glProgramUniformMatrix2x3dv', 'glProgramUniformMatrix4x3fv',
  'glProgramUniformMatrix3x4fv', 'glProgramUniformMatrix4x2fv',
  'glProgramUniformMatrix2x4fv', 'glProgramUniformMatrix3x2fv',
  'glProgramUniformMatrix2x3fv', 'glProgramUniformMatrix4dv',
  'glProgramUniformMatrix3dv', 'glProgramUniformMatrix2dv',
  'glProgramUniformMatrix4fv', 'glProgramUniformMatrix3fv',
  'glProgramUniformMatrix2fv', 'glProgramUniform4uiv', 'glProgramUniform4ui',
  'glProgramUniform4dv', 'glProgramUniform4d', 'glProgramUniform4fv',
  'glProgramUniform4f', 'glProgramUniform4iv', 'glProgramUniform4i',
  'glProgramUniform3uiv', 'glProgramUniform3ui', 'glProgramUniform3dv',
  'glProgramUniform3d', 'glProgramUniform3fv', 'glProgramUniform3f',
  'glProgramUniform3iv', 'glProgramUniform3i', 'glProgramUniform2uiv',
  'glProgramUniform2ui', 'glProgramUniform2dv', 'glProgramUniform2d',
  'glProgramUniform2fv', 'glProgramUniform2f', 'glProgramUniform2iv',
  'glProgramUniform2i', 'glProgramUniform1uiv', 'glProgramUniform1ui',
  'glProgramUniform1dv', 'glProgramUniform1d', 'glProgramUniform1fv',
  'glProgramUniform1f', 'glProgramUniform1iv', 'glProgramUniform1i',
  'glGetProgramPipelineiv', 'glIsProgramPipeline', 'glGenProgramPipelines',
  'glDeleteProgramPipelines', 'glBindProgramPipeline',
  'glActiveShaderProgram', 'glUseProgramStages', 'glProgramParameteri',
  'glClearDepthf', 'glDepthRangef', 'glGetShaderPrecisionFormat',
  'glReleaseShaderCompiler', 'glTexStorage3D', 'glTexStorage2D',
  'glTexStorage1D', 'glMemoryBarrier', 'glBindImageTexture',
  'glGetActiveAtomicCounterBufferiv', 'glGetInternalformativ',
  'glDrawTransformFeedbackStreamInstanced',
  'glDrawTransformFeedbackInstanced', 'glDrawArraysInstancedBaseInstance',
  'glTexStorage3DMultisample', 'glTexStorage2DMultisample',
  'glTexBufferRange', 'glShaderStorageBlockBinding',
  'glGetProgramResourceiv', 'glGetProgramInterfaceiv',
  'glInvalidateSubFramebuffer', 'glInvalidateFramebuffer',
  'glInvalidateBufferData', 'glInvalidateBufferSubData',
  'glInvalidateTexImage', 'glInvalidateTexSubImage',
  'glGetInternalformati64v', 'glGetFramebufferParameteriv',
  'glFramebufferParameteri', 'glVertexBindingDivisor',
  'glVertexAttribBinding', 'glVertexAttribLFormat', 'glVertexAttribIFormat',
  'glVertexAttribFormat', 'glBindVertexBuffer', 'glTextureView',
  'glCopyImageSubData', 'glDispatchComputeIndirect', 'glDispatchCompute',
  'isContextCompatible', 'versionProfile'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QOpenGLFunctions_4_3_Core
  that Python can read are attributes, 16 in all: 'd_1_0_Core', 'd_1_1_Core',
  'd_1_2_Core', 'd_1_3_Core', 'd_1_4_Core', 'd_1_5_Core', 'd_2_0_Core',
  'd_2_1_Core', 'd_3_0_Core', 'd_3_1_Core', 'd_3_2_Core', 'd_3_3_Core',
  'd_4_0_Core', 'd_4_1_Core', 'd_4_2_Core', 'd_4_3_Core'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLFunctions_4_3_Core::~QOpenGLFunctions_4_3_Core()': the
    destructor: Python never removes a C++ QOpenGLFunctions_4_3_Core.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glGetTexImage(GLenum target, GLint
    level, GLenum format, GLenum type, GLvoid *pixels)': names 'GLvoid',
    which has no cute class yet.
  - Qt's 'const GLubyte *QOpenGLFunctions_4_3_Core::glGetString(GLenum
    name)': gives 'unsigned char', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glReadPixels(GLint x, GLint y,
    GLsizei width, GLsizei height, GLenum format, GLenum type, GLvoid
    *pixels)': names 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glTexImage2D(GLenum target, GLint
    level, GLint internalformat, GLsizei width, GLsizei height, GLint border,
    GLenum format, GLenum type, const GLvoid *pixels)': names 'GLvoid', which
    has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glTexImage1D(GLenum target, GLint
    level, GLint internalformat, GLsizei width, GLint border, GLenum format,
    GLenum type, const GLvoid *pixels)': names 'GLvoid', which has no cute
    class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glTexSubImage2D(GLenum target,
    GLint level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei height,
    GLenum format, GLenum type, const GLvoid *pixels)': names 'GLvoid', which
    has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glTexSubImage1D(GLenum target,
    GLint level, GLint xoffset, GLsizei width, GLenum format, GLenum type,
    const GLvoid *pixels)': names 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glDrawElements(GLenum mode, GLsizei
    count, GLenum type, const GLvoid *indices)': names 'GLvoid', which has no
    cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glTexSubImage3D(GLenum target,
    GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei width,
    GLsizei height, GLsizei depth, GLenum format, GLenum type, const GLvoid
    *pixels)': names 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glTexImage3D(GLenum target, GLint
    level, GLint internalformat, GLsizei width, GLsizei height, GLsizei
    depth, GLint border, GLenum format, GLenum type, const GLvoid *pixels)':
    names 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glDrawRangeElements(GLenum mode,
    GLuint start, GLuint end, GLsizei count, GLenum type, const GLvoid
    *indices)': names 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glGetCompressedTexImage(GLenum
    target, GLint level, GLvoid *img)': names 'GLvoid', which has no cute
    class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glCompressedTexSubImage1D(GLenum
    target, GLint level, GLint xoffset, GLsizei width, GLenum format, GLsizei
    imageSize, const GLvoid *data)': names 'GLvoid', which has no cute class
    yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glCompressedTexSubImage2D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei
    height, GLenum format, GLsizei imageSize, const GLvoid *data)': names
    'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glCompressedTexSubImage3D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei
    width, GLsizei height, GLsizei depth, GLenum format, GLsizei imageSize,
    const GLvoid *data)': names 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glCompressedTexImage1D(GLenum
    target, GLint level, GLenum internalformat, GLsizei width, GLint border,
    GLsizei imageSize, const GLvoid *data)': names 'GLvoid', which has no
    cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glCompressedTexImage2D(GLenum
    target, GLint level, GLenum internalformat, GLsizei width, GLsizei
    height, GLint border, GLsizei imageSize, const GLvoid *data)': names
    'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glCompressedTexImage3D(GLenum
    target, GLint level, GLenum internalformat, GLsizei width, GLsizei
    height, GLsizei depth, GLint border, GLsizei imageSize, const GLvoid
    *data)': names 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glMultiDrawElements(GLenum mode,
    const GLsizei *count, GLenum type, const GLvoid *const *indices, GLsizei
    drawcount)': names 'GLvoid *const', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glGetBufferPointerv(GLenum target,
    GLenum pname, GLvoid **params)': takes a type Python has no way to hand
    over yet.
  - Qt's 'GLvoid *QOpenGLFunctions_4_3_Core::glMapBuffer(GLenum target,
    GLenum access)': gives 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glGetBufferSubData(GLenum target,
    GLintptr offset, GLsizeiptr size, GLvoid *data)': names 'GLvoid', which
    has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glBufferSubData(GLenum target,
    GLintptr offset, GLsizeiptr size, const GLvoid *data)': names 'GLvoid',
    which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glBufferData(GLenum target,
    GLsizeiptr size, const GLvoid *data, GLenum usage)': names 'GLvoid',
    which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribPointer(GLuint index,
    GLint size, GLenum type, GLboolean normalized, GLsizei stride, const
    GLvoid *pointer)': names 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glShaderSource(GLuint shader,
    GLsizei count, const GLchar *const *string, const GLint *length)': names
    'GLchar *const', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glGetVertexAttribPointerv(GLuint
    index, GLenum pname, GLvoid **pointer)': takes a type Python has no way
    to hand over yet.
  - Qt's 'GLint QOpenGLFunctions_4_3_Core::glGetUniformLocation(GLuint
    program, const GLchar *name)': takes the address of numbers, 'GLchar',
    whose size is not the same on every system.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glGetShaderSource(GLuint shader,
    GLsizei bufSize, GLsizei *length, GLchar *source)': takes the address of
    numbers Qt writes, 'GLchar', and Python cannot know how many Qt writes
    there.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glGetShaderInfoLog(GLuint shader,
    GLsizei bufSize, GLsizei *length, GLchar *infoLog)': takes the address of
    numbers Qt writes, 'GLchar', and Python cannot know how many Qt writes
    there.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glGetProgramInfoLog(GLuint program,
    GLsizei bufSize, GLsizei *length, GLchar *infoLog)': takes the address of
    numbers Qt writes, 'GLchar', and Python cannot know how many Qt writes
    there.
  - Qt's 'GLint QOpenGLFunctions_4_3_Core::glGetAttribLocation(GLuint
    program, const GLchar *name)': takes the address of numbers, 'GLchar',
    whose size is not the same on every system.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glGetActiveUniform(GLuint program,
    GLuint index, GLsizei bufSize, GLsizei *length, GLint *size, GLenum
    *type, GLchar *name)': takes the address of numbers Qt writes, 'GLchar',
    and Python cannot know how many Qt writes there.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glGetActiveAttrib(GLuint program,
    GLuint index, GLsizei bufSize, GLsizei *length, GLint *size, GLenum
    *type, GLchar *name)': takes the address of numbers Qt writes, 'GLchar',
    and Python cannot know how many Qt writes there.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glBindAttribLocation(GLuint
    program, GLuint index, const GLchar *name)': takes the address of
    numbers, 'GLchar', whose size is not the same on every system.
  - Qt's 'GLvoid *QOpenGLFunctions_4_3_Core::glMapBufferRange(GLenum target,
    GLintptr offset, GLsizeiptr length, GLbitfield access)': gives 'GLvoid',
    which has no cute class yet.
  - Qt's 'const GLubyte *QOpenGLFunctions_4_3_Core::glGetStringi(GLenum name,
    GLuint index)': gives 'unsigned char', which has no cute class yet.
  - Qt's 'GLint QOpenGLFunctions_4_3_Core::glGetFragDataLocation(GLuint
    program, const GLchar *name)': takes the address of numbers, 'GLchar',
    whose size is not the same on every system.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glBindFragDataLocation(GLuint
    program, GLuint color, const GLchar *name)': takes the address of
    numbers, 'GLchar', whose size is not the same on every system.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribIPointer(GLuint
    index, GLint size, GLenum type, GLsizei stride, const GLvoid *pointer)':
    names 'GLvoid', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_3_Core::glGetTransformFeedbackVarying(GLuint program,
    GLuint index, GLsizei bufSize, GLsizei *length, GLsizei *size, GLenum
    *type, GLchar *name)': takes the address of numbers Qt writes, 'GLchar',
    and Python cannot know how many Qt writes there.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glTransformFeedbackVaryings(GLuint
    program, GLsizei count, const GLchar *const *varyings, GLenum
    bufferMode)': names 'GLchar *const', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glGetActiveUniformBlockName(GLuint
    program, GLuint uniformBlockIndex, GLsizei bufSize, GLsizei *length,
    GLchar *uniformBlockName)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
  - Qt's 'GLuint QOpenGLFunctions_4_3_Core::glGetUniformBlockIndex(GLuint
    program, const GLchar *uniformBlockName)': takes the address of numbers,
    'GLchar', whose size is not the same on every system.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glGetActiveUniformName(GLuint
    program, GLuint uniformIndex, GLsizei bufSize, GLsizei *length, GLchar
    *uniformName)': takes the address of numbers Qt writes, 'GLchar', and
    Python cannot know how many Qt writes there.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glGetUniformIndices(GLuint program,
    GLsizei uniformCount, const GLchar *const *uniformNames, GLuint
    *uniformIndices)': names 'GLchar *const', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glDrawElementsInstanced(GLenum
    mode, GLsizei count, GLenum type, const GLvoid *indices, GLsizei
    instancecount)': names 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glGetSynciv(GLsync sync, GLenum
    pname, GLsizei bufSize, GLsizei *length, GLint *values)': names 'struct
    __GLsync', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glWaitSync(GLsync sync, GLbitfield
    flags, GLuint64 timeout)': names 'struct __GLsync', which has no cute
    class yet.
  - Qt's 'GLenum QOpenGLFunctions_4_3_Core::glClientWaitSync(GLsync sync,
    GLbitfield flags, GLuint64 timeout)': names 'struct __GLsync', which has
    no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glDeleteSync(GLsync sync)': names
    'struct __GLsync', which has no cute class yet.
  - Qt's 'GLboolean QOpenGLFunctions_4_3_Core::glIsSync(GLsync sync)': names
    'struct __GLsync', which has no cute class yet.
  - Qt's 'GLsync QOpenGLFunctions_4_3_Core::glFenceSync(GLenum condition,
    GLbitfield flags)': gives a type Python has no way to take yet.
  - Qt's 'void
    QOpenGLFunctions_4_3_Core::glMultiDrawElementsBaseVertex(GLenum mode,
    const GLsizei *count, GLenum type, const GLvoid *const *indices, GLsizei
    drawcount, const GLint *basevertex)': names 'GLvoid *const', which has no
    cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_3_Core::glDrawElementsInstancedBaseVertex(GLenum mode,
    GLsizei count, GLenum type, const GLvoid *indices, GLsizei instancecount,
    GLint basevertex)': names 'GLvoid', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_3_Core::glDrawRangeElementsBaseVertex(GLenum mode,
    GLuint start, GLuint end, GLsizei count, GLenum type, const GLvoid
    *indices, GLint basevertex)': names 'GLvoid', which has no cute class
    yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glDrawElementsBaseVertex(GLenum
    mode, GLsizei count, GLenum type, const GLvoid *indices, GLint
    basevertex)': names 'GLvoid', which has no cute class yet.
  - Qt's 'GLint QOpenGLFunctions_4_3_Core::glGetFragDataIndex(GLuint program,
    const GLchar *name)': takes the address of numbers, 'GLchar', whose size
    is not the same on every system.
  - Qt's 'void
    QOpenGLFunctions_4_3_Core::glBindFragDataLocationIndexed(GLuint program,
    GLuint colorNumber, GLuint index, const GLchar *name)': takes the address
    of numbers, 'GLchar', whose size is not the same on every system.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glGetActiveSubroutineName(GLuint
    program, GLenum shadertype, GLuint index, GLsizei bufsize, GLsizei
    *length, GLchar *name)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
  - Qt's 'void
    QOpenGLFunctions_4_3_Core::glGetActiveSubroutineUniformName(GLuint
    program, GLenum shadertype, GLuint index, GLsizei bufsize, GLsizei
    *length, GLchar *name)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
  - Qt's 'GLuint QOpenGLFunctions_4_3_Core::glGetSubroutineIndex(GLuint
    program, GLenum shadertype, const GLchar *name)': takes the address of
    numbers, 'GLchar', whose size is not the same on every system.
  - Qt's 'GLint
    QOpenGLFunctions_4_3_Core::glGetSubroutineUniformLocation(GLuint program,
    GLenum shadertype, const GLchar *name)': takes the address of numbers,
    'GLchar', whose size is not the same on every system.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glDrawElementsIndirect(GLenum mode,
    GLenum type, const GLvoid *indirect)': names 'GLvoid', which has no cute
    class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glDrawArraysIndirect(GLenum mode,
    const GLvoid *indirect)': names 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribLPointer(GLuint
    index, GLint size, GLenum type, GLsizei stride, const GLvoid *pointer)':
    names 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glGetProgramPipelineInfoLog(GLuint
    pipeline, GLsizei bufSize, GLsizei *length, GLchar *infoLog)': takes the
    address of numbers Qt writes, 'GLchar', and Python cannot know how many
    Qt writes there.
  - Qt's 'GLuint QOpenGLFunctions_4_3_Core::glCreateShaderProgramv(GLenum
    type, GLsizei count, const GLchar *const *strings)': names 'GLchar
    *const', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glProgramBinary(GLuint program,
    GLenum binaryFormat, const GLvoid *binary, GLsizei length)': names
    'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glGetProgramBinary(GLuint program,
    GLsizei bufSize, GLsizei *length, GLenum *binaryFormat, GLvoid *binary)':
    names 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glShaderBinary(GLsizei count, const
    GLuint *shaders, GLenum binaryformat, const GLvoid *binary, GLsizei
    length)': names 'GLvoid', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_3_Core::glDrawElementsInstancedBaseVertexBaseInstance(
    GLenum mode, GLsizei count, GLenum type, const void *indices, GLsizei
    instancecount, GLint basevertex, GLuint baseinstance)': names 'void',
    which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_3_Core::glDrawElementsInstancedBaseInstance(GLenum
    mode, GLsizei count, GLenum type, const void *indices, GLsizei
    instancecount, GLuint baseinstance)': names 'void', which has no cute
    class yet.
  - Qt's 'GLint
    QOpenGLFunctions_4_3_Core::glGetProgramResourceLocationIndex(GLuint
    program, GLenum programInterface, const GLchar *name)': takes the address
    of numbers, 'GLchar', whose size is not the same on every system.
  - Qt's 'GLint
    QOpenGLFunctions_4_3_Core::glGetProgramResourceLocation(GLuint program,
    GLenum programInterface, const GLchar *name)': takes the address of
    numbers, 'GLchar', whose size is not the same on every system.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glGetProgramResourceName(GLuint
    program, GLenum programInterface, GLuint index, GLsizei bufSize, GLsizei
    *length, GLchar *name)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
  - Qt's 'GLuint QOpenGLFunctions_4_3_Core::glGetProgramResourceIndex(GLuint
    program, GLenum programInterface, const GLchar *name)': takes the address
    of numbers, 'GLchar', whose size is not the same on every system.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glMultiDrawElementsIndirect(GLenum
    mode, GLenum type, const void *indirect, GLsizei drawcount, GLsizei
    stride)': names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glMultiDrawArraysIndirect(GLenum
    mode, const void *indirect, GLsizei drawcount, GLsizei stride)': names
    'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glClearBufferSubData(GLenum target,
    GLenum internalformat, GLintptr offset, GLsizeiptr size, GLenum format,
    GLenum type, const void *data)': names 'void', which has no cute class
    yet.
  - Qt's 'void QOpenGLFunctions_4_3_Core::glClearBufferData(GLenum target,
    GLenum internalformat, GLenum format, GLenum type, const void *data)':
    names 'void', which has no cute class yet.

  What to expect
  --------------

  - The C++ QOpenGLFunctions_4_3_Core is created at the first use, not by
    'QOpenGLFunctions_4_3_Core(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOpenGLFunctions_4_3_Core.
  - Each name of Qt's QOpenGLFunctions_4_3_Core that has no cute function
    yet, 'glBindAttribLocation', 'glBindFragDataLocation',
    'glBindFragDataLocationIndexed', 'glBufferData', 'glBufferSubData',
    'glClearBufferData', 'glClearBufferSubData', 'glClientWaitSync',
    'glCompressedTexImage1D', 'glCompressedTexImage2D',
    'glCompressedTexImage3D', 'glCompressedTexSubImage1D',
    'glCompressedTexSubImage2D', 'glCompressedTexSubImage3D',
    'glCreateShaderProgramv', 'glDeleteSync', 'glDrawArraysIndirect',
    'glDrawElements', 'glDrawElementsBaseVertex', 'glDrawElementsIndirect',
    'glDrawElementsInstanced', 'glDrawElementsInstancedBaseInstance',
    'glDrawElementsInstancedBaseVertex',
    'glDrawElementsInstancedBaseVertexBaseInstance', 'glDrawRangeElements',
    'glDrawRangeElementsBaseVertex', 'glFenceSync', 'glGetActiveAttrib',
    'glGetActiveSubroutineName', 'glGetActiveSubroutineUniformName',
    'glGetActiveUniform', 'glGetActiveUniformBlockName',
    'glGetActiveUniformName', 'glGetAttribLocation', 'glGetBufferPointerv',
    'glGetBufferSubData', 'glGetCompressedTexImage', 'glGetFragDataIndex',
    'glGetFragDataLocation', 'glGetProgramBinary', 'glGetProgramInfoLog',
    'glGetProgramPipelineInfoLog', 'glGetProgramResourceIndex',
    'glGetProgramResourceLocation', 'glGetProgramResourceLocationIndex',
    'glGetProgramResourceName', 'glGetShaderInfoLog', 'glGetShaderSource',
    'glGetString', 'glGetStringi', 'glGetSubroutineIndex',
    'glGetSubroutineUniformLocation', 'glGetSynciv', 'glGetTexImage',
    'glGetTransformFeedbackVarying', 'glGetUniformBlockIndex',
    'glGetUniformIndices', 'glGetUniformLocation',
    'glGetVertexAttribPointerv', 'glIsSync', 'glMapBuffer',
    'glMapBufferRange', 'glMultiDrawArraysIndirect', 'glMultiDrawElements',
    'glMultiDrawElementsBaseVertex', 'glMultiDrawElementsIndirect',
    'glProgramBinary', 'glReadPixels', 'glShaderBinary', 'glShaderSource',
    'glTexImage1D', 'glTexImage2D', 'glTexImage3D', 'glTexSubImage1D',
    'glTexSubImage2D', 'glTexSubImage3D', 'glTransformFeedbackVaryings',
    'glVertexAttribIPointer', 'glVertexAttribLPointer',
    'glVertexAttribPointer', 'glWaitSync', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QOpenGLContext)
  @overload(NoneType)
  def isContextCompatible(context: Optional[QOpenGLContext]) -> bool:
    """
    Calls Qt's 'bool
    QOpenGLFunctions_4_3_Core::isContextCompatible(QOpenGLContext *context)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#isContextCompatible

    Parameters
    ----------

    context : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QOpenGLFunctions_4_3_Core::isContextCompatible(QOpenGLContext
    #      *context)
    return Rituals.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19isContextCompatibleEP14QOpen'
        'GLContext',
        CuteMixin._addressOf(context),
    )

  @staticmethod
  def versionProfile() -> QOpenGLVersionProfile:
    """
    Calls Qt's 'QOpenGLVersionProfile
    QOpenGLFunctions_4_3_Core::versionProfile()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#versionProfile

    Returns
    -------

    QOpenGLVersionProfile
      A new cute QOpenGLVersionProfile around the copy Qt gave back. Python
      owns it.
    """
    #  QOpenGLVersionProfile QOpenGLFunctions_4_3_Core::versionProfile()
    address = Rituals.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core14versionProfileEv',
    )
    from . import QOpenGLVersionProfile
    return QOpenGLVersionProfile._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_4_3_Core'

  #  A C++ QOpenGLFunctions_4_3_Core Python makes is of a C++ class of ours,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QOpenGLFunctions_4_3_Core'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLFunctions_4_3_Core, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  d_1_0_Core = Field()
  d_1_1_Core = Field()
  d_1_2_Core = Field()
  d_1_3_Core = Field()
  d_1_4_Core = Field()
  d_1_5_Core = Field()
  d_2_0_Core = Field()
  d_2_1_Core = Field()
  d_3_0_Core = Field()
  d_3_1_Core = Field()
  d_3_2_Core = Field()
  d_3_3_Core = Field()
  d_4_0_Core = Field()
  d_4_1_Core = Field()
  d_4_2_Core = Field()
  d_4_3_Core = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_1_0_Core.GET
  def _getD_1_0_Core(self) -> Optional[QOpenGLFunctions_1_0_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_0_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_1_0_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_0_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_1_0_Core
    address = self.uglySide.call(
        'ritual_get_25QOpenGLFunctions_4_3_Core10d_1_0_Core',
    )
    from . import QOpenGLFunctions_1_0_CoreBackend
    return QOpenGLFunctions_1_0_CoreBackend._cuteAt(address)

  @d_1_1_Core.GET
  def _getD_1_1_Core(self) -> Optional[QOpenGLFunctions_1_1_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_1_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_1_1_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_1_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_1_1_Core
    address = self.uglySide.call(
        'ritual_get_25QOpenGLFunctions_4_3_Core10d_1_1_Core',
    )
    from . import QOpenGLFunctions_1_1_CoreBackend
    return QOpenGLFunctions_1_1_CoreBackend._cuteAt(address)

  @d_1_2_Core.GET
  def _getD_1_2_Core(self) -> Optional[QOpenGLFunctions_1_2_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_2_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_1_2_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_2_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_1_2_Core
    address = self.uglySide.call(
        'ritual_get_25QOpenGLFunctions_4_3_Core10d_1_2_Core',
    )
    from . import QOpenGLFunctions_1_2_CoreBackend
    return QOpenGLFunctions_1_2_CoreBackend._cuteAt(address)

  @d_1_3_Core.GET
  def _getD_1_3_Core(self) -> Optional[QOpenGLFunctions_1_3_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_3_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_1_3_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_3_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_1_3_Core
    address = self.uglySide.call(
        'ritual_get_25QOpenGLFunctions_4_3_Core10d_1_3_Core',
    )
    from . import QOpenGLFunctions_1_3_CoreBackend
    return QOpenGLFunctions_1_3_CoreBackend._cuteAt(address)

  @d_1_4_Core.GET
  def _getD_1_4_Core(self) -> Optional[QOpenGLFunctions_1_4_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_4_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_1_4_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_4_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_1_4_Core
    address = self.uglySide.call(
        'ritual_get_25QOpenGLFunctions_4_3_Core10d_1_4_Core',
    )
    from . import QOpenGLFunctions_1_4_CoreBackend
    return QOpenGLFunctions_1_4_CoreBackend._cuteAt(address)

  @d_1_5_Core.GET
  def _getD_1_5_Core(self) -> Optional[QOpenGLFunctions_1_5_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_5_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_1_5_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_5_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_1_5_Core
    address = self.uglySide.call(
        'ritual_get_25QOpenGLFunctions_4_3_Core10d_1_5_Core',
    )
    from . import QOpenGLFunctions_1_5_CoreBackend
    return QOpenGLFunctions_1_5_CoreBackend._cuteAt(address)

  @d_2_0_Core.GET
  def _getD_2_0_Core(self) -> Optional[QOpenGLFunctions_2_0_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_2_0_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_2_0_Core'.
    """
    #  reads the data member QOpenGLFunctions_2_0_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_2_0_Core
    address = self.uglySide.call(
        'ritual_get_25QOpenGLFunctions_4_3_Core10d_2_0_Core',
    )
    from . import QOpenGLFunctions_2_0_CoreBackend
    return QOpenGLFunctions_2_0_CoreBackend._cuteAt(address)

  @d_2_1_Core.GET
  def _getD_2_1_Core(self) -> Optional[QOpenGLFunctions_2_1_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_2_1_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_2_1_Core'.
    """
    #  reads the data member QOpenGLFunctions_2_1_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_2_1_Core
    address = self.uglySide.call(
        'ritual_get_25QOpenGLFunctions_4_3_Core10d_2_1_Core',
    )
    from . import QOpenGLFunctions_2_1_CoreBackend
    return QOpenGLFunctions_2_1_CoreBackend._cuteAt(address)

  @d_3_0_Core.GET
  def _getD_3_0_Core(self) -> Optional[QOpenGLFunctions_3_0_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_3_0_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_3_0_Core'.
    """
    #  reads the data member QOpenGLFunctions_3_0_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_3_0_Core
    address = self.uglySide.call(
        'ritual_get_25QOpenGLFunctions_4_3_Core10d_3_0_Core',
    )
    from . import QOpenGLFunctions_3_0_CoreBackend
    return QOpenGLFunctions_3_0_CoreBackend._cuteAt(address)

  @d_3_1_Core.GET
  def _getD_3_1_Core(self) -> Optional[QOpenGLFunctions_3_1_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_3_1_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_3_1_Core'.
    """
    #  reads the data member QOpenGLFunctions_3_1_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_3_1_Core
    address = self.uglySide.call(
        'ritual_get_25QOpenGLFunctions_4_3_Core10d_3_1_Core',
    )
    from . import QOpenGLFunctions_3_1_CoreBackend
    return QOpenGLFunctions_3_1_CoreBackend._cuteAt(address)

  @d_3_2_Core.GET
  def _getD_3_2_Core(self) -> Optional[QOpenGLFunctions_3_2_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_3_2_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_3_2_Core'.
    """
    #  reads the data member QOpenGLFunctions_3_2_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_3_2_Core
    address = self.uglySide.call(
        'ritual_get_25QOpenGLFunctions_4_3_Core10d_3_2_Core',
    )
    from . import QOpenGLFunctions_3_2_CoreBackend
    return QOpenGLFunctions_3_2_CoreBackend._cuteAt(address)

  @d_3_3_Core.GET
  def _getD_3_3_Core(self) -> Optional[QOpenGLFunctions_3_3_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_3_3_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_3_3_Core'.
    """
    #  reads the data member QOpenGLFunctions_3_3_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_3_3_Core
    address = self.uglySide.call(
        'ritual_get_25QOpenGLFunctions_4_3_Core10d_3_3_Core',
    )
    from . import QOpenGLFunctions_3_3_CoreBackend
    return QOpenGLFunctions_3_3_CoreBackend._cuteAt(address)

  @d_4_0_Core.GET
  def _getD_4_0_Core(self) -> Optional[QOpenGLFunctions_4_0_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_4_0_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_4_0_Core'.
    """
    #  reads the data member QOpenGLFunctions_4_0_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_4_0_Core
    address = self.uglySide.call(
        'ritual_get_25QOpenGLFunctions_4_3_Core10d_4_0_Core',
    )
    from . import QOpenGLFunctions_4_0_CoreBackend
    return QOpenGLFunctions_4_0_CoreBackend._cuteAt(address)

  @d_4_1_Core.GET
  def _getD_4_1_Core(self) -> Optional[QOpenGLFunctions_4_1_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_4_1_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_4_1_Core'.
    """
    #  reads the data member QOpenGLFunctions_4_1_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_4_1_Core
    address = self.uglySide.call(
        'ritual_get_25QOpenGLFunctions_4_3_Core10d_4_1_Core',
    )
    from . import QOpenGLFunctions_4_1_CoreBackend
    return QOpenGLFunctions_4_1_CoreBackend._cuteAt(address)

  @d_4_2_Core.GET
  def _getD_4_2_Core(self) -> Optional[QOpenGLFunctions_4_2_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_4_2_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_4_2_Core'.
    """
    #  reads the data member QOpenGLFunctions_4_2_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_4_2_Core
    address = self.uglySide.call(
        'ritual_get_25QOpenGLFunctions_4_3_Core10d_4_2_Core',
    )
    from . import QOpenGLFunctions_4_2_CoreBackend
    return QOpenGLFunctions_4_2_CoreBackend._cuteAt(address)

  @d_4_3_Core.GET
  def _getD_4_3_Core(self) -> Optional[QOpenGLFunctions_4_3_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_4_3_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_4_3_Core'.
    """
    #  reads the data member QOpenGLFunctions_4_3_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_4_3_Core
    address = self.uglySide.call(
        'ritual_get_25QOpenGLFunctions_4_3_Core10d_4_3_Core',
    )
    from . import QOpenGLFunctions_4_3_CoreBackend
    return QOpenGLFunctions_4_3_CoreBackend._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_1_0_Core.SET
  def _setD_1_0_Core(self, value: QOpenGLFunctions_1_0_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_0_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_1_0_Core'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_0_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_0_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_0_Core', value, QOpenGLFunctions_1_0_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_0_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_1_0_Core
    self.uglySide.call(
        'ritual_set_25QOpenGLFunctions_4_3_Core10d_1_0_Core',
        self._addressOf(value),
    )

  @d_1_1_Core.SET
  def _setD_1_1_Core(self, value: QOpenGLFunctions_1_1_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_1_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_1_1_Core'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_1_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_1_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_1_Core', value, QOpenGLFunctions_1_1_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_1_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_1_1_Core
    self.uglySide.call(
        'ritual_set_25QOpenGLFunctions_4_3_Core10d_1_1_Core',
        self._addressOf(value),
    )

  @d_1_2_Core.SET
  def _setD_1_2_Core(self, value: QOpenGLFunctions_1_2_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_2_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_1_2_Core'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_2_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_2_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_2_Core', value, QOpenGLFunctions_1_2_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_2_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_1_2_Core
    self.uglySide.call(
        'ritual_set_25QOpenGLFunctions_4_3_Core10d_1_2_Core',
        self._addressOf(value),
    )

  @d_1_3_Core.SET
  def _setD_1_3_Core(self, value: QOpenGLFunctions_1_3_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_3_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_1_3_Core'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_3_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_3_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_3_Core', value, QOpenGLFunctions_1_3_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_3_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_1_3_Core
    self.uglySide.call(
        'ritual_set_25QOpenGLFunctions_4_3_Core10d_1_3_Core',
        self._addressOf(value),
    )

  @d_1_4_Core.SET
  def _setD_1_4_Core(self, value: QOpenGLFunctions_1_4_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_4_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_1_4_Core'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_4_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_4_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_4_Core', value, QOpenGLFunctions_1_4_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_4_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_1_4_Core
    self.uglySide.call(
        'ritual_set_25QOpenGLFunctions_4_3_Core10d_1_4_Core',
        self._addressOf(value),
    )

  @d_1_5_Core.SET
  def _setD_1_5_Core(self, value: QOpenGLFunctions_1_5_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_5_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_1_5_Core'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_5_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_5_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_5_Core', value, QOpenGLFunctions_1_5_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_5_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_1_5_Core
    self.uglySide.call(
        'ritual_set_25QOpenGLFunctions_4_3_Core10d_1_5_Core',
        self._addressOf(value),
    )

  @d_2_0_Core.SET
  def _setD_2_0_Core(self, value: QOpenGLFunctions_2_0_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_2_0_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_2_0_Core'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_2_0_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_2_0_CoreBackend, NoneType)):
      raise TypeException(
          'd_2_0_Core', value, QOpenGLFunctions_2_0_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_2_0_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_2_0_Core
    self.uglySide.call(
        'ritual_set_25QOpenGLFunctions_4_3_Core10d_2_0_Core',
        self._addressOf(value),
    )

  @d_2_1_Core.SET
  def _setD_2_1_Core(self, value: QOpenGLFunctions_2_1_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_2_1_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_2_1_Core'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_2_1_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_2_1_CoreBackend, NoneType)):
      raise TypeException(
          'd_2_1_Core', value, QOpenGLFunctions_2_1_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_2_1_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_2_1_Core
    self.uglySide.call(
        'ritual_set_25QOpenGLFunctions_4_3_Core10d_2_1_Core',
        self._addressOf(value),
    )

  @d_3_0_Core.SET
  def _setD_3_0_Core(self, value: QOpenGLFunctions_3_0_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_3_0_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_3_0_Core'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_3_0_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_3_0_CoreBackend, NoneType)):
      raise TypeException(
          'd_3_0_Core', value, QOpenGLFunctions_3_0_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_3_0_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_3_0_Core
    self.uglySide.call(
        'ritual_set_25QOpenGLFunctions_4_3_Core10d_3_0_Core',
        self._addressOf(value),
    )

  @d_3_1_Core.SET
  def _setD_3_1_Core(self, value: QOpenGLFunctions_3_1_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_3_1_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_3_1_Core'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_3_1_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_3_1_CoreBackend, NoneType)):
      raise TypeException(
          'd_3_1_Core', value, QOpenGLFunctions_3_1_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_3_1_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_3_1_Core
    self.uglySide.call(
        'ritual_set_25QOpenGLFunctions_4_3_Core10d_3_1_Core',
        self._addressOf(value),
    )

  @d_3_2_Core.SET
  def _setD_3_2_Core(self, value: QOpenGLFunctions_3_2_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_3_2_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_3_2_Core'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_3_2_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_3_2_CoreBackend, NoneType)):
      raise TypeException(
          'd_3_2_Core', value, QOpenGLFunctions_3_2_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_3_2_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_3_2_Core
    self.uglySide.call(
        'ritual_set_25QOpenGLFunctions_4_3_Core10d_3_2_Core',
        self._addressOf(value),
    )

  @d_3_3_Core.SET
  def _setD_3_3_Core(self, value: QOpenGLFunctions_3_3_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_3_3_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_3_3_Core'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_3_3_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_3_3_CoreBackend, NoneType)):
      raise TypeException(
          'd_3_3_Core', value, QOpenGLFunctions_3_3_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_3_3_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_3_3_Core
    self.uglySide.call(
        'ritual_set_25QOpenGLFunctions_4_3_Core10d_3_3_Core',
        self._addressOf(value),
    )

  @d_4_0_Core.SET
  def _setD_4_0_Core(self, value: QOpenGLFunctions_4_0_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_4_0_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_4_0_Core'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_4_0_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_4_0_CoreBackend, NoneType)):
      raise TypeException(
          'd_4_0_Core', value, QOpenGLFunctions_4_0_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_4_0_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_4_0_Core
    self.uglySide.call(
        'ritual_set_25QOpenGLFunctions_4_3_Core10d_4_0_Core',
        self._addressOf(value),
    )

  @d_4_1_Core.SET
  def _setD_4_1_Core(self, value: QOpenGLFunctions_4_1_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_4_1_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_4_1_Core'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_4_1_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_4_1_CoreBackend, NoneType)):
      raise TypeException(
          'd_4_1_Core', value, QOpenGLFunctions_4_1_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_4_1_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_4_1_Core
    self.uglySide.call(
        'ritual_set_25QOpenGLFunctions_4_3_Core10d_4_1_Core',
        self._addressOf(value),
    )

  @d_4_2_Core.SET
  def _setD_4_2_Core(self, value: QOpenGLFunctions_4_2_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_4_2_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_4_2_Core'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_4_2_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_4_2_CoreBackend, NoneType)):
      raise TypeException(
          'd_4_2_Core', value, QOpenGLFunctions_4_2_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_4_2_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_4_2_Core
    self.uglySide.call(
        'ritual_set_25QOpenGLFunctions_4_3_Core10d_4_2_Core',
        self._addressOf(value),
    )

  @d_4_3_Core.SET
  def _setD_4_3_Core(self, value: QOpenGLFunctions_4_3_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_4_3_CoreBackend *
    QOpenGLFunctions_4_3_Core::d_4_3_Core'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_4_3_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_4_3_CoreBackend, NoneType)):
      raise TypeException(
          'd_4_3_Core', value, QOpenGLFunctions_4_3_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_4_3_CoreBackend *
    #      QOpenGLFunctions_4_3_Core::d_4_3_Core
    self.uglySide.call(
        'ritual_set_25QOpenGLFunctions_4_3_Core10d_4_3_Core',
        self._addressOf(value),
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
    'QOpenGLFunctions_4_3_Core::QOpenGLFunctions_4_3_Core()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html
    """
    #  QOpenGLFunctions_4_3_Core::QOpenGLFunctions_4_3_Core()
    self._noteCreation(QOpenGLFunctions_4_3_Core, lambda: Rituals.call(
        'ritual_ZN25QOpenGLFunctions_4_3_CoreC1Ev',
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

  def initializeOpenGLFunctions(self) -> bool:
    """
    Calls Qt's 'bool QOpenGLFunctions_4_3_Core::initializeOpenGLFunctions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html
    """
    #  bool QOpenGLFunctions_4_3_Core::initializeOpenGLFunctions()
    ritual = (
        'ritual_ZN25QOpenGLFunctions_4_3_Core25initializeOpenGLFunctionsEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QOpenGLFunctions_4_3_Core25initializeOpenGLFuncti'
          'onsEv')
    return self.uglySide.call(ritual)

  @overload(int, int, int, int)
  def glViewport(self, x: int, y: int, width: int, height: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glViewport(GLint x, GLint y,
    GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glViewport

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
    #  void QOpenGLFunctions_4_3_Core::glViewport(GLint x, GLint y, GLsizei
    #      width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core10glViewportEiiii',
        x, y, width, height,
    )

  @overload(float, float)
  def glDepthRange(self, nearVal: float, farVal: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glDepthRange(GLdouble
    nearVal, GLdouble farVal)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glDepthRange

    Parameters
    ----------

    nearVal : float
      Passed on as it is.

    farVal : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glDepthRange(GLdouble nearVal,
    #      GLdouble farVal)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glDepthRangeEdd',
        nearVal, farVal,
    )

  @overload(int)
  def glIsEnabled(self, cap: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_3_Core::glIsEnabled(GLenum
    cap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glIsEnabled

    Parameters
    ----------

    cap : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_3_Core::glIsEnabled(GLenum cap)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core11glIsEnabledEj', cap,
    )

  @overload(int, int, int)
  def glGetTexLevelParameteriv(
      self,
      target: int,
      level: int,
      pname: int,
  ) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glGetTexLevelParameteriv(GLenum target, GLint
    level, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glGetTexLevelParameteriv(GLenum
    #      target, GLint level, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core24glGetTexLevelParameterivEjij'
        'Pi',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glGetTexLevelParameterfv(GLenum target, GLint
    level, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glGetTexLevelParameterfv(GLenum
    #      target, GLint level, GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core24glGetTexLevelParameterfvEjij'
        'Pf',
        target, level, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetTexParameteriv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetTexParameteriv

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
    #  void QOpenGLFunctions_4_3_Core::glGetTexParameteriv(GLenum target,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glGetTexParameterivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexParameterfv(self, target: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetTexParameterfv(GLenum
    target, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetTexParameterfv

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGetTexParameterfv(GLenum target,
    #      GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glGetTexParameterfvEjjPf',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glGetIntegerv(self, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetIntegerv(GLenum pname,
    GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetIntegerv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGetIntegerv(GLenum pname, GLint
    #      *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core13glGetIntegervEjPi',
        pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glGetFloatv(self, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetFloatv(GLenum pname,
    GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetFloatv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGetFloatv(GLenum pname, GLfloat
    #      *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core11glGetFloatvEjPf',
        pname, ctypes.addressof(params),
    )
    return params.value

  def glGetError(self) -> int:
    """
    Calls Qt's 'GLenum QOpenGLFunctions_4_3_Core::glGetError()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetError
    """
    #  GLenum QOpenGLFunctions_4_3_Core::glGetError()
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core10glGetErrorEv',
    )

  @overload(int)
  def glGetDoublev(self, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetDoublev(GLenum pname,
    GLdouble *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetDoublev

    Parameters
    ----------

    pname : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGetDoublev(GLenum pname, GLdouble
    #      *params)
    params = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glGetDoublevEjPd',
        pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glGetBooleanv(self, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetBooleanv(GLenum pname,
    GLboolean *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetBooleanv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGetBooleanv(GLenum pname, GLboolean
    #      *params)
    params = ctypes.c_ubyte()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core13glGetBooleanvEjPh',
        pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glReadBuffer(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glReadBuffer(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glReadBuffer

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glReadBuffer(GLenum mode)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glReadBufferEj', mode,
    )

  @overload(int, int)
  def glPixelStorei(self, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glPixelStorei(GLenum pname,
    GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glPixelStorei

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glPixelStorei(GLenum pname, GLint
    #      param)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core13glPixelStoreiEji',
        pname, param,
    )

  @overload(int, float)
  def glPixelStoref(self, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glPixelStoref(GLenum pname,
    GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glPixelStoref

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glPixelStoref(GLenum pname, GLfloat
    #      param)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core13glPixelStorefEjf',
        pname, param,
    )

  @overload(int)
  def glDepthFunc(self, func: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glDepthFunc(GLenum func)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glDepthFunc

    Parameters
    ----------

    func : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glDepthFunc(GLenum func)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core11glDepthFuncEj', func,
    )

  @overload(int, int, int)
  def glStencilOp(self, fail: int, zfail: int, zpass: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glStencilOp(GLenum fail,
    GLenum zfail, GLenum zpass)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glStencilOp

    Parameters
    ----------

    fail : int
      Passed on as it is.

    zfail : int
      Passed on as it is.

    zpass : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glStencilOp(GLenum fail, GLenum zfail,
    #      GLenum zpass)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core11glStencilOpEjjj',
        fail, zfail, zpass,
    )

  @overload(int, int, int)
  def glStencilFunc(self, func: int, ref: int, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glStencilFunc(GLenum func,
    GLint ref, GLuint mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glStencilFunc

    Parameters
    ----------

    func : int
      Passed on as it is.

    ref : int
      Passed on as it is.

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glStencilFunc(GLenum func, GLint ref,
    #      GLuint mask)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core13glStencilFuncEjij',
        func, ref, mask,
    )

  @overload(int)
  def glLogicOp(self, opcode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glLogicOp(GLenum opcode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glLogicOp

    Parameters
    ----------

    opcode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glLogicOp(GLenum opcode)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core9glLogicOpEj', opcode,
    )

  @overload(int, int)
  def glBlendFunc(self, sfactor: int, dfactor: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glBlendFunc(GLenum sfactor,
    GLenum dfactor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glBlendFunc

    Parameters
    ----------

    sfactor : int
      Passed on as it is.

    dfactor : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glBlendFunc(GLenum sfactor, GLenum
    #      dfactor)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core11glBlendFuncEjj',
        sfactor, dfactor,
    )

  def glFlush(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glFlush()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glFlush
    """
    #  void QOpenGLFunctions_4_3_Core::glFlush()
    self.uglySide.call('ritual_ZN25QOpenGLFunctions_4_3_Core7glFlushEv')

  def glFinish(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glFinish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glFinish
    """
    #  void QOpenGLFunctions_4_3_Core::glFinish()
    self.uglySide.call('ritual_ZN25QOpenGLFunctions_4_3_Core8glFinishEv')

  @overload(int)
  def glEnable(self, cap: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glEnable(GLenum cap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glEnable

    Parameters
    ----------

    cap : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glEnable(GLenum cap)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core8glEnableEj', cap,
    )

  @overload(int)
  def glDisable(self, cap: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glDisable(GLenum cap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glDisable

    Parameters
    ----------

    cap : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glDisable(GLenum cap)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core9glDisableEj', cap,
    )

  @overload(int)
  def glDepthMask(self, flag: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glDepthMask(GLboolean flag)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glDepthMask

    Parameters
    ----------

    flag : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glDepthMask(GLboolean flag)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core11glDepthMaskEh', flag,
    )

  @overload(int, int, int, int)
  def glColorMask(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glColorMask(GLboolean red,
    GLboolean green, GLboolean blue, GLboolean alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glColorMask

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
    #  void QOpenGLFunctions_4_3_Core::glColorMask(GLboolean red, GLboolean
    #      green, GLboolean blue, GLboolean alpha)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core11glColorMaskEhhhh',
        red, green, blue, alpha,
    )

  @overload(int)
  def glStencilMask(self, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glStencilMask(GLuint mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glStencilMask

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glStencilMask(GLuint mask)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core13glStencilMaskEj', mask,
    )

  @overload(float)
  def glClearDepth(self, depth: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glClearDepth(GLdouble
    depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glClearDepth

    Parameters
    ----------

    depth : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glClearDepth(GLdouble depth)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glClearDepthEd', depth,
    )

  @overload(int)
  def glClearStencil(self, s: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glClearStencil(GLint s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glClearStencil

    Parameters
    ----------

    s : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glClearStencil(GLint s)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core14glClearStencilEi', s,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glClearColor(GLfloat red,
    GLfloat green, GLfloat blue, GLfloat alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glClearColor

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
    #  void QOpenGLFunctions_4_3_Core::glClearColor(GLfloat red, GLfloat
    #      green, GLfloat blue, GLfloat alpha)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glClearColorEffff',
        red, green, blue, alpha,
    )

  @overload(int)
  def glClear(self, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glClear(GLbitfield mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glClear

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glClear(GLbitfield mask)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core7glClearEj', mask,
    )

  @overload(int)
  def glDrawBuffer(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glDrawBuffer(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glDrawBuffer

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glDrawBuffer(GLenum mode)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glDrawBufferEj', mode,
    )

  @overload(int, int, list)
  def glTexParameteriv(self, target: int, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glTexParameteriv(GLenum
    target, GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glTexParameteriv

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
    #  void QOpenGLFunctions_4_3_Core::glTexParameteriv(GLenum target, GLenum
    #      pname, const GLint *params)
    params = (ctypes.c_int * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core16glTexParameterivEjjPKi',
        target, pname, ctypes.addressof(params),
    )

  @overload(int, int, int)
  def glTexParameteri(self, target: int, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glTexParameteri(GLenum
    target, GLenum pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glTexParameteri

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glTexParameteri(GLenum target, GLenum
    #      pname, GLint param)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core15glTexParameteriEjji',
        target, pname, param,
    )

  @overload(int, int, list)
  def glTexParameterfv(self, target: int, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glTexParameterfv(GLenum
    target, GLenum pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glTexParameterfv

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
    #  void QOpenGLFunctions_4_3_Core::glTexParameterfv(GLenum target, GLenum
    #      pname, const GLfloat *params)
    params = (ctypes.c_float * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core16glTexParameterfvEjjPKf',
        target, pname, ctypes.addressof(params),
    )

  @overload(int, int, float)
  def glTexParameterf(self, target: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glTexParameterf(GLenum
    target, GLenum pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glTexParameterf

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glTexParameterf(GLenum target, GLenum
    #      pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core15glTexParameterfEjjf',
        target, pname, param,
    )

  @overload(int, int, int, int)
  def glScissor(self, x: int, y: int, width: int, height: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glScissor(GLint x, GLint y,
    GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glScissor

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
    #  void QOpenGLFunctions_4_3_Core::glScissor(GLint x, GLint y, GLsizei
    #      width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core9glScissorEiiii',
        x, y, width, height,
    )

  @overload(int, int)
  def glPolygonMode(self, face: int, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glPolygonMode(GLenum face,
    GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glPolygonMode

    Parameters
    ----------

    face : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glPolygonMode(GLenum face, GLenum
    #      mode)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core13glPolygonModeEjj', face, mode,
    )

  @overload(float)
  def glPointSize(self, size: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glPointSize(GLfloat size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glPointSize

    Parameters
    ----------

    size : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glPointSize(GLfloat size)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core11glPointSizeEf', size,
    )

  @overload(float)
  def glLineWidth(self, width: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glLineWidth(GLfloat width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glLineWidth

    Parameters
    ----------

    width : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glLineWidth(GLfloat width)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core11glLineWidthEf', width,
    )

  @overload(int, int)
  def glHint(self, target: int, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glHint(GLenum target, GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glHint

    Parameters
    ----------

    target : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glHint(GLenum target, GLenum mode)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core6glHintEjj', target, mode,
    )

  @overload(int)
  def glFrontFace(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glFrontFace(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glFrontFace

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glFrontFace(GLenum mode)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core11glFrontFaceEj', mode,
    )

  @overload(int)
  def glCullFace(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glCullFace(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glCullFace

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glCullFace(GLenum mode)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core10glCullFaceEj', mode,
    )

  @overload(int)
  def glIsTexture(self, texture: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_3_Core::glIsTexture(GLuint
    texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glIsTexture

    Parameters
    ----------

    texture : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_3_Core::glIsTexture(GLuint texture)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core11glIsTextureEj', texture,
    )

  @overload(int)
  def glGenTextures(self, n: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGenTextures(GLsizei n,
    GLuint *textures)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGenTextures

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'textures', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGenTextures(GLsizei n, GLuint
    #      *textures)
    textures = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core13glGenTexturesEiPj',
        n, ctypes.addressof(textures),
    )
    return textures.value

  @overload(int, list)
  def glDeleteTextures(self, n: int, textures: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glDeleteTextures(GLsizei n,
    const GLuint *textures)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glDeleteTextures

    Parameters
    ----------

    n : int
      Passed on as it is.

    textures : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glDeleteTextures(GLsizei n, const
    #      GLuint *textures)
    textures = (ctypes.c_uint * len(textures))(*textures)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core16glDeleteTexturesEiPKj',
        n, ctypes.addressof(textures),
    )

  @overload(int, int)
  def glBindTexture(self, target: int, texture: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glBindTexture(GLenum target,
    GLuint texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glBindTexture

    Parameters
    ----------

    target : int
      Passed on as it is.

    texture : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glBindTexture(GLenum target, GLuint
    #      texture)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core13glBindTextureEjj',
        target, texture,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glCopyTexSubImage2D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLint x, GLint y,
    GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glCopyTexSubImage2D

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
    #  void QOpenGLFunctions_4_3_Core::glCopyTexSubImage2D(GLenum target,
    #      GLint level, GLint xoffset, GLint yoffset, GLint x, GLint y,
    #      GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glCopyTexSubImage2DEjiiiiiii',
        target, level, xoffset, yoffset, x, y, width, height,
    )

  @overload(int, int, int, int, int, int)
  def glCopyTexSubImage1D(
      self,
      target: int,
      level: int,
      xoffset: int,
      x: int,
      y: int,
      width: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glCopyTexSubImage1D(GLenum
    target, GLint level, GLint xoffset, GLint x, GLint y, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glCopyTexSubImage1D

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
      Passed on as it is.

    xoffset : int
      Passed on as it is.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    width : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glCopyTexSubImage1D(GLenum target,
    #      GLint level, GLint xoffset, GLint x, GLint y, GLsizei width)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glCopyTexSubImage1DEjiiiii',
        target, level, xoffset, x, y, width,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glCopyTexImage2D(GLenum
    target, GLint level, GLenum internalformat, GLint x, GLint y, GLsizei
    width, GLsizei height, GLint border)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glCopyTexImage2D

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
    #  void QOpenGLFunctions_4_3_Core::glCopyTexImage2D(GLenum target, GLint
    #      level, GLenum internalformat, GLint x, GLint y, GLsizei width,
    #      GLsizei height, GLint border)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core16glCopyTexImage2DEjijiiiii',
        target, level, internalformat, x, y, width, height, border,
    )

  @overload(int, int, int, int, int, int, int)
  def glCopyTexImage1D(
      self,
      target: int,
      level: int,
      internalformat: int,
      x: int,
      y: int,
      width: int,
      border: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glCopyTexImage1D(GLenum
    target, GLint level, GLenum internalformat, GLint x, GLint y, GLsizei
    width, GLint border)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glCopyTexImage1D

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

    border : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glCopyTexImage1D(GLenum target, GLint
    #      level, GLenum internalformat, GLint x, GLint y, GLsizei width,
    #      GLint border)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core16glCopyTexImage1DEjijiiii',
        target, level, internalformat, x, y, width, border,
    )

  @overload(float, float)
  def glPolygonOffset(self, factor: float, units: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glPolygonOffset(GLfloat
    factor, GLfloat units)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glPolygonOffset

    Parameters
    ----------

    factor : float
      Passed on as it is.

    units : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glPolygonOffset(GLfloat factor,
    #      GLfloat units)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core15glPolygonOffsetEff',
        factor, units,
    )

  @overload(int, int, int)
  def glDrawArrays(self, mode: int, first: int, count: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glDrawArrays(GLenum mode,
    GLint first, GLsizei count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glDrawArrays

    Parameters
    ----------

    mode : int
      Passed on as it is.

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glDrawArrays(GLenum mode, GLint first,
    #      GLsizei count)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glDrawArraysEjii',
        mode, first, count,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glCopyTexSubImage3D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLint
    x, GLint y, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glCopyTexSubImage3D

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
    #  void QOpenGLFunctions_4_3_Core::glCopyTexSubImage3D(GLenum target,
    #      GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLint x,
    #      GLint y, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glCopyTexSubImage3DEjiiiiiii'
        'i',
        target, level, xoffset, yoffset, zoffset, x, y, width, height,
    )

  @overload(int)
  def glBlendEquation(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glBlendEquation(GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glBlendEquation

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glBlendEquation(GLenum mode)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core15glBlendEquationEj', mode,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glBlendColor(GLfloat red,
    GLfloat green, GLfloat blue, GLfloat alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glBlendColor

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
    #  void QOpenGLFunctions_4_3_Core::glBlendColor(GLfloat red, GLfloat
    #      green, GLfloat blue, GLfloat alpha)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glBlendColorEffff',
        red, green, blue, alpha,
    )

  @overload(float, int)
  def glSampleCoverage(self, value: float, invert: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glSampleCoverage(GLfloat
    value, GLboolean invert)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glSampleCoverage

    Parameters
    ----------

    value : float
      Passed on as it is.

    invert : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glSampleCoverage(GLfloat value,
    #      GLboolean invert)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core16glSampleCoverageEfh',
        value, invert,
    )

  @overload(int)
  def glActiveTexture(self, texture: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glActiveTexture(GLenum
    texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glActiveTexture

    Parameters
    ----------

    texture : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glActiveTexture(GLenum texture)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core15glActiveTextureEj', texture,
    )

  @overload(int, list)
  def glPointParameteriv(self, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glPointParameteriv(GLenum
    pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glPointParameteriv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glPointParameteriv(GLenum pname, const
    #      GLint *params)
    params = (ctypes.c_int * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glPointParameterivEjPKi',
        pname, ctypes.addressof(params),
    )

  @overload(int, int)
  def glPointParameteri(self, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glPointParameteri(GLenum
    pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glPointParameteri

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glPointParameteri(GLenum pname, GLint
    #      param)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core17glPointParameteriEji',
        pname, param,
    )

  @overload(int, list)
  def glPointParameterfv(self, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glPointParameterfv(GLenum
    pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glPointParameterfv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glPointParameterfv(GLenum pname, const
    #      GLfloat *params)
    params = (ctypes.c_float * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glPointParameterfvEjPKf',
        pname, ctypes.addressof(params),
    )

  @overload(int, float)
  def glPointParameterf(self, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glPointParameterf(GLenum
    pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glPointParameterf

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glPointParameterf(GLenum pname,
    #      GLfloat param)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core17glPointParameterfEjf',
        pname, param,
    )

  @overload(int, list, list, int)
  def glMultiDrawArrays(
      self,
      mode: int,
      first: list,
      count: list,
      drawcount: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glMultiDrawArrays(GLenum
    mode, const GLint *first, const GLsizei *count, GLsizei drawcount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glMultiDrawArrays

    Parameters
    ----------

    mode : int
      Passed on as it is.

    first : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.

    count : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.

    drawcount : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glMultiDrawArrays(GLenum mode, const
    #      GLint *first, const GLsizei *count, GLsizei drawcount)
    first = (ctypes.c_int * len(first))(*first)
    count = (ctypes.c_int * len(count))(*count)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core17glMultiDrawArraysEjPKiS1_i',
        mode, ctypes.addressof(first), ctypes.addressof(count), drawcount,
    )

  @overload(int, int, int, int)
  def glBlendFuncSeparate(
      self,
      sfactorRGB: int,
      dfactorRGB: int,
      sfactorAlpha: int,
      dfactorAlpha: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glBlendFuncSeparate(GLenum
    sfactorRGB, GLenum dfactorRGB, GLenum sfactorAlpha, GLenum
    dfactorAlpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glBlendFuncSeparate

    Parameters
    ----------

    sfactorRGB : int
      Passed on as it is.

    dfactorRGB : int
      Passed on as it is.

    sfactorAlpha : int
      Passed on as it is.

    dfactorAlpha : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glBlendFuncSeparate(GLenum sfactorRGB,
    #      GLenum dfactorRGB, GLenum sfactorAlpha, GLenum dfactorAlpha)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glBlendFuncSeparateEjjjj',
        sfactorRGB, dfactorRGB, sfactorAlpha, dfactorAlpha,
    )

  @overload(int, int)
  def glGetBufferParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetBufferParameteriv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glGetBufferParameteriv(GLenum target,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core22glGetBufferParameterivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glUnmapBuffer(self, target: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_3_Core::glUnmapBuffer(GLenum
    target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUnmapBuffer

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_3_Core::glUnmapBuffer(GLenum target)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core13glUnmapBufferEj', target,
    )

  @overload(int)
  def glIsBuffer(self, buffer: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_3_Core::glIsBuffer(GLuint
    buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glIsBuffer

    Parameters
    ----------

    buffer : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_3_Core::glIsBuffer(GLuint buffer)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core10glIsBufferEj', buffer,
    )

  @overload(int)
  def glGenBuffers(self, n: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGenBuffers(GLsizei n,
    GLuint *buffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGenBuffers

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'buffers', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGenBuffers(GLsizei n, GLuint
    #      *buffers)
    buffers = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glGenBuffersEiPj',
        n, ctypes.addressof(buffers),
    )
    return buffers.value

  @overload(int, list)
  def glDeleteBuffers(self, n: int, buffers: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glDeleteBuffers(GLsizei n,
    const GLuint *buffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glDeleteBuffers

    Parameters
    ----------

    n : int
      Passed on as it is.

    buffers : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glDeleteBuffers(GLsizei n, const
    #      GLuint *buffers)
    buffers = (ctypes.c_uint * len(buffers))(*buffers)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core15glDeleteBuffersEiPKj',
        n, ctypes.addressof(buffers),
    )

  @overload(int, int)
  def glBindBuffer(self, target: int, buffer: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glBindBuffer(GLenum target,
    GLuint buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glBindBuffer

    Parameters
    ----------

    target : int
      Passed on as it is.

    buffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glBindBuffer(GLenum target, GLuint
    #      buffer)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glBindBufferEjj',
        target, buffer,
    )

  @overload(int, int)
  def glGetQueryObjectuiv(self, id: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetQueryObjectuiv(GLuint
    id, GLenum pname, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetQueryObjectuiv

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
    #  void QOpenGLFunctions_4_3_Core::glGetQueryObjectuiv(GLuint id, GLenum
    #      pname, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glGetQueryObjectuivEjjPj',
        id, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetQueryObjectiv(self, id: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetQueryObjectiv(GLuint id,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetQueryObjectiv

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
    #  void QOpenGLFunctions_4_3_Core::glGetQueryObjectiv(GLuint id, GLenum
    #      pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glGetQueryObjectivEjjPi',
        id, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetQueryiv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetQueryiv(GLenum target,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetQueryiv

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
    #  void QOpenGLFunctions_4_3_Core::glGetQueryiv(GLenum target, GLenum
    #      pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glGetQueryivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glEndQuery(self, target: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glEndQuery(GLenum target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glEndQuery

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glEndQuery(GLenum target)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core10glEndQueryEj', target,
    )

  @overload(int, int)
  def glBeginQuery(self, target: int, id: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glBeginQuery(GLenum target,
    GLuint id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glBeginQuery

    Parameters
    ----------

    target : int
      Passed on as it is.

    id : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glBeginQuery(GLenum target, GLuint id)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glBeginQueryEjj', target, id,
    )

  @overload(int)
  def glIsQuery(self, id: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_3_Core::glIsQuery(GLuint id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glIsQuery

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_3_Core::glIsQuery(GLuint id)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core9glIsQueryEj', id,
    )

  @overload(int, list)
  def glDeleteQueries(self, n: int, ids: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glDeleteQueries(GLsizei n,
    const GLuint *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glDeleteQueries

    Parameters
    ----------

    n : int
      Passed on as it is.

    ids : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glDeleteQueries(GLsizei n, const
    #      GLuint *ids)
    ids = (ctypes.c_uint * len(ids))(*ids)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core15glDeleteQueriesEiPKj',
        n, ctypes.addressof(ids),
    )

  @overload(int)
  def glGenQueries(self, n: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGenQueries(GLsizei n,
    GLuint *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGenQueries

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'ids', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGenQueries(GLsizei n, GLuint *ids)
    ids = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glGenQueriesEiPj',
        n, ctypes.addressof(ids),
    )
    return ids.value

  @overload(int)
  def glValidateProgram(self, program: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glValidateProgram(GLuint
    program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glValidateProgram

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glValidateProgram(GLuint program)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core17glValidateProgramEj', program,
    )

  @overload(int, int, int, list)
  def glUniformMatrix4fv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniformMatrix4fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniformMatrix4fv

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
    #  void QOpenGLFunctions_4_3_Core::glUniformMatrix4fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glUniformMatrix4fvEiihPKf',
        location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glUniformMatrix3fv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniformMatrix3fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniformMatrix3fv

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
    #  void QOpenGLFunctions_4_3_Core::glUniformMatrix3fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glUniformMatrix3fvEiihPKf',
        location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glUniformMatrix2fv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniformMatrix2fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniformMatrix2fv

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
    #  void QOpenGLFunctions_4_3_Core::glUniformMatrix2fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glUniformMatrix2fvEiihPKf',
        location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform4iv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform4iv(GLint location,
    GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform4iv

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
    #  void QOpenGLFunctions_4_3_Core::glUniform4iv(GLint location, GLsizei
    #      count, const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glUniform4ivEiiPKi',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform3iv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform3iv(GLint location,
    GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform3iv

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
    #  void QOpenGLFunctions_4_3_Core::glUniform3iv(GLint location, GLsizei
    #      count, const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glUniform3ivEiiPKi',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform2iv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform2iv(GLint location,
    GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform2iv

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
    #  void QOpenGLFunctions_4_3_Core::glUniform2iv(GLint location, GLsizei
    #      count, const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glUniform2ivEiiPKi',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform1iv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform1iv(GLint location,
    GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform1iv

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
    #  void QOpenGLFunctions_4_3_Core::glUniform1iv(GLint location, GLsizei
    #      count, const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glUniform1ivEiiPKi',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform4fv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform4fv(GLint location,
    GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform4fv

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
    #  void QOpenGLFunctions_4_3_Core::glUniform4fv(GLint location, GLsizei
    #      count, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glUniform4fvEiiPKf',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform3fv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform3fv(GLint location,
    GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform3fv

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
    #  void QOpenGLFunctions_4_3_Core::glUniform3fv(GLint location, GLsizei
    #      count, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glUniform3fvEiiPKf',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform2fv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform2fv(GLint location,
    GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform2fv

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
    #  void QOpenGLFunctions_4_3_Core::glUniform2fv(GLint location, GLsizei
    #      count, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glUniform2fvEiiPKf',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform1fv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform1fv(GLint location,
    GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform1fv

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
    #  void QOpenGLFunctions_4_3_Core::glUniform1fv(GLint location, GLsizei
    #      count, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glUniform1fvEiiPKf',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, int, int, int)
  def glUniform4i(
      self,
      location: int,
      v0: int,
      v1: int,
      v2: int,
      v3: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform4i(GLint location,
    GLint v0, GLint v1, GLint v2, GLint v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform4i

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
    #  void QOpenGLFunctions_4_3_Core::glUniform4i(GLint location, GLint v0,
    #      GLint v1, GLint v2, GLint v3)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core11glUniform4iEiiiii',
        location, v0, v1, v2, v3,
    )

  @overload(int, int, int, int)
  def glUniform3i(self, location: int, v0: int, v1: int, v2: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform3i(GLint location,
    GLint v0, GLint v1, GLint v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform3i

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
    #  void QOpenGLFunctions_4_3_Core::glUniform3i(GLint location, GLint v0,
    #      GLint v1, GLint v2)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core11glUniform3iEiiii',
        location, v0, v1, v2,
    )

  @overload(int, int, int)
  def glUniform2i(self, location: int, v0: int, v1: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform2i(GLint location,
    GLint v0, GLint v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform2i

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.

    v1 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glUniform2i(GLint location, GLint v0,
    #      GLint v1)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core11glUniform2iEiii',
        location, v0, v1,
    )

  @overload(int, int)
  def glUniform1i(self, location: int, v0: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform1i(GLint location,
    GLint v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform1i

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glUniform1i(GLint location, GLint v0)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core11glUniform1iEii', location, v0,
    )

  @overload(int, float, float, float, float)
  def glUniform4f(
      self,
      location: int,
      v0: float,
      v1: float,
      v2: float,
      v3: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform4f(GLint location,
    GLfloat v0, GLfloat v1, GLfloat v2, GLfloat v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform4f

    Parameters
    ----------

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
    #  void QOpenGLFunctions_4_3_Core::glUniform4f(GLint location, GLfloat
    #      v0, GLfloat v1, GLfloat v2, GLfloat v3)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core11glUniform4fEiffff',
        location, v0, v1, v2, v3,
    )

  @overload(int, float, float, float)
  def glUniform3f(
      self,
      location: int,
      v0: float,
      v1: float,
      v2: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform3f(GLint location,
    GLfloat v0, GLfloat v1, GLfloat v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform3f

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : float
      Passed on as it is.

    v1 : float
      Passed on as it is.

    v2 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glUniform3f(GLint location, GLfloat
    #      v0, GLfloat v1, GLfloat v2)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core11glUniform3fEifff',
        location, v0, v1, v2,
    )

  @overload(int, float, float)
  def glUniform2f(self, location: int, v0: float, v1: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform2f(GLint location,
    GLfloat v0, GLfloat v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform2f

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : float
      Passed on as it is.

    v1 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glUniform2f(GLint location, GLfloat
    #      v0, GLfloat v1)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core11glUniform2fEiff',
        location, v0, v1,
    )

  @overload(int, float)
  def glUniform1f(self, location: int, v0: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform1f(GLint location,
    GLfloat v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform1f

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glUniform1f(GLint location, GLfloat
    #      v0)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core11glUniform1fEif', location, v0,
    )

  @overload(int)
  def glUseProgram(self, program: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUseProgram(GLuint
    program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUseProgram

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glUseProgram(GLuint program)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glUseProgramEj', program,
    )

  @overload(int)
  def glLinkProgram(self, program: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glLinkProgram(GLuint
    program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glLinkProgram

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glLinkProgram(GLuint program)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core13glLinkProgramEj', program,
    )

  @overload(int)
  def glIsShader(self, shader: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_3_Core::glIsShader(GLuint
    shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glIsShader

    Parameters
    ----------

    shader : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_3_Core::glIsShader(GLuint shader)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core10glIsShaderEj', shader,
    )

  @overload(int)
  def glIsProgram(self, program: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_3_Core::glIsProgram(GLuint
    program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glIsProgram

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_3_Core::glIsProgram(GLuint program)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core11glIsProgramEj', program,
    )

  @overload(int, int)
  def glGetVertexAttribiv(self, index: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetVertexAttribiv(GLuint
    index, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetVertexAttribiv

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
    #  void QOpenGLFunctions_4_3_Core::glGetVertexAttribiv(GLuint index,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glGetVertexAttribivEjjPi',
        index, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetVertexAttribfv(self, index: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetVertexAttribfv(GLuint
    index, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetVertexAttribfv

    Parameters
    ----------

    index : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGetVertexAttribfv(GLuint index,
    #      GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glGetVertexAttribfvEjjPf',
        index, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetVertexAttribdv(self, index: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetVertexAttribdv(GLuint
    index, GLenum pname, GLdouble *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetVertexAttribdv

    Parameters
    ----------

    index : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGetVertexAttribdv(GLuint index,
    #      GLenum pname, GLdouble *params)
    params = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glGetVertexAttribdvEjjPd',
        index, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetUniformiv(self, program: int, location: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetUniformiv(GLuint
    program, GLint location, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetUniformiv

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
    #  void QOpenGLFunctions_4_3_Core::glGetUniformiv(GLuint program, GLint
    #      location, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core14glGetUniformivEjiPi',
        program, location, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetUniformfv(self, program: int, location: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetUniformfv(GLuint
    program, GLint location, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetUniformfv

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGetUniformfv(GLuint program, GLint
    #      location, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core14glGetUniformfvEjiPf',
        program, location, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetShaderiv(self, shader: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetShaderiv(GLuint shader,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetShaderiv

    Parameters
    ----------

    shader : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGetShaderiv(GLuint shader, GLenum
    #      pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core13glGetShaderivEjjPi',
        shader, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetProgramiv(self, program: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetProgramiv(GLuint
    program, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetProgramiv

    Parameters
    ----------

    program : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGetProgramiv(GLuint program, GLenum
    #      pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core14glGetProgramivEjjPi',
        program, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetAttachedShaders(
      self,
      program: int,
      maxCount: int,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetAttachedShaders(GLuint
    program, GLsizei maxCount, GLsizei *count, GLuint *obj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    maxCount : int
      Passed on as it is.

    Returns
    -------

    Tuple[int, int]
      What Qt left in 'count' and 'obj', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGetAttachedShaders(GLuint program,
    #      GLsizei maxCount, GLsizei *count, GLuint *obj)
    count = ctypes.c_int()
    obj = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glGetAttachedShadersEjiPiPj',
        program, maxCount, ctypes.addressof(count), ctypes.addressof(obj),
    )
    return count.value, obj.value

  @overload(int)
  def glEnableVertexAttribArray(self, index: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glEnableVertexAttribArray(GLuint index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glEnableVertexAttribArray(GLuint
    #      index)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core25glEnableVertexAttribArrayEj',
        index,
    )

  @overload(int)
  def glDisableVertexAttribArray(self, index: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glDisableVertexAttribArray(GLuint index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glDisableVertexAttribArray(GLuint
    #      index)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core26glDisableVertexAttribArrayEj',
        index,
    )

  @overload(int, int)
  def glDetachShader(self, program: int, shader: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glDetachShader(GLuint
    program, GLuint shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glDetachShader

    Parameters
    ----------

    program : int
      Passed on as it is.

    shader : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glDetachShader(GLuint program, GLuint
    #      shader)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core14glDetachShaderEjj',
        program, shader,
    )

  @overload(int)
  def glDeleteShader(self, shader: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glDeleteShader(GLuint
    shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glDeleteShader

    Parameters
    ----------

    shader : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glDeleteShader(GLuint shader)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core14glDeleteShaderEj', shader,
    )

  @overload(int)
  def glDeleteProgram(self, program: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glDeleteProgram(GLuint
    program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glDeleteProgram

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glDeleteProgram(GLuint program)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core15glDeleteProgramEj', program,
    )

  @overload(int)
  def glCreateShader(self, type: int) -> int:
    """
    Calls Qt's 'GLuint QOpenGLFunctions_4_3_Core::glCreateShader(GLenum
    type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glCreateShader

    Parameters
    ----------

    type : int
      Passed on as it is.
    """
    #  GLuint QOpenGLFunctions_4_3_Core::glCreateShader(GLenum type)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core14glCreateShaderEj', type,
    )

  def glCreateProgram(self) -> int:
    """
    Calls Qt's 'GLuint QOpenGLFunctions_4_3_Core::glCreateProgram()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glCreateProgram
    """
    #  GLuint QOpenGLFunctions_4_3_Core::glCreateProgram()
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core15glCreateProgramEv',
    )

  @overload(int)
  def glCompileShader(self, shader: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glCompileShader(GLuint
    shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glCompileShader

    Parameters
    ----------

    shader : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glCompileShader(GLuint shader)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core15glCompileShaderEj', shader,
    )

  @overload(int, int)
  def glAttachShader(self, program: int, shader: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glAttachShader(GLuint
    program, GLuint shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glAttachShader

    Parameters
    ----------

    program : int
      Passed on as it is.

    shader : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glAttachShader(GLuint program, GLuint
    #      shader)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core14glAttachShaderEjj',
        program, shader,
    )

  @overload(int, int)
  def glStencilMaskSeparate(self, face: int, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glStencilMaskSeparate(GLenum
    face, GLuint mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    face : int
      Passed on as it is.

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glStencilMaskSeparate(GLenum face,
    #      GLuint mask)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core21glStencilMaskSeparateEjj',
        face, mask,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glStencilFuncSeparate(GLenum
    face, GLenum func, GLint ref, GLuint mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glStencilFuncSeparate(GLenum face,
    #      GLenum func, GLint ref, GLuint mask)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core21glStencilFuncSeparateEjjij',
        face, func, ref, mask,
    )

  @overload(int, int, int, int)
  def glStencilOpSeparate(
      self,
      face: int,
      sfail: int,
      dpfail: int,
      dppass: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glStencilOpSeparate(GLenum
    face, GLenum sfail, GLenum dpfail, GLenum dppass)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glStencilOpSeparate

    Parameters
    ----------

    face : int
      Passed on as it is.

    sfail : int
      Passed on as it is.

    dpfail : int
      Passed on as it is.

    dppass : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glStencilOpSeparate(GLenum face,
    #      GLenum sfail, GLenum dpfail, GLenum dppass)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glStencilOpSeparateEjjjj',
        face, sfail, dpfail, dppass,
    )

  @overload(int, list)
  def glDrawBuffers(self, n: int, bufs: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glDrawBuffers(GLsizei n,
    const GLenum *bufs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glDrawBuffers

    Parameters
    ----------

    n : int
      Passed on as it is.

    bufs : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glDrawBuffers(GLsizei n, const GLenum
    #      *bufs)
    bufs = (ctypes.c_uint * len(bufs))(*bufs)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core13glDrawBuffersEiPKj',
        n, ctypes.addressof(bufs),
    )

  @overload(int, int)
  def glBlendEquationSeparate(self, modeRGB: int, modeAlpha: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glBlendEquationSeparate(GLenum modeRGB, GLenum
    modeAlpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    modeRGB : int
      Passed on as it is.

    modeAlpha : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glBlendEquationSeparate(GLenum
    #      modeRGB, GLenum modeAlpha)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core23glBlendEquationSeparateEjj',
        modeRGB, modeAlpha,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniformMatrix4x3fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glUniformMatrix4x3fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glUniformMatrix4x3fvEiihPKf',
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniformMatrix3x4fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glUniformMatrix3x4fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glUniformMatrix3x4fvEiihPKf',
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniformMatrix4x2fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glUniformMatrix4x2fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glUniformMatrix4x2fvEiihPKf',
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniformMatrix2x4fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glUniformMatrix2x4fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glUniformMatrix2x4fvEiihPKf',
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniformMatrix3x2fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glUniformMatrix3x2fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glUniformMatrix3x2fvEiihPKf',
        location, count, transpose, ctypes.addressof(value),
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniformMatrix2x3fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glUniformMatrix2x3fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glUniformMatrix2x3fvEiihPKf',
        location, count, transpose, ctypes.addressof(value),
    )

  @overload(int)
  def glIsVertexArray(self, array: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_3_Core::glIsVertexArray(GLuint
    array)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glIsVertexArray

    Parameters
    ----------

    array : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_3_Core::glIsVertexArray(GLuint array)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core15glIsVertexArrayEj', array,
    )

  @overload(int)
  def glGenVertexArrays(self, n: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGenVertexArrays(GLsizei n,
    GLuint *arrays)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGenVertexArrays

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'arrays', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGenVertexArrays(GLsizei n, GLuint
    #      *arrays)
    arrays = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core17glGenVertexArraysEiPj',
        n, ctypes.addressof(arrays),
    )
    return arrays.value

  @overload(int, list)
  def glDeleteVertexArrays(self, n: int, arrays: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glDeleteVertexArrays(GLsizei
    n, const GLuint *arrays)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    arrays : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glDeleteVertexArrays(GLsizei n, const
    #      GLuint *arrays)
    arrays = (ctypes.c_uint * len(arrays))(*arrays)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glDeleteVertexArraysEiPKj',
        n, ctypes.addressof(arrays),
    )

  @overload(int)
  def glBindVertexArray(self, array: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glBindVertexArray(GLuint
    array)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glBindVertexArray

    Parameters
    ----------

    array : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glBindVertexArray(GLuint array)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core17glBindVertexArrayEj', array,
    )

  @overload(int, int, int)
  def glFlushMappedBufferRange(
      self,
      target: int,
      offset: int,
      length: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glFlushMappedBufferRange(GLenum target,
    GLintptr offset, GLsizeiptr length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    offset : int
      Passed on as it is.

    length : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glFlushMappedBufferRange(GLenum
    #      target, GLintptr offset, GLsizeiptr length)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core24glFlushMappedBufferRangeEjll',
        target, offset, length,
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
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glFramebufferTextureLayer(GLenum target,
    GLenum attachment, GLuint texture, GLint level, GLint layer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glFramebufferTextureLayer(GLenum
    #      target, GLenum attachment, GLuint texture, GLint level, GLint
    #      layer)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core25glFramebufferTextureLayerEjj'
        'jii',
        target, attachment, texture, level, layer,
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
    QOpenGLFunctions_4_3_Core::glRenderbufferStorageMultisample(GLenum
    target, GLsizei samples, GLenum internalformat, GLsizei width, GLsizei
    height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void
    #      QOpenGLFunctions_4_3_Core::glRenderbufferStorageMultisample(GLenum
    #      target, GLsizei samples, GLenum internalformat, GLsizei width,
    #      GLsizei height)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core32glRenderbufferStorageMultisa'
        'mpleEjijii',
        target, samples, internalformat, width, height,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glBlitFramebuffer(GLint
    srcX0, GLint srcY0, GLint srcX1, GLint srcY1, GLint dstX0, GLint dstY0,
    GLint dstX1, GLint dstY1, GLbitfield mask, GLenum filter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glBlitFramebuffer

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
    #  void QOpenGLFunctions_4_3_Core::glBlitFramebuffer(GLint srcX0, GLint
    #      srcY0, GLint srcX1, GLint srcY1, GLint dstX0, GLint dstY0, GLint
    #      dstX1, GLint dstY1, GLbitfield mask, GLenum filter)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core17glBlitFramebufferEiiiiiiiijj',
        srcX0, srcY0, srcX1, srcY1, dstX0, dstY0, dstX1, dstY1, mask, filter,
    )

  @overload(int)
  def glGenerateMipmap(self, target: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGenerateMipmap(GLenum
    target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGenerateMipmap

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glGenerateMipmap(GLenum target)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core16glGenerateMipmapEj', target,
    )

  @overload(int, int, int)
  def glGetFramebufferAttachmentParameteriv(
      self,
      target: int,
      attachment: int,
      pname: int,
  ) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glGetFramebufferAttachmentParameteriv(GLenum
    target, GLenum attachment, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    attachment : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGetFramebufferAttachmentParameteriv(
    #      GLenum target, GLenum attachment, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core37glGetFramebufferAttachmentPa'
        'rameterivEjjjPi',
        target, attachment, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int, int)
  def glFramebufferRenderbuffer(
      self,
      target: int,
      attachment: int,
      renderbuffertarget: int,
      renderbuffer: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glFramebufferRenderbuffer(GLenum target,
    GLenum attachment, GLenum renderbuffertarget, GLuint renderbuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glFramebufferRenderbuffer(GLenum
    #      target, GLenum attachment, GLenum renderbuffertarget, GLuint
    #      renderbuffer)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core25glFramebufferRenderbufferEjj'
        'jj',
        target, attachment, renderbuffertarget, renderbuffer,
    )

  @overload(int, int, int, int, int, int)
  def glFramebufferTexture3D(
      self,
      target: int,
      attachment: int,
      textarget: int,
      texture: int,
      level: int,
      zoffset: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glFramebufferTexture3D(GLenum
    target, GLenum attachment, GLenum textarget, GLuint texture, GLint level,
    GLint zoffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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

    zoffset : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glFramebufferTexture3D(GLenum target,
    #      GLenum attachment, GLenum textarget, GLuint texture, GLint level,
    #      GLint zoffset)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core22glFramebufferTexture3DEjjjji'
        'i',
        target, attachment, textarget, texture, level, zoffset,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glFramebufferTexture2D(GLenum
    target, GLenum attachment, GLenum textarget, GLuint texture, GLint
    level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glFramebufferTexture2D(GLenum target,
    #      GLenum attachment, GLenum textarget, GLuint texture, GLint level)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core22glFramebufferTexture2DEjjjji',
        target, attachment, textarget, texture, level,
    )

  @overload(int, int, int, int, int)
  def glFramebufferTexture1D(
      self,
      target: int,
      attachment: int,
      textarget: int,
      texture: int,
      level: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glFramebufferTexture1D(GLenum
    target, GLenum attachment, GLenum textarget, GLuint texture, GLint
    level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glFramebufferTexture1D(GLenum target,
    #      GLenum attachment, GLenum textarget, GLuint texture, GLint level)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core22glFramebufferTexture1DEjjjji',
        target, attachment, textarget, texture, level,
    )

  @overload(int)
  def glCheckFramebufferStatus(self, target: int) -> int:
    """
    Calls Qt's 'GLenum
    QOpenGLFunctions_4_3_Core::glCheckFramebufferStatus(GLenum target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  GLenum QOpenGLFunctions_4_3_Core::glCheckFramebufferStatus(GLenum
    #      target)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core24glCheckFramebufferStatusEj',
        target,
    )

  @overload(int)
  def glGenFramebuffers(self, n: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGenFramebuffers(GLsizei n,
    GLuint *framebuffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGenFramebuffers

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'framebuffers', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGenFramebuffers(GLsizei n, GLuint
    #      *framebuffers)
    framebuffers = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core17glGenFramebuffersEiPj',
        n, ctypes.addressof(framebuffers),
    )
    return framebuffers.value

  @overload(int, list)
  def glDeleteFramebuffers(self, n: int, framebuffers: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glDeleteFramebuffers(GLsizei
    n, const GLuint *framebuffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    framebuffers : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glDeleteFramebuffers(GLsizei n, const
    #      GLuint *framebuffers)
    framebuffers = (ctypes.c_uint * len(framebuffers))(*framebuffers)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glDeleteFramebuffersEiPKj',
        n, ctypes.addressof(framebuffers),
    )

  @overload(int, int)
  def glBindFramebuffer(self, target: int, framebuffer: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glBindFramebuffer(GLenum
    target, GLuint framebuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glBindFramebuffer

    Parameters
    ----------

    target : int
      Passed on as it is.

    framebuffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glBindFramebuffer(GLenum target,
    #      GLuint framebuffer)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core17glBindFramebufferEjj',
        target, framebuffer,
    )

  @overload(int)
  def glIsFramebuffer(self, framebuffer: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_3_Core::glIsFramebuffer(GLuint
    framebuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glIsFramebuffer

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_3_Core::glIsFramebuffer(GLuint
    #      framebuffer)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core15glIsFramebufferEj',
        framebuffer,
    )

  @overload(int, int)
  def glGetRenderbufferParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glGetRenderbufferParameteriv(GLenum target,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glGetRenderbufferParameteriv(GLenum
    #      target, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core28glGetRenderbufferParameteriv'
        'EjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int, int)
  def glRenderbufferStorage(
      self,
      target: int,
      internalformat: int,
      width: int,
      height: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glRenderbufferStorage(GLenum
    target, GLenum internalformat, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glRenderbufferStorage(GLenum target,
    #      GLenum internalformat, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core21glRenderbufferStorageEjjii',
        target, internalformat, width, height,
    )

  @overload(int)
  def glGenRenderbuffers(self, n: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGenRenderbuffers(GLsizei n,
    GLuint *renderbuffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGenRenderbuffers

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'renderbuffers', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGenRenderbuffers(GLsizei n, GLuint
    #      *renderbuffers)
    renderbuffers = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glGenRenderbuffersEiPj',
        n, ctypes.addressof(renderbuffers),
    )
    return renderbuffers.value

  @overload(int, list)
  def glDeleteRenderbuffers(self, n: int, renderbuffers: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glDeleteRenderbuffers(GLsizei
    n, const GLuint *renderbuffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    renderbuffers : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glDeleteRenderbuffers(GLsizei n, const
    #      GLuint *renderbuffers)
    renderbuffers = (ctypes.c_uint * len(renderbuffers))(*renderbuffers)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core21glDeleteRenderbuffersEiPKj',
        n, ctypes.addressof(renderbuffers),
    )

  @overload(int, int)
  def glBindRenderbuffer(self, target: int, renderbuffer: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glBindRenderbuffer(GLenum
    target, GLuint renderbuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glBindRenderbuffer

    Parameters
    ----------

    target : int
      Passed on as it is.

    renderbuffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glBindRenderbuffer(GLenum target,
    #      GLuint renderbuffer)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glBindRenderbufferEjj',
        target, renderbuffer,
    )

  @overload(int)
  def glIsRenderbuffer(self, renderbuffer: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_3_Core::glIsRenderbuffer(GLuint
    renderbuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glIsRenderbuffer

    Parameters
    ----------

    renderbuffer : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_3_Core::glIsRenderbuffer(GLuint
    #      renderbuffer)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core16glIsRenderbufferEj',
        renderbuffer,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glClearBufferfi(GLenum
    buffer, GLint drawbuffer, GLfloat depth, GLint stencil)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glClearBufferfi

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
    #  void QOpenGLFunctions_4_3_Core::glClearBufferfi(GLenum buffer, GLint
    #      drawbuffer, GLfloat depth, GLint stencil)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core15glClearBufferfiEjifi',
        buffer, drawbuffer, depth, stencil,
    )

  @overload(int, int, list)
  def glClearBufferfv(
      self,
      buffer: int,
      drawbuffer: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glClearBufferfv(GLenum
    buffer, GLint drawbuffer, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glClearBufferfv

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
    #  void QOpenGLFunctions_4_3_Core::glClearBufferfv(GLenum buffer, GLint
    #      drawbuffer, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core15glClearBufferfvEjiPKf',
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glClearBufferuiv(GLenum
    buffer, GLint drawbuffer, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glClearBufferuiv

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
    #  void QOpenGLFunctions_4_3_Core::glClearBufferuiv(GLenum buffer, GLint
    #      drawbuffer, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core16glClearBufferuivEjiPKj',
        buffer, drawbuffer, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glClearBufferiv(
      self,
      buffer: int,
      drawbuffer: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glClearBufferiv(GLenum
    buffer, GLint drawbuffer, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glClearBufferiv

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
    #  void QOpenGLFunctions_4_3_Core::glClearBufferiv(GLenum buffer, GLint
    #      drawbuffer, const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core15glClearBufferivEjiPKi',
        buffer, drawbuffer, ctypes.addressof(value),
    )

  @overload(int, int)
  def glGetTexParameterIuiv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetTexParameterIuiv(GLenum
    target, GLenum pname, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glGetTexParameterIuiv(GLenum target,
    #      GLenum pname, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core21glGetTexParameterIuivEjjPj',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexParameterIiv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetTexParameterIiv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glGetTexParameterIiv(GLenum target,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glGetTexParameterIivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, list)
  def glTexParameterIuiv(
      self,
      target: int,
      pname: int,
      params: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glTexParameterIuiv(GLenum
    target, GLenum pname, const GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glTexParameterIuiv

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
    #  void QOpenGLFunctions_4_3_Core::glTexParameterIuiv(GLenum target,
    #      GLenum pname, const GLuint *params)
    params = (ctypes.c_uint * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glTexParameterIuivEjjPKj',
        target, pname, ctypes.addressof(params),
    )

  @overload(int, int, list)
  def glTexParameterIiv(self, target: int, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glTexParameterIiv(GLenum
    target, GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glTexParameterIiv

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
    #  void QOpenGLFunctions_4_3_Core::glTexParameterIiv(GLenum target,
    #      GLenum pname, const GLint *params)
    params = (ctypes.c_int * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core17glTexParameterIivEjjPKi',
        target, pname, ctypes.addressof(params),
    )

  @overload(int, int, list)
  def glUniform4uiv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform4uiv(GLint location,
    GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform4uiv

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
    #  void QOpenGLFunctions_4_3_Core::glUniform4uiv(GLint location, GLsizei
    #      count, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core13glUniform4uivEiiPKj',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform3uiv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform3uiv(GLint location,
    GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform3uiv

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
    #  void QOpenGLFunctions_4_3_Core::glUniform3uiv(GLint location, GLsizei
    #      count, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core13glUniform3uivEiiPKj',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform2uiv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform2uiv(GLint location,
    GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform2uiv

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
    #  void QOpenGLFunctions_4_3_Core::glUniform2uiv(GLint location, GLsizei
    #      count, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core13glUniform2uivEiiPKj',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform1uiv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform1uiv(GLint location,
    GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform1uiv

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
    #  void QOpenGLFunctions_4_3_Core::glUniform1uiv(GLint location, GLsizei
    #      count, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core13glUniform1uivEiiPKj',
        location, count, ctypes.addressof(value),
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform4ui(GLint location,
    GLuint v0, GLuint v1, GLuint v2, GLuint v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform4ui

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
    #  void QOpenGLFunctions_4_3_Core::glUniform4ui(GLint location, GLuint
    #      v0, GLuint v1, GLuint v2, GLuint v3)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glUniform4uiEijjjj',
        location, v0, v1, v2, v3,
    )

  @overload(int, int, int, int)
  def glUniform3ui(self, location: int, v0: int, v1: int, v2: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform3ui(GLint location,
    GLuint v0, GLuint v1, GLuint v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform3ui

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
    #  void QOpenGLFunctions_4_3_Core::glUniform3ui(GLint location, GLuint
    #      v0, GLuint v1, GLuint v2)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glUniform3uiEijjj',
        location, v0, v1, v2,
    )

  @overload(int, int, int)
  def glUniform2ui(self, location: int, v0: int, v1: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform2ui(GLint location,
    GLuint v0, GLuint v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform2ui

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.

    v1 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glUniform2ui(GLint location, GLuint
    #      v0, GLuint v1)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glUniform2uiEijj',
        location, v0, v1,
    )

  @overload(int, int)
  def glUniform1ui(self, location: int, v0: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform1ui(GLint location,
    GLuint v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform1ui

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glUniform1ui(GLint location, GLuint
    #      v0)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glUniform1uiEij',
        location, v0,
    )

  @overload(int, int)
  def glGetUniformuiv(self, program: int, location: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetUniformuiv(GLuint
    program, GLint location, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetUniformuiv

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
    #  void QOpenGLFunctions_4_3_Core::glGetUniformuiv(GLuint program, GLint
    #      location, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core15glGetUniformuivEjiPj',
        program, location, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetVertexAttribIuiv(self, index: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetVertexAttribIuiv(GLuint
    index, GLenum pname, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glGetVertexAttribIuiv(GLuint index,
    #      GLenum pname, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core21glGetVertexAttribIuivEjjPj',
        index, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetVertexAttribIiv(self, index: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetVertexAttribIiv(GLuint
    index, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glGetVertexAttribIiv(GLuint index,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glGetVertexAttribIivEjjPi',
        index, pname, ctypes.addressof(params),
    )
    return params.value

  def glEndConditionalRender(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glEndConditionalRender()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html
    """
    #  void QOpenGLFunctions_4_3_Core::glEndConditionalRender()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core22glEndConditionalRenderEv',
    )

  @overload(int, int)
  def glBeginConditionalRender(self, id: int, mode: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glBeginConditionalRender(GLuint id, GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    id : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glBeginConditionalRender(GLuint id,
    #      GLenum mode)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core24glBeginConditionalRenderEjj',
        id, mode,
    )

  @overload(int, int)
  def glClampColor(self, target: int, clamp: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glClampColor(GLenum target,
    GLenum clamp)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glClampColor

    Parameters
    ----------

    target : int
      Passed on as it is.

    clamp : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glClampColor(GLenum target, GLenum
    #      clamp)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glClampColorEjj',
        target, clamp,
    )

  @overload(int, int, int)
  def glBindBufferBase(self, target: int, index: int, buffer: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glBindBufferBase(GLenum
    target, GLuint index, GLuint buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glBindBufferBase

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.

    buffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glBindBufferBase(GLenum target, GLuint
    #      index, GLuint buffer)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core16glBindBufferBaseEjjj',
        target, index, buffer,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glBindBufferRange(GLenum
    target, GLuint index, GLuint buffer, GLintptr offset, GLsizeiptr size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glBindBufferRange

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
    #  void QOpenGLFunctions_4_3_Core::glBindBufferRange(GLenum target,
    #      GLuint index, GLuint buffer, GLintptr offset, GLsizeiptr size)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core17glBindBufferRangeEjjjll',
        target, index, buffer, offset, size,
    )

  def glEndTransformFeedback(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glEndTransformFeedback()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html
    """
    #  void QOpenGLFunctions_4_3_Core::glEndTransformFeedback()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core22glEndTransformFeedbackEv',
    )

  @overload(int)
  def glBeginTransformFeedback(self, primitiveMode: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glBeginTransformFeedback(GLenum
    primitiveMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    primitiveMode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glBeginTransformFeedback(GLenum
    #      primitiveMode)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core24glBeginTransformFeedbackEj',
        primitiveMode,
    )

  @overload(int, int)
  def glIsEnabledi(self, target: int, index: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_3_Core::glIsEnabledi(GLenum
    target, GLuint index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glIsEnabledi

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_3_Core::glIsEnabledi(GLenum target,
    #      GLuint index)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glIsEnablediEjj',
        target, index,
    )

  @overload(int, int)
  def glDisablei(self, target: int, index: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glDisablei(GLenum target,
    GLuint index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glDisablei

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glDisablei(GLenum target, GLuint
    #      index)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core10glDisableiEjj', target, index,
    )

  @overload(int, int)
  def glEnablei(self, target: int, index: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glEnablei(GLenum target,
    GLuint index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glEnablei

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glEnablei(GLenum target, GLuint index)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core9glEnableiEjj', target, index,
    )

  @overload(int, int)
  def glGetIntegeri_v(self, target: int, index: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetIntegeri_v(GLenum
    target, GLuint index, GLint *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetIntegeri_v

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
    #  void QOpenGLFunctions_4_3_Core::glGetIntegeri_v(GLenum target, GLuint
    #      index, GLint *data)
    data = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core15glGetIntegeri_vEjjPi',
        target, index, ctypes.addressof(data),
    )
    return data.value

  @overload(int, int)
  def glGetBooleani_v(self, target: int, index: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetBooleani_v(GLenum
    target, GLuint index, GLboolean *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetBooleani_v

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
    #  void QOpenGLFunctions_4_3_Core::glGetBooleani_v(GLenum target, GLuint
    #      index, GLboolean *data)
    data = ctypes.c_ubyte()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core15glGetBooleani_vEjjPh',
        target, index, ctypes.addressof(data),
    )
    return data.value

  @overload(int, int, int, int, int)
  def glColorMaski(self, index: int, r: int, g: int, b: int, a: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glColorMaski(GLuint index,
    GLboolean r, GLboolean g, GLboolean b, GLboolean a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glColorMaski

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
    #  void QOpenGLFunctions_4_3_Core::glColorMaski(GLuint index, GLboolean
    #      r, GLboolean g, GLboolean b, GLboolean a)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glColorMaskiEjhhhh',
        index, r, g, b, a,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glCopyBufferSubData(GLenum
    readTarget, GLenum writeTarget, GLintptr readOffset, GLintptr
    writeOffset, GLsizeiptr size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glCopyBufferSubData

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
    #  void QOpenGLFunctions_4_3_Core::glCopyBufferSubData(GLenum readTarget,
    #      GLenum writeTarget, GLintptr readOffset, GLintptr writeOffset,
    #      GLsizeiptr size)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glCopyBufferSubDataEjjlll',
        readTarget, writeTarget, readOffset, writeOffset, size,
    )

  @overload(int, int, int)
  def glUniformBlockBinding(
      self,
      program: int,
      uniformBlockIndex: int,
      uniformBlockBinding: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniformBlockBinding(GLuint
    program, GLuint uniformBlockIndex, GLuint uniformBlockBinding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    uniformBlockIndex : int
      Passed on as it is.

    uniformBlockBinding : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glUniformBlockBinding(GLuint program,
    #      GLuint uniformBlockIndex, GLuint uniformBlockBinding)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core21glUniformBlockBindingEjjj',
        program, uniformBlockIndex, uniformBlockBinding,
    )

  @overload(int, int, int)
  def glGetActiveUniformBlockiv(
      self,
      program: int,
      uniformBlockIndex: int,
      pname: int,
  ) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glGetActiveUniformBlockiv(GLuint program,
    GLuint uniformBlockIndex, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glGetActiveUniformBlockiv(GLuint
    #      program, GLuint uniformBlockIndex, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core25glGetActiveUniformBlockivEjj'
        'jPi',
        program, uniformBlockIndex, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, list, int)
  def glGetActiveUniformsiv(
      self,
      program: int,
      uniformCount: int,
      uniformIndices: list,
      pname: int,
  ) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetActiveUniformsiv(GLuint
    program, GLsizei uniformCount, const GLuint *uniformIndices, GLenum
    pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glGetActiveUniformsiv(GLuint program,
    #      GLsizei uniformCount, const GLuint *uniformIndices, GLenum pname,
    #      GLint *params)
    uniformIndices = (ctypes.c_uint * len(uniformIndices))(*uniformIndices)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core21glGetActiveUniformsivEjiPKjj'
        'Pi',
        program, uniformCount, ctypes.addressof(uniformIndices), pname,
        ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glPrimitiveRestartIndex(self, index: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glPrimitiveRestartIndex(GLuint index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glPrimitiveRestartIndex(GLuint index)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core23glPrimitiveRestartIndexEj',
        index,
    )

  @overload(int, int, int)
  def glTexBuffer(
      self,
      target: int,
      internalformat: int,
      buffer: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glTexBuffer(GLenum target,
    GLenum internalformat, GLuint buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glTexBuffer

    Parameters
    ----------

    target : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    buffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glTexBuffer(GLenum target, GLenum
    #      internalformat, GLuint buffer)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core11glTexBufferEjjj',
        target, internalformat, buffer,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glDrawArraysInstanced(GLenum
    mode, GLint first, GLsizei count, GLsizei instancecount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glDrawArraysInstanced(GLenum mode,
    #      GLint first, GLsizei count, GLsizei instancecount)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core21glDrawArraysInstancedEjiii',
        mode, first, count, instancecount,
    )

  @overload(int, int)
  def glSampleMaski(self, index: int, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glSampleMaski(GLuint index,
    GLbitfield mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glSampleMaski

    Parameters
    ----------

    index : int
      Passed on as it is.

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glSampleMaski(GLuint index, GLbitfield
    #      mask)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core13glSampleMaskiEjj',
        index, mask,
    )

  @overload(int, int)
  def glGetMultisamplefv(self, pname: int, index: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetMultisamplefv(GLenum
    pname, GLuint index, GLfloat *val)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetMultisamplefv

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
    #  void QOpenGLFunctions_4_3_Core::glGetMultisamplefv(GLenum pname,
    #      GLuint index, GLfloat *val)
    val = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glGetMultisamplefvEjjPf',
        pname, index, ctypes.addressof(val),
    )
    return val.value

  @overload(int, int, int, int, int, int, int)
  def glTexImage3DMultisample(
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
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glTexImage3DMultisample(GLenum target, GLsizei
    samples, GLint internalformat, GLsizei width, GLsizei height, GLsizei
    depth, GLboolean fixedsamplelocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glTexImage3DMultisample(GLenum target,
    #      GLsizei samples, GLint internalformat, GLsizei width, GLsizei
    #      height, GLsizei depth, GLboolean fixedsamplelocations)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core23glTexImage3DMultisampleEjiii'
        'iih',
        target, samples, internalformat, width, height, depth,
        fixedsamplelocations,
    )

  @overload(int, int, int, int, int, int)
  def glTexImage2DMultisample(
      self,
      target: int,
      samples: int,
      internalformat: int,
      width: int,
      height: int,
      fixedsamplelocations: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glTexImage2DMultisample(GLenum target, GLsizei
    samples, GLint internalformat, GLsizei width, GLsizei height, GLboolean
    fixedsamplelocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glTexImage2DMultisample(GLenum target,
    #      GLsizei samples, GLint internalformat, GLsizei width, GLsizei
    #      height, GLboolean fixedsamplelocations)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core23glTexImage2DMultisampleEjiii'
        'ih',
        target, samples, internalformat, width, height, fixedsamplelocations,
    )

  @overload(int)
  def glGetInteger64v(self, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetInteger64v(GLenum pname,
    GLint64 *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetInteger64v

    Parameters
    ----------

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGetInteger64v(GLenum pname, GLint64
    #      *params)
    params = ctypes.c_longlong()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core15glGetInteger64vEjPl',
        pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glProvokingVertex(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProvokingVertex(GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProvokingVertex

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glProvokingVertex(GLenum mode)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core17glProvokingVertexEj', mode,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glFramebufferTexture(GLenum
    target, GLenum attachment, GLuint texture, GLint level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glFramebufferTexture(GLenum target,
    #      GLenum attachment, GLuint texture, GLint level)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glFramebufferTextureEjjji',
        target, attachment, texture, level,
    )

  @overload(int, int)
  def glGetBufferParameteri64v(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glGetBufferParameteri64v(GLenum target, GLenum
    pname, GLint64 *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glGetBufferParameteri64v(GLenum
    #      target, GLenum pname, GLint64 *params)
    params = ctypes.c_longlong()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core24glGetBufferParameteri64vEjjP'
        'l',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetInteger64i_v(self, target: int, index: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetInteger64i_v(GLenum
    target, GLuint index, GLint64 *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetInteger64i_v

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
    #  void QOpenGLFunctions_4_3_Core::glGetInteger64i_v(GLenum target,
    #      GLuint index, GLint64 *data)
    data = ctypes.c_longlong()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core17glGetInteger64i_vEjjPl',
        target, index, ctypes.addressof(data),
    )
    return data.value

  @overload(int, int, int, list)
  def glVertexAttribP4uiv(
      self,
      index: int,
      type: int,
      normalized: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribP4uiv(GLuint
    index, GLenum type, GLboolean normalized, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glVertexAttribP4uiv

    Parameters
    ----------

    index : int
      Passed on as it is.

    type : int
      Passed on as it is.

    normalized : int
      Passed on as it is.

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glVertexAttribP4uiv(GLuint index,
    #      GLenum type, GLboolean normalized, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glVertexAttribP4uivEjjhPKj',
        index, type, normalized, ctypes.addressof(value),
    )

  @overload(int, int, int, int)
  def glVertexAttribP4ui(
      self,
      index: int,
      type: int,
      normalized: int,
      value: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribP4ui(GLuint
    index, GLenum type, GLboolean normalized, GLuint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glVertexAttribP4ui

    Parameters
    ----------

    index : int
      Passed on as it is.

    type : int
      Passed on as it is.

    normalized : int
      Passed on as it is.

    value : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glVertexAttribP4ui(GLuint index,
    #      GLenum type, GLboolean normalized, GLuint value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glVertexAttribP4uiEjjhj',
        index, type, normalized, value,
    )

  @overload(int, int, int, list)
  def glVertexAttribP3uiv(
      self,
      index: int,
      type: int,
      normalized: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribP3uiv(GLuint
    index, GLenum type, GLboolean normalized, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glVertexAttribP3uiv

    Parameters
    ----------

    index : int
      Passed on as it is.

    type : int
      Passed on as it is.

    normalized : int
      Passed on as it is.

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glVertexAttribP3uiv(GLuint index,
    #      GLenum type, GLboolean normalized, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glVertexAttribP3uivEjjhPKj',
        index, type, normalized, ctypes.addressof(value),
    )

  @overload(int, int, int, int)
  def glVertexAttribP3ui(
      self,
      index: int,
      type: int,
      normalized: int,
      value: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribP3ui(GLuint
    index, GLenum type, GLboolean normalized, GLuint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glVertexAttribP3ui

    Parameters
    ----------

    index : int
      Passed on as it is.

    type : int
      Passed on as it is.

    normalized : int
      Passed on as it is.

    value : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glVertexAttribP3ui(GLuint index,
    #      GLenum type, GLboolean normalized, GLuint value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glVertexAttribP3uiEjjhj',
        index, type, normalized, value,
    )

  @overload(int, int, int, list)
  def glVertexAttribP2uiv(
      self,
      index: int,
      type: int,
      normalized: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribP2uiv(GLuint
    index, GLenum type, GLboolean normalized, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glVertexAttribP2uiv

    Parameters
    ----------

    index : int
      Passed on as it is.

    type : int
      Passed on as it is.

    normalized : int
      Passed on as it is.

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glVertexAttribP2uiv(GLuint index,
    #      GLenum type, GLboolean normalized, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glVertexAttribP2uivEjjhPKj',
        index, type, normalized, ctypes.addressof(value),
    )

  @overload(int, int, int, int)
  def glVertexAttribP2ui(
      self,
      index: int,
      type: int,
      normalized: int,
      value: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribP2ui(GLuint
    index, GLenum type, GLboolean normalized, GLuint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glVertexAttribP2ui

    Parameters
    ----------

    index : int
      Passed on as it is.

    type : int
      Passed on as it is.

    normalized : int
      Passed on as it is.

    value : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glVertexAttribP2ui(GLuint index,
    #      GLenum type, GLboolean normalized, GLuint value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glVertexAttribP2uiEjjhj',
        index, type, normalized, value,
    )

  @overload(int, int, int, list)
  def glVertexAttribP1uiv(
      self,
      index: int,
      type: int,
      normalized: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribP1uiv(GLuint
    index, GLenum type, GLboolean normalized, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glVertexAttribP1uiv

    Parameters
    ----------

    index : int
      Passed on as it is.

    type : int
      Passed on as it is.

    normalized : int
      Passed on as it is.

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glVertexAttribP1uiv(GLuint index,
    #      GLenum type, GLboolean normalized, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glVertexAttribP1uivEjjhPKj',
        index, type, normalized, ctypes.addressof(value),
    )

  @overload(int, int, int, int)
  def glVertexAttribP1ui(
      self,
      index: int,
      type: int,
      normalized: int,
      value: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribP1ui(GLuint
    index, GLenum type, GLboolean normalized, GLuint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glVertexAttribP1ui

    Parameters
    ----------

    index : int
      Passed on as it is.

    type : int
      Passed on as it is.

    normalized : int
      Passed on as it is.

    value : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glVertexAttribP1ui(GLuint index,
    #      GLenum type, GLboolean normalized, GLuint value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glVertexAttribP1uiEjjhj',
        index, type, normalized, value,
    )

  @overload(int, int)
  def glGetQueryObjectui64v(self, id: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetQueryObjectui64v(GLuint
    id, GLenum pname, GLuint64 *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glGetQueryObjectui64v(GLuint id,
    #      GLenum pname, GLuint64 *params)
    params = ctypes.c_ulonglong()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core21glGetQueryObjectui64vEjjPm',
        id, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetQueryObjecti64v(self, id: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetQueryObjecti64v(GLuint
    id, GLenum pname, GLint64 *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glGetQueryObjecti64v(GLuint id, GLenum
    #      pname, GLint64 *params)
    params = ctypes.c_longlong()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glGetQueryObjecti64vEjjPl',
        id, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glQueryCounter(self, id: int, target: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glQueryCounter(GLuint id,
    GLenum target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glQueryCounter

    Parameters
    ----------

    id : int
      Passed on as it is.

    target : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glQueryCounter(GLuint id, GLenum
    #      target)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core14glQueryCounterEjj',
        id, target,
    )

  @overload(int, int)
  def glGetSamplerParameterIuiv(self, sampler: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glGetSamplerParameterIuiv(GLuint sampler,
    GLenum pname, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glGetSamplerParameterIuiv(GLuint
    #      sampler, GLenum pname, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core25glGetSamplerParameterIuivEjj'
        'Pj',
        sampler, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetSamplerParameterfv(self, sampler: int, pname: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glGetSamplerParameterfv(GLuint sampler, GLenum
    pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glGetSamplerParameterfv(GLuint
    #      sampler, GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core23glGetSamplerParameterfvEjjPf',
        sampler, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetSamplerParameterIiv(self, sampler: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glGetSamplerParameterIiv(GLuint sampler,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glGetSamplerParameterIiv(GLuint
    #      sampler, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core24glGetSamplerParameterIivEjjP'
        'i',
        sampler, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetSamplerParameteriv(self, sampler: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glGetSamplerParameteriv(GLuint sampler, GLenum
    pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glGetSamplerParameteriv(GLuint
    #      sampler, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core23glGetSamplerParameterivEjjPi',
        sampler, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, list)
  def glSamplerParameterIuiv(
      self,
      sampler: int,
      pname: int,
      param: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glSamplerParameterIuiv(GLuint
    sampler, GLenum pname, const GLuint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glSamplerParameterIuiv(GLuint sampler,
    #      GLenum pname, const GLuint *param)
    param = (ctypes.c_uint * len(param))(*param)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core22glSamplerParameterIuivEjjPKj',
        sampler, pname, ctypes.addressof(param),
    )

  @overload(int, int, list)
  def glSamplerParameterIiv(
      self,
      sampler: int,
      pname: int,
      param: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glSamplerParameterIiv(GLuint
    sampler, GLenum pname, const GLint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glSamplerParameterIiv(GLuint sampler,
    #      GLenum pname, const GLint *param)
    param = (ctypes.c_int * len(param))(*param)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core21glSamplerParameterIivEjjPKi',
        sampler, pname, ctypes.addressof(param),
    )

  @overload(int, int, list)
  def glSamplerParameterfv(
      self,
      sampler: int,
      pname: int,
      param: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glSamplerParameterfv(GLuint
    sampler, GLenum pname, const GLfloat *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glSamplerParameterfv(GLuint sampler,
    #      GLenum pname, const GLfloat *param)
    param = (ctypes.c_float * len(param))(*param)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glSamplerParameterfvEjjPKf',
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glSamplerParameterf(GLuint
    sampler, GLenum pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glSamplerParameterf

    Parameters
    ----------

    sampler : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glSamplerParameterf(GLuint sampler,
    #      GLenum pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glSamplerParameterfEjjf',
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glSamplerParameteriv(GLuint
    sampler, GLenum pname, const GLint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glSamplerParameteriv(GLuint sampler,
    #      GLenum pname, const GLint *param)
    param = (ctypes.c_int * len(param))(*param)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glSamplerParameterivEjjPKi',
        sampler, pname, ctypes.addressof(param),
    )

  @overload(int, int, int)
  def glSamplerParameteri(
      self,
      sampler: int,
      pname: int,
      param: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glSamplerParameteri(GLuint
    sampler, GLenum pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glSamplerParameteri

    Parameters
    ----------

    sampler : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glSamplerParameteri(GLuint sampler,
    #      GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glSamplerParameteriEjji',
        sampler, pname, param,
    )

  @overload(int, int)
  def glBindSampler(self, unit: int, sampler: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glBindSampler(GLuint unit,
    GLuint sampler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glBindSampler

    Parameters
    ----------

    unit : int
      Passed on as it is.

    sampler : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glBindSampler(GLuint unit, GLuint
    #      sampler)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core13glBindSamplerEjj',
        unit, sampler,
    )

  @overload(int)
  def glIsSampler(self, sampler: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_3_Core::glIsSampler(GLuint
    sampler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glIsSampler

    Parameters
    ----------

    sampler : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_3_Core::glIsSampler(GLuint sampler)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core11glIsSamplerEj', sampler,
    )

  @overload(int, list)
  def glDeleteSamplers(self, count: int, samplers: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glDeleteSamplers(GLsizei
    count, const GLuint *samplers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glDeleteSamplers

    Parameters
    ----------

    count : int
      Passed on as it is.

    samplers : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glDeleteSamplers(GLsizei count, const
    #      GLuint *samplers)
    samplers = (ctypes.c_uint * len(samplers))(*samplers)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core16glDeleteSamplersEiPKj',
        count, ctypes.addressof(samplers),
    )

  @overload(int)
  def glGenSamplers(self, count: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGenSamplers(GLsizei count,
    GLuint *samplers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGenSamplers

    Parameters
    ----------

    count : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'samplers', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGenSamplers(GLsizei count, GLuint
    #      *samplers)
    samplers = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core13glGenSamplersEiPj',
        count, ctypes.addressof(samplers),
    )
    return samplers.value

  @overload(int, int)
  def glVertexAttribDivisor(self, index: int, divisor: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribDivisor(GLuint
    index, GLuint divisor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    divisor : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glVertexAttribDivisor(GLuint index,
    #      GLuint divisor)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core21glVertexAttribDivisorEjj',
        index, divisor,
    )

  @overload(int, int, int)
  def glGetQueryIndexediv(self, target: int, index: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetQueryIndexediv(GLenum
    target, GLuint index, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetQueryIndexediv

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGetQueryIndexediv(GLenum target,
    #      GLuint index, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glGetQueryIndexedivEjjjPi',
        target, index, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glEndQueryIndexed(self, target: int, index: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glEndQueryIndexed(GLenum
    target, GLuint index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glEndQueryIndexed

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glEndQueryIndexed(GLenum target,
    #      GLuint index)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core17glEndQueryIndexedEjj',
        target, index,
    )

  @overload(int, int, int)
  def glBeginQueryIndexed(self, target: int, index: int, id: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glBeginQueryIndexed(GLenum
    target, GLuint index, GLuint id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glBeginQueryIndexed

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.

    id : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glBeginQueryIndexed(GLenum target,
    #      GLuint index, GLuint id)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glBeginQueryIndexedEjjj',
        target, index, id,
    )

  @overload(int, int, int)
  def glDrawTransformFeedbackStream(
      self,
      mode: int,
      id: int,
      stream: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glDrawTransformFeedbackStream(GLenum mode,
    GLuint id, GLuint stream)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    id : int
      Passed on as it is.

    stream : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glDrawTransformFeedbackStream(GLenum
    #      mode, GLuint id, GLuint stream)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core29glDrawTransformFeedbackStrea'
        'mEjjj',
        mode, id, stream,
    )

  @overload(int, int)
  def glDrawTransformFeedback(self, mode: int, id: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glDrawTransformFeedback(GLenum mode, GLuint
    id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    id : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glDrawTransformFeedback(GLenum mode,
    #      GLuint id)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core23glDrawTransformFeedbackEjj',
        mode, id,
    )

  def glResumeTransformFeedback(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glResumeTransformFeedback()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html
    """
    #  void QOpenGLFunctions_4_3_Core::glResumeTransformFeedback()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core25glResumeTransformFeedbackEv',
    )

  def glPauseTransformFeedback(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glPauseTransformFeedback()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html
    """
    #  void QOpenGLFunctions_4_3_Core::glPauseTransformFeedback()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core24glPauseTransformFeedbackEv',
    )

  @overload(int)
  def glIsTransformFeedback(self, id: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_3_Core::glIsTransformFeedback(GLuint id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_3_Core::glIsTransformFeedback(GLuint id)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core21glIsTransformFeedbackEj', id,
    )

  @overload(int)
  def glGenTransformFeedbacks(self, n: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glGenTransformFeedbacks(GLsizei n, GLuint
    *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'ids', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGenTransformFeedbacks(GLsizei n,
    #      GLuint *ids)
    ids = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core23glGenTransformFeedbacksEiPj',
        n, ctypes.addressof(ids),
    )
    return ids.value

  @overload(int, list)
  def glDeleteTransformFeedbacks(self, n: int, ids: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glDeleteTransformFeedbacks(GLsizei n, const
    GLuint *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    ids : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glDeleteTransformFeedbacks(GLsizei n,
    #      const GLuint *ids)
    ids = (ctypes.c_uint * len(ids))(*ids)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core26glDeleteTransformFeedbacksEi'
        'PKj',
        n, ctypes.addressof(ids),
    )

  @overload(int, int)
  def glBindTransformFeedback(self, target: int, id: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glBindTransformFeedback(GLenum target, GLuint
    id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    id : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glBindTransformFeedback(GLenum target,
    #      GLuint id)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core23glBindTransformFeedbackEjj',
        target, id,
    )

  @overload(int, list)
  def glPatchParameterfv(self, pname: int, values: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glPatchParameterfv(GLenum
    pname, const GLfloat *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glPatchParameterfv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    values : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glPatchParameterfv(GLenum pname, const
    #      GLfloat *values)
    values = (ctypes.c_float * len(values))(*values)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glPatchParameterfvEjPKf',
        pname, ctypes.addressof(values),
    )

  @overload(int, int)
  def glPatchParameteri(self, pname: int, value: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glPatchParameteri(GLenum
    pname, GLint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glPatchParameteri

    Parameters
    ----------

    pname : int
      Passed on as it is.

    value : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glPatchParameteri(GLenum pname, GLint
    #      value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core17glPatchParameteriEji',
        pname, value,
    )

  @overload(int, int, int)
  def glGetProgramStageiv(
      self,
      program: int,
      shadertype: int,
      pname: int,
  ) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetProgramStageiv(GLuint
    program, GLenum shadertype, GLenum pname, GLint *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetProgramStageiv

    Parameters
    ----------

    program : int
      Passed on as it is.

    shadertype : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'values', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGetProgramStageiv(GLuint program,
    #      GLenum shadertype, GLenum pname, GLint *values)
    values = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glGetProgramStageivEjjjPi',
        program, shadertype, pname, ctypes.addressof(values),
    )
    return values.value

  @overload(int, int)
  def glGetUniformSubroutineuiv(self, shadertype: int, location: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glGetUniformSubroutineuiv(GLenum shadertype,
    GLint location, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    shadertype : int
      Passed on as it is.

    location : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGetUniformSubroutineuiv(GLenum
    #      shadertype, GLint location, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core25glGetUniformSubroutineuivEji'
        'Pj',
        shadertype, location, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, list)
  def glUniformSubroutinesuiv(
      self,
      shadertype: int,
      count: int,
      indices: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glUniformSubroutinesuiv(GLenum shadertype,
    GLsizei count, const GLuint *indices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    shadertype : int
      Passed on as it is.

    count : int
      Passed on as it is.

    indices : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glUniformSubroutinesuiv(GLenum
    #      shadertype, GLsizei count, const GLuint *indices)
    indices = (ctypes.c_uint * len(indices))(*indices)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core23glUniformSubroutinesuivEjiPK'
        'j',
        shadertype, count, ctypes.addressof(indices),
    )

  @overload(int, int, int, int)
  def glGetActiveSubroutineUniformiv(
      self,
      program: int,
      shadertype: int,
      index: int,
      pname: int,
  ) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glGetActiveSubroutineUniformiv(GLuint program,
    GLenum shadertype, GLuint index, GLenum pname, GLint *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    shadertype : int
      Passed on as it is.

    index : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'values', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGetActiveSubroutineUniformiv(GLuint
    #      program, GLenum shadertype, GLuint index, GLenum pname, GLint
    #      *values)
    values = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core30glGetActiveSubroutineUniform'
        'ivEjjjjPi',
        program, shadertype, index, pname, ctypes.addressof(values),
    )
    return values.value

  @overload(int, int)
  def glGetUniformdv(self, program: int, location: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetUniformdv(GLuint
    program, GLint location, GLdouble *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetUniformdv

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGetUniformdv(GLuint program, GLint
    #      location, GLdouble *params)
    params = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core14glGetUniformdvEjiPd',
        program, location, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int, list)
  def glUniformMatrix4x3dv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniformMatrix4x3dv(GLint
    location, GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glUniformMatrix4x3dv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glUniformMatrix4x3dvEiihPKd',
        location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glUniformMatrix4x2dv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniformMatrix4x2dv(GLint
    location, GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glUniformMatrix4x2dv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glUniformMatrix4x2dvEiihPKd',
        location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glUniformMatrix3x4dv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniformMatrix3x4dv(GLint
    location, GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glUniformMatrix3x4dv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glUniformMatrix3x4dvEiihPKd',
        location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glUniformMatrix3x2dv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniformMatrix3x2dv(GLint
    location, GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glUniformMatrix3x2dv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glUniformMatrix3x2dvEiihPKd',
        location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glUniformMatrix2x4dv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniformMatrix2x4dv(GLint
    location, GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glUniformMatrix2x4dv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glUniformMatrix2x4dvEiihPKd',
        location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glUniformMatrix2x3dv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniformMatrix2x3dv(GLint
    location, GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glUniformMatrix2x3dv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glUniformMatrix2x3dvEiihPKd',
        location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glUniformMatrix4dv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniformMatrix4dv(GLint
    location, GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniformMatrix4dv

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
    #  void QOpenGLFunctions_4_3_Core::glUniformMatrix4dv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glUniformMatrix4dvEiihPKd',
        location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glUniformMatrix3dv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniformMatrix3dv(GLint
    location, GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniformMatrix3dv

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
    #  void QOpenGLFunctions_4_3_Core::glUniformMatrix3dv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glUniformMatrix3dvEiihPKd',
        location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glUniformMatrix2dv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniformMatrix2dv(GLint
    location, GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniformMatrix2dv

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
    #  void QOpenGLFunctions_4_3_Core::glUniformMatrix2dv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glUniformMatrix2dvEiihPKd',
        location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform4dv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform4dv(GLint location,
    GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform4dv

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
    #  void QOpenGLFunctions_4_3_Core::glUniform4dv(GLint location, GLsizei
    #      count, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glUniform4dvEiiPKd',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform3dv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform3dv(GLint location,
    GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform3dv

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
    #  void QOpenGLFunctions_4_3_Core::glUniform3dv(GLint location, GLsizei
    #      count, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glUniform3dvEiiPKd',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform2dv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform2dv(GLint location,
    GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform2dv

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
    #  void QOpenGLFunctions_4_3_Core::glUniform2dv(GLint location, GLsizei
    #      count, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glUniform2dvEiiPKd',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform1dv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform1dv(GLint location,
    GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform1dv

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
    #  void QOpenGLFunctions_4_3_Core::glUniform1dv(GLint location, GLsizei
    #      count, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glUniform1dvEiiPKd',
        location, count, ctypes.addressof(value),
    )

  @overload(int, float, float, float, float)
  def glUniform4d(
      self,
      location: int,
      x: float,
      y: float,
      z: float,
      w: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform4d(GLint location,
    GLdouble x, GLdouble y, GLdouble z, GLdouble w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform4d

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
    #  void QOpenGLFunctions_4_3_Core::glUniform4d(GLint location, GLdouble
    #      x, GLdouble y, GLdouble z, GLdouble w)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core11glUniform4dEidddd',
        location, x, y, z, w,
    )

  @overload(int, float, float, float)
  def glUniform3d(self, location: int, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform3d(GLint location,
    GLdouble x, GLdouble y, GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform3d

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
    #  void QOpenGLFunctions_4_3_Core::glUniform3d(GLint location, GLdouble
    #      x, GLdouble y, GLdouble z)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core11glUniform3dEiddd',
        location, x, y, z,
    )

  @overload(int, float, float)
  def glUniform2d(self, location: int, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform2d(GLint location,
    GLdouble x, GLdouble y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform2d

    Parameters
    ----------

    location : int
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glUniform2d(GLint location, GLdouble
    #      x, GLdouble y)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core11glUniform2dEidd',
        location, x, y,
    )

  @overload(int, float)
  def glUniform1d(self, location: int, x: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUniform1d(GLint location,
    GLdouble x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUniform1d

    Parameters
    ----------

    location : int
      Passed on as it is.

    x : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glUniform1d(GLint location, GLdouble
    #      x)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core11glUniform1dEid', location, x,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glBlendFuncSeparatei(GLuint
    buf, GLenum srcRGB, GLenum dstRGB, GLenum srcAlpha, GLenum dstAlpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glBlendFuncSeparatei(GLuint buf,
    #      GLenum srcRGB, GLenum dstRGB, GLenum srcAlpha, GLenum dstAlpha)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glBlendFuncSeparateiEjjjjj',
        buf, srcRGB, dstRGB, srcAlpha, dstAlpha,
    )

  @overload(int, int, int)
  def glBlendFunci(self, buf: int, src: int, dst: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glBlendFunci(GLuint buf,
    GLenum src, GLenum dst)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glBlendFunci

    Parameters
    ----------

    buf : int
      Passed on as it is.

    src : int
      Passed on as it is.

    dst : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glBlendFunci(GLuint buf, GLenum src,
    #      GLenum dst)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core12glBlendFunciEjjj',
        buf, src, dst,
    )

  @overload(int, int, int)
  def glBlendEquationSeparatei(
      self,
      buf: int,
      modeRGB: int,
      modeAlpha: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glBlendEquationSeparatei(GLuint buf, GLenum
    modeRGB, GLenum modeAlpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    buf : int
      Passed on as it is.

    modeRGB : int
      Passed on as it is.

    modeAlpha : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glBlendEquationSeparatei(GLuint buf,
    #      GLenum modeRGB, GLenum modeAlpha)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core24glBlendEquationSeparateiEjjj',
        buf, modeRGB, modeAlpha,
    )

  @overload(int, int)
  def glBlendEquationi(self, buf: int, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glBlendEquationi(GLuint buf,
    GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glBlendEquationi

    Parameters
    ----------

    buf : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glBlendEquationi(GLuint buf, GLenum
    #      mode)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core16glBlendEquationiEjj',
        buf, mode,
    )

  @overload(float)
  def glMinSampleShading(self, value: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glMinSampleShading(GLfloat
    value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glMinSampleShading

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glMinSampleShading(GLfloat value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glMinSampleShadingEf', value,
    )

  @overload(int, int)
  def glGetDoublei_v(self, target: int, index: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetDoublei_v(GLenum target,
    GLuint index, GLdouble *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetDoublei_v

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'data', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGetDoublei_v(GLenum target, GLuint
    #      index, GLdouble *data)
    data = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core14glGetDoublei_vEjjPd',
        target, index, ctypes.addressof(data),
    )
    return data.value

  @overload(int, int)
  def glGetFloati_v(self, target: int, index: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetFloati_v(GLenum target,
    GLuint index, GLfloat *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glGetFloati_v

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'data', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGetFloati_v(GLenum target, GLuint
    #      index, GLfloat *data)
    data = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core13glGetFloati_vEjjPf',
        target, index, ctypes.addressof(data),
    )
    return data.value

  @overload(int, float, float)
  def glDepthRangeIndexed(self, index: int, n: float, f: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glDepthRangeIndexed(GLuint
    index, GLdouble n, GLdouble f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glDepthRangeIndexed

    Parameters
    ----------

    index : int
      Passed on as it is.

    n : float
      Passed on as it is.

    f : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glDepthRangeIndexed(GLuint index,
    #      GLdouble n, GLdouble f)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glDepthRangeIndexedEjdd',
        index, n, f,
    )

  @overload(int, int, list)
  def glDepthRangeArrayv(self, first: int, count: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glDepthRangeArrayv(GLuint
    first, GLsizei count, const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glDepthRangeArrayv

    Parameters
    ----------

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glDepthRangeArrayv(GLuint first,
    #      GLsizei count, const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glDepthRangeArrayvEjiPKd',
        first, count, ctypes.addressof(v),
    )

  @overload(int, list)
  def glScissorIndexedv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glScissorIndexedv(GLuint
    index, const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glScissorIndexedv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glScissorIndexedv(GLuint index, const
    #      GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core17glScissorIndexedvEjPKi',
        index, ctypes.addressof(v),
    )

  @overload(int, int, int, int, int)
  def glScissorIndexed(
      self,
      index: int,
      left: int,
      bottom: int,
      width: int,
      height: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glScissorIndexed(GLuint
    index, GLint left, GLint bottom, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glScissorIndexed

    Parameters
    ----------

    index : int
      Passed on as it is.

    left : int
      Passed on as it is.

    bottom : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glScissorIndexed(GLuint index, GLint
    #      left, GLint bottom, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core16glScissorIndexedEjiiii',
        index, left, bottom, width, height,
    )

  @overload(int, int, list)
  def glScissorArrayv(self, first: int, count: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glScissorArrayv(GLuint first,
    GLsizei count, const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glScissorArrayv

    Parameters
    ----------

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glScissorArrayv(GLuint first, GLsizei
    #      count, const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core15glScissorArrayvEjiPKi',
        first, count, ctypes.addressof(v),
    )

  @overload(int, list)
  def glViewportIndexedfv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glViewportIndexedfv(GLuint
    index, const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glViewportIndexedfv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glViewportIndexedfv(GLuint index,
    #      const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glViewportIndexedfvEjPKf',
        index, ctypes.addressof(v),
    )

  @overload(int, float, float, float, float)
  def glViewportIndexedf(
      self,
      index: int,
      x: float,
      y: float,
      w: float,
      h: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glViewportIndexedf(GLuint
    index, GLfloat x, GLfloat y, GLfloat w, GLfloat h)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glViewportIndexedf

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    w : float
      Passed on as it is.

    h : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glViewportIndexedf(GLuint index,
    #      GLfloat x, GLfloat y, GLfloat w, GLfloat h)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glViewportIndexedfEjffff',
        index, x, y, w, h,
    )

  @overload(int, int, list)
  def glViewportArrayv(self, first: int, count: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glViewportArrayv(GLuint
    first, GLsizei count, const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glViewportArrayv

    Parameters
    ----------

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glViewportArrayv(GLuint first, GLsizei
    #      count, const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core16glViewportArrayvEjiPKf',
        first, count, ctypes.addressof(v),
    )

  @overload(int, int)
  def glGetVertexAttribLdv(self, index: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetVertexAttribLdv(GLuint
    index, GLenum pname, GLdouble *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGetVertexAttribLdv(GLuint index,
    #      GLenum pname, GLdouble *params)
    params = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glGetVertexAttribLdvEjjPd',
        index, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, list)
  def glVertexAttribL4dv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribL4dv(GLuint
    index, const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glVertexAttribL4dv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glVertexAttribL4dv(GLuint index, const
    #      GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glVertexAttribL4dvEjPKd',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttribL3dv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribL3dv(GLuint
    index, const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glVertexAttribL3dv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glVertexAttribL3dv(GLuint index, const
    #      GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glVertexAttribL3dvEjPKd',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttribL2dv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribL2dv(GLuint
    index, const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glVertexAttribL2dv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glVertexAttribL2dv(GLuint index, const
    #      GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glVertexAttribL2dvEjPKd',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttribL1dv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribL1dv(GLuint
    index, const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glVertexAttribL1dv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glVertexAttribL1dv(GLuint index, const
    #      GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glVertexAttribL1dvEjPKd',
        index, ctypes.addressof(v),
    )

  @overload(int, float, float, float, float)
  def glVertexAttribL4d(
      self,
      index: int,
      x: float,
      y: float,
      z: float,
      w: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribL4d(GLuint
    index, GLdouble x, GLdouble y, GLdouble z, GLdouble w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glVertexAttribL4d

    Parameters
    ----------

    index : int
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
    #  void QOpenGLFunctions_4_3_Core::glVertexAttribL4d(GLuint index,
    #      GLdouble x, GLdouble y, GLdouble z, GLdouble w)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core17glVertexAttribL4dEjdddd',
        index, x, y, z, w,
    )

  @overload(int, float, float, float)
  def glVertexAttribL3d(
      self,
      index: int,
      x: float,
      y: float,
      z: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribL3d(GLuint
    index, GLdouble x, GLdouble y, GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glVertexAttribL3d

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glVertexAttribL3d(GLuint index,
    #      GLdouble x, GLdouble y, GLdouble z)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core17glVertexAttribL3dEjddd',
        index, x, y, z,
    )

  @overload(int, float, float)
  def glVertexAttribL2d(self, index: int, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribL2d(GLuint
    index, GLdouble x, GLdouble y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glVertexAttribL2d

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glVertexAttribL2d(GLuint index,
    #      GLdouble x, GLdouble y)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core17glVertexAttribL2dEjdd',
        index, x, y,
    )

  @overload(int, float)
  def glVertexAttribL1d(self, index: int, x: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribL1d(GLuint
    index, GLdouble x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glVertexAttribL1d

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glVertexAttribL1d(GLuint index,
    #      GLdouble x)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core17glVertexAttribL1dEjd',
        index, x,
    )

  @overload(int)
  def glValidateProgramPipeline(self, pipeline: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glValidateProgramPipeline(GLuint pipeline)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    pipeline : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glValidateProgramPipeline(GLuint
    #      pipeline)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core25glValidateProgramPipelineEj',
        pipeline,
    )

  @overload(int, int, int, int, list)
  def glProgramUniformMatrix4x3dv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glProgramUniformMatrix4x3dv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLdouble
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniformMatrix4x3dv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core27glProgramUniformMatrix4x3dvE'
        'jiihPKd',
        program, location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, int, list)
  def glProgramUniformMatrix3x4dv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glProgramUniformMatrix3x4dv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLdouble
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniformMatrix3x4dv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core27glProgramUniformMatrix3x4dvE'
        'jiihPKd',
        program, location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, int, list)
  def glProgramUniformMatrix4x2dv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glProgramUniformMatrix4x2dv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLdouble
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniformMatrix4x2dv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core27glProgramUniformMatrix4x2dvE'
        'jiihPKd',
        program, location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, int, list)
  def glProgramUniformMatrix2x4dv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glProgramUniformMatrix2x4dv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLdouble
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniformMatrix2x4dv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core27glProgramUniformMatrix2x4dvE'
        'jiihPKd',
        program, location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, int, list)
  def glProgramUniformMatrix3x2dv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glProgramUniformMatrix3x2dv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLdouble
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniformMatrix3x2dv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core27glProgramUniformMatrix3x2dvE'
        'jiihPKd',
        program, location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, int, list)
  def glProgramUniformMatrix2x3dv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glProgramUniformMatrix2x3dv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLdouble
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniformMatrix2x3dv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core27glProgramUniformMatrix2x3dvE'
        'jiihPKd',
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
    QOpenGLFunctions_4_3_Core::glProgramUniformMatrix4x3fv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLfloat
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniformMatrix4x3fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core27glProgramUniformMatrix4x3fvE'
        'jiihPKf',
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
    QOpenGLFunctions_4_3_Core::glProgramUniformMatrix3x4fv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLfloat
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniformMatrix3x4fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core27glProgramUniformMatrix3x4fvE'
        'jiihPKf',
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
    QOpenGLFunctions_4_3_Core::glProgramUniformMatrix4x2fv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLfloat
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniformMatrix4x2fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core27glProgramUniformMatrix4x2fvE'
        'jiihPKf',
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
    QOpenGLFunctions_4_3_Core::glProgramUniformMatrix2x4fv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLfloat
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniformMatrix2x4fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core27glProgramUniformMatrix2x4fvE'
        'jiihPKf',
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
    QOpenGLFunctions_4_3_Core::glProgramUniformMatrix3x2fv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLfloat
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniformMatrix3x2fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core27glProgramUniformMatrix3x2fvE'
        'jiihPKf',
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
    QOpenGLFunctions_4_3_Core::glProgramUniformMatrix2x3fv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLfloat
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniformMatrix2x3fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core27glProgramUniformMatrix2x3fvE'
        'jiihPKf',
        program, location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, int, list)
  def glProgramUniformMatrix4dv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glProgramUniformMatrix4dv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLdouble
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniformMatrix4dv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core25glProgramUniformMatrix4dvEji'
        'ihPKd',
        program, location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, int, list)
  def glProgramUniformMatrix3dv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glProgramUniformMatrix3dv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLdouble
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniformMatrix3dv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core25glProgramUniformMatrix3dvEji'
        'ihPKd',
        program, location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, int, int, list)
  def glProgramUniformMatrix2dv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glProgramUniformMatrix2dv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLdouble
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniformMatrix2dv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core25glProgramUniformMatrix2dvEji'
        'ihPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glProgramUniformMatrix4fv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLfloat
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniformMatrix4fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core25glProgramUniformMatrix4fvEji'
        'ihPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glProgramUniformMatrix3fv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLfloat
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniformMatrix3fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core25glProgramUniformMatrix3fvEji'
        'ihPKf',
        program, location, count, transpose, ctypes.addressof(value),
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
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glProgramUniformMatrix2fv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLfloat
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniformMatrix2fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core25glProgramUniformMatrix2fvEji'
        'ihPKf',
        program, location, count, transpose, ctypes.addressof(value),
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform4uiv(GLuint
    program, GLint location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform4uiv(GLuint program,
    #      GLint location, GLsizei count, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glProgramUniform4uivEjiiPKj',
        program, location, count, ctypes.addressof(value),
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform4ui(GLuint
    program, GLint location, GLuint v0, GLuint v1, GLuint v2, GLuint v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform4ui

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform4ui(GLuint program,
    #      GLint location, GLuint v0, GLuint v1, GLuint v2, GLuint v3)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glProgramUniform4uiEjijjjj',
        program, location, v0, v1, v2, v3,
    )

  @overload(int, int, int, list)
  def glProgramUniform4dv(
      self,
      program: int,
      location: int,
      count: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform4dv(GLuint
    program, GLint location, GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform4dv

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform4dv(GLuint program,
    #      GLint location, GLsizei count, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glProgramUniform4dvEjiiPKd',
        program, location, count, ctypes.addressof(value),
    )

  @overload(int, int, float, float, float, float)
  def glProgramUniform4d(
      self,
      program: int,
      location: int,
      v0: float,
      v1: float,
      v2: float,
      v3: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform4d(GLuint
    program, GLint location, GLdouble v0, GLdouble v1, GLdouble v2, GLdouble
    v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform4d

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform4d(GLuint program,
    #      GLint location, GLdouble v0, GLdouble v1, GLdouble v2, GLdouble
    #      v3)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glProgramUniform4dEjidddd',
        program, location, v0, v1, v2, v3,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform4fv(GLuint
    program, GLint location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform4fv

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform4fv(GLuint program,
    #      GLint location, GLsizei count, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glProgramUniform4fvEjiiPKf',
        program, location, count, ctypes.addressof(value),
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform4f(GLuint
    program, GLint location, GLfloat v0, GLfloat v1, GLfloat v2, GLfloat
    v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform4f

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform4f(GLuint program,
    #      GLint location, GLfloat v0, GLfloat v1, GLfloat v2, GLfloat v3)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glProgramUniform4fEjiffff',
        program, location, v0, v1, v2, v3,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform4iv(GLuint
    program, GLint location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform4iv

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform4iv(GLuint program,
    #      GLint location, GLsizei count, const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glProgramUniform4ivEjiiPKi',
        program, location, count, ctypes.addressof(value),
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform4i(GLuint
    program, GLint location, GLint v0, GLint v1, GLint v2, GLint v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform4i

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform4i(GLuint program,
    #      GLint location, GLint v0, GLint v1, GLint v2, GLint v3)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glProgramUniform4iEjiiiii',
        program, location, v0, v1, v2, v3,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform3uiv(GLuint
    program, GLint location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform3uiv(GLuint program,
    #      GLint location, GLsizei count, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glProgramUniform3uivEjiiPKj',
        program, location, count, ctypes.addressof(value),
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform3ui(GLuint
    program, GLint location, GLuint v0, GLuint v1, GLuint v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform3ui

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform3ui(GLuint program,
    #      GLint location, GLuint v0, GLuint v1, GLuint v2)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glProgramUniform3uiEjijjj',
        program, location, v0, v1, v2,
    )

  @overload(int, int, int, list)
  def glProgramUniform3dv(
      self,
      program: int,
      location: int,
      count: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform3dv(GLuint
    program, GLint location, GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform3dv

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform3dv(GLuint program,
    #      GLint location, GLsizei count, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glProgramUniform3dvEjiiPKd',
        program, location, count, ctypes.addressof(value),
    )

  @overload(int, int, float, float, float)
  def glProgramUniform3d(
      self,
      program: int,
      location: int,
      v0: float,
      v1: float,
      v2: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform3d(GLuint
    program, GLint location, GLdouble v0, GLdouble v1, GLdouble v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform3d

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform3d(GLuint program,
    #      GLint location, GLdouble v0, GLdouble v1, GLdouble v2)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glProgramUniform3dEjiddd',
        program, location, v0, v1, v2,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform3fv(GLuint
    program, GLint location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform3fv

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform3fv(GLuint program,
    #      GLint location, GLsizei count, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glProgramUniform3fvEjiiPKf',
        program, location, count, ctypes.addressof(value),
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform3f(GLuint
    program, GLint location, GLfloat v0, GLfloat v1, GLfloat v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform3f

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform3f(GLuint program,
    #      GLint location, GLfloat v0, GLfloat v1, GLfloat v2)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glProgramUniform3fEjifff',
        program, location, v0, v1, v2,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform3iv(GLuint
    program, GLint location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform3iv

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform3iv(GLuint program,
    #      GLint location, GLsizei count, const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glProgramUniform3ivEjiiPKi',
        program, location, count, ctypes.addressof(value),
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform3i(GLuint
    program, GLint location, GLint v0, GLint v1, GLint v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform3i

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform3i(GLuint program,
    #      GLint location, GLint v0, GLint v1, GLint v2)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glProgramUniform3iEjiiii',
        program, location, v0, v1, v2,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform2uiv(GLuint
    program, GLint location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform2uiv(GLuint program,
    #      GLint location, GLsizei count, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glProgramUniform2uivEjiiPKj',
        program, location, count, ctypes.addressof(value),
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform2ui(GLuint
    program, GLint location, GLuint v0, GLuint v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform2ui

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform2ui(GLuint program,
    #      GLint location, GLuint v0, GLuint v1)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glProgramUniform2uiEjijj',
        program, location, v0, v1,
    )

  @overload(int, int, int, list)
  def glProgramUniform2dv(
      self,
      program: int,
      location: int,
      count: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform2dv(GLuint
    program, GLint location, GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform2dv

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform2dv(GLuint program,
    #      GLint location, GLsizei count, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glProgramUniform2dvEjiiPKd',
        program, location, count, ctypes.addressof(value),
    )

  @overload(int, int, float, float)
  def glProgramUniform2d(
      self,
      program: int,
      location: int,
      v0: float,
      v1: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform2d(GLuint
    program, GLint location, GLdouble v0, GLdouble v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform2d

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform2d(GLuint program,
    #      GLint location, GLdouble v0, GLdouble v1)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glProgramUniform2dEjidd',
        program, location, v0, v1,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform2fv(GLuint
    program, GLint location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform2fv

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform2fv(GLuint program,
    #      GLint location, GLsizei count, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glProgramUniform2fvEjiiPKf',
        program, location, count, ctypes.addressof(value),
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform2f(GLuint
    program, GLint location, GLfloat v0, GLfloat v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform2f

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform2f(GLuint program,
    #      GLint location, GLfloat v0, GLfloat v1)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glProgramUniform2fEjiff',
        program, location, v0, v1,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform2iv(GLuint
    program, GLint location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform2iv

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform2iv(GLuint program,
    #      GLint location, GLsizei count, const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glProgramUniform2ivEjiiPKi',
        program, location, count, ctypes.addressof(value),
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform2i(GLuint
    program, GLint location, GLint v0, GLint v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform2i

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform2i(GLuint program,
    #      GLint location, GLint v0, GLint v1)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glProgramUniform2iEjiii',
        program, location, v0, v1,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform1uiv(GLuint
    program, GLint location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform1uiv(GLuint program,
    #      GLint location, GLsizei count, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glProgramUniform1uivEjiiPKj',
        program, location, count, ctypes.addressof(value),
    )

  @overload(int, int, int)
  def glProgramUniform1ui(
      self,
      program: int,
      location: int,
      v0: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform1ui(GLuint
    program, GLint location, GLuint v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform1ui

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform1ui(GLuint program,
    #      GLint location, GLuint v0)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glProgramUniform1uiEjij',
        program, location, v0,
    )

  @overload(int, int, int, list)
  def glProgramUniform1dv(
      self,
      program: int,
      location: int,
      count: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform1dv(GLuint
    program, GLint location, GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform1dv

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform1dv(GLuint program,
    #      GLint location, GLsizei count, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glProgramUniform1dvEjiiPKd',
        program, location, count, ctypes.addressof(value),
    )

  @overload(int, int, float)
  def glProgramUniform1d(
      self,
      program: int,
      location: int,
      v0: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform1d(GLuint
    program, GLint location, GLdouble v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform1d

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform1d(GLuint program,
    #      GLint location, GLdouble v0)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glProgramUniform1dEjid',
        program, location, v0,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform1fv(GLuint
    program, GLint location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform1fv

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform1fv(GLuint program,
    #      GLint location, GLsizei count, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glProgramUniform1fvEjiiPKf',
        program, location, count, ctypes.addressof(value),
    )

  @overload(int, int, float)
  def glProgramUniform1f(
      self,
      program: int,
      location: int,
      v0: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform1f(GLuint
    program, GLint location, GLfloat v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform1f

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform1f(GLuint program,
    #      GLint location, GLfloat v0)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glProgramUniform1fEjif',
        program, location, v0,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform1iv(GLuint
    program, GLint location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform1iv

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
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform1iv(GLuint program,
    #      GLint location, GLsizei count, const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glProgramUniform1ivEjiiPKi',
        program, location, count, ctypes.addressof(value),
    )

  @overload(int, int, int)
  def glProgramUniform1i(self, program: int, location: int, v0: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramUniform1i(GLuint
    program, GLint location, GLint v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramUniform1i

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glProgramUniform1i(GLuint program,
    #      GLint location, GLint v0)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glProgramUniform1iEjii',
        program, location, v0,
    )

  @overload(int, int)
  def glGetProgramPipelineiv(self, pipeline: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetProgramPipelineiv(GLuint
    pipeline, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glGetProgramPipelineiv(GLuint
    #      pipeline, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core22glGetProgramPipelineivEjjPi',
        pipeline, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glIsProgramPipeline(self, pipeline: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_3_Core::glIsProgramPipeline(GLuint pipeline)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glIsProgramPipeline

    Parameters
    ----------

    pipeline : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_3_Core::glIsProgramPipeline(GLuint
    #      pipeline)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glIsProgramPipelineEj',
        pipeline,
    )

  @overload(int)
  def glGenProgramPipelines(self, n: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGenProgramPipelines(GLsizei
    n, GLuint *pipelines)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'pipelines', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGenProgramPipelines(GLsizei n,
    #      GLuint *pipelines)
    pipelines = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core21glGenProgramPipelinesEiPj',
        n, ctypes.addressof(pipelines),
    )
    return pipelines.value

  @overload(int, list)
  def glDeleteProgramPipelines(self, n: int, pipelines: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glDeleteProgramPipelines(GLsizei n, const
    GLuint *pipelines)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    pipelines : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_3_Core::glDeleteProgramPipelines(GLsizei n,
    #      const GLuint *pipelines)
    pipelines = (ctypes.c_uint * len(pipelines))(*pipelines)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core24glDeleteProgramPipelinesEiPK'
        'j',
        n, ctypes.addressof(pipelines),
    )

  @overload(int)
  def glBindProgramPipeline(self, pipeline: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glBindProgramPipeline(GLuint
    pipeline)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    pipeline : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glBindProgramPipeline(GLuint pipeline)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core21glBindProgramPipelineEj',
        pipeline,
    )

  @overload(int, int)
  def glActiveShaderProgram(self, pipeline: int, program: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glActiveShaderProgram(GLuint
    pipeline, GLuint program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    pipeline : int
      Passed on as it is.

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glActiveShaderProgram(GLuint pipeline,
    #      GLuint program)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core21glActiveShaderProgramEjj',
        pipeline, program,
    )

  @overload(int, int, int)
  def glUseProgramStages(
      self,
      pipeline: int,
      stages: int,
      program: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glUseProgramStages(GLuint
    pipeline, GLbitfield stages, GLuint program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glUseProgramStages

    Parameters
    ----------

    pipeline : int
      Passed on as it is.

    stages : int
      Passed on as it is.

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glUseProgramStages(GLuint pipeline,
    #      GLbitfield stages, GLuint program)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glUseProgramStagesEjjj',
        pipeline, stages, program,
    )

  @overload(int, int, int)
  def glProgramParameteri(
      self,
      program: int,
      pname: int,
      value: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glProgramParameteri(GLuint
    program, GLenum pname, GLint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glProgramParameteri

    Parameters
    ----------

    program : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    value : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glProgramParameteri(GLuint program,
    #      GLenum pname, GLint value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core19glProgramParameteriEjji',
        program, pname, value,
    )

  @overload(float)
  def glClearDepthf(self, dd: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glClearDepthf(GLfloat dd)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glClearDepthf

    Parameters
    ----------

    dd : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glClearDepthf(GLfloat dd)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core13glClearDepthfEf', dd,
    )

  @overload(float, float)
  def glDepthRangef(self, n: float, f: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glDepthRangef(GLfloat n,
    GLfloat f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glDepthRangef

    Parameters
    ----------

    n : float
      Passed on as it is.

    f : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glDepthRangef(GLfloat n, GLfloat f)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core13glDepthRangefEff', n, f,
    )

  @overload(int, int)
  def glGetShaderPrecisionFormat(
      self,
      shadertype: int,
      precisiontype: int,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glGetShaderPrecisionFormat(GLenum shadertype,
    GLenum precisiontype, GLint *range, GLint *precision)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    shadertype : int
      Passed on as it is.

    precisiontype : int
      Passed on as it is.

    Returns
    -------

    Tuple[int, int]
      What Qt left in 'range' and 'precision', in that order.
    """
    #  void QOpenGLFunctions_4_3_Core::glGetShaderPrecisionFormat(GLenum
    #      shadertype, GLenum precisiontype, GLint *range, GLint *precision)
    range = ctypes.c_int()
    precision = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core26glGetShaderPrecisionFormatEj'
        'jPiS0_',
        shadertype, precisiontype, ctypes.addressof(range),
        ctypes.addressof(precision),
    )
    return range.value, precision.value

  def glReleaseShaderCompiler(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glReleaseShaderCompiler()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html
    """
    #  void QOpenGLFunctions_4_3_Core::glReleaseShaderCompiler()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core23glReleaseShaderCompilerEv',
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glTexStorage3D(GLenum target,
    GLsizei levels, GLenum internalformat, GLsizei width, GLsizei height,
    GLsizei depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glTexStorage3D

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
    #  void QOpenGLFunctions_4_3_Core::glTexStorage3D(GLenum target, GLsizei
    #      levels, GLenum internalformat, GLsizei width, GLsizei height,
    #      GLsizei depth)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core14glTexStorage3DEjijiii',
        target, levels, internalformat, width, height, depth,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glTexStorage2D(GLenum target,
    GLsizei levels, GLenum internalformat, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glTexStorage2D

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
    #  void QOpenGLFunctions_4_3_Core::glTexStorage2D(GLenum target, GLsizei
    #      levels, GLenum internalformat, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core14glTexStorage2DEjijii',
        target, levels, internalformat, width, height,
    )

  @overload(int, int, int, int)
  def glTexStorage1D(
      self,
      target: int,
      levels: int,
      internalformat: int,
      width: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glTexStorage1D(GLenum target,
    GLsizei levels, GLenum internalformat, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glTexStorage1D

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
    """
    #  void QOpenGLFunctions_4_3_Core::glTexStorage1D(GLenum target, GLsizei
    #      levels, GLenum internalformat, GLsizei width)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core14glTexStorage1DEjiji',
        target, levels, internalformat, width,
    )

  @overload(int)
  def glMemoryBarrier(self, barriers: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glMemoryBarrier(GLbitfield
    barriers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glMemoryBarrier

    Parameters
    ----------

    barriers : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glMemoryBarrier(GLbitfield barriers)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core15glMemoryBarrierEj', barriers,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glBindImageTexture(GLuint
    unit, GLuint texture, GLint level, GLboolean layered, GLint layer, GLenum
    access, GLenum format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glBindImageTexture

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
    #  void QOpenGLFunctions_4_3_Core::glBindImageTexture(GLuint unit, GLuint
    #      texture, GLint level, GLboolean layered, GLint layer, GLenum
    #      access, GLenum format)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glBindImageTextureEjjihijj',
        unit, texture, level, layered, layer, access, format,
    )

  @overload(int, int, int)
  def glGetActiveAtomicCounterBufferiv(
      self,
      program: int,
      bufferIndex: int,
      pname: int,
  ) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glGetActiveAtomicCounterBufferiv(GLuint
    program, GLuint bufferIndex, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    bufferIndex : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void
    #      QOpenGLFunctions_4_3_Core::glGetActiveAtomicCounterBufferiv(GLuint
    #      program, GLuint bufferIndex, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core32glGetActiveAtomicCounterBuff'
        'erivEjjjPi',
        program, bufferIndex, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int, int)
  def glGetInternalformativ(
      self,
      target: int,
      internalformat: int,
      pname: int,
      bufSize: int,
  ) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetInternalformativ(GLenum
    target, GLenum internalformat, GLenum pname, GLsizei bufSize, GLint
    *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glGetInternalformativ(GLenum target,
    #      GLenum internalformat, GLenum pname, GLsizei bufSize, GLint
    #      *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core21glGetInternalformativEjjjiPi',
        target, internalformat, pname, bufSize, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int, int)
  def glDrawTransformFeedbackStreamInstanced(
      self,
      mode: int,
      id: int,
      stream: int,
      instancecount: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glDrawTransformFeedbackStreamInstanced(GLenum
    mode, GLuint id, GLuint stream, GLsizei instancecount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    id : int
      Passed on as it is.

    stream : int
      Passed on as it is.

    instancecount : int
      Passed on as it is.
    """
    #  void
    #      QOpenGLFunctions_4_3_Core::glDrawTransformFeedbackStreamInstanced(
    #      GLenum mode, GLuint id, GLuint stream, GLsizei instancecount)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core38glDrawTransformFeedbackStrea'
        'mInstancedEjjji',
        mode, id, stream, instancecount,
    )

  @overload(int, int, int)
  def glDrawTransformFeedbackInstanced(
      self,
      mode: int,
      id: int,
      instancecount: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glDrawTransformFeedbackInstanced(GLenum mode,
    GLuint id, GLsizei instancecount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    id : int
      Passed on as it is.

    instancecount : int
      Passed on as it is.
    """
    #  void
    #      QOpenGLFunctions_4_3_Core::glDrawTransformFeedbackInstanced(GLenum
    #      mode, GLuint id, GLsizei instancecount)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core32glDrawTransformFeedbackInsta'
        'ncedEjji',
        mode, id, instancecount,
    )

  @overload(int, int, int, int, int)
  def glDrawArraysInstancedBaseInstance(
      self,
      mode: int,
      first: int,
      count: int,
      instancecount: int,
      baseinstance: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glDrawArraysInstancedBaseInstance(GLenum mode,
    GLint first, GLsizei count, GLsizei instancecount, GLuint baseinstance)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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

    baseinstance : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glDrawArraysInstancedBaseInstance(
    #      GLenum mode, GLint first, GLsizei count, GLsizei instancecount,
    #      GLuint baseinstance)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core33glDrawArraysInstancedBaseIns'
        'tanceEjiiij',
        mode, first, count, instancecount, baseinstance,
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
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glTexStorage3DMultisample(GLenum target,
    GLsizei samples, GLenum internalformat, GLsizei width, GLsizei height,
    GLsizei depth, GLboolean fixedsamplelocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glTexStorage3DMultisample(GLenum
    #      target, GLsizei samples, GLenum internalformat, GLsizei width,
    #      GLsizei height, GLsizei depth, GLboolean fixedsamplelocations)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core25glTexStorage3DMultisampleEji'
        'jiiih',
        target, samples, internalformat, width, height, depth,
        fixedsamplelocations,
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
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glTexStorage2DMultisample(GLenum target,
    GLsizei samples, GLenum internalformat, GLsizei width, GLsizei height,
    GLboolean fixedsamplelocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glTexStorage2DMultisample(GLenum
    #      target, GLsizei samples, GLenum internalformat, GLsizei width,
    #      GLsizei height, GLboolean fixedsamplelocations)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core25glTexStorage2DMultisampleEji'
        'jiih',
        target, samples, internalformat, width, height, fixedsamplelocations,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glTexBufferRange(GLenum
    target, GLenum internalformat, GLuint buffer, GLintptr offset, GLsizeiptr
    size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glTexBufferRange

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
    #  void QOpenGLFunctions_4_3_Core::glTexBufferRange(GLenum target, GLenum
    #      internalformat, GLuint buffer, GLintptr offset, GLsizeiptr size)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core16glTexBufferRangeEjjjll',
        target, internalformat, buffer, offset, size,
    )

  @overload(int, int, int)
  def glShaderStorageBlockBinding(
      self,
      program: int,
      storageBlockIndex: int,
      storageBlockBinding: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glShaderStorageBlockBinding(GLuint program,
    GLuint storageBlockIndex, GLuint storageBlockBinding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    storageBlockIndex : int
      Passed on as it is.

    storageBlockBinding : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glShaderStorageBlockBinding(GLuint
    #      program, GLuint storageBlockIndex, GLuint storageBlockBinding)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core27glShaderStorageBlockBindingE'
        'jjj',
        program, storageBlockIndex, storageBlockBinding,
    )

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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glGetProgramResourceiv(GLuint
    program, GLenum programInterface, GLuint index, GLsizei propCount, const
    GLenum *props, GLsizei bufSize, GLsizei *length, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glGetProgramResourceiv(GLuint program,
    #      GLenum programInterface, GLuint index, GLsizei propCount, const
    #      GLenum *props, GLsizei bufSize, GLsizei *length, GLint *params)
    props = (ctypes.c_uint * len(props))(*props)
    length = ctypes.c_int()
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core22glGetProgramResourceivEjjjiP'
        'KjiPiS2_',
        program, programInterface, index, propCount, ctypes.addressof(props),
        bufSize, ctypes.addressof(length), ctypes.addressof(params),
    )
    return length.value, params.value

  @overload(int, int, int)
  def glGetProgramInterfaceiv(
      self,
      program: int,
      programInterface: int,
      pname: int,
  ) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glGetProgramInterfaceiv(GLuint program, GLenum
    programInterface, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glGetProgramInterfaceiv(GLuint
    #      program, GLenum programInterface, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core23glGetProgramInterfaceivEjjjP'
        'i',
        program, programInterface, pname, ctypes.addressof(params),
    )
    return params.value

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
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glInvalidateSubFramebuffer(GLenum target,
    GLsizei numAttachments, const GLenum *attachments, GLint x, GLint y,
    GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glInvalidateSubFramebuffer(GLenum
    #      target, GLsizei numAttachments, const GLenum *attachments, GLint
    #      x, GLint y, GLsizei width, GLsizei height)
    attachments = (ctypes.c_uint * len(attachments))(*attachments)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core26glInvalidateSubFramebufferEj'
        'iPKjiiii',
        target, numAttachments, ctypes.addressof(attachments), x, y, width,
        height,
    )

  @overload(int, int, list)
  def glInvalidateFramebuffer(
      self,
      target: int,
      numAttachments: int,
      attachments: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glInvalidateFramebuffer(GLenum target, GLsizei
    numAttachments, const GLenum *attachments)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glInvalidateFramebuffer(GLenum target,
    #      GLsizei numAttachments, const GLenum *attachments)
    attachments = (ctypes.c_uint * len(attachments))(*attachments)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core23glInvalidateFramebufferEjiPK'
        'j',
        target, numAttachments, ctypes.addressof(attachments),
    )

  @overload(int)
  def glInvalidateBufferData(self, buffer: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glInvalidateBufferData(GLuint
    buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    buffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glInvalidateBufferData(GLuint buffer)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core22glInvalidateBufferDataEj',
        buffer,
    )

  @overload(int, int, int)
  def glInvalidateBufferSubData(
      self,
      buffer: int,
      offset: int,
      length: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glInvalidateBufferSubData(GLuint buffer,
    GLintptr offset, GLsizeiptr length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    buffer : int
      Passed on as it is.

    offset : int
      Passed on as it is.

    length : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glInvalidateBufferSubData(GLuint
    #      buffer, GLintptr offset, GLsizeiptr length)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core25glInvalidateBufferSubDataEjl'
        'l',
        buffer, offset, length,
    )

  @overload(int, int)
  def glInvalidateTexImage(self, texture: int, level: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glInvalidateTexImage(GLuint
    texture, GLint level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    level : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glInvalidateTexImage(GLuint texture,
    #      GLint level)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glInvalidateTexImageEji',
        texture, level,
    )

  @overload(int, int, int, int, int, int, int, int)
  def glInvalidateTexSubImage(
      self,
      texture: int,
      level: int,
      xoffset: int,
      yoffset: int,
      zoffset: int,
      width: int,
      height: int,
      depth: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glInvalidateTexSubImage(GLuint texture, GLint
    level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei width,
    GLsizei height, GLsizei depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    texture : int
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
    """
    #  void QOpenGLFunctions_4_3_Core::glInvalidateTexSubImage(GLuint
    #      texture, GLint level, GLint xoffset, GLint yoffset, GLint zoffset,
    #      GLsizei width, GLsizei height, GLsizei depth)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core23glInvalidateTexSubImageEjiii'
        'iiii',
        texture, level, xoffset, yoffset, zoffset, width, height, depth,
    )

  @overload(int, int, int, int)
  def glGetInternalformati64v(
      self,
      target: int,
      internalformat: int,
      pname: int,
      bufSize: int,
  ) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glGetInternalformati64v(GLenum target, GLenum
    internalformat, GLenum pname, GLsizei bufSize, GLint64 *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glGetInternalformati64v(GLenum target,
    #      GLenum internalformat, GLenum pname, GLsizei bufSize, GLint64
    #      *params)
    params = ctypes.c_longlong()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core23glGetInternalformati64vEjjji'
        'Pl',
        target, internalformat, pname, bufSize, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetFramebufferParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glGetFramebufferParameteriv(GLenum target,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glGetFramebufferParameteriv(GLenum
    #      target, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core27glGetFramebufferParameterivE'
        'jjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int)
  def glFramebufferParameteri(
      self,
      target: int,
      pname: int,
      param: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glFramebufferParameteri(GLenum target, GLenum
    pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glFramebufferParameteri(GLenum target,
    #      GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core23glFramebufferParameteriEjji',
        target, pname, param,
    )

  @overload(int, int)
  def glVertexBindingDivisor(self, bindingindex: int, divisor: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glVertexBindingDivisor(GLuint
    bindingindex, GLuint divisor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    bindingindex : int
      Passed on as it is.

    divisor : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glVertexBindingDivisor(GLuint
    #      bindingindex, GLuint divisor)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core22glVertexBindingDivisorEjj',
        bindingindex, divisor,
    )

  @overload(int, int)
  def glVertexAttribBinding(
      self,
      attribindex: int,
      bindingindex: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribBinding(GLuint
    attribindex, GLuint bindingindex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    attribindex : int
      Passed on as it is.

    bindingindex : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glVertexAttribBinding(GLuint
    #      attribindex, GLuint bindingindex)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core21glVertexAttribBindingEjj',
        attribindex, bindingindex,
    )

  @overload(int, int, int, int)
  def glVertexAttribLFormat(
      self,
      attribindex: int,
      size: int,
      type: int,
      relativeoffset: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribLFormat(GLuint
    attribindex, GLint size, GLenum type, GLuint relativeoffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glVertexAttribLFormat(GLuint
    #      attribindex, GLint size, GLenum type, GLuint relativeoffset)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core21glVertexAttribLFormatEjijj',
        attribindex, size, type, relativeoffset,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribIFormat(GLuint
    attribindex, GLint size, GLenum type, GLuint relativeoffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glVertexAttribIFormat(GLuint
    #      attribindex, GLint size, GLenum type, GLuint relativeoffset)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core21glVertexAttribIFormatEjijj',
        attribindex, size, type, relativeoffset,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribFormat(GLuint
    attribindex, GLint size, GLenum type, GLboolean normalized, GLuint
    relativeoffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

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
    #  void QOpenGLFunctions_4_3_Core::glVertexAttribFormat(GLuint
    #      attribindex, GLint size, GLenum type, GLboolean normalized, GLuint
    #      relativeoffset)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core20glVertexAttribFormatEjijhj',
        attribindex, size, type, normalized, relativeoffset,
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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glBindVertexBuffer(GLuint
    bindingindex, GLuint buffer, GLintptr offset, GLsizei stride)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glBindVertexBuffer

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
    #  void QOpenGLFunctions_4_3_Core::glBindVertexBuffer(GLuint
    #      bindingindex, GLuint buffer, GLintptr offset, GLsizei stride)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glBindVertexBufferEjjli',
        bindingindex, buffer, offset, stride,
    )

  @overload(int, int, int, int, int, int, int, int)
  def glTextureView(
      self,
      texture: int,
      target: int,
      origtexture: int,
      internalformat: int,
      minlevel: int,
      numlevels: int,
      minlayer: int,
      numlayers: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glTextureView(GLuint texture,
    GLenum target, GLuint origtexture, GLenum internalformat, GLuint
    minlevel, GLuint numlevels, GLuint minlayer, GLuint numlayers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glTextureView

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    origtexture : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    minlevel : int
      Passed on as it is.

    numlevels : int
      Passed on as it is.

    minlayer : int
      Passed on as it is.

    numlayers : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glTextureView(GLuint texture, GLenum
    #      target, GLuint origtexture, GLenum internalformat, GLuint
    #      minlevel, GLuint numlevels, GLuint minlayer, GLuint numlayers)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core13glTextureViewEjjjjjjjj',
        texture, target, origtexture, internalformat, minlevel, numlevels,
        minlayer, numlayers,
    )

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
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glCopyImageSubData(GLuint
    srcName, GLenum srcTarget, GLint srcLevel, GLint srcX, GLint srcY, GLint
    srcZ, GLuint dstName, GLenum dstTarget, GLint dstLevel, GLint dstX, GLint
    dstY, GLint dstZ, GLsizei srcWidth, GLsizei srcHeight, GLsizei
    srcDepth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glCopyImageSubData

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
    #  void QOpenGLFunctions_4_3_Core::glCopyImageSubData(GLuint srcName,
    #      GLenum srcTarget, GLint srcLevel, GLint srcX, GLint srcY, GLint
    #      srcZ, GLuint dstName, GLenum dstTarget, GLint dstLevel, GLint
    #      dstX, GLint dstY, GLint dstZ, GLsizei srcWidth, GLsizei srcHeight,
    #      GLsizei srcDepth)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core18glCopyImageSubDataEjjiiiijji'
        'iiiiii',
        srcName, srcTarget, srcLevel, srcX, srcY, srcZ, dstName, dstTarget,
        dstLevel, dstX, dstY, dstZ, srcWidth, srcHeight, srcDepth,
    )

  @overload(int)
  def glDispatchComputeIndirect(self, indirect: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_3_Core::glDispatchComputeIndirect(GLintptr indirect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html

    Parameters
    ----------

    indirect : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glDispatchComputeIndirect(GLintptr
    #      indirect)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core25glDispatchComputeIndirectEl',
        indirect,
    )

  @overload(int, int, int)
  def glDispatchCompute(
      self,
      num_groups_x: int,
      num_groups_y: int,
      num_groups_z: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_3_Core::glDispatchCompute(GLuint
    num_groups_x, GLuint num_groups_y, GLuint num_groups_z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_core.html#glDispatchCompute

    Parameters
    ----------

    num_groups_x : int
      Passed on as it is.

    num_groups_y : int
      Passed on as it is.

    num_groups_z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_3_Core::glDispatchCompute(GLuint num_groups_x,
    #      GLuint num_groups_y, GLuint num_groups_z)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_3_Core17glDispatchComputeEjjj',
        num_groups_x, num_groups_y, num_groups_z,
    )

  @staticmethod
  def glBindAttribLocation(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glBindAttribLocation(GLuint
    program, GLuint index, const GLchar *name)': takes the address of
    numbers, 'GLchar', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glBindAttribLocation' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glBindAttribLocation(GLuint program, "
        "GLuint index, const GLchar *name)': takes the address of numbers, "
        "'GLchar', whose size is not the same on every system.")

  @staticmethod
  def glBindFragDataLocation(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glBindFragDataLocation(GLuint
    program, GLuint color, const GLchar *name)': takes the address of
    numbers, 'GLchar', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glBindFragDataLocation' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glBindFragDataLocation(GLuint program, "
        "GLuint color, const GLchar *name)': takes the address of numbers, "
        "'GLchar', whose size is not the same on every system.")

  @staticmethod
  def glBindFragDataLocationIndexed(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_3_Core::glBindFragDataLocationIndexed(GLuint program,
    GLuint colorNumber, GLuint index, const GLchar *name)': takes the address
    of numbers, 'GLchar', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glBindFragDataLocationIndexed' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glBindFragDataLocationIndexed(GLuint "
        "program, GLuint colorNumber, GLuint index, const GLchar *name)': "
        "takes the address of numbers, 'GLchar', whose size is not the same "
        "on every system.")

  @staticmethod
  def glBufferData(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glBufferData(GLenum target,
    GLsizeiptr size, const GLvoid *data, GLenum usage)': names 'GLvoid',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glBufferData' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_4_3_Core::glBufferData(GLenum target, "
        "GLsizeiptr size, const GLvoid *data, GLenum usage)': names "
        "'GLvoid', which has no cute class yet.")

  @staticmethod
  def glBufferSubData(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glBufferSubData(GLenum target,
    GLintptr offset, GLsizeiptr size, const GLvoid *data)': names 'GLvoid',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glBufferSubData' has no cute function "
        "yet. Qt's 'void QOpenGLFunctions_4_3_Core::glBufferSubData(GLenum "
        "target, GLintptr offset, GLsizeiptr size, const GLvoid *data)': "
        "names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glClearBufferData(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glClearBufferData(GLenum target,
    GLenum internalformat, GLenum format, GLenum type, const void *data)':
    names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glClearBufferData' has no cute function "
        "yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glClearBufferData(GLenum target, GLenum "
        "internalformat, GLenum format, GLenum type, const void *data)': "
        "names 'void', which has no cute class yet.")

  @staticmethod
  def glClearBufferSubData(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glClearBufferSubData(GLenum target,
    GLenum internalformat, GLintptr offset, GLsizeiptr size, GLenum format,
    GLenum type, const void *data)': names 'void', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glClearBufferSubData' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glClearBufferSubData(GLenum target, "
        "GLenum internalformat, GLintptr offset, GLsizeiptr size, GLenum "
        "format, GLenum type, const void *data)': names 'void', which has "
        "no cute class yet.")

  @staticmethod
  def glClientWaitSync(*__, **_) -> Never:
    """
    Qt's 'GLenum QOpenGLFunctions_4_3_Core::glClientWaitSync(GLsync sync,
    GLbitfield flags, GLuint64 timeout)': names 'struct __GLsync', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glClientWaitSync' has no cute function "
        "yet. Qt's 'GLenum "
        "QOpenGLFunctions_4_3_Core::glClientWaitSync(GLsync sync, "
        "GLbitfield flags, GLuint64 timeout)': names 'struct __GLsync', "
        "which has no cute class yet.")

  @staticmethod
  def glCompressedTexImage1D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glCompressedTexImage1D(GLenum
    target, GLint level, GLenum internalformat, GLsizei width, GLint border,
    GLsizei imageSize, const GLvoid *data)': names 'GLvoid', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glCompressedTexImage1D' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glCompressedTexImage1D(GLenum target, "
        "GLint level, GLenum internalformat, GLsizei width, GLint border, "
        "GLsizei imageSize, const GLvoid *data)': names 'GLvoid', which has "
        "no cute class yet.")

  @staticmethod
  def glCompressedTexImage2D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glCompressedTexImage2D(GLenum
    target, GLint level, GLenum internalformat, GLsizei width, GLsizei
    height, GLint border, GLsizei imageSize, const GLvoid *data)': names
    'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glCompressedTexImage2D' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glCompressedTexImage2D(GLenum target, "
        "GLint level, GLenum internalformat, GLsizei width, GLsizei height, "
        "GLint border, GLsizei imageSize, const GLvoid *data)': names "
        "'GLvoid', which has no cute class yet.")

  @staticmethod
  def glCompressedTexImage3D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glCompressedTexImage3D(GLenum
    target, GLint level, GLenum internalformat, GLsizei width, GLsizei
    height, GLsizei depth, GLint border, GLsizei imageSize, const GLvoid
    *data)': names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glCompressedTexImage3D' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glCompressedTexImage3D(GLenum target, "
        "GLint level, GLenum internalformat, GLsizei width, GLsizei height, "
        "GLsizei depth, GLint border, GLsizei imageSize, const GLvoid "
        "*data)': names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glCompressedTexSubImage1D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glCompressedTexSubImage1D(GLenum
    target, GLint level, GLint xoffset, GLsizei width, GLenum format, GLsizei
    imageSize, const GLvoid *data)': names 'GLvoid', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glCompressedTexSubImage1D' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glCompressedTexSubImage1D(GLenum "
        "target, GLint level, GLint xoffset, GLsizei width, GLenum format, "
        "GLsizei imageSize, const GLvoid *data)': names 'GLvoid', which has "
        "no cute class yet.")

  @staticmethod
  def glCompressedTexSubImage2D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glCompressedTexSubImage2D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei
    height, GLenum format, GLsizei imageSize, const GLvoid *data)': names
    'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glCompressedTexSubImage2D' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glCompressedTexSubImage2D(GLenum "
        "target, GLint level, GLint xoffset, GLint yoffset, GLsizei width, "
        "GLsizei height, GLenum format, GLsizei imageSize, const GLvoid "
        "*data)': names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glCompressedTexSubImage3D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glCompressedTexSubImage3D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei
    width, GLsizei height, GLsizei depth, GLenum format, GLsizei imageSize,
    const GLvoid *data)': names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glCompressedTexSubImage3D' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glCompressedTexSubImage3D(GLenum "
        "target, GLint level, GLint xoffset, GLint yoffset, GLint zoffset, "
        "GLsizei width, GLsizei height, GLsizei depth, GLenum format, "
        "GLsizei imageSize, const GLvoid *data)': names 'GLvoid', which has "
        "no cute class yet.")

  @staticmethod
  def glCreateShaderProgramv(*__, **_) -> Never:
    """
    Qt's 'GLuint QOpenGLFunctions_4_3_Core::glCreateShaderProgramv(GLenum
    type, GLsizei count, const GLchar *const *strings)': names 'GLchar
    *const', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glCreateShaderProgramv' has no cute "
        "function yet. Qt's 'GLuint "
        "QOpenGLFunctions_4_3_Core::glCreateShaderProgramv(GLenum type, "
        "GLsizei count, const GLchar *const *strings)': names 'GLchar "
        "*const', which has no cute class yet.")

  @staticmethod
  def glDeleteSync(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glDeleteSync(GLsync sync)': names
    'struct __GLsync', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glDeleteSync' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_4_3_Core::glDeleteSync(GLsync sync)': "
        "names 'struct __GLsync', which has no cute class yet.")

  @staticmethod
  def glDrawArraysIndirect(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glDrawArraysIndirect(GLenum mode,
    const GLvoid *indirect)': names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glDrawArraysIndirect' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glDrawArraysIndirect(GLenum mode, const "
        "GLvoid *indirect)': names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glDrawElements(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glDrawElements(GLenum mode, GLsizei
    count, GLenum type, const GLvoid *indices)': names 'GLvoid', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glDrawElements' has no cute function "
        "yet. Qt's 'void QOpenGLFunctions_4_3_Core::glDrawElements(GLenum "
        "mode, GLsizei count, GLenum type, const GLvoid *indices)': names "
        "'GLvoid', which has no cute class yet.")

  @staticmethod
  def glDrawElementsBaseVertex(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glDrawElementsBaseVertex(GLenum
    mode, GLsizei count, GLenum type, const GLvoid *indices, GLint
    basevertex)': names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glDrawElementsBaseVertex' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glDrawElementsBaseVertex(GLenum mode, "
        "GLsizei count, GLenum type, const GLvoid *indices, GLint "
        "basevertex)': names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glDrawElementsIndirect(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glDrawElementsIndirect(GLenum mode,
    GLenum type, const GLvoid *indirect)': names 'GLvoid', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glDrawElementsIndirect' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glDrawElementsIndirect(GLenum mode, "
        "GLenum type, const GLvoid *indirect)': names 'GLvoid', which has "
        "no cute class yet.")

  @staticmethod
  def glDrawElementsInstanced(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glDrawElementsInstanced(GLenum
    mode, GLsizei count, GLenum type, const GLvoid *indices, GLsizei
    instancecount)': names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glDrawElementsInstanced' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glDrawElementsInstanced(GLenum mode, "
        "GLsizei count, GLenum type, const GLvoid *indices, GLsizei "
        "instancecount)': names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glDrawElementsInstancedBaseInstance(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_3_Core::glDrawElementsInstancedBaseInstance(GLenum
    mode, GLsizei count, GLenum type, const void *indices, GLsizei
    instancecount, GLuint baseinstance)': names 'void', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glDrawElementsInstancedBaseInstance' "
        "has no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glDrawElementsInstancedBaseInstance(GLen"
        "um mode, GLsizei count, GLenum type, const void *indices, GLsizei "
        "instancecount, GLuint baseinstance)': names 'void', which has no "
        "cute class yet.")

  @staticmethod
  def glDrawElementsInstancedBaseVertex(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_3_Core::glDrawElementsInstancedBaseVertex(GLenum mode,
    GLsizei count, GLenum type, const GLvoid *indices, GLsizei instancecount,
    GLint basevertex)': names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glDrawElementsInstancedBaseVertex' has "
        "no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glDrawElementsInstancedBaseVertex(GLenum"
        " mode, GLsizei count, GLenum type, const GLvoid *indices, GLsizei "
        "instancecount, GLint basevertex)': names 'GLvoid', which has no "
        "cute class yet.")

  @staticmethod
  def glDrawElementsInstancedBaseVertexBaseInstance(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_3_Core::glDrawElementsInstancedBaseVertexBaseInstance(
    GLenum mode, GLsizei count, GLenum type, const void *indices, GLsizei
    instancecount, GLint basevertex, GLuint baseinstance)': names 'void',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glDrawElementsInstancedBaseVertexBaseIns"
        "tance' has no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glDrawElementsInstancedBaseVertexBaseIns"
        "tance(GLenum mode, GLsizei count, GLenum type, const void "
        "*indices, GLsizei instancecount, GLint basevertex, GLuint "
        "baseinstance)': names 'void', which has no cute class yet.")

  @staticmethod
  def glDrawRangeElements(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glDrawRangeElements(GLenum mode,
    GLuint start, GLuint end, GLsizei count, GLenum type, const GLvoid
    *indices)': names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glDrawRangeElements' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glDrawRangeElements(GLenum mode, GLuint "
        "start, GLuint end, GLsizei count, GLenum type, const GLvoid "
        "*indices)': names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glDrawRangeElementsBaseVertex(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_3_Core::glDrawRangeElementsBaseVertex(GLenum mode,
    GLuint start, GLuint end, GLsizei count, GLenum type, const GLvoid
    *indices, GLint basevertex)': names 'GLvoid', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glDrawRangeElementsBaseVertex' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glDrawRangeElementsBaseVertex(GLenum "
        "mode, GLuint start, GLuint end, GLsizei count, GLenum type, const "
        "GLvoid *indices, GLint basevertex)': names 'GLvoid', which has no "
        "cute class yet.")

  @staticmethod
  def glFenceSync(*__, **_) -> Never:
    """
    Qt's 'GLsync QOpenGLFunctions_4_3_Core::glFenceSync(GLenum condition,
    GLbitfield flags)': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glFenceSync' has no cute function yet. "
        "Qt's 'GLsync QOpenGLFunctions_4_3_Core::glFenceSync(GLenum "
        "condition, GLbitfield flags)': gives a type Python has no way to "
        "take yet.")

  @staticmethod
  def glGetActiveAttrib(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glGetActiveAttrib(GLuint program,
    GLuint index, GLsizei bufSize, GLsizei *length, GLint *size, GLenum
    *type, GLchar *name)': takes the address of numbers Qt writes, 'GLchar',
    and Python cannot know how many Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetActiveAttrib' has no cute function "
        "yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glGetActiveAttrib(GLuint program, "
        "GLuint index, GLsizei bufSize, GLsizei *length, GLint *size, "
        "GLenum *type, GLchar *name)': takes the address of numbers Qt "
        "writes, 'GLchar', and Python cannot know how many Qt writes there.")

  @staticmethod
  def glGetActiveSubroutineName(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glGetActiveSubroutineName(GLuint
    program, GLenum shadertype, GLuint index, GLsizei bufsize, GLsizei
    *length, GLchar *name)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetActiveSubroutineName' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glGetActiveSubroutineName(GLuint "
        "program, GLenum shadertype, GLuint index, GLsizei bufsize, GLsizei "
        "*length, GLchar *name)': takes the address of numbers Qt writes, "
        "'GLchar', and Python cannot know how many Qt writes there.")

  @staticmethod
  def glGetActiveSubroutineUniformName(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_3_Core::glGetActiveSubroutineUniformName(GLuint
    program, GLenum shadertype, GLuint index, GLsizei bufsize, GLsizei
    *length, GLchar *name)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetActiveSubroutineUniformName' has "
        "no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glGetActiveSubroutineUniformName(GLuint "
        "program, GLenum shadertype, GLuint index, GLsizei bufsize, GLsizei "
        "*length, GLchar *name)': takes the address of numbers Qt writes, "
        "'GLchar', and Python cannot know how many Qt writes there.")

  @staticmethod
  def glGetActiveUniform(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glGetActiveUniform(GLuint program,
    GLuint index, GLsizei bufSize, GLsizei *length, GLint *size, GLenum
    *type, GLchar *name)': takes the address of numbers Qt writes, 'GLchar',
    and Python cannot know how many Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetActiveUniform' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glGetActiveUniform(GLuint program, "
        "GLuint index, GLsizei bufSize, GLsizei *length, GLint *size, "
        "GLenum *type, GLchar *name)': takes the address of numbers Qt "
        "writes, 'GLchar', and Python cannot know how many Qt writes there.")

  @staticmethod
  def glGetActiveUniformBlockName(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glGetActiveUniformBlockName(GLuint
    program, GLuint uniformBlockIndex, GLsizei bufSize, GLsizei *length,
    GLchar *uniformBlockName)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetActiveUniformBlockName' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glGetActiveUniformBlockName(GLuint "
        "program, GLuint uniformBlockIndex, GLsizei bufSize, GLsizei "
        "*length, GLchar *uniformBlockName)': takes the address of numbers "
        "Qt writes, 'GLchar', and Python cannot know how many Qt writes "
        "there.")

  @staticmethod
  def glGetActiveUniformName(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glGetActiveUniformName(GLuint
    program, GLuint uniformIndex, GLsizei bufSize, GLsizei *length, GLchar
    *uniformName)': takes the address of numbers Qt writes, 'GLchar', and
    Python cannot know how many Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetActiveUniformName' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glGetActiveUniformName(GLuint program, "
        "GLuint uniformIndex, GLsizei bufSize, GLsizei *length, GLchar "
        "*uniformName)': takes the address of numbers Qt writes, 'GLchar', "
        "and Python cannot know how many Qt writes there.")

  @staticmethod
  def glGetAttribLocation(*__, **_) -> Never:
    """
    Qt's 'GLint QOpenGLFunctions_4_3_Core::glGetAttribLocation(GLuint
    program, const GLchar *name)': takes the address of numbers, 'GLchar',
    whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetAttribLocation' has no cute "
        "function yet. Qt's 'GLint "
        "QOpenGLFunctions_4_3_Core::glGetAttribLocation(GLuint program, "
        "const GLchar *name)': takes the address of numbers, 'GLchar', "
        "whose size is not the same on every system.")

  @staticmethod
  def glGetBufferPointerv(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glGetBufferPointerv(GLenum target,
    GLenum pname, GLvoid **params)': takes a type Python has no way to hand
    over yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetBufferPointerv' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glGetBufferPointerv(GLenum target, "
        "GLenum pname, GLvoid **params)': takes a type Python has no way to "
        "hand over yet.")

  @staticmethod
  def glGetBufferSubData(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glGetBufferSubData(GLenum target,
    GLintptr offset, GLsizeiptr size, GLvoid *data)': names 'GLvoid', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetBufferSubData' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glGetBufferSubData(GLenum target, "
        "GLintptr offset, GLsizeiptr size, GLvoid *data)': names 'GLvoid', "
        "which has no cute class yet.")

  @staticmethod
  def glGetCompressedTexImage(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glGetCompressedTexImage(GLenum
    target, GLint level, GLvoid *img)': names 'GLvoid', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetCompressedTexImage' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glGetCompressedTexImage(GLenum target, "
        "GLint level, GLvoid *img)': names 'GLvoid', which has no cute "
        "class yet.")

  @staticmethod
  def glGetFragDataIndex(*__, **_) -> Never:
    """
    Qt's 'GLint QOpenGLFunctions_4_3_Core::glGetFragDataIndex(GLuint program,
    const GLchar *name)': takes the address of numbers, 'GLchar', whose size
    is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetFragDataIndex' has no cute "
        "function yet. Qt's 'GLint "
        "QOpenGLFunctions_4_3_Core::glGetFragDataIndex(GLuint program, "
        "const GLchar *name)': takes the address of numbers, 'GLchar', "
        "whose size is not the same on every system.")

  @staticmethod
  def glGetFragDataLocation(*__, **_) -> Never:
    """
    Qt's 'GLint QOpenGLFunctions_4_3_Core::glGetFragDataLocation(GLuint
    program, const GLchar *name)': takes the address of numbers, 'GLchar',
    whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetFragDataLocation' has no cute "
        "function yet. Qt's 'GLint "
        "QOpenGLFunctions_4_3_Core::glGetFragDataLocation(GLuint program, "
        "const GLchar *name)': takes the address of numbers, 'GLchar', "
        "whose size is not the same on every system.")

  @staticmethod
  def glGetProgramBinary(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glGetProgramBinary(GLuint program,
    GLsizei bufSize, GLsizei *length, GLenum *binaryFormat, GLvoid *binary)':
    names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetProgramBinary' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glGetProgramBinary(GLuint program, "
        "GLsizei bufSize, GLsizei *length, GLenum *binaryFormat, GLvoid "
        "*binary)': names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glGetProgramInfoLog(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glGetProgramInfoLog(GLuint program,
    GLsizei bufSize, GLsizei *length, GLchar *infoLog)': takes the address of
    numbers Qt writes, 'GLchar', and Python cannot know how many Qt writes
    there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetProgramInfoLog' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glGetProgramInfoLog(GLuint program, "
        "GLsizei bufSize, GLsizei *length, GLchar *infoLog)': takes the "
        "address of numbers Qt writes, 'GLchar', and Python cannot know how "
        "many Qt writes there.")

  @staticmethod
  def glGetProgramPipelineInfoLog(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glGetProgramPipelineInfoLog(GLuint
    pipeline, GLsizei bufSize, GLsizei *length, GLchar *infoLog)': takes the
    address of numbers Qt writes, 'GLchar', and Python cannot know how many
    Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetProgramPipelineInfoLog' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glGetProgramPipelineInfoLog(GLuint "
        "pipeline, GLsizei bufSize, GLsizei *length, GLchar *infoLog)': "
        "takes the address of numbers Qt writes, 'GLchar', and Python "
        "cannot know how many Qt writes there.")

  @staticmethod
  def glGetProgramResourceIndex(*__, **_) -> Never:
    """
    Qt's 'GLuint QOpenGLFunctions_4_3_Core::glGetProgramResourceIndex(GLuint
    program, GLenum programInterface, const GLchar *name)': takes the address
    of numbers, 'GLchar', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetProgramResourceIndex' has no cute "
        "function yet. Qt's 'GLuint "
        "QOpenGLFunctions_4_3_Core::glGetProgramResourceIndex(GLuint "
        "program, GLenum programInterface, const GLchar *name)': takes the "
        "address of numbers, 'GLchar', whose size is not the same on every "
        "system.")

  @staticmethod
  def glGetProgramResourceLocation(*__, **_) -> Never:
    """
    Qt's 'GLint
    QOpenGLFunctions_4_3_Core::glGetProgramResourceLocation(GLuint program,
    GLenum programInterface, const GLchar *name)': takes the address of
    numbers, 'GLchar', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetProgramResourceLocation' has no "
        "cute function yet. Qt's 'GLint "
        "QOpenGLFunctions_4_3_Core::glGetProgramResourceLocation(GLuint "
        "program, GLenum programInterface, const GLchar *name)': takes the "
        "address of numbers, 'GLchar', whose size is not the same on every "
        "system.")

  @staticmethod
  def glGetProgramResourceLocationIndex(*__, **_) -> Never:
    """
    Qt's 'GLint
    QOpenGLFunctions_4_3_Core::glGetProgramResourceLocationIndex(GLuint
    program, GLenum programInterface, const GLchar *name)': takes the address
    of numbers, 'GLchar', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetProgramResourceLocationIndex' has "
        "no cute function yet. Qt's 'GLint "
        "QOpenGLFunctions_4_3_Core::glGetProgramResourceLocationIndex(GLuint"
        " program, GLenum programInterface, const GLchar *name)': takes the "
        "address of numbers, 'GLchar', whose size is not the same on every "
        "system.")

  @staticmethod
  def glGetProgramResourceName(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glGetProgramResourceName(GLuint
    program, GLenum programInterface, GLuint index, GLsizei bufSize, GLsizei
    *length, GLchar *name)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetProgramResourceName' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glGetProgramResourceName(GLuint "
        "program, GLenum programInterface, GLuint index, GLsizei bufSize, "
        "GLsizei *length, GLchar *name)': takes the address of numbers Qt "
        "writes, 'GLchar', and Python cannot know how many Qt writes there.")

  @staticmethod
  def glGetShaderInfoLog(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glGetShaderInfoLog(GLuint shader,
    GLsizei bufSize, GLsizei *length, GLchar *infoLog)': takes the address of
    numbers Qt writes, 'GLchar', and Python cannot know how many Qt writes
    there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetShaderInfoLog' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glGetShaderInfoLog(GLuint shader, "
        "GLsizei bufSize, GLsizei *length, GLchar *infoLog)': takes the "
        "address of numbers Qt writes, 'GLchar', and Python cannot know how "
        "many Qt writes there.")

  @staticmethod
  def glGetShaderSource(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glGetShaderSource(GLuint shader,
    GLsizei bufSize, GLsizei *length, GLchar *source)': takes the address of
    numbers Qt writes, 'GLchar', and Python cannot know how many Qt writes
    there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetShaderSource' has no cute function "
        "yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glGetShaderSource(GLuint shader, "
        "GLsizei bufSize, GLsizei *length, GLchar *source)': takes the "
        "address of numbers Qt writes, 'GLchar', and Python cannot know how "
        "many Qt writes there.")

  @staticmethod
  def glGetString(*__, **_) -> Never:
    """
    Qt's 'const GLubyte *QOpenGLFunctions_4_3_Core::glGetString(GLenum
    name)': gives 'unsigned char', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetString' has no cute function yet. "
        "Qt's 'const GLubyte *QOpenGLFunctions_4_3_Core::glGetString(GLenum "
        "name)': gives 'unsigned char', which has no cute class yet.")

  @staticmethod
  def glGetStringi(*__, **_) -> Never:
    """
    Qt's 'const GLubyte *QOpenGLFunctions_4_3_Core::glGetStringi(GLenum name,
    GLuint index)': gives 'unsigned char', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetStringi' has no cute function yet. "
        "Qt's 'const GLubyte "
        "*QOpenGLFunctions_4_3_Core::glGetStringi(GLenum name, GLuint "
        "index)': gives 'unsigned char', which has no cute class yet.")

  @staticmethod
  def glGetSubroutineIndex(*__, **_) -> Never:
    """
    Qt's 'GLuint QOpenGLFunctions_4_3_Core::glGetSubroutineIndex(GLuint
    program, GLenum shadertype, const GLchar *name)': takes the address of
    numbers, 'GLchar', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetSubroutineIndex' has no cute "
        "function yet. Qt's 'GLuint "
        "QOpenGLFunctions_4_3_Core::glGetSubroutineIndex(GLuint program, "
        "GLenum shadertype, const GLchar *name)': takes the address of "
        "numbers, 'GLchar', whose size is not the same on every system.")

  @staticmethod
  def glGetSubroutineUniformLocation(*__, **_) -> Never:
    """
    Qt's 'GLint
    QOpenGLFunctions_4_3_Core::glGetSubroutineUniformLocation(GLuint program,
    GLenum shadertype, const GLchar *name)': takes the address of numbers,
    'GLchar', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetSubroutineUniformLocation' has no "
        "cute function yet. Qt's 'GLint "
        "QOpenGLFunctions_4_3_Core::glGetSubroutineUniformLocation(GLuint "
        "program, GLenum shadertype, const GLchar *name)': takes the "
        "address of numbers, 'GLchar', whose size is not the same on every "
        "system.")

  @staticmethod
  def glGetSynciv(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glGetSynciv(GLsync sync, GLenum
    pname, GLsizei bufSize, GLsizei *length, GLint *values)': names 'struct
    __GLsync', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetSynciv' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_4_3_Core::glGetSynciv(GLsync sync, "
        "GLenum pname, GLsizei bufSize, GLsizei *length, GLint *values)': "
        "names 'struct __GLsync', which has no cute class yet.")

  @staticmethod
  def glGetTexImage(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glGetTexImage(GLenum target, GLint
    level, GLenum format, GLenum type, GLvoid *pixels)': names 'GLvoid',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetTexImage' has no cute function "
        "yet. Qt's 'void QOpenGLFunctions_4_3_Core::glGetTexImage(GLenum "
        "target, GLint level, GLenum format, GLenum type, GLvoid *pixels)': "
        "names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glGetTransformFeedbackVarying(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_3_Core::glGetTransformFeedbackVarying(GLuint program,
    GLuint index, GLsizei bufSize, GLsizei *length, GLsizei *size, GLenum
    *type, GLchar *name)': takes the address of numbers Qt writes, 'GLchar',
    and Python cannot know how many Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetTransformFeedbackVarying' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glGetTransformFeedbackVarying(GLuint "
        "program, GLuint index, GLsizei bufSize, GLsizei *length, GLsizei "
        "*size, GLenum *type, GLchar *name)': takes the address of numbers "
        "Qt writes, 'GLchar', and Python cannot know how many Qt writes "
        "there.")

  @staticmethod
  def glGetUniformBlockIndex(*__, **_) -> Never:
    """
    Qt's 'GLuint QOpenGLFunctions_4_3_Core::glGetUniformBlockIndex(GLuint
    program, const GLchar *uniformBlockName)': takes the address of numbers,
    'GLchar', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetUniformBlockIndex' has no cute "
        "function yet. Qt's 'GLuint "
        "QOpenGLFunctions_4_3_Core::glGetUniformBlockIndex(GLuint program, "
        "const GLchar *uniformBlockName)': takes the address of numbers, "
        "'GLchar', whose size is not the same on every system.")

  @staticmethod
  def glGetUniformIndices(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glGetUniformIndices(GLuint program,
    GLsizei uniformCount, const GLchar *const *uniformNames, GLuint
    *uniformIndices)': names 'GLchar *const', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetUniformIndices' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glGetUniformIndices(GLuint program, "
        "GLsizei uniformCount, const GLchar *const *uniformNames, GLuint "
        "*uniformIndices)': names 'GLchar *const', which has no cute class "
        "yet.")

  @staticmethod
  def glGetUniformLocation(*__, **_) -> Never:
    """
    Qt's 'GLint QOpenGLFunctions_4_3_Core::glGetUniformLocation(GLuint
    program, const GLchar *name)': takes the address of numbers, 'GLchar',
    whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetUniformLocation' has no cute "
        "function yet. Qt's 'GLint "
        "QOpenGLFunctions_4_3_Core::glGetUniformLocation(GLuint program, "
        "const GLchar *name)': takes the address of numbers, 'GLchar', "
        "whose size is not the same on every system.")

  @staticmethod
  def glGetVertexAttribPointerv(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glGetVertexAttribPointerv(GLuint
    index, GLenum pname, GLvoid **pointer)': takes a type Python has no way
    to hand over yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glGetVertexAttribPointerv' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glGetVertexAttribPointerv(GLuint index, "
        "GLenum pname, GLvoid **pointer)': takes a type Python has no way "
        "to hand over yet.")

  @staticmethod
  def glIsSync(*__, **_) -> Never:
    """
    Qt's 'GLboolean QOpenGLFunctions_4_3_Core::glIsSync(GLsync sync)': names
    'struct __GLsync', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glIsSync' has no cute function yet. "
        "Qt's 'GLboolean QOpenGLFunctions_4_3_Core::glIsSync(GLsync sync)': "
        "names 'struct __GLsync', which has no cute class yet.")

  @staticmethod
  def glMapBuffer(*__, **_) -> Never:
    """
    Qt's 'GLvoid *QOpenGLFunctions_4_3_Core::glMapBuffer(GLenum target,
    GLenum access)': gives 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glMapBuffer' has no cute function yet. "
        "Qt's 'GLvoid *QOpenGLFunctions_4_3_Core::glMapBuffer(GLenum "
        "target, GLenum access)': gives 'GLvoid', which has no cute class "
        "yet.")

  @staticmethod
  def glMapBufferRange(*__, **_) -> Never:
    """
    Qt's 'GLvoid *QOpenGLFunctions_4_3_Core::glMapBufferRange(GLenum target,
    GLintptr offset, GLsizeiptr length, GLbitfield access)': gives 'GLvoid',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glMapBufferRange' has no cute function "
        "yet. Qt's 'GLvoid "
        "*QOpenGLFunctions_4_3_Core::glMapBufferRange(GLenum target, "
        "GLintptr offset, GLsizeiptr length, GLbitfield access)': gives "
        "'GLvoid', which has no cute class yet.")

  @staticmethod
  def glMultiDrawArraysIndirect(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glMultiDrawArraysIndirect(GLenum
    mode, const void *indirect, GLsizei drawcount, GLsizei stride)': names
    'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glMultiDrawArraysIndirect' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glMultiDrawArraysIndirect(GLenum mode, "
        "const void *indirect, GLsizei drawcount, GLsizei stride)': names "
        "'void', which has no cute class yet.")

  @staticmethod
  def glMultiDrawElements(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glMultiDrawElements(GLenum mode,
    const GLsizei *count, GLenum type, const GLvoid *const *indices, GLsizei
    drawcount)': names 'GLvoid *const', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glMultiDrawElements' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glMultiDrawElements(GLenum mode, const "
        "GLsizei *count, GLenum type, const GLvoid *const *indices, GLsizei "
        "drawcount)': names 'GLvoid *const', which has no cute class yet.")

  @staticmethod
  def glMultiDrawElementsBaseVertex(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_3_Core::glMultiDrawElementsBaseVertex(GLenum mode,
    const GLsizei *count, GLenum type, const GLvoid *const *indices, GLsizei
    drawcount, const GLint *basevertex)': names 'GLvoid *const', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glMultiDrawElementsBaseVertex' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glMultiDrawElementsBaseVertex(GLenum "
        "mode, const GLsizei *count, GLenum type, const GLvoid *const "
        "*indices, GLsizei drawcount, const GLint *basevertex)': names "
        "'GLvoid *const', which has no cute class yet.")

  @staticmethod
  def glMultiDrawElementsIndirect(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glMultiDrawElementsIndirect(GLenum
    mode, GLenum type, const void *indirect, GLsizei drawcount, GLsizei
    stride)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glMultiDrawElementsIndirect' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glMultiDrawElementsIndirect(GLenum "
        "mode, GLenum type, const void *indirect, GLsizei drawcount, "
        "GLsizei stride)': names 'void', which has no cute class yet.")

  @staticmethod
  def glProgramBinary(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glProgramBinary(GLuint program,
    GLenum binaryFormat, const GLvoid *binary, GLsizei length)': names
    'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glProgramBinary' has no cute function "
        "yet. Qt's 'void QOpenGLFunctions_4_3_Core::glProgramBinary(GLuint "
        "program, GLenum binaryFormat, const GLvoid *binary, GLsizei "
        "length)': names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glReadPixels(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glReadPixels(GLint x, GLint y,
    GLsizei width, GLsizei height, GLenum format, GLenum type, GLvoid
    *pixels)': names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glReadPixels' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_4_3_Core::glReadPixels(GLint x, GLint "
        "y, GLsizei width, GLsizei height, GLenum format, GLenum type, "
        "GLvoid *pixels)': names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glShaderBinary(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glShaderBinary(GLsizei count, const
    GLuint *shaders, GLenum binaryformat, const GLvoid *binary, GLsizei
    length)': names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glShaderBinary' has no cute function "
        "yet. Qt's 'void QOpenGLFunctions_4_3_Core::glShaderBinary(GLsizei "
        "count, const GLuint *shaders, GLenum binaryformat, const GLvoid "
        "*binary, GLsizei length)': names 'GLvoid', which has no cute class "
        "yet.")

  @staticmethod
  def glShaderSource(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glShaderSource(GLuint shader,
    GLsizei count, const GLchar *const *string, const GLint *length)': names
    'GLchar *const', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glShaderSource' has no cute function "
        "yet. Qt's 'void QOpenGLFunctions_4_3_Core::glShaderSource(GLuint "
        "shader, GLsizei count, const GLchar *const *string, const GLint "
        "*length)': names 'GLchar *const', which has no cute class yet.")

  @staticmethod
  def glTexImage1D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glTexImage1D(GLenum target, GLint
    level, GLint internalformat, GLsizei width, GLint border, GLenum format,
    GLenum type, const GLvoid *pixels)': names 'GLvoid', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glTexImage1D' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_4_3_Core::glTexImage1D(GLenum target, "
        "GLint level, GLint internalformat, GLsizei width, GLint border, "
        "GLenum format, GLenum type, const GLvoid *pixels)': names "
        "'GLvoid', which has no cute class yet.")

  @staticmethod
  def glTexImage2D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glTexImage2D(GLenum target, GLint
    level, GLint internalformat, GLsizei width, GLsizei height, GLint border,
    GLenum format, GLenum type, const GLvoid *pixels)': names 'GLvoid', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glTexImage2D' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_4_3_Core::glTexImage2D(GLenum target, "
        "GLint level, GLint internalformat, GLsizei width, GLsizei height, "
        "GLint border, GLenum format, GLenum type, const GLvoid *pixels)': "
        "names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glTexImage3D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glTexImage3D(GLenum target, GLint
    level, GLint internalformat, GLsizei width, GLsizei height, GLsizei
    depth, GLint border, GLenum format, GLenum type, const GLvoid *pixels)':
    names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glTexImage3D' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_4_3_Core::glTexImage3D(GLenum target, "
        "GLint level, GLint internalformat, GLsizei width, GLsizei height, "
        "GLsizei depth, GLint border, GLenum format, GLenum type, const "
        "GLvoid *pixels)': names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glTexSubImage1D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glTexSubImage1D(GLenum target,
    GLint level, GLint xoffset, GLsizei width, GLenum format, GLenum type,
    const GLvoid *pixels)': names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glTexSubImage1D' has no cute function "
        "yet. Qt's 'void QOpenGLFunctions_4_3_Core::glTexSubImage1D(GLenum "
        "target, GLint level, GLint xoffset, GLsizei width, GLenum format, "
        "GLenum type, const GLvoid *pixels)': names 'GLvoid', which has no "
        "cute class yet.")

  @staticmethod
  def glTexSubImage2D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glTexSubImage2D(GLenum target,
    GLint level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei height,
    GLenum format, GLenum type, const GLvoid *pixels)': names 'GLvoid', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glTexSubImage2D' has no cute function "
        "yet. Qt's 'void QOpenGLFunctions_4_3_Core::glTexSubImage2D(GLenum "
        "target, GLint level, GLint xoffset, GLint yoffset, GLsizei width, "
        "GLsizei height, GLenum format, GLenum type, const GLvoid "
        "*pixels)': names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glTexSubImage3D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glTexSubImage3D(GLenum target,
    GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei width,
    GLsizei height, GLsizei depth, GLenum format, GLenum type, const GLvoid
    *pixels)': names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glTexSubImage3D' has no cute function "
        "yet. Qt's 'void QOpenGLFunctions_4_3_Core::glTexSubImage3D(GLenum "
        "target, GLint level, GLint xoffset, GLint yoffset, GLint zoffset, "
        "GLsizei width, GLsizei height, GLsizei depth, GLenum format, "
        "GLenum type, const GLvoid *pixels)': names 'GLvoid', which has no "
        "cute class yet.")

  @staticmethod
  def glTransformFeedbackVaryings(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glTransformFeedbackVaryings(GLuint
    program, GLsizei count, const GLchar *const *varyings, GLenum
    bufferMode)': names 'GLchar *const', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glTransformFeedbackVaryings' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glTransformFeedbackVaryings(GLuint "
        "program, GLsizei count, const GLchar *const *varyings, GLenum "
        "bufferMode)': names 'GLchar *const', which has no cute class yet.")

  @staticmethod
  def glVertexAttribIPointer(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribIPointer(GLuint
    index, GLint size, GLenum type, GLsizei stride, const GLvoid *pointer)':
    names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glVertexAttribIPointer' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glVertexAttribIPointer(GLuint index, "
        "GLint size, GLenum type, GLsizei stride, const GLvoid *pointer)': "
        "names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glVertexAttribLPointer(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribLPointer(GLuint
    index, GLint size, GLenum type, GLsizei stride, const GLvoid *pointer)':
    names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glVertexAttribLPointer' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glVertexAttribLPointer(GLuint index, "
        "GLint size, GLenum type, GLsizei stride, const GLvoid *pointer)': "
        "names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glVertexAttribPointer(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glVertexAttribPointer(GLuint index,
    GLint size, GLenum type, GLboolean normalized, GLsizei stride, const
    GLvoid *pointer)': names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glVertexAttribPointer' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_3_Core::glVertexAttribPointer(GLuint index, "
        "GLint size, GLenum type, GLboolean normalized, GLsizei stride, "
        "const GLvoid *pointer)': names 'GLvoid', which has no cute class "
        "yet.")

  @staticmethod
  def glWaitSync(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_Core::glWaitSync(GLsync sync, GLbitfield
    flags, GLuint64 timeout)': names 'struct __GLsync', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_Core.glWaitSync' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_4_3_Core::glWaitSync(GLsync sync, "
        "GLbitfield flags, GLuint64 timeout)': names 'struct __GLsync', "
        "which has no cute class yet.")
