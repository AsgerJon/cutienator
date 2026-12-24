"""
QOpenGLFunctions_4_5_Core binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/qopenglfunctions_4_5_core.h, Qt 6.12.0. Changes made here are
#  lost, save 'glVertexAttribPointer', 'glVertexAttribIPointer' and
#  'glVertexAttribLPointer', written by hand on 2026-12-15, and
#  'glGetTexLevelParameteriv', 'glGetTexLevelParameterfv',
#  'glGetTexParameteriv', 'glGetTexParameterfv', 'glGetTexImage',
#  'glGetIntegerv', 'glGetFloatv', 'glGetDoublev', 'glGetBooleanv',
#  'glReadPixels', 'glTexImage2D', 'glTexImage1D', 'glTexParameteriv',
#  'glTexParameterfv', 'glGenTextures', 'glDeleteTextures',
#  'glTexSubImage2D', 'glTexSubImage1D', 'glDrawElements', 'glTexSubImage3D',
#  'glTexImage3D', 'glDrawRangeElements', 'glGetCompressedTexImage',
#  'glCompressedTexSubImage1D', 'glCompressedTexSubImage2D',
#  'glCompressedTexSubImage3D', 'glCompressedTexImage1D',
#  'glCompressedTexImage2D', 'glCompressedTexImage3D', 'glPointParameteriv',
#  'glPointParameterfv', 'glMultiDrawElements', 'glMultiDrawArrays',
#  'glGetBufferPointerv', 'glGetBufferParameteriv', 'glGetBufferSubData',
#  'glBufferSubData', 'glBufferData', 'glGenBuffers', 'glDeleteBuffers',
#  'glGetQueryObjectuiv', 'glGetQueryObjectiv', 'glGetQueryiv',
#  'glDeleteQueries', 'glGenQueries', 'glVertexAttrib4usv',
#  'glVertexAttrib4uiv', 'glVertexAttrib4ubv', 'glVertexAttrib4sv',
#  'glVertexAttrib4iv', 'glVertexAttrib4fv', 'glVertexAttrib4dv',
#  'glVertexAttrib4bv', 'glVertexAttrib4Nusv', 'glVertexAttrib4Nuiv',
#  'glVertexAttrib4Nubv', 'glVertexAttrib4Nsv', 'glVertexAttrib4Niv',
#  'glVertexAttrib4Nbv', 'glVertexAttrib3sv', 'glVertexAttrib3fv',
#  'glVertexAttrib3dv', 'glVertexAttrib2sv', 'glVertexAttrib2fv',
#  'glVertexAttrib2dv', 'glVertexAttrib1sv', 'glVertexAttrib1fv',
#  'glVertexAttrib1dv', 'glUniformMatrix4fv', 'glUniformMatrix3fv',
#  'glUniformMatrix2fv', 'glUniform4iv', 'glUniform3iv', 'glUniform2iv',
#  'glUniform1iv', 'glUniform4fv', 'glUniform3fv', 'glUniform2fv',
#  'glUniform1fv', 'glShaderSource', 'glGetVertexAttribPointerv',
#  'glGetVertexAttribiv', 'glGetVertexAttribfv', 'glGetVertexAttribdv',
#  'glGetUniformiv', 'glGetUniformfv', 'glGetUniformLocation',
#  'glGetShaderSource', 'glGetShaderInfoLog', 'glGetShaderiv',
#  'glGetProgramInfoLog', 'glGetProgramiv', 'glGetAttribLocation',
#  'glGetAttachedShaders', 'glGetActiveUniform', 'glGetActiveAttrib',
#  'glBindAttribLocation', 'glDrawBuffers', 'glUniformMatrix4x3fv',
#  'glUniformMatrix3x4fv', 'glUniformMatrix4x2fv', 'glUniformMatrix2x4fv',
#  'glUniformMatrix3x2fv', 'glUniformMatrix2x3fv', 'glGenVertexArrays',
#  'glDeleteVertexArrays', 'glGetFramebufferAttachmentParameteriv',
#  'glGenFramebuffers', 'glDeleteFramebuffers',
#  'glGetRenderbufferParameteriv', 'glGenRenderbuffers',
#  'glDeleteRenderbuffers', 'glClearBufferfv', 'glClearBufferuiv',
#  'glClearBufferiv', 'glGetTexParameterIuiv', 'glGetTexParameterIiv',
#  'glTexParameterIuiv', 'glTexParameterIiv', 'glUniform4uiv',
#  'glUniform3uiv', 'glUniform2uiv', 'glUniform1uiv',
#  'glGetFragDataLocation', 'glBindFragDataLocation', 'glGetUniformuiv',
#  'glVertexAttribI4usv', 'glVertexAttribI4ubv', 'glVertexAttribI4sv',
#  'glVertexAttribI4bv', 'glVertexAttribI4uiv', 'glVertexAttribI3uiv',
#  'glVertexAttribI2uiv', 'glVertexAttribI1uiv', 'glVertexAttribI4iv',
#  'glVertexAttribI3iv', 'glVertexAttribI2iv', 'glVertexAttribI1iv',
#  'glGetVertexAttribIuiv', 'glGetVertexAttribIiv',
#  'glGetTransformFeedbackVarying', 'glTransformFeedbackVaryings',
#  'glGetIntegeri_v', 'glGetBooleani_v', 'glGetActiveUniformBlockName',
#  'glGetActiveUniformBlockiv', 'glGetUniformBlockIndex',
#  'glGetActiveUniformName', 'glGetActiveUniformsiv', 'glGetUniformIndices',
#  'glDrawElementsInstanced', 'glGetMultisamplefv',
#  'glGetBufferParameteri64v', 'glGetInteger64i_v', 'glGetSynciv',
#  'glGetInteger64v', 'glMultiDrawElementsBaseVertex',
#  'glDrawElementsInstancedBaseVertex', 'glDrawRangeElementsBaseVertex',
#  'glDrawElementsBaseVertex', 'glVertexAttribP4uiv', 'glVertexAttribP3uiv',
#  'glVertexAttribP2uiv', 'glVertexAttribP1uiv', 'glGetQueryObjectui64v',
#  'glGetQueryObjecti64v', 'glGetSamplerParameterIuiv',
#  'glGetSamplerParameterfv', 'glGetSamplerParameterIiv',
#  'glGetSamplerParameteriv', 'glSamplerParameterIuiv',
#  'glSamplerParameterIiv', 'glSamplerParameterfv', 'glSamplerParameteriv',
#  'glDeleteSamplers', 'glGenSamplers', 'glGetFragDataIndex',
#  'glBindFragDataLocationIndexed', 'glGetQueryIndexediv',
#  'glGenTransformFeedbacks', 'glDeleteTransformFeedbacks',
#  'glPatchParameterfv', 'glGetProgramStageiv', 'glGetUniformSubroutineuiv',
#  'glUniformSubroutinesuiv', 'glGetActiveSubroutineName',
#  'glGetActiveSubroutineUniformName', 'glGetActiveSubroutineUniformiv',
#  'glGetSubroutineIndex', 'glGetSubroutineUniformLocation',
#  'glGetUniformdv', 'glUniformMatrix4x3dv', 'glUniformMatrix4x2dv',
#  'glUniformMatrix3x4dv', 'glUniformMatrix3x2dv', 'glUniformMatrix2x4dv',
#  'glUniformMatrix2x3dv', 'glUniformMatrix4dv', 'glUniformMatrix3dv',
#  'glUniformMatrix2dv', 'glUniform4dv', 'glUniform3dv', 'glUniform2dv',
#  'glUniform1dv', 'glDrawElementsIndirect', 'glDrawArraysIndirect',
#  'glGetDoublei_v', 'glGetFloati_v', 'glDepthRangeArrayv',
#  'glScissorIndexedv', 'glScissorArrayv', 'glViewportIndexedfv',
#  'glViewportArrayv', 'glGetVertexAttribLdv', 'glVertexAttribL4dv',
#  'glVertexAttribL3dv', 'glVertexAttribL2dv', 'glVertexAttribL1dv',
#  'glGetProgramPipelineInfoLog', 'glProgramUniformMatrix4x3dv',
#  'glProgramUniformMatrix3x4dv', 'glProgramUniformMatrix4x2dv',
#  'glProgramUniformMatrix2x4dv', 'glProgramUniformMatrix3x2dv',
#  'glProgramUniformMatrix2x3dv', 'glProgramUniformMatrix4x3fv',
#  'glProgramUniformMatrix3x4fv', 'glProgramUniformMatrix4x2fv',
#  'glProgramUniformMatrix2x4fv', 'glProgramUniformMatrix3x2fv',
#  'glProgramUniformMatrix2x3fv', 'glProgramUniformMatrix4dv',
#  'glProgramUniformMatrix3dv', 'glProgramUniformMatrix2dv',
#  'glProgramUniformMatrix4fv', 'glProgramUniformMatrix3fv',
#  'glProgramUniformMatrix2fv', 'glProgramUniform4uiv',
#  'glProgramUniform4dv', 'glProgramUniform4fv', 'glProgramUniform4iv',
#  'glProgramUniform3uiv', 'glProgramUniform3dv', 'glProgramUniform3fv',
#  'glProgramUniform3iv', 'glProgramUniform2uiv', 'glProgramUniform2dv',
#  'glProgramUniform2fv', 'glProgramUniform2iv', 'glProgramUniform1uiv',
#  'glProgramUniform1dv', 'glProgramUniform1fv', 'glProgramUniform1iv',
#  'glGetProgramPipelineiv', 'glGenProgramPipelines',
#  'glDeleteProgramPipelines', 'glCreateShaderProgramv', 'glProgramBinary',
#  'glGetProgramBinary', 'glGetShaderPrecisionFormat', 'glShaderBinary',
#  'glGetActiveAtomicCounterBufferiv', 'glGetInternalformativ',
#  'glDrawElementsInstancedBaseVertexBaseInstance',
#  'glDrawElementsInstancedBaseInstance', 'glGetObjectPtrLabel',
#  'glObjectPtrLabel', 'glGetObjectLabel', 'glObjectLabel',
#  'glPushDebugGroup', 'glGetDebugMessageLog', 'glDebugMessageInsert',
#  'glDebugMessageControl', 'glGetProgramResourceLocationIndex',
#  'glGetProgramResourceLocation', 'glGetProgramResourceiv',
#  'glGetProgramResourceName', 'glGetProgramResourceIndex',
#  'glGetProgramInterfaceiv', 'glMultiDrawElementsIndirect',
#  'glMultiDrawArraysIndirect', 'glInvalidateSubFramebuffer',
#  'glInvalidateFramebuffer', 'glGetInternalformati64v',
#  'glGetFramebufferParameteriv', 'glClearBufferSubData',
#  'glClearBufferData', 'glBindVertexBuffers', 'glBindImageTextures',
#  'glBindSamplers', 'glBindTextures', 'glBindBuffersRange',
#  'glBindBuffersBase', 'glClearTexSubImage', 'glClearTexImage',
#  'glBufferStorage', 'glReadnPixels', 'glGetnUniformuiv', 'glGetnUniformiv',
#  'glGetnUniformfv', 'glGetnUniformdv', 'glGetnTexImage',
#  'glGetnCompressedTexImage', 'glGetCompressedTextureSubImage',
#  'glGetTextureSubImage', 'glCreateQueries', 'glCreateProgramPipelines',
#  'glCreateSamplers', 'glGetVertexArrayIndexed64iv',
#  'glGetVertexArrayIndexediv', 'glGetVertexArrayiv',
#  'glVertexArrayVertexBuffers', 'glCreateVertexArrays',
#  'glGetTextureParameteriv', 'glGetTextureParameterIuiv',
#  'glGetTextureParameterIiv', 'glGetTextureParameterfv',
#  'glGetTextureLevelParameteriv', 'glGetTextureLevelParameterfv',
#  'glGetCompressedTextureImage', 'glGetTextureImage',
#  'glTextureParameteriv', 'glTextureParameterIuiv', 'glTextureParameterIiv',
#  'glTextureParameterfv', 'glCompressedTextureSubImage3D',
#  'glCompressedTextureSubImage2D', 'glCompressedTextureSubImage1D',
#  'glTextureSubImage3D', 'glTextureSubImage2D', 'glTextureSubImage1D',
#  'glCreateTextures', 'glGetNamedRenderbufferParameteriv',
#  'glCreateRenderbuffers', 'glGetNamedFramebufferAttachmentParameteriv',
#  'glGetNamedFramebufferParameteriv', 'glClearNamedFramebufferfv',
#  'glClearNamedFramebufferuiv', 'glClearNamedFramebufferiv',
#  'glInvalidateNamedFramebufferSubData', 'glInvalidateNamedFramebufferData',
#  'glNamedFramebufferDrawBuffers', 'glCreateFramebuffers',
#  'glGetNamedBufferSubData', 'glGetNamedBufferPointerv',
#  'glGetNamedBufferParameteri64v', 'glGetNamedBufferParameteriv',
#  'glClearNamedBufferSubData', 'glClearNamedBufferData',
#  'glNamedBufferSubData', 'glNamedBufferData', 'glNamedBufferStorage',
#  'glCreateBuffers', 'glGetTransformFeedbacki64_v',
#  'glGetTransformFeedbacki_v', 'glGetTransformFeedbackiv',
#  'glCreateTransformFeedbacks', written by hand on 2026-12-18, and
#  'glGetString', 'glGetStringi', written by hand on 2026-12-24, and
#  'glInvalidateTexSubImage', written by hand on 2026-12-24, and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..occult import Rituals
from . import QAbstractOpenGLFunctions

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpenGLFunctions_4_5_Core(QAbstractOpenGLFunctions):
  """
  The cute side of Qt's QOpenGLFunctions_4_5_Core: a plain Python object
  standing in front of one C++ QOpenGLFunctions_4_5_Core.

  It is built on the cute 'QAbstractOpenGLFunctions', as Qt's
  QOpenGLFunctions_4_5_Core is built on Qt's QAbstractOpenGLFunctions, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_4_5_Core that has a ritual and that
  Python can call so far, 649 names in all: 'initializeOpenGLFunctions',
  'glViewport', 'glDepthRange', 'glIsEnabled', 'glGetTexLevelParameteriv',
  'glGetTexLevelParameterfv', 'glGetTexParameteriv', 'glGetTexParameterfv',
  'glGetTexImage', 'glGetString', 'glGetIntegerv', 'glGetFloatv',
  'glGetError', 'glGetDoublev', 'glGetBooleanv', 'glReadPixels',
  'glReadBuffer', 'glPixelStorei', 'glPixelStoref', 'glDepthFunc',
  'glStencilOp', 'glStencilFunc', 'glLogicOp', 'glBlendFunc', 'glFlush',
  'glFinish', 'glEnable', 'glDisable', 'glDepthMask', 'glColorMask',
  'glStencilMask', 'glClearDepth', 'glClearStencil', 'glClearColor',
  'glClear', 'glDrawBuffer', 'glTexImage2D', 'glTexImage1D',
  'glTexParameteriv', 'glTexParameteri', 'glTexParameterfv',
  'glTexParameterf', 'glScissor', 'glPolygonMode', 'glPointSize',
  'glLineWidth', 'glHint', 'glFrontFace', 'glCullFace', 'glIsTexture',
  'glGenTextures', 'glDeleteTextures', 'glBindTexture', 'glTexSubImage2D',
  'glTexSubImage1D', 'glCopyTexSubImage2D', 'glCopyTexSubImage1D',
  'glCopyTexImage2D', 'glCopyTexImage1D', 'glPolygonOffset',
  'glDrawElements', 'glDrawArrays', 'glBlendColor', 'glBlendEquation',
  'glCopyTexSubImage3D', 'glTexSubImage3D', 'glTexImage3D',
  'glDrawRangeElements', 'glGetCompressedTexImage',
  'glCompressedTexSubImage1D', 'glCompressedTexSubImage2D',
  'glCompressedTexSubImage3D', 'glCompressedTexImage1D',
  'glCompressedTexImage2D', 'glCompressedTexImage3D', 'glSampleCoverage',
  'glActiveTexture', 'glPointParameteriv', 'glPointParameteri',
  'glPointParameterfv', 'glPointParameterf', 'glMultiDrawElements',
  'glMultiDrawArrays', 'glBlendFuncSeparate', 'glGetBufferPointerv',
  'glGetBufferParameteriv', 'glUnmapBuffer', 'glMapBuffer',
  'glGetBufferSubData', 'glBufferSubData', 'glBufferData', 'glIsBuffer',
  'glGenBuffers', 'glDeleteBuffers', 'glBindBuffer', 'glGetQueryObjectuiv',
  'glGetQueryObjectiv', 'glGetQueryiv', 'glEndQuery', 'glBeginQuery',
  'glIsQuery', 'glDeleteQueries', 'glGenQueries', 'glVertexAttribPointer',
  'glVertexAttrib4usv', 'glVertexAttrib4uiv', 'glVertexAttrib4ubv',
  'glVertexAttrib4sv', 'glVertexAttrib4s', 'glVertexAttrib4iv',
  'glVertexAttrib4fv', 'glVertexAttrib4f', 'glVertexAttrib4dv',
  'glVertexAttrib4d', 'glVertexAttrib4bv', 'glVertexAttrib4Nusv',
  'glVertexAttrib4Nuiv', 'glVertexAttrib4Nubv', 'glVertexAttrib4Nub',
  'glVertexAttrib4Nsv', 'glVertexAttrib4Niv', 'glVertexAttrib4Nbv',
  'glVertexAttrib3sv', 'glVertexAttrib3s', 'glVertexAttrib3fv',
  'glVertexAttrib3f', 'glVertexAttrib3dv', 'glVertexAttrib3d',
  'glVertexAttrib2sv', 'glVertexAttrib2s', 'glVertexAttrib2fv',
  'glVertexAttrib2f', 'glVertexAttrib2dv', 'glVertexAttrib2d',
  'glVertexAttrib1sv', 'glVertexAttrib1s', 'glVertexAttrib1fv',
  'glVertexAttrib1f', 'glVertexAttrib1dv', 'glVertexAttrib1d',
  'glValidateProgram', 'glUniformMatrix4fv', 'glUniformMatrix3fv',
  'glUniformMatrix2fv', 'glUniform4iv', 'glUniform3iv', 'glUniform2iv',
  'glUniform1iv', 'glUniform4fv', 'glUniform3fv', 'glUniform2fv',
  'glUniform1fv', 'glUniform4i', 'glUniform3i', 'glUniform2i', 'glUniform1i',
  'glUniform4f', 'glUniform3f', 'glUniform2f', 'glUniform1f', 'glUseProgram',
  'glShaderSource', 'glLinkProgram', 'glIsShader', 'glIsProgram',
  'glGetVertexAttribPointerv', 'glGetVertexAttribiv', 'glGetVertexAttribfv',
  'glGetVertexAttribdv', 'glGetUniformiv', 'glGetUniformfv',
  'glGetUniformLocation', 'glGetShaderSource', 'glGetShaderInfoLog',
  'glGetShaderiv', 'glGetProgramInfoLog', 'glGetProgramiv',
  'glGetAttribLocation', 'glGetAttachedShaders', 'glGetActiveUniform',
  'glGetActiveAttrib', 'glEnableVertexAttribArray',
  'glDisableVertexAttribArray', 'glDetachShader', 'glDeleteShader',
  'glDeleteProgram', 'glCreateShader', 'glCreateProgram', 'glCompileShader',
  'glBindAttribLocation', 'glAttachShader', 'glStencilMaskSeparate',
  'glStencilFuncSeparate', 'glStencilOpSeparate', 'glDrawBuffers',
  'glBlendEquationSeparate', 'glUniformMatrix4x3fv', 'glUniformMatrix3x4fv',
  'glUniformMatrix4x2fv', 'glUniformMatrix2x4fv', 'glUniformMatrix3x2fv',
  'glUniformMatrix2x3fv', 'glIsVertexArray', 'glGenVertexArrays',
  'glDeleteVertexArrays', 'glBindVertexArray', 'glFlushMappedBufferRange',
  'glMapBufferRange', 'glFramebufferTextureLayer',
  'glRenderbufferStorageMultisample', 'glBlitFramebuffer',
  'glGenerateMipmap', 'glGetFramebufferAttachmentParameteriv',
  'glFramebufferRenderbuffer', 'glFramebufferTexture3D',
  'glFramebufferTexture2D', 'glFramebufferTexture1D',
  'glCheckFramebufferStatus', 'glGenFramebuffers', 'glDeleteFramebuffers',
  'glBindFramebuffer', 'glIsFramebuffer', 'glGetRenderbufferParameteriv',
  'glRenderbufferStorage', 'glGenRenderbuffers', 'glDeleteRenderbuffers',
  'glBindRenderbuffer', 'glIsRenderbuffer', 'glGetStringi',
  'glClearBufferfi', 'glClearBufferfv', 'glClearBufferuiv',
  'glClearBufferiv', 'glGetTexParameterIuiv', 'glGetTexParameterIiv',
  'glTexParameterIuiv', 'glTexParameterIiv', 'glUniform4uiv',
  'glUniform3uiv', 'glUniform2uiv', 'glUniform1uiv', 'glUniform4ui',
  'glUniform3ui', 'glUniform2ui', 'glUniform1ui', 'glGetFragDataLocation',
  'glBindFragDataLocation', 'glGetUniformuiv', 'glVertexAttribI4usv',
  'glVertexAttribI4ubv', 'glVertexAttribI4sv', 'glVertexAttribI4bv',
  'glVertexAttribI4uiv', 'glVertexAttribI3uiv', 'glVertexAttribI2uiv',
  'glVertexAttribI1uiv', 'glVertexAttribI4iv', 'glVertexAttribI3iv',
  'glVertexAttribI2iv', 'glVertexAttribI1iv', 'glVertexAttribI4ui',
  'glVertexAttribI3ui', 'glVertexAttribI2ui', 'glVertexAttribI1ui',
  'glVertexAttribI4i', 'glVertexAttribI3i', 'glVertexAttribI2i',
  'glVertexAttribI1i', 'glGetVertexAttribIuiv', 'glGetVertexAttribIiv',
  'glVertexAttribIPointer', 'glEndConditionalRender',
  'glBeginConditionalRender', 'glClampColor',
  'glGetTransformFeedbackVarying', 'glTransformFeedbackVaryings',
  'glBindBufferBase', 'glBindBufferRange', 'glEndTransformFeedback',
  'glBeginTransformFeedback', 'glIsEnabledi', 'glDisablei', 'glEnablei',
  'glGetIntegeri_v', 'glGetBooleani_v', 'glColorMaski',
  'glUniformBlockBinding', 'glGetActiveUniformBlockName',
  'glGetActiveUniformBlockiv', 'glGetUniformBlockIndex',
  'glGetActiveUniformName', 'glGetActiveUniformsiv', 'glGetUniformIndices',
  'glCopyBufferSubData', 'glPrimitiveRestartIndex', 'glTexBuffer',
  'glDrawElementsInstanced', 'glDrawArraysInstanced', 'glSampleMaski',
  'glGetMultisamplefv', 'glTexImage3DMultisample', 'glTexImage2DMultisample',
  'glFramebufferTexture', 'glGetBufferParameteri64v', 'glGetInteger64i_v',
  'glGetSynciv', 'glGetInteger64v', 'glWaitSync', 'glClientWaitSync',
  'glDeleteSync', 'glIsSync', 'glFenceSync', 'glProvokingVertex',
  'glMultiDrawElementsBaseVertex', 'glDrawElementsInstancedBaseVertex',
  'glDrawRangeElementsBaseVertex', 'glDrawElementsBaseVertex',
  'glVertexAttribP4uiv', 'glVertexAttribP4ui', 'glVertexAttribP3uiv',
  'glVertexAttribP3ui', 'glVertexAttribP2uiv', 'glVertexAttribP2ui',
  'glVertexAttribP1uiv', 'glVertexAttribP1ui', 'glVertexAttribDivisor',
  'glGetQueryObjectui64v', 'glGetQueryObjecti64v', 'glQueryCounter',
  'glGetSamplerParameterIuiv', 'glGetSamplerParameterfv',
  'glGetSamplerParameterIiv', 'glGetSamplerParameteriv',
  'glSamplerParameterIuiv', 'glSamplerParameterIiv', 'glSamplerParameterfv',
  'glSamplerParameterf', 'glSamplerParameteriv', 'glSamplerParameteri',
  'glBindSampler', 'glIsSampler', 'glDeleteSamplers', 'glGenSamplers',
  'glGetFragDataIndex', 'glBindFragDataLocationIndexed',
  'glGetQueryIndexediv', 'glEndQueryIndexed', 'glBeginQueryIndexed',
  'glDrawTransformFeedbackStream', 'glDrawTransformFeedback',
  'glResumeTransformFeedback', 'glPauseTransformFeedback',
  'glIsTransformFeedback', 'glGenTransformFeedbacks',
  'glDeleteTransformFeedbacks', 'glBindTransformFeedback',
  'glPatchParameterfv', 'glPatchParameteri', 'glGetProgramStageiv',
  'glGetUniformSubroutineuiv', 'glUniformSubroutinesuiv',
  'glGetActiveSubroutineName', 'glGetActiveSubroutineUniformName',
  'glGetActiveSubroutineUniformiv', 'glGetSubroutineIndex',
  'glGetSubroutineUniformLocation', 'glGetUniformdv', 'glUniformMatrix4x3dv',
  'glUniformMatrix4x2dv', 'glUniformMatrix3x4dv', 'glUniformMatrix3x2dv',
  'glUniformMatrix2x4dv', 'glUniformMatrix2x3dv', 'glUniformMatrix4dv',
  'glUniformMatrix3dv', 'glUniformMatrix2dv', 'glUniform4dv', 'glUniform3dv',
  'glUniform2dv', 'glUniform1dv', 'glUniform4d', 'glUniform3d',
  'glUniform2d', 'glUniform1d', 'glDrawElementsIndirect',
  'glDrawArraysIndirect', 'glBlendFuncSeparatei', 'glBlendFunci',
  'glBlendEquationSeparatei', 'glBlendEquationi', 'glMinSampleShading',
  'glGetDoublei_v', 'glGetFloati_v', 'glDepthRangeIndexed',
  'glDepthRangeArrayv', 'glScissorIndexedv', 'glScissorIndexed',
  'glScissorArrayv', 'glViewportIndexedfv', 'glViewportIndexedf',
  'glViewportArrayv', 'glGetVertexAttribLdv', 'glVertexAttribLPointer',
  'glVertexAttribL4dv', 'glVertexAttribL3dv', 'glVertexAttribL2dv',
  'glVertexAttribL1dv', 'glVertexAttribL4d', 'glVertexAttribL3d',
  'glVertexAttribL2d', 'glVertexAttribL1d', 'glGetProgramPipelineInfoLog',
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
  'glCreateShaderProgramv', 'glActiveShaderProgram', 'glUseProgramStages',
  'glProgramParameteri', 'glProgramBinary', 'glGetProgramBinary',
  'glClearDepthf', 'glDepthRangef', 'glGetShaderPrecisionFormat',
  'glShaderBinary', 'glReleaseShaderCompiler',
  'glDrawTransformFeedbackStreamInstanced',
  'glDrawTransformFeedbackInstanced', 'glTexStorage3D', 'glTexStorage2D',
  'glTexStorage1D', 'glMemoryBarrier', 'glBindImageTexture',
  'glGetActiveAtomicCounterBufferiv', 'glGetInternalformativ',
  'glDrawElementsInstancedBaseVertexBaseInstance',
  'glDrawElementsInstancedBaseInstance', 'glDrawArraysInstancedBaseInstance',
  'glGetObjectPtrLabel', 'glObjectPtrLabel', 'glGetObjectLabel',
  'glObjectLabel', 'glPopDebugGroup', 'glPushDebugGroup',
  'glGetDebugMessageLog', 'glDebugMessageCallback', 'glDebugMessageInsert',
  'glDebugMessageControl', 'glVertexBindingDivisor', 'glVertexAttribBinding',
  'glVertexAttribLFormat', 'glVertexAttribIFormat', 'glVertexAttribFormat',
  'glBindVertexBuffer', 'glTextureView', 'glTexStorage3DMultisample',
  'glTexStorage2DMultisample', 'glTexBufferRange',
  'glShaderStorageBlockBinding', 'glGetProgramResourceLocationIndex',
  'glGetProgramResourceLocation', 'glGetProgramResourceiv',
  'glGetProgramResourceName', 'glGetProgramResourceIndex',
  'glGetProgramInterfaceiv', 'glMultiDrawElementsIndirect',
  'glMultiDrawArraysIndirect', 'glInvalidateSubFramebuffer',
  'glInvalidateFramebuffer', 'glInvalidateBufferData',
  'glInvalidateBufferSubData', 'glInvalidateTexImage',
  'glInvalidateTexSubImage', 'glGetInternalformati64v',
  'glGetFramebufferParameteriv', 'glFramebufferParameteri',
  'glCopyImageSubData', 'glDispatchComputeIndirect', 'glDispatchCompute',
  'glClearBufferSubData', 'glClearBufferData', 'glBindVertexBuffers',
  'glBindImageTextures', 'glBindSamplers', 'glBindTextures',
  'glBindBuffersRange', 'glBindBuffersBase', 'glClearTexSubImage',
  'glClearTexImage', 'glBufferStorage', 'glTextureBarrier', 'glReadnPixels',
  'glGetnUniformuiv', 'glGetnUniformiv', 'glGetnUniformfv',
  'glGetnUniformdv', 'glGetnTexImage', 'glGetnCompressedTexImage',
  'glGetGraphicsResetStatus', 'glGetCompressedTextureSubImage',
  'glGetTextureSubImage', 'glMemoryBarrierByRegion', 'glCreateQueries',
  'glCreateProgramPipelines', 'glCreateSamplers',
  'glGetVertexArrayIndexed64iv', 'glGetVertexArrayIndexediv',
  'glGetVertexArrayiv', 'glVertexArrayBindingDivisor',
  'glVertexArrayAttribLFormat', 'glVertexArrayAttribIFormat',
  'glVertexArrayAttribFormat', 'glVertexArrayAttribBinding',
  'glVertexArrayVertexBuffers', 'glVertexArrayVertexBuffer',
  'glVertexArrayElementBuffer', 'glEnableVertexArrayAttrib',
  'glDisableVertexArrayAttrib', 'glCreateVertexArrays',
  'glGetTextureParameteriv', 'glGetTextureParameterIuiv',
  'glGetTextureParameterIiv', 'glGetTextureParameterfv',
  'glGetTextureLevelParameteriv', 'glGetTextureLevelParameterfv',
  'glGetCompressedTextureImage', 'glGetTextureImage', 'glBindTextureUnit',
  'glGenerateTextureMipmap', 'glTextureParameteriv',
  'glTextureParameterIuiv', 'glTextureParameterIiv', 'glTextureParameteri',
  'glTextureParameterfv', 'glTextureParameterf', 'glCopyTextureSubImage3D',
  'glCopyTextureSubImage2D', 'glCopyTextureSubImage1D',
  'glCompressedTextureSubImage3D', 'glCompressedTextureSubImage2D',
  'glCompressedTextureSubImage1D', 'glTextureSubImage3D',
  'glTextureSubImage2D', 'glTextureSubImage1D',
  'glTextureStorage3DMultisample', 'glTextureStorage2DMultisample',
  'glTextureStorage3D', 'glTextureStorage2D', 'glTextureStorage1D',
  'glTextureBufferRange', 'glTextureBuffer', 'glCreateTextures',
  'glGetNamedRenderbufferParameteriv',
  'glNamedRenderbufferStorageMultisample', 'glNamedRenderbufferStorage',
  'glCreateRenderbuffers', 'glGetNamedFramebufferAttachmentParameteriv',
  'glGetNamedFramebufferParameteriv', 'glCheckNamedFramebufferStatus',
  'glBlitNamedFramebuffer', 'glClearNamedFramebufferfi',
  'glClearNamedFramebufferfv', 'glClearNamedFramebufferuiv',
  'glClearNamedFramebufferiv', 'glInvalidateNamedFramebufferSubData',
  'glInvalidateNamedFramebufferData', 'glNamedFramebufferReadBuffer',
  'glNamedFramebufferDrawBuffers', 'glNamedFramebufferDrawBuffer',
  'glNamedFramebufferTextureLayer', 'glNamedFramebufferTexture',
  'glNamedFramebufferParameteri', 'glNamedFramebufferRenderbuffer',
  'glCreateFramebuffers', 'glGetNamedBufferSubData',
  'glGetNamedBufferPointerv', 'glGetNamedBufferParameteri64v',
  'glGetNamedBufferParameteriv', 'glFlushMappedNamedBufferRange',
  'glUnmapNamedBuffer', 'glMapNamedBufferRange', 'glMapNamedBuffer',
  'glClearNamedBufferSubData', 'glClearNamedBufferData',
  'glCopyNamedBufferSubData', 'glNamedBufferSubData', 'glNamedBufferData',
  'glNamedBufferStorage', 'glCreateBuffers', 'glGetTransformFeedbacki64_v',
  'glGetTransformFeedbacki_v', 'glGetTransformFeedbackiv',
  'glTransformFeedbackBufferRange', 'glTransformFeedbackBufferBase',
  'glCreateTransformFeedbacks', 'glClipControl'. It can be made from Python,
  in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLFunctions_4_5_Core::~QOpenGLFunctions_4_5_Core()': the
    destructor: Python never removes a C++ QOpenGLFunctions_4_5_Core.

  What has no ritual
  ------------------

  2 of the 653 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QOpenGLFunctions_4_5_Core is created at the first use, not by
    'QOpenGLFunctions_4_5_Core(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOpenGLFunctions_4_5_Core.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_4_5_Core'

  #  A C++ QOpenGLFunctions_4_5_Core Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QOpenGLFunctions_4_5_Core'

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLFunctions_4_5_Core::QOpenGLFunctions_4_5_Core()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html
    """
    #  QOpenGLFunctions_4_5_Core::QOpenGLFunctions_4_5_Core()
    self._noteCreation(QOpenGLFunctions_4_5_Core, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN25QOpenGLFunctions_4_5_CoreC1Ev',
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
    Calls Qt's 'bool QOpenGLFunctions_4_5_Core::initializeOpenGLFunctions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html
    """
    #  bool QOpenGLFunctions_4_5_Core::initializeOpenGLFunctions()
    ritual = (
        'ritual_ZN25QOpenGLFunctions_4_5_Core25initializeOpenGLFunctionsEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QOpenGLFunctions_4_5_Core25initializeOpenGLFuncti'
          'onsEv')
    return self.uglySide.call(ritual)

  @overload(int, int, int, int)
  def glViewport(self, x: int, y: int, width: int, height: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glViewport(GLint x, GLint y,
    GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glViewport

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
    #  void QOpenGLFunctions_4_5_Core::glViewport(GLint x, GLint y, GLsizei
    #      width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core10glViewportEiiii',
        x, y, width, height,
    )

  @overload(float, float)
  def glDepthRange(self, nearVal: float, farVal: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDepthRange(GLdouble
    nearVal, GLdouble farVal)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glDepthRange

    Parameters
    ----------

    nearVal : float
      Passed on as it is.

    farVal : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glDepthRange(GLdouble nearVal,
    #      GLdouble farVal)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glDepthRangeEdd',
        nearVal, farVal,
    )

  @overload(int)
  def glIsEnabled(self, cap: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_5_Core::glIsEnabled(GLenum
    cap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glIsEnabled

    Parameters
    ----------

    cap : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Core::glIsEnabled(GLenum cap)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glIsEnabledEj', cap,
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetTexLevelParameteriv(GLenum target, GLint
    level, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetTexLevelParameteriv(GLenum
    #      target, GLint level, GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('texlevel', pname), 4,
        'glGetTexLevelParameteriv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core24glGetTexLevelParameterivEjij'
        'Pi',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetTexLevelParameterfv(GLenum target, GLint
    level, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetTexLevelParameterfv(GLenum
    #      target, GLint level, GLenum pname, GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, True)
    self._memoryHolds(
        params, self._glCount('texlevel', pname), 4,
        'glGetTexLevelParameterfv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core24glGetTexLevelParameterfvEjij'
        'Pf',
        target, level, pname, params[0],
    )

  @overload(int, int, object)
  def glGetTexParameteriv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetTexParameteriv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetTexParameteriv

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
    #  void QOpenGLFunctions_4_5_Core::glGetTexParameteriv(GLenum target,
    #      GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('texparameter', pname), 4,
        'glGetTexParameteriv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glGetTexParameterivEjjPi',
        target, pname, params[0],
    )

  @overload(int, int, object)
  def glGetTexParameterfv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetTexParameterfv(GLenum
    target, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetTexParameterfv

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
    #  void QOpenGLFunctions_4_5_Core::glGetTexParameterfv(GLenum target,
    #      GLenum pname, GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, True)
    self._memoryHolds(
        params, self._glCount('texparameter', pname), 4,
        'glGetTexParameterfv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glGetTexParameterfvEjjPf',
        target, pname, params[0],
    )

  @overload(int, int, int, int, object)
  def glGetTexImage(
      self,
      target: int,
      level: int,
      format: int,
      type: int,
      pixels: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetTexImage(GLenum target,
    GLint level, GLenum format, GLenum type, void *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetTexImage

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    pixels : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least the
      picture of the level of the texture, as large as GL says it is, in
      'format' and 'type', its rows as GL's pack state lays them out: GL
      writes up to so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. An int is taken as an address
      and passed on as it is, as in C++. None is refused where GL writes
      anything. Where a pixel pack buffer is bound, GL takes an offset into
      it instead: an int, or None for 0, and memory is refused.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLFunctions_4_5_Core::glGetTexImage(GLenum target, GLint
    #      level, GLenum format, GLenum type, void *pixels)
    pixels = self._memoryOf(pixels, None, True)
    self._glTexImageFits(
        pixels, 'glGetTexImage', target, level, format, type)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glGetTexImageEjijjPv',
        target, level, format, type, pixels[0],
    )

  @overload(int)
  def glGetString(self, name: int) -> Optional[str]:
    """
    Calls Qt's 'const GLubyte *QOpenGLFunctions_4_5_Core::glGetString(GLenum
    name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetString

    Parameters
    ----------

    name : int
      Passed on as it is.

    Returns
    -------

    Optional[str]
      The text of OpenGL, or None where it has none to give.
    """
    #  const GLubyte *QOpenGLFunctions_4_5_Core::glGetString(GLenum name)
    address = self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glGetStringEj', name,
    )
    return self._textAt(address)

  @overload(int, object)
  def glGetIntegerv(self, pname: int, data: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetIntegerv(GLenum pname,
    GLint *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetIntegerv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    data : object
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
    #  void QOpenGLFunctions_4_5_Core::glGetIntegerv(GLenum pname, GLint
    #      *data)
    data = self._memoryOf(data, ctypes.c_int, True)
    self._memoryHolds(data, self._glCount('get', pname), 4, 'glGetIntegerv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glGetIntegervEjPi',
        pname, data[0],
    )

  @overload(int, object)
  def glGetFloatv(self, pname: int, data: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetFloatv(GLenum pname,
    GLfloat *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetFloatv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    data : object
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
    #  void QOpenGLFunctions_4_5_Core::glGetFloatv(GLenum pname, GLfloat
    #      *data)
    data = self._memoryOf(data, ctypes.c_float, True)
    self._memoryHolds(data, self._glCount('get', pname), 4, 'glGetFloatv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glGetFloatvEjPf',
        pname, data[0],
    )

  def glGetError(self) -> int:
    """
    Calls Qt's 'GLenum QOpenGLFunctions_4_5_Core::glGetError()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetError
    """
    #  GLenum QOpenGLFunctions_4_5_Core::glGetError()
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core10glGetErrorEv',
    )

  @overload(int, object)
  def glGetDoublev(self, pname: int, data: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetDoublev(GLenum pname,
    GLdouble *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetDoublev

    Parameters
    ----------

    pname : int
      Passed on as it is.

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      doubles as GL takes for the value of 'pname' (measured for each value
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
    #  void QOpenGLFunctions_4_5_Core::glGetDoublev(GLenum pname, GLdouble
    #      *data)
    data = self._memoryOf(data, ctypes.c_double, True)
    self._memoryHolds(data, self._glCount('get', pname), 8, 'glGetDoublev')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glGetDoublevEjPd',
        pname, data[0],
    )

  @overload(int, object)
  def glGetBooleanv(self, pname: int, data: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetBooleanv(GLenum pname,
    GLboolean *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetBooleanv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    data : object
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
    #  void QOpenGLFunctions_4_5_Core::glGetBooleanv(GLenum pname, GLboolean
    #      *data)
    data = self._memoryOf(data, ctypes.c_ubyte, True)
    self._memoryHolds(data, self._glCount('get', pname), 1, 'glGetBooleanv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glGetBooleanvEjPh',
        pname, data[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glReadPixels(GLint x, GLint
    y, GLsizei width, GLsizei height, GLenum format, GLenum type, void
    *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glReadPixels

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
    #  void QOpenGLFunctions_4_5_Core::glReadPixels(GLint x, GLint y, GLsizei
    #      width, GLsizei height, GLenum format, GLenum type, void *pixels)
    pixels = self._memoryOf(pixels, None, True)
    self._glPixelsFit(
        pixels, 'glReadPixels', True, width, height, 1, format, type)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glReadPixelsEiiiijjPv',
        x, y, width, height, format, type, pixels[0],
    )

  @overload(int)
  def glReadBuffer(self, src: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glReadBuffer(GLenum src)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glReadBuffer

    Parameters
    ----------

    src : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glReadBuffer(GLenum src)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glReadBufferEj', src,
    )

  @overload(int, int)
  def glPixelStorei(self, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glPixelStorei(GLenum pname,
    GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glPixelStorei

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glPixelStorei(GLenum pname, GLint
    #      param)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glPixelStoreiEji',
        pname, param,
    )

  @overload(int, float)
  def glPixelStoref(self, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glPixelStoref(GLenum pname,
    GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glPixelStoref

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glPixelStoref(GLenum pname, GLfloat
    #      param)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glPixelStorefEjf',
        pname, param,
    )

  @overload(int)
  def glDepthFunc(self, func: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDepthFunc(GLenum func)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glDepthFunc

    Parameters
    ----------

    func : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glDepthFunc(GLenum func)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glDepthFuncEj', func,
    )

  @overload(int, int, int)
  def glStencilOp(self, fail: int, zfail: int, zpass: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glStencilOp(GLenum fail,
    GLenum zfail, GLenum zpass)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glStencilOp

    Parameters
    ----------

    fail : int
      Passed on as it is.

    zfail : int
      Passed on as it is.

    zpass : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glStencilOp(GLenum fail, GLenum zfail,
    #      GLenum zpass)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glStencilOpEjjj',
        fail, zfail, zpass,
    )

  @overload(int, int, int)
  def glStencilFunc(self, func: int, ref: int, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glStencilFunc(GLenum func,
    GLint ref, GLuint mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glStencilFunc

    Parameters
    ----------

    func : int
      Passed on as it is.

    ref : int
      Passed on as it is.

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glStencilFunc(GLenum func, GLint ref,
    #      GLuint mask)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glStencilFuncEjij',
        func, ref, mask,
    )

  @overload(int)
  def glLogicOp(self, opcode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glLogicOp(GLenum opcode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glLogicOp

    Parameters
    ----------

    opcode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glLogicOp(GLenum opcode)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core9glLogicOpEj', opcode,
    )

  @overload(int, int)
  def glBlendFunc(self, sfactor: int, dfactor: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBlendFunc(GLenum sfactor,
    GLenum dfactor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBlendFunc

    Parameters
    ----------

    sfactor : int
      Passed on as it is.

    dfactor : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glBlendFunc(GLenum sfactor, GLenum
    #      dfactor)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glBlendFuncEjj',
        sfactor, dfactor,
    )

  def glFlush(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glFlush()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glFlush
    """
    #  void QOpenGLFunctions_4_5_Core::glFlush()
    self.uglySide.call('ritual_ZN25QOpenGLFunctions_4_5_Core7glFlushEv')

  def glFinish(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glFinish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glFinish
    """
    #  void QOpenGLFunctions_4_5_Core::glFinish()
    self.uglySide.call('ritual_ZN25QOpenGLFunctions_4_5_Core8glFinishEv')

  @overload(int)
  def glEnable(self, cap: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glEnable(GLenum cap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glEnable

    Parameters
    ----------

    cap : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glEnable(GLenum cap)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core8glEnableEj', cap,
    )

  @overload(int)
  def glDisable(self, cap: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDisable(GLenum cap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glDisable

    Parameters
    ----------

    cap : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glDisable(GLenum cap)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core9glDisableEj', cap,
    )

  @overload(int)
  def glDepthMask(self, flag: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDepthMask(GLboolean flag)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glDepthMask

    Parameters
    ----------

    flag : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glDepthMask(GLboolean flag)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glDepthMaskEh', flag,
    )

  @overload(int, int, int, int)
  def glColorMask(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glColorMask(GLboolean red,
    GLboolean green, GLboolean blue, GLboolean alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glColorMask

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
    #  void QOpenGLFunctions_4_5_Core::glColorMask(GLboolean red, GLboolean
    #      green, GLboolean blue, GLboolean alpha)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glColorMaskEhhhh',
        red, green, blue, alpha,
    )

  @overload(int)
  def glStencilMask(self, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glStencilMask(GLuint mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glStencilMask

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glStencilMask(GLuint mask)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glStencilMaskEj', mask,
    )

  @overload(float)
  def glClearDepth(self, depth: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glClearDepth(GLdouble
    depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glClearDepth

    Parameters
    ----------

    depth : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glClearDepth(GLdouble depth)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glClearDepthEd', depth,
    )

  @overload(int)
  def glClearStencil(self, s: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glClearStencil(GLint s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glClearStencil

    Parameters
    ----------

    s : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glClearStencil(GLint s)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core14glClearStencilEi', s,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glClearColor(GLfloat red,
    GLfloat green, GLfloat blue, GLfloat alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glClearColor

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
    #  void QOpenGLFunctions_4_5_Core::glClearColor(GLfloat red, GLfloat
    #      green, GLfloat blue, GLfloat alpha)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glClearColorEffff',
        red, green, blue, alpha,
    )

  @overload(int)
  def glClear(self, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glClear(GLbitfield mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glClear

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glClear(GLbitfield mask)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core7glClearEj', mask,
    )

  @overload(int)
  def glDrawBuffer(self, buf: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDrawBuffer(GLenum buf)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glDrawBuffer

    Parameters
    ----------

    buf : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glDrawBuffer(GLenum buf)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glDrawBufferEj', buf,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTexImage2D(GLenum target,
    GLint level, GLint internalformat, GLsizei width, GLsizei height, GLint
    border, GLenum format, GLenum type, const void *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTexImage2D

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
    #  void QOpenGLFunctions_4_5_Core::glTexImage2D(GLenum target, GLint
    #      level, GLint internalformat, GLsizei width, GLsizei height, GLint
    #      border, GLenum format, GLenum type, const void *pixels)
    pixels = self._memoryOf(pixels, None, False)
    self._glPixelsFit(
        pixels, 'glTexImage2D', False, width, height, 1, format, type,
        empty=True)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glTexImage2DEjiiiiijjPKv',
        target, level, internalformat, width, height, border, format, type,
        pixels[0],
    )

  @overload(int, int, int, int, int, int, int, object)
  def glTexImage1D(
      self,
      target: int,
      level: int,
      internalformat: int,
      width: int,
      border: int,
      format: int,
      type: int,
      pixels: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTexImage1D(GLenum target,
    GLint level, GLint internalformat, GLsizei width, GLint border, GLenum
    format, GLenum type, const void *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTexImage1D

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

    border : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    pixels : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least the picture of
      'width' in 'format' and 'type', its rows as GL's unpack state lays them
      out (GL is asked): GL reads so many there without a look, and a smaller
      one is refused. Qt is handed where it begins. An int is taken as an
      address and passed on as it is, as in C++. None is taken: GL reads
      nothing then. Where a pixel unpack buffer is bound, GL takes an offset
      into it instead: an int, or None for 0, and memory is refused.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLFunctions_4_5_Core::glTexImage1D(GLenum target, GLint
    #      level, GLint internalformat, GLsizei width, GLint border, GLenum
    #      format, GLenum type, const void *pixels)
    pixels = self._memoryOf(pixels, None, False)
    self._glPixelsFit(
        pixels, 'glTexImage1D', False, width, 1, 1, format, type, empty=True)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glTexImage1DEjiiiijjPKv',
        target, level, internalformat, width, border, format, type,
        pixels[0],
    )

  @overload(int, int, object)
  def glTexParameteriv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTexParameteriv(GLenum
    target, GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTexParameteriv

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
    #  void QOpenGLFunctions_4_5_Core::glTexParameteriv(GLenum target, GLenum
    #      pname, const GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self._memoryHolds(
        params, self._glCount('texparameter', pname), 4, 'glTexParameteriv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glTexParameterivEjjPKi',
        target, pname, params[0],
    )

  @overload(int, int, int)
  def glTexParameteri(self, target: int, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTexParameteri(GLenum
    target, GLenum pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTexParameteri

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glTexParameteri(GLenum target, GLenum
    #      pname, GLint param)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glTexParameteriEjji',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTexParameterfv(GLenum
    target, GLenum pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTexParameterfv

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
    #  void QOpenGLFunctions_4_5_Core::glTexParameterfv(GLenum target, GLenum
    #      pname, const GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, False)
    self._memoryHolds(
        params, self._glCount('texparameter', pname), 4, 'glTexParameterfv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glTexParameterfvEjjPKf',
        target, pname, params[0],
    )

  @overload(int, int, float)
  def glTexParameterf(self, target: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTexParameterf(GLenum
    target, GLenum pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTexParameterf

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glTexParameterf(GLenum target, GLenum
    #      pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glTexParameterfEjjf',
        target, pname, param,
    )

  @overload(int, int, int, int)
  def glScissor(self, x: int, y: int, width: int, height: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glScissor(GLint x, GLint y,
    GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glScissor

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
    #  void QOpenGLFunctions_4_5_Core::glScissor(GLint x, GLint y, GLsizei
    #      width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core9glScissorEiiii',
        x, y, width, height,
    )

  @overload(int, int)
  def glPolygonMode(self, face: int, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glPolygonMode(GLenum face,
    GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glPolygonMode

    Parameters
    ----------

    face : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glPolygonMode(GLenum face, GLenum
    #      mode)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glPolygonModeEjj', face, mode,
    )

  @overload(float)
  def glPointSize(self, size: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glPointSize(GLfloat size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glPointSize

    Parameters
    ----------

    size : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glPointSize(GLfloat size)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glPointSizeEf', size,
    )

  @overload(float)
  def glLineWidth(self, width: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glLineWidth(GLfloat width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glLineWidth

    Parameters
    ----------

    width : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glLineWidth(GLfloat width)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glLineWidthEf', width,
    )

  @overload(int, int)
  def glHint(self, target: int, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glHint(GLenum target, GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glHint

    Parameters
    ----------

    target : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glHint(GLenum target, GLenum mode)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core6glHintEjj', target, mode,
    )

  @overload(int)
  def glFrontFace(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glFrontFace(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glFrontFace

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glFrontFace(GLenum mode)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glFrontFaceEj', mode,
    )

  @overload(int)
  def glCullFace(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glCullFace(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glCullFace

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glCullFace(GLenum mode)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core10glCullFaceEj', mode,
    )

  @overload(int)
  def glIsTexture(self, texture: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_5_Core::glIsTexture(GLuint
    texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glIsTexture

    Parameters
    ----------

    texture : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Core::glIsTexture(GLuint texture)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glIsTextureEj', texture,
    )

  @overload(int, object)
  def glGenTextures(self, n: int, textures: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGenTextures(GLsizei n,
    GLuint *textures)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGenTextures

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
    #  void QOpenGLFunctions_4_5_Core::glGenTextures(GLsizei n, GLuint
    #      *textures)
    textures = self._memoryOf(textures, ctypes.c_uint, True)
    self._memoryHolds(textures, n, 4, 'glGenTextures')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glGenTexturesEiPj',
        n, textures[0],
    )

  @overload(int, object)
  def glDeleteTextures(self, n: int, textures: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDeleteTextures(GLsizei n,
    const GLuint *textures)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glDeleteTextures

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
    #  void QOpenGLFunctions_4_5_Core::glDeleteTextures(GLsizei n, const
    #      GLuint *textures)
    textures = self._memoryOf(textures, ctypes.c_uint, False)
    self._memoryHolds(textures, n, 4, 'glDeleteTextures')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glDeleteTexturesEiPKj',
        n, textures[0],
    )

  @overload(int, int)
  def glBindTexture(self, target: int, texture: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBindTexture(GLenum target,
    GLuint texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBindTexture

    Parameters
    ----------

    target : int
      Passed on as it is.

    texture : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glBindTexture(GLenum target, GLuint
    #      texture)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glBindTextureEjj',
        target, texture,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTexSubImage2D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei
    height, GLenum format, GLenum type, const void *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTexSubImage2D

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
    #  void QOpenGLFunctions_4_5_Core::glTexSubImage2D(GLenum target, GLint
    #      level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei
    #      height, GLenum format, GLenum type, const void *pixels)
    pixels = self._memoryOf(pixels, None, False)
    self._glPixelsFit(
        pixels, 'glTexSubImage2D', False, width, height, 1, format, type)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glTexSubImage2DEjiiiiijjPKv',
        target, level, xoffset, yoffset, width, height, format, type,
        pixels[0],
    )

  @overload(int, int, int, int, int, int, object)
  def glTexSubImage1D(
      self,
      target: int,
      level: int,
      xoffset: int,
      width: int,
      format: int,
      type: int,
      pixels: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTexSubImage1D(GLenum
    target, GLint level, GLint xoffset, GLsizei width, GLenum format, GLenum
    type, const void *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTexSubImage1D

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
      Passed on as it is.

    xoffset : int
      Passed on as it is.

    width : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    pixels : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least the picture of
      'width' in 'format' and 'type', its rows as GL's unpack state lays them
      out (GL is asked): GL reads so many there without a look, and a smaller
      one is refused. Qt is handed where it begins. An int is taken as an
      address and passed on as it is, as in C++. None is refused where GL
      reads anything. Where a pixel unpack buffer is bound, GL takes an
      offset into it instead: an int, or None for 0, and memory is refused.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLFunctions_4_5_Core::glTexSubImage1D(GLenum target, GLint
    #      level, GLint xoffset, GLsizei width, GLenum format, GLenum type,
    #      const void *pixels)
    pixels = self._memoryOf(pixels, None, False)
    self._glPixelsFit(
        pixels, 'glTexSubImage1D', False, width, 1, 1, format, type)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glTexSubImage1DEjiiijjPKv',
        target, level, xoffset, width, format, type, pixels[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glCopyTexSubImage2D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLint x, GLint y,
    GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glCopyTexSubImage2D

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
    #  void QOpenGLFunctions_4_5_Core::glCopyTexSubImage2D(GLenum target,
    #      GLint level, GLint xoffset, GLint yoffset, GLint x, GLint y,
    #      GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glCopyTexSubImage2DEjiiiiiii',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glCopyTexSubImage1D(GLenum
    target, GLint level, GLint xoffset, GLint x, GLint y, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glCopyTexSubImage1D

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
    #  void QOpenGLFunctions_4_5_Core::glCopyTexSubImage1D(GLenum target,
    #      GLint level, GLint xoffset, GLint x, GLint y, GLsizei width)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glCopyTexSubImage1DEjiiiii',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glCopyTexImage2D(GLenum
    target, GLint level, GLenum internalformat, GLint x, GLint y, GLsizei
    width, GLsizei height, GLint border)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glCopyTexImage2D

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
    #  void QOpenGLFunctions_4_5_Core::glCopyTexImage2D(GLenum target, GLint
    #      level, GLenum internalformat, GLint x, GLint y, GLsizei width,
    #      GLsizei height, GLint border)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glCopyTexImage2DEjijiiiii',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glCopyTexImage1D(GLenum
    target, GLint level, GLenum internalformat, GLint x, GLint y, GLsizei
    width, GLint border)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glCopyTexImage1D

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
    #  void QOpenGLFunctions_4_5_Core::glCopyTexImage1D(GLenum target, GLint
    #      level, GLenum internalformat, GLint x, GLint y, GLsizei width,
    #      GLint border)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glCopyTexImage1DEjijiiii',
        target, level, internalformat, x, y, width, border,
    )

  @overload(float, float)
  def glPolygonOffset(self, factor: float, units: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glPolygonOffset(GLfloat
    factor, GLfloat units)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glPolygonOffset

    Parameters
    ----------

    factor : float
      Passed on as it is.

    units : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glPolygonOffset(GLfloat factor,
    #      GLfloat units)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glPolygonOffsetEff',
        factor, units,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDrawElements(GLenum mode,
    GLsizei count, GLenum type, const void *indices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glDrawElements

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
    #  void QOpenGLFunctions_4_5_Core::glDrawElements(GLenum mode, GLsizei
    #      count, GLenum type, const void *indices)
    indices = self._memoryOf(indices, None, False)
    if self._glUnbound(indices, 'glDrawElements', 0x8895):
      self._memoryHolds(
          indices, count, self._glIndexBytes(type), 'glDrawElements')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core14glDrawElementsEjijPKv',
        mode, count, type, indices[0],
    )

  @overload(int, int, int)
  def glDrawArrays(self, mode: int, first: int, count: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDrawArrays(GLenum mode,
    GLint first, GLsizei count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glDrawArrays

    Parameters
    ----------

    mode : int
      Passed on as it is.

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glDrawArrays(GLenum mode, GLint first,
    #      GLsizei count)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glDrawArraysEjii',
        mode, first, count,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBlendColor(GLfloat red,
    GLfloat green, GLfloat blue, GLfloat alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBlendColor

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
    #  void QOpenGLFunctions_4_5_Core::glBlendColor(GLfloat red, GLfloat
    #      green, GLfloat blue, GLfloat alpha)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glBlendColorEffff',
        red, green, blue, alpha,
    )

  @overload(int)
  def glBlendEquation(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBlendEquation(GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBlendEquation

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glBlendEquation(GLenum mode)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glBlendEquationEj', mode,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glCopyTexSubImage3D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLint
    x, GLint y, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glCopyTexSubImage3D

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
    #  void QOpenGLFunctions_4_5_Core::glCopyTexSubImage3D(GLenum target,
    #      GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLint x,
    #      GLint y, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glCopyTexSubImage3DEjiiiiiii'
        'i',
        target, level, xoffset, yoffset, zoffset, x, y, width, height,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTexSubImage3D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei
    width, GLsizei height, GLsizei depth, GLenum format, GLenum type, const
    void *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTexSubImage3D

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
    #  void QOpenGLFunctions_4_5_Core::glTexSubImage3D(GLenum target, GLint
    #      level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei width,
    #      GLsizei height, GLsizei depth, GLenum format, GLenum type, const
    #      void *pixels)
    pixels = self._memoryOf(pixels, None, False)
    self._glPixelsFit(
        pixels, 'glTexSubImage3D', False, width, height, depth, format,
        type, images=True)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glTexSubImage3DEjiiiiiiijjPK'
        'v',
        target, level, xoffset, yoffset, zoffset, width, height, depth,
        format, type, pixels[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTexImage3D(GLenum target,
    GLint level, GLint internalformat, GLsizei width, GLsizei height, GLsizei
    depth, GLint border, GLenum format, GLenum type, const void *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTexImage3D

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
    #  void QOpenGLFunctions_4_5_Core::glTexImage3D(GLenum target, GLint
    #      level, GLint internalformat, GLsizei width, GLsizei height,
    #      GLsizei depth, GLint border, GLenum format, GLenum type, const
    #      void *pixels)
    pixels = self._memoryOf(pixels, None, False)
    self._glPixelsFit(
        pixels, 'glTexImage3D', False, width, height, depth, format, type,
        images=True, empty=True)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glTexImage3DEjiiiiiijjPKv',
        target, level, internalformat, width, height, depth, border, format,
        type, pixels[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDrawRangeElements(GLenum
    mode, GLuint start, GLuint end, GLsizei count, GLenum type, const void
    *indices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glDrawRangeElements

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
    #  void QOpenGLFunctions_4_5_Core::glDrawRangeElements(GLenum mode,
    #      GLuint start, GLuint end, GLsizei count, GLenum type, const void
    #      *indices)
    indices = self._memoryOf(indices, None, False)
    if self._glUnbound(indices, 'glDrawRangeElements', 0x8895):
      self._memoryHolds(
          indices, count, self._glIndexBytes(type), 'glDrawRangeElements')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glDrawRangeElementsEjjjijPKv',
        mode, start, end, count, type, indices[0],
    )

  @overload(int, int, object)
  def glGetCompressedTexImage(
      self,
      target: int,
      level: int,
      img: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetCompressedTexImage(GLenum target, GLint
    level, void *img)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
      Passed on as it is.

    img : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      bytes as GL says the level of the texture holds: GL writes up to so
      many there without a look, and a smaller one is refused. Qt is handed
      where it begins. An int is taken as an address and passed on as it is,
      as in C++. None is refused where GL writes anything. Where a pixel pack
      buffer is bound, GL takes an offset into it instead: an int, or None
      for 0, and memory is refused.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLFunctions_4_5_Core::glGetCompressedTexImage(GLenum target,
    #      GLint level, void *img)
    img = self._memoryOf(img, None, True)
    self._glCompressedImageFits(
        img, 'glGetCompressedTexImage', target, level)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core23glGetCompressedTexImageEjiPv',
        target, level, img[0],
    )

  @overload(int, int, int, int, int, int, object)
  def glCompressedTexSubImage1D(
      self,
      target: int,
      level: int,
      xoffset: int,
      width: int,
      format: int,
      imageSize: int,
      data: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glCompressedTexSubImage1D(GLenum target, GLint
    level, GLint xoffset, GLsizei width, GLenum format, GLsizei imageSize,
    const void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
      Passed on as it is.

    xoffset : int
      Passed on as it is.

    width : int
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
    #  void QOpenGLFunctions_4_5_Core::glCompressedTexSubImage1D(GLenum
    #      target, GLint level, GLint xoffset, GLsizei width, GLenum format,
    #      GLsizei imageSize, const void *data)
    data = self._memoryOf(data, None, False)
    if self._glUnbound(data, 'glCompressedTexSubImage1D', 0x88EF):
      self._memoryHolds(data, imageSize, 1, 'glCompressedTexSubImage1D')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glCompressedTexSubImage1DEji'
        'iijiPKv',
        target, level, xoffset, width, format, imageSize, data[0],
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glCompressedTexSubImage2D(GLenum target, GLint
    level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei height,
    GLenum format, GLsizei imageSize, const void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glCompressedTexSubImage2D(GLenum
    #      target, GLint level, GLint xoffset, GLint yoffset, GLsizei width,
    #      GLsizei height, GLenum format, GLsizei imageSize, const void
    #      *data)
    data = self._memoryOf(data, None, False)
    if self._glUnbound(data, 'glCompressedTexSubImage2D', 0x88EF):
      self._memoryHolds(data, imageSize, 1, 'glCompressedTexSubImage2D')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glCompressedTexSubImage2DEji'
        'iiiijiPKv',
        target, level, xoffset, yoffset, width, height, format, imageSize,
        data[0],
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glCompressedTexSubImage3D(GLenum target, GLint
    level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei width,
    GLsizei height, GLsizei depth, GLenum format, GLsizei imageSize, const
    void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glCompressedTexSubImage3D(GLenum
    #      target, GLint level, GLint xoffset, GLint yoffset, GLint zoffset,
    #      GLsizei width, GLsizei height, GLsizei depth, GLenum format,
    #      GLsizei imageSize, const void *data)
    data = self._memoryOf(data, None, False)
    if self._glUnbound(data, 'glCompressedTexSubImage3D', 0x88EF):
      self._memoryHolds(data, imageSize, 1, 'glCompressedTexSubImage3D')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glCompressedTexSubImage3DEji'
        'iiiiiijiPKv',
        target, level, xoffset, yoffset, zoffset, width, height, depth,
        format, imageSize, data[0],
    )

  @overload(int, int, int, int, int, int, object)
  def glCompressedTexImage1D(
      self,
      target: int,
      level: int,
      internalformat: int,
      width: int,
      border: int,
      imageSize: int,
      data: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glCompressedTexImage1D(GLenum
    target, GLint level, GLenum internalformat, GLsizei width, GLint border,
    GLsizei imageSize, const void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glCompressedTexImage1D(GLenum target,
    #      GLint level, GLenum internalformat, GLsizei width, GLint border,
    #      GLsizei imageSize, const void *data)
    data = self._memoryOf(data, None, False)
    if self._glUnbound(data, 'glCompressedTexImage1D', 0x88EF):
      self._memoryHolds(data, imageSize, 1, 'glCompressedTexImage1D', True)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core22glCompressedTexImage1DEjijii'
        'iPKv',
        target, level, internalformat, width, border, imageSize, data[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glCompressedTexImage2D(GLenum
    target, GLint level, GLenum internalformat, GLsizei width, GLsizei
    height, GLint border, GLsizei imageSize, const void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glCompressedTexImage2D(GLenum target,
    #      GLint level, GLenum internalformat, GLsizei width, GLsizei height,
    #      GLint border, GLsizei imageSize, const void *data)
    data = self._memoryOf(data, None, False)
    if self._glUnbound(data, 'glCompressedTexImage2D', 0x88EF):
      self._memoryHolds(data, imageSize, 1, 'glCompressedTexImage2D', True)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core22glCompressedTexImage2DEjijii'
        'iiPKv',
        target, level, internalformat, width, height, border, imageSize,
        data[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glCompressedTexImage3D(GLenum
    target, GLint level, GLenum internalformat, GLsizei width, GLsizei
    height, GLsizei depth, GLint border, GLsizei imageSize, const void
    *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glCompressedTexImage3D(GLenum target,
    #      GLint level, GLenum internalformat, GLsizei width, GLsizei height,
    #      GLsizei depth, GLint border, GLsizei imageSize, const void *data)
    data = self._memoryOf(data, None, False)
    if self._glUnbound(data, 'glCompressedTexImage3D', 0x88EF):
      self._memoryHolds(data, imageSize, 1, 'glCompressedTexImage3D', True)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core22glCompressedTexImage3DEjijii'
        'iiiPKv',
        target, level, internalformat, width, height, depth, border,
        imageSize, data[0],
    )

  @overload(float, int)
  def glSampleCoverage(self, value: float, invert: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glSampleCoverage(GLfloat
    value, GLboolean invert)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glSampleCoverage

    Parameters
    ----------

    value : float
      Passed on as it is.

    invert : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glSampleCoverage(GLfloat value,
    #      GLboolean invert)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glSampleCoverageEfh',
        value, invert,
    )

  @overload(int)
  def glActiveTexture(self, texture: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glActiveTexture(GLenum
    texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glActiveTexture

    Parameters
    ----------

    texture : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glActiveTexture(GLenum texture)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glActiveTextureEj', texture,
    )

  @overload(int, object)
  def glPointParameteriv(self, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glPointParameteriv(GLenum
    pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glPointParameteriv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least as many ints as
      GL takes for the value of 'pname' (measured for each value GL's headers
      name; 3 for one they do not): GL reads so many there without a look,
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
    #  void QOpenGLFunctions_4_5_Core::glPointParameteriv(GLenum pname, const
    #      GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self._memoryHolds(
        params, self._glCount('pointparameter', pname), 4,
        'glPointParameteriv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glPointParameterivEjPKi',
        pname, params[0],
    )

  @overload(int, int)
  def glPointParameteri(self, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glPointParameteri(GLenum
    pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glPointParameteri

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glPointParameteri(GLenum pname, GLint
    #      param)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glPointParameteriEji',
        pname, param,
    )

  @overload(int, object)
  def glPointParameterfv(self, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glPointParameterfv(GLenum
    pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glPointParameterfv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least as many floats
      as GL takes for the value of 'pname' (measured for each value GL's
      headers name; 3 for one they do not): GL reads so many there without a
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
    #  void QOpenGLFunctions_4_5_Core::glPointParameterfv(GLenum pname, const
    #      GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, False)
    self._memoryHolds(
        params, self._glCount('pointparameter', pname), 4,
        'glPointParameterfv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glPointParameterfvEjPKf',
        pname, params[0],
    )

  @overload(int, float)
  def glPointParameterf(self, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glPointParameterf(GLenum
    pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glPointParameterf

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glPointParameterf(GLenum pname,
    #      GLfloat param)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glPointParameterfEjf',
        pname, param,
    )

  @overload(int, object, int, object, int)
  def glMultiDrawElements(
      self,
      mode: int,
      count: object,
      type: int,
      indices: object,
      drawcount: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glMultiDrawElements(GLenum
    mode, const GLsizei *count, GLenum type, const void *const *indices,
    GLsizei drawcount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glMultiDrawElements

    Parameters
    ----------

    mode : int
      Passed on as it is.

    count : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'drawcount'
      ints: GL reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is refused where GL
      reads anything.

    type : int
      Passed on as it is.

    indices : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'drawcount'
      addresses: GL reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is refused where GL
      reads anything.

    drawcount : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions_4_5_Core::glMultiDrawElements(GLenum mode, const
    #      GLsizei *count, GLenum type, const void *const *indices, GLsizei
    #      drawcount)
    count = self._memoryOf(count, ctypes.c_int, False)
    indices = self._memoryOf(indices, ctypes.c_void_p, False)
    self._memoryHolds(count, drawcount, 4, 'glMultiDrawElements')
    self._memoryHolds(
        indices, drawcount, ctypes.sizeof(ctypes.c_void_p),
        'glMultiDrawElements')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glMultiDrawElementsEjPKijPKP'
        'Kvi',
        mode, count[0], type, indices[0], drawcount,
    )

  @overload(int, object, object, int)
  def glMultiDrawArrays(
      self,
      mode: int,
      first: object,
      count: object,
      drawcount: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glMultiDrawArrays(GLenum
    mode, const GLint *first, const GLsizei *count, GLsizei drawcount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glMultiDrawArrays

    Parameters
    ----------

    mode : int
      Passed on as it is.

    first : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'drawcount'
      ints: GL reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is refused where GL
      reads anything.

    count : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'drawcount'
      ints: GL reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is refused where GL
      reads anything.

    drawcount : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions_4_5_Core::glMultiDrawArrays(GLenum mode, const
    #      GLint *first, const GLsizei *count, GLsizei drawcount)
    first = self._memoryOf(first, ctypes.c_int, False)
    count = self._memoryOf(count, ctypes.c_int, False)
    self._memoryHolds(first, drawcount, 4, 'glMultiDrawArrays')
    self._memoryHolds(count, drawcount, 4, 'glMultiDrawArrays')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glMultiDrawArraysEjPKiS1_i',
        mode, first[0], count[0], drawcount,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBlendFuncSeparate(GLenum
    sfactorRGB, GLenum dfactorRGB, GLenum sfactorAlpha, GLenum
    dfactorAlpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBlendFuncSeparate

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
    #  void QOpenGLFunctions_4_5_Core::glBlendFuncSeparate(GLenum sfactorRGB,
    #      GLenum dfactorRGB, GLenum sfactorAlpha, GLenum dfactorAlpha)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glBlendFuncSeparateEjjjj',
        sfactorRGB, dfactorRGB, sfactorAlpha, dfactorAlpha,
    )

  @overload(int, int, object)
  def glGetBufferPointerv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetBufferPointerv(GLenum
    target, GLenum pname, void **params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetBufferPointerv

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
    #  void QOpenGLFunctions_4_5_Core::glGetBufferPointerv(GLenum target,
    #      GLenum pname, void **params)
    params = self._memoryOf(params, ctypes.c_void_p, True)
    self._memoryHolds(
        params, 1, ctypes.sizeof(ctypes.c_void_p), 'glGetBufferPointerv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glGetBufferPointervEjjPPv',
        target, pname, params[0],
    )

  @overload(int, int, object)
  def glGetBufferParameteriv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetBufferParameteriv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetBufferParameteriv(GLenum target,
    #      GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('bufferparameter', pname), 4,
        'glGetBufferParameteriv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core22glGetBufferParameterivEjjPi',
        target, pname, params[0],
    )

  @overload(int)
  def glUnmapBuffer(self, target: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_5_Core::glUnmapBuffer(GLenum
    target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUnmapBuffer

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Core::glUnmapBuffer(GLenum target)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glUnmapBufferEj', target,
    )

  @overload(int, int)
  def glMapBuffer(self, target: int, access: int) -> Optional[int]:
    """
    Calls Qt's 'void *QOpenGLFunctions_4_5_Core::glMapBuffer(GLenum target,
    GLenum access)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glMapBuffer

    Parameters
    ----------

    target : int
      Passed on as it is.

    access : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QOpenGLFunctions_4_5_Core::glMapBuffer(GLenum target, GLenum
    #      access)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glMapBufferEjj',
        target, access,
    )

  @overload(int, int, int, object)
  def glGetBufferSubData(
      self,
      target: int,
      offset: int,
      size: int,
      data: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetBufferSubData(GLenum
    target, GLintptr offset, GLsizeiptr size, void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetBufferSubData

    Parameters
    ----------

    target : int
      Passed on as it is.

    offset : int
      Passed on as it is.

    size : int
      Passed on as it is.

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least 'size'
      bytes: GL writes up to so many there without a look, and a smaller one
      is refused. Qt is handed where it begins. An int is taken as an address
      and passed on as it is, as in C++. None is refused where GL writes
      anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions_4_5_Core::glGetBufferSubData(GLenum target,
    #      GLintptr offset, GLsizeiptr size, void *data)
    data = self._memoryOf(data, None, True)
    self._memoryHolds(data, size, 1, 'glGetBufferSubData')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glGetBufferSubDataEjllPv',
        target, offset, size, data[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBufferSubData(GLenum
    target, GLintptr offset, GLsizeiptr size, const void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBufferSubData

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
    #  void QOpenGLFunctions_4_5_Core::glBufferSubData(GLenum target,
    #      GLintptr offset, GLsizeiptr size, const void *data)
    data = self._memoryOf(data, None, False)
    self._memoryHolds(data, size, 1, 'glBufferSubData')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glBufferSubDataEjllPKv',
        target, offset, size, data[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBufferData(GLenum target,
    GLsizeiptr size, const void *data, GLenum usage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBufferData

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
    #  void QOpenGLFunctions_4_5_Core::glBufferData(GLenum target, GLsizeiptr
    #      size, const void *data, GLenum usage)
    data = self._memoryOf(data, None, False)
    self._memoryHolds(data, size, 1, 'glBufferData', True)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glBufferDataEjlPKvj',
        target, size, data[0], usage,
    )

  @overload(int)
  def glIsBuffer(self, buffer: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_5_Core::glIsBuffer(GLuint
    buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glIsBuffer

    Parameters
    ----------

    buffer : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Core::glIsBuffer(GLuint buffer)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core10glIsBufferEj', buffer,
    )

  @overload(int, object)
  def glGenBuffers(self, n: int, buffers: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGenBuffers(GLsizei n,
    GLuint *buffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGenBuffers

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
    #  void QOpenGLFunctions_4_5_Core::glGenBuffers(GLsizei n, GLuint
    #      *buffers)
    buffers = self._memoryOf(buffers, ctypes.c_uint, True)
    self._memoryHolds(buffers, n, 4, 'glGenBuffers')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glGenBuffersEiPj',
        n, buffers[0],
    )

  @overload(int, object)
  def glDeleteBuffers(self, n: int, buffers: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDeleteBuffers(GLsizei n,
    const GLuint *buffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glDeleteBuffers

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
    #  void QOpenGLFunctions_4_5_Core::glDeleteBuffers(GLsizei n, const
    #      GLuint *buffers)
    buffers = self._memoryOf(buffers, ctypes.c_uint, False)
    self._memoryHolds(buffers, n, 4, 'glDeleteBuffers')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glDeleteBuffersEiPKj',
        n, buffers[0],
    )

  @overload(int, int)
  def glBindBuffer(self, target: int, buffer: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBindBuffer(GLenum target,
    GLuint buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBindBuffer

    Parameters
    ----------

    target : int
      Passed on as it is.

    buffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glBindBuffer(GLenum target, GLuint
    #      buffer)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glBindBufferEjj',
        target, buffer,
    )

  @overload(int, int, object)
  def glGetQueryObjectuiv(self, id: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetQueryObjectuiv(GLuint
    id, GLenum pname, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetQueryObjectuiv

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
    #  void QOpenGLFunctions_4_5_Core::glGetQueryObjectuiv(GLuint id, GLenum
    #      pname, GLuint *params)
    params = self._memoryOf(params, ctypes.c_uint, True)
    if self._glUnbound(params, 'glGetQueryObjectuiv', 0x9193):
      self._memoryHolds(params, 1, 4, 'glGetQueryObjectuiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glGetQueryObjectuivEjjPj',
        id, pname, params[0],
    )

  @overload(int, int, object)
  def glGetQueryObjectiv(self, id: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetQueryObjectiv(GLuint id,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetQueryObjectiv

    Parameters
    ----------

    id : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least one
      int: GL writes up to so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. An int is taken as an address
      and passed on as it is, as in C++. None is refused where GL writes
      anything. Where a query buffer is bound, GL takes an offset into it
      instead: an int, or None for 0, and memory is refused.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLFunctions_4_5_Core::glGetQueryObjectiv(GLuint id, GLenum
    #      pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    if self._glUnbound(params, 'glGetQueryObjectiv', 0x9193):
      self._memoryHolds(params, 1, 4, 'glGetQueryObjectiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glGetQueryObjectivEjjPi',
        id, pname, params[0],
    )

  @overload(int, int, object)
  def glGetQueryiv(self, target: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetQueryiv(GLenum target,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetQueryiv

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
    #  void QOpenGLFunctions_4_5_Core::glGetQueryiv(GLenum target, GLenum
    #      pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('query', pname), 4, 'glGetQueryiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glGetQueryivEjjPi',
        target, pname, params[0],
    )

  @overload(int)
  def glEndQuery(self, target: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glEndQuery(GLenum target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glEndQuery

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glEndQuery(GLenum target)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core10glEndQueryEj', target,
    )

  @overload(int, int)
  def glBeginQuery(self, target: int, id: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBeginQuery(GLenum target,
    GLuint id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBeginQuery

    Parameters
    ----------

    target : int
      Passed on as it is.

    id : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glBeginQuery(GLenum target, GLuint id)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glBeginQueryEjj', target, id,
    )

  @overload(int)
  def glIsQuery(self, id: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_5_Core::glIsQuery(GLuint id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glIsQuery

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Core::glIsQuery(GLuint id)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core9glIsQueryEj', id,
    )

  @overload(int, object)
  def glDeleteQueries(self, n: int, ids: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDeleteQueries(GLsizei n,
    const GLuint *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glDeleteQueries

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
    #  void QOpenGLFunctions_4_5_Core::glDeleteQueries(GLsizei n, const
    #      GLuint *ids)
    ids = self._memoryOf(ids, ctypes.c_uint, False)
    self._memoryHolds(ids, n, 4, 'glDeleteQueries')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glDeleteQueriesEiPKj',
        n, ids[0],
    )

  @overload(int, object)
  def glGenQueries(self, n: int, ids: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGenQueries(GLsizei n,
    GLuint *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGenQueries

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
    #  void QOpenGLFunctions_4_5_Core::glGenQueries(GLsizei n, GLuint *ids)
    ids = self._memoryOf(ids, ctypes.c_uint, True)
    self._memoryHolds(ids, n, 4, 'glGenQueries')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glGenQueriesEiPj', n, ids[0],
    )

  @overload(int, int, int, int, int, object)
  def glVertexAttribPointer(
      self,
      index: int,
      size: int,
      type: int,
      normalized: int,
      stride: int,
      pointer: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribPointer(GLuint
    index, GLint size, GLenum type, GLboolean normalized, GLsizei stride,
    const void *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    size : int
      Passed on as it is.

    type : int
      Passed on as it is.

    normalized : int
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
    from ..QtGui import QOpenGLContext
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribPointer(GLuint index,
    #      GLint size, GLenum type, GLboolean normalized, GLsizei stride,
    #      const void *pointer)
    pointer = self._memoryOf(pointer, None, False)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core21glVertexAttribPointerEjijhiP'
        'Kv',
        index, size, type, normalized, stride, pointer[0],
    )
    QOpenGLContext._keepArray(index, pointer[1])

  @overload(int, object)
  def glVertexAttrib4usv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib4usv(GLuint
    index, const GLushort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib4usv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 4 unsigned
      shorts: GL reads so many there without a look, and a smaller one is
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib4usv(GLuint index, const
    #      GLushort *v)
    v = self._memoryOf(v, ctypes.c_ushort, False)
    self._memoryHolds(v, 4, 2, 'glVertexAttrib4usv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glVertexAttrib4usvEjPKt',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttrib4uiv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib4uiv(GLuint
    index, const GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib4uiv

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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib4uiv(GLuint index, const
    #      GLuint *v)
    v = self._memoryOf(v, ctypes.c_uint, False)
    self._memoryHolds(v, 4, 4, 'glVertexAttrib4uiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glVertexAttrib4uivEjPKj',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttrib4ubv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib4ubv(GLuint
    index, const GLubyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib4ubv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 4 bytes: GL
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib4ubv(GLuint index, const
    #      GLubyte *v)
    v = self._memoryOf(v, ctypes.c_ubyte, False)
    self._memoryHolds(v, 4, 1, 'glVertexAttrib4ubv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glVertexAttrib4ubvEjPKh',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttrib4sv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib4sv(GLuint
    index, const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib4sv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 4 shorts: GL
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib4sv(GLuint index, const
    #      GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self._memoryHolds(v, 4, 2, 'glVertexAttrib4sv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glVertexAttrib4svEjPKs',
        index, v[0],
    )

  @overload(int, int, int, int, int)
  def glVertexAttrib4s(
      self,
      index: int,
      x: int,
      y: int,
      z: int,
      w: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib4s(GLuint
    index, GLshort x, GLshort y, GLshort z, GLshort w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib4s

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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib4s(GLuint index, GLshort
    #      x, GLshort y, GLshort z, GLshort w)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glVertexAttrib4sEjssss',
        index, x, y, z, w,
    )

  @overload(int, object)
  def glVertexAttrib4iv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib4iv(GLuint
    index, const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib4iv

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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib4iv(GLuint index, const
    #      GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self._memoryHolds(v, 4, 4, 'glVertexAttrib4iv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glVertexAttrib4ivEjPKi',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttrib4fv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib4fv(GLuint
    index, const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib4fv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib4fv(GLuint index, const
    #      GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self._memoryHolds(v, 4, 4, 'glVertexAttrib4fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glVertexAttrib4fvEjPKf',
        index, v[0],
    )

  @overload(int, float, float, float, float)
  def glVertexAttrib4f(
      self,
      index: int,
      x: float,
      y: float,
      z: float,
      w: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib4f(GLuint
    index, GLfloat x, GLfloat y, GLfloat z, GLfloat w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib4f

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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib4f(GLuint index, GLfloat
    #      x, GLfloat y, GLfloat z, GLfloat w)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glVertexAttrib4fEjffff',
        index, x, y, z, w,
    )

  @overload(int, object)
  def glVertexAttrib4dv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib4dv(GLuint
    index, const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib4dv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 4 doubles: GL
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib4dv(GLuint index, const
    #      GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self._memoryHolds(v, 4, 8, 'glVertexAttrib4dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glVertexAttrib4dvEjPKd',
        index, v[0],
    )

  @overload(int, float, float, float, float)
  def glVertexAttrib4d(
      self,
      index: int,
      x: float,
      y: float,
      z: float,
      w: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib4d(GLuint
    index, GLdouble x, GLdouble y, GLdouble z, GLdouble w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib4d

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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib4d(GLuint index,
    #      GLdouble x, GLdouble y, GLdouble z, GLdouble w)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glVertexAttrib4dEjdddd',
        index, x, y, z, w,
    )

  @overload(int, object)
  def glVertexAttrib4bv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib4bv(GLuint
    index, const GLbyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib4bv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 4 bytes: GL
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib4bv(GLuint index, const
    #      GLbyte *v)
    v = self._memoryOf(v, ctypes.c_byte, False)
    self._memoryHolds(v, 4, 1, 'glVertexAttrib4bv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glVertexAttrib4bvEjPKa',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttrib4Nusv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib4Nusv(GLuint
    index, const GLushort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib4Nusv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 4 unsigned
      shorts: GL reads so many there without a look, and a smaller one is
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib4Nusv(GLuint index,
    #      const GLushort *v)
    v = self._memoryOf(v, ctypes.c_ushort, False)
    self._memoryHolds(v, 4, 2, 'glVertexAttrib4Nusv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glVertexAttrib4NusvEjPKt',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttrib4Nuiv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib4Nuiv(GLuint
    index, const GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib4Nuiv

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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib4Nuiv(GLuint index,
    #      const GLuint *v)
    v = self._memoryOf(v, ctypes.c_uint, False)
    self._memoryHolds(v, 4, 4, 'glVertexAttrib4Nuiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glVertexAttrib4NuivEjPKj',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttrib4Nubv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib4Nubv(GLuint
    index, const GLubyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib4Nubv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 4 bytes: GL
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib4Nubv(GLuint index,
    #      const GLubyte *v)
    v = self._memoryOf(v, ctypes.c_ubyte, False)
    self._memoryHolds(v, 4, 1, 'glVertexAttrib4Nubv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glVertexAttrib4NubvEjPKh',
        index, v[0],
    )

  @overload(int, int, int, int, int)
  def glVertexAttrib4Nub(
      self,
      index: int,
      x: int,
      y: int,
      z: int,
      w: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib4Nub(GLuint
    index, GLubyte x, GLubyte y, GLubyte z, GLubyte w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib4Nub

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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib4Nub(GLuint index,
    #      GLubyte x, GLubyte y, GLubyte z, GLubyte w)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glVertexAttrib4NubEjhhhh',
        index, x, y, z, w,
    )

  @overload(int, object)
  def glVertexAttrib4Nsv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib4Nsv(GLuint
    index, const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib4Nsv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 4 shorts: GL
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib4Nsv(GLuint index, const
    #      GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self._memoryHolds(v, 4, 2, 'glVertexAttrib4Nsv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glVertexAttrib4NsvEjPKs',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttrib4Niv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib4Niv(GLuint
    index, const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib4Niv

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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib4Niv(GLuint index, const
    #      GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self._memoryHolds(v, 4, 4, 'glVertexAttrib4Niv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glVertexAttrib4NivEjPKi',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttrib4Nbv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib4Nbv(GLuint
    index, const GLbyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib4Nbv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 4 bytes: GL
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib4Nbv(GLuint index, const
    #      GLbyte *v)
    v = self._memoryOf(v, ctypes.c_byte, False)
    self._memoryHolds(v, 4, 1, 'glVertexAttrib4Nbv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glVertexAttrib4NbvEjPKa',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttrib3sv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib3sv(GLuint
    index, const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib3sv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 3 shorts: GL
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib3sv(GLuint index, const
    #      GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self._memoryHolds(v, 3, 2, 'glVertexAttrib3sv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glVertexAttrib3svEjPKs',
        index, v[0],
    )

  @overload(int, int, int, int)
  def glVertexAttrib3s(self, index: int, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib3s(GLuint
    index, GLshort x, GLshort y, GLshort z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib3s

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
    """
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib3s(GLuint index, GLshort
    #      x, GLshort y, GLshort z)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glVertexAttrib3sEjsss',
        index, x, y, z,
    )

  @overload(int, object)
  def glVertexAttrib3fv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib3fv(GLuint
    index, const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib3fv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib3fv(GLuint index, const
    #      GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self._memoryHolds(v, 3, 4, 'glVertexAttrib3fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glVertexAttrib3fvEjPKf',
        index, v[0],
    )

  @overload(int, float, float, float)
  def glVertexAttrib3f(
      self,
      index: int,
      x: float,
      y: float,
      z: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib3f(GLuint
    index, GLfloat x, GLfloat y, GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib3f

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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib3f(GLuint index, GLfloat
    #      x, GLfloat y, GLfloat z)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glVertexAttrib3fEjfff',
        index, x, y, z,
    )

  @overload(int, object)
  def glVertexAttrib3dv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib3dv(GLuint
    index, const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib3dv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 3 doubles: GL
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib3dv(GLuint index, const
    #      GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self._memoryHolds(v, 3, 8, 'glVertexAttrib3dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glVertexAttrib3dvEjPKd',
        index, v[0],
    )

  @overload(int, float, float, float)
  def glVertexAttrib3d(
      self,
      index: int,
      x: float,
      y: float,
      z: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib3d(GLuint
    index, GLdouble x, GLdouble y, GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib3d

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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib3d(GLuint index,
    #      GLdouble x, GLdouble y, GLdouble z)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glVertexAttrib3dEjddd',
        index, x, y, z,
    )

  @overload(int, object)
  def glVertexAttrib2sv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib2sv(GLuint
    index, const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib2sv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 2 shorts: GL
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib2sv(GLuint index, const
    #      GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self._memoryHolds(v, 2, 2, 'glVertexAttrib2sv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glVertexAttrib2svEjPKs',
        index, v[0],
    )

  @overload(int, int, int)
  def glVertexAttrib2s(self, index: int, x: int, y: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib2s(GLuint
    index, GLshort x, GLshort y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib2s

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib2s(GLuint index, GLshort
    #      x, GLshort y)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glVertexAttrib2sEjss',
        index, x, y,
    )

  @overload(int, object)
  def glVertexAttrib2fv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib2fv(GLuint
    index, const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib2fv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib2fv(GLuint index, const
    #      GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self._memoryHolds(v, 2, 4, 'glVertexAttrib2fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glVertexAttrib2fvEjPKf',
        index, v[0],
    )

  @overload(int, float, float)
  def glVertexAttrib2f(self, index: int, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib2f(GLuint
    index, GLfloat x, GLfloat y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib2f

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib2f(GLuint index, GLfloat
    #      x, GLfloat y)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glVertexAttrib2fEjff',
        index, x, y,
    )

  @overload(int, object)
  def glVertexAttrib2dv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib2dv(GLuint
    index, const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib2dv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 2 doubles: GL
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib2dv(GLuint index, const
    #      GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self._memoryHolds(v, 2, 8, 'glVertexAttrib2dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glVertexAttrib2dvEjPKd',
        index, v[0],
    )

  @overload(int, float, float)
  def glVertexAttrib2d(self, index: int, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib2d(GLuint
    index, GLdouble x, GLdouble y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib2d

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib2d(GLuint index,
    #      GLdouble x, GLdouble y)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glVertexAttrib2dEjdd',
        index, x, y,
    )

  @overload(int, object)
  def glVertexAttrib1sv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib1sv(GLuint
    index, const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib1sv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least one short: GL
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib1sv(GLuint index, const
    #      GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self._memoryHolds(v, 1, 2, 'glVertexAttrib1sv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glVertexAttrib1svEjPKs',
        index, v[0],
    )

  @overload(int, int)
  def glVertexAttrib1s(self, index: int, x: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib1s(GLuint
    index, GLshort x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib1s

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib1s(GLuint index, GLshort
    #      x)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glVertexAttrib1sEjs',
        index, x,
    )

  @overload(int, object)
  def glVertexAttrib1fv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib1fv(GLuint
    index, const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib1fv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib1fv(GLuint index, const
    #      GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self._memoryHolds(v, 1, 4, 'glVertexAttrib1fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glVertexAttrib1fvEjPKf',
        index, v[0],
    )

  @overload(int, float)
  def glVertexAttrib1f(self, index: int, x: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib1f(GLuint
    index, GLfloat x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib1f

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib1f(GLuint index, GLfloat
    #      x)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glVertexAttrib1fEjf',
        index, x,
    )

  @overload(int, object)
  def glVertexAttrib1dv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib1dv(GLuint
    index, const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib1dv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least one double: GL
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib1dv(GLuint index, const
    #      GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self._memoryHolds(v, 1, 8, 'glVertexAttrib1dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glVertexAttrib1dvEjPKd',
        index, v[0],
    )

  @overload(int, float)
  def glVertexAttrib1d(self, index: int, x: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttrib1d(GLuint
    index, GLdouble x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttrib1d

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glVertexAttrib1d(GLuint index,
    #      GLdouble x)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glVertexAttrib1dEjd',
        index, x,
    )

  @overload(int)
  def glValidateProgram(self, program: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glValidateProgram(GLuint
    program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glValidateProgram

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glValidateProgram(GLuint program)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glValidateProgramEj', program,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniformMatrix4fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniformMatrix4fv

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
    #  void QOpenGLFunctions_4_5_Core::glUniformMatrix4fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 16, 4, 'glUniformMatrix4fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glUniformMatrix4fvEiihPKf',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniformMatrix3fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniformMatrix3fv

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
    #  void QOpenGLFunctions_4_5_Core::glUniformMatrix3fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 9, 4, 'glUniformMatrix3fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glUniformMatrix3fvEiihPKf',
        location, count, transpose, value[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniformMatrix2fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniformMatrix2fv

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
    #  void QOpenGLFunctions_4_5_Core::glUniformMatrix2fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 4, 4, 'glUniformMatrix2fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glUniformMatrix2fvEiihPKf',
        location, count, transpose, value[0],
    )

  @overload(int, int, object)
  def glUniform4iv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform4iv(GLint location,
    GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform4iv

    Parameters
    ----------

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
    #  void QOpenGLFunctions_4_5_Core::glUniform4iv(GLint location, GLsizei
    #      count, const GLint *value)
    value = self._memoryOf(value, ctypes.c_int, False)
    self._memoryHolds(value, count * 4, 4, 'glUniform4iv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glUniform4ivEiiPKi',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform3iv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform3iv(GLint location,
    GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform3iv

    Parameters
    ----------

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
    #  void QOpenGLFunctions_4_5_Core::glUniform3iv(GLint location, GLsizei
    #      count, const GLint *value)
    value = self._memoryOf(value, ctypes.c_int, False)
    self._memoryHolds(value, count * 3, 4, 'glUniform3iv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glUniform3ivEiiPKi',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform2iv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform2iv(GLint location,
    GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform2iv

    Parameters
    ----------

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
    #  void QOpenGLFunctions_4_5_Core::glUniform2iv(GLint location, GLsizei
    #      count, const GLint *value)
    value = self._memoryOf(value, ctypes.c_int, False)
    self._memoryHolds(value, count * 2, 4, 'glUniform2iv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glUniform2ivEiiPKi',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform1iv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform1iv(GLint location,
    GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform1iv

    Parameters
    ----------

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
    #  void QOpenGLFunctions_4_5_Core::glUniform1iv(GLint location, GLsizei
    #      count, const GLint *value)
    value = self._memoryOf(value, ctypes.c_int, False)
    self._memoryHolds(value, count * 1, 4, 'glUniform1iv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glUniform1ivEiiPKi',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform4fv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform4fv(GLint location,
    GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform4fv

    Parameters
    ----------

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
    #  void QOpenGLFunctions_4_5_Core::glUniform4fv(GLint location, GLsizei
    #      count, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 4, 4, 'glUniform4fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glUniform4fvEiiPKf',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform3fv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform3fv(GLint location,
    GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform3fv

    Parameters
    ----------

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
    #  void QOpenGLFunctions_4_5_Core::glUniform3fv(GLint location, GLsizei
    #      count, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 3, 4, 'glUniform3fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glUniform3fvEiiPKf',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform2fv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform2fv(GLint location,
    GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform2fv

    Parameters
    ----------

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
    #  void QOpenGLFunctions_4_5_Core::glUniform2fv(GLint location, GLsizei
    #      count, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 2, 4, 'glUniform2fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glUniform2fvEiiPKf',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform1fv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform1fv(GLint location,
    GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform1fv

    Parameters
    ----------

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
    #  void QOpenGLFunctions_4_5_Core::glUniform1fv(GLint location, GLsizei
    #      count, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 1, 4, 'glUniform1fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glUniform1fvEiiPKf',
        location, count, value[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform4i(GLint location,
    GLint v0, GLint v1, GLint v2, GLint v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform4i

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
    #  void QOpenGLFunctions_4_5_Core::glUniform4i(GLint location, GLint v0,
    #      GLint v1, GLint v2, GLint v3)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glUniform4iEiiiii',
        location, v0, v1, v2, v3,
    )

  @overload(int, int, int, int)
  def glUniform3i(self, location: int, v0: int, v1: int, v2: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform3i(GLint location,
    GLint v0, GLint v1, GLint v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform3i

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
    #  void QOpenGLFunctions_4_5_Core::glUniform3i(GLint location, GLint v0,
    #      GLint v1, GLint v2)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glUniform3iEiiii',
        location, v0, v1, v2,
    )

  @overload(int, int, int)
  def glUniform2i(self, location: int, v0: int, v1: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform2i(GLint location,
    GLint v0, GLint v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform2i

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.

    v1 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glUniform2i(GLint location, GLint v0,
    #      GLint v1)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glUniform2iEiii',
        location, v0, v1,
    )

  @overload(int, int)
  def glUniform1i(self, location: int, v0: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform1i(GLint location,
    GLint v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform1i

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glUniform1i(GLint location, GLint v0)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glUniform1iEii', location, v0,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform4f(GLint location,
    GLfloat v0, GLfloat v1, GLfloat v2, GLfloat v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform4f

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
    #  void QOpenGLFunctions_4_5_Core::glUniform4f(GLint location, GLfloat
    #      v0, GLfloat v1, GLfloat v2, GLfloat v3)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glUniform4fEiffff',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform3f(GLint location,
    GLfloat v0, GLfloat v1, GLfloat v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform3f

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
    #  void QOpenGLFunctions_4_5_Core::glUniform3f(GLint location, GLfloat
    #      v0, GLfloat v1, GLfloat v2)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glUniform3fEifff',
        location, v0, v1, v2,
    )

  @overload(int, float, float)
  def glUniform2f(self, location: int, v0: float, v1: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform2f(GLint location,
    GLfloat v0, GLfloat v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform2f

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : float
      Passed on as it is.

    v1 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glUniform2f(GLint location, GLfloat
    #      v0, GLfloat v1)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glUniform2fEiff',
        location, v0, v1,
    )

  @overload(int, float)
  def glUniform1f(self, location: int, v0: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform1f(GLint location,
    GLfloat v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform1f

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glUniform1f(GLint location, GLfloat
    #      v0)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glUniform1fEif', location, v0,
    )

  @overload(int)
  def glUseProgram(self, program: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUseProgram(GLuint
    program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUseProgram

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glUseProgram(GLuint program)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glUseProgramEj', program,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glShaderSource(GLuint shader,
    GLsizei count, const GLchar *const *string, const GLint *length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glShaderSource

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
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions_4_5_Core::glShaderSource(GLuint shader, GLsizei
    #      count, const GLchar *const *string, const GLint *length)
    string = self._memoryOf(string, ctypes.c_char_p, False)
    length = self._memoryOf(length, ctypes.c_int, False)
    self._memoryHolds(length, count, 4, 'glShaderSource', True)
    self._glTextsFit(string, count, length, 'glShaderSource')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core14glShaderSourceEjiPKPKcPKi',
        shader, count, string[0], length[0],
    )

  @overload(int)
  def glLinkProgram(self, program: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glLinkProgram(GLuint
    program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glLinkProgram

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glLinkProgram(GLuint program)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glLinkProgramEj', program,
    )

  @overload(int)
  def glIsShader(self, shader: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_5_Core::glIsShader(GLuint
    shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glIsShader

    Parameters
    ----------

    shader : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Core::glIsShader(GLuint shader)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core10glIsShaderEj', shader,
    )

  @overload(int)
  def glIsProgram(self, program: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_5_Core::glIsProgram(GLuint
    program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glIsProgram

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Core::glIsProgram(GLuint program)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glIsProgramEj', program,
    )

  @overload(int, int, object)
  def glGetVertexAttribPointerv(
      self,
      index: int,
      pname: int,
      pointer: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetVertexAttribPointerv(GLuint index, GLenum
    pname, void **pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetVertexAttribPointerv(GLuint
    #      index, GLenum pname, void **pointer)
    pointer = self._memoryOf(pointer, ctypes.c_void_p, True)
    self._memoryHolds(
        pointer, 1, ctypes.sizeof(ctypes.c_void_p),
        'glGetVertexAttribPointerv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glGetVertexAttribPointervEjj'
        'PPv',
        index, pname, pointer[0],
    )

  @overload(int, int, object)
  def glGetVertexAttribiv(
      self,
      index: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetVertexAttribiv(GLuint
    index, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetVertexAttribiv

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
    #  void QOpenGLFunctions_4_5_Core::glGetVertexAttribiv(GLuint index,
    #      GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('vertexattrib', pname), 4,
        'glGetVertexAttribiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glGetVertexAttribivEjjPi',
        index, pname, params[0],
    )

  @overload(int, int, object)
  def glGetVertexAttribfv(
      self,
      index: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetVertexAttribfv(GLuint
    index, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetVertexAttribfv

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
    #  void QOpenGLFunctions_4_5_Core::glGetVertexAttribfv(GLuint index,
    #      GLenum pname, GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, True)
    self._memoryHolds(
        params, self._glCount('vertexattrib', pname), 4,
        'glGetVertexAttribfv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glGetVertexAttribfvEjjPf',
        index, pname, params[0],
    )

  @overload(int, int, object)
  def glGetVertexAttribdv(
      self,
      index: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetVertexAttribdv(GLuint
    index, GLenum pname, GLdouble *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetVertexAttribdv

    Parameters
    ----------

    index : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      doubles as GL takes for the value of 'pname' (measured for each value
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
    #  void QOpenGLFunctions_4_5_Core::glGetVertexAttribdv(GLuint index,
    #      GLenum pname, GLdouble *params)
    params = self._memoryOf(params, ctypes.c_double, True)
    self._memoryHolds(
        params, self._glCount('vertexattrib', pname), 8,
        'glGetVertexAttribdv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glGetVertexAttribdvEjjPd',
        index, pname, params[0],
    )

  @overload(int, int, object)
  def glGetUniformiv(
      self,
      program: int,
      location: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetUniformiv(GLuint
    program, GLint location, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetUniformiv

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
    #  void QOpenGLFunctions_4_5_Core::glGetUniformiv(GLuint program, GLint
    #      location, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glUniformCount(program, location), 4, 'glGetUniformiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core14glGetUniformivEjiPi',
        program, location, params[0],
    )

  @overload(int, int, object)
  def glGetUniformfv(
      self,
      program: int,
      location: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetUniformfv(GLuint
    program, GLint location, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetUniformfv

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
    #  void QOpenGLFunctions_4_5_Core::glGetUniformfv(GLuint program, GLint
    #      location, GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, True)
    self._memoryHolds(
        params, self._glUniformCount(program, location), 4, 'glGetUniformfv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core14glGetUniformfvEjiPf',
        program, location, params[0],
    )

  @overload(int, object)
  def glGetUniformLocation(self, program: int, name: object) -> int:
    """
    Calls Qt's 'GLint QOpenGLFunctions_4_5_Core::glGetUniformLocation(GLuint
    program, const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  GLint QOpenGLFunctions_4_5_Core::glGetUniformLocation(GLuint program,
    #      const GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    self._glTextFits(name, None, 'glGetUniformLocation')
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glGetUniformLocationEjPKc',
        program, name[0],
    )

  @overload(int, int, object)
  def glGetShaderSource(
      self,
      shader: int,
      bufSize: int,
      source: object,
  ) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetShaderSource(GLuint
    shader, GLsizei bufSize, GLsizei *length, GLchar *source)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetShaderSource

    Parameters
    ----------

    shader : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    source : object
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
    #  void QOpenGLFunctions_4_5_Core::glGetShaderSource(GLuint shader,
    #      GLsizei bufSize, GLsizei *length, GLchar *source)
    source = self._memoryOf(source, ctypes.c_char, True)
    self._memoryHolds(source, bufSize, 1, 'glGetShaderSource')
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glGetShaderSourceEjiPiPc',
        shader, bufSize, ctypes.addressof(length), source[0],
    )
    return length.value

  @overload(int, int, object)
  def glGetShaderInfoLog(
      self,
      shader: int,
      bufSize: int,
      infoLog: object,
  ) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetShaderInfoLog(GLuint
    shader, GLsizei bufSize, GLsizei *length, GLchar *infoLog)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetShaderInfoLog

    Parameters
    ----------

    shader : int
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
    #  void QOpenGLFunctions_4_5_Core::glGetShaderInfoLog(GLuint shader,
    #      GLsizei bufSize, GLsizei *length, GLchar *infoLog)
    infoLog = self._memoryOf(infoLog, ctypes.c_char, True)
    self._memoryHolds(infoLog, bufSize, 1, 'glGetShaderInfoLog')
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glGetShaderInfoLogEjiPiPc',
        shader, bufSize, ctypes.addressof(length), infoLog[0],
    )
    return length.value

  @overload(int, int, object)
  def glGetShaderiv(self, shader: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetShaderiv(GLuint shader,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetShaderiv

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
    #  void QOpenGLFunctions_4_5_Core::glGetShaderiv(GLuint shader, GLenum
    #      pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('shader', pname), 4, 'glGetShaderiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glGetShaderivEjjPi',
        shader, pname, params[0],
    )

  @overload(int, int, object)
  def glGetProgramInfoLog(
      self,
      program: int,
      bufSize: int,
      infoLog: object,
  ) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetProgramInfoLog(GLuint
    program, GLsizei bufSize, GLsizei *length, GLchar *infoLog)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetProgramInfoLog

    Parameters
    ----------

    program : int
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
    #  void QOpenGLFunctions_4_5_Core::glGetProgramInfoLog(GLuint program,
    #      GLsizei bufSize, GLsizei *length, GLchar *infoLog)
    infoLog = self._memoryOf(infoLog, ctypes.c_char, True)
    self._memoryHolds(infoLog, bufSize, 1, 'glGetProgramInfoLog')
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glGetProgramInfoLogEjiPiPc',
        program, bufSize, ctypes.addressof(length), infoLog[0],
    )
    return length.value

  @overload(int, int, object)
  def glGetProgramiv(self, program: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetProgramiv(GLuint
    program, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetProgramiv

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
    #  void QOpenGLFunctions_4_5_Core::glGetProgramiv(GLuint program, GLenum
    #      pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('program', pname), 4, 'glGetProgramiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core14glGetProgramivEjjPi',
        program, pname, params[0],
    )

  @overload(int, object)
  def glGetAttribLocation(self, program: int, name: object) -> int:
    """
    Calls Qt's 'GLint QOpenGLFunctions_4_5_Core::glGetAttribLocation(GLuint
    program, const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetAttribLocation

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
    #  GLint QOpenGLFunctions_4_5_Core::glGetAttribLocation(GLuint program,
    #      const GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    self._glTextFits(name, None, 'glGetAttribLocation')
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glGetAttribLocationEjPKc',
        program, name[0],
    )

  @overload(int, int, object)
  def glGetAttachedShaders(
      self,
      program: int,
      maxCount: int,
      shaders: object,
  ) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetAttachedShaders(GLuint
    program, GLsizei maxCount, GLsizei *count, GLuint *shaders)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    maxCount : int
      Passed on as it is.

    shaders : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'maxCount' unsigned ints: GL writes up to so many there without a look,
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
    #  void QOpenGLFunctions_4_5_Core::glGetAttachedShaders(GLuint program,
    #      GLsizei maxCount, GLsizei *count, GLuint *shaders)
    shaders = self._memoryOf(shaders, ctypes.c_uint, True)
    self._memoryHolds(shaders, maxCount, 4, 'glGetAttachedShaders')
    count = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glGetAttachedShadersEjiPiPj',
        program, maxCount, ctypes.addressof(count), shaders[0],
    )
    return count.value

  @overload(int, int, int, object)
  def glGetActiveUniform(
      self,
      program: int,
      index: int,
      bufSize: int,
      name: object,
  ) -> Tuple[int, int, int]:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetActiveUniform(GLuint
    program, GLuint index, GLsizei bufSize, GLsizei *length, GLint *size,
    GLenum *type, GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetActiveUniform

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
    #  void QOpenGLFunctions_4_5_Core::glGetActiveUniform(GLuint program,
    #      GLuint index, GLsizei bufSize, GLsizei *length, GLint *size,
    #      GLenum *type, GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, True)
    self._memoryHolds(name, bufSize, 1, 'glGetActiveUniform')
    length = ctypes.c_int()
    size = ctypes.c_int()
    type = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glGetActiveUniformEjjiPiS0_P'
        'jPc',
        program, index, bufSize, ctypes.addressof(length),
        ctypes.addressof(size), ctypes.addressof(type), name[0],
    )
    return length.value, size.value, type.value

  @overload(int, int, int, object)
  def glGetActiveAttrib(
      self,
      program: int,
      index: int,
      bufSize: int,
      name: object,
  ) -> Tuple[int, int, int]:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetActiveAttrib(GLuint
    program, GLuint index, GLsizei bufSize, GLsizei *length, GLint *size,
    GLenum *type, GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetActiveAttrib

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
    #  void QOpenGLFunctions_4_5_Core::glGetActiveAttrib(GLuint program,
    #      GLuint index, GLsizei bufSize, GLsizei *length, GLint *size,
    #      GLenum *type, GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, True)
    self._memoryHolds(name, bufSize, 1, 'glGetActiveAttrib')
    length = ctypes.c_int()
    size = ctypes.c_int()
    type = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glGetActiveAttribEjjiPiS0_Pj'
        'Pc',
        program, index, bufSize, ctypes.addressof(length),
        ctypes.addressof(size), ctypes.addressof(type), name[0],
    )
    return length.value, size.value, type.value

  @overload(int)
  def glEnableVertexAttribArray(self, index: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glEnableVertexAttribArray(GLuint index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glEnableVertexAttribArray(GLuint
    #      index)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glEnableVertexAttribArrayEj',
        index,
    )

  @overload(int)
  def glDisableVertexAttribArray(self, index: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glDisableVertexAttribArray(GLuint index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glDisableVertexAttribArray(GLuint
    #      index)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core26glDisableVertexAttribArrayEj',
        index,
    )

  @overload(int, int)
  def glDetachShader(self, program: int, shader: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDetachShader(GLuint
    program, GLuint shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glDetachShader

    Parameters
    ----------

    program : int
      Passed on as it is.

    shader : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glDetachShader(GLuint program, GLuint
    #      shader)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core14glDetachShaderEjj',
        program, shader,
    )

  @overload(int)
  def glDeleteShader(self, shader: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDeleteShader(GLuint
    shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glDeleteShader

    Parameters
    ----------

    shader : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glDeleteShader(GLuint shader)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core14glDeleteShaderEj', shader,
    )

  @overload(int)
  def glDeleteProgram(self, program: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDeleteProgram(GLuint
    program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glDeleteProgram

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glDeleteProgram(GLuint program)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glDeleteProgramEj', program,
    )

  @overload(int)
  def glCreateShader(self, type: int) -> int:
    """
    Calls Qt's 'GLuint QOpenGLFunctions_4_5_Core::glCreateShader(GLenum
    type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glCreateShader

    Parameters
    ----------

    type : int
      Passed on as it is.
    """
    #  GLuint QOpenGLFunctions_4_5_Core::glCreateShader(GLenum type)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core14glCreateShaderEj', type,
    )

  def glCreateProgram(self) -> int:
    """
    Calls Qt's 'GLuint QOpenGLFunctions_4_5_Core::glCreateProgram()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glCreateProgram
    """
    #  GLuint QOpenGLFunctions_4_5_Core::glCreateProgram()
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glCreateProgramEv',
    )

  @overload(int)
  def glCompileShader(self, shader: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glCompileShader(GLuint
    shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glCompileShader

    Parameters
    ----------

    shader : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glCompileShader(GLuint shader)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glCompileShaderEj', shader,
    )

  @overload(int, int, object)
  def glBindAttribLocation(
      self,
      program: int,
      index: int,
      name: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBindAttribLocation(GLuint
    program, GLuint index, const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    index : int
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
    #  void QOpenGLFunctions_4_5_Core::glBindAttribLocation(GLuint program,
    #      GLuint index, const GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    self._glTextFits(name, None, 'glBindAttribLocation')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glBindAttribLocationEjjPKc',
        program, index, name[0],
    )

  @overload(int, int)
  def glAttachShader(self, program: int, shader: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glAttachShader(GLuint
    program, GLuint shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glAttachShader

    Parameters
    ----------

    program : int
      Passed on as it is.

    shader : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glAttachShader(GLuint program, GLuint
    #      shader)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core14glAttachShaderEjj',
        program, shader,
    )

  @overload(int, int)
  def glStencilMaskSeparate(self, face: int, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glStencilMaskSeparate(GLenum
    face, GLuint mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    face : int
      Passed on as it is.

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glStencilMaskSeparate(GLenum face,
    #      GLuint mask)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core21glStencilMaskSeparateEjj',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glStencilFuncSeparate(GLenum
    face, GLenum func, GLint ref, GLuint mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glStencilFuncSeparate(GLenum face,
    #      GLenum func, GLint ref, GLuint mask)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core21glStencilFuncSeparateEjjij',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glStencilOpSeparate(GLenum
    face, GLenum sfail, GLenum dpfail, GLenum dppass)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glStencilOpSeparate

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
    #  void QOpenGLFunctions_4_5_Core::glStencilOpSeparate(GLenum face,
    #      GLenum sfail, GLenum dpfail, GLenum dppass)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glStencilOpSeparateEjjjj',
        face, sfail, dpfail, dppass,
    )

  @overload(int, object)
  def glDrawBuffers(self, n: int, bufs: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDrawBuffers(GLsizei n,
    const GLenum *bufs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glDrawBuffers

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
    #  void QOpenGLFunctions_4_5_Core::glDrawBuffers(GLsizei n, const GLenum
    #      *bufs)
    bufs = self._memoryOf(bufs, ctypes.c_uint, False)
    self._memoryHolds(bufs, n, 4, 'glDrawBuffers')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glDrawBuffersEiPKj',
        n, bufs[0],
    )

  @overload(int, int)
  def glBlendEquationSeparate(self, modeRGB: int, modeAlpha: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glBlendEquationSeparate(GLenum modeRGB, GLenum
    modeAlpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    modeRGB : int
      Passed on as it is.

    modeAlpha : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glBlendEquationSeparate(GLenum
    #      modeRGB, GLenum modeAlpha)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core23glBlendEquationSeparateEjj',
        modeRGB, modeAlpha,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniformMatrix4x3fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glUniformMatrix4x3fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 12, 4, 'glUniformMatrix4x3fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glUniformMatrix4x3fvEiihPKf',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniformMatrix3x4fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glUniformMatrix3x4fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 12, 4, 'glUniformMatrix3x4fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glUniformMatrix3x4fvEiihPKf',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniformMatrix4x2fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glUniformMatrix4x2fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 8, 4, 'glUniformMatrix4x2fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glUniformMatrix4x2fvEiihPKf',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniformMatrix2x4fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glUniformMatrix2x4fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 8, 4, 'glUniformMatrix2x4fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glUniformMatrix2x4fvEiihPKf',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniformMatrix3x2fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glUniformMatrix3x2fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 6, 4, 'glUniformMatrix3x2fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glUniformMatrix3x2fvEiihPKf',
        location, count, transpose, value[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniformMatrix2x3fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glUniformMatrix2x3fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 6, 4, 'glUniformMatrix2x3fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glUniformMatrix2x3fvEiihPKf',
        location, count, transpose, value[0],
    )

  @overload(int)
  def glIsVertexArray(self, array: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_5_Core::glIsVertexArray(GLuint
    array)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glIsVertexArray

    Parameters
    ----------

    array : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Core::glIsVertexArray(GLuint array)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glIsVertexArrayEj', array,
    )

  @overload(int, object)
  def glGenVertexArrays(self, n: int, arrays: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGenVertexArrays(GLsizei n,
    GLuint *arrays)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGenVertexArrays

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
    #  void QOpenGLFunctions_4_5_Core::glGenVertexArrays(GLsizei n, GLuint
    #      *arrays)
    arrays = self._memoryOf(arrays, ctypes.c_uint, True)
    self._memoryHolds(arrays, n, 4, 'glGenVertexArrays')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glGenVertexArraysEiPj',
        n, arrays[0],
    )

  @overload(int, object)
  def glDeleteVertexArrays(self, n: int, arrays: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDeleteVertexArrays(GLsizei
    n, const GLuint *arrays)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glDeleteVertexArrays(GLsizei n, const
    #      GLuint *arrays)
    arrays = self._memoryOf(arrays, ctypes.c_uint, False)
    self._memoryHolds(arrays, n, 4, 'glDeleteVertexArrays')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glDeleteVertexArraysEiPKj',
        n, arrays[0],
    )

  @overload(int)
  def glBindVertexArray(self, array: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBindVertexArray(GLuint
    array)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBindVertexArray

    Parameters
    ----------

    array : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glBindVertexArray(GLuint array)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glBindVertexArrayEj', array,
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
    QOpenGLFunctions_4_5_Core::glFlushMappedBufferRange(GLenum target,
    GLintptr offset, GLsizeiptr length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    offset : int
      Passed on as it is.

    length : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glFlushMappedBufferRange(GLenum
    #      target, GLintptr offset, GLsizeiptr length)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core24glFlushMappedBufferRangeEjll',
        target, offset, length,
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
    Calls Qt's 'void *QOpenGLFunctions_4_5_Core::glMapBufferRange(GLenum
    target, GLintptr offset, GLsizeiptr length, GLbitfield access)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glMapBufferRange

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
    #  void *QOpenGLFunctions_4_5_Core::glMapBufferRange(GLenum target,
    #      GLintptr offset, GLsizeiptr length, GLbitfield access)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glMapBufferRangeEjllj',
        target, offset, length, access,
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
    QOpenGLFunctions_4_5_Core::glFramebufferTextureLayer(GLenum target,
    GLenum attachment, GLuint texture, GLint level, GLint layer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glFramebufferTextureLayer(GLenum
    #      target, GLenum attachment, GLuint texture, GLint level, GLint
    #      layer)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glFramebufferTextureLayerEjj'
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
    QOpenGLFunctions_4_5_Core::glRenderbufferStorageMultisample(GLenum
    target, GLsizei samples, GLenum internalformat, GLsizei width, GLsizei
    height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #      QOpenGLFunctions_4_5_Core::glRenderbufferStorageMultisample(GLenum
    #      target, GLsizei samples, GLenum internalformat, GLsizei width,
    #      GLsizei height)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core32glRenderbufferStorageMultisa'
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBlitFramebuffer(GLint
    srcX0, GLint srcY0, GLint srcX1, GLint srcY1, GLint dstX0, GLint dstY0,
    GLint dstX1, GLint dstY1, GLbitfield mask, GLenum filter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBlitFramebuffer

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
    #  void QOpenGLFunctions_4_5_Core::glBlitFramebuffer(GLint srcX0, GLint
    #      srcY0, GLint srcX1, GLint srcY1, GLint dstX0, GLint dstY0, GLint
    #      dstX1, GLint dstY1, GLbitfield mask, GLenum filter)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glBlitFramebufferEiiiiiiiijj',
        srcX0, srcY0, srcX1, srcY1, dstX0, dstY0, dstX1, dstY1, mask, filter,
    )

  @overload(int)
  def glGenerateMipmap(self, target: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGenerateMipmap(GLenum
    target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGenerateMipmap

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glGenerateMipmap(GLenum target)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glGenerateMipmapEj', target,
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
    QOpenGLFunctions_4_5_Core::glGetFramebufferAttachmentParameteriv(GLenum
    target, GLenum attachment, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetFramebufferAttachmentParameteriv(
    #      GLenum target, GLenum attachment, GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('attachment', pname), 4,
        'glGetFramebufferAttachmentParameteriv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core37glGetFramebufferAttachmentPa'
        'rameterivEjjjPi',
        target, attachment, pname, params[0],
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glFramebufferRenderbuffer(GLenum target,
    GLenum attachment, GLenum renderbuffertarget, GLuint renderbuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glFramebufferRenderbuffer(GLenum
    #      target, GLenum attachment, GLenum renderbuffertarget, GLuint
    #      renderbuffer)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glFramebufferRenderbufferEjj'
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glFramebufferTexture3D(GLenum
    target, GLenum attachment, GLenum textarget, GLuint texture, GLint level,
    GLint zoffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glFramebufferTexture3D(GLenum target,
    #      GLenum attachment, GLenum textarget, GLuint texture, GLint level,
    #      GLint zoffset)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core22glFramebufferTexture3DEjjjji'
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glFramebufferTexture2D(GLenum
    target, GLenum attachment, GLenum textarget, GLuint texture, GLint
    level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glFramebufferTexture2D(GLenum target,
    #      GLenum attachment, GLenum textarget, GLuint texture, GLint level)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core22glFramebufferTexture2DEjjjji',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glFramebufferTexture1D(GLenum
    target, GLenum attachment, GLenum textarget, GLuint texture, GLint
    level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glFramebufferTexture1D(GLenum target,
    #      GLenum attachment, GLenum textarget, GLuint texture, GLint level)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core22glFramebufferTexture1DEjjjji',
        target, attachment, textarget, texture, level,
    )

  @overload(int)
  def glCheckFramebufferStatus(self, target: int) -> int:
    """
    Calls Qt's 'GLenum
    QOpenGLFunctions_4_5_Core::glCheckFramebufferStatus(GLenum target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  GLenum QOpenGLFunctions_4_5_Core::glCheckFramebufferStatus(GLenum
    #      target)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core24glCheckFramebufferStatusEj',
        target,
    )

  @overload(int, object)
  def glGenFramebuffers(self, n: int, framebuffers: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGenFramebuffers(GLsizei n,
    GLuint *framebuffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGenFramebuffers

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
    #  void QOpenGLFunctions_4_5_Core::glGenFramebuffers(GLsizei n, GLuint
    #      *framebuffers)
    framebuffers = self._memoryOf(framebuffers, ctypes.c_uint, True)
    self._memoryHolds(framebuffers, n, 4, 'glGenFramebuffers')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glGenFramebuffersEiPj',
        n, framebuffers[0],
    )

  @overload(int, object)
  def glDeleteFramebuffers(self, n: int, framebuffers: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDeleteFramebuffers(GLsizei
    n, const GLuint *framebuffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glDeleteFramebuffers(GLsizei n, const
    #      GLuint *framebuffers)
    framebuffers = self._memoryOf(framebuffers, ctypes.c_uint, False)
    self._memoryHolds(framebuffers, n, 4, 'glDeleteFramebuffers')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glDeleteFramebuffersEiPKj',
        n, framebuffers[0],
    )

  @overload(int, int)
  def glBindFramebuffer(self, target: int, framebuffer: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBindFramebuffer(GLenum
    target, GLuint framebuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBindFramebuffer

    Parameters
    ----------

    target : int
      Passed on as it is.

    framebuffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glBindFramebuffer(GLenum target,
    #      GLuint framebuffer)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glBindFramebufferEjj',
        target, framebuffer,
    )

  @overload(int)
  def glIsFramebuffer(self, framebuffer: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_5_Core::glIsFramebuffer(GLuint
    framebuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glIsFramebuffer

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Core::glIsFramebuffer(GLuint
    #      framebuffer)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glIsFramebufferEj',
        framebuffer,
    )

  @overload(int, int, object)
  def glGetRenderbufferParameteriv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetRenderbufferParameteriv(GLenum target,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetRenderbufferParameteriv(GLenum
    #      target, GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('renderbuffer', pname), 4,
        'glGetRenderbufferParameteriv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core28glGetRenderbufferParameteriv'
        'EjjPi',
        target, pname, params[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glRenderbufferStorage(GLenum
    target, GLenum internalformat, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glRenderbufferStorage(GLenum target,
    #      GLenum internalformat, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core21glRenderbufferStorageEjjii',
        target, internalformat, width, height,
    )

  @overload(int, object)
  def glGenRenderbuffers(self, n: int, renderbuffers: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGenRenderbuffers(GLsizei n,
    GLuint *renderbuffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGenRenderbuffers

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
    #  void QOpenGLFunctions_4_5_Core::glGenRenderbuffers(GLsizei n, GLuint
    #      *renderbuffers)
    renderbuffers = self._memoryOf(renderbuffers, ctypes.c_uint, True)
    self._memoryHolds(renderbuffers, n, 4, 'glGenRenderbuffers')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glGenRenderbuffersEiPj',
        n, renderbuffers[0],
    )

  @overload(int, object)
  def glDeleteRenderbuffers(self, n: int, renderbuffers: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDeleteRenderbuffers(GLsizei
    n, const GLuint *renderbuffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glDeleteRenderbuffers(GLsizei n, const
    #      GLuint *renderbuffers)
    renderbuffers = self._memoryOf(renderbuffers, ctypes.c_uint, False)
    self._memoryHolds(renderbuffers, n, 4, 'glDeleteRenderbuffers')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core21glDeleteRenderbuffersEiPKj',
        n, renderbuffers[0],
    )

  @overload(int, int)
  def glBindRenderbuffer(self, target: int, renderbuffer: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBindRenderbuffer(GLenum
    target, GLuint renderbuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBindRenderbuffer

    Parameters
    ----------

    target : int
      Passed on as it is.

    renderbuffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glBindRenderbuffer(GLenum target,
    #      GLuint renderbuffer)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glBindRenderbufferEjj',
        target, renderbuffer,
    )

  @overload(int)
  def glIsRenderbuffer(self, renderbuffer: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_5_Core::glIsRenderbuffer(GLuint
    renderbuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glIsRenderbuffer

    Parameters
    ----------

    renderbuffer : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Core::glIsRenderbuffer(GLuint
    #      renderbuffer)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glIsRenderbufferEj',
        renderbuffer,
    )

  @overload(int, int)
  def glGetStringi(self, name: int, index: int) -> Optional[str]:
    """
    Calls Qt's 'const GLubyte *QOpenGLFunctions_4_5_Core::glGetStringi(GLenum
    name, GLuint index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetStringi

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
    #  const GLubyte *QOpenGLFunctions_4_5_Core::glGetStringi(GLenum name,
    #      GLuint index)
    address = self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glGetStringiEjj', name, index,
    )
    return self._textAt(address)

  @overload(int, int, float, int)
  def glClearBufferfi(
      self,
      buffer: int,
      drawbuffer: int,
      depth: float,
      stencil: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glClearBufferfi(GLenum
    buffer, GLint drawbuffer, GLfloat depth, GLint stencil)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glClearBufferfi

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
    #  void QOpenGLFunctions_4_5_Core::glClearBufferfi(GLenum buffer, GLint
    #      drawbuffer, GLfloat depth, GLint stencil)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glClearBufferfiEjifi',
        buffer, drawbuffer, depth, stencil,
    )

  @overload(int, int, object)
  def glClearBufferfv(
      self,
      buffer: int,
      drawbuffer: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glClearBufferfv(GLenum
    buffer, GLint drawbuffer, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glClearBufferfv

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
    #  void QOpenGLFunctions_4_5_Core::glClearBufferfv(GLenum buffer, GLint
    #      drawbuffer, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(
        value, self._glCount('clearbuffer', buffer), 4, 'glClearBufferfv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glClearBufferfvEjiPKf',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glClearBufferuiv(GLenum
    buffer, GLint drawbuffer, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glClearBufferuiv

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
    #  void QOpenGLFunctions_4_5_Core::glClearBufferuiv(GLenum buffer, GLint
    #      drawbuffer, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self._memoryHolds(
        value, self._glCount('clearbuffer', buffer), 4, 'glClearBufferuiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glClearBufferuivEjiPKj',
        buffer, drawbuffer, value[0],
    )

  @overload(int, int, object)
  def glClearBufferiv(
      self,
      buffer: int,
      drawbuffer: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glClearBufferiv(GLenum
    buffer, GLint drawbuffer, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glClearBufferiv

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
    #  void QOpenGLFunctions_4_5_Core::glClearBufferiv(GLenum buffer, GLint
    #      drawbuffer, const GLint *value)
    value = self._memoryOf(value, ctypes.c_int, False)
    self._memoryHolds(
        value, self._glCount('clearbuffer', buffer), 4, 'glClearBufferiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glClearBufferivEjiPKi',
        buffer, drawbuffer, value[0],
    )

  @overload(int, int, object)
  def glGetTexParameterIuiv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetTexParameterIuiv(GLenum
    target, GLenum pname, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetTexParameterIuiv(GLenum target,
    #      GLenum pname, GLuint *params)
    params = self._memoryOf(params, ctypes.c_uint, True)
    self._memoryHolds(
        params, self._glCount('texparameter', pname), 4,
        'glGetTexParameterIuiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core21glGetTexParameterIuivEjjPj',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetTexParameterIiv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetTexParameterIiv(GLenum target,
    #      GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('texparameter', pname), 4,
        'glGetTexParameterIiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glGetTexParameterIivEjjPi',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTexParameterIuiv(GLenum
    target, GLenum pname, const GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTexParameterIuiv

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
    #  void QOpenGLFunctions_4_5_Core::glTexParameterIuiv(GLenum target,
    #      GLenum pname, const GLuint *params)
    params = self._memoryOf(params, ctypes.c_uint, False)
    self._memoryHolds(
        params, self._glCount('texparameter', pname), 4,
        'glTexParameterIuiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glTexParameterIuivEjjPKj',
        target, pname, params[0],
    )

  @overload(int, int, object)
  def glTexParameterIiv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTexParameterIiv(GLenum
    target, GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTexParameterIiv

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
    #  void QOpenGLFunctions_4_5_Core::glTexParameterIiv(GLenum target,
    #      GLenum pname, const GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self._memoryHolds(
        params, self._glCount('texparameter', pname), 4, 'glTexParameterIiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glTexParameterIivEjjPKi',
        target, pname, params[0],
    )

  @overload(int, int, object)
  def glUniform4uiv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform4uiv(GLint location,
    GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform4uiv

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
    #  void QOpenGLFunctions_4_5_Core::glUniform4uiv(GLint location, GLsizei
    #      count, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self._memoryHolds(value, count * 4, 4, 'glUniform4uiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glUniform4uivEiiPKj',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform3uiv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform3uiv(GLint location,
    GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform3uiv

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
    #  void QOpenGLFunctions_4_5_Core::glUniform3uiv(GLint location, GLsizei
    #      count, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self._memoryHolds(value, count * 3, 4, 'glUniform3uiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glUniform3uivEiiPKj',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform2uiv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform2uiv(GLint location,
    GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform2uiv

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
    #  void QOpenGLFunctions_4_5_Core::glUniform2uiv(GLint location, GLsizei
    #      count, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self._memoryHolds(value, count * 2, 4, 'glUniform2uiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glUniform2uivEiiPKj',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform1uiv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform1uiv(GLint location,
    GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform1uiv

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
    #  void QOpenGLFunctions_4_5_Core::glUniform1uiv(GLint location, GLsizei
    #      count, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self._memoryHolds(value, count * 1, 4, 'glUniform1uiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glUniform1uivEiiPKj',
        location, count, value[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform4ui(GLint location,
    GLuint v0, GLuint v1, GLuint v2, GLuint v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform4ui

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
    #  void QOpenGLFunctions_4_5_Core::glUniform4ui(GLint location, GLuint
    #      v0, GLuint v1, GLuint v2, GLuint v3)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glUniform4uiEijjjj',
        location, v0, v1, v2, v3,
    )

  @overload(int, int, int, int)
  def glUniform3ui(self, location: int, v0: int, v1: int, v2: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform3ui(GLint location,
    GLuint v0, GLuint v1, GLuint v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform3ui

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
    #  void QOpenGLFunctions_4_5_Core::glUniform3ui(GLint location, GLuint
    #      v0, GLuint v1, GLuint v2)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glUniform3uiEijjj',
        location, v0, v1, v2,
    )

  @overload(int, int, int)
  def glUniform2ui(self, location: int, v0: int, v1: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform2ui(GLint location,
    GLuint v0, GLuint v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform2ui

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.

    v1 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glUniform2ui(GLint location, GLuint
    #      v0, GLuint v1)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glUniform2uiEijj',
        location, v0, v1,
    )

  @overload(int, int)
  def glUniform1ui(self, location: int, v0: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform1ui(GLint location,
    GLuint v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform1ui

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glUniform1ui(GLint location, GLuint
    #      v0)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glUniform1uiEij',
        location, v0,
    )

  @overload(int, object)
  def glGetFragDataLocation(self, program: int, name: object) -> int:
    """
    Calls Qt's 'GLint QOpenGLFunctions_4_5_Core::glGetFragDataLocation(GLuint
    program, const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  GLint QOpenGLFunctions_4_5_Core::glGetFragDataLocation(GLuint program,
    #      const GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    self._glTextFits(name, None, 'glGetFragDataLocation')
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core21glGetFragDataLocationEjPKc',
        program, name[0],
    )

  @overload(int, int, object)
  def glBindFragDataLocation(
      self,
      program: int,
      color: int,
      name: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBindFragDataLocation(GLuint
    program, GLuint color, const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    color : int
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
    #  void QOpenGLFunctions_4_5_Core::glBindFragDataLocation(GLuint program,
    #      GLuint color, const GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    self._glTextFits(name, None, 'glBindFragDataLocation')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core22glBindFragDataLocationEjjPKc',
        program, color, name[0],
    )

  @overload(int, int, object)
  def glGetUniformuiv(
      self,
      program: int,
      location: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetUniformuiv(GLuint
    program, GLint location, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetUniformuiv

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
    #  void QOpenGLFunctions_4_5_Core::glGetUniformuiv(GLuint program, GLint
    #      location, GLuint *params)
    params = self._memoryOf(params, ctypes.c_uint, True)
    self._memoryHolds(
        params, self._glUniformCount(program, location), 4,
        'glGetUniformuiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glGetUniformuivEjiPj',
        program, location, params[0],
    )

  @overload(int, object)
  def glVertexAttribI4usv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribI4usv(GLuint
    index, const GLushort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribI4usv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 4 unsigned
      shorts: GL reads so many there without a look, and a smaller one is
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribI4usv(GLuint index,
    #      const GLushort *v)
    v = self._memoryOf(v, ctypes.c_ushort, False)
    self._memoryHolds(v, 4, 2, 'glVertexAttribI4usv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glVertexAttribI4usvEjPKt',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribI4ubv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribI4ubv(GLuint
    index, const GLubyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribI4ubv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 4 bytes: GL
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribI4ubv(GLuint index,
    #      const GLubyte *v)
    v = self._memoryOf(v, ctypes.c_ubyte, False)
    self._memoryHolds(v, 4, 1, 'glVertexAttribI4ubv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glVertexAttribI4ubvEjPKh',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribI4sv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribI4sv(GLuint
    index, const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribI4sv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 4 shorts: GL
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribI4sv(GLuint index, const
    #      GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self._memoryHolds(v, 4, 2, 'glVertexAttribI4sv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glVertexAttribI4svEjPKs',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribI4bv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribI4bv(GLuint
    index, const GLbyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribI4bv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 4 bytes: GL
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribI4bv(GLuint index, const
    #      GLbyte *v)
    v = self._memoryOf(v, ctypes.c_byte, False)
    self._memoryHolds(v, 4, 1, 'glVertexAttribI4bv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glVertexAttribI4bvEjPKa',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribI4uiv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribI4uiv(GLuint
    index, const GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribI4uiv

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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribI4uiv(GLuint index,
    #      const GLuint *v)
    v = self._memoryOf(v, ctypes.c_uint, False)
    self._memoryHolds(v, 4, 4, 'glVertexAttribI4uiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glVertexAttribI4uivEjPKj',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribI3uiv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribI3uiv(GLuint
    index, const GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribI3uiv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 3 unsigned ints:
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribI3uiv(GLuint index,
    #      const GLuint *v)
    v = self._memoryOf(v, ctypes.c_uint, False)
    self._memoryHolds(v, 3, 4, 'glVertexAttribI3uiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glVertexAttribI3uivEjPKj',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribI2uiv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribI2uiv(GLuint
    index, const GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribI2uiv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 2 unsigned ints:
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribI2uiv(GLuint index,
    #      const GLuint *v)
    v = self._memoryOf(v, ctypes.c_uint, False)
    self._memoryHolds(v, 2, 4, 'glVertexAttribI2uiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glVertexAttribI2uivEjPKj',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribI1uiv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribI1uiv(GLuint
    index, const GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribI1uiv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least one unsigned
      int: GL reads so many there without a look, and a smaller one is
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribI1uiv(GLuint index,
    #      const GLuint *v)
    v = self._memoryOf(v, ctypes.c_uint, False)
    self._memoryHolds(v, 1, 4, 'glVertexAttribI1uiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glVertexAttribI1uivEjPKj',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribI4iv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribI4iv(GLuint
    index, const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribI4iv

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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribI4iv(GLuint index, const
    #      GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self._memoryHolds(v, 4, 4, 'glVertexAttribI4iv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glVertexAttribI4ivEjPKi',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribI3iv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribI3iv(GLuint
    index, const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribI3iv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 3 ints: GL reads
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribI3iv(GLuint index, const
    #      GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self._memoryHolds(v, 3, 4, 'glVertexAttribI3iv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glVertexAttribI3ivEjPKi',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribI2iv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribI2iv(GLuint
    index, const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribI2iv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 2 ints: GL reads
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribI2iv(GLuint index, const
    #      GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self._memoryHolds(v, 2, 4, 'glVertexAttribI2iv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glVertexAttribI2ivEjPKi',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribI1iv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribI1iv(GLuint
    index, const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribI1iv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least one int: GL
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribI1iv(GLuint index, const
    #      GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self._memoryHolds(v, 1, 4, 'glVertexAttribI1iv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glVertexAttribI1ivEjPKi',
        index, v[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribI4ui(GLuint
    index, GLuint x, GLuint y, GLuint z, GLuint w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribI4ui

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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribI4ui(GLuint index,
    #      GLuint x, GLuint y, GLuint z, GLuint w)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glVertexAttribI4uiEjjjjj',
        index, x, y, z, w,
    )

  @overload(int, int, int, int)
  def glVertexAttribI3ui(self, index: int, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribI3ui(GLuint
    index, GLuint x, GLuint y, GLuint z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribI3ui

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
    """
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribI3ui(GLuint index,
    #      GLuint x, GLuint y, GLuint z)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glVertexAttribI3uiEjjjj',
        index, x, y, z,
    )

  @overload(int, int, int)
  def glVertexAttribI2ui(self, index: int, x: int, y: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribI2ui(GLuint
    index, GLuint x, GLuint y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribI2ui

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribI2ui(GLuint index,
    #      GLuint x, GLuint y)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glVertexAttribI2uiEjjj',
        index, x, y,
    )

  @overload(int, int)
  def glVertexAttribI1ui(self, index: int, x: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribI1ui(GLuint
    index, GLuint x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribI1ui

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribI1ui(GLuint index,
    #      GLuint x)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glVertexAttribI1uiEjj',
        index, x,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribI4i(GLuint
    index, GLint x, GLint y, GLint z, GLint w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribI4i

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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribI4i(GLuint index, GLint
    #      x, GLint y, GLint z, GLint w)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glVertexAttribI4iEjiiii',
        index, x, y, z, w,
    )

  @overload(int, int, int, int)
  def glVertexAttribI3i(self, index: int, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribI3i(GLuint
    index, GLint x, GLint y, GLint z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribI3i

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
    """
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribI3i(GLuint index, GLint
    #      x, GLint y, GLint z)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glVertexAttribI3iEjiii',
        index, x, y, z,
    )

  @overload(int, int, int)
  def glVertexAttribI2i(self, index: int, x: int, y: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribI2i(GLuint
    index, GLint x, GLint y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribI2i

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribI2i(GLuint index, GLint
    #      x, GLint y)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glVertexAttribI2iEjii',
        index, x, y,
    )

  @overload(int, int)
  def glVertexAttribI1i(self, index: int, x: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribI1i(GLuint
    index, GLint x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribI1i

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribI1i(GLuint index, GLint
    #      x)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glVertexAttribI1iEji',
        index, x,
    )

  @overload(int, int, object)
  def glGetVertexAttribIuiv(
      self,
      index: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetVertexAttribIuiv(GLuint
    index, GLenum pname, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetVertexAttribIuiv(GLuint index,
    #      GLenum pname, GLuint *params)
    params = self._memoryOf(params, ctypes.c_uint, True)
    self._memoryHolds(
        params, self._glCount('vertexattrib', pname), 4,
        'glGetVertexAttribIuiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core21glGetVertexAttribIuivEjjPj',
        index, pname, params[0],
    )

  @overload(int, int, object)
  def glGetVertexAttribIiv(
      self,
      index: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetVertexAttribIiv(GLuint
    index, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetVertexAttribIiv(GLuint index,
    #      GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('vertexattrib', pname), 4,
        'glGetVertexAttribIiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glGetVertexAttribIivEjjPi',
        index, pname, params[0],
    )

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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribIPointer(GLuint
    index, GLint size, GLenum type, GLsizei stride, const void *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    from ..QtGui import QOpenGLContext
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribIPointer(GLuint index,
    #      GLint size, GLenum type, GLsizei stride, const void *pointer)
    pointer = self._memoryOf(pointer, None, False)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core22glVertexAttribIPointerEjijiP'
        'Kv',
        index, size, type, stride, pointer[0],
    )
    QOpenGLContext._keepArray(index, pointer[1])

  def glEndConditionalRender(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glEndConditionalRender()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html
    """
    #  void QOpenGLFunctions_4_5_Core::glEndConditionalRender()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core22glEndConditionalRenderEv',
    )

  @overload(int, int)
  def glBeginConditionalRender(self, id: int, mode: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glBeginConditionalRender(GLuint id, GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    id : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glBeginConditionalRender(GLuint id,
    #      GLenum mode)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core24glBeginConditionalRenderEjj',
        id, mode,
    )

  @overload(int, int)
  def glClampColor(self, target: int, clamp: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glClampColor(GLenum target,
    GLenum clamp)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glClampColor

    Parameters
    ----------

    target : int
      Passed on as it is.

    clamp : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glClampColor(GLenum target, GLenum
    #      clamp)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glClampColorEjj',
        target, clamp,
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
    QOpenGLFunctions_4_5_Core::glGetTransformFeedbackVarying(GLuint program,
    GLuint index, GLsizei bufSize, GLsizei *length, GLsizei *size, GLenum
    *type, GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetTransformFeedbackVarying(GLuint
    #      program, GLuint index, GLsizei bufSize, GLsizei *length, GLsizei
    #      *size, GLenum *type, GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, True)
    self._memoryHolds(name, bufSize, 1, 'glGetTransformFeedbackVarying')
    length = ctypes.c_int()
    size = ctypes.c_int()
    type = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core29glGetTransformFeedbackVaryin'
        'gEjjiPiS0_PjPc',
        program, index, bufSize, ctypes.addressof(length),
        ctypes.addressof(size), ctypes.addressof(type), name[0],
    )
    return length.value, size.value, type.value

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
    QOpenGLFunctions_4_5_Core::glTransformFeedbackVaryings(GLuint program,
    GLsizei count, const GLchar *const *varyings, GLenum bufferMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glTransformFeedbackVaryings(GLuint
    #      program, GLsizei count, const GLchar *const *varyings, GLenum
    #      bufferMode)
    varyings = self._memoryOf(varyings, ctypes.c_char_p, False)
    self._glTextsFit(varyings, count, None, 'glTransformFeedbackVaryings')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core27glTransformFeedbackVaryingsE'
        'jiPKPKcj',
        program, count, varyings[0], bufferMode,
    )

  @overload(int, int, int)
  def glBindBufferBase(self, target: int, index: int, buffer: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBindBufferBase(GLenum
    target, GLuint index, GLuint buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBindBufferBase

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.

    buffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glBindBufferBase(GLenum target, GLuint
    #      index, GLuint buffer)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glBindBufferBaseEjjj',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBindBufferRange(GLenum
    target, GLuint index, GLuint buffer, GLintptr offset, GLsizeiptr size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBindBufferRange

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
    #  void QOpenGLFunctions_4_5_Core::glBindBufferRange(GLenum target,
    #      GLuint index, GLuint buffer, GLintptr offset, GLsizeiptr size)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glBindBufferRangeEjjjll',
        target, index, buffer, offset, size,
    )

  def glEndTransformFeedback(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glEndTransformFeedback()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html
    """
    #  void QOpenGLFunctions_4_5_Core::glEndTransformFeedback()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core22glEndTransformFeedbackEv',
    )

  @overload(int)
  def glBeginTransformFeedback(self, primitiveMode: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glBeginTransformFeedback(GLenum
    primitiveMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    primitiveMode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glBeginTransformFeedback(GLenum
    #      primitiveMode)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core24glBeginTransformFeedbackEj',
        primitiveMode,
    )

  @overload(int, int)
  def glIsEnabledi(self, target: int, index: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_5_Core::glIsEnabledi(GLenum
    target, GLuint index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glIsEnabledi

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Core::glIsEnabledi(GLenum target,
    #      GLuint index)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glIsEnablediEjj',
        target, index,
    )

  @overload(int, int)
  def glDisablei(self, target: int, index: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDisablei(GLenum target,
    GLuint index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glDisablei

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glDisablei(GLenum target, GLuint
    #      index)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core10glDisableiEjj', target, index,
    )

  @overload(int, int)
  def glEnablei(self, target: int, index: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glEnablei(GLenum target,
    GLuint index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glEnablei

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glEnablei(GLenum target, GLuint index)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core9glEnableiEjj', target, index,
    )

  @overload(int, int, object)
  def glGetIntegeri_v(self, target: int, index: int, data: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetIntegeri_v(GLenum
    target, GLuint index, GLint *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetIntegeri_v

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
    #  void QOpenGLFunctions_4_5_Core::glGetIntegeri_v(GLenum target, GLuint
    #      index, GLint *data)
    data = self._memoryOf(data, ctypes.c_int, True)
    self._memoryHolds(
        data, self._glCount('geti', target), 4, 'glGetIntegeri_v')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glGetIntegeri_vEjjPi',
        target, index, data[0],
    )

  @overload(int, int, object)
  def glGetBooleani_v(self, target: int, index: int, data: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetBooleani_v(GLenum
    target, GLuint index, GLboolean *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetBooleani_v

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
    #  void QOpenGLFunctions_4_5_Core::glGetBooleani_v(GLenum target, GLuint
    #      index, GLboolean *data)
    data = self._memoryOf(data, ctypes.c_ubyte, True)
    self._memoryHolds(
        data, self._glCount('geti', target), 1, 'glGetBooleani_v')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glGetBooleani_vEjjPh',
        target, index, data[0],
    )

  @overload(int, int, int, int, int)
  def glColorMaski(self, index: int, r: int, g: int, b: int, a: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glColorMaski(GLuint index,
    GLboolean r, GLboolean g, GLboolean b, GLboolean a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glColorMaski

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
    #  void QOpenGLFunctions_4_5_Core::glColorMaski(GLuint index, GLboolean
    #      r, GLboolean g, GLboolean b, GLboolean a)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glColorMaskiEjhhhh',
        index, r, g, b, a,
    )

  @overload(int, int, int)
  def glUniformBlockBinding(
      self,
      program: int,
      uniformBlockIndex: int,
      uniformBlockBinding: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniformBlockBinding(GLuint
    program, GLuint uniformBlockIndex, GLuint uniformBlockBinding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    uniformBlockIndex : int
      Passed on as it is.

    uniformBlockBinding : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glUniformBlockBinding(GLuint program,
    #      GLuint uniformBlockIndex, GLuint uniformBlockBinding)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core21glUniformBlockBindingEjjj',
        program, uniformBlockIndex, uniformBlockBinding,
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
    QOpenGLFunctions_4_5_Core::glGetActiveUniformBlockName(GLuint program,
    GLuint uniformBlockIndex, GLsizei bufSize, GLsizei *length, GLchar
    *uniformBlockName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetActiveUniformBlockName(GLuint
    #      program, GLuint uniformBlockIndex, GLsizei bufSize, GLsizei
    #      *length, GLchar *uniformBlockName)
    uniformBlockName = self._memoryOf(uniformBlockName, ctypes.c_char, True)
    self._memoryHolds(
        uniformBlockName, bufSize, 1, 'glGetActiveUniformBlockName')
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core27glGetActiveUniformBlockNameE'
        'jjiPiPc',
        program, uniformBlockIndex, bufSize, ctypes.addressof(length),
        uniformBlockName[0],
    )
    return length.value

  @overload(int, int, int, object)
  def glGetActiveUniformBlockiv(
      self,
      program: int,
      uniformBlockIndex: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetActiveUniformBlockiv(GLuint program,
    GLuint uniformBlockIndex, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetActiveUniformBlockiv(GLuint
    #      program, GLuint uniformBlockIndex, GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glActiveCount('uniformblock', (program,
        uniformBlockIndex), pname), 4, 'glGetActiveUniformBlockiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glGetActiveUniformBlockivEjj'
        'jPi',
        program, uniformBlockIndex, pname, params[0],
    )

  @overload(int, object)
  def glGetUniformBlockIndex(
      self,
      program: int,
      uniformBlockName: object,
  ) -> int:
    """
    Calls Qt's 'GLuint
    QOpenGLFunctions_4_5_Core::glGetUniformBlockIndex(GLuint program, const
    GLchar *uniformBlockName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  GLuint QOpenGLFunctions_4_5_Core::glGetUniformBlockIndex(GLuint
    #      program, const GLchar *uniformBlockName)
    uniformBlockName = self._memoryOf(uniformBlockName, ctypes.c_char, False)
    self._glTextFits(uniformBlockName, None, 'glGetUniformBlockIndex')
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core22glGetUniformBlockIndexEjPKc',
        program, uniformBlockName[0],
    )

  @overload(int, int, int, object)
  def glGetActiveUniformName(
      self,
      program: int,
      uniformIndex: int,
      bufSize: int,
      uniformName: object,
  ) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetActiveUniformName(GLuint
    program, GLuint uniformIndex, GLsizei bufSize, GLsizei *length, GLchar
    *uniformName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    uniformIndex : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    uniformName : object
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
    #  void QOpenGLFunctions_4_5_Core::glGetActiveUniformName(GLuint program,
    #      GLuint uniformIndex, GLsizei bufSize, GLsizei *length, GLchar
    #      *uniformName)
    uniformName = self._memoryOf(uniformName, ctypes.c_char, True)
    self._memoryHolds(uniformName, bufSize, 1, 'glGetActiveUniformName')
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core22glGetActiveUniformNameEjjiPi'
        'Pc',
        program, uniformIndex, bufSize, ctypes.addressof(length),
        uniformName[0],
    )
    return length.value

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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetActiveUniformsiv(GLuint
    program, GLsizei uniformCount, const GLuint *uniformIndices, GLenum
    pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetActiveUniformsiv(GLuint program,
    #      GLsizei uniformCount, const GLuint *uniformIndices, GLenum pname,
    #      GLint *params)
    uniformIndices = self._memoryOf(uniformIndices, ctypes.c_uint, False)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        uniformIndices, uniformCount, 4, 'glGetActiveUniformsiv')
    self._memoryHolds(params, uniformCount, 4, 'glGetActiveUniformsiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core21glGetActiveUniformsivEjiPKjj'
        'Pi',
        program, uniformCount, uniformIndices[0], pname, params[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetUniformIndices(GLuint
    program, GLsizei uniformCount, const GLchar *const *uniformNames, GLuint
    *uniformIndices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetUniformIndices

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
    #  void QOpenGLFunctions_4_5_Core::glGetUniformIndices(GLuint program,
    #      GLsizei uniformCount, const GLchar *const *uniformNames, GLuint
    #      *uniformIndices)
    uniformNames = self._memoryOf(uniformNames, ctypes.c_char_p, False)
    uniformIndices = self._memoryOf(uniformIndices, ctypes.c_uint, True)
    self._memoryHolds(uniformIndices, uniformCount, 4, 'glGetUniformIndices')
    self._glTextsFit(uniformNames, uniformCount, None, 'glGetUniformIndices')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glGetUniformIndicesEjiPKPKcP'
        'j',
        program, uniformCount, uniformNames[0], uniformIndices[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glCopyBufferSubData(GLenum
    readTarget, GLenum writeTarget, GLintptr readOffset, GLintptr
    writeOffset, GLsizeiptr size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glCopyBufferSubData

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
    #  void QOpenGLFunctions_4_5_Core::glCopyBufferSubData(GLenum readTarget,
    #      GLenum writeTarget, GLintptr readOffset, GLintptr writeOffset,
    #      GLsizeiptr size)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glCopyBufferSubDataEjjlll',
        readTarget, writeTarget, readOffset, writeOffset, size,
    )

  @overload(int)
  def glPrimitiveRestartIndex(self, index: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glPrimitiveRestartIndex(GLuint index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glPrimitiveRestartIndex(GLuint index)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core23glPrimitiveRestartIndexEj',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTexBuffer(GLenum target,
    GLenum internalformat, GLuint buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTexBuffer

    Parameters
    ----------

    target : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    buffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glTexBuffer(GLenum target, GLenum
    #      internalformat, GLuint buffer)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glTexBufferEjjj',
        target, internalformat, buffer,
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glDrawElementsInstanced(GLenum mode, GLsizei
    count, GLenum type, const void *indices, GLsizei instancecount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glDrawElementsInstanced(GLenum mode,
    #      GLsizei count, GLenum type, const void *indices, GLsizei
    #      instancecount)
    indices = self._memoryOf(indices, None, False)
    if self._glUnbound(indices, 'glDrawElementsInstanced', 0x8895):
      self._memoryHolds(
          indices, count, self._glIndexBytes(type),
          'glDrawElementsInstanced')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core23glDrawElementsInstancedEjijP'
        'Kvi',
        mode, count, type, indices[0], instancecount,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDrawArraysInstanced(GLenum
    mode, GLint first, GLsizei count, GLsizei instancecount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glDrawArraysInstanced(GLenum mode,
    #      GLint first, GLsizei count, GLsizei instancecount)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core21glDrawArraysInstancedEjiii',
        mode, first, count, instancecount,
    )

  @overload(int, int)
  def glSampleMaski(self, maskNumber: int, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glSampleMaski(GLuint
    maskNumber, GLbitfield mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glSampleMaski

    Parameters
    ----------

    maskNumber : int
      Passed on as it is.

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glSampleMaski(GLuint maskNumber,
    #      GLbitfield mask)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glSampleMaskiEjj',
        maskNumber, mask,
    )

  @overload(int, int, object)
  def glGetMultisamplefv(self, pname: int, index: int, val: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetMultisamplefv(GLenum
    pname, GLuint index, GLfloat *val)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetMultisamplefv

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
    #  void QOpenGLFunctions_4_5_Core::glGetMultisamplefv(GLenum pname,
    #      GLuint index, GLfloat *val)
    val = self._memoryOf(val, ctypes.c_float, True)
    self._memoryHolds(val, 2, 4, 'glGetMultisamplefv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glGetMultisamplefvEjjPf',
        pname, index, val[0],
    )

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
    QOpenGLFunctions_4_5_Core::glTexImage3DMultisample(GLenum target, GLsizei
    samples, GLenum internalformat, GLsizei width, GLsizei height, GLsizei
    depth, GLboolean fixedsamplelocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glTexImage3DMultisample(GLenum target,
    #      GLsizei samples, GLenum internalformat, GLsizei width, GLsizei
    #      height, GLsizei depth, GLboolean fixedsamplelocations)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core23glTexImage3DMultisampleEjiji'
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
    QOpenGLFunctions_4_5_Core::glTexImage2DMultisample(GLenum target, GLsizei
    samples, GLenum internalformat, GLsizei width, GLsizei height, GLboolean
    fixedsamplelocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glTexImage2DMultisample(GLenum target,
    #      GLsizei samples, GLenum internalformat, GLsizei width, GLsizei
    #      height, GLboolean fixedsamplelocations)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core23glTexImage2DMultisampleEjiji'
        'ih',
        target, samples, internalformat, width, height, fixedsamplelocations,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glFramebufferTexture(GLenum
    target, GLenum attachment, GLuint texture, GLint level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glFramebufferTexture(GLenum target,
    #      GLenum attachment, GLuint texture, GLint level)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glFramebufferTextureEjjji',
        target, attachment, texture, level,
    )

  @overload(int, int, object)
  def glGetBufferParameteri64v(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetBufferParameteri64v(GLenum target, GLenum
    pname, GLint64 *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetBufferParameteri64v(GLenum
    #      target, GLenum pname, GLint64 *params)
    params = self._memoryOf(params, ctypes.c_longlong, True)
    self._memoryHolds(
        params, self._glCount('bufferparameter', pname), 8,
        'glGetBufferParameteri64v')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core24glGetBufferParameteri64vEjjP'
        'l',
        target, pname, params[0],
    )

  @overload(int, int, object)
  def glGetInteger64i_v(self, target: int, index: int, data: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetInteger64i_v(GLenum
    target, GLuint index, GLint64 *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetInteger64i_v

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
    #  void QOpenGLFunctions_4_5_Core::glGetInteger64i_v(GLenum target,
    #      GLuint index, GLint64 *data)
    data = self._memoryOf(data, ctypes.c_longlong, True)
    self._memoryHolds(
        data, self._glCount('geti', target), 8, 'glGetInteger64i_v')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glGetInteger64i_vEjjPl',
        target, index, data[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetSynciv(GLsync sync,
    GLenum pname, GLsizei bufSize, GLsizei *length, GLint *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetSynciv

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
    #  void QOpenGLFunctions_4_5_Core::glGetSynciv(GLsync sync, GLenum pname,
    #      GLsizei bufSize, GLsizei *length, GLint *values)
    values = self._memoryOf(values, ctypes.c_int, True)
    self._memoryHolds(values, bufSize, 4, 'glGetSynciv')
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glGetSyncivEP8__GLsyncjiPiS2'
        '_',
        sync, pname, bufSize, ctypes.addressof(length), values[0],
    )
    return length.value

  @overload(int, object)
  def glGetInteger64v(self, pname: int, data: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetInteger64v(GLenum pname,
    GLint64 *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetInteger64v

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
    #  void QOpenGLFunctions_4_5_Core::glGetInteger64v(GLenum pname, GLint64
    #      *data)
    data = self._memoryOf(data, ctypes.c_longlong, True)
    self._memoryHolds(
        data, self._glCount('get', pname), 8, 'glGetInteger64v')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glGetInteger64vEjPl',
        pname, data[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glWaitSync(GLsync sync,
    GLbitfield flags, GLuint64 timeout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glWaitSync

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
    #  void QOpenGLFunctions_4_5_Core::glWaitSync(GLsync sync, GLbitfield
    #      flags, GLuint64 timeout)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core10glWaitSyncEP8__GLsyncjm',
        sync, flags, timeout,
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
    Calls Qt's 'GLenum QOpenGLFunctions_4_5_Core::glClientWaitSync(GLsync
    sync, GLbitfield flags, GLuint64 timeout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glClientWaitSync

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
    #  GLenum QOpenGLFunctions_4_5_Core::glClientWaitSync(GLsync sync,
    #      GLbitfield flags, GLuint64 timeout)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glClientWaitSyncEP8__GLsyncj'
        'm',
        sync, flags, timeout,
    )

  @overload(int)
  @overload(NoneType)
  def glDeleteSync(self, sync: Optional[int]) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDeleteSync(GLsync sync)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glDeleteSync

    Parameters
    ----------

    sync : Optional[int]
      The address of a 'struct __GLsync', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_4_5_Core::glDeleteSync(GLsync sync)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glDeleteSyncEP8__GLsync',
        sync,
    )

  @overload(int)
  @overload(NoneType)
  def glIsSync(self, sync: Optional[int]) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_5_Core::glIsSync(GLsync sync)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glIsSync

    Parameters
    ----------

    sync : Optional[int]
      The address of a 'struct __GLsync', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.
    """
    #  GLboolean QOpenGLFunctions_4_5_Core::glIsSync(GLsync sync)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core8glIsSyncEP8__GLsync', sync,
    )

  @overload(int, int)
  def glFenceSync(self, condition: int, flags: int) -> Optional[int]:
    """
    Calls Qt's 'GLsync QOpenGLFunctions_4_5_Core::glFenceSync(GLenum
    condition, GLbitfield flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glFenceSync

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
    #  GLsync QOpenGLFunctions_4_5_Core::glFenceSync(GLenum condition,
    #      GLbitfield flags)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glFenceSyncEjj',
        condition, flags,
    )

  @overload(int)
  def glProvokingVertex(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProvokingVertex(GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProvokingVertex

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glProvokingVertex(GLenum mode)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glProvokingVertexEj', mode,
    )

  @overload(int, object, int, object, int, object)
  def glMultiDrawElementsBaseVertex(
      self,
      mode: int,
      count: object,
      type: int,
      indices: object,
      drawcount: int,
      basevertex: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glMultiDrawElementsBaseVertex(GLenum mode,
    const GLsizei *count, GLenum type, const void *const *indices, GLsizei
    drawcount, const GLint *basevertex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    count : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'drawcount'
      ints: GL reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is refused where GL
      reads anything.

    type : int
      Passed on as it is.

    indices : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'drawcount'
      addresses: GL reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is refused where GL
      reads anything.

    drawcount : int
      Passed on as it is.

    basevertex : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'drawcount'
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
    #  void QOpenGLFunctions_4_5_Core::glMultiDrawElementsBaseVertex(GLenum
    #      mode, const GLsizei *count, GLenum type, const void *const
    #      *indices, GLsizei drawcount, const GLint *basevertex)
    count = self._memoryOf(count, ctypes.c_int, False)
    indices = self._memoryOf(indices, ctypes.c_void_p, False)
    basevertex = self._memoryOf(basevertex, ctypes.c_int, False)
    self._memoryHolds(count, drawcount, 4, 'glMultiDrawElementsBaseVertex')
    self._memoryHolds(
        indices, drawcount, ctypes.sizeof(ctypes.c_void_p),
        'glMultiDrawElementsBaseVertex')
    self._memoryHolds(
        basevertex, drawcount, 4, 'glMultiDrawElementsBaseVertex')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core29glMultiDrawElementsBaseVerte'
        'xEjPKijPKPKviS1_',
        mode, count[0], type, indices[0], drawcount, basevertex[0],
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
    QOpenGLFunctions_4_5_Core::glDrawElementsInstancedBaseVertex(GLenum mode,
    GLsizei count, GLenum type, const void *indices, GLsizei instancecount,
    GLint basevertex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glDrawElementsInstancedBaseVertex(
    #      GLenum mode, GLsizei count, GLenum type, const void *indices,
    #      GLsizei instancecount, GLint basevertex)
    indices = self._memoryOf(indices, None, False)
    if self._glUnbound(indices, 'glDrawElementsInstancedBaseVertex', 0x8895):
      self._memoryHolds(
          indices, count, self._glIndexBytes(type),
          'glDrawElementsInstancedBaseVertex')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core33glDrawElementsInstancedBaseV'
        'ertexEjijPKvii',
        mode, count, type, indices[0], instancecount, basevertex,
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
    QOpenGLFunctions_4_5_Core::glDrawRangeElementsBaseVertex(GLenum mode,
    GLuint start, GLuint end, GLsizei count, GLenum type, const void
    *indices, GLint basevertex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glDrawRangeElementsBaseVertex(GLenum
    #      mode, GLuint start, GLuint end, GLsizei count, GLenum type, const
    #      void *indices, GLint basevertex)
    indices = self._memoryOf(indices, None, False)
    if self._glUnbound(indices, 'glDrawRangeElementsBaseVertex', 0x8895):
      self._memoryHolds(
          indices, count, self._glIndexBytes(type),
          'glDrawRangeElementsBaseVertex')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core29glDrawRangeElementsBaseVerte'
        'xEjjjijPKvi',
        mode, start, end, count, type, indices[0], basevertex,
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glDrawElementsBaseVertex(GLenum mode, GLsizei
    count, GLenum type, const void *indices, GLint basevertex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glDrawElementsBaseVertex(GLenum mode,
    #      GLsizei count, GLenum type, const void *indices, GLint basevertex)
    indices = self._memoryOf(indices, None, False)
    if self._glUnbound(indices, 'glDrawElementsBaseVertex', 0x8895):
      self._memoryHolds(
          indices, count, self._glIndexBytes(type),
          'glDrawElementsBaseVertex')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core24glDrawElementsBaseVertexEjij'
        'PKvi',
        mode, count, type, indices[0], basevertex,
    )

  @overload(int, int, int, object)
  def glVertexAttribP4uiv(
      self,
      index: int,
      type: int,
      normalized: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribP4uiv(GLuint
    index, GLenum type, GLboolean normalized, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribP4uiv

    Parameters
    ----------

    index : int
      Passed on as it is.

    type : int
      Passed on as it is.

    normalized : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least one unsigned
      int: GL reads so many there without a look, and a smaller one is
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribP4uiv(GLuint index,
    #      GLenum type, GLboolean normalized, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self._memoryHolds(value, 1, 4, 'glVertexAttribP4uiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glVertexAttribP4uivEjjhPKj',
        index, type, normalized, value[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribP4ui(GLuint
    index, GLenum type, GLboolean normalized, GLuint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribP4ui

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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribP4ui(GLuint index,
    #      GLenum type, GLboolean normalized, GLuint value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glVertexAttribP4uiEjjhj',
        index, type, normalized, value,
    )

  @overload(int, int, int, object)
  def glVertexAttribP3uiv(
      self,
      index: int,
      type: int,
      normalized: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribP3uiv(GLuint
    index, GLenum type, GLboolean normalized, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribP3uiv

    Parameters
    ----------

    index : int
      Passed on as it is.

    type : int
      Passed on as it is.

    normalized : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least one unsigned
      int: GL reads so many there without a look, and a smaller one is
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribP3uiv(GLuint index,
    #      GLenum type, GLboolean normalized, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self._memoryHolds(value, 1, 4, 'glVertexAttribP3uiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glVertexAttribP3uivEjjhPKj',
        index, type, normalized, value[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribP3ui(GLuint
    index, GLenum type, GLboolean normalized, GLuint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribP3ui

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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribP3ui(GLuint index,
    #      GLenum type, GLboolean normalized, GLuint value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glVertexAttribP3uiEjjhj',
        index, type, normalized, value,
    )

  @overload(int, int, int, object)
  def glVertexAttribP2uiv(
      self,
      index: int,
      type: int,
      normalized: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribP2uiv(GLuint
    index, GLenum type, GLboolean normalized, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribP2uiv

    Parameters
    ----------

    index : int
      Passed on as it is.

    type : int
      Passed on as it is.

    normalized : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least one unsigned
      int: GL reads so many there without a look, and a smaller one is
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribP2uiv(GLuint index,
    #      GLenum type, GLboolean normalized, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self._memoryHolds(value, 1, 4, 'glVertexAttribP2uiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glVertexAttribP2uivEjjhPKj',
        index, type, normalized, value[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribP2ui(GLuint
    index, GLenum type, GLboolean normalized, GLuint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribP2ui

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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribP2ui(GLuint index,
    #      GLenum type, GLboolean normalized, GLuint value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glVertexAttribP2uiEjjhj',
        index, type, normalized, value,
    )

  @overload(int, int, int, object)
  def glVertexAttribP1uiv(
      self,
      index: int,
      type: int,
      normalized: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribP1uiv(GLuint
    index, GLenum type, GLboolean normalized, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribP1uiv

    Parameters
    ----------

    index : int
      Passed on as it is.

    type : int
      Passed on as it is.

    normalized : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least one unsigned
      int: GL reads so many there without a look, and a smaller one is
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribP1uiv(GLuint index,
    #      GLenum type, GLboolean normalized, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self._memoryHolds(value, 1, 4, 'glVertexAttribP1uiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glVertexAttribP1uivEjjhPKj',
        index, type, normalized, value[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribP1ui(GLuint
    index, GLenum type, GLboolean normalized, GLuint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribP1ui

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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribP1ui(GLuint index,
    #      GLenum type, GLboolean normalized, GLuint value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glVertexAttribP1uiEjjhj',
        index, type, normalized, value,
    )

  @overload(int, int)
  def glVertexAttribDivisor(self, index: int, divisor: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribDivisor(GLuint
    index, GLuint divisor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    divisor : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribDivisor(GLuint index,
    #      GLuint divisor)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core21glVertexAttribDivisorEjj',
        index, divisor,
    )

  @overload(int, int, object)
  def glGetQueryObjectui64v(
      self,
      id: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetQueryObjectui64v(GLuint
    id, GLenum pname, GLuint64 *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    id : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least one
      unsigned 64-bit int: GL writes up to so many there without a look, and
      a smaller one is refused. Qt is handed where it begins. An int is taken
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
    #  void QOpenGLFunctions_4_5_Core::glGetQueryObjectui64v(GLuint id,
    #      GLenum pname, GLuint64 *params)
    params = self._memoryOf(params, ctypes.c_ulonglong, True)
    if self._glUnbound(params, 'glGetQueryObjectui64v', 0x9193):
      self._memoryHolds(params, 1, 8, 'glGetQueryObjectui64v')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core21glGetQueryObjectui64vEjjPm',
        id, pname, params[0],
    )

  @overload(int, int, object)
  def glGetQueryObjecti64v(
      self,
      id: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetQueryObjecti64v(GLuint
    id, GLenum pname, GLint64 *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    id : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least one
      64-bit int: GL writes up to so many there without a look, and a smaller
      one is refused. Qt is handed where it begins. An int is taken as an
      address and passed on as it is, as in C++. None is refused where GL
      writes anything. Where a query buffer is bound, GL takes an offset into
      it instead: an int, or None for 0, and memory is refused.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLFunctions_4_5_Core::glGetQueryObjecti64v(GLuint id, GLenum
    #      pname, GLint64 *params)
    params = self._memoryOf(params, ctypes.c_longlong, True)
    if self._glUnbound(params, 'glGetQueryObjecti64v', 0x9193):
      self._memoryHolds(params, 1, 8, 'glGetQueryObjecti64v')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glGetQueryObjecti64vEjjPl',
        id, pname, params[0],
    )

  @overload(int, int)
  def glQueryCounter(self, id: int, target: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glQueryCounter(GLuint id,
    GLenum target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glQueryCounter

    Parameters
    ----------

    id : int
      Passed on as it is.

    target : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glQueryCounter(GLuint id, GLenum
    #      target)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core14glQueryCounterEjj',
        id, target,
    )

  @overload(int, int, object)
  def glGetSamplerParameterIuiv(
      self,
      sampler: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetSamplerParameterIuiv(GLuint sampler,
    GLenum pname, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetSamplerParameterIuiv(GLuint
    #      sampler, GLenum pname, GLuint *params)
    params = self._memoryOf(params, ctypes.c_uint, True)
    self._memoryHolds(
        params, self._glCount('sampler', pname), 4,
        'glGetSamplerParameterIuiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glGetSamplerParameterIuivEjj'
        'Pj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetSamplerParameterfv(GLuint sampler, GLenum
    pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetSamplerParameterfv(GLuint
    #      sampler, GLenum pname, GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, True)
    self._memoryHolds(
        params, self._glCount('sampler', pname), 4,
        'glGetSamplerParameterfv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core23glGetSamplerParameterfvEjjPf',
        sampler, pname, params[0],
    )

  @overload(int, int, object)
  def glGetSamplerParameterIiv(
      self,
      sampler: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetSamplerParameterIiv(GLuint sampler,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetSamplerParameterIiv(GLuint
    #      sampler, GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('sampler', pname), 4,
        'glGetSamplerParameterIiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core24glGetSamplerParameterIivEjjP'
        'i',
        sampler, pname, params[0],
    )

  @overload(int, int, object)
  def glGetSamplerParameteriv(
      self,
      sampler: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetSamplerParameteriv(GLuint sampler, GLenum
    pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetSamplerParameteriv(GLuint
    #      sampler, GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('sampler', pname), 4,
        'glGetSamplerParameteriv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core23glGetSamplerParameterivEjjPi',
        sampler, pname, params[0],
    )

  @overload(int, int, object)
  def glSamplerParameterIuiv(
      self,
      sampler: int,
      pname: int,
      param: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glSamplerParameterIuiv(GLuint
    sampler, GLenum pname, const GLuint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glSamplerParameterIuiv(GLuint sampler,
    #      GLenum pname, const GLuint *param)
    param = self._memoryOf(param, ctypes.c_uint, False)
    self._memoryHolds(
        param, self._glCount('sampler', pname), 4, 'glSamplerParameterIuiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core22glSamplerParameterIuivEjjPKj',
        sampler, pname, param[0],
    )

  @overload(int, int, object)
  def glSamplerParameterIiv(
      self,
      sampler: int,
      pname: int,
      param: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glSamplerParameterIiv(GLuint
    sampler, GLenum pname, const GLint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glSamplerParameterIiv(GLuint sampler,
    #      GLenum pname, const GLint *param)
    param = self._memoryOf(param, ctypes.c_int, False)
    self._memoryHolds(
        param, self._glCount('sampler', pname), 4, 'glSamplerParameterIiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core21glSamplerParameterIivEjjPKi',
        sampler, pname, param[0],
    )

  @overload(int, int, object)
  def glSamplerParameterfv(
      self,
      sampler: int,
      pname: int,
      param: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glSamplerParameterfv(GLuint
    sampler, GLenum pname, const GLfloat *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glSamplerParameterfv(GLuint sampler,
    #      GLenum pname, const GLfloat *param)
    param = self._memoryOf(param, ctypes.c_float, False)
    self._memoryHolds(
        param, self._glCount('sampler', pname), 4, 'glSamplerParameterfv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glSamplerParameterfvEjjPKf',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glSamplerParameterf(GLuint
    sampler, GLenum pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glSamplerParameterf

    Parameters
    ----------

    sampler : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glSamplerParameterf(GLuint sampler,
    #      GLenum pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glSamplerParameterfEjjf',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glSamplerParameteriv(GLuint
    sampler, GLenum pname, const GLint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glSamplerParameteriv(GLuint sampler,
    #      GLenum pname, const GLint *param)
    param = self._memoryOf(param, ctypes.c_int, False)
    self._memoryHolds(
        param, self._glCount('sampler', pname), 4, 'glSamplerParameteriv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glSamplerParameterivEjjPKi',
        sampler, pname, param[0],
    )

  @overload(int, int, int)
  def glSamplerParameteri(
      self,
      sampler: int,
      pname: int,
      param: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glSamplerParameteri(GLuint
    sampler, GLenum pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glSamplerParameteri

    Parameters
    ----------

    sampler : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glSamplerParameteri(GLuint sampler,
    #      GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glSamplerParameteriEjji',
        sampler, pname, param,
    )

  @overload(int, int)
  def glBindSampler(self, unit: int, sampler: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBindSampler(GLuint unit,
    GLuint sampler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBindSampler

    Parameters
    ----------

    unit : int
      Passed on as it is.

    sampler : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glBindSampler(GLuint unit, GLuint
    #      sampler)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glBindSamplerEjj',
        unit, sampler,
    )

  @overload(int)
  def glIsSampler(self, sampler: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_5_Core::glIsSampler(GLuint
    sampler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glIsSampler

    Parameters
    ----------

    sampler : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Core::glIsSampler(GLuint sampler)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glIsSamplerEj', sampler,
    )

  @overload(int, object)
  def glDeleteSamplers(self, count: int, samplers: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDeleteSamplers(GLsizei
    count, const GLuint *samplers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glDeleteSamplers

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
    #  void QOpenGLFunctions_4_5_Core::glDeleteSamplers(GLsizei count, const
    #      GLuint *samplers)
    samplers = self._memoryOf(samplers, ctypes.c_uint, False)
    self._memoryHolds(samplers, count, 4, 'glDeleteSamplers')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glDeleteSamplersEiPKj',
        count, samplers[0],
    )

  @overload(int, object)
  def glGenSamplers(self, count: int, samplers: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGenSamplers(GLsizei count,
    GLuint *samplers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGenSamplers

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
    #  void QOpenGLFunctions_4_5_Core::glGenSamplers(GLsizei count, GLuint
    #      *samplers)
    samplers = self._memoryOf(samplers, ctypes.c_uint, True)
    self._memoryHolds(samplers, count, 4, 'glGenSamplers')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glGenSamplersEiPj',
        count, samplers[0],
    )

  @overload(int, object)
  def glGetFragDataIndex(self, program: int, name: object) -> int:
    """
    Calls Qt's 'GLint QOpenGLFunctions_4_5_Core::glGetFragDataIndex(GLuint
    program, const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetFragDataIndex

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
    #  GLint QOpenGLFunctions_4_5_Core::glGetFragDataIndex(GLuint program,
    #      const GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    self._glTextFits(name, None, 'glGetFragDataIndex')
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glGetFragDataIndexEjPKc',
        program, name[0],
    )

  @overload(int, int, int, object)
  def glBindFragDataLocationIndexed(
      self,
      program: int,
      colorNumber: int,
      index: int,
      name: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glBindFragDataLocationIndexed(GLuint program,
    GLuint colorNumber, GLuint index, const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    colorNumber : int
      Passed on as it is.

    index : int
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
    #  void QOpenGLFunctions_4_5_Core::glBindFragDataLocationIndexed(GLuint
    #      program, GLuint colorNumber, GLuint index, const GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    self._glTextFits(name, None, 'glBindFragDataLocationIndexed')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core29glBindFragDataLocationIndexe'
        'dEjjjPKc',
        program, colorNumber, index, name[0],
    )

  @overload(int, int, int, object)
  def glGetQueryIndexediv(
      self,
      target: int,
      index: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetQueryIndexediv(GLenum
    target, GLuint index, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetQueryIndexediv

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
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
    #  void QOpenGLFunctions_4_5_Core::glGetQueryIndexediv(GLenum target,
    #      GLuint index, GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('queryi', pname), 4, 'glGetQueryIndexediv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glGetQueryIndexedivEjjjPi',
        target, index, pname, params[0],
    )

  @overload(int, int)
  def glEndQueryIndexed(self, target: int, index: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glEndQueryIndexed(GLenum
    target, GLuint index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glEndQueryIndexed

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glEndQueryIndexed(GLenum target,
    #      GLuint index)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glEndQueryIndexedEjj',
        target, index,
    )

  @overload(int, int, int)
  def glBeginQueryIndexed(self, target: int, index: int, id: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBeginQueryIndexed(GLenum
    target, GLuint index, GLuint id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBeginQueryIndexed

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.

    id : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glBeginQueryIndexed(GLenum target,
    #      GLuint index, GLuint id)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glBeginQueryIndexedEjjj',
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
    QOpenGLFunctions_4_5_Core::glDrawTransformFeedbackStream(GLenum mode,
    GLuint id, GLuint stream)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    id : int
      Passed on as it is.

    stream : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glDrawTransformFeedbackStream(GLenum
    #      mode, GLuint id, GLuint stream)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core29glDrawTransformFeedbackStrea'
        'mEjjj',
        mode, id, stream,
    )

  @overload(int, int)
  def glDrawTransformFeedback(self, mode: int, id: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glDrawTransformFeedback(GLenum mode, GLuint
    id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    id : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glDrawTransformFeedback(GLenum mode,
    #      GLuint id)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core23glDrawTransformFeedbackEjj',
        mode, id,
    )

  def glResumeTransformFeedback(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glResumeTransformFeedback()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html
    """
    #  void QOpenGLFunctions_4_5_Core::glResumeTransformFeedback()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glResumeTransformFeedbackEv',
    )

  def glPauseTransformFeedback(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glPauseTransformFeedback()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html
    """
    #  void QOpenGLFunctions_4_5_Core::glPauseTransformFeedback()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core24glPauseTransformFeedbackEv',
    )

  @overload(int)
  def glIsTransformFeedback(self, id: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_5_Core::glIsTransformFeedback(GLuint id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Core::glIsTransformFeedback(GLuint id)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core21glIsTransformFeedbackEj', id,
    )

  @overload(int, object)
  def glGenTransformFeedbacks(self, n: int, ids: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGenTransformFeedbacks(GLsizei n, GLuint
    *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGenTransformFeedbacks(GLsizei n,
    #      GLuint *ids)
    ids = self._memoryOf(ids, ctypes.c_uint, True)
    self._memoryHolds(ids, n, 4, 'glGenTransformFeedbacks')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core23glGenTransformFeedbacksEiPj',
        n, ids[0],
    )

  @overload(int, object)
  def glDeleteTransformFeedbacks(self, n: int, ids: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glDeleteTransformFeedbacks(GLsizei n, const
    GLuint *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glDeleteTransformFeedbacks(GLsizei n,
    #      const GLuint *ids)
    ids = self._memoryOf(ids, ctypes.c_uint, False)
    self._memoryHolds(ids, n, 4, 'glDeleteTransformFeedbacks')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core26glDeleteTransformFeedbacksEi'
        'PKj',
        n, ids[0],
    )

  @overload(int, int)
  def glBindTransformFeedback(self, target: int, id: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glBindTransformFeedback(GLenum target, GLuint
    id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    id : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glBindTransformFeedback(GLenum target,
    #      GLuint id)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core23glBindTransformFeedbackEjj',
        target, id,
    )

  @overload(int, object)
  def glPatchParameterfv(self, pname: int, values: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glPatchParameterfv(GLenum
    pname, const GLfloat *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glPatchParameterfv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    values : object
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
    #  void QOpenGLFunctions_4_5_Core::glPatchParameterfv(GLenum pname, const
    #      GLfloat *values)
    values = self._memoryOf(values, ctypes.c_float, False)
    self._memoryHolds(
        values, self._glCount('patch', pname), 4, 'glPatchParameterfv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glPatchParameterfvEjPKf',
        pname, values[0],
    )

  @overload(int, int)
  def glPatchParameteri(self, pname: int, value: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glPatchParameteri(GLenum
    pname, GLint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glPatchParameteri

    Parameters
    ----------

    pname : int
      Passed on as it is.

    value : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glPatchParameteri(GLenum pname, GLint
    #      value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glPatchParameteriEji',
        pname, value,
    )

  @overload(int, int, int, object)
  def glGetProgramStageiv(
      self,
      program: int,
      shadertype: int,
      pname: int,
      values: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetProgramStageiv(GLuint
    program, GLenum shadertype, GLenum pname, GLint *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetProgramStageiv

    Parameters
    ----------

    program : int
      Passed on as it is.

    shadertype : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    values : object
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
    #  void QOpenGLFunctions_4_5_Core::glGetProgramStageiv(GLuint program,
    #      GLenum shadertype, GLenum pname, GLint *values)
    values = self._memoryOf(values, ctypes.c_int, True)
    self._memoryHolds(
        values, self._glCount('stage', pname), 4, 'glGetProgramStageiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glGetProgramStageivEjjjPi',
        program, shadertype, pname, values[0],
    )

  @overload(int, int, object)
  def glGetUniformSubroutineuiv(
      self,
      shadertype: int,
      location: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetUniformSubroutineuiv(GLenum shadertype,
    GLint location, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    shadertype : int
      Passed on as it is.

    location : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least one
      unsigned int: GL writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is refused where
      GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions_4_5_Core::glGetUniformSubroutineuiv(GLenum
    #      shadertype, GLint location, GLuint *params)
    params = self._memoryOf(params, ctypes.c_uint, True)
    self._memoryHolds(params, 1, 4, 'glGetUniformSubroutineuiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glGetUniformSubroutineuivEji'
        'Pj',
        shadertype, location, params[0],
    )

  @overload(int, int, object)
  def glUniformSubroutinesuiv(
      self,
      shadertype: int,
      count: int,
      indices: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glUniformSubroutinesuiv(GLenum shadertype,
    GLsizei count, const GLuint *indices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    shadertype : int
      Passed on as it is.

    count : int
      Passed on as it is.

    indices : object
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
    #  void QOpenGLFunctions_4_5_Core::glUniformSubroutinesuiv(GLenum
    #      shadertype, GLsizei count, const GLuint *indices)
    indices = self._memoryOf(indices, ctypes.c_uint, False)
    self._memoryHolds(indices, count, 4, 'glUniformSubroutinesuiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core23glUniformSubroutinesuivEjiPK'
        'j',
        shadertype, count, indices[0],
    )

  @overload(int, int, int, int, object)
  def glGetActiveSubroutineName(
      self,
      program: int,
      shadertype: int,
      index: int,
      bufsize: int,
      name: object,
  ) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetActiveSubroutineName(GLuint program,
    GLenum shadertype, GLuint index, GLsizei bufsize, GLsizei *length, GLchar
    *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    shadertype : int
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

    int
      What Qt left in 'length', in that order.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions_4_5_Core::glGetActiveSubroutineName(GLuint
    #      program, GLenum shadertype, GLuint index, GLsizei bufsize, GLsizei
    #      *length, GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, True)
    self._memoryHolds(name, bufsize, 1, 'glGetActiveSubroutineName')
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glGetActiveSubroutineNameEjj'
        'jiPiPc',
        program, shadertype, index, bufsize, ctypes.addressof(length),
        name[0],
    )
    return length.value

  @overload(int, int, int, int, object)
  def glGetActiveSubroutineUniformName(
      self,
      program: int,
      shadertype: int,
      index: int,
      bufsize: int,
      name: object,
  ) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetActiveSubroutineUniformName(GLuint
    program, GLenum shadertype, GLuint index, GLsizei bufsize, GLsizei
    *length, GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    shadertype : int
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

    int
      What Qt left in 'length', in that order.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void
    #      QOpenGLFunctions_4_5_Core::glGetActiveSubroutineUniformName(GLuint
    #      program, GLenum shadertype, GLuint index, GLsizei bufsize, GLsizei
    #      *length, GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, True)
    self._memoryHolds(name, bufsize, 1, 'glGetActiveSubroutineUniformName')
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core32glGetActiveSubroutineUniform'
        'NameEjjjiPiPc',
        program, shadertype, index, bufsize, ctypes.addressof(length),
        name[0],
    )
    return length.value

  @overload(int, int, int, int, object)
  def glGetActiveSubroutineUniformiv(
      self,
      program: int,
      shadertype: int,
      index: int,
      pname: int,
      values: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetActiveSubroutineUniformiv(GLuint program,
    GLenum shadertype, GLuint index, GLenum pname, GLint *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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

    values : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least one
      int, or for the subroutines it takes as many as GL says there are: GL
      writes up to so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. An int is taken as an address
      and passed on as it is, as in C++. None is refused where GL writes
      anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions_4_5_Core::glGetActiveSubroutineUniformiv(GLuint
    #      program, GLenum shadertype, GLuint index, GLenum pname, GLint
    #      *values)
    values = self._memoryOf(values, ctypes.c_int, True)
    self._memoryHolds(
        values, self._glActiveCount('subroutineuniform', (program,
        shadertype, index), pname), 4, 'glGetActiveSubroutineUniformiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core30glGetActiveSubroutineUniform'
        'ivEjjjjPi',
        program, shadertype, index, pname, values[0],
    )

  @overload(int, int, object)
  def glGetSubroutineIndex(
      self,
      program: int,
      shadertype: int,
      name: object,
  ) -> int:
    """
    Calls Qt's 'GLuint QOpenGLFunctions_4_5_Core::glGetSubroutineIndex(GLuint
    program, GLenum shadertype, const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    shadertype : int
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
    #  GLuint QOpenGLFunctions_4_5_Core::glGetSubroutineIndex(GLuint program,
    #      GLenum shadertype, const GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    self._glTextFits(name, None, 'glGetSubroutineIndex')
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glGetSubroutineIndexEjjPKc',
        program, shadertype, name[0],
    )

  @overload(int, int, object)
  def glGetSubroutineUniformLocation(
      self,
      program: int,
      shadertype: int,
      name: object,
  ) -> int:
    """
    Calls Qt's 'GLint
    QOpenGLFunctions_4_5_Core::glGetSubroutineUniformLocation(GLuint program,
    GLenum shadertype, const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    shadertype : int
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
    #  GLint QOpenGLFunctions_4_5_Core::glGetSubroutineUniformLocation(GLuint
    #      program, GLenum shadertype, const GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    self._glTextFits(name, None, 'glGetSubroutineUniformLocation')
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core30glGetSubroutineUniformLocati'
        'onEjjPKc',
        program, shadertype, name[0],
    )

  @overload(int, int, object)
  def glGetUniformdv(
      self,
      program: int,
      location: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetUniformdv(GLuint
    program, GLint location, GLdouble *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetUniformdv

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      doubles as the uniform at 'location' has, by its type, asked of GL (16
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
    #  void QOpenGLFunctions_4_5_Core::glGetUniformdv(GLuint program, GLint
    #      location, GLdouble *params)
    params = self._memoryOf(params, ctypes.c_double, True)
    self._memoryHolds(
        params, self._glUniformCount(program, location), 8, 'glGetUniformdv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core14glGetUniformdvEjiPd',
        program, location, params[0],
    )

  @overload(int, int, int, object)
  def glUniformMatrix4x3dv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniformMatrix4x3dv(GLint
    location, GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
      bytearray, a memoryview or an array.array, of at least 12 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glUniformMatrix4x3dv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self._memoryHolds(value, count * 12, 8, 'glUniformMatrix4x3dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glUniformMatrix4x3dvEiihPKd',
        location, count, transpose, value[0],
    )

  @overload(int, int, int, object)
  def glUniformMatrix4x2dv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniformMatrix4x2dv(GLint
    location, GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
      bytearray, a memoryview or an array.array, of at least 8 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glUniformMatrix4x2dv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self._memoryHolds(value, count * 8, 8, 'glUniformMatrix4x2dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glUniformMatrix4x2dvEiihPKd',
        location, count, transpose, value[0],
    )

  @overload(int, int, int, object)
  def glUniformMatrix3x4dv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniformMatrix3x4dv(GLint
    location, GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
      bytearray, a memoryview or an array.array, of at least 12 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glUniformMatrix3x4dv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self._memoryHolds(value, count * 12, 8, 'glUniformMatrix3x4dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glUniformMatrix3x4dvEiihPKd',
        location, count, transpose, value[0],
    )

  @overload(int, int, int, object)
  def glUniformMatrix3x2dv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniformMatrix3x2dv(GLint
    location, GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
      bytearray, a memoryview or an array.array, of at least 6 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glUniformMatrix3x2dv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self._memoryHolds(value, count * 6, 8, 'glUniformMatrix3x2dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glUniformMatrix3x2dvEiihPKd',
        location, count, transpose, value[0],
    )

  @overload(int, int, int, object)
  def glUniformMatrix2x4dv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniformMatrix2x4dv(GLint
    location, GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
      bytearray, a memoryview or an array.array, of at least 8 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glUniformMatrix2x4dv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self._memoryHolds(value, count * 8, 8, 'glUniformMatrix2x4dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glUniformMatrix2x4dvEiihPKd',
        location, count, transpose, value[0],
    )

  @overload(int, int, int, object)
  def glUniformMatrix2x3dv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniformMatrix2x3dv(GLint
    location, GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
      bytearray, a memoryview or an array.array, of at least 6 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glUniformMatrix2x3dv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self._memoryHolds(value, count * 6, 8, 'glUniformMatrix2x3dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glUniformMatrix2x3dvEiihPKd',
        location, count, transpose, value[0],
    )

  @overload(int, int, int, object)
  def glUniformMatrix4dv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniformMatrix4dv(GLint
    location, GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniformMatrix4dv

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
      bytearray, a memoryview or an array.array, of at least 16 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glUniformMatrix4dv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self._memoryHolds(value, count * 16, 8, 'glUniformMatrix4dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glUniformMatrix4dvEiihPKd',
        location, count, transpose, value[0],
    )

  @overload(int, int, int, object)
  def glUniformMatrix3dv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniformMatrix3dv(GLint
    location, GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniformMatrix3dv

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
      bytearray, a memoryview or an array.array, of at least 9 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glUniformMatrix3dv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self._memoryHolds(value, count * 9, 8, 'glUniformMatrix3dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glUniformMatrix3dvEiihPKd',
        location, count, transpose, value[0],
    )

  @overload(int, int, int, object)
  def glUniformMatrix2dv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniformMatrix2dv(GLint
    location, GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniformMatrix2dv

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
      bytearray, a memoryview or an array.array, of at least 4 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glUniformMatrix2dv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self._memoryHolds(value, count * 4, 8, 'glUniformMatrix2dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glUniformMatrix2dvEiihPKd',
        location, count, transpose, value[0],
    )

  @overload(int, int, object)
  def glUniform4dv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform4dv(GLint location,
    GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform4dv

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 4 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glUniform4dv(GLint location, GLsizei
    #      count, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self._memoryHolds(value, count * 4, 8, 'glUniform4dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glUniform4dvEiiPKd',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform3dv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform3dv(GLint location,
    GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform3dv

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 3 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glUniform3dv(GLint location, GLsizei
    #      count, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self._memoryHolds(value, count * 3, 8, 'glUniform3dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glUniform3dvEiiPKd',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform2dv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform2dv(GLint location,
    GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform2dv

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 2 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glUniform2dv(GLint location, GLsizei
    #      count, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self._memoryHolds(value, count * 2, 8, 'glUniform2dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glUniform2dvEiiPKd',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform1dv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform1dv(GLint location,
    GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform1dv

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 1 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glUniform1dv(GLint location, GLsizei
    #      count, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self._memoryHolds(value, count * 1, 8, 'glUniform1dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glUniform1dvEiiPKd',
        location, count, value[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform4d(GLint location,
    GLdouble x, GLdouble y, GLdouble z, GLdouble w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform4d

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
    #  void QOpenGLFunctions_4_5_Core::glUniform4d(GLint location, GLdouble
    #      x, GLdouble y, GLdouble z, GLdouble w)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glUniform4dEidddd',
        location, x, y, z, w,
    )

  @overload(int, float, float, float)
  def glUniform3d(self, location: int, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform3d(GLint location,
    GLdouble x, GLdouble y, GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform3d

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
    #  void QOpenGLFunctions_4_5_Core::glUniform3d(GLint location, GLdouble
    #      x, GLdouble y, GLdouble z)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glUniform3dEiddd',
        location, x, y, z,
    )

  @overload(int, float, float)
  def glUniform2d(self, location: int, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform2d(GLint location,
    GLdouble x, GLdouble y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform2d

    Parameters
    ----------

    location : int
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glUniform2d(GLint location, GLdouble
    #      x, GLdouble y)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glUniform2dEidd',
        location, x, y,
    )

  @overload(int, float)
  def glUniform1d(self, location: int, x: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUniform1d(GLint location,
    GLdouble x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUniform1d

    Parameters
    ----------

    location : int
      Passed on as it is.

    x : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glUniform1d(GLint location, GLdouble
    #      x)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core11glUniform1dEid', location, x,
    )

  @overload(int, int, object)
  def glDrawElementsIndirect(
      self,
      mode: int,
      type: int,
      indirect: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDrawElementsIndirect(GLenum
    mode, GLenum type, const void *indirect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glDrawElementsIndirect(GLenum mode,
    #      GLenum type, const void *indirect)
    indirect = self._memoryOf(indirect, None, False)
    if self._glUnbound(indirect, 'glDrawElementsIndirect', 0x8F43):
      self._memoryHolds(indirect, 20, 1, 'glDrawElementsIndirect')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core22glDrawElementsIndirectEjjPKv',
        mode, type, indirect[0],
    )

  @overload(int, object)
  def glDrawArraysIndirect(self, mode: int, indirect: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDrawArraysIndirect(GLenum
    mode, const void *indirect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glDrawArraysIndirect(GLenum mode,
    #      const void *indirect)
    indirect = self._memoryOf(indirect, None, False)
    if self._glUnbound(indirect, 'glDrawArraysIndirect', 0x8F43):
      self._memoryHolds(indirect, 16, 1, 'glDrawArraysIndirect')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glDrawArraysIndirectEjPKv',
        mode, indirect[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBlendFuncSeparatei(GLuint
    buf, GLenum srcRGB, GLenum dstRGB, GLenum srcAlpha, GLenum dstAlpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glBlendFuncSeparatei(GLuint buf,
    #      GLenum srcRGB, GLenum dstRGB, GLenum srcAlpha, GLenum dstAlpha)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glBlendFuncSeparateiEjjjjj',
        buf, srcRGB, dstRGB, srcAlpha, dstAlpha,
    )

  @overload(int, int, int)
  def glBlendFunci(self, buf: int, src: int, dst: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBlendFunci(GLuint buf,
    GLenum src, GLenum dst)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBlendFunci

    Parameters
    ----------

    buf : int
      Passed on as it is.

    src : int
      Passed on as it is.

    dst : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glBlendFunci(GLuint buf, GLenum src,
    #      GLenum dst)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core12glBlendFunciEjjj',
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
    QOpenGLFunctions_4_5_Core::glBlendEquationSeparatei(GLuint buf, GLenum
    modeRGB, GLenum modeAlpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    buf : int
      Passed on as it is.

    modeRGB : int
      Passed on as it is.

    modeAlpha : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glBlendEquationSeparatei(GLuint buf,
    #      GLenum modeRGB, GLenum modeAlpha)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core24glBlendEquationSeparateiEjjj',
        buf, modeRGB, modeAlpha,
    )

  @overload(int, int)
  def glBlendEquationi(self, buf: int, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBlendEquationi(GLuint buf,
    GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBlendEquationi

    Parameters
    ----------

    buf : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glBlendEquationi(GLuint buf, GLenum
    #      mode)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glBlendEquationiEjj',
        buf, mode,
    )

  @overload(float)
  def glMinSampleShading(self, value: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glMinSampleShading(GLfloat
    value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glMinSampleShading

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glMinSampleShading(GLfloat value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glMinSampleShadingEf', value,
    )

  @overload(int, int, object)
  def glGetDoublei_v(self, target: int, index: int, data: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetDoublei_v(GLenum target,
    GLuint index, GLdouble *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetDoublei_v

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      doubles as GL takes for the value of 'target' (measured for each value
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
    #  void QOpenGLFunctions_4_5_Core::glGetDoublei_v(GLenum target, GLuint
    #      index, GLdouble *data)
    data = self._memoryOf(data, ctypes.c_double, True)
    self._memoryHolds(
        data, self._glCount('geti', target), 8, 'glGetDoublei_v')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core14glGetDoublei_vEjjPd',
        target, index, data[0],
    )

  @overload(int, int, object)
  def glGetFloati_v(self, target: int, index: int, data: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetFloati_v(GLenum target,
    GLuint index, GLfloat *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetFloati_v

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      floats as GL takes for the value of 'target' (measured for each value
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
    #  void QOpenGLFunctions_4_5_Core::glGetFloati_v(GLenum target, GLuint
    #      index, GLfloat *data)
    data = self._memoryOf(data, ctypes.c_float, True)
    self._memoryHolds(
        data, self._glCount('geti', target), 4, 'glGetFloati_v')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glGetFloati_vEjjPf',
        target, index, data[0],
    )

  @overload(int, float, float)
  def glDepthRangeIndexed(self, index: int, n: float, f: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDepthRangeIndexed(GLuint
    index, GLdouble n, GLdouble f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glDepthRangeIndexed

    Parameters
    ----------

    index : int
      Passed on as it is.

    n : float
      Passed on as it is.

    f : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glDepthRangeIndexed(GLuint index,
    #      GLdouble n, GLdouble f)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glDepthRangeIndexedEjdd',
        index, n, f,
    )

  @overload(int, int, object)
  def glDepthRangeArrayv(self, first: int, count: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDepthRangeArrayv(GLuint
    first, GLsizei count, const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glDepthRangeArrayv

    Parameters
    ----------

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 2 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glDepthRangeArrayv(GLuint first,
    #      GLsizei count, const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self._memoryHolds(v, count * 2, 8, 'glDepthRangeArrayv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glDepthRangeArrayvEjiPKd',
        first, count, v[0],
    )

  @overload(int, object)
  def glScissorIndexedv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glScissorIndexedv(GLuint
    index, const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glScissorIndexedv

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
    #  void QOpenGLFunctions_4_5_Core::glScissorIndexedv(GLuint index, const
    #      GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self._memoryHolds(v, 4, 4, 'glScissorIndexedv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glScissorIndexedvEjPKi',
        index, v[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glScissorIndexed(GLuint
    index, GLint left, GLint bottom, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glScissorIndexed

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
    #  void QOpenGLFunctions_4_5_Core::glScissorIndexed(GLuint index, GLint
    #      left, GLint bottom, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glScissorIndexedEjiiii',
        index, left, bottom, width, height,
    )

  @overload(int, int, object)
  def glScissorArrayv(self, first: int, count: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glScissorArrayv(GLuint first,
    GLsizei count, const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glScissorArrayv

    Parameters
    ----------

    first : int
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
    #  void QOpenGLFunctions_4_5_Core::glScissorArrayv(GLuint first, GLsizei
    #      count, const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self._memoryHolds(v, count * 4, 4, 'glScissorArrayv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glScissorArrayvEjiPKi',
        first, count, v[0],
    )

  @overload(int, object)
  def glViewportIndexedfv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glViewportIndexedfv(GLuint
    index, const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glViewportIndexedfv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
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
    #  void QOpenGLFunctions_4_5_Core::glViewportIndexedfv(GLuint index,
    #      const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self._memoryHolds(v, 4, 4, 'glViewportIndexedfv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glViewportIndexedfvEjPKf',
        index, v[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glViewportIndexedf(GLuint
    index, GLfloat x, GLfloat y, GLfloat w, GLfloat h)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glViewportIndexedf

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
    #  void QOpenGLFunctions_4_5_Core::glViewportIndexedf(GLuint index,
    #      GLfloat x, GLfloat y, GLfloat w, GLfloat h)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glViewportIndexedfEjffff',
        index, x, y, w, h,
    )

  @overload(int, int, object)
  def glViewportArrayv(self, first: int, count: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glViewportArrayv(GLuint
    first, GLsizei count, const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glViewportArrayv

    Parameters
    ----------

    first : int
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
    #  void QOpenGLFunctions_4_5_Core::glViewportArrayv(GLuint first, GLsizei
    #      count, const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self._memoryHolds(v, count * 4, 4, 'glViewportArrayv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glViewportArrayvEjiPKf',
        first, count, v[0],
    )

  @overload(int, int, object)
  def glGetVertexAttribLdv(
      self,
      index: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetVertexAttribLdv(GLuint
    index, GLenum pname, GLdouble *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least as many
      doubles as GL takes for the value of 'pname' (measured for each value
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
    #  void QOpenGLFunctions_4_5_Core::glGetVertexAttribLdv(GLuint index,
    #      GLenum pname, GLdouble *params)
    params = self._memoryOf(params, ctypes.c_double, True)
    self._memoryHolds(
        params, self._glCount('vertexattrib', pname), 8,
        'glGetVertexAttribLdv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glGetVertexAttribLdvEjjPd',
        index, pname, params[0],
    )

  @overload(int, int, int, int, object)
  def glVertexAttribLPointer(
      self,
      index: int,
      size: int,
      type: int,
      stride: int,
      pointer: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribLPointer(GLuint
    index, GLint size, GLenum type, GLsizei stride, const void *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    from ..QtGui import QOpenGLContext
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribLPointer(GLuint index,
    #      GLint size, GLenum type, GLsizei stride, const void *pointer)
    pointer = self._memoryOf(pointer, None, False)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core22glVertexAttribLPointerEjijiP'
        'Kv',
        index, size, type, stride, pointer[0],
    )
    QOpenGLContext._keepArray(index, pointer[1])

  @overload(int, object)
  def glVertexAttribL4dv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribL4dv(GLuint
    index, const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribL4dv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 4 doubles: GL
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribL4dv(GLuint index, const
    #      GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self._memoryHolds(v, 4, 8, 'glVertexAttribL4dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glVertexAttribL4dvEjPKd',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribL3dv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribL3dv(GLuint
    index, const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribL3dv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 3 doubles: GL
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribL3dv(GLuint index, const
    #      GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self._memoryHolds(v, 3, 8, 'glVertexAttribL3dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glVertexAttribL3dvEjPKd',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribL2dv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribL2dv(GLuint
    index, const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribL2dv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 2 doubles: GL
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribL2dv(GLuint index, const
    #      GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self._memoryHolds(v, 2, 8, 'glVertexAttribL2dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glVertexAttribL2dvEjPKd',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribL1dv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribL1dv(GLuint
    index, const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribL1dv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least one double: GL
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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribL1dv(GLuint index, const
    #      GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self._memoryHolds(v, 1, 8, 'glVertexAttribL1dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glVertexAttribL1dvEjPKd',
        index, v[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribL4d(GLuint
    index, GLdouble x, GLdouble y, GLdouble z, GLdouble w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribL4d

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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribL4d(GLuint index,
    #      GLdouble x, GLdouble y, GLdouble z, GLdouble w)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glVertexAttribL4dEjdddd',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribL3d(GLuint
    index, GLdouble x, GLdouble y, GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribL3d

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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribL3d(GLuint index,
    #      GLdouble x, GLdouble y, GLdouble z)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glVertexAttribL3dEjddd',
        index, x, y, z,
    )

  @overload(int, float, float)
  def glVertexAttribL2d(self, index: int, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribL2d(GLuint
    index, GLdouble x, GLdouble y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribL2d

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribL2d(GLuint index,
    #      GLdouble x, GLdouble y)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glVertexAttribL2dEjdd',
        index, x, y,
    )

  @overload(int, float)
  def glVertexAttribL1d(self, index: int, x: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribL1d(GLuint
    index, GLdouble x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glVertexAttribL1d

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribL1d(GLuint index,
    #      GLdouble x)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glVertexAttribL1dEjd',
        index, x,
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
    QOpenGLFunctions_4_5_Core::glGetProgramPipelineInfoLog(GLuint pipeline,
    GLsizei bufSize, GLsizei *length, GLchar *infoLog)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetProgramPipelineInfoLog(GLuint
    #      pipeline, GLsizei bufSize, GLsizei *length, GLchar *infoLog)
    infoLog = self._memoryOf(infoLog, ctypes.c_char, True)
    self._memoryHolds(infoLog, bufSize, 1, 'glGetProgramPipelineInfoLog')
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core27glGetProgramPipelineInfoLogE'
        'jiPiPc',
        pipeline, bufSize, ctypes.addressof(length), infoLog[0],
    )
    return length.value

  @overload(int)
  def glValidateProgramPipeline(self, pipeline: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glValidateProgramPipeline(GLuint pipeline)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    pipeline : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glValidateProgramPipeline(GLuint
    #      pipeline)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glValidateProgramPipelineEj',
        pipeline,
    )

  @overload(int, int, int, int, object)
  def glProgramUniformMatrix4x3dv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glProgramUniformMatrix4x3dv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLdouble
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
      bytearray, a memoryview or an array.array, of at least 12 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniformMatrix4x3dv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self._memoryHolds(value, count * 12, 8, 'glProgramUniformMatrix4x3dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core27glProgramUniformMatrix4x3dvE'
        'jiihPKd',
        program, location, count, transpose, value[0],
    )

  @overload(int, int, int, int, object)
  def glProgramUniformMatrix3x4dv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glProgramUniformMatrix3x4dv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLdouble
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
      bytearray, a memoryview or an array.array, of at least 12 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniformMatrix3x4dv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self._memoryHolds(value, count * 12, 8, 'glProgramUniformMatrix3x4dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core27glProgramUniformMatrix3x4dvE'
        'jiihPKd',
        program, location, count, transpose, value[0],
    )

  @overload(int, int, int, int, object)
  def glProgramUniformMatrix4x2dv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glProgramUniformMatrix4x2dv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLdouble
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
      bytearray, a memoryview or an array.array, of at least 8 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniformMatrix4x2dv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self._memoryHolds(value, count * 8, 8, 'glProgramUniformMatrix4x2dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core27glProgramUniformMatrix4x2dvE'
        'jiihPKd',
        program, location, count, transpose, value[0],
    )

  @overload(int, int, int, int, object)
  def glProgramUniformMatrix2x4dv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glProgramUniformMatrix2x4dv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLdouble
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
      bytearray, a memoryview or an array.array, of at least 8 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniformMatrix2x4dv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self._memoryHolds(value, count * 8, 8, 'glProgramUniformMatrix2x4dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core27glProgramUniformMatrix2x4dvE'
        'jiihPKd',
        program, location, count, transpose, value[0],
    )

  @overload(int, int, int, int, object)
  def glProgramUniformMatrix3x2dv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glProgramUniformMatrix3x2dv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLdouble
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
      bytearray, a memoryview or an array.array, of at least 6 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniformMatrix3x2dv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self._memoryHolds(value, count * 6, 8, 'glProgramUniformMatrix3x2dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core27glProgramUniformMatrix3x2dvE'
        'jiihPKd',
        program, location, count, transpose, value[0],
    )

  @overload(int, int, int, int, object)
  def glProgramUniformMatrix2x3dv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glProgramUniformMatrix2x3dv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLdouble
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
      bytearray, a memoryview or an array.array, of at least 6 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniformMatrix2x3dv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self._memoryHolds(value, count * 6, 8, 'glProgramUniformMatrix2x3dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core27glProgramUniformMatrix2x3dvE'
        'jiihPKd',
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
    QOpenGLFunctions_4_5_Core::glProgramUniformMatrix4x3fv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLfloat
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniformMatrix4x3fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 12, 4, 'glProgramUniformMatrix4x3fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core27glProgramUniformMatrix4x3fvE'
        'jiihPKf',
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
    QOpenGLFunctions_4_5_Core::glProgramUniformMatrix3x4fv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLfloat
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniformMatrix3x4fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 12, 4, 'glProgramUniformMatrix3x4fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core27glProgramUniformMatrix3x4fvE'
        'jiihPKf',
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
    QOpenGLFunctions_4_5_Core::glProgramUniformMatrix4x2fv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLfloat
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniformMatrix4x2fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 8, 4, 'glProgramUniformMatrix4x2fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core27glProgramUniformMatrix4x2fvE'
        'jiihPKf',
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
    QOpenGLFunctions_4_5_Core::glProgramUniformMatrix2x4fv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLfloat
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniformMatrix2x4fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 8, 4, 'glProgramUniformMatrix2x4fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core27glProgramUniformMatrix2x4fvE'
        'jiihPKf',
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
    QOpenGLFunctions_4_5_Core::glProgramUniformMatrix3x2fv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLfloat
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniformMatrix3x2fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 6, 4, 'glProgramUniformMatrix3x2fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core27glProgramUniformMatrix3x2fvE'
        'jiihPKf',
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
    QOpenGLFunctions_4_5_Core::glProgramUniformMatrix2x3fv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLfloat
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniformMatrix2x3fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 6, 4, 'glProgramUniformMatrix2x3fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core27glProgramUniformMatrix2x3fvE'
        'jiihPKf',
        program, location, count, transpose, value[0],
    )

  @overload(int, int, int, int, object)
  def glProgramUniformMatrix4dv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glProgramUniformMatrix4dv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLdouble
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
      bytearray, a memoryview or an array.array, of at least 16 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniformMatrix4dv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self._memoryHolds(value, count * 16, 8, 'glProgramUniformMatrix4dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glProgramUniformMatrix4dvEji'
        'ihPKd',
        program, location, count, transpose, value[0],
    )

  @overload(int, int, int, int, object)
  def glProgramUniformMatrix3dv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glProgramUniformMatrix3dv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLdouble
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
      bytearray, a memoryview or an array.array, of at least 9 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniformMatrix3dv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self._memoryHolds(value, count * 9, 8, 'glProgramUniformMatrix3dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glProgramUniformMatrix3dvEji'
        'ihPKd',
        program, location, count, transpose, value[0],
    )

  @overload(int, int, int, int, object)
  def glProgramUniformMatrix2dv(
      self,
      program: int,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glProgramUniformMatrix2dv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLdouble
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
      bytearray, a memoryview or an array.array, of at least 4 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniformMatrix2dv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self._memoryHolds(value, count * 4, 8, 'glProgramUniformMatrix2dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glProgramUniformMatrix2dvEji'
        'ihPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glProgramUniformMatrix4fv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLfloat
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniformMatrix4fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 16, 4, 'glProgramUniformMatrix4fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glProgramUniformMatrix4fvEji'
        'ihPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glProgramUniformMatrix3fv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLfloat
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniformMatrix3fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 9, 4, 'glProgramUniformMatrix3fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glProgramUniformMatrix3fvEji'
        'ihPKf',
        program, location, count, transpose, value[0],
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glProgramUniformMatrix2fv(GLuint program,
    GLint location, GLsizei count, GLboolean transpose, const GLfloat
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniformMatrix2fv(GLuint
    #      program, GLint location, GLsizei count, GLboolean transpose, const
    #      GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 4, 4, 'glProgramUniformMatrix2fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glProgramUniformMatrix2fvEji'
        'ihPKf',
        program, location, count, transpose, value[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform4uiv(GLuint
    program, GLint location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform4uiv(GLuint program,
    #      GLint location, GLsizei count, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self._memoryHolds(value, count * 4, 4, 'glProgramUniform4uiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glProgramUniform4uivEjiiPKj',
        program, location, count, value[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform4ui(GLuint
    program, GLint location, GLuint v0, GLuint v1, GLuint v2, GLuint v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform4ui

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform4ui(GLuint program,
    #      GLint location, GLuint v0, GLuint v1, GLuint v2, GLuint v3)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glProgramUniform4uiEjijjjj',
        program, location, v0, v1, v2, v3,
    )

  @overload(int, int, int, object)
  def glProgramUniform4dv(
      self,
      program: int,
      location: int,
      count: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform4dv(GLuint
    program, GLint location, GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform4dv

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
      bytearray, a memoryview or an array.array, of at least 4 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform4dv(GLuint program,
    #      GLint location, GLsizei count, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self._memoryHolds(value, count * 4, 8, 'glProgramUniform4dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glProgramUniform4dvEjiiPKd',
        program, location, count, value[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform4d(GLuint
    program, GLint location, GLdouble v0, GLdouble v1, GLdouble v2, GLdouble
    v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform4d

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform4d(GLuint program,
    #      GLint location, GLdouble v0, GLdouble v1, GLdouble v2, GLdouble
    #      v3)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glProgramUniform4dEjidddd',
        program, location, v0, v1, v2, v3,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform4fv(GLuint
    program, GLint location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform4fv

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform4fv(GLuint program,
    #      GLint location, GLsizei count, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 4, 4, 'glProgramUniform4fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glProgramUniform4fvEjiiPKf',
        program, location, count, value[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform4f(GLuint
    program, GLint location, GLfloat v0, GLfloat v1, GLfloat v2, GLfloat
    v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform4f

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform4f(GLuint program,
    #      GLint location, GLfloat v0, GLfloat v1, GLfloat v2, GLfloat v3)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glProgramUniform4fEjiffff',
        program, location, v0, v1, v2, v3,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform4iv(GLuint
    program, GLint location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform4iv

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform4iv(GLuint program,
    #      GLint location, GLsizei count, const GLint *value)
    value = self._memoryOf(value, ctypes.c_int, False)
    self._memoryHolds(value, count * 4, 4, 'glProgramUniform4iv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glProgramUniform4ivEjiiPKi',
        program, location, count, value[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform4i(GLuint
    program, GLint location, GLint v0, GLint v1, GLint v2, GLint v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform4i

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform4i(GLuint program,
    #      GLint location, GLint v0, GLint v1, GLint v2, GLint v3)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glProgramUniform4iEjiiiii',
        program, location, v0, v1, v2, v3,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform3uiv(GLuint
    program, GLint location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform3uiv(GLuint program,
    #      GLint location, GLsizei count, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self._memoryHolds(value, count * 3, 4, 'glProgramUniform3uiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glProgramUniform3uivEjiiPKj',
        program, location, count, value[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform3ui(GLuint
    program, GLint location, GLuint v0, GLuint v1, GLuint v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform3ui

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform3ui(GLuint program,
    #      GLint location, GLuint v0, GLuint v1, GLuint v2)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glProgramUniform3uiEjijjj',
        program, location, v0, v1, v2,
    )

  @overload(int, int, int, object)
  def glProgramUniform3dv(
      self,
      program: int,
      location: int,
      count: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform3dv(GLuint
    program, GLint location, GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform3dv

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
      bytearray, a memoryview or an array.array, of at least 3 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform3dv(GLuint program,
    #      GLint location, GLsizei count, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self._memoryHolds(value, count * 3, 8, 'glProgramUniform3dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glProgramUniform3dvEjiiPKd',
        program, location, count, value[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform3d(GLuint
    program, GLint location, GLdouble v0, GLdouble v1, GLdouble v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform3d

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform3d(GLuint program,
    #      GLint location, GLdouble v0, GLdouble v1, GLdouble v2)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glProgramUniform3dEjiddd',
        program, location, v0, v1, v2,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform3fv(GLuint
    program, GLint location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform3fv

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform3fv(GLuint program,
    #      GLint location, GLsizei count, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 3, 4, 'glProgramUniform3fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glProgramUniform3fvEjiiPKf',
        program, location, count, value[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform3f(GLuint
    program, GLint location, GLfloat v0, GLfloat v1, GLfloat v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform3f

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform3f(GLuint program,
    #      GLint location, GLfloat v0, GLfloat v1, GLfloat v2)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glProgramUniform3fEjifff',
        program, location, v0, v1, v2,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform3iv(GLuint
    program, GLint location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform3iv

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform3iv(GLuint program,
    #      GLint location, GLsizei count, const GLint *value)
    value = self._memoryOf(value, ctypes.c_int, False)
    self._memoryHolds(value, count * 3, 4, 'glProgramUniform3iv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glProgramUniform3ivEjiiPKi',
        program, location, count, value[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform3i(GLuint
    program, GLint location, GLint v0, GLint v1, GLint v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform3i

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform3i(GLuint program,
    #      GLint location, GLint v0, GLint v1, GLint v2)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glProgramUniform3iEjiiii',
        program, location, v0, v1, v2,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform2uiv(GLuint
    program, GLint location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform2uiv(GLuint program,
    #      GLint location, GLsizei count, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self._memoryHolds(value, count * 2, 4, 'glProgramUniform2uiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glProgramUniform2uivEjiiPKj',
        program, location, count, value[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform2ui(GLuint
    program, GLint location, GLuint v0, GLuint v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform2ui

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform2ui(GLuint program,
    #      GLint location, GLuint v0, GLuint v1)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glProgramUniform2uiEjijj',
        program, location, v0, v1,
    )

  @overload(int, int, int, object)
  def glProgramUniform2dv(
      self,
      program: int,
      location: int,
      count: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform2dv(GLuint
    program, GLint location, GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform2dv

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
      bytearray, a memoryview or an array.array, of at least 2 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform2dv(GLuint program,
    #      GLint location, GLsizei count, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self._memoryHolds(value, count * 2, 8, 'glProgramUniform2dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glProgramUniform2dvEjiiPKd',
        program, location, count, value[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform2d(GLuint
    program, GLint location, GLdouble v0, GLdouble v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform2d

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform2d(GLuint program,
    #      GLint location, GLdouble v0, GLdouble v1)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glProgramUniform2dEjidd',
        program, location, v0, v1,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform2fv(GLuint
    program, GLint location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform2fv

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform2fv(GLuint program,
    #      GLint location, GLsizei count, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 2, 4, 'glProgramUniform2fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glProgramUniform2fvEjiiPKf',
        program, location, count, value[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform2f(GLuint
    program, GLint location, GLfloat v0, GLfloat v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform2f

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform2f(GLuint program,
    #      GLint location, GLfloat v0, GLfloat v1)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glProgramUniform2fEjiff',
        program, location, v0, v1,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform2iv(GLuint
    program, GLint location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform2iv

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform2iv(GLuint program,
    #      GLint location, GLsizei count, const GLint *value)
    value = self._memoryOf(value, ctypes.c_int, False)
    self._memoryHolds(value, count * 2, 4, 'glProgramUniform2iv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glProgramUniform2ivEjiiPKi',
        program, location, count, value[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform2i(GLuint
    program, GLint location, GLint v0, GLint v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform2i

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform2i(GLuint program,
    #      GLint location, GLint v0, GLint v1)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glProgramUniform2iEjiii',
        program, location, v0, v1,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform1uiv(GLuint
    program, GLint location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform1uiv(GLuint program,
    #      GLint location, GLsizei count, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self._memoryHolds(value, count * 1, 4, 'glProgramUniform1uiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glProgramUniform1uivEjiiPKj',
        program, location, count, value[0],
    )

  @overload(int, int, int)
  def glProgramUniform1ui(
      self,
      program: int,
      location: int,
      v0: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform1ui(GLuint
    program, GLint location, GLuint v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform1ui

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform1ui(GLuint program,
    #      GLint location, GLuint v0)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glProgramUniform1uiEjij',
        program, location, v0,
    )

  @overload(int, int, int, object)
  def glProgramUniform1dv(
      self,
      program: int,
      location: int,
      count: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform1dv(GLuint
    program, GLint location, GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform1dv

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
      bytearray, a memoryview or an array.array, of at least 1 doubles for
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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform1dv(GLuint program,
    #      GLint location, GLsizei count, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self._memoryHolds(value, count * 1, 8, 'glProgramUniform1dv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glProgramUniform1dvEjiiPKd',
        program, location, count, value[0],
    )

  @overload(int, int, float)
  def glProgramUniform1d(
      self,
      program: int,
      location: int,
      v0: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform1d(GLuint
    program, GLint location, GLdouble v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform1d

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform1d(GLuint program,
    #      GLint location, GLdouble v0)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glProgramUniform1dEjid',
        program, location, v0,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform1fv(GLuint
    program, GLint location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform1fv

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform1fv(GLuint program,
    #      GLint location, GLsizei count, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(value, count * 1, 4, 'glProgramUniform1fv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glProgramUniform1fvEjiiPKf',
        program, location, count, value[0],
    )

  @overload(int, int, float)
  def glProgramUniform1f(
      self,
      program: int,
      location: int,
      v0: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform1f(GLuint
    program, GLint location, GLfloat v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform1f

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform1f(GLuint program,
    #      GLint location, GLfloat v0)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glProgramUniform1fEjif',
        program, location, v0,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform1iv(GLuint
    program, GLint location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform1iv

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
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform1iv(GLuint program,
    #      GLint location, GLsizei count, const GLint *value)
    value = self._memoryOf(value, ctypes.c_int, False)
    self._memoryHolds(value, count * 1, 4, 'glProgramUniform1iv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glProgramUniform1ivEjiiPKi',
        program, location, count, value[0],
    )

  @overload(int, int, int)
  def glProgramUniform1i(self, program: int, location: int, v0: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramUniform1i(GLuint
    program, GLint location, GLint v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramUniform1i

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glProgramUniform1i(GLuint program,
    #      GLint location, GLint v0)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glProgramUniform1iEjii',
        program, location, v0,
    )

  @overload(int, int, object)
  def glGetProgramPipelineiv(
      self,
      pipeline: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetProgramPipelineiv(GLuint
    pipeline, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetProgramPipelineiv(GLuint
    #      pipeline, GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('pipeline', pname), 4,
        'glGetProgramPipelineiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core22glGetProgramPipelineivEjjPi',
        pipeline, pname, params[0],
    )

  @overload(int)
  def glIsProgramPipeline(self, pipeline: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_5_Core::glIsProgramPipeline(GLuint pipeline)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glIsProgramPipeline

    Parameters
    ----------

    pipeline : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Core::glIsProgramPipeline(GLuint
    #      pipeline)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glIsProgramPipelineEj',
        pipeline,
    )

  @overload(int, object)
  def glGenProgramPipelines(self, n: int, pipelines: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGenProgramPipelines(GLsizei
    n, GLuint *pipelines)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGenProgramPipelines(GLsizei n,
    #      GLuint *pipelines)
    pipelines = self._memoryOf(pipelines, ctypes.c_uint, True)
    self._memoryHolds(pipelines, n, 4, 'glGenProgramPipelines')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core21glGenProgramPipelinesEiPj',
        n, pipelines[0],
    )

  @overload(int, object)
  def glDeleteProgramPipelines(self, n: int, pipelines: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glDeleteProgramPipelines(GLsizei n, const
    GLuint *pipelines)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glDeleteProgramPipelines(GLsizei n,
    #      const GLuint *pipelines)
    pipelines = self._memoryOf(pipelines, ctypes.c_uint, False)
    self._memoryHolds(pipelines, n, 4, 'glDeleteProgramPipelines')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core24glDeleteProgramPipelinesEiPK'
        'j',
        n, pipelines[0],
    )

  @overload(int)
  def glBindProgramPipeline(self, pipeline: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBindProgramPipeline(GLuint
    pipeline)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    pipeline : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glBindProgramPipeline(GLuint pipeline)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core21glBindProgramPipelineEj',
        pipeline,
    )

  @overload(int, int, object)
  def glCreateShaderProgramv(
      self,
      type: int,
      count: int,
      strings: object,
  ) -> int:
    """
    Calls Qt's 'GLuint
    QOpenGLFunctions_4_5_Core::glCreateShaderProgramv(GLenum type, GLsizei
    count, const GLchar *const *strings)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  GLuint QOpenGLFunctions_4_5_Core::glCreateShaderProgramv(GLenum type,
    #      GLsizei count, const GLchar *const *strings)
    strings = self._memoryOf(strings, ctypes.c_char_p, False)
    self._glTextsFit(strings, count, None, 'glCreateShaderProgramv')
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core22glCreateShaderProgramvEjiPKP'
        'Kc',
        type, count, strings[0],
    )

  @overload(int, int)
  def glActiveShaderProgram(self, pipeline: int, program: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glActiveShaderProgram(GLuint
    pipeline, GLuint program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    pipeline : int
      Passed on as it is.

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glActiveShaderProgram(GLuint pipeline,
    #      GLuint program)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core21glActiveShaderProgramEjj',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glUseProgramStages(GLuint
    pipeline, GLbitfield stages, GLuint program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUseProgramStages

    Parameters
    ----------

    pipeline : int
      Passed on as it is.

    stages : int
      Passed on as it is.

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glUseProgramStages(GLuint pipeline,
    #      GLbitfield stages, GLuint program)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glUseProgramStagesEjjj',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramParameteri(GLuint
    program, GLenum pname, GLint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramParameteri

    Parameters
    ----------

    program : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    value : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glProgramParameteri(GLuint program,
    #      GLenum pname, GLint value)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glProgramParameteriEjji',
        program, pname, value,
    )

  @overload(int, int, object, int)
  def glProgramBinary(
      self,
      program: int,
      binaryFormat: int,
      binary: object,
      length: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glProgramBinary(GLuint
    program, GLenum binaryFormat, const void *binary, GLsizei length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glProgramBinary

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
    #  void QOpenGLFunctions_4_5_Core::glProgramBinary(GLuint program, GLenum
    #      binaryFormat, const void *binary, GLsizei length)
    binary = self._memoryOf(binary, None, False)
    self._memoryHolds(binary, length, 1, 'glProgramBinary')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glProgramBinaryEjjPKvi',
        program, binaryFormat, binary[0], length,
    )

  @overload(int, int, object)
  def glGetProgramBinary(
      self,
      program: int,
      bufSize: int,
      binary: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetProgramBinary(GLuint
    program, GLsizei bufSize, GLsizei *length, GLenum *binaryFormat, void
    *binary)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetProgramBinary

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
    #  void QOpenGLFunctions_4_5_Core::glGetProgramBinary(GLuint program,
    #      GLsizei bufSize, GLsizei *length, GLenum *binaryFormat, void
    #      *binary)
    binary = self._memoryOf(binary, None, True)
    self._memoryHolds(binary, bufSize, 1, 'glGetProgramBinary')
    length = ctypes.c_int()
    binaryFormat = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glGetProgramBinaryEjiPiPjPv',
        program, bufSize, ctypes.addressof(length),
        ctypes.addressof(binaryFormat), binary[0],
    )
    return length.value, binaryFormat.value

  @overload(float)
  def glClearDepthf(self, dd: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glClearDepthf(GLfloat dd)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glClearDepthf

    Parameters
    ----------

    dd : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glClearDepthf(GLfloat dd)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glClearDepthfEf', dd,
    )

  @overload(float, float)
  def glDepthRangef(self, n: float, f: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDepthRangef(GLfloat n,
    GLfloat f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glDepthRangef

    Parameters
    ----------

    n : float
      Passed on as it is.

    f : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glDepthRangef(GLfloat n, GLfloat f)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glDepthRangefEff', n, f,
    )

  @overload(int, int, object)
  def glGetShaderPrecisionFormat(
      self,
      shadertype: int,
      precisiontype: int,
      range: object,
  ) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetShaderPrecisionFormat(GLenum shadertype,
    GLenum precisiontype, GLint *range, GLint *precision)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetShaderPrecisionFormat(GLenum
    #      shadertype, GLenum precisiontype, GLint *range, GLint *precision)
    range = self._memoryOf(range, ctypes.c_int, True)
    self._memoryHolds(range, 2, 4, 'glGetShaderPrecisionFormat')
    precision = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core26glGetShaderPrecisionFormatEj'
        'jPiS0_',
        shadertype, precisiontype, range[0], ctypes.addressof(precision),
    )
    return precision.value

  @overload(int, object, int, object, int)
  def glShaderBinary(
      self,
      count: int,
      shaders: object,
      binaryformat: int,
      binary: object,
      length: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glShaderBinary(GLsizei count,
    const GLuint *shaders, GLenum binaryformat, const void *binary, GLsizei
    length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glShaderBinary

    Parameters
    ----------

    count : int
      Passed on as it is.

    shaders : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'count' unsigned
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
    #  void QOpenGLFunctions_4_5_Core::glShaderBinary(GLsizei count, const
    #      GLuint *shaders, GLenum binaryformat, const void *binary, GLsizei
    #      length)
    shaders = self._memoryOf(shaders, ctypes.c_uint, False)
    binary = self._memoryOf(binary, None, False)
    self._memoryHolds(shaders, count, 4, 'glShaderBinary')
    self._memoryHolds(binary, length, 1, 'glShaderBinary')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core14glShaderBinaryEiPKjjPKvi',
        count, shaders[0], binaryformat, binary[0], length,
    )

  def glReleaseShaderCompiler(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glReleaseShaderCompiler()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html
    """
    #  void QOpenGLFunctions_4_5_Core::glReleaseShaderCompiler()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core23glReleaseShaderCompilerEv',
    )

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
    QOpenGLFunctions_4_5_Core::glDrawTransformFeedbackStreamInstanced(GLenum
    mode, GLuint id, GLuint stream, GLsizei instancecount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #      QOpenGLFunctions_4_5_Core::glDrawTransformFeedbackStreamInstanced(
    #      GLenum mode, GLuint id, GLuint stream, GLsizei instancecount)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core38glDrawTransformFeedbackStrea'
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
    QOpenGLFunctions_4_5_Core::glDrawTransformFeedbackInstanced(GLenum mode,
    GLuint id, GLsizei instancecount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #      QOpenGLFunctions_4_5_Core::glDrawTransformFeedbackInstanced(GLenum
    #      mode, GLuint id, GLsizei instancecount)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core32glDrawTransformFeedbackInsta'
        'ncedEjji',
        mode, id, instancecount,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTexStorage3D(GLenum target,
    GLsizei levels, GLenum internalformat, GLsizei width, GLsizei height,
    GLsizei depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTexStorage3D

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
    #  void QOpenGLFunctions_4_5_Core::glTexStorage3D(GLenum target, GLsizei
    #      levels, GLenum internalformat, GLsizei width, GLsizei height,
    #      GLsizei depth)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core14glTexStorage3DEjijiii',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTexStorage2D(GLenum target,
    GLsizei levels, GLenum internalformat, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTexStorage2D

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
    #  void QOpenGLFunctions_4_5_Core::glTexStorage2D(GLenum target, GLsizei
    #      levels, GLenum internalformat, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core14glTexStorage2DEjijii',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTexStorage1D(GLenum target,
    GLsizei levels, GLenum internalformat, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTexStorage1D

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
    #  void QOpenGLFunctions_4_5_Core::glTexStorage1D(GLenum target, GLsizei
    #      levels, GLenum internalformat, GLsizei width)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core14glTexStorage1DEjiji',
        target, levels, internalformat, width,
    )

  @overload(int)
  def glMemoryBarrier(self, barriers: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glMemoryBarrier(GLbitfield
    barriers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glMemoryBarrier

    Parameters
    ----------

    barriers : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glMemoryBarrier(GLbitfield barriers)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glMemoryBarrierEj', barriers,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBindImageTexture(GLuint
    unit, GLuint texture, GLint level, GLboolean layered, GLint layer, GLenum
    access, GLenum format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBindImageTexture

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
    #  void QOpenGLFunctions_4_5_Core::glBindImageTexture(GLuint unit, GLuint
    #      texture, GLint level, GLboolean layered, GLint layer, GLenum
    #      access, GLenum format)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glBindImageTextureEjjihijj',
        unit, texture, level, layered, layer, access, format,
    )

  @overload(int, int, int, object)
  def glGetActiveAtomicCounterBufferiv(
      self,
      program: int,
      bufferIndex: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetActiveAtomicCounterBufferiv(GLuint
    program, GLuint bufferIndex, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    bufferIndex : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least one
      int, or for the indices of its counters as many as GL says the buffer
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
    #  void
    #      QOpenGLFunctions_4_5_Core::glGetActiveAtomicCounterBufferiv(GLuint
    #      program, GLuint bufferIndex, GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glActiveCount('atomicbuffer', (program, bufferIndex),
        pname), 4, 'glGetActiveAtomicCounterBufferiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core32glGetActiveAtomicCounterBuff'
        'erivEjjjPi',
        program, bufferIndex, pname, params[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetInternalformativ(GLenum
    target, GLenum internalformat, GLenum pname, GLsizei bufSize, GLint
    *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetInternalformativ(GLenum target,
    #      GLenum internalformat, GLenum pname, GLsizei bufSize, GLint
    #      *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(params, bufSize, 4, 'glGetInternalformativ')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core21glGetInternalformativEjjjiPi',
        target, internalformat, pname, bufSize, params[0],
    )

  @overload(int, int, int, object, int, int, int)
  def glDrawElementsInstancedBaseVertexBaseInstance(
      self,
      mode: int,
      count: int,
      type: int,
      indices: object,
      instancecount: int,
      basevertex: int,
      baseinstance: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glDrawElementsInstancedBaseVertexBaseInstance(
    GLenum mode, GLsizei count, GLenum type, const void *indices, GLsizei
    instancecount, GLint basevertex, GLuint baseinstance)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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

    baseinstance : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLFunctions_4_5_Core::
    #      glDrawElementsInstancedBaseVertexBaseInstance(GLenum mode, GLsizei
    #      count, GLenum type, const void *indices, GLsizei instancecount,
    #      GLint basevertex, GLuint baseinstance)
    indices = self._memoryOf(indices, None, False)
    if self._glUnbound(
        indices, 'glDrawElementsInstancedBaseVertexBaseInstance', 0x8895):
      self._memoryHolds(
          indices, count, self._glIndexBytes(type),
          'glDrawElementsInstancedBaseVertexBaseInstance')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core45glDrawElementsInstancedBaseV'
        'ertexBaseInstanceEjijPKviij',
        mode, count, type, indices[0], instancecount, basevertex,
        baseinstance,
    )

  @overload(int, int, int, object, int, int)
  def glDrawElementsInstancedBaseInstance(
      self,
      mode: int,
      count: int,
      type: int,
      indices: object,
      instancecount: int,
      baseinstance: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glDrawElementsInstancedBaseInstance(GLenum
    mode, GLsizei count, GLenum type, const void *indices, GLsizei
    instancecount, GLuint baseinstance)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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

    baseinstance : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLFunctions_4_5_Core::glDrawElementsInstancedBaseInstance(
    #      GLenum mode, GLsizei count, GLenum type, const void *indices,
    #      GLsizei instancecount, GLuint baseinstance)
    indices = self._memoryOf(indices, None, False)
    if self._glUnbound(
        indices, 'glDrawElementsInstancedBaseInstance', 0x8895):
      self._memoryHolds(
          indices, count, self._glIndexBytes(type),
          'glDrawElementsInstancedBaseInstance')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core35glDrawElementsInstancedBaseI'
        'nstanceEjijPKvij',
        mode, count, type, indices[0], instancecount, baseinstance,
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
    QOpenGLFunctions_4_5_Core::glDrawArraysInstancedBaseInstance(GLenum mode,
    GLint first, GLsizei count, GLsizei instancecount, GLuint baseinstance)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glDrawArraysInstancedBaseInstance(
    #      GLenum mode, GLint first, GLsizei count, GLsizei instancecount,
    #      GLuint baseinstance)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core33glDrawArraysInstancedBaseIns'
        'tanceEjiiij',
        mode, first, count, instancecount, baseinstance,
    )

  @overload(object, int, object)
  def glGetObjectPtrLabel(
      self,
      ptr: object,
      bufSize: int,
      label: object,
  ) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetObjectPtrLabel(const
    void *ptr, GLsizei bufSize, GLsizei *length, GLchar *label)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetObjectPtrLabel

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
    #  void QOpenGLFunctions_4_5_Core::glGetObjectPtrLabel(const void *ptr,
    #      GLsizei bufSize, GLsizei *length, GLchar *label)
    ptr = self._memoryOf(ptr, None, False)
    label = self._memoryOf(label, ctypes.c_char, True)
    self._memoryHolds(label, bufSize, 1, 'glGetObjectPtrLabel', True)
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glGetObjectPtrLabelEPKviPiPc',
        ptr[0], bufSize, ctypes.addressof(length), label[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glObjectPtrLabel(const void
    *ptr, GLsizei length, const GLchar *label)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glObjectPtrLabel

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
    #  void QOpenGLFunctions_4_5_Core::glObjectPtrLabel(const void *ptr,
    #      GLsizei length, const GLchar *label)
    ptr = self._memoryOf(ptr, None, False)
    label = self._memoryOf(label, ctypes.c_char, False)
    self._glTextFits(label, length, 'glObjectPtrLabel', True)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glObjectPtrLabelEPKviPKc',
        ptr[0], length, label[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetObjectLabel(GLenum
    identifier, GLuint name, GLsizei bufSize, GLsizei *length, GLchar
    *label)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetObjectLabel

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
    #  void QOpenGLFunctions_4_5_Core::glGetObjectLabel(GLenum identifier,
    #      GLuint name, GLsizei bufSize, GLsizei *length, GLchar *label)
    label = self._memoryOf(label, ctypes.c_char, True)
    self._memoryHolds(label, bufSize, 1, 'glGetObjectLabel', True)
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glGetObjectLabelEjjiPiPc',
        identifier, name, bufSize, ctypes.addressof(length), label[0],
    )
    return length.value

  @overload(int, int, int, object)
  def glObjectLabel(
      self,
      identifier: int,
      name: int,
      length: int,
      label: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glObjectLabel(GLenum
    identifier, GLuint name, GLsizei length, const GLchar *label)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glObjectLabel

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
    #  void QOpenGLFunctions_4_5_Core::glObjectLabel(GLenum identifier,
    #      GLuint name, GLsizei length, const GLchar *label)
    label = self._memoryOf(label, ctypes.c_char, False)
    self._glTextFits(label, length, 'glObjectLabel', True)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glObjectLabelEjjiPKc',
        identifier, name, length, label[0],
    )

  def glPopDebugGroup(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glPopDebugGroup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glPopDebugGroup
    """
    #  void QOpenGLFunctions_4_5_Core::glPopDebugGroup()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glPopDebugGroupEv',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glPushDebugGroup(GLenum
    source, GLuint id, GLsizei length, const GLchar *message)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glPushDebugGroup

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
    #  void QOpenGLFunctions_4_5_Core::glPushDebugGroup(GLenum source, GLuint
    #      id, GLsizei length, const GLchar *message)
    message = self._memoryOf(message, ctypes.c_char, False)
    self._glTextFits(message, length, 'glPushDebugGroup')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glPushDebugGroupEjjiPKc',
        source, id, length, message[0],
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
    Calls Qt's 'GLuint QOpenGLFunctions_4_5_Core::glGetDebugMessageLog(GLuint
    count, GLsizei bufSize, GLenum *sources, GLenum *types, GLuint *ids,
    GLenum *severities, GLsizei *lengths, GLchar *messageLog)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  GLuint QOpenGLFunctions_4_5_Core::glGetDebugMessageLog(GLuint count,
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
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glGetDebugMessageLogEjiPjS0_'
        'S0_S0_PiPc',
        count, bufSize, sources[0], types[0], ids[0], severities[0],
        lengths[0], messageLog[0],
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
    QOpenGLFunctions_4_5_Core::glDebugMessageCallback(GLDEBUGPROC callback,
    const void *userParam)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glDebugMessageCallback(GLDEBUGPROC
    #      callback, const void *userParam)
    userParam = self._memoryOf(userParam, None, False)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core22glDebugMessageCallbackEPFvjj'
        'jjiPKcPKvES3_',
        self._anAddress(callback), userParam[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDebugMessageInsert(GLenum
    source, GLenum type, GLuint id, GLenum severity, GLsizei length, const
    GLchar *buf)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glDebugMessageInsert(GLenum source,
    #      GLenum type, GLuint id, GLenum severity, GLsizei length, const
    #      GLchar *buf)
    buf = self._memoryOf(buf, ctypes.c_char, False)
    self._glTextFits(buf, length, 'glDebugMessageInsert')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glDebugMessageInsertEjjjjiPK'
        'c',
        source, type, id, severity, length, buf[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDebugMessageControl(GLenum
    source, GLenum type, GLenum severity, GLsizei count, const GLuint *ids,
    GLboolean enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glDebugMessageControl(GLenum source,
    #      GLenum type, GLenum severity, GLsizei count, const GLuint *ids,
    #      GLboolean enabled)
    ids = self._memoryOf(ids, ctypes.c_uint, False)
    self._memoryHolds(ids, count, 4, 'glDebugMessageControl')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core21glDebugMessageControlEjjjiPK'
        'jh',
        source, type, severity, count, ids[0], enabled,
    )

  @overload(int, int)
  def glVertexBindingDivisor(self, bindingindex: int, divisor: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexBindingDivisor(GLuint
    bindingindex, GLuint divisor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    bindingindex : int
      Passed on as it is.

    divisor : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glVertexBindingDivisor(GLuint
    #      bindingindex, GLuint divisor)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core22glVertexBindingDivisorEjj',
        bindingindex, divisor,
    )

  @overload(int, int)
  def glVertexAttribBinding(
      self,
      attribindex: int,
      bindingindex: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribBinding(GLuint
    attribindex, GLuint bindingindex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    attribindex : int
      Passed on as it is.

    bindingindex : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribBinding(GLuint
    #      attribindex, GLuint bindingindex)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core21glVertexAttribBindingEjj',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribLFormat(GLuint
    attribindex, GLint size, GLenum type, GLuint relativeoffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribLFormat(GLuint
    #      attribindex, GLint size, GLenum type, GLuint relativeoffset)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core21glVertexAttribLFormatEjijj',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribIFormat(GLuint
    attribindex, GLint size, GLenum type, GLuint relativeoffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribIFormat(GLuint
    #      attribindex, GLint size, GLenum type, GLuint relativeoffset)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core21glVertexAttribIFormatEjijj',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glVertexAttribFormat(GLuint
    attribindex, GLint size, GLenum type, GLboolean normalized, GLuint
    relativeoffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glVertexAttribFormat(GLuint
    #      attribindex, GLint size, GLenum type, GLboolean normalized, GLuint
    #      relativeoffset)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glVertexAttribFormatEjijhj',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBindVertexBuffer(GLuint
    bindingindex, GLuint buffer, GLintptr offset, GLsizei stride)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBindVertexBuffer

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
    #  void QOpenGLFunctions_4_5_Core::glBindVertexBuffer(GLuint
    #      bindingindex, GLuint buffer, GLintptr offset, GLsizei stride)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glBindVertexBufferEjjli',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTextureView(GLuint texture,
    GLenum target, GLuint origtexture, GLenum internalformat, GLuint
    minlevel, GLuint numlevels, GLuint minlayer, GLuint numlayers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTextureView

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
    #  void QOpenGLFunctions_4_5_Core::glTextureView(GLuint texture, GLenum
    #      target, GLuint origtexture, GLenum internalformat, GLuint
    #      minlevel, GLuint numlevels, GLuint minlayer, GLuint numlayers)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glTextureViewEjjjjjjjj',
        texture, target, origtexture, internalformat, minlevel, numlevels,
        minlayer, numlayers,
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
    QOpenGLFunctions_4_5_Core::glTexStorage3DMultisample(GLenum target,
    GLsizei samples, GLenum internalformat, GLsizei width, GLsizei height,
    GLsizei depth, GLboolean fixedsamplelocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glTexStorage3DMultisample(GLenum
    #      target, GLsizei samples, GLenum internalformat, GLsizei width,
    #      GLsizei height, GLsizei depth, GLboolean fixedsamplelocations)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glTexStorage3DMultisampleEji'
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
    QOpenGLFunctions_4_5_Core::glTexStorage2DMultisample(GLenum target,
    GLsizei samples, GLenum internalformat, GLsizei width, GLsizei height,
    GLboolean fixedsamplelocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glTexStorage2DMultisample(GLenum
    #      target, GLsizei samples, GLenum internalformat, GLsizei width,
    #      GLsizei height, GLboolean fixedsamplelocations)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glTexStorage2DMultisampleEji'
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTexBufferRange(GLenum
    target, GLenum internalformat, GLuint buffer, GLintptr offset, GLsizeiptr
    size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTexBufferRange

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
    #  void QOpenGLFunctions_4_5_Core::glTexBufferRange(GLenum target, GLenum
    #      internalformat, GLuint buffer, GLintptr offset, GLsizeiptr size)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glTexBufferRangeEjjjll',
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
    QOpenGLFunctions_4_5_Core::glShaderStorageBlockBinding(GLuint program,
    GLuint storageBlockIndex, GLuint storageBlockBinding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    storageBlockIndex : int
      Passed on as it is.

    storageBlockBinding : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glShaderStorageBlockBinding(GLuint
    #      program, GLuint storageBlockIndex, GLuint storageBlockBinding)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core27glShaderStorageBlockBindingE'
        'jjj',
        program, storageBlockIndex, storageBlockBinding,
    )

  @overload(int, int, object)
  def glGetProgramResourceLocationIndex(
      self,
      program: int,
      programInterface: int,
      name: object,
  ) -> int:
    """
    Calls Qt's 'GLint
    QOpenGLFunctions_4_5_Core::glGetProgramResourceLocationIndex(GLuint
    program, GLenum programInterface, const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  GLint QOpenGLFunctions_4_5_Core::glGetProgramResourceLocationIndex(
    #      GLuint program, GLenum programInterface, const GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    self._glTextFits(name, None, 'glGetProgramResourceLocationIndex')
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core33glGetProgramResourceLocation'
        'IndexEjjPKc',
        program, programInterface, name[0],
    )

  @overload(int, int, object)
  def glGetProgramResourceLocation(
      self,
      program: int,
      programInterface: int,
      name: object,
  ) -> int:
    """
    Calls Qt's 'GLint
    QOpenGLFunctions_4_5_Core::glGetProgramResourceLocation(GLuint program,
    GLenum programInterface, const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  GLint QOpenGLFunctions_4_5_Core::glGetProgramResourceLocation(GLuint
    #      program, GLenum programInterface, const GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    self._glTextFits(name, None, 'glGetProgramResourceLocation')
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core28glGetProgramResourceLocation'
        'EjjPKc',
        program, programInterface, name[0],
    )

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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetProgramResourceiv(GLuint
    program, GLenum programInterface, GLuint index, GLsizei propCount, const
    GLenum *props, GLsizei bufSize, GLsizei *length, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetProgramResourceiv(GLuint program,
    #      GLenum programInterface, GLuint index, GLsizei propCount, const
    #      GLenum *props, GLsizei bufSize, GLsizei *length, GLint *params)
    props = self._memoryOf(props, ctypes.c_uint, False)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(props, propCount, 4, 'glGetProgramResourceiv')
    self._memoryHolds(params, bufSize, 4, 'glGetProgramResourceiv')
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core22glGetProgramResourceivEjjjiP'
        'KjiPiS2_',
        program, programInterface, index, propCount, props[0], bufSize,
        ctypes.addressof(length), params[0],
    )
    return length.value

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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetProgramResourceName(GLuint program,
    GLenum programInterface, GLuint index, GLsizei bufSize, GLsizei *length,
    GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetProgramResourceName(GLuint
    #      program, GLenum programInterface, GLuint index, GLsizei bufSize,
    #      GLsizei *length, GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, True)
    self._memoryHolds(name, bufSize, 1, 'glGetProgramResourceName')
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core24glGetProgramResourceNameEjjj'
        'iPiPc',
        program, programInterface, index, bufSize, ctypes.addressof(length),
        name[0],
    )
    return length.value

  @overload(int, int, object)
  def glGetProgramResourceIndex(
      self,
      program: int,
      programInterface: int,
      name: object,
  ) -> int:
    """
    Calls Qt's 'GLuint
    QOpenGLFunctions_4_5_Core::glGetProgramResourceIndex(GLuint program,
    GLenum programInterface, const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  GLuint QOpenGLFunctions_4_5_Core::glGetProgramResourceIndex(GLuint
    #      program, GLenum programInterface, const GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    self._glTextFits(name, None, 'glGetProgramResourceIndex')
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glGetProgramResourceIndexEjj'
        'PKc',
        program, programInterface, name[0],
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetProgramInterfaceiv(GLuint program, GLenum
    programInterface, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetProgramInterfaceiv(GLuint
    #      program, GLenum programInterface, GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('interface', pname), 4,
        'glGetProgramInterfaceiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core23glGetProgramInterfaceivEjjjP'
        'i',
        program, programInterface, pname, params[0],
    )

  @overload(int, int, object, int, int)
  def glMultiDrawElementsIndirect(
      self,
      mode: int,
      type: int,
      indirect: object,
      drawcount: int,
      stride: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glMultiDrawElementsIndirect(GLenum mode,
    GLenum type, const void *indirect, GLsizei drawcount, GLsizei stride)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    type : int
      Passed on as it is.

    indirect : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'drawcount'
      commands of 20 bytes, 'stride' apart: GL reads so many there without a
      look, and a smaller one is refused. Qt is handed where it begins. An
      int is taken as an address and passed on as it is, as in C++. None is
      refused where GL reads anything. Where a draw indirect buffer is bound,
      GL takes an offset into it instead: an int, or None for 0, and memory
      is refused.

    drawcount : int
      Passed on as it is.

    stride : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLFunctions_4_5_Core::glMultiDrawElementsIndirect(GLenum
    #      mode, GLenum type, const void *indirect, GLsizei drawcount,
    #      GLsizei stride)
    indirect = self._memoryOf(indirect, None, False)
    if self._glUnbound(indirect, 'glMultiDrawElementsIndirect', 0x8F43):
      self._memoryHolds(
          indirect, self._glIndirectBytes(drawcount, stride, 20), 1,
          'glMultiDrawElementsIndirect')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core27glMultiDrawElementsIndirectE'
        'jjPKvii',
        mode, type, indirect[0], drawcount, stride,
    )

  @overload(int, object, int, int)
  def glMultiDrawArraysIndirect(
      self,
      mode: int,
      indirect: object,
      drawcount: int,
      stride: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glMultiDrawArraysIndirect(GLenum mode, const
    void *indirect, GLsizei drawcount, GLsizei stride)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    indirect : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'drawcount'
      commands of 16 bytes, 'stride' apart: GL reads so many there without a
      look, and a smaller one is refused. Qt is handed where it begins. An
      int is taken as an address and passed on as it is, as in C++. None is
      refused where GL reads anything. Where a draw indirect buffer is bound,
      GL takes an offset into it instead: an int, or None for 0, and memory
      is refused.

    drawcount : int
      Passed on as it is.

    stride : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLFunctions_4_5_Core::glMultiDrawArraysIndirect(GLenum mode,
    #      const void *indirect, GLsizei drawcount, GLsizei stride)
    indirect = self._memoryOf(indirect, None, False)
    if self._glUnbound(indirect, 'glMultiDrawArraysIndirect', 0x8F43):
      self._memoryHolds(
          indirect, self._glIndirectBytes(drawcount, stride, 16), 1,
          'glMultiDrawArraysIndirect')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glMultiDrawArraysIndirectEjP'
        'Kvii',
        mode, indirect[0], drawcount, stride,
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glInvalidateSubFramebuffer(GLenum target,
    GLsizei numAttachments, const GLenum *attachments, GLint x, GLint y,
    GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glInvalidateSubFramebuffer(GLenum
    #      target, GLsizei numAttachments, const GLenum *attachments, GLint
    #      x, GLint y, GLsizei width, GLsizei height)
    attachments = self._memoryOf(attachments, ctypes.c_uint, False)
    self._memoryHolds(
        attachments, numAttachments, 4, 'glInvalidateSubFramebuffer')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core26glInvalidateSubFramebufferEj'
        'iPKjiiii',
        target, numAttachments, attachments[0], x, y, width, height,
    )

  @overload(int, int, object)
  def glInvalidateFramebuffer(
      self,
      target: int,
      numAttachments: int,
      attachments: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glInvalidateFramebuffer(GLenum target, GLsizei
    numAttachments, const GLenum *attachments)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glInvalidateFramebuffer(GLenum target,
    #      GLsizei numAttachments, const GLenum *attachments)
    attachments = self._memoryOf(attachments, ctypes.c_uint, False)
    self._memoryHolds(
        attachments, numAttachments, 4, 'glInvalidateFramebuffer')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core23glInvalidateFramebufferEjiPK'
        'j',
        target, numAttachments, attachments[0],
    )

  @overload(int)
  def glInvalidateBufferData(self, buffer: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glInvalidateBufferData(GLuint
    buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    buffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glInvalidateBufferData(GLuint buffer)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core22glInvalidateBufferDataEj',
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
    QOpenGLFunctions_4_5_Core::glInvalidateBufferSubData(GLuint buffer,
    GLintptr offset, GLsizeiptr length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    buffer : int
      Passed on as it is.

    offset : int
      Passed on as it is.

    length : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glInvalidateBufferSubData(GLuint
    #      buffer, GLintptr offset, GLsizeiptr length)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glInvalidateBufferSubDataEjl'
        'l',
        buffer, offset, length,
    )

  @overload(int, int)
  def glInvalidateTexImage(self, texture: int, level: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glInvalidateTexImage(GLuint
    texture, GLint level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    level : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glInvalidateTexImage(GLuint texture,
    #      GLint level)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glInvalidateTexImageEji',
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
    QOpenGLFunctions_4_5_Core::glInvalidateTexSubImage(GLuint texture, GLint
    level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei width,
    GLsizei height, GLsizei depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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

    Raises
    ------

    ValueError
      There is no such texture, which is an error OpenGL notes, and ended the
      program in a driver of it (Mesa 26.3).
    """
    if not QOpenGLFunctions_4_5_Core.glIsTexture(self, texture):
      raise ValueError('OpenGL has no texture %d.' % texture)
    #  void QOpenGLFunctions_4_5_Core::glInvalidateTexSubImage(GLuint
    #      texture, GLint level, GLint xoffset, GLint yoffset, GLint zoffset,
    #      GLsizei width, GLsizei height, GLsizei depth)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core23glInvalidateTexSubImageEjiii'
        'iiii',
        texture, level, xoffset, yoffset, zoffset, width, height, depth,
    )

  @overload(int, int, int, int, object)
  def glGetInternalformati64v(
      self,
      target: int,
      internalformat: int,
      pname: int,
      bufSize: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetInternalformati64v(GLenum target, GLenum
    internalformat, GLenum pname, GLsizei bufSize, GLint64 *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
      'bufSize' 64-bit ints: GL writes up to so many there without a look,
      and a smaller one is refused. Qt is handed where it begins. An int is
      taken as an address and passed on as it is, as in C++. None is refused
      where GL writes anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions_4_5_Core::glGetInternalformati64v(GLenum target,
    #      GLenum internalformat, GLenum pname, GLsizei bufSize, GLint64
    #      *params)
    params = self._memoryOf(params, ctypes.c_longlong, True)
    self._memoryHolds(params, bufSize, 8, 'glGetInternalformati64v')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core23glGetInternalformati64vEjjji'
        'Pl',
        target, internalformat, pname, bufSize, params[0],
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
    QOpenGLFunctions_4_5_Core::glGetFramebufferParameteriv(GLenum target,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glGetFramebufferParameteriv(GLenum
    #      target, GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('framebuffer', pname), 4,
        'glGetFramebufferParameteriv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core27glGetFramebufferParameterivE'
        'jjPi',
        target, pname, params[0],
    )

  @overload(int, int, int)
  def glFramebufferParameteri(
      self,
      target: int,
      pname: int,
      param: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glFramebufferParameteri(GLenum target, GLenum
    pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glFramebufferParameteri(GLenum target,
    #      GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core23glFramebufferParameteriEjji',
        target, pname, param,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glCopyImageSubData(GLuint
    srcName, GLenum srcTarget, GLint srcLevel, GLint srcX, GLint srcY, GLint
    srcZ, GLuint dstName, GLenum dstTarget, GLint dstLevel, GLint dstX, GLint
    dstY, GLint dstZ, GLsizei srcWidth, GLsizei srcHeight, GLsizei
    srcDepth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glCopyImageSubData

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
    #  void QOpenGLFunctions_4_5_Core::glCopyImageSubData(GLuint srcName,
    #      GLenum srcTarget, GLint srcLevel, GLint srcX, GLint srcY, GLint
    #      srcZ, GLuint dstName, GLenum dstTarget, GLint dstLevel, GLint
    #      dstX, GLint dstY, GLint dstZ, GLsizei srcWidth, GLsizei srcHeight,
    #      GLsizei srcDepth)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glCopyImageSubDataEjjiiiijji'
        'iiiiii',
        srcName, srcTarget, srcLevel, srcX, srcY, srcZ, dstName, dstTarget,
        dstLevel, dstX, dstY, dstZ, srcWidth, srcHeight, srcDepth,
    )

  @overload(int)
  def glDispatchComputeIndirect(self, indirect: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glDispatchComputeIndirect(GLintptr indirect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    indirect : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glDispatchComputeIndirect(GLintptr
    #      indirect)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glDispatchComputeIndirectEl',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glDispatchCompute(GLuint
    num_groups_x, GLuint num_groups_y, GLuint num_groups_z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glDispatchCompute

    Parameters
    ----------

    num_groups_x : int
      Passed on as it is.

    num_groups_y : int
      Passed on as it is.

    num_groups_z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glDispatchCompute(GLuint num_groups_x,
    #      GLuint num_groups_y, GLuint num_groups_z)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glDispatchComputeEjjj',
        num_groups_x, num_groups_y, num_groups_z,
    )

  @overload(int, int, int, int, int, int, object)
  def glClearBufferSubData(
      self,
      target: int,
      internalformat: int,
      offset: int,
      size: int,
      format: int,
      type: int,
      data: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glClearBufferSubData(GLenum
    target, GLenum internalformat, GLintptr offset, GLsizeiptr size, GLenum
    format, GLenum type, const void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    offset : int
      Passed on as it is.

    size : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least one element of
      'format' and 'type': GL reads so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is taken: GL
      reads nothing then.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions_4_5_Core::glClearBufferSubData(GLenum target,
    #      GLenum internalformat, GLintptr offset, GLsizeiptr size, GLenum
    #      format, GLenum type, const void *data)
    data = self._memoryOf(data, None, False)
    self._glTexelFits(data, 'glClearBufferSubData', format, type, True)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glClearBufferSubDataEjjlljjP'
        'Kv',
        target, internalformat, offset, size, format, type, data[0],
    )

  @overload(int, int, int, int, object)
  def glClearBufferData(
      self,
      target: int,
      internalformat: int,
      format: int,
      type: int,
      data: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glClearBufferData(GLenum
    target, GLenum internalformat, GLenum format, GLenum type, const void
    *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glClearBufferData

    Parameters
    ----------

    target : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least one element of
      'format' and 'type': GL reads so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is taken: GL
      reads nothing then.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions_4_5_Core::glClearBufferData(GLenum target,
    #      GLenum internalformat, GLenum format, GLenum type, const void
    #      *data)
    data = self._memoryOf(data, None, False)
    self._glTexelFits(data, 'glClearBufferData', format, type, True)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glClearBufferDataEjjjjPKv',
        target, internalformat, format, type, data[0],
    )

  @overload(int, int, object, object, object)
  def glBindVertexBuffers(
      self,
      first: int,
      count: int,
      buffers: object,
      offsets: object,
      strides: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBindVertexBuffers(GLuint
    first, GLsizei count, const GLuint *buffers, const GLintptr *offsets,
    const GLsizei *strides)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBindVertexBuffers

    Parameters
    ----------

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.

    buffers : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'count' unsigned
      ints: GL reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is taken: GL reads
      nothing then.

    offsets : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'count' bytes:
      GL reads so many there without a look, and a smaller one is refused. Qt
      is handed where it begins. An int is taken as an address and passed on
      as it is, as in C++. None is taken where 'buffers' is None too.

    strides : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'count' ints: GL
      reads so many there without a look, and a smaller one is refused. Qt is
      handed where it begins. A list or tuple of numbers is made into numbers
      as C has them for the call. An int is taken as an address and passed on
      as it is, as in C++. None is taken where 'buffers' is None too.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions_4_5_Core::glBindVertexBuffers(GLuint first,
    #      GLsizei count, const GLuint *buffers, const GLintptr *offsets,
    #      const GLsizei *strides)
    buffers = self._memoryOf(buffers, ctypes.c_uint, False)
    offsets = self._memoryOf(offsets, None, False)
    strides = self._memoryOf(strides, ctypes.c_int, False)
    self._memoryHolds(buffers, count, 4, 'glBindVertexBuffers', True)
    self._memoryHolds(
        offsets, count, 1, 'glBindVertexBuffers', buffers[0] is None)
    self._memoryHolds(
        strides, count, 4, 'glBindVertexBuffers', buffers[0] is None)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glBindVertexBuffersEjiPKjPKl'
        'PKi',
        first, count, buffers[0], offsets[0], strides[0],
    )

  @overload(int, int, object)
  def glBindImageTextures(
      self,
      first: int,
      count: int,
      textures: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBindImageTextures(GLuint
    first, GLsizei count, const GLuint *textures)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBindImageTextures

    Parameters
    ----------

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.

    textures : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'count' unsigned
      ints: GL reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is taken: GL reads
      nothing then.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions_4_5_Core::glBindImageTextures(GLuint first,
    #      GLsizei count, const GLuint *textures)
    textures = self._memoryOf(textures, ctypes.c_uint, False)
    self._memoryHolds(textures, count, 4, 'glBindImageTextures', True)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glBindImageTexturesEjiPKj',
        first, count, textures[0],
    )

  @overload(int, int, object)
  def glBindSamplers(self, first: int, count: int, samplers: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBindSamplers(GLuint first,
    GLsizei count, const GLuint *samplers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBindSamplers

    Parameters
    ----------

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.

    samplers : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'count' unsigned
      ints: GL reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is taken: GL reads
      nothing then.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions_4_5_Core::glBindSamplers(GLuint first, GLsizei
    #      count, const GLuint *samplers)
    samplers = self._memoryOf(samplers, ctypes.c_uint, False)
    self._memoryHolds(samplers, count, 4, 'glBindSamplers', True)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core14glBindSamplersEjiPKj',
        first, count, samplers[0],
    )

  @overload(int, int, object)
  def glBindTextures(self, first: int, count: int, textures: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBindTextures(GLuint first,
    GLsizei count, const GLuint *textures)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBindTextures

    Parameters
    ----------

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.

    textures : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'count' unsigned
      ints: GL reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is taken: GL reads
      nothing then.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions_4_5_Core::glBindTextures(GLuint first, GLsizei
    #      count, const GLuint *textures)
    textures = self._memoryOf(textures, ctypes.c_uint, False)
    self._memoryHolds(textures, count, 4, 'glBindTextures', True)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core14glBindTexturesEjiPKj',
        first, count, textures[0],
    )

  @overload(int, int, int, object, object, object)
  def glBindBuffersRange(
      self,
      target: int,
      first: int,
      count: int,
      buffers: object,
      offsets: object,
      sizes: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBindBuffersRange(GLenum
    target, GLuint first, GLsizei count, const GLuint *buffers, const
    GLintptr *offsets, const GLsizeiptr *sizes)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBindBuffersRange

    Parameters
    ----------

    target : int
      Passed on as it is.

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.

    buffers : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'count' unsigned
      ints: GL reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is taken: GL reads
      nothing then.

    offsets : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'count' bytes:
      GL reads so many there without a look, and a smaller one is refused. Qt
      is handed where it begins. An int is taken as an address and passed on
      as it is, as in C++. None is taken where 'buffers' is None too.

    sizes : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'count' bytes:
      GL reads so many there without a look, and a smaller one is refused. Qt
      is handed where it begins. An int is taken as an address and passed on
      as it is, as in C++. None is taken where 'buffers' is None too.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions_4_5_Core::glBindBuffersRange(GLenum target,
    #      GLuint first, GLsizei count, const GLuint *buffers, const GLintptr
    #      *offsets, const GLsizeiptr *sizes)
    buffers = self._memoryOf(buffers, ctypes.c_uint, False)
    offsets = self._memoryOf(offsets, None, False)
    sizes = self._memoryOf(sizes, None, False)
    self._memoryHolds(buffers, count, 4, 'glBindBuffersRange', True)
    self._memoryHolds(
        offsets, count, 1, 'glBindBuffersRange', buffers[0] is None)
    self._memoryHolds(
        sizes, count, 1, 'glBindBuffersRange', buffers[0] is None)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glBindBuffersRangeEjjiPKjPKl'
        'S3_',
        target, first, count, buffers[0], offsets[0], sizes[0],
    )

  @overload(int, int, int, object)
  def glBindBuffersBase(
      self,
      target: int,
      first: int,
      count: int,
      buffers: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBindBuffersBase(GLenum
    target, GLuint first, GLsizei count, const GLuint *buffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBindBuffersBase

    Parameters
    ----------

    target : int
      Passed on as it is.

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.

    buffers : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'count' unsigned
      ints: GL reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is taken: GL reads
      nothing then.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions_4_5_Core::glBindBuffersBase(GLenum target,
    #      GLuint first, GLsizei count, const GLuint *buffers)
    buffers = self._memoryOf(buffers, ctypes.c_uint, False)
    self._memoryHolds(buffers, count, 4, 'glBindBuffersBase', True)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glBindBuffersBaseEjjiPKj',
        target, first, count, buffers[0],
    )

  @overload(int, int, int, int, int, int, int, int, int, int, object)
  def glClearTexSubImage(
      self,
      texture: int,
      level: int,
      xoffset: int,
      yoffset: int,
      zoffset: int,
      width: int,
      height: int,
      depth: int,
      format: int,
      type: int,
      data: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glClearTexSubImage(GLuint
    texture, GLint level, GLint xoffset, GLint yoffset, GLint zoffset,
    GLsizei width, GLsizei height, GLsizei depth, GLenum format, GLenum type,
    const void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glClearTexSubImage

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

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least one element of
      'format' and 'type': GL reads so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is taken: GL
      reads nothing then.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions_4_5_Core::glClearTexSubImage(GLuint texture,
    #      GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei
    #      width, GLsizei height, GLsizei depth, GLenum format, GLenum type,
    #      const void *data)
    data = self._memoryOf(data, None, False)
    self._glTexelFits(data, 'glClearTexSubImage', format, type, True)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glClearTexSubImageEjiiiiiiij'
        'jPKv',
        texture, level, xoffset, yoffset, zoffset, width, height, depth,
        format, type, data[0],
    )

  @overload(int, int, int, int, object)
  def glClearTexImage(
      self,
      texture: int,
      level: int,
      format: int,
      type: int,
      data: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glClearTexImage(GLuint
    texture, GLint level, GLenum format, GLenum type, const void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glClearTexImage

    Parameters
    ----------

    texture : int
      Passed on as it is.

    level : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least one element of
      'format' and 'type': GL reads so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is taken: GL
      reads nothing then.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions_4_5_Core::glClearTexImage(GLuint texture, GLint
    #      level, GLenum format, GLenum type, const void *data)
    data = self._memoryOf(data, None, False)
    self._glTexelFits(data, 'glClearTexImage', format, type, True)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glClearTexImageEjijjPKv',
        texture, level, format, type, data[0],
    )

  @overload(int, int, object, int)
  def glBufferStorage(
      self,
      target: int,
      size: int,
      data: object,
      flags: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBufferStorage(GLenum
    target, GLsizeiptr size, const void *data, GLbitfield flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBufferStorage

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

    flags : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions_4_5_Core::glBufferStorage(GLenum target,
    #      GLsizeiptr size, const void *data, GLbitfield flags)
    data = self._memoryOf(data, None, False)
    self._memoryHolds(data, size, 1, 'glBufferStorage', True)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glBufferStorageEjlPKvj',
        target, size, data[0], flags,
    )

  def glTextureBarrier(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTextureBarrier()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTextureBarrier
    """
    #  void QOpenGLFunctions_4_5_Core::glTextureBarrier()
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glTextureBarrierEv',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glReadnPixels(GLint x, GLint
    y, GLsizei width, GLsizei height, GLenum format, GLenum type, GLsizei
    bufSize, void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glReadnPixels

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
    #  void QOpenGLFunctions_4_5_Core::glReadnPixels(GLint x, GLint y,
    #      GLsizei width, GLsizei height, GLenum format, GLenum type, GLsizei
    #      bufSize, void *data)
    data = self._memoryOf(data, None, True)
    if self._glUnbound(data, 'glReadnPixels', 0x88ED):
      self._memoryHolds(data, bufSize, 1, 'glReadnPixels')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glReadnPixelsEiiiijjiPv',
        x, y, width, height, format, type, bufSize, data[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetnUniformuiv(GLuint
    program, GLint location, GLsizei bufSize, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetnUniformuiv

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
    #  void QOpenGLFunctions_4_5_Core::glGetnUniformuiv(GLuint program, GLint
    #      location, GLsizei bufSize, GLuint *params)
    params = self._memoryOf(params, ctypes.c_uint, True)
    self._memoryHolds(params, bufSize, 1, 'glGetnUniformuiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glGetnUniformuivEjiiPj',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetnUniformiv(GLuint
    program, GLint location, GLsizei bufSize, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetnUniformiv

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
    #  void QOpenGLFunctions_4_5_Core::glGetnUniformiv(GLuint program, GLint
    #      location, GLsizei bufSize, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(params, bufSize, 1, 'glGetnUniformiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glGetnUniformivEjiiPi',
        program, location, bufSize, params[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetnUniformfv(GLuint
    program, GLint location, GLsizei bufSize, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetnUniformfv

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
    #  void QOpenGLFunctions_4_5_Core::glGetnUniformfv(GLuint program, GLint
    #      location, GLsizei bufSize, GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, True)
    self._memoryHolds(params, bufSize, 1, 'glGetnUniformfv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glGetnUniformfvEjiiPf',
        program, location, bufSize, params[0],
    )

  @overload(int, int, int, object)
  def glGetnUniformdv(
      self,
      program: int,
      location: int,
      bufSize: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetnUniformdv(GLuint
    program, GLint location, GLsizei bufSize, GLdouble *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetnUniformdv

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
    #  void QOpenGLFunctions_4_5_Core::glGetnUniformdv(GLuint program, GLint
    #      location, GLsizei bufSize, GLdouble *params)
    params = self._memoryOf(params, ctypes.c_double, True)
    self._memoryHolds(params, bufSize, 1, 'glGetnUniformdv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glGetnUniformdvEjiiPd',
        program, location, bufSize, params[0],
    )

  @overload(int, int, int, int, int, object)
  def glGetnTexImage(
      self,
      target: int,
      level: int,
      format: int,
      type: int,
      bufSize: int,
      pixels: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetnTexImage(GLenum target,
    GLint level, GLenum format, GLenum type, GLsizei bufSize, void *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetnTexImage

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    pixels : object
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
    #  void QOpenGLFunctions_4_5_Core::glGetnTexImage(GLenum target, GLint
    #      level, GLenum format, GLenum type, GLsizei bufSize, void *pixels)
    pixels = self._memoryOf(pixels, None, True)
    if self._glUnbound(pixels, 'glGetnTexImage', 0x88ED):
      self._memoryHolds(pixels, bufSize, 1, 'glGetnTexImage')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core14glGetnTexImageEjijjiPv',
        target, level, format, type, bufSize, pixels[0],
    )

  @overload(int, int, int, object)
  def glGetnCompressedTexImage(
      self,
      target: int,
      lod: int,
      bufSize: int,
      pixels: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetnCompressedTexImage(GLenum target, GLint
    lod, GLsizei bufSize, void *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    lod : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    pixels : object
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
    #  void QOpenGLFunctions_4_5_Core::glGetnCompressedTexImage(GLenum
    #      target, GLint lod, GLsizei bufSize, void *pixels)
    pixels = self._memoryOf(pixels, None, True)
    if self._glUnbound(pixels, 'glGetnCompressedTexImage', 0x88ED):
      self._memoryHolds(pixels, bufSize, 1, 'glGetnCompressedTexImage')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core24glGetnCompressedTexImageEjii'
        'Pv',
        target, lod, bufSize, pixels[0],
    )

  def glGetGraphicsResetStatus(self) -> int:
    """
    Calls Qt's 'GLenum
    QOpenGLFunctions_4_5_Core::glGetGraphicsResetStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html
    """
    #  GLenum QOpenGLFunctions_4_5_Core::glGetGraphicsResetStatus()
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core24glGetGraphicsResetStatusEv',
    )

  @overload(int, int, int, int, int, int, int, int, int, object)
  def glGetCompressedTextureSubImage(
      self,
      texture: int,
      level: int,
      xoffset: int,
      yoffset: int,
      zoffset: int,
      width: int,
      height: int,
      depth: int,
      bufSize: int,
      pixels: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetCompressedTextureSubImage(GLuint texture,
    GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei width,
    GLsizei height, GLsizei depth, GLsizei bufSize, void *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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

    bufSize : int
      Passed on as it is.

    pixels : object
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
    #  void QOpenGLFunctions_4_5_Core::glGetCompressedTextureSubImage(GLuint
    #      texture, GLint level, GLint xoffset, GLint yoffset, GLint zoffset,
    #      GLsizei width, GLsizei height, GLsizei depth, GLsizei bufSize,
    #      void *pixels)
    pixels = self._memoryOf(pixels, None, True)
    if self._glUnbound(pixels, 'glGetCompressedTextureSubImage', 0x88ED):
      self._memoryHolds(pixels, bufSize, 1, 'glGetCompressedTextureSubImage')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core30glGetCompressedTextureSubIma'
        'geEjiiiiiiiiPv',
        texture, level, xoffset, yoffset, zoffset, width, height, depth,
        bufSize, pixels[0],
    )

  @overload(int, int, int, int, int, int, int, int, int, int, int, object)
  def glGetTextureSubImage(
      self,
      texture: int,
      level: int,
      xoffset: int,
      yoffset: int,
      zoffset: int,
      width: int,
      height: int,
      depth: int,
      format: int,
      type: int,
      bufSize: int,
      pixels: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetTextureSubImage(GLuint
    texture, GLint level, GLint xoffset, GLint yoffset, GLint zoffset,
    GLsizei width, GLsizei height, GLsizei depth, GLenum format, GLenum type,
    GLsizei bufSize, void *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    pixels : object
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
    #  void QOpenGLFunctions_4_5_Core::glGetTextureSubImage(GLuint texture,
    #      GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei
    #      width, GLsizei height, GLsizei depth, GLenum format, GLenum type,
    #      GLsizei bufSize, void *pixels)
    pixels = self._memoryOf(pixels, None, True)
    if self._glUnbound(pixels, 'glGetTextureSubImage', 0x88ED):
      self._memoryHolds(pixels, bufSize, 1, 'glGetTextureSubImage')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glGetTextureSubImageEjiiiiii'
        'ijjiPv',
        texture, level, xoffset, yoffset, zoffset, width, height, depth,
        format, type, bufSize, pixels[0],
    )

  @overload(int)
  def glMemoryBarrierByRegion(self, barriers: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glMemoryBarrierByRegion(GLbitfield barriers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    barriers : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glMemoryBarrierByRegion(GLbitfield
    #      barriers)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core23glMemoryBarrierByRegionEj',
        barriers,
    )

  @overload(int, int, object)
  def glCreateQueries(self, target: int, n: int, ids: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glCreateQueries(GLenum
    target, GLsizei n, GLuint *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glCreateQueries

    Parameters
    ----------

    target : int
      Passed on as it is.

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
    #  void QOpenGLFunctions_4_5_Core::glCreateQueries(GLenum target, GLsizei
    #      n, GLuint *ids)
    ids = self._memoryOf(ids, ctypes.c_uint, True)
    self._memoryHolds(ids, n, 4, 'glCreateQueries')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glCreateQueriesEjiPj',
        target, n, ids[0],
    )

  @overload(int, object)
  def glCreateProgramPipelines(self, n: int, pipelines: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glCreateProgramPipelines(GLsizei n, GLuint
    *pipelines)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glCreateProgramPipelines(GLsizei n,
    #      GLuint *pipelines)
    pipelines = self._memoryOf(pipelines, ctypes.c_uint, True)
    self._memoryHolds(pipelines, n, 4, 'glCreateProgramPipelines')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core24glCreateProgramPipelinesEiPj',
        n, pipelines[0],
    )

  @overload(int, object)
  def glCreateSamplers(self, n: int, samplers: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glCreateSamplers(GLsizei n,
    GLuint *samplers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glCreateSamplers

    Parameters
    ----------

    n : int
      Passed on as it is.

    samplers : object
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
    #  void QOpenGLFunctions_4_5_Core::glCreateSamplers(GLsizei n, GLuint
    #      *samplers)
    samplers = self._memoryOf(samplers, ctypes.c_uint, True)
    self._memoryHolds(samplers, n, 4, 'glCreateSamplers')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glCreateSamplersEiPj',
        n, samplers[0],
    )

  @overload(int, int, int, object)
  def glGetVertexArrayIndexed64iv(
      self,
      vaobj: int,
      index: int,
      pname: int,
      param: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetVertexArrayIndexed64iv(GLuint vaobj,
    GLuint index, GLenum pname, GLint64 *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    vaobj : int
      Passed on as it is.

    index : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : object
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
    #  void QOpenGLFunctions_4_5_Core::glGetVertexArrayIndexed64iv(GLuint
    #      vaobj, GLuint index, GLenum pname, GLint64 *param)
    param = self._memoryOf(param, ctypes.c_longlong, True)
    self._memoryHolds(
        param, self._glCount('vertexarrayi', pname), 8,
        'glGetVertexArrayIndexed64iv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core27glGetVertexArrayIndexed64ivE'
        'jjjPl',
        vaobj, index, pname, param[0],
    )

  @overload(int, int, int, object)
  def glGetVertexArrayIndexediv(
      self,
      vaobj: int,
      index: int,
      pname: int,
      param: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetVertexArrayIndexediv(GLuint vaobj, GLuint
    index, GLenum pname, GLint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    vaobj : int
      Passed on as it is.

    index : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : object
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
    #  void QOpenGLFunctions_4_5_Core::glGetVertexArrayIndexediv(GLuint
    #      vaobj, GLuint index, GLenum pname, GLint *param)
    param = self._memoryOf(param, ctypes.c_int, True)
    self._memoryHolds(
        param, self._glCount('vertexarrayi', pname), 4,
        'glGetVertexArrayIndexediv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glGetVertexArrayIndexedivEjj'
        'jPi',
        vaobj, index, pname, param[0],
    )

  @overload(int, int, object)
  def glGetVertexArrayiv(
      self,
      vaobj: int,
      pname: int,
      param: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetVertexArrayiv(GLuint
    vaobj, GLenum pname, GLint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetVertexArrayiv

    Parameters
    ----------

    vaobj : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : object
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
    #  void QOpenGLFunctions_4_5_Core::glGetVertexArrayiv(GLuint vaobj,
    #      GLenum pname, GLint *param)
    param = self._memoryOf(param, ctypes.c_int, True)
    self._memoryHolds(
        param, self._glCount('vertexarray', pname), 4, 'glGetVertexArrayiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glGetVertexArrayivEjjPi',
        vaobj, pname, param[0],
    )

  @overload(int, int, int)
  def glVertexArrayBindingDivisor(
      self,
      vaobj: int,
      bindingindex: int,
      divisor: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glVertexArrayBindingDivisor(GLuint vaobj,
    GLuint bindingindex, GLuint divisor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    vaobj : int
      Passed on as it is.

    bindingindex : int
      Passed on as it is.

    divisor : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glVertexArrayBindingDivisor(GLuint
    #      vaobj, GLuint bindingindex, GLuint divisor)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core27glVertexArrayBindingDivisorE'
        'jjj',
        vaobj, bindingindex, divisor,
    )

  @overload(int, int, int, int, int)
  def glVertexArrayAttribLFormat(
      self,
      vaobj: int,
      attribindex: int,
      size: int,
      type: int,
      relativeoffset: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glVertexArrayAttribLFormat(GLuint vaobj,
    GLuint attribindex, GLint size, GLenum type, GLuint relativeoffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    vaobj : int
      Passed on as it is.

    attribindex : int
      Passed on as it is.

    size : int
      Passed on as it is.

    type : int
      Passed on as it is.

    relativeoffset : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glVertexArrayAttribLFormat(GLuint
    #      vaobj, GLuint attribindex, GLint size, GLenum type, GLuint
    #      relativeoffset)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core26glVertexArrayAttribLFormatEj'
        'jijj',
        vaobj, attribindex, size, type, relativeoffset,
    )

  @overload(int, int, int, int, int)
  def glVertexArrayAttribIFormat(
      self,
      vaobj: int,
      attribindex: int,
      size: int,
      type: int,
      relativeoffset: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glVertexArrayAttribIFormat(GLuint vaobj,
    GLuint attribindex, GLint size, GLenum type, GLuint relativeoffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    vaobj : int
      Passed on as it is.

    attribindex : int
      Passed on as it is.

    size : int
      Passed on as it is.

    type : int
      Passed on as it is.

    relativeoffset : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glVertexArrayAttribIFormat(GLuint
    #      vaobj, GLuint attribindex, GLint size, GLenum type, GLuint
    #      relativeoffset)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core26glVertexArrayAttribIFormatEj'
        'jijj',
        vaobj, attribindex, size, type, relativeoffset,
    )

  @overload(int, int, int, int, int, int)
  def glVertexArrayAttribFormat(
      self,
      vaobj: int,
      attribindex: int,
      size: int,
      type: int,
      normalized: int,
      relativeoffset: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glVertexArrayAttribFormat(GLuint vaobj, GLuint
    attribindex, GLint size, GLenum type, GLboolean normalized, GLuint
    relativeoffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    vaobj : int
      Passed on as it is.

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
    #  void QOpenGLFunctions_4_5_Core::glVertexArrayAttribFormat(GLuint
    #      vaobj, GLuint attribindex, GLint size, GLenum type, GLboolean
    #      normalized, GLuint relativeoffset)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glVertexArrayAttribFormatEjj'
        'ijhj',
        vaobj, attribindex, size, type, normalized, relativeoffset,
    )

  @overload(int, int, int)
  def glVertexArrayAttribBinding(
      self,
      vaobj: int,
      attribindex: int,
      bindingindex: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glVertexArrayAttribBinding(GLuint vaobj,
    GLuint attribindex, GLuint bindingindex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    vaobj : int
      Passed on as it is.

    attribindex : int
      Passed on as it is.

    bindingindex : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glVertexArrayAttribBinding(GLuint
    #      vaobj, GLuint attribindex, GLuint bindingindex)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core26glVertexArrayAttribBindingEj'
        'jj',
        vaobj, attribindex, bindingindex,
    )

  @overload(int, int, int, object, object, object)
  def glVertexArrayVertexBuffers(
      self,
      vaobj: int,
      first: int,
      count: int,
      buffers: object,
      offsets: object,
      strides: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glVertexArrayVertexBuffers(GLuint vaobj,
    GLuint first, GLsizei count, const GLuint *buffers, const GLintptr
    *offsets, const GLsizei *strides)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    vaobj : int
      Passed on as it is.

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.

    buffers : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'count' unsigned
      ints: GL reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is taken: GL reads
      nothing then.

    offsets : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'count' bytes:
      GL reads so many there without a look, and a smaller one is refused. Qt
      is handed where it begins. An int is taken as an address and passed on
      as it is, as in C++. None is taken where 'buffers' is None too.

    strides : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'count' ints: GL
      reads so many there without a look, and a smaller one is refused. Qt is
      handed where it begins. A list or tuple of numbers is made into numbers
      as C has them for the call. An int is taken as an address and passed on
      as it is, as in C++. None is taken where 'buffers' is None too.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions_4_5_Core::glVertexArrayVertexBuffers(GLuint
    #      vaobj, GLuint first, GLsizei count, const GLuint *buffers, const
    #      GLintptr *offsets, const GLsizei *strides)
    buffers = self._memoryOf(buffers, ctypes.c_uint, False)
    offsets = self._memoryOf(offsets, None, False)
    strides = self._memoryOf(strides, ctypes.c_int, False)
    self._memoryHolds(buffers, count, 4, 'glVertexArrayVertexBuffers', True)
    self._memoryHolds(
        offsets, count, 1, 'glVertexArrayVertexBuffers', buffers[0] is None)
    self._memoryHolds(
        strides, count, 4, 'glVertexArrayVertexBuffers', buffers[0] is None)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core26glVertexArrayVertexBuffersEj'
        'jiPKjPKlPKi',
        vaobj, first, count, buffers[0], offsets[0], strides[0],
    )

  @overload(int, int, int, int, int)
  def glVertexArrayVertexBuffer(
      self,
      vaobj: int,
      bindingindex: int,
      buffer: int,
      offset: int,
      stride: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glVertexArrayVertexBuffer(GLuint vaobj, GLuint
    bindingindex, GLuint buffer, GLintptr offset, GLsizei stride)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    vaobj : int
      Passed on as it is.

    bindingindex : int
      Passed on as it is.

    buffer : int
      Passed on as it is.

    offset : int
      Passed on as it is.

    stride : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glVertexArrayVertexBuffer(GLuint
    #      vaobj, GLuint bindingindex, GLuint buffer, GLintptr offset,
    #      GLsizei stride)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glVertexArrayVertexBufferEjj'
        'jli',
        vaobj, bindingindex, buffer, offset, stride,
    )

  @overload(int, int)
  def glVertexArrayElementBuffer(self, vaobj: int, buffer: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glVertexArrayElementBuffer(GLuint vaobj,
    GLuint buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    vaobj : int
      Passed on as it is.

    buffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glVertexArrayElementBuffer(GLuint
    #      vaobj, GLuint buffer)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core26glVertexArrayElementBufferEj'
        'j',
        vaobj, buffer,
    )

  @overload(int, int)
  def glEnableVertexArrayAttrib(self, vaobj: int, index: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glEnableVertexArrayAttrib(GLuint vaobj, GLuint
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    vaobj : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glEnableVertexArrayAttrib(GLuint
    #      vaobj, GLuint index)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glEnableVertexArrayAttribEjj',
        vaobj, index,
    )

  @overload(int, int)
  def glDisableVertexArrayAttrib(self, vaobj: int, index: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glDisableVertexArrayAttrib(GLuint vaobj,
    GLuint index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    vaobj : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glDisableVertexArrayAttrib(GLuint
    #      vaobj, GLuint index)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core26glDisableVertexArrayAttribEj'
        'j',
        vaobj, index,
    )

  @overload(int, object)
  def glCreateVertexArrays(self, n: int, arrays: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glCreateVertexArrays(GLsizei
    n, GLuint *arrays)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glCreateVertexArrays(GLsizei n, GLuint
    #      *arrays)
    arrays = self._memoryOf(arrays, ctypes.c_uint, True)
    self._memoryHolds(arrays, n, 4, 'glCreateVertexArrays')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glCreateVertexArraysEiPj',
        n, arrays[0],
    )

  @overload(int, int, object)
  def glGetTextureParameteriv(
      self,
      texture: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetTextureParameteriv(GLuint texture, GLenum
    pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    texture : int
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
    #  void QOpenGLFunctions_4_5_Core::glGetTextureParameteriv(GLuint
    #      texture, GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('texparameter', pname), 4,
        'glGetTextureParameteriv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core23glGetTextureParameterivEjjPi',
        texture, pname, params[0],
    )

  @overload(int, int, object)
  def glGetTextureParameterIuiv(
      self,
      texture: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetTextureParameterIuiv(GLuint texture,
    GLenum pname, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    texture : int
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
    #  void QOpenGLFunctions_4_5_Core::glGetTextureParameterIuiv(GLuint
    #      texture, GLenum pname, GLuint *params)
    params = self._memoryOf(params, ctypes.c_uint, True)
    self._memoryHolds(
        params, self._glCount('texparameter', pname), 4,
        'glGetTextureParameterIuiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glGetTextureParameterIuivEjj'
        'Pj',
        texture, pname, params[0],
    )

  @overload(int, int, object)
  def glGetTextureParameterIiv(
      self,
      texture: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetTextureParameterIiv(GLuint texture,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    texture : int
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
    #  void QOpenGLFunctions_4_5_Core::glGetTextureParameterIiv(GLuint
    #      texture, GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('texparameter', pname), 4,
        'glGetTextureParameterIiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core24glGetTextureParameterIivEjjP'
        'i',
        texture, pname, params[0],
    )

  @overload(int, int, object)
  def glGetTextureParameterfv(
      self,
      texture: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetTextureParameterfv(GLuint texture, GLenum
    pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    texture : int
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
    #  void QOpenGLFunctions_4_5_Core::glGetTextureParameterfv(GLuint
    #      texture, GLenum pname, GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, True)
    self._memoryHolds(
        params, self._glCount('texparameter', pname), 4,
        'glGetTextureParameterfv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core23glGetTextureParameterfvEjjPf',
        texture, pname, params[0],
    )

  @overload(int, int, int, object)
  def glGetTextureLevelParameteriv(
      self,
      texture: int,
      level: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetTextureLevelParameteriv(GLuint texture,
    GLint level, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    texture : int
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
    #  void QOpenGLFunctions_4_5_Core::glGetTextureLevelParameteriv(GLuint
    #      texture, GLint level, GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('texlevel', pname), 4,
        'glGetTextureLevelParameteriv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core28glGetTextureLevelParameteriv'
        'EjijPi',
        texture, level, pname, params[0],
    )

  @overload(int, int, int, object)
  def glGetTextureLevelParameterfv(
      self,
      texture: int,
      level: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetTextureLevelParameterfv(GLuint texture,
    GLint level, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    texture : int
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
    #  void QOpenGLFunctions_4_5_Core::glGetTextureLevelParameterfv(GLuint
    #      texture, GLint level, GLenum pname, GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, True)
    self._memoryHolds(
        params, self._glCount('texlevel', pname), 4,
        'glGetTextureLevelParameterfv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core28glGetTextureLevelParameterfv'
        'EjijPf',
        texture, level, pname, params[0],
    )

  @overload(int, int, int, object)
  def glGetCompressedTextureImage(
      self,
      texture: int,
      level: int,
      bufSize: int,
      pixels: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetCompressedTextureImage(GLuint texture,
    GLint level, GLsizei bufSize, void *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    level : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    pixels : object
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
    #  void QOpenGLFunctions_4_5_Core::glGetCompressedTextureImage(GLuint
    #      texture, GLint level, GLsizei bufSize, void *pixels)
    pixels = self._memoryOf(pixels, None, True)
    if self._glUnbound(pixels, 'glGetCompressedTextureImage', 0x88ED):
      self._memoryHolds(pixels, bufSize, 1, 'glGetCompressedTextureImage')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core27glGetCompressedTextureImageE'
        'jiiPv',
        texture, level, bufSize, pixels[0],
    )

  @overload(int, int, int, int, int, object)
  def glGetTextureImage(
      self,
      texture: int,
      level: int,
      format: int,
      type: int,
      bufSize: int,
      pixels: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glGetTextureImage(GLuint
    texture, GLint level, GLenum format, GLenum type, GLsizei bufSize, void
    *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glGetTextureImage

    Parameters
    ----------

    texture : int
      Passed on as it is.

    level : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    pixels : object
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
    #  void QOpenGLFunctions_4_5_Core::glGetTextureImage(GLuint texture,
    #      GLint level, GLenum format, GLenum type, GLsizei bufSize, void
    #      *pixels)
    pixels = self._memoryOf(pixels, None, True)
    if self._glUnbound(pixels, 'glGetTextureImage', 0x88ED):
      self._memoryHolds(pixels, bufSize, 1, 'glGetTextureImage')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glGetTextureImageEjijjiPv',
        texture, level, format, type, bufSize, pixels[0],
    )

  @overload(int, int)
  def glBindTextureUnit(self, unit: int, texture: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBindTextureUnit(GLuint
    unit, GLuint texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glBindTextureUnit

    Parameters
    ----------

    unit : int
      Passed on as it is.

    texture : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glBindTextureUnit(GLuint unit, GLuint
    #      texture)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glBindTextureUnitEjj',
        unit, texture,
    )

  @overload(int)
  def glGenerateTextureMipmap(self, texture: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGenerateTextureMipmap(GLuint texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    texture : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glGenerateTextureMipmap(GLuint
    #      texture)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core23glGenerateTextureMipmapEj',
        texture,
    )

  @overload(int, int, object)
  def glTextureParameteriv(
      self,
      texture: int,
      pname: int,
      param: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTextureParameteriv(GLuint
    texture, GLenum pname, const GLint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    texture : int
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
    #  void QOpenGLFunctions_4_5_Core::glTextureParameteriv(GLuint texture,
    #      GLenum pname, const GLint *param)
    param = self._memoryOf(param, ctypes.c_int, False)
    self._memoryHolds(
        param, self._glCount('texparameter', pname), 4,
        'glTextureParameteriv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glTextureParameterivEjjPKi',
        texture, pname, param[0],
    )

  @overload(int, int, object)
  def glTextureParameterIuiv(
      self,
      texture: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTextureParameterIuiv(GLuint
    texture, GLenum pname, const GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    texture : int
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
    #  void QOpenGLFunctions_4_5_Core::glTextureParameterIuiv(GLuint texture,
    #      GLenum pname, const GLuint *params)
    params = self._memoryOf(params, ctypes.c_uint, False)
    self._memoryHolds(
        params, self._glCount('texparameter', pname), 4,
        'glTextureParameterIuiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core22glTextureParameterIuivEjjPKj',
        texture, pname, params[0],
    )

  @overload(int, int, object)
  def glTextureParameterIiv(
      self,
      texture: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTextureParameterIiv(GLuint
    texture, GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    texture : int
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
    #  void QOpenGLFunctions_4_5_Core::glTextureParameterIiv(GLuint texture,
    #      GLenum pname, const GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self._memoryHolds(
        params, self._glCount('texparameter', pname), 4,
        'glTextureParameterIiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core21glTextureParameterIivEjjPKi',
        texture, pname, params[0],
    )

  @overload(int, int, int)
  def glTextureParameteri(
      self,
      texture: int,
      pname: int,
      param: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTextureParameteri(GLuint
    texture, GLenum pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTextureParameteri

    Parameters
    ----------

    texture : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glTextureParameteri(GLuint texture,
    #      GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glTextureParameteriEjji',
        texture, pname, param,
    )

  @overload(int, int, object)
  def glTextureParameterfv(
      self,
      texture: int,
      pname: int,
      param: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTextureParameterfv(GLuint
    texture, GLenum pname, const GLfloat *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    texture : int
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
    #  void QOpenGLFunctions_4_5_Core::glTextureParameterfv(GLuint texture,
    #      GLenum pname, const GLfloat *param)
    param = self._memoryOf(param, ctypes.c_float, False)
    self._memoryHolds(
        param, self._glCount('texparameter', pname), 4,
        'glTextureParameterfv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glTextureParameterfvEjjPKf',
        texture, pname, param[0],
    )

  @overload(int, int, float)
  def glTextureParameterf(
      self,
      texture: int,
      pname: int,
      param: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTextureParameterf(GLuint
    texture, GLenum pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTextureParameterf

    Parameters
    ----------

    texture : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glTextureParameterf(GLuint texture,
    #      GLenum pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glTextureParameterfEjjf',
        texture, pname, param,
    )

  @overload(int, int, int, int, int, int, int, int, int)
  def glCopyTextureSubImage3D(
      self,
      texture: int,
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glCopyTextureSubImage3D(GLuint texture, GLint
    level, GLint xoffset, GLint yoffset, GLint zoffset, GLint x, GLint y,
    GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glCopyTextureSubImage3D(GLuint
    #      texture, GLint level, GLint xoffset, GLint yoffset, GLint zoffset,
    #      GLint x, GLint y, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core23glCopyTextureSubImage3DEjiii'
        'iiiii',
        texture, level, xoffset, yoffset, zoffset, x, y, width, height,
    )

  @overload(int, int, int, int, int, int, int, int)
  def glCopyTextureSubImage2D(
      self,
      texture: int,
      level: int,
      xoffset: int,
      yoffset: int,
      x: int,
      y: int,
      width: int,
      height: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glCopyTextureSubImage2D(GLuint texture, GLint
    level, GLint xoffset, GLint yoffset, GLint x, GLint y, GLsizei width,
    GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glCopyTextureSubImage2D(GLuint
    #      texture, GLint level, GLint xoffset, GLint yoffset, GLint x, GLint
    #      y, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core23glCopyTextureSubImage2DEjiii'
        'iiii',
        texture, level, xoffset, yoffset, x, y, width, height,
    )

  @overload(int, int, int, int, int, int)
  def glCopyTextureSubImage1D(
      self,
      texture: int,
      level: int,
      xoffset: int,
      x: int,
      y: int,
      width: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glCopyTextureSubImage1D(GLuint texture, GLint
    level, GLint xoffset, GLint x, GLint y, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    texture : int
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
    #  void QOpenGLFunctions_4_5_Core::glCopyTextureSubImage1D(GLuint
    #      texture, GLint level, GLint xoffset, GLint x, GLint y, GLsizei
    #      width)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core23glCopyTextureSubImage1DEjiii'
        'ii',
        texture, level, xoffset, x, y, width,
    )

  @overload(int, int, int, int, int, int, int, int, int, int, object)
  def glCompressedTextureSubImage3D(
      self,
      texture: int,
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glCompressedTextureSubImage3D(GLuint texture,
    GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei width,
    GLsizei height, GLsizei depth, GLenum format, GLsizei imageSize, const
    void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glCompressedTextureSubImage3D(GLuint
    #      texture, GLint level, GLint xoffset, GLint yoffset, GLint zoffset,
    #      GLsizei width, GLsizei height, GLsizei depth, GLenum format,
    #      GLsizei imageSize, const void *data)
    data = self._memoryOf(data, None, False)
    if self._glUnbound(data, 'glCompressedTextureSubImage3D', 0x88EF):
      self._memoryHolds(data, imageSize, 1, 'glCompressedTextureSubImage3D')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core29glCompressedTextureSubImage3'
        'DEjiiiiiiijiPKv',
        texture, level, xoffset, yoffset, zoffset, width, height, depth,
        format, imageSize, data[0],
    )

  @overload(int, int, int, int, int, int, int, int, object)
  def glCompressedTextureSubImage2D(
      self,
      texture: int,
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glCompressedTextureSubImage2D(GLuint texture,
    GLint level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei height,
    GLenum format, GLsizei imageSize, const void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glCompressedTextureSubImage2D(GLuint
    #      texture, GLint level, GLint xoffset, GLint yoffset, GLsizei width,
    #      GLsizei height, GLenum format, GLsizei imageSize, const void
    #      *data)
    data = self._memoryOf(data, None, False)
    if self._glUnbound(data, 'glCompressedTextureSubImage2D', 0x88EF):
      self._memoryHolds(data, imageSize, 1, 'glCompressedTextureSubImage2D')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core29glCompressedTextureSubImage2'
        'DEjiiiiijiPKv',
        texture, level, xoffset, yoffset, width, height, format, imageSize,
        data[0],
    )

  @overload(int, int, int, int, int, int, object)
  def glCompressedTextureSubImage1D(
      self,
      texture: int,
      level: int,
      xoffset: int,
      width: int,
      format: int,
      imageSize: int,
      data: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glCompressedTextureSubImage1D(GLuint texture,
    GLint level, GLint xoffset, GLsizei width, GLenum format, GLsizei
    imageSize, const void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    level : int
      Passed on as it is.

    xoffset : int
      Passed on as it is.

    width : int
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
    #  void QOpenGLFunctions_4_5_Core::glCompressedTextureSubImage1D(GLuint
    #      texture, GLint level, GLint xoffset, GLsizei width, GLenum format,
    #      GLsizei imageSize, const void *data)
    data = self._memoryOf(data, None, False)
    if self._glUnbound(data, 'glCompressedTextureSubImage1D', 0x88EF):
      self._memoryHolds(data, imageSize, 1, 'glCompressedTextureSubImage1D')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core29glCompressedTextureSubImage1'
        'DEjiiijiPKv',
        texture, level, xoffset, width, format, imageSize, data[0],
    )

  @overload(int, int, int, int, int, int, int, int, int, int, object)
  def glTextureSubImage3D(
      self,
      texture: int,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTextureSubImage3D(GLuint
    texture, GLint level, GLint xoffset, GLint yoffset, GLint zoffset,
    GLsizei width, GLsizei height, GLsizei depth, GLenum format, GLenum type,
    const void *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTextureSubImage3D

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
    #  void QOpenGLFunctions_4_5_Core::glTextureSubImage3D(GLuint texture,
    #      GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei
    #      width, GLsizei height, GLsizei depth, GLenum format, GLenum type,
    #      const void *pixels)
    pixels = self._memoryOf(pixels, None, False)
    self._glPixelsFit(
        pixels, 'glTextureSubImage3D', False, width, height, depth, format,
        type, images=True)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glTextureSubImage3DEjiiiiiii'
        'jjPKv',
        texture, level, xoffset, yoffset, zoffset, width, height, depth,
        format, type, pixels[0],
    )

  @overload(int, int, int, int, int, int, int, int, object)
  def glTextureSubImage2D(
      self,
      texture: int,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTextureSubImage2D(GLuint
    texture, GLint level, GLint xoffset, GLint yoffset, GLsizei width,
    GLsizei height, GLenum format, GLenum type, const void *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTextureSubImage2D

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
    #  void QOpenGLFunctions_4_5_Core::glTextureSubImage2D(GLuint texture,
    #      GLint level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei
    #      height, GLenum format, GLenum type, const void *pixels)
    pixels = self._memoryOf(pixels, None, False)
    self._glPixelsFit(
        pixels, 'glTextureSubImage2D', False, width, height, 1, format, type)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glTextureSubImage2DEjiiiiijj'
        'PKv',
        texture, level, xoffset, yoffset, width, height, format, type,
        pixels[0],
    )

  @overload(int, int, int, int, int, int, object)
  def glTextureSubImage1D(
      self,
      texture: int,
      level: int,
      xoffset: int,
      width: int,
      format: int,
      type: int,
      pixels: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTextureSubImage1D(GLuint
    texture, GLint level, GLint xoffset, GLsizei width, GLenum format, GLenum
    type, const void *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTextureSubImage1D

    Parameters
    ----------

    texture : int
      Passed on as it is.

    level : int
      Passed on as it is.

    xoffset : int
      Passed on as it is.

    width : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    pixels : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least the picture of
      'width' in 'format' and 'type', its rows as GL's unpack state lays them
      out (GL is asked): GL reads so many there without a look, and a smaller
      one is refused. Qt is handed where it begins. An int is taken as an
      address and passed on as it is, as in C++. None is refused where GL
      reads anything. Where a pixel unpack buffer is bound, GL takes an
      offset into it instead: an int, or None for 0, and memory is refused.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything, or memory where a buffer is bound and GL takes an
      offset.
    """
    #  void QOpenGLFunctions_4_5_Core::glTextureSubImage1D(GLuint texture,
    #      GLint level, GLint xoffset, GLsizei width, GLenum format, GLenum
    #      type, const void *pixels)
    pixels = self._memoryOf(pixels, None, False)
    self._glPixelsFit(
        pixels, 'glTextureSubImage1D', False, width, 1, 1, format, type)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core19glTextureSubImage1DEjiiijjPK'
        'v',
        texture, level, xoffset, width, format, type, pixels[0],
    )

  @overload(int, int, int, int, int, int, int)
  def glTextureStorage3DMultisample(
      self,
      texture: int,
      samples: int,
      internalformat: int,
      width: int,
      height: int,
      depth: int,
      fixedsamplelocations: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glTextureStorage3DMultisample(GLuint texture,
    GLsizei samples, GLenum internalformat, GLsizei width, GLsizei height,
    GLsizei depth, GLboolean fixedsamplelocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    texture : int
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
    #  void QOpenGLFunctions_4_5_Core::glTextureStorage3DMultisample(GLuint
    #      texture, GLsizei samples, GLenum internalformat, GLsizei width,
    #      GLsizei height, GLsizei depth, GLboolean fixedsamplelocations)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core29glTextureStorage3DMultisampl'
        'eEjijiiih',
        texture, samples, internalformat, width, height, depth,
        fixedsamplelocations,
    )

  @overload(int, int, int, int, int, int)
  def glTextureStorage2DMultisample(
      self,
      texture: int,
      samples: int,
      internalformat: int,
      width: int,
      height: int,
      fixedsamplelocations: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glTextureStorage2DMultisample(GLuint texture,
    GLsizei samples, GLenum internalformat, GLsizei width, GLsizei height,
    GLboolean fixedsamplelocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    texture : int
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
    #  void QOpenGLFunctions_4_5_Core::glTextureStorage2DMultisample(GLuint
    #      texture, GLsizei samples, GLenum internalformat, GLsizei width,
    #      GLsizei height, GLboolean fixedsamplelocations)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core29glTextureStorage2DMultisampl'
        'eEjijiih',
        texture, samples, internalformat, width, height,
        fixedsamplelocations,
    )

  @overload(int, int, int, int, int, int)
  def glTextureStorage3D(
      self,
      texture: int,
      levels: int,
      internalformat: int,
      width: int,
      height: int,
      depth: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTextureStorage3D(GLuint
    texture, GLsizei levels, GLenum internalformat, GLsizei width, GLsizei
    height, GLsizei depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTextureStorage3D

    Parameters
    ----------

    texture : int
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
    #  void QOpenGLFunctions_4_5_Core::glTextureStorage3D(GLuint texture,
    #      GLsizei levels, GLenum internalformat, GLsizei width, GLsizei
    #      height, GLsizei depth)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glTextureStorage3DEjijiii',
        texture, levels, internalformat, width, height, depth,
    )

  @overload(int, int, int, int, int)
  def glTextureStorage2D(
      self,
      texture: int,
      levels: int,
      internalformat: int,
      width: int,
      height: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTextureStorage2D(GLuint
    texture, GLsizei levels, GLenum internalformat, GLsizei width, GLsizei
    height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTextureStorage2D

    Parameters
    ----------

    texture : int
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
    #  void QOpenGLFunctions_4_5_Core::glTextureStorage2D(GLuint texture,
    #      GLsizei levels, GLenum internalformat, GLsizei width, GLsizei
    #      height)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glTextureStorage2DEjijii',
        texture, levels, internalformat, width, height,
    )

  @overload(int, int, int, int)
  def glTextureStorage1D(
      self,
      texture: int,
      levels: int,
      internalformat: int,
      width: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTextureStorage1D(GLuint
    texture, GLsizei levels, GLenum internalformat, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTextureStorage1D

    Parameters
    ----------

    texture : int
      Passed on as it is.

    levels : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    width : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glTextureStorage1D(GLuint texture,
    #      GLsizei levels, GLenum internalformat, GLsizei width)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glTextureStorage1DEjiji',
        texture, levels, internalformat, width,
    )

  @overload(int, int, int, int, int)
  def glTextureBufferRange(
      self,
      texture: int,
      internalformat: int,
      buffer: int,
      offset: int,
      size: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTextureBufferRange(GLuint
    texture, GLenum internalformat, GLuint buffer, GLintptr offset, GLsizei
    size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    texture : int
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
    #  void QOpenGLFunctions_4_5_Core::glTextureBufferRange(GLuint texture,
    #      GLenum internalformat, GLuint buffer, GLintptr offset, GLsizei
    #      size)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glTextureBufferRangeEjjjli',
        texture, internalformat, buffer, offset, size,
    )

  @overload(int, int, int)
  def glTextureBuffer(
      self,
      texture: int,
      internalformat: int,
      buffer: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glTextureBuffer(GLuint
    texture, GLenum internalformat, GLuint buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glTextureBuffer

    Parameters
    ----------

    texture : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    buffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glTextureBuffer(GLuint texture, GLenum
    #      internalformat, GLuint buffer)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glTextureBufferEjjj',
        texture, internalformat, buffer,
    )

  @overload(int, int, object)
  def glCreateTextures(self, target: int, n: int, textures: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glCreateTextures(GLenum
    target, GLsizei n, GLuint *textures)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glCreateTextures

    Parameters
    ----------

    target : int
      Passed on as it is.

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
    #  void QOpenGLFunctions_4_5_Core::glCreateTextures(GLenum target,
    #      GLsizei n, GLuint *textures)
    textures = self._memoryOf(textures, ctypes.c_uint, True)
    self._memoryHolds(textures, n, 4, 'glCreateTextures')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glCreateTexturesEjiPj',
        target, n, textures[0],
    )

  @overload(int, int, object)
  def glGetNamedRenderbufferParameteriv(
      self,
      renderbuffer: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetNamedRenderbufferParameteriv(GLuint
    renderbuffer, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    renderbuffer : int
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
    #  void QOpenGLFunctions_4_5_Core::glGetNamedRenderbufferParameteriv(
    #      GLuint renderbuffer, GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('renderbuffer', pname), 4,
        'glGetNamedRenderbufferParameteriv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core33glGetNamedRenderbufferParame'
        'terivEjjPi',
        renderbuffer, pname, params[0],
    )

  @overload(int, int, int, int, int)
  def glNamedRenderbufferStorageMultisample(
      self,
      renderbuffer: int,
      samples: int,
      internalformat: int,
      width: int,
      height: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glNamedRenderbufferStorageMultisample(GLuint
    renderbuffer, GLsizei samples, GLenum internalformat, GLsizei width,
    GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    renderbuffer : int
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
    #  void QOpenGLFunctions_4_5_Core::glNamedRenderbufferStorageMultisample(
    #      GLuint renderbuffer, GLsizei samples, GLenum internalformat,
    #      GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core37glNamedRenderbufferStorageMu'
        'ltisampleEjijii',
        renderbuffer, samples, internalformat, width, height,
    )

  @overload(int, int, int, int)
  def glNamedRenderbufferStorage(
      self,
      renderbuffer: int,
      internalformat: int,
      width: int,
      height: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glNamedRenderbufferStorage(GLuint
    renderbuffer, GLenum internalformat, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    renderbuffer : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glNamedRenderbufferStorage(GLuint
    #      renderbuffer, GLenum internalformat, GLsizei width, GLsizei
    #      height)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core26glNamedRenderbufferStorageEj'
        'jii',
        renderbuffer, internalformat, width, height,
    )

  @overload(int, object)
  def glCreateRenderbuffers(self, n: int, renderbuffers: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glCreateRenderbuffers(GLsizei
    n, GLuint *renderbuffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glCreateRenderbuffers(GLsizei n,
    #      GLuint *renderbuffers)
    renderbuffers = self._memoryOf(renderbuffers, ctypes.c_uint, True)
    self._memoryHolds(renderbuffers, n, 4, 'glCreateRenderbuffers')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core21glCreateRenderbuffersEiPj',
        n, renderbuffers[0],
    )

  @overload(int, int, int, object)
  def glGetNamedFramebufferAttachmentParameteriv(
      self,
      framebuffer: int,
      attachment: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetNamedFramebufferAttachmentParameteriv(
    GLuint framebuffer, GLenum attachment, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    framebuffer : int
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
    #  void QOpenGLFunctions_4_5_Core::
    #      glGetNamedFramebufferAttachmentParameteriv(GLuint framebuffer,
    #      GLenum attachment, GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('attachment', pname), 4,
        'glGetNamedFramebufferAttachmentParameteriv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core42glGetNamedFramebufferAttachm'
        'entParameterivEjjjPi',
        framebuffer, attachment, pname, params[0],
    )

  @overload(int, int, object)
  def glGetNamedFramebufferParameteriv(
      self,
      framebuffer: int,
      pname: int,
      param: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetNamedFramebufferParameteriv(GLuint
    framebuffer, GLenum pname, GLint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : object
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
    #  void
    #      QOpenGLFunctions_4_5_Core::glGetNamedFramebufferParameteriv(GLuint
    #      framebuffer, GLenum pname, GLint *param)
    param = self._memoryOf(param, ctypes.c_int, True)
    self._memoryHolds(
        param, self._glCount('framebuffer', pname), 4,
        'glGetNamedFramebufferParameteriv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core32glGetNamedFramebufferParamet'
        'erivEjjPi',
        framebuffer, pname, param[0],
    )

  @overload(int, int)
  def glCheckNamedFramebufferStatus(
      self,
      framebuffer: int,
      target: int,
  ) -> int:
    """
    Calls Qt's 'GLenum
    QOpenGLFunctions_4_5_Core::glCheckNamedFramebufferStatus(GLuint
    framebuffer, GLenum target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.

    target : int
      Passed on as it is.
    """
    #  GLenum QOpenGLFunctions_4_5_Core::glCheckNamedFramebufferStatus(GLuint
    #      framebuffer, GLenum target)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core29glCheckNamedFramebufferStatu'
        'sEjj',
        framebuffer, target,
    )

  @overload(int, int, int, int, int, int, int, int, int, int, int, int)
  def glBlitNamedFramebuffer(
      self,
      readFramebuffer: int,
      drawFramebuffer: int,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glBlitNamedFramebuffer(GLuint
    readFramebuffer, GLuint drawFramebuffer, GLint srcX0, GLint srcY0, GLint
    srcX1, GLint srcY1, GLint dstX0, GLint dstY0, GLint dstX1, GLint dstY1,
    GLbitfield mask, GLenum filter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    readFramebuffer : int
      Passed on as it is.

    drawFramebuffer : int
      Passed on as it is.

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
    #  void QOpenGLFunctions_4_5_Core::glBlitNamedFramebuffer(GLuint
    #      readFramebuffer, GLuint drawFramebuffer, GLint srcX0, GLint srcY0,
    #      GLint srcX1, GLint srcY1, GLint dstX0, GLint dstY0, GLint dstX1,
    #      GLint dstY1, GLbitfield mask, GLenum filter)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core22glBlitNamedFramebufferEjjiii'
        'iiiiijj',
        readFramebuffer, drawFramebuffer, srcX0, srcY0, srcX1, srcY1, dstX0,
        dstY0, dstX1, dstY1, mask, filter,
    )

  @overload(int, int, float, int)
  def glClearNamedFramebufferfi(
      self,
      framebuffer: int,
      buffer: int,
      depth: float,
      stencil: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glClearNamedFramebufferfi(GLuint framebuffer,
    GLenum buffer, GLfloat depth, GLint stencil)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.

    buffer : int
      Passed on as it is.

    depth : float
      Passed on as it is.

    stencil : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glClearNamedFramebufferfi(GLuint
    #      framebuffer, GLenum buffer, GLfloat depth, GLint stencil)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glClearNamedFramebufferfiEjj'
        'fi',
        framebuffer, buffer, depth, stencil,
    )

  @overload(int, int, int, object)
  def glClearNamedFramebufferfv(
      self,
      framebuffer: int,
      buffer: int,
      drawbuffer: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glClearNamedFramebufferfv(GLuint framebuffer,
    GLenum buffer, GLint drawbuffer, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.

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
    #  void QOpenGLFunctions_4_5_Core::glClearNamedFramebufferfv(GLuint
    #      framebuffer, GLenum buffer, GLint drawbuffer, const GLfloat
    #      *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self._memoryHolds(
        value, self._glCount('clearbuffer', buffer), 4,
        'glClearNamedFramebufferfv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glClearNamedFramebufferfvEjj'
        'iPKf',
        framebuffer, buffer, drawbuffer, value[0],
    )

  @overload(int, int, int, object)
  def glClearNamedFramebufferuiv(
      self,
      framebuffer: int,
      buffer: int,
      drawbuffer: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glClearNamedFramebufferuiv(GLuint framebuffer,
    GLenum buffer, GLint drawbuffer, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.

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
    #  void QOpenGLFunctions_4_5_Core::glClearNamedFramebufferuiv(GLuint
    #      framebuffer, GLenum buffer, GLint drawbuffer, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self._memoryHolds(
        value, self._glCount('clearbuffer', buffer), 4,
        'glClearNamedFramebufferuiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core26glClearNamedFramebufferuivEj'
        'jiPKj',
        framebuffer, buffer, drawbuffer, value[0],
    )

  @overload(int, int, int, object)
  def glClearNamedFramebufferiv(
      self,
      framebuffer: int,
      buffer: int,
      drawbuffer: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glClearNamedFramebufferiv(GLuint framebuffer,
    GLenum buffer, GLint drawbuffer, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.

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
    #  void QOpenGLFunctions_4_5_Core::glClearNamedFramebufferiv(GLuint
    #      framebuffer, GLenum buffer, GLint drawbuffer, const GLint *value)
    value = self._memoryOf(value, ctypes.c_int, False)
    self._memoryHolds(
        value, self._glCount('clearbuffer', buffer), 4,
        'glClearNamedFramebufferiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glClearNamedFramebufferivEjj'
        'iPKi',
        framebuffer, buffer, drawbuffer, value[0],
    )

  @overload(int, int, object, int, int, int, int)
  def glInvalidateNamedFramebufferSubData(
      self,
      framebuffer: int,
      numAttachments: int,
      attachments: object,
      x: int,
      y: int,
      width: int,
      height: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glInvalidateNamedFramebufferSubData(GLuint
    framebuffer, GLsizei numAttachments, const GLenum *attachments, GLint x,
    GLint y, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    framebuffer : int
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
    #  void QOpenGLFunctions_4_5_Core::glInvalidateNamedFramebufferSubData(
    #      GLuint framebuffer, GLsizei numAttachments, const GLenum
    #      *attachments, GLint x, GLint y, GLsizei width, GLsizei height)
    attachments = self._memoryOf(attachments, ctypes.c_uint, False)
    self._memoryHolds(
        attachments, numAttachments, 4,
        'glInvalidateNamedFramebufferSubData')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core35glInvalidateNamedFramebuffer'
        'SubDataEjiPKjiiii',
        framebuffer, numAttachments, attachments[0], x, y, width, height,
    )

  @overload(int, int, object)
  def glInvalidateNamedFramebufferData(
      self,
      framebuffer: int,
      numAttachments: int,
      attachments: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glInvalidateNamedFramebufferData(GLuint
    framebuffer, GLsizei numAttachments, const GLenum *attachments)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    framebuffer : int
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
    #  void
    #      QOpenGLFunctions_4_5_Core::glInvalidateNamedFramebufferData(GLuint
    #      framebuffer, GLsizei numAttachments, const GLenum *attachments)
    attachments = self._memoryOf(attachments, ctypes.c_uint, False)
    self._memoryHolds(
        attachments, numAttachments, 4, 'glInvalidateNamedFramebufferData')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core32glInvalidateNamedFramebuffer'
        'DataEjiPKj',
        framebuffer, numAttachments, attachments[0],
    )

  @overload(int, int)
  def glNamedFramebufferReadBuffer(self, framebuffer: int, src: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glNamedFramebufferReadBuffer(GLuint
    framebuffer, GLenum src)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.

    src : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glNamedFramebufferReadBuffer(GLuint
    #      framebuffer, GLenum src)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core28glNamedFramebufferReadBuffer'
        'Ejj',
        framebuffer, src,
    )

  @overload(int, int, object)
  def glNamedFramebufferDrawBuffers(
      self,
      framebuffer: int,
      n: int,
      bufs: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glNamedFramebufferDrawBuffers(GLuint
    framebuffer, GLsizei n, const GLenum *bufs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.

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
    #  void QOpenGLFunctions_4_5_Core::glNamedFramebufferDrawBuffers(GLuint
    #      framebuffer, GLsizei n, const GLenum *bufs)
    bufs = self._memoryOf(bufs, ctypes.c_uint, False)
    self._memoryHolds(bufs, n, 4, 'glNamedFramebufferDrawBuffers')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core29glNamedFramebufferDrawBuffer'
        'sEjiPKj',
        framebuffer, n, bufs[0],
    )

  @overload(int, int)
  def glNamedFramebufferDrawBuffer(self, framebuffer: int, buf: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glNamedFramebufferDrawBuffer(GLuint
    framebuffer, GLenum buf)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.

    buf : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glNamedFramebufferDrawBuffer(GLuint
    #      framebuffer, GLenum buf)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core28glNamedFramebufferDrawBuffer'
        'Ejj',
        framebuffer, buf,
    )

  @overload(int, int, int, int, int)
  def glNamedFramebufferTextureLayer(
      self,
      framebuffer: int,
      attachment: int,
      texture: int,
      level: int,
      layer: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glNamedFramebufferTextureLayer(GLuint
    framebuffer, GLenum attachment, GLuint texture, GLint level, GLint
    layer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    framebuffer : int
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
    #  void QOpenGLFunctions_4_5_Core::glNamedFramebufferTextureLayer(GLuint
    #      framebuffer, GLenum attachment, GLuint texture, GLint level, GLint
    #      layer)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core30glNamedFramebufferTextureLay'
        'erEjjjii',
        framebuffer, attachment, texture, level, layer,
    )

  @overload(int, int, int, int)
  def glNamedFramebufferTexture(
      self,
      framebuffer: int,
      attachment: int,
      texture: int,
      level: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glNamedFramebufferTexture(GLuint framebuffer,
    GLenum attachment, GLuint texture, GLint level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.

    attachment : int
      Passed on as it is.

    texture : int
      Passed on as it is.

    level : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glNamedFramebufferTexture(GLuint
    #      framebuffer, GLenum attachment, GLuint texture, GLint level)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glNamedFramebufferTextureEjj'
        'ji',
        framebuffer, attachment, texture, level,
    )

  @overload(int, int, int)
  def glNamedFramebufferParameteri(
      self,
      framebuffer: int,
      pname: int,
      param: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glNamedFramebufferParameteri(GLuint
    framebuffer, GLenum pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glNamedFramebufferParameteri(GLuint
    #      framebuffer, GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core28glNamedFramebufferParameteri'
        'Ejji',
        framebuffer, pname, param,
    )

  @overload(int, int, int, int)
  def glNamedFramebufferRenderbuffer(
      self,
      framebuffer: int,
      attachment: int,
      renderbuffertarget: int,
      renderbuffer: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glNamedFramebufferRenderbuffer(GLuint
    framebuffer, GLenum attachment, GLenum renderbuffertarget, GLuint
    renderbuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.

    attachment : int
      Passed on as it is.

    renderbuffertarget : int
      Passed on as it is.

    renderbuffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glNamedFramebufferRenderbuffer(GLuint
    #      framebuffer, GLenum attachment, GLenum renderbuffertarget, GLuint
    #      renderbuffer)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core30glNamedFramebufferRenderbuff'
        'erEjjjj',
        framebuffer, attachment, renderbuffertarget, renderbuffer,
    )

  @overload(int, object)
  def glCreateFramebuffers(self, n: int, framebuffers: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glCreateFramebuffers(GLsizei
    n, GLuint *framebuffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glCreateFramebuffers(GLsizei n, GLuint
    #      *framebuffers)
    framebuffers = self._memoryOf(framebuffers, ctypes.c_uint, True)
    self._memoryHolds(framebuffers, n, 4, 'glCreateFramebuffers')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glCreateFramebuffersEiPj',
        n, framebuffers[0],
    )

  @overload(int, int, int, object)
  def glGetNamedBufferSubData(
      self,
      buffer: int,
      offset: int,
      size: int,
      data: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetNamedBufferSubData(GLuint buffer,
    GLintptr offset, GLsizeiptr size, void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    buffer : int
      Passed on as it is.

    offset : int
      Passed on as it is.

    size : int
      Passed on as it is.

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least 'size'
      bytes: GL writes up to so many there without a look, and a smaller one
      is refused. Qt is handed where it begins. An int is taken as an address
      and passed on as it is, as in C++. None is refused where GL writes
      anything.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  void QOpenGLFunctions_4_5_Core::glGetNamedBufferSubData(GLuint buffer,
    #      GLintptr offset, GLsizeiptr size, void *data)
    data = self._memoryOf(data, None, True)
    self._memoryHolds(data, size, 1, 'glGetNamedBufferSubData')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core23glGetNamedBufferSubDataEjllP'
        'v',
        buffer, offset, size, data[0],
    )

  @overload(int, int, object)
  def glGetNamedBufferPointerv(
      self,
      buffer: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetNamedBufferPointerv(GLuint buffer, GLenum
    pname, void **params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    buffer : int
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
    #  void QOpenGLFunctions_4_5_Core::glGetNamedBufferPointerv(GLuint
    #      buffer, GLenum pname, void **params)
    params = self._memoryOf(params, ctypes.c_void_p, True)
    self._memoryHolds(
        params, 1, ctypes.sizeof(ctypes.c_void_p),
        'glGetNamedBufferPointerv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core24glGetNamedBufferPointervEjjP'
        'Pv',
        buffer, pname, params[0],
    )

  @overload(int, int, object)
  def glGetNamedBufferParameteri64v(
      self,
      buffer: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetNamedBufferParameteri64v(GLuint buffer,
    GLenum pname, GLint64 *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    buffer : int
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
    #  void QOpenGLFunctions_4_5_Core::glGetNamedBufferParameteri64v(GLuint
    #      buffer, GLenum pname, GLint64 *params)
    params = self._memoryOf(params, ctypes.c_longlong, True)
    self._memoryHolds(
        params, self._glCount('bufferparameter', pname), 8,
        'glGetNamedBufferParameteri64v')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core29glGetNamedBufferParameteri64'
        'vEjjPl',
        buffer, pname, params[0],
    )

  @overload(int, int, object)
  def glGetNamedBufferParameteriv(
      self,
      buffer: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetNamedBufferParameteriv(GLuint buffer,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    buffer : int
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
    #  void QOpenGLFunctions_4_5_Core::glGetNamedBufferParameteriv(GLuint
    #      buffer, GLenum pname, GLint *params)
    params = self._memoryOf(params, ctypes.c_int, True)
    self._memoryHolds(
        params, self._glCount('bufferparameter', pname), 4,
        'glGetNamedBufferParameteriv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core27glGetNamedBufferParameterivE'
        'jjPi',
        buffer, pname, params[0],
    )

  @overload(int, int, int)
  def glFlushMappedNamedBufferRange(
      self,
      buffer: int,
      offset: int,
      length: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glFlushMappedNamedBufferRange(GLuint buffer,
    GLintptr offset, GLsizeiptr length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    buffer : int
      Passed on as it is.

    offset : int
      Passed on as it is.

    length : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glFlushMappedNamedBufferRange(GLuint
    #      buffer, GLintptr offset, GLsizeiptr length)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core29glFlushMappedNamedBufferRang'
        'eEjll',
        buffer, offset, length,
    )

  @overload(int)
  def glUnmapNamedBuffer(self, buffer: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_5_Core::glUnmapNamedBuffer(GLuint buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glUnmapNamedBuffer

    Parameters
    ----------

    buffer : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Core::glUnmapNamedBuffer(GLuint buffer)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core18glUnmapNamedBufferEj', buffer,
    )

  @overload(int, int, int, int)
  def glMapNamedBufferRange(
      self,
      buffer: int,
      offset: int,
      length: int,
      access: int,
  ) -> Optional[int]:
    """
    Calls Qt's 'void *QOpenGLFunctions_4_5_Core::glMapNamedBufferRange(GLuint
    buffer, GLintptr offset, GLsizeiptr length, GLbitfield access)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    buffer : int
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
    #  void *QOpenGLFunctions_4_5_Core::glMapNamedBufferRange(GLuint buffer,
    #      GLintptr offset, GLsizeiptr length, GLbitfield access)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core21glMapNamedBufferRangeEjllj',
        buffer, offset, length, access,
    )

  @overload(int, int)
  def glMapNamedBuffer(self, buffer: int, access: int) -> Optional[int]:
    """
    Calls Qt's 'void *QOpenGLFunctions_4_5_Core::glMapNamedBuffer(GLuint
    buffer, GLenum access)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glMapNamedBuffer

    Parameters
    ----------

    buffer : int
      Passed on as it is.

    access : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QOpenGLFunctions_4_5_Core::glMapNamedBuffer(GLuint buffer,
    #      GLenum access)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core16glMapNamedBufferEjj',
        buffer, access,
    )

  @overload(int, int, int, int, int, int, object)
  def glClearNamedBufferSubData(
      self,
      buffer: int,
      internalformat: int,
      offset: int,
      size: int,
      format: int,
      type: int,
      data: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glClearNamedBufferSubData(GLuint buffer,
    GLenum internalformat, GLintptr offset, GLsizeiptr size, GLenum format,
    GLenum type, const void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    buffer : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    offset : int
      Passed on as it is.

    size : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least one element of
      'format' and 'type': GL reads so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is taken: GL
      reads nothing then.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions_4_5_Core::glClearNamedBufferSubData(GLuint
    #      buffer, GLenum internalformat, GLintptr offset, GLsizeiptr size,
    #      GLenum format, GLenum type, const void *data)
    data = self._memoryOf(data, None, False)
    self._glTexelFits(data, 'glClearNamedBufferSubData', format, type, True)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glClearNamedBufferSubDataEjj'
        'lljjPKv',
        buffer, internalformat, offset, size, format, type, data[0],
    )

  @overload(int, int, int, int, object)
  def glClearNamedBufferData(
      self,
      buffer: int,
      internalformat: int,
      format: int,
      type: int,
      data: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glClearNamedBufferData(GLuint
    buffer, GLenum internalformat, GLenum format, GLenum type, const void
    *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    buffer : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least one element of
      'format' and 'type': GL reads so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is taken
      as an address and passed on as it is, as in C++. None is taken: GL
      reads nothing then.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions_4_5_Core::glClearNamedBufferData(GLuint buffer,
    #      GLenum internalformat, GLenum format, GLenum type, const void
    #      *data)
    data = self._memoryOf(data, None, False)
    self._glTexelFits(data, 'glClearNamedBufferData', format, type, True)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core22glClearNamedBufferDataEjjjjP'
        'Kv',
        buffer, internalformat, format, type, data[0],
    )

  @overload(int, int, int, int, int)
  def glCopyNamedBufferSubData(
      self,
      readBuffer: int,
      writeBuffer: int,
      readOffset: int,
      writeOffset: int,
      size: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glCopyNamedBufferSubData(GLuint readBuffer,
    GLuint writeBuffer, GLintptr readOffset, GLintptr writeOffset, GLsizeiptr
    size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    readBuffer : int
      Passed on as it is.

    writeBuffer : int
      Passed on as it is.

    readOffset : int
      Passed on as it is.

    writeOffset : int
      Passed on as it is.

    size : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glCopyNamedBufferSubData(GLuint
    #      readBuffer, GLuint writeBuffer, GLintptr readOffset, GLintptr
    #      writeOffset, GLsizeiptr size)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core24glCopyNamedBufferSubDataEjjl'
        'll',
        readBuffer, writeBuffer, readOffset, writeOffset, size,
    )

  @overload(int, int, int, object)
  def glNamedBufferSubData(
      self,
      buffer: int,
      offset: int,
      size: int,
      data: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glNamedBufferSubData(GLuint
    buffer, GLintptr offset, GLsizeiptr size, const void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    buffer : int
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
    #  void QOpenGLFunctions_4_5_Core::glNamedBufferSubData(GLuint buffer,
    #      GLintptr offset, GLsizeiptr size, const void *data)
    data = self._memoryOf(data, None, False)
    self._memoryHolds(data, size, 1, 'glNamedBufferSubData')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glNamedBufferSubDataEjllPKv',
        buffer, offset, size, data[0],
    )

  @overload(int, int, object, int)
  def glNamedBufferData(
      self,
      buffer: int,
      size: int,
      data: object,
      usage: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glNamedBufferData(GLuint
    buffer, GLsizeiptr size, const void *data, GLenum usage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glNamedBufferData

    Parameters
    ----------

    buffer : int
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
    #  void QOpenGLFunctions_4_5_Core::glNamedBufferData(GLuint buffer,
    #      GLsizeiptr size, const void *data, GLenum usage)
    data = self._memoryOf(data, None, False)
    self._memoryHolds(data, size, 1, 'glNamedBufferData', True)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core17glNamedBufferDataEjlPKvj',
        buffer, size, data[0], usage,
    )

  @overload(int, int, object, int)
  def glNamedBufferStorage(
      self,
      buffer: int,
      size: int,
      data: object,
      flags: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glNamedBufferStorage(GLuint
    buffer, GLsizeiptr size, const void *data, GLbitfield flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    buffer : int
      Passed on as it is.

    size : int
      Passed on as it is.

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'size' bytes: GL
      reads so many there without a look, and a smaller one is refused. Qt is
      handed where it begins. An int is taken as an address and passed on as
      it is, as in C++. None is taken: GL reads nothing then.

    flags : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLFunctions_4_5_Core::glNamedBufferStorage(GLuint buffer,
    #      GLsizeiptr size, const void *data, GLbitfield flags)
    data = self._memoryOf(data, None, False)
    self._memoryHolds(data, size, 1, 'glNamedBufferStorage', True)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core20glNamedBufferStorageEjlPKvj',
        buffer, size, data[0], flags,
    )

  @overload(int, object)
  def glCreateBuffers(self, n: int, buffers: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glCreateBuffers(GLsizei n,
    GLuint *buffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glCreateBuffers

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
    #  void QOpenGLFunctions_4_5_Core::glCreateBuffers(GLsizei n, GLuint
    #      *buffers)
    buffers = self._memoryOf(buffers, ctypes.c_uint, True)
    self._memoryHolds(buffers, n, 4, 'glCreateBuffers')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core15glCreateBuffersEiPj',
        n, buffers[0],
    )

  @overload(int, int, int, object)
  def glGetTransformFeedbacki64_v(
      self,
      xfb: int,
      pname: int,
      index: int,
      param: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetTransformFeedbacki64_v(GLuint xfb, GLenum
    pname, GLuint index, GLint64 *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    xfb : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    index : int
      Passed on as it is.

    param : object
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
    #  void QOpenGLFunctions_4_5_Core::glGetTransformFeedbacki64_v(GLuint
    #      xfb, GLenum pname, GLuint index, GLint64 *param)
    param = self._memoryOf(param, ctypes.c_longlong, True)
    self._memoryHolds(
        param, self._glCount('xfbi', pname), 8,
        'glGetTransformFeedbacki64_v')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core27glGetTransformFeedbacki64_vE'
        'jjjPl',
        xfb, pname, index, param[0],
    )

  @overload(int, int, int, object)
  def glGetTransformFeedbacki_v(
      self,
      xfb: int,
      pname: int,
      index: int,
      param: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetTransformFeedbacki_v(GLuint xfb, GLenum
    pname, GLuint index, GLint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    xfb : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    index : int
      Passed on as it is.

    param : object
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
    #  void QOpenGLFunctions_4_5_Core::glGetTransformFeedbacki_v(GLuint xfb,
    #      GLenum pname, GLuint index, GLint *param)
    param = self._memoryOf(param, ctypes.c_int, True)
    self._memoryHolds(
        param, self._glCount('xfbi', pname), 4, 'glGetTransformFeedbacki_v')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core25glGetTransformFeedbacki_vEjj'
        'jPi',
        xfb, pname, index, param[0],
    )

  @overload(int, int, object)
  def glGetTransformFeedbackiv(
      self,
      xfb: int,
      pname: int,
      param: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glGetTransformFeedbackiv(GLuint xfb, GLenum
    pname, GLint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    xfb : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : object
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
    #  void QOpenGLFunctions_4_5_Core::glGetTransformFeedbackiv(GLuint xfb,
    #      GLenum pname, GLint *param)
    param = self._memoryOf(param, ctypes.c_int, True)
    self._memoryHolds(
        param, self._glCount('xfb', pname), 4, 'glGetTransformFeedbackiv')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core24glGetTransformFeedbackivEjjP'
        'i',
        xfb, pname, param[0],
    )

  @overload(int, int, int, int, int)
  def glTransformFeedbackBufferRange(
      self,
      xfb: int,
      index: int,
      buffer: int,
      offset: int,
      size: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glTransformFeedbackBufferRange(GLuint xfb,
    GLuint index, GLuint buffer, GLintptr offset, GLsizeiptr size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    xfb : int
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
    #  void QOpenGLFunctions_4_5_Core::glTransformFeedbackBufferRange(GLuint
    #      xfb, GLuint index, GLuint buffer, GLintptr offset, GLsizeiptr
    #      size)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core30glTransformFeedbackBufferRan'
        'geEjjjll',
        xfb, index, buffer, offset, size,
    )

  @overload(int, int, int)
  def glTransformFeedbackBufferBase(
      self,
      xfb: int,
      index: int,
      buffer: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glTransformFeedbackBufferBase(GLuint xfb,
    GLuint index, GLuint buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

    Parameters
    ----------

    xfb : int
      Passed on as it is.

    index : int
      Passed on as it is.

    buffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glTransformFeedbackBufferBase(GLuint
    #      xfb, GLuint index, GLuint buffer)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core29glTransformFeedbackBufferBas'
        'eEjjj',
        xfb, index, buffer,
    )

  @overload(int, object)
  def glCreateTransformFeedbacks(self, n: int, ids: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Core::glCreateTransformFeedbacks(GLsizei n, GLuint
    *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html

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
    #  void QOpenGLFunctions_4_5_Core::glCreateTransformFeedbacks(GLsizei n,
    #      GLuint *ids)
    ids = self._memoryOf(ids, ctypes.c_uint, True)
    self._memoryHolds(ids, n, 4, 'glCreateTransformFeedbacks')
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core26glCreateTransformFeedbacksEi'
        'Pj',
        n, ids[0],
    )

  @overload(int, int)
  def glClipControl(self, origin: int, depth: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Core::glClipControl(GLenum origin,
    GLenum depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_core.html#glClipControl

    Parameters
    ----------

    origin : int
      Passed on as it is.

    depth : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Core::glClipControl(GLenum origin, GLenum
    #      depth)
    self.uglySide.call(
        'ritual_ZN25QOpenGLFunctions_4_5_Core13glClipControlEjj',
        origin, depth,
    )
