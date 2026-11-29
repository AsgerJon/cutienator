"""
QOpenGLFunctions_4_5_Compatibility binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/qopenglfunctions_4_5_compatibility.h, Qt 6.12.0. Changes made
#  here are lost.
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


class QOpenGLFunctions_4_5_Compatibility(QAbstractOpenGLFunctions):
  """
  The cute side of Qt's QOpenGLFunctions_4_5_Compatibility: a plain Python
  object standing in front of one C++ QOpenGLFunctions_4_5_Compatibility.

  It is built on the cute 'QAbstractOpenGLFunctions', as Qt's
  QOpenGLFunctions_4_5_Compatibility is built on Qt's
  QAbstractOpenGLFunctions, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_4_5_Compatibility that has a ritual
  and that Python can call so far, 931 names in all:
  'initializeOpenGLFunctions', 'glViewport', 'glDepthRange', 'glIsEnabled',
  'glGetTexLevelParameteriv', 'glGetTexLevelParameterfv',
  'glGetTexParameteriv', 'glGetTexParameterfv', 'glGetIntegerv',
  'glGetFloatv', 'glGetError', 'glGetDoublev', 'glGetBooleanv',
  'glReadBuffer', 'glPixelStorei', 'glPixelStoref', 'glDepthFunc',
  'glStencilOp', 'glStencilFunc', 'glLogicOp', 'glBlendFunc', 'glFlush',
  'glFinish', 'glEnable', 'glDisable', 'glDepthMask', 'glColorMask',
  'glStencilMask', 'glClearDepth', 'glClearStencil', 'glClearColor',
  'glClear', 'glDrawBuffer', 'glTexParameteriv', 'glTexParameteri',
  'glTexParameterfv', 'glTexParameterf', 'glScissor', 'glPolygonMode',
  'glPointSize', 'glLineWidth', 'glHint', 'glFrontFace', 'glCullFace',
  'glIsTexture', 'glGenTextures', 'glDeleteTextures', 'glBindTexture',
  'glCopyTexSubImage2D', 'glCopyTexSubImage1D', 'glCopyTexImage2D',
  'glCopyTexImage1D', 'glPolygonOffset', 'glDrawArrays', 'glBlendColor',
  'glBlendEquation', 'glCopyTexSubImage3D', 'glSampleCoverage',
  'glActiveTexture', 'glPointParameteriv', 'glPointParameteri',
  'glPointParameterfv', 'glPointParameterf', 'glMultiDrawArrays',
  'glBlendFuncSeparate', 'glGetBufferParameteriv', 'glUnmapBuffer',
  'glIsBuffer', 'glGenBuffers', 'glDeleteBuffers', 'glBindBuffer',
  'glGetQueryObjectuiv', 'glGetQueryObjectiv', 'glGetQueryiv', 'glEndQuery',
  'glBeginQuery', 'glIsQuery', 'glDeleteQueries', 'glGenQueries',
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
  'glGetUniformuiv', 'glVertexAttribI4usv', 'glVertexAttribI4ubv',
  'glVertexAttribI4sv', 'glVertexAttribI4bv', 'glVertexAttribI4uiv',
  'glVertexAttribI3uiv', 'glVertexAttribI2uiv', 'glVertexAttribI1uiv',
  'glVertexAttribI4iv', 'glVertexAttribI3iv', 'glVertexAttribI2iv',
  'glVertexAttribI1iv', 'glVertexAttribI4ui', 'glVertexAttribI3ui',
  'glVertexAttribI2ui', 'glVertexAttribI1ui', 'glVertexAttribI4i',
  'glVertexAttribI3i', 'glVertexAttribI2i', 'glVertexAttribI1i',
  'glGetVertexAttribIuiv', 'glGetVertexAttribIiv', 'glEndConditionalRender',
  'glBeginConditionalRender', 'glClampColor', 'glBindBufferBase',
  'glBindBufferRange', 'glEndTransformFeedback', 'glBeginTransformFeedback',
  'glIsEnabledi', 'glDisablei', 'glEnablei', 'glGetIntegeri_v',
  'glGetBooleani_v', 'glColorMaski', 'glUniformBlockBinding',
  'glGetActiveUniformBlockiv', 'glGetActiveUniformsiv',
  'glCopyBufferSubData', 'glPrimitiveRestartIndex', 'glTexBuffer',
  'glDrawArraysInstanced', 'glSampleMaski', 'glGetMultisamplefv',
  'glTexImage3DMultisample', 'glTexImage2DMultisample',
  'glFramebufferTexture', 'glGetBufferParameteri64v', 'glGetInteger64i_v',
  'glGetInteger64v', 'glProvokingVertex', 'glVertexAttribP4uiv',
  'glVertexAttribP4ui', 'glVertexAttribP3uiv', 'glVertexAttribP3ui',
  'glVertexAttribP2uiv', 'glVertexAttribP2ui', 'glVertexAttribP1uiv',
  'glVertexAttribP1ui', 'glVertexAttribDivisor', 'glGetQueryObjectui64v',
  'glGetQueryObjecti64v', 'glQueryCounter', 'glGetSamplerParameterIuiv',
  'glGetSamplerParameterfv', 'glGetSamplerParameterIiv',
  'glGetSamplerParameteriv', 'glSamplerParameterIuiv',
  'glSamplerParameterIiv', 'glSamplerParameterfv', 'glSamplerParameterf',
  'glSamplerParameteriv', 'glSamplerParameteri', 'glBindSampler',
  'glIsSampler', 'glDeleteSamplers', 'glGenSamplers', 'glGetQueryIndexediv',
  'glEndQueryIndexed', 'glBeginQueryIndexed',
  'glDrawTransformFeedbackStream', 'glDrawTransformFeedback',
  'glResumeTransformFeedback', 'glPauseTransformFeedback',
  'glIsTransformFeedback', 'glGenTransformFeedbacks',
  'glDeleteTransformFeedbacks', 'glBindTransformFeedback',
  'glPatchParameterfv', 'glPatchParameteri', 'glGetProgramStageiv',
  'glGetUniformSubroutineuiv', 'glUniformSubroutinesuiv',
  'glGetActiveSubroutineUniformiv', 'glGetUniformdv', 'glUniformMatrix4x3dv',
  'glUniformMatrix4x2dv', 'glUniformMatrix3x4dv', 'glUniformMatrix3x2dv',
  'glUniformMatrix2x4dv', 'glUniformMatrix2x3dv', 'glUniformMatrix4dv',
  'glUniformMatrix3dv', 'glUniformMatrix2dv', 'glUniform4dv', 'glUniform3dv',
  'glUniform2dv', 'glUniform1dv', 'glUniform4d', 'glUniform3d',
  'glUniform2d', 'glUniform1d', 'glBlendFuncSeparatei', 'glBlendFunci',
  'glBlendEquationSeparatei', 'glBlendEquationi', 'glMinSampleShading',
  'glGetDoublei_v', 'glGetFloati_v', 'glDepthRangeIndexed',
  'glDepthRangeArrayv', 'glScissorIndexedv', 'glScissorIndexed',
  'glScissorArrayv', 'glViewportIndexedfv', 'glViewportIndexedf',
  'glViewportArrayv', 'glGetVertexAttribLdv', 'glVertexAttribL4dv',
  'glVertexAttribL3dv', 'glVertexAttribL2dv', 'glVertexAttribL1dv',
  'glVertexAttribL4d', 'glVertexAttribL3d', 'glVertexAttribL2d',
  'glVertexAttribL1d', 'glValidateProgramPipeline',
  'glProgramUniformMatrix4x3dv', 'glProgramUniformMatrix3x4dv',
  'glProgramUniformMatrix4x2dv', 'glProgramUniformMatrix2x4dv',
  'glProgramUniformMatrix3x2dv', 'glProgramUniformMatrix2x3dv',
  'glProgramUniformMatrix4x3fv', 'glProgramUniformMatrix3x4fv',
  'glProgramUniformMatrix4x2fv', 'glProgramUniformMatrix2x4fv',
  'glProgramUniformMatrix3x2fv', 'glProgramUniformMatrix2x3fv',
  'glProgramUniformMatrix4dv', 'glProgramUniformMatrix3dv',
  'glProgramUniformMatrix2dv', 'glProgramUniformMatrix4fv',
  'glProgramUniformMatrix3fv', 'glProgramUniformMatrix2fv',
  'glProgramUniform4uiv', 'glProgramUniform4ui', 'glProgramUniform4dv',
  'glProgramUniform4d', 'glProgramUniform4fv', 'glProgramUniform4f',
  'glProgramUniform4iv', 'glProgramUniform4i', 'glProgramUniform3uiv',
  'glProgramUniform3ui', 'glProgramUniform3dv', 'glProgramUniform3d',
  'glProgramUniform3fv', 'glProgramUniform3f', 'glProgramUniform3iv',
  'glProgramUniform3i', 'glProgramUniform2uiv', 'glProgramUniform2ui',
  'glProgramUniform2dv', 'glProgramUniform2d', 'glProgramUniform2fv',
  'glProgramUniform2f', 'glProgramUniform2iv', 'glProgramUniform2i',
  'glProgramUniform1uiv', 'glProgramUniform1ui', 'glProgramUniform1dv',
  'glProgramUniform1d', 'glProgramUniform1fv', 'glProgramUniform1f',
  'glProgramUniform1iv', 'glProgramUniform1i', 'glGetProgramPipelineiv',
  'glIsProgramPipeline', 'glGenProgramPipelines', 'glDeleteProgramPipelines',
  'glBindProgramPipeline', 'glActiveShaderProgram', 'glUseProgramStages',
  'glProgramParameteri', 'glClearDepthf', 'glDepthRangef',
  'glGetShaderPrecisionFormat', 'glReleaseShaderCompiler',
  'glDrawTransformFeedbackStreamInstanced',
  'glDrawTransformFeedbackInstanced', 'glTexStorage3D', 'glTexStorage2D',
  'glTexStorage1D', 'glMemoryBarrier', 'glBindImageTexture',
  'glGetActiveAtomicCounterBufferiv', 'glGetInternalformativ',
  'glDrawArraysInstancedBaseInstance', 'glPopDebugGroup',
  'glDebugMessageControl', 'glVertexBindingDivisor', 'glVertexAttribBinding',
  'glVertexAttribLFormat', 'glVertexAttribIFormat', 'glVertexAttribFormat',
  'glBindVertexBuffer', 'glTextureView', 'glTexStorage3DMultisample',
  'glTexStorage2DMultisample', 'glTexBufferRange',
  'glShaderStorageBlockBinding', 'glGetProgramResourceiv',
  'glGetProgramInterfaceiv', 'glInvalidateSubFramebuffer',
  'glInvalidateFramebuffer', 'glInvalidateBufferData',
  'glInvalidateBufferSubData', 'glInvalidateTexImage',
  'glInvalidateTexSubImage', 'glGetInternalformati64v',
  'glGetFramebufferParameteriv', 'glFramebufferParameteri',
  'glCopyImageSubData', 'glDispatchComputeIndirect', 'glDispatchCompute',
  'glBindImageTextures', 'glBindSamplers', 'glBindTextures',
  'glBindBuffersBase', 'glTextureBarrier', 'glGetnUniformuiv',
  'glGetnUniformiv', 'glGetnUniformfv', 'glGetnUniformdv',
  'glGetGraphicsResetStatus', 'glMemoryBarrierByRegion', 'glCreateQueries',
  'glCreateProgramPipelines', 'glCreateSamplers',
  'glGetVertexArrayIndexed64iv', 'glGetVertexArrayIndexediv',
  'glGetVertexArrayiv', 'glVertexArrayBindingDivisor',
  'glVertexArrayAttribLFormat', 'glVertexArrayAttribIFormat',
  'glVertexArrayAttribFormat', 'glVertexArrayAttribBinding',
  'glVertexArrayVertexBuffer', 'glVertexArrayElementBuffer',
  'glEnableVertexArrayAttrib', 'glDisableVertexArrayAttrib',
  'glCreateVertexArrays', 'glGetTextureParameteriv',
  'glGetTextureParameterIuiv', 'glGetTextureParameterIiv',
  'glGetTextureParameterfv', 'glGetTextureLevelParameteriv',
  'glGetTextureLevelParameterfv', 'glBindTextureUnit',
  'glGenerateTextureMipmap', 'glTextureParameteriv',
  'glTextureParameterIuiv', 'glTextureParameterIiv', 'glTextureParameteri',
  'glTextureParameterfv', 'glTextureParameterf', 'glCopyTextureSubImage3D',
  'glCopyTextureSubImage2D', 'glCopyTextureSubImage1D',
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
  'glCreateFramebuffers', 'glGetNamedBufferParameteri64v',
  'glGetNamedBufferParameteriv', 'glFlushMappedNamedBufferRange',
  'glUnmapNamedBuffer', 'glCopyNamedBufferSubData', 'glCreateBuffers',
  'glGetTransformFeedbacki64_v', 'glGetTransformFeedbacki_v',
  'glGetTransformFeedbackiv', 'glTransformFeedbackBufferRange',
  'glTransformFeedbackBufferBase', 'glCreateTransformFeedbacks',
  'glClipControl', 'glTranslatef', 'glTranslated', 'glScalef', 'glScaled',
  'glRotatef', 'glRotated', 'glPushMatrix', 'glPopMatrix', 'glOrtho',
  'glMultMatrixd', 'glMultMatrixf', 'glMatrixMode', 'glLoadMatrixd',
  'glLoadMatrixf', 'glLoadIdentity', 'glFrustum', 'glIsList',
  'glGetTexGeniv', 'glGetTexGenfv', 'glGetTexGendv', 'glGetTexEnviv',
  'glGetTexEnvfv', 'glGetPolygonStipple', 'glGetPixelMapusv',
  'glGetPixelMapuiv', 'glGetPixelMapfv', 'glGetMaterialiv',
  'glGetMaterialfv', 'glGetMapiv', 'glGetMapfv', 'glGetMapdv',
  'glGetLightiv', 'glGetLightfv', 'glGetClipPlane', 'glCopyPixels',
  'glPixelMapusv', 'glPixelMapuiv', 'glPixelMapfv', 'glPixelTransferi',
  'glPixelTransferf', 'glPixelZoom', 'glAlphaFunc', 'glEvalPoint2',
  'glEvalMesh2', 'glEvalPoint1', 'glEvalMesh1', 'glEvalCoord2fv',
  'glEvalCoord2f', 'glEvalCoord2dv', 'glEvalCoord2d', 'glEvalCoord1fv',
  'glEvalCoord1f', 'glEvalCoord1dv', 'glEvalCoord1d', 'glMapGrid2f',
  'glMapGrid2d', 'glMapGrid1f', 'glMapGrid1d', 'glMap2f', 'glMap2d',
  'glMap1f', 'glMap1d', 'glPushAttrib', 'glPopAttrib', 'glAccum',
  'glIndexMask', 'glClearIndex', 'glClearAccum', 'glPushName', 'glPopName',
  'glPassThrough', 'glLoadName', 'glInitNames', 'glRenderMode',
  'glSelectBuffer', 'glFeedbackBuffer', 'glTexGeniv', 'glTexGeni',
  'glTexGenfv', 'glTexGenf', 'glTexGendv', 'glTexGend', 'glTexEnviv',
  'glTexEnvi', 'glTexEnvfv', 'glTexEnvf', 'glShadeModel', 'glPolygonStipple',
  'glMaterialiv', 'glMateriali', 'glMaterialfv', 'glMaterialf',
  'glLineStipple', 'glLightModeliv', 'glLightModeli', 'glLightModelfv',
  'glLightModelf', 'glLightiv', 'glLighti', 'glLightfv', 'glLightf',
  'glFogiv', 'glFogi', 'glFogfv', 'glFogf', 'glColorMaterial', 'glClipPlane',
  'glVertex4sv', 'glVertex4s', 'glVertex4iv', 'glVertex4i', 'glVertex4fv',
  'glVertex4f', 'glVertex4dv', 'glVertex4d', 'glVertex3sv', 'glVertex3s',
  'glVertex3iv', 'glVertex3i', 'glVertex3fv', 'glVertex3f', 'glVertex3dv',
  'glVertex3d', 'glVertex2sv', 'glVertex2s', 'glVertex2iv', 'glVertex2i',
  'glVertex2fv', 'glVertex2f', 'glVertex2dv', 'glVertex2d', 'glTexCoord4sv',
  'glTexCoord4s', 'glTexCoord4iv', 'glTexCoord4i', 'glTexCoord4fv',
  'glTexCoord4f', 'glTexCoord4dv', 'glTexCoord4d', 'glTexCoord3sv',
  'glTexCoord3s', 'glTexCoord3iv', 'glTexCoord3i', 'glTexCoord3fv',
  'glTexCoord3f', 'glTexCoord3dv', 'glTexCoord3d', 'glTexCoord2sv',
  'glTexCoord2s', 'glTexCoord2iv', 'glTexCoord2i', 'glTexCoord2fv',
  'glTexCoord2f', 'glTexCoord2dv', 'glTexCoord2d', 'glTexCoord1sv',
  'glTexCoord1s', 'glTexCoord1iv', 'glTexCoord1i', 'glTexCoord1fv',
  'glTexCoord1f', 'glTexCoord1dv', 'glTexCoord1d', 'glRectsv', 'glRects',
  'glRectiv', 'glRecti', 'glRectfv', 'glRectf', 'glRectdv', 'glRectd',
  'glRasterPos4sv', 'glRasterPos4s', 'glRasterPos4iv', 'glRasterPos4i',
  'glRasterPos4fv', 'glRasterPos4f', 'glRasterPos4dv', 'glRasterPos4d',
  'glRasterPos3sv', 'glRasterPos3s', 'glRasterPos3iv', 'glRasterPos3i',
  'glRasterPos3fv', 'glRasterPos3f', 'glRasterPos3dv', 'glRasterPos3d',
  'glRasterPos2sv', 'glRasterPos2s', 'glRasterPos2iv', 'glRasterPos2i',
  'glRasterPos2fv', 'glRasterPos2f', 'glRasterPos2dv', 'glRasterPos2d',
  'glNormal3sv', 'glNormal3s', 'glNormal3iv', 'glNormal3i', 'glNormal3fv',
  'glNormal3f', 'glNormal3dv', 'glNormal3d', 'glNormal3bv', 'glNormal3b',
  'glIndexsv', 'glIndexs', 'glIndexiv', 'glIndexi', 'glIndexfv', 'glIndexf',
  'glIndexdv', 'glIndexd', 'glEnd', 'glEdgeFlagv', 'glEdgeFlag',
  'glColor4usv', 'glColor4us', 'glColor4uiv', 'glColor4ui', 'glColor4ubv',
  'glColor4ub', 'glColor4sv', 'glColor4s', 'glColor4iv', 'glColor4i',
  'glColor4fv', 'glColor4f', 'glColor4dv', 'glColor4d', 'glColor4bv',
  'glColor4b', 'glColor3usv', 'glColor3us', 'glColor3uiv', 'glColor3ui',
  'glColor3ubv', 'glColor3ub', 'glColor3sv', 'glColor3s', 'glColor3iv',
  'glColor3i', 'glColor3fv', 'glColor3f', 'glColor3dv', 'glColor3d',
  'glColor3bv', 'glColor3b', 'glBitmap', 'glBegin', 'glListBase',
  'glGenLists', 'glDeleteLists', 'glCallList', 'glEndList', 'glNewList',
  'glPushClientAttrib', 'glPopClientAttrib', 'glIndexubv', 'glIndexub',
  'glPrioritizeTextures', 'glAreTexturesResident', 'glEnableClientState',
  'glDisableClientState', 'glArrayElement', 'glColorTableParameterfv',
  'glColorTableParameteriv', 'glCopyColorTable',
  'glGetColorTableParameterfv', 'glGetColorTableParameteriv',
  'glCopyColorSubTable', 'glConvolutionParameterf',
  'glConvolutionParameterfv', 'glConvolutionParameteri',
  'glConvolutionParameteriv', 'glCopyConvolutionFilter1D',
  'glCopyConvolutionFilter2D', 'glGetConvolutionParameterfv',
  'glGetConvolutionParameteriv', 'glGetHistogramParameterfv',
  'glGetHistogramParameteriv', 'glGetMinmaxParameterfv',
  'glGetMinmaxParameteriv', 'glHistogram', 'glMinmax', 'glResetHistogram',
  'glResetMinmax', 'glMultTransposeMatrixd', 'glMultTransposeMatrixf',
  'glLoadTransposeMatrixd', 'glLoadTransposeMatrixf', 'glMultiTexCoord4sv',
  'glMultiTexCoord4s', 'glMultiTexCoord4iv', 'glMultiTexCoord4i',
  'glMultiTexCoord4fv', 'glMultiTexCoord4f', 'glMultiTexCoord4dv',
  'glMultiTexCoord4d', 'glMultiTexCoord3sv', 'glMultiTexCoord3s',
  'glMultiTexCoord3iv', 'glMultiTexCoord3i', 'glMultiTexCoord3fv',
  'glMultiTexCoord3f', 'glMultiTexCoord3dv', 'glMultiTexCoord3d',
  'glMultiTexCoord2sv', 'glMultiTexCoord2s', 'glMultiTexCoord2iv',
  'glMultiTexCoord2i', 'glMultiTexCoord2fv', 'glMultiTexCoord2f',
  'glMultiTexCoord2dv', 'glMultiTexCoord2d', 'glMultiTexCoord1sv',
  'glMultiTexCoord1s', 'glMultiTexCoord1iv', 'glMultiTexCoord1i',
  'glMultiTexCoord1fv', 'glMultiTexCoord1f', 'glMultiTexCoord1dv',
  'glMultiTexCoord1d', 'glClientActiveTexture', 'glWindowPos3sv',
  'glWindowPos3s', 'glWindowPos3iv', 'glWindowPos3i', 'glWindowPos3fv',
  'glWindowPos3f', 'glWindowPos3dv', 'glWindowPos3d', 'glWindowPos2sv',
  'glWindowPos2s', 'glWindowPos2iv', 'glWindowPos2i', 'glWindowPos2fv',
  'glWindowPos2f', 'glWindowPos2dv', 'glWindowPos2d', 'glSecondaryColor3usv',
  'glSecondaryColor3us', 'glSecondaryColor3uiv', 'glSecondaryColor3ui',
  'glSecondaryColor3ubv', 'glSecondaryColor3ub', 'glSecondaryColor3sv',
  'glSecondaryColor3s', 'glSecondaryColor3iv', 'glSecondaryColor3i',
  'glSecondaryColor3fv', 'glSecondaryColor3f', 'glSecondaryColor3dv',
  'glSecondaryColor3d', 'glSecondaryColor3bv', 'glSecondaryColor3b',
  'glFogCoorddv', 'glFogCoordd', 'glFogCoordfv', 'glFogCoordf',
  'glSecondaryColorP3uiv', 'glSecondaryColorP3ui', 'glColorP4uiv',
  'glColorP4ui', 'glColorP3uiv', 'glColorP3ui', 'glNormalP3uiv',
  'glNormalP3ui', 'glMultiTexCoordP4uiv', 'glMultiTexCoordP4ui',
  'glMultiTexCoordP3uiv', 'glMultiTexCoordP3ui', 'glMultiTexCoordP2uiv',
  'glMultiTexCoordP2ui', 'glMultiTexCoordP1uiv', 'glMultiTexCoordP1ui',
  'glTexCoordP4uiv', 'glTexCoordP4ui', 'glTexCoordP3uiv', 'glTexCoordP3ui',
  'glTexCoordP2uiv', 'glTexCoordP2ui', 'glTexCoordP1uiv', 'glTexCoordP1ui',
  'glVertexP4uiv', 'glVertexP4ui', 'glVertexP3uiv', 'glVertexP3ui',
  'glVertexP2uiv', 'glVertexP2ui', 'glGetnPolygonStipple',
  'glGetnPixelMapusv', 'glGetnPixelMapuiv', 'glGetnPixelMapfv',
  'glGetnMapiv', 'glGetnMapfv', 'glGetnMapdv', 'isContextCompatible',
  'versionProfile'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QOpenGLFunctions_4_5_Compatibility that Python can
  read are attributes, 25 in all: 'd_1_0_Core', 'd_1_1_Core', 'd_1_2_Core',
  'd_1_3_Core', 'd_1_4_Core', 'd_1_5_Core', 'd_2_0_Core', 'd_2_1_Core',
  'd_3_0_Core', 'd_3_1_Core', 'd_3_2_Core', 'd_3_3_Core', 'd_4_0_Core',
  'd_4_1_Core', 'd_4_2_Core', 'd_4_3_Core', 'd_4_4_Core', 'd_4_5_Core',
  'd_1_0_Deprecated', 'd_1_1_Deprecated', 'd_1_2_Deprecated',
  'd_1_3_Deprecated', 'd_1_4_Deprecated', 'd_3_3_Deprecated',
  'd_4_5_Deprecated'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QOpenGLFunctions_4_5_Compatibility::~QOpenGLFunctions_4_5_Compatibility(
    )': the destructor: Python never removes a C++
    QOpenGLFunctions_4_5_Compatibility.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetTexImage(GLenum
    target, GLint level, GLenum format, GLenum type, void *pixels)': names
    'void', which has no cute class yet.
  - Qt's 'const GLubyte
    *QOpenGLFunctions_4_5_Compatibility::glGetString(GLenum name)': gives
    'unsigned char', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glReadPixels(GLint x,
    GLint y, GLsizei width, GLsizei height, GLenum format, GLenum type, void
    *pixels)': names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexImage2D(GLenum
    target, GLint level, GLint internalformat, GLsizei width, GLsizei height,
    GLint border, GLenum format, GLenum type, const void *pixels)': names
    'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexImage1D(GLenum
    target, GLint level, GLint internalformat, GLsizei width, GLint border,
    GLenum format, GLenum type, const void *pixels)': names 'void', which has
    no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexSubImage2D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei
    height, GLenum format, GLenum type, const void *pixels)': names 'void',
    which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexSubImage1D(GLenum
    target, GLint level, GLint xoffset, GLsizei width, GLenum format, GLenum
    type, const void *pixels)': names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glDrawElements(GLenum
    mode, GLsizei count, GLenum type, const void *indices)': names 'void',
    which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexSubImage3D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei
    width, GLsizei height, GLsizei depth, GLenum format, GLenum type, const
    void *pixels)': names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexImage3D(GLenum
    target, GLint level, GLint internalformat, GLsizei width, GLsizei height,
    GLsizei depth, GLint border, GLenum format, GLenum type, const void
    *pixels)': names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glDrawRangeElements(GLenum
    mode, GLuint start, GLuint end, GLsizei count, GLenum type, const void
    *indices)': names 'void', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetCompressedTexImage(GLenum
    target, GLint level, void *img)': names 'void', which has no cute class
    yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCompressedTexSubImage1D(GLenum
    target, GLint level, GLint xoffset, GLsizei width, GLenum format, GLsizei
    imageSize, const void *data)': names 'void', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCompressedTexSubImage2D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei
    height, GLenum format, GLsizei imageSize, const void *data)': names
    'void', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCompressedTexSubImage3D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei
    width, GLsizei height, GLsizei depth, GLenum format, GLsizei imageSize,
    const void *data)': names 'void', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCompressedTexImage1D(GLenum target,
    GLint level, GLenum internalformat, GLsizei width, GLint border, GLsizei
    imageSize, const void *data)': names 'void', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCompressedTexImage2D(GLenum target,
    GLint level, GLenum internalformat, GLsizei width, GLsizei height, GLint
    border, GLsizei imageSize, const void *data)': names 'void', which has no
    cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCompressedTexImage3D(GLenum target,
    GLint level, GLenum internalformat, GLsizei width, GLsizei height,
    GLsizei depth, GLint border, GLsizei imageSize, const void *data)': names
    'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glMultiDrawElements(GLenum
    mode, const GLsizei *count, GLenum type, const void *const *indices,
    GLsizei drawcount)': names 'void *const', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetBufferPointerv(GLenum
    target, GLenum pname, void **params)': takes a type Python has no way to
    hand over yet.
  - Qt's 'void *QOpenGLFunctions_4_5_Compatibility::glMapBuffer(GLenum
    target, GLenum access)': gives 'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetBufferSubData(GLenum
    target, GLintptr offset, GLsizeiptr size, void *data)': names 'void',
    which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glBufferSubData(GLenum
    target, GLintptr offset, GLsizeiptr size, const void *data)': names
    'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glBufferData(GLenum
    target, GLsizeiptr size, const void *data, GLenum usage)': names 'void',
    which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribPointer(GLuint index,
    GLint size, GLenum type, GLboolean normalized, GLsizei stride, const void
    *pointer)': names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glShaderSource(GLuint
    shader, GLsizei count, const GLchar *const *string, const GLint
    *length)': names 'GLchar *const', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetVertexAttribPointerv(GLuint
    index, GLenum pname, void **pointer)': takes a type Python has no way to
    hand over yet.
  - Qt's 'GLint
    QOpenGLFunctions_4_5_Compatibility::glGetUniformLocation(GLuint program,
    const GLchar *name)': takes the address of numbers, 'GLchar', whose size
    is not the same on every system.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetShaderSource(GLuint
    shader, GLsizei bufSize, GLsizei *length, GLchar *source)': takes the
    address of numbers Qt writes, 'GLchar', and Python cannot know how many
    Qt writes there.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetShaderInfoLog(GLuint
    shader, GLsizei bufSize, GLsizei *length, GLchar *infoLog)': takes the
    address of numbers Qt writes, 'GLchar', and Python cannot know how many
    Qt writes there.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetProgramInfoLog(GLuint
    program, GLsizei bufSize, GLsizei *length, GLchar *infoLog)': takes the
    address of numbers Qt writes, 'GLchar', and Python cannot know how many
    Qt writes there.
  - Qt's 'GLint
    QOpenGLFunctions_4_5_Compatibility::glGetAttribLocation(GLuint program,
    const GLchar *name)': takes the address of numbers, 'GLchar', whose size
    is not the same on every system.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetActiveUniform(GLuint
    program, GLuint index, GLsizei bufSize, GLsizei *length, GLint *size,
    GLenum *type, GLchar *name)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetActiveAttrib(GLuint
    program, GLuint index, GLsizei bufSize, GLsizei *length, GLint *size,
    GLenum *type, GLchar *name)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBindAttribLocation(GLuint program,
    GLuint index, const GLchar *name)': takes the address of numbers,
    'GLchar', whose size is not the same on every system.
  - Qt's 'void *QOpenGLFunctions_4_5_Compatibility::glMapBufferRange(GLenum
    target, GLintptr offset, GLsizeiptr length, GLbitfield access)': gives
    'void', which has no cute class yet.
  - Qt's 'const GLubyte
    *QOpenGLFunctions_4_5_Compatibility::glGetStringi(GLenum name, GLuint
    index)': gives 'unsigned char', which has no cute class yet.
  - Qt's 'GLint
    QOpenGLFunctions_4_5_Compatibility::glGetFragDataLocation(GLuint program,
    const GLchar *name)': takes the address of numbers, 'GLchar', whose size
    is not the same on every system.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBindFragDataLocation(GLuint
    program, GLuint color, const GLchar *name)': takes the address of
    numbers, 'GLchar', whose size is not the same on every system.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribIPointer(GLuint index,
    GLint size, GLenum type, GLsizei stride, const void *pointer)': names
    'void', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetTransformFeedbackVarying(GLuint
    program, GLuint index, GLsizei bufSize, GLsizei *length, GLsizei *size,
    GLenum *type, GLchar *name)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTransformFeedbackVaryings(GLuint
    program, GLsizei count, const GLchar *const *varyings, GLenum
    bufferMode)': names 'GLchar *const', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetActiveUniformBlockName(GLuint
    program, GLuint uniformBlockIndex, GLsizei bufSize, GLsizei *length,
    GLchar *uniformBlockName)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
  - Qt's 'GLuint
    QOpenGLFunctions_4_5_Compatibility::glGetUniformBlockIndex(GLuint
    program, const GLchar *uniformBlockName)': takes the address of numbers,
    'GLchar', whose size is not the same on every system.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetActiveUniformName(GLuint
    program, GLuint uniformIndex, GLsizei bufSize, GLsizei *length, GLchar
    *uniformName)': takes the address of numbers Qt writes, 'GLchar', and
    Python cannot know how many Qt writes there.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetUniformIndices(GLuint
    program, GLsizei uniformCount, const GLchar *const *uniformNames, GLuint
    *uniformIndices)': names 'GLchar *const', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDrawElementsInstanced(GLenum mode,
    GLsizei count, GLenum type, const void *indices, GLsizei instancecount)':
    names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetSynciv(GLsync sync,
    GLenum pname, GLsizei bufSize, GLsizei *length, GLint *values)': names
    'struct __GLsync', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glWaitSync(GLsync sync,
    GLbitfield flags, GLuint64 timeout)': names 'struct __GLsync', which has
    no cute class yet.
  - Qt's 'GLenum QOpenGLFunctions_4_5_Compatibility::glClientWaitSync(GLsync
    sync, GLbitfield flags, GLuint64 timeout)': names 'struct __GLsync',
    which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glDeleteSync(GLsync
    sync)': names 'struct __GLsync', which has no cute class yet.
  - Qt's 'GLboolean QOpenGLFunctions_4_5_Compatibility::glIsSync(GLsync
    sync)': names 'struct __GLsync', which has no cute class yet.
  - Qt's 'GLsync QOpenGLFunctions_4_5_Compatibility::glFenceSync(GLenum
    condition, GLbitfield flags)': gives a type Python has no way to take
    yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiDrawElementsBaseVertex(GLenum
    mode, const GLsizei *count, GLenum type, const void *const *indices,
    GLsizei drawcount, const GLint *basevertex)': names 'void *const', which
    has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDrawElementsInstancedBaseVertex(
    GLenum mode, GLsizei count, GLenum type, const void *indices, GLsizei
    instancecount, GLint basevertex)': names 'void', which has no cute class
    yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDrawRangeElementsBaseVertex(GLenum
    mode, GLuint start, GLuint end, GLsizei count, GLenum type, const void
    *indices, GLint basevertex)': names 'void', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDrawElementsBaseVertex(GLenum mode,
    GLsizei count, GLenum type, const void *indices, GLint basevertex)':
    names 'void', which has no cute class yet.
  - Qt's 'GLint QOpenGLFunctions_4_5_Compatibility::glGetFragDataIndex(GLuint
    program, const GLchar *name)': takes the address of numbers, 'GLchar',
    whose size is not the same on every system.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBindFragDataLocationIndexed(GLuint
    program, GLuint colorNumber, GLuint index, const GLchar *name)': takes
    the address of numbers, 'GLchar', whose size is not the same on every
    system.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetActiveSubroutineName(GLuint
    program, GLenum shadertype, GLuint index, GLsizei bufsize, GLsizei
    *length, GLchar *name)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetActiveSubroutineUniformName(
    GLuint program, GLenum shadertype, GLuint index, GLsizei bufsize, GLsizei
    *length, GLchar *name)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
  - Qt's 'GLuint
    QOpenGLFunctions_4_5_Compatibility::glGetSubroutineIndex(GLuint program,
    GLenum shadertype, const GLchar *name)': takes the address of numbers,
    'GLchar', whose size is not the same on every system.
  - Qt's 'GLint
    QOpenGLFunctions_4_5_Compatibility::glGetSubroutineUniformLocation(GLuint
    program, GLenum shadertype, const GLchar *name)': takes the address of
    numbers, 'GLchar', whose size is not the same on every system.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDrawElementsIndirect(GLenum mode,
    GLenum type, const void *indirect)': names 'void', which has no cute
    class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDrawArraysIndirect(GLenum mode,
    const void *indirect)': names 'void', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribLPointer(GLuint index,
    GLint size, GLenum type, GLsizei stride, const void *pointer)': names
    'void', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetProgramPipelineInfoLog(GLuint
    pipeline, GLsizei bufSize, GLsizei *length, GLchar *infoLog)': takes the
    address of numbers Qt writes, 'GLchar', and Python cannot know how many
    Qt writes there.
  - Qt's 'GLuint
    QOpenGLFunctions_4_5_Compatibility::glCreateShaderProgramv(GLenum type,
    GLsizei count, const GLchar *const *strings)': names 'GLchar *const',
    which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glProgramBinary(GLuint
    program, GLenum binaryFormat, const void *binary, GLsizei length)': names
    'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetProgramBinary(GLuint
    program, GLsizei bufSize, GLsizei *length, GLenum *binaryFormat, void
    *binary)': names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glShaderBinary(GLsizei
    count, const GLuint *shaders, GLenum binaryformat, const void *binary,
    GLsizei length)': names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::
    glDrawElementsInstancedBaseVertexBaseInstance(GLenum mode, GLsizei count,
    GLenum type, const void *indices, GLsizei instancecount, GLint
    basevertex, GLuint baseinstance)': names 'void', which has no cute class
    yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDrawElementsInstancedBaseInstance(
    GLenum mode, GLsizei count, GLenum type, const void *indices, GLsizei
    instancecount, GLuint baseinstance)': names 'void', which has no cute
    class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetObjectPtrLabel(const
    void *ptr, GLsizei bufSize, GLsizei *length, GLchar *label)': names
    'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glObjectPtrLabel(const
    void *ptr, GLsizei length, const GLchar *label)': names 'void', which has
    no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetObjectLabel(GLenum
    identifier, GLuint name, GLsizei bufSize, GLsizei *length, GLchar
    *label)': takes the address of numbers Qt writes, 'GLchar', and Python
    cannot know how many Qt writes there.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glObjectLabel(GLenum
    identifier, GLuint name, GLsizei length, const GLchar *label)': takes the
    address of numbers, 'GLchar', whose size is not the same on every system.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glPushDebugGroup(GLenum
    source, GLuint id, GLsizei length, const GLchar *message)': takes the
    address of numbers, 'GLchar', whose size is not the same on every system.
  - Qt's 'GLuint
    QOpenGLFunctions_4_5_Compatibility::glGetDebugMessageLog(GLuint count,
    GLsizei bufSize, GLenum *sources, GLenum *types, GLuint *ids, GLenum
    *severities, GLsizei *lengths, GLchar *messageLog)': takes the address of
    numbers Qt writes, 'GLchar', and Python cannot know how many Qt writes
    there.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDebugMessageCallback(GLDEBUGPROC
    callback, const void *userParam)': takes a type Python has no way to hand
    over yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDebugMessageInsert(GLenum source,
    GLenum type, GLuint id, GLenum severity, GLsizei length, const GLchar
    *buf)': takes the address of numbers, 'GLchar', whose size is not the
    same on every system.
  - Qt's 'GLint
    QOpenGLFunctions_4_5_Compatibility::glGetProgramResourceLocationIndex(
    GLuint program, GLenum programInterface, const GLchar *name)': takes the
    address of numbers, 'GLchar', whose size is not the same on every system.
  - Qt's 'GLint
    QOpenGLFunctions_4_5_Compatibility::glGetProgramResourceLocation(GLuint
    program, GLenum programInterface, const GLchar *name)': takes the address
    of numbers, 'GLchar', whose size is not the same on every system.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetProgramResourceName(GLuint
    program, GLenum programInterface, GLuint index, GLsizei bufSize, GLsizei
    *length, GLchar *name)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
  - Qt's 'GLuint
    QOpenGLFunctions_4_5_Compatibility::glGetProgramResourceIndex(GLuint
    program, GLenum programInterface, const GLchar *name)': takes the address
    of numbers, 'GLchar', whose size is not the same on every system.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiDrawElementsIndirect(GLenum
    mode, GLenum type, const void *indirect, GLsizei drawcount, GLsizei
    stride)': names 'void', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiDrawArraysIndirect(GLenum
    mode, const void *indirect, GLsizei drawcount, GLsizei stride)': names
    'void', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glClearBufferSubData(GLenum target,
    GLenum internalformat, GLintptr offset, GLsizeiptr size, GLenum format,
    GLenum type, const void *data)': names 'void', which has no cute class
    yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glClearBufferData(GLenum
    target, GLenum internalformat, GLenum format, GLenum type, const void
    *data)': names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glBindVertexBuffers(GLuint
    first, GLsizei count, const GLuint *buffers, const GLintptr *offsets,
    const GLsizei *strides)': takes the address of numbers, 'GLintptr', whose
    size is not the same on every system.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glBindBuffersRange(GLenum
    target, GLuint first, GLsizei count, const GLuint *buffers, const
    GLintptr *offsets, const GLsizeiptr *sizes)': takes the address of
    numbers, 'GLintptr', whose size is not the same on every system.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glClearTexSubImage(GLuint
    texture, GLint level, GLint xoffset, GLint yoffset, GLint zoffset,
    GLsizei width, GLsizei height, GLsizei depth, GLenum format, GLenum type,
    const void *data)': names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glClearTexImage(GLuint
    texture, GLint level, GLenum format, GLenum type, const void *data)':
    names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glBufferStorage(GLenum
    target, GLsizeiptr size, const void *data, GLbitfield flags)': names
    'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glReadnPixels(GLint x,
    GLint y, GLsizei width, GLsizei height, GLenum format, GLenum type,
    GLsizei bufSize, void *data)': names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetnTexImage(GLenum
    target, GLint level, GLenum format, GLenum type, GLsizei bufSize, void
    *pixels)': names 'void', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetnCompressedTexImage(GLenum
    target, GLint lod, GLsizei bufSize, void *pixels)': names 'void', which
    has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetCompressedTextureSubImage(GLuint
    texture, GLint level, GLint xoffset, GLint yoffset, GLint zoffset,
    GLsizei width, GLsizei height, GLsizei depth, GLsizei bufSize, void
    *pixels)': names 'void', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetTextureSubImage(GLuint texture,
    GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei width,
    GLsizei height, GLsizei depth, GLenum format, GLenum type, GLsizei
    bufSize, void *pixels)': names 'void', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexArrayVertexBuffers(GLuint
    vaobj, GLuint first, GLsizei count, const GLuint *buffers, const GLintptr
    *offsets, const GLsizei *strides)': takes the address of numbers,
    'GLintptr', whose size is not the same on every system.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetCompressedTextureImage(GLuint
    texture, GLint level, GLsizei bufSize, void *pixels)': names 'void',
    which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetTextureImage(GLuint
    texture, GLint level, GLenum format, GLenum type, GLsizei bufSize, void
    *pixels)': names 'void', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCompressedTextureSubImage3D(GLuint
    texture, GLint level, GLint xoffset, GLint yoffset, GLint zoffset,
    GLsizei width, GLsizei height, GLsizei depth, GLenum format, GLsizei
    imageSize, const void *data)': names 'void', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCompressedTextureSubImage2D(GLuint
    texture, GLint level, GLint xoffset, GLint yoffset, GLsizei width,
    GLsizei height, GLenum format, GLsizei imageSize, const void *data)':
    names 'void', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCompressedTextureSubImage1D(GLuint
    texture, GLint level, GLint xoffset, GLsizei width, GLenum format,
    GLsizei imageSize, const void *data)': names 'void', which has no cute
    class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTextureSubImage3D(GLuint
    texture, GLint level, GLint xoffset, GLint yoffset, GLint zoffset,
    GLsizei width, GLsizei height, GLsizei depth, GLenum format, GLenum type,
    const void *pixels)': names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTextureSubImage2D(GLuint
    texture, GLint level, GLint xoffset, GLint yoffset, GLsizei width,
    GLsizei height, GLenum format, GLenum type, const void *pixels)': names
    'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTextureSubImage1D(GLuint
    texture, GLint level, GLint xoffset, GLsizei width, GLenum format, GLenum
    type, const void *pixels)': names 'void', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetNamedBufferSubData(GLuint
    buffer, GLintptr offset, GLsizeiptr size, void *data)': names 'void',
    which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetNamedBufferPointerv(GLuint
    buffer, GLenum pname, void **params)': takes a type Python has no way to
    hand over yet.
  - Qt's 'void
    *QOpenGLFunctions_4_5_Compatibility::glMapNamedBufferRange(GLuint buffer,
    GLintptr offset, GLsizeiptr length, GLbitfield access)': gives 'void',
    which has no cute class yet.
  - Qt's 'void *QOpenGLFunctions_4_5_Compatibility::glMapNamedBuffer(GLuint
    buffer, GLenum access)': gives 'void', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glClearNamedBufferSubData(GLuint
    buffer, GLenum internalformat, GLintptr offset, GLsizeiptr size, GLenum
    format, GLenum type, const void *data)': names 'void', which has no cute
    class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glClearNamedBufferData(GLuint buffer,
    GLenum internalformat, GLenum format, GLenum type, const void *data)':
    names 'void', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glNamedBufferSubData(GLuint buffer,
    GLintptr offset, GLsizeiptr size, const void *data)': names 'void', which
    has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glNamedBufferData(GLuint
    buffer, GLsizeiptr size, const void *data, GLenum usage)': names 'void',
    which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glNamedBufferStorage(GLuint buffer,
    GLsizeiptr size, const void *data, GLbitfield flags)': names 'void',
    which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glDrawPixels(GLsizei
    width, GLsizei height, GLenum format, GLenum type, const void *pixels)':
    names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glCallLists(GLsizei n,
    GLenum type, const void *lists)': names 'void', which has no cute class
    yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertexPointer(GLint
    size, GLenum type, GLsizei stride, const void *pointer)': names 'void',
    which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoordPointer(GLint
    size, GLenum type, GLsizei stride, const void *pointer)': names 'void',
    which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glNormalPointer(GLenum
    type, GLsizei stride, const void *pointer)': names 'void', which has no
    cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glInterleavedArrays(GLenum
    format, GLsizei stride, const void *pointer)': names 'void', which has no
    cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetPointerv(GLenum
    pname, void **params)': takes a type Python has no way to hand over yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glIndexPointer(GLenum
    type, GLsizei stride, const void *pointer)': names 'void', which has no
    cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glEdgeFlagPointer(GLsizei
    stride, const void *pointer)': names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColorPointer(GLint size,
    GLenum type, GLsizei stride, const void *pointer)': names 'void', which
    has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColorTable(GLenum
    target, GLenum internalformat, GLsizei width, GLenum format, GLenum type,
    const void *table)': names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetColorTable(GLenum
    target, GLenum format, GLenum type, void *table)': names 'void', which
    has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColorSubTable(GLenum
    target, GLsizei start, GLsizei count, GLenum format, GLenum type, const
    void *data)': names 'void', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glConvolutionFilter1D(GLenum target,
    GLenum internalformat, GLsizei width, GLenum format, GLenum type, const
    void *image)': names 'void', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glConvolutionFilter2D(GLenum target,
    GLenum internalformat, GLsizei width, GLsizei height, GLenum format,
    GLenum type, const void *image)': names 'void', which has no cute class
    yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetConvolutionFilter(GLenum target,
    GLenum format, GLenum type, void *image)': names 'void', which has no
    cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetSeparableFilter(GLenum target,
    GLenum format, GLenum type, void *row, void *column, void *span)': names
    'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glSeparableFilter2D(GLenum
    target, GLenum internalformat, GLsizei width, GLsizei height, GLenum
    format, GLenum type, const void *row, const void *column)': names 'void',
    which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetHistogram(GLenum
    target, GLboolean reset, GLenum format, GLenum type, void *values)':
    names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetMinmax(GLenum target,
    GLboolean reset, GLenum format, GLenum type, void *values)': names
    'void', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSecondaryColorPointer(GLint size,
    GLenum type, GLsizei stride, const void *pointer)': names 'void', which
    has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glFogCoordPointer(GLenum
    type, GLsizei stride, const void *pointer)': names 'void', which has no
    cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetnMinmax(GLenum
    target, GLboolean reset, GLenum format, GLenum type, GLsizei bufSize,
    void *values)': names 'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetnHistogram(GLenum
    target, GLboolean reset, GLenum format, GLenum type, GLsizei bufSize,
    void *values)': names 'void', which has no cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetnSeparableFilter(GLenum target,
    GLenum format, GLenum type, GLsizei rowBufSize, void *row, GLsizei
    columnBufSize, void *column, void *span)': names 'void', which has no
    cute class yet.
  - Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetnConvolutionFilter(GLenum
    target, GLenum format, GLenum type, GLsizei bufSize, void *image)': names
    'void', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetnColorTable(GLenum
    target, GLenum format, GLenum type, GLsizei bufSize, void *table)': names
    'void', which has no cute class yet.

  What to expect
  --------------

  - The C++ QOpenGLFunctions_4_5_Compatibility is created at the first use,
    not by 'QOpenGLFunctions_4_5_Compatibility(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOpenGLFunctions_4_5_Compatibility.
  - Each name of Qt's QOpenGLFunctions_4_5_Compatibility that has no cute
    function yet, 'glBindAttribLocation', 'glBindBuffersRange',
    'glBindFragDataLocation', 'glBindFragDataLocationIndexed',
    'glBindVertexBuffers', 'glBufferData', 'glBufferStorage',
    'glBufferSubData', 'glCallLists', 'glClearBufferData',
    'glClearBufferSubData', 'glClearNamedBufferData',
    'glClearNamedBufferSubData', 'glClearTexImage', 'glClearTexSubImage',
    'glClientWaitSync', 'glColorPointer', 'glColorSubTable', 'glColorTable',
    'glCompressedTexImage1D', 'glCompressedTexImage2D',
    'glCompressedTexImage3D', 'glCompressedTexSubImage1D',
    'glCompressedTexSubImage2D', 'glCompressedTexSubImage3D',
    'glCompressedTextureSubImage1D', 'glCompressedTextureSubImage2D',
    'glCompressedTextureSubImage3D', 'glConvolutionFilter1D',
    'glConvolutionFilter2D', 'glCreateShaderProgramv',
    'glDebugMessageCallback', 'glDebugMessageInsert', 'glDeleteSync',
    'glDrawArraysIndirect', 'glDrawElements', 'glDrawElementsBaseVertex',
    'glDrawElementsIndirect', 'glDrawElementsInstanced',
    'glDrawElementsInstancedBaseInstance',
    'glDrawElementsInstancedBaseVertex',
    'glDrawElementsInstancedBaseVertexBaseInstance', 'glDrawPixels',
    'glDrawRangeElements', 'glDrawRangeElementsBaseVertex',
    'glEdgeFlagPointer', 'glFenceSync', 'glFogCoordPointer',
    'glGetActiveAttrib', 'glGetActiveSubroutineName',
    'glGetActiveSubroutineUniformName', 'glGetActiveUniform',
    'glGetActiveUniformBlockName', 'glGetActiveUniformName',
    'glGetAttribLocation', 'glGetBufferPointerv', 'glGetBufferSubData',
    'glGetColorTable', 'glGetCompressedTexImage',
    'glGetCompressedTextureImage', 'glGetCompressedTextureSubImage',
    'glGetConvolutionFilter', 'glGetDebugMessageLog', 'glGetFragDataIndex',
    'glGetFragDataLocation', 'glGetHistogram', 'glGetMinmax',
    'glGetNamedBufferPointerv', 'glGetNamedBufferSubData',
    'glGetObjectLabel', 'glGetObjectPtrLabel', 'glGetPointerv',
    'glGetProgramBinary', 'glGetProgramInfoLog',
    'glGetProgramPipelineInfoLog', 'glGetProgramResourceIndex',
    'glGetProgramResourceLocation', 'glGetProgramResourceLocationIndex',
    'glGetProgramResourceName', 'glGetSeparableFilter', 'glGetShaderInfoLog',
    'glGetShaderSource', 'glGetString', 'glGetStringi',
    'glGetSubroutineIndex', 'glGetSubroutineUniformLocation', 'glGetSynciv',
    'glGetTexImage', 'glGetTextureImage', 'glGetTextureSubImage',
    'glGetTransformFeedbackVarying', 'glGetUniformBlockIndex',
    'glGetUniformIndices', 'glGetUniformLocation',
    'glGetVertexAttribPointerv', 'glGetnColorTable',
    'glGetnCompressedTexImage', 'glGetnConvolutionFilter', 'glGetnHistogram',
    'glGetnMinmax', 'glGetnSeparableFilter', 'glGetnTexImage',
    'glIndexPointer', 'glInterleavedArrays', 'glIsSync', 'glMapBuffer',
    'glMapBufferRange', 'glMapNamedBuffer', 'glMapNamedBufferRange',
    'glMultiDrawArraysIndirect', 'glMultiDrawElements',
    'glMultiDrawElementsBaseVertex', 'glMultiDrawElementsIndirect',
    'glNamedBufferData', 'glNamedBufferStorage', 'glNamedBufferSubData',
    'glNormalPointer', 'glObjectLabel', 'glObjectPtrLabel',
    'glProgramBinary', 'glPushDebugGroup', 'glReadPixels', 'glReadnPixels',
    'glSecondaryColorPointer', 'glSeparableFilter2D', 'glShaderBinary',
    'glShaderSource', 'glTexCoordPointer', 'glTexImage1D', 'glTexImage2D',
    'glTexImage3D', 'glTexSubImage1D', 'glTexSubImage2D', 'glTexSubImage3D',
    'glTextureSubImage1D', 'glTextureSubImage2D', 'glTextureSubImage3D',
    'glTransformFeedbackVaryings', 'glVertexArrayVertexBuffers',
    'glVertexAttribIPointer', 'glVertexAttribLPointer',
    'glVertexAttribPointer', 'glVertexPointer', 'glWaitSync', holds a
    function that raises 'NotImplementedError', and its docstring says why.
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
    QOpenGLFunctions_4_5_Compatibility::isContextCompatible(QOpenGLContext
    *context)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    context : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QOpenGLFunctions_4_5_Compatibility::isContextCompatible(
    #      QOpenGLContext *context)
    return Rituals.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19isContextCompatible'
        'EP14QOpenGLContext',
        CuteMixin._addressOf(context),
    )

  @staticmethod
  def versionProfile() -> QOpenGLVersionProfile:
    """
    Calls Qt's 'QOpenGLVersionProfile
    QOpenGLFunctions_4_5_Compatibility::versionProfile()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Returns
    -------

    QOpenGLVersionProfile
      A new cute QOpenGLVersionProfile around the copy Qt gave back. Python
      owns it.
    """
    #  QOpenGLVersionProfile
    #      QOpenGLFunctions_4_5_Compatibility::versionProfile()
    address = Rituals.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14versionProfileEv',
    )
    from . import QOpenGLVersionProfile
    return QOpenGLVersionProfile._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_4_5_Compatibility'

  #  A C++ QOpenGLFunctions_4_5_Compatibility Python makes is of a C++ class
  #  of ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QOpenGLFunctions_4_5_Compatibility'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLFunctions_4_5_Compatibility, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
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
  d_4_4_Core = Field()
  d_4_5_Core = Field()
  d_1_0_Deprecated = Field()
  d_1_1_Deprecated = Field()
  d_1_2_Deprecated = Field()
  d_1_3_Deprecated = Field()
  d_1_4_Deprecated = Field()
  d_3_3_Deprecated = Field()
  d_4_5_Deprecated = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_1_0_Core.GET
  def _getD_1_0_Core(self) -> Optional[QOpenGLFunctions_1_0_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_0_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_1_0_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_0_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_1_0_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_5_Compatibility10d_1_0_Core',
    )
    from . import QOpenGLFunctions_1_0_CoreBackend
    return QOpenGLFunctions_1_0_CoreBackend._cuteAt(address)

  @d_1_1_Core.GET
  def _getD_1_1_Core(self) -> Optional[QOpenGLFunctions_1_1_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_1_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_1_1_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_1_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_1_1_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_5_Compatibility10d_1_1_Core',
    )
    from . import QOpenGLFunctions_1_1_CoreBackend
    return QOpenGLFunctions_1_1_CoreBackend._cuteAt(address)

  @d_1_2_Core.GET
  def _getD_1_2_Core(self) -> Optional[QOpenGLFunctions_1_2_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_2_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_1_2_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_2_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_1_2_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_5_Compatibility10d_1_2_Core',
    )
    from . import QOpenGLFunctions_1_2_CoreBackend
    return QOpenGLFunctions_1_2_CoreBackend._cuteAt(address)

  @d_1_3_Core.GET
  def _getD_1_3_Core(self) -> Optional[QOpenGLFunctions_1_3_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_3_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_1_3_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_3_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_1_3_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_5_Compatibility10d_1_3_Core',
    )
    from . import QOpenGLFunctions_1_3_CoreBackend
    return QOpenGLFunctions_1_3_CoreBackend._cuteAt(address)

  @d_1_4_Core.GET
  def _getD_1_4_Core(self) -> Optional[QOpenGLFunctions_1_4_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_4_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_1_4_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_4_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_1_4_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_5_Compatibility10d_1_4_Core',
    )
    from . import QOpenGLFunctions_1_4_CoreBackend
    return QOpenGLFunctions_1_4_CoreBackend._cuteAt(address)

  @d_1_5_Core.GET
  def _getD_1_5_Core(self) -> Optional[QOpenGLFunctions_1_5_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_5_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_1_5_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_5_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_1_5_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_5_Compatibility10d_1_5_Core',
    )
    from . import QOpenGLFunctions_1_5_CoreBackend
    return QOpenGLFunctions_1_5_CoreBackend._cuteAt(address)

  @d_2_0_Core.GET
  def _getD_2_0_Core(self) -> Optional[QOpenGLFunctions_2_0_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_2_0_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_2_0_Core'.
    """
    #  reads the data member QOpenGLFunctions_2_0_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_2_0_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_5_Compatibility10d_2_0_Core',
    )
    from . import QOpenGLFunctions_2_0_CoreBackend
    return QOpenGLFunctions_2_0_CoreBackend._cuteAt(address)

  @d_2_1_Core.GET
  def _getD_2_1_Core(self) -> Optional[QOpenGLFunctions_2_1_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_2_1_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_2_1_Core'.
    """
    #  reads the data member QOpenGLFunctions_2_1_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_2_1_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_5_Compatibility10d_2_1_Core',
    )
    from . import QOpenGLFunctions_2_1_CoreBackend
    return QOpenGLFunctions_2_1_CoreBackend._cuteAt(address)

  @d_3_0_Core.GET
  def _getD_3_0_Core(self) -> Optional[QOpenGLFunctions_3_0_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_3_0_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_3_0_Core'.
    """
    #  reads the data member QOpenGLFunctions_3_0_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_3_0_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_5_Compatibility10d_3_0_Core',
    )
    from . import QOpenGLFunctions_3_0_CoreBackend
    return QOpenGLFunctions_3_0_CoreBackend._cuteAt(address)

  @d_3_1_Core.GET
  def _getD_3_1_Core(self) -> Optional[QOpenGLFunctions_3_1_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_3_1_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_3_1_Core'.
    """
    #  reads the data member QOpenGLFunctions_3_1_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_3_1_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_5_Compatibility10d_3_1_Core',
    )
    from . import QOpenGLFunctions_3_1_CoreBackend
    return QOpenGLFunctions_3_1_CoreBackend._cuteAt(address)

  @d_3_2_Core.GET
  def _getD_3_2_Core(self) -> Optional[QOpenGLFunctions_3_2_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_3_2_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_3_2_Core'.
    """
    #  reads the data member QOpenGLFunctions_3_2_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_3_2_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_5_Compatibility10d_3_2_Core',
    )
    from . import QOpenGLFunctions_3_2_CoreBackend
    return QOpenGLFunctions_3_2_CoreBackend._cuteAt(address)

  @d_3_3_Core.GET
  def _getD_3_3_Core(self) -> Optional[QOpenGLFunctions_3_3_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_3_3_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_3_3_Core'.
    """
    #  reads the data member QOpenGLFunctions_3_3_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_3_3_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_5_Compatibility10d_3_3_Core',
    )
    from . import QOpenGLFunctions_3_3_CoreBackend
    return QOpenGLFunctions_3_3_CoreBackend._cuteAt(address)

  @d_4_0_Core.GET
  def _getD_4_0_Core(self) -> Optional[QOpenGLFunctions_4_0_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_4_0_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_4_0_Core'.
    """
    #  reads the data member QOpenGLFunctions_4_0_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_4_0_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_5_Compatibility10d_4_0_Core',
    )
    from . import QOpenGLFunctions_4_0_CoreBackend
    return QOpenGLFunctions_4_0_CoreBackend._cuteAt(address)

  @d_4_1_Core.GET
  def _getD_4_1_Core(self) -> Optional[QOpenGLFunctions_4_1_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_4_1_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_4_1_Core'.
    """
    #  reads the data member QOpenGLFunctions_4_1_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_4_1_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_5_Compatibility10d_4_1_Core',
    )
    from . import QOpenGLFunctions_4_1_CoreBackend
    return QOpenGLFunctions_4_1_CoreBackend._cuteAt(address)

  @d_4_2_Core.GET
  def _getD_4_2_Core(self) -> Optional[QOpenGLFunctions_4_2_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_4_2_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_4_2_Core'.
    """
    #  reads the data member QOpenGLFunctions_4_2_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_4_2_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_5_Compatibility10d_4_2_Core',
    )
    from . import QOpenGLFunctions_4_2_CoreBackend
    return QOpenGLFunctions_4_2_CoreBackend._cuteAt(address)

  @d_4_3_Core.GET
  def _getD_4_3_Core(self) -> Optional[QOpenGLFunctions_4_3_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_4_3_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_4_3_Core'.
    """
    #  reads the data member QOpenGLFunctions_4_3_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_4_3_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_5_Compatibility10d_4_3_Core',
    )
    from . import QOpenGLFunctions_4_3_CoreBackend
    return QOpenGLFunctions_4_3_CoreBackend._cuteAt(address)

  @d_4_4_Core.GET
  def _getD_4_4_Core(self) -> Optional[QOpenGLFunctions_4_4_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_4_4_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_4_4_Core'.
    """
    #  reads the data member QOpenGLFunctions_4_4_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_4_4_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_5_Compatibility10d_4_4_Core',
    )
    from . import QOpenGLFunctions_4_4_CoreBackend
    return QOpenGLFunctions_4_4_CoreBackend._cuteAt(address)

  @d_4_5_Core.GET
  def _getD_4_5_Core(self) -> Optional[QOpenGLFunctions_4_5_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_4_5_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_4_5_Core'.
    """
    #  reads the data member QOpenGLFunctions_4_5_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_4_5_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_5_Compatibility10d_4_5_Core',
    )
    from . import QOpenGLFunctions_4_5_CoreBackend
    return QOpenGLFunctions_4_5_CoreBackend._cuteAt(address)

  @d_1_0_Deprecated.GET
  def _getD_1_0_Deprecated(
      self,
  ) -> Optional[QOpenGLFunctions_1_0_DeprecatedBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_0_DeprecatedBackend *
    QOpenGLFunctions_4_5_Compatibility::d_1_0_Deprecated'.
    """
    #  reads the data member QOpenGLFunctions_1_0_DeprecatedBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_1_0_Deprecated
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_5_Compatibility16d_1_0_Deprecated',
    )
    from . import QOpenGLFunctions_1_0_DeprecatedBackend
    return QOpenGLFunctions_1_0_DeprecatedBackend._cuteAt(address)

  @d_1_1_Deprecated.GET
  def _getD_1_1_Deprecated(
      self,
  ) -> Optional[QOpenGLFunctions_1_1_DeprecatedBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_1_DeprecatedBackend *
    QOpenGLFunctions_4_5_Compatibility::d_1_1_Deprecated'.
    """
    #  reads the data member QOpenGLFunctions_1_1_DeprecatedBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_1_1_Deprecated
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_5_Compatibility16d_1_1_Deprecated',
    )
    from . import QOpenGLFunctions_1_1_DeprecatedBackend
    return QOpenGLFunctions_1_1_DeprecatedBackend._cuteAt(address)

  @d_1_2_Deprecated.GET
  def _getD_1_2_Deprecated(
      self,
  ) -> Optional[QOpenGLFunctions_1_2_DeprecatedBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_2_DeprecatedBackend *
    QOpenGLFunctions_4_5_Compatibility::d_1_2_Deprecated'.
    """
    #  reads the data member QOpenGLFunctions_1_2_DeprecatedBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_1_2_Deprecated
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_5_Compatibility16d_1_2_Deprecated',
    )
    from . import QOpenGLFunctions_1_2_DeprecatedBackend
    return QOpenGLFunctions_1_2_DeprecatedBackend._cuteAt(address)

  @d_1_3_Deprecated.GET
  def _getD_1_3_Deprecated(
      self,
  ) -> Optional[QOpenGLFunctions_1_3_DeprecatedBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_3_DeprecatedBackend *
    QOpenGLFunctions_4_5_Compatibility::d_1_3_Deprecated'.
    """
    #  reads the data member QOpenGLFunctions_1_3_DeprecatedBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_1_3_Deprecated
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_5_Compatibility16d_1_3_Deprecated',
    )
    from . import QOpenGLFunctions_1_3_DeprecatedBackend
    return QOpenGLFunctions_1_3_DeprecatedBackend._cuteAt(address)

  @d_1_4_Deprecated.GET
  def _getD_1_4_Deprecated(
      self,
  ) -> Optional[QOpenGLFunctions_1_4_DeprecatedBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_4_DeprecatedBackend *
    QOpenGLFunctions_4_5_Compatibility::d_1_4_Deprecated'.
    """
    #  reads the data member QOpenGLFunctions_1_4_DeprecatedBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_1_4_Deprecated
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_5_Compatibility16d_1_4_Deprecated',
    )
    from . import QOpenGLFunctions_1_4_DeprecatedBackend
    return QOpenGLFunctions_1_4_DeprecatedBackend._cuteAt(address)

  @d_3_3_Deprecated.GET
  def _getD_3_3_Deprecated(
      self,
  ) -> Optional[QOpenGLFunctions_3_3_DeprecatedBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_3_3_DeprecatedBackend *
    QOpenGLFunctions_4_5_Compatibility::d_3_3_Deprecated'.
    """
    #  reads the data member QOpenGLFunctions_3_3_DeprecatedBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_3_3_Deprecated
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_5_Compatibility16d_3_3_Deprecated',
    )
    from . import QOpenGLFunctions_3_3_DeprecatedBackend
    return QOpenGLFunctions_3_3_DeprecatedBackend._cuteAt(address)

  @d_4_5_Deprecated.GET
  def _getD_4_5_Deprecated(
      self,
  ) -> Optional[QOpenGLFunctions_4_5_DeprecatedBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_4_5_DeprecatedBackend *
    QOpenGLFunctions_4_5_Compatibility::d_4_5_Deprecated'.
    """
    #  reads the data member QOpenGLFunctions_4_5_DeprecatedBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_4_5_Deprecated
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_5_Compatibility16d_4_5_Deprecated',
    )
    from . import QOpenGLFunctions_4_5_DeprecatedBackend
    return QOpenGLFunctions_4_5_DeprecatedBackend._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_1_0_Core.SET
  def _setD_1_0_Core(self, value: QOpenGLFunctions_1_0_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_0_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_1_0_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_0_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_0_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_0_Core', value, QOpenGLFunctions_1_0_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_0_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_1_0_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_5_Compatibility10d_1_0_Core',
        self._addressOf(value),
    )

  @d_1_1_Core.SET
  def _setD_1_1_Core(self, value: QOpenGLFunctions_1_1_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_1_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_1_1_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_1_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_1_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_1_Core', value, QOpenGLFunctions_1_1_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_1_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_1_1_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_5_Compatibility10d_1_1_Core',
        self._addressOf(value),
    )

  @d_1_2_Core.SET
  def _setD_1_2_Core(self, value: QOpenGLFunctions_1_2_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_2_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_1_2_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_2_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_2_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_2_Core', value, QOpenGLFunctions_1_2_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_2_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_1_2_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_5_Compatibility10d_1_2_Core',
        self._addressOf(value),
    )

  @d_1_3_Core.SET
  def _setD_1_3_Core(self, value: QOpenGLFunctions_1_3_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_3_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_1_3_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_3_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_3_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_3_Core', value, QOpenGLFunctions_1_3_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_3_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_1_3_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_5_Compatibility10d_1_3_Core',
        self._addressOf(value),
    )

  @d_1_4_Core.SET
  def _setD_1_4_Core(self, value: QOpenGLFunctions_1_4_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_4_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_1_4_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_4_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_4_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_4_Core', value, QOpenGLFunctions_1_4_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_4_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_1_4_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_5_Compatibility10d_1_4_Core',
        self._addressOf(value),
    )

  @d_1_5_Core.SET
  def _setD_1_5_Core(self, value: QOpenGLFunctions_1_5_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_5_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_1_5_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_5_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_5_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_5_Core', value, QOpenGLFunctions_1_5_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_5_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_1_5_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_5_Compatibility10d_1_5_Core',
        self._addressOf(value),
    )

  @d_2_0_Core.SET
  def _setD_2_0_Core(self, value: QOpenGLFunctions_2_0_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_2_0_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_2_0_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_2_0_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_2_0_CoreBackend, NoneType)):
      raise TypeException(
          'd_2_0_Core', value, QOpenGLFunctions_2_0_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_2_0_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_2_0_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_5_Compatibility10d_2_0_Core',
        self._addressOf(value),
    )

  @d_2_1_Core.SET
  def _setD_2_1_Core(self, value: QOpenGLFunctions_2_1_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_2_1_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_2_1_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_2_1_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_2_1_CoreBackend, NoneType)):
      raise TypeException(
          'd_2_1_Core', value, QOpenGLFunctions_2_1_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_2_1_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_2_1_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_5_Compatibility10d_2_1_Core',
        self._addressOf(value),
    )

  @d_3_0_Core.SET
  def _setD_3_0_Core(self, value: QOpenGLFunctions_3_0_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_3_0_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_3_0_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_3_0_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_3_0_CoreBackend, NoneType)):
      raise TypeException(
          'd_3_0_Core', value, QOpenGLFunctions_3_0_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_3_0_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_3_0_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_5_Compatibility10d_3_0_Core',
        self._addressOf(value),
    )

  @d_3_1_Core.SET
  def _setD_3_1_Core(self, value: QOpenGLFunctions_3_1_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_3_1_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_3_1_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_3_1_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_3_1_CoreBackend, NoneType)):
      raise TypeException(
          'd_3_1_Core', value, QOpenGLFunctions_3_1_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_3_1_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_3_1_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_5_Compatibility10d_3_1_Core',
        self._addressOf(value),
    )

  @d_3_2_Core.SET
  def _setD_3_2_Core(self, value: QOpenGLFunctions_3_2_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_3_2_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_3_2_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_3_2_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_3_2_CoreBackend, NoneType)):
      raise TypeException(
          'd_3_2_Core', value, QOpenGLFunctions_3_2_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_3_2_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_3_2_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_5_Compatibility10d_3_2_Core',
        self._addressOf(value),
    )

  @d_3_3_Core.SET
  def _setD_3_3_Core(self, value: QOpenGLFunctions_3_3_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_3_3_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_3_3_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_3_3_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_3_3_CoreBackend, NoneType)):
      raise TypeException(
          'd_3_3_Core', value, QOpenGLFunctions_3_3_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_3_3_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_3_3_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_5_Compatibility10d_3_3_Core',
        self._addressOf(value),
    )

  @d_4_0_Core.SET
  def _setD_4_0_Core(self, value: QOpenGLFunctions_4_0_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_4_0_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_4_0_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_4_0_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_4_0_CoreBackend, NoneType)):
      raise TypeException(
          'd_4_0_Core', value, QOpenGLFunctions_4_0_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_4_0_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_4_0_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_5_Compatibility10d_4_0_Core',
        self._addressOf(value),
    )

  @d_4_1_Core.SET
  def _setD_4_1_Core(self, value: QOpenGLFunctions_4_1_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_4_1_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_4_1_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_4_1_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_4_1_CoreBackend, NoneType)):
      raise TypeException(
          'd_4_1_Core', value, QOpenGLFunctions_4_1_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_4_1_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_4_1_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_5_Compatibility10d_4_1_Core',
        self._addressOf(value),
    )

  @d_4_2_Core.SET
  def _setD_4_2_Core(self, value: QOpenGLFunctions_4_2_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_4_2_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_4_2_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_4_2_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_4_2_CoreBackend, NoneType)):
      raise TypeException(
          'd_4_2_Core', value, QOpenGLFunctions_4_2_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_4_2_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_4_2_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_5_Compatibility10d_4_2_Core',
        self._addressOf(value),
    )

  @d_4_3_Core.SET
  def _setD_4_3_Core(self, value: QOpenGLFunctions_4_3_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_4_3_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_4_3_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_4_3_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_4_3_CoreBackend, NoneType)):
      raise TypeException(
          'd_4_3_Core', value, QOpenGLFunctions_4_3_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_4_3_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_4_3_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_5_Compatibility10d_4_3_Core',
        self._addressOf(value),
    )

  @d_4_4_Core.SET
  def _setD_4_4_Core(self, value: QOpenGLFunctions_4_4_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_4_4_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_4_4_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_4_4_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_4_4_CoreBackend, NoneType)):
      raise TypeException(
          'd_4_4_Core', value, QOpenGLFunctions_4_4_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_4_4_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_4_4_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_5_Compatibility10d_4_4_Core',
        self._addressOf(value),
    )

  @d_4_5_Core.SET
  def _setD_4_5_Core(self, value: QOpenGLFunctions_4_5_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_4_5_CoreBackend *
    QOpenGLFunctions_4_5_Compatibility::d_4_5_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_4_5_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_4_5_CoreBackend, NoneType)):
      raise TypeException(
          'd_4_5_Core', value, QOpenGLFunctions_4_5_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_4_5_CoreBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_4_5_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_5_Compatibility10d_4_5_Core',
        self._addressOf(value),
    )

  @d_1_0_Deprecated.SET
  def _setD_1_0_Deprecated(
      self,
      value: QOpenGLFunctions_1_0_DeprecatedBackend,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_0_DeprecatedBackend *
    QOpenGLFunctions_4_5_Compatibility::d_1_0_Deprecated'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_0_DeprecatedBackend
    if not isinstance(value, (QOpenGLFunctions_1_0_DeprecatedBackend, NoneType)):
      raise TypeException(
          'd_1_0_Deprecated', value, QOpenGLFunctions_1_0_DeprecatedBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_0_DeprecatedBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_1_0_Deprecated
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_5_Compatibility16d_1_0_Deprecated',
        self._addressOf(value),
    )

  @d_1_1_Deprecated.SET
  def _setD_1_1_Deprecated(
      self,
      value: QOpenGLFunctions_1_1_DeprecatedBackend,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_1_DeprecatedBackend *
    QOpenGLFunctions_4_5_Compatibility::d_1_1_Deprecated'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_1_DeprecatedBackend
    if not isinstance(value, (QOpenGLFunctions_1_1_DeprecatedBackend, NoneType)):
      raise TypeException(
          'd_1_1_Deprecated', value, QOpenGLFunctions_1_1_DeprecatedBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_1_DeprecatedBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_1_1_Deprecated
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_5_Compatibility16d_1_1_Deprecated',
        self._addressOf(value),
    )

  @d_1_2_Deprecated.SET
  def _setD_1_2_Deprecated(
      self,
      value: QOpenGLFunctions_1_2_DeprecatedBackend,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_2_DeprecatedBackend *
    QOpenGLFunctions_4_5_Compatibility::d_1_2_Deprecated'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_2_DeprecatedBackend
    if not isinstance(value, (QOpenGLFunctions_1_2_DeprecatedBackend, NoneType)):
      raise TypeException(
          'd_1_2_Deprecated', value, QOpenGLFunctions_1_2_DeprecatedBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_2_DeprecatedBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_1_2_Deprecated
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_5_Compatibility16d_1_2_Deprecated',
        self._addressOf(value),
    )

  @d_1_3_Deprecated.SET
  def _setD_1_3_Deprecated(
      self,
      value: QOpenGLFunctions_1_3_DeprecatedBackend,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_3_DeprecatedBackend *
    QOpenGLFunctions_4_5_Compatibility::d_1_3_Deprecated'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_3_DeprecatedBackend
    if not isinstance(value, (QOpenGLFunctions_1_3_DeprecatedBackend, NoneType)):
      raise TypeException(
          'd_1_3_Deprecated', value, QOpenGLFunctions_1_3_DeprecatedBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_3_DeprecatedBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_1_3_Deprecated
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_5_Compatibility16d_1_3_Deprecated',
        self._addressOf(value),
    )

  @d_1_4_Deprecated.SET
  def _setD_1_4_Deprecated(
      self,
      value: QOpenGLFunctions_1_4_DeprecatedBackend,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_4_DeprecatedBackend *
    QOpenGLFunctions_4_5_Compatibility::d_1_4_Deprecated'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_4_DeprecatedBackend
    if not isinstance(value, (QOpenGLFunctions_1_4_DeprecatedBackend, NoneType)):
      raise TypeException(
          'd_1_4_Deprecated', value, QOpenGLFunctions_1_4_DeprecatedBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_4_DeprecatedBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_1_4_Deprecated
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_5_Compatibility16d_1_4_Deprecated',
        self._addressOf(value),
    )

  @d_3_3_Deprecated.SET
  def _setD_3_3_Deprecated(
      self,
      value: QOpenGLFunctions_3_3_DeprecatedBackend,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_3_3_DeprecatedBackend *
    QOpenGLFunctions_4_5_Compatibility::d_3_3_Deprecated'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_3_3_DeprecatedBackend
    if not isinstance(value, (QOpenGLFunctions_3_3_DeprecatedBackend, NoneType)):
      raise TypeException(
          'd_3_3_Deprecated', value, QOpenGLFunctions_3_3_DeprecatedBackend, NoneType)
    #  writes the data member QOpenGLFunctions_3_3_DeprecatedBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_3_3_Deprecated
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_5_Compatibility16d_3_3_Deprecated',
        self._addressOf(value),
    )

  @d_4_5_Deprecated.SET
  def _setD_4_5_Deprecated(
      self,
      value: QOpenGLFunctions_4_5_DeprecatedBackend,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_4_5_DeprecatedBackend *
    QOpenGLFunctions_4_5_Compatibility::d_4_5_Deprecated'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_4_5_DeprecatedBackend
    if not isinstance(value, (QOpenGLFunctions_4_5_DeprecatedBackend, NoneType)):
      raise TypeException(
          'd_4_5_Deprecated', value, QOpenGLFunctions_4_5_DeprecatedBackend, NoneType)
    #  writes the data member QOpenGLFunctions_4_5_DeprecatedBackend *
    #      QOpenGLFunctions_4_5_Compatibility::d_4_5_Deprecated
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_5_Compatibility16d_4_5_Deprecated',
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
    'QOpenGLFunctions_4_5_Compatibility::QOpenGLFunctions_4_5_Compatibility(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html
    """
    #  QOpenGLFunctions_4_5_Compatibility::
    #      QOpenGLFunctions_4_5_Compatibility()
    self._noteCreation(
        QOpenGLFunctions_4_5_Compatibility, lambda: Rituals.call(
            'ritual_ZN34QOpenGLFunctions_4_5_CompatibilityC1Ev',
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
    Calls Qt's 'bool
    QOpenGLFunctions_4_5_Compatibility::initializeOpenGLFunctions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html
    """
    #  bool QOpenGLFunctions_4_5_Compatibility::initializeOpenGLFunctions()
    ritual = (
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25initializeOpenGLFun'
        'ctionsEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN34QOpenGLFunctions_4_5_Compatibility25initializeOpe'
          'nGLFunctionsEv')
    return self.uglySide.call(ritual)

  @overload(int, int, int, int)
  def glViewport(self, x: int, y: int, width: int, height: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glViewport(GLint x,
    GLint y, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glViewport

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
    #  void QOpenGLFunctions_4_5_Compatibility::glViewport(GLint x, GLint y,
    #      GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glViewportEiiii',
        x, y, width, height,
    )

  @overload(float, float)
  def glDepthRange(self, nearVal: float, farVal: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDepthRange(GLdouble nearVal,
    GLdouble farVal)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    nearVal : float
      Passed on as it is.

    farVal : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDepthRange(GLdouble
    #      nearVal, GLdouble farVal)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glDepthRangeEdd',
        nearVal, farVal,
    )

  @overload(int)
  def glIsEnabled(self, cap: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_5_Compatibility::glIsEnabled(GLenum cap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    cap : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Compatibility::glIsEnabled(GLenum cap)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glIsEnabledEj', cap,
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
    QOpenGLFunctions_4_5_Compatibility::glGetTexLevelParameteriv(GLenum
    target, GLint level, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetTexLevelParameteriv(
    #      GLenum target, GLint level, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility24glGetTexLevelParame'
        'terivEjijPi',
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
    QOpenGLFunctions_4_5_Compatibility::glGetTexLevelParameterfv(GLenum
    target, GLint level, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetTexLevelParameterfv(
    #      GLenum target, GLint level, GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility24glGetTexLevelParame'
        'terfvEjijPf',
        target, level, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetTexParameteriv(GLenum target,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetTexParameteriv(GLenum
    #      target, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glGetTexParameteriv'
        'EjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexParameterfv(self, target: int, pname: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetTexParameterfv(GLenum target,
    GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetTexParameterfv(GLenum
    #      target, GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glGetTexParameterfv'
        'EjjPf',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glGetIntegerv(self, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetIntegerv(GLenum
    pname, GLint *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'data', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetIntegerv(GLenum pname,
    #      GLint *data)
    data = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glGetIntegervEjPi',
        pname, ctypes.addressof(data),
    )
    return data.value

  @overload(int)
  def glGetFloatv(self, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetFloatv(GLenum
    pname, GLfloat *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'data', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetFloatv(GLenum pname,
    #      GLfloat *data)
    data = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glGetFloatvEjPf',
        pname, ctypes.addressof(data),
    )
    return data.value

  def glGetError(self) -> int:
    """
    Calls Qt's 'GLenum QOpenGLFunctions_4_5_Compatibility::glGetError()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glGetError
    """
    #  GLenum QOpenGLFunctions_4_5_Compatibility::glGetError()
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glGetErrorEv',
    )

  @overload(int)
  def glGetDoublev(self, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetDoublev(GLenum
    pname, GLdouble *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'data', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetDoublev(GLenum pname,
    #      GLdouble *data)
    data = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glGetDoublevEjPd',
        pname, ctypes.addressof(data),
    )
    return data.value

  @overload(int)
  def glGetBooleanv(self, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetBooleanv(GLenum
    pname, GLboolean *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'data', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetBooleanv(GLenum pname,
    #      GLboolean *data)
    data = ctypes.c_ubyte()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glGetBooleanvEjPh',
        pname, ctypes.addressof(data),
    )
    return data.value

  @overload(int)
  def glReadBuffer(self, src: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glReadBuffer(GLenum
    src)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    src : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glReadBuffer(GLenum src)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glReadBufferEj', src,
    )

  @overload(int, int)
  def glPixelStorei(self, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glPixelStorei(GLenum
    pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPixelStorei(GLenum pname,
    #      GLint param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glPixelStoreiEji',
        pname, param,
    )

  @overload(int, float)
  def glPixelStoref(self, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glPixelStoref(GLenum
    pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPixelStoref(GLenum pname,
    #      GLfloat param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glPixelStorefEjf',
        pname, param,
    )

  @overload(int)
  def glDepthFunc(self, func: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glDepthFunc(GLenum
    func)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    func : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDepthFunc(GLenum func)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glDepthFuncEj', func,
    )

  @overload(int, int, int)
  def glStencilOp(self, fail: int, zfail: int, zpass: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glStencilOp(GLenum
    fail, GLenum zfail, GLenum zpass)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    fail : int
      Passed on as it is.

    zfail : int
      Passed on as it is.

    zpass : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glStencilOp(GLenum fail,
    #      GLenum zfail, GLenum zpass)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glStencilOpEjjj',
        fail, zfail, zpass,
    )

  @overload(int, int, int)
  def glStencilFunc(self, func: int, ref: int, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glStencilFunc(GLenum
    func, GLint ref, GLuint mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    func : int
      Passed on as it is.

    ref : int
      Passed on as it is.

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glStencilFunc(GLenum func,
    #      GLint ref, GLuint mask)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glStencilFuncEjij',
        func, ref, mask,
    )

  @overload(int)
  def glLogicOp(self, opcode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glLogicOp(GLenum
    opcode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glLogicOp

    Parameters
    ----------

    opcode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glLogicOp(GLenum opcode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glLogicOpEj', opcode,
    )

  @overload(int, int)
  def glBlendFunc(self, sfactor: int, dfactor: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glBlendFunc(GLenum
    sfactor, GLenum dfactor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    sfactor : int
      Passed on as it is.

    dfactor : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glBlendFunc(GLenum sfactor,
    #      GLenum dfactor)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glBlendFuncEjj',
        sfactor, dfactor,
    )

  def glFlush(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glFlush()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glFlush
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glFlush()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility7glFlushEv',
    )

  def glFinish(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glFinish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glFinish
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glFinish()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility8glFinishEv',
    )

  @overload(int)
  def glEnable(self, cap: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glEnable(GLenum
    cap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glEnable

    Parameters
    ----------

    cap : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glEnable(GLenum cap)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility8glEnableEj', cap,
    )

  @overload(int)
  def glDisable(self, cap: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glDisable(GLenum
    cap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glDisable

    Parameters
    ----------

    cap : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDisable(GLenum cap)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glDisableEj', cap,
    )

  @overload(int)
  def glDepthMask(self, flag: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDepthMask(GLboolean flag)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    flag : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDepthMask(GLboolean flag)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glDepthMaskEh', flag,
    )

  @overload(int, int, int, int)
  def glColorMask(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glColorMask(GLboolean red, GLboolean
    green, GLboolean blue, GLboolean alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glColorMask(GLboolean red,
    #      GLboolean green, GLboolean blue, GLboolean alpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glColorMaskEhhhh',
        red, green, blue, alpha,
    )

  @overload(int)
  def glStencilMask(self, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glStencilMask(GLuint
    mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glStencilMask(GLuint mask)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glStencilMaskEj',
        mask,
    )

  @overload(float)
  def glClearDepth(self, depth: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glClearDepth(GLdouble depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    depth : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glClearDepth(GLdouble depth)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glClearDepthEd',
        depth,
    )

  @overload(int)
  def glClearStencil(self, s: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glClearStencil(GLint
    s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    s : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glClearStencil(GLint s)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glClearStencilEi', s,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glClearColor(GLfloat
    red, GLfloat green, GLfloat blue, GLfloat alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glClearColor(GLfloat red,
    #      GLfloat green, GLfloat blue, GLfloat alpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glClearColorEffff',
        red, green, blue, alpha,
    )

  @overload(int)
  def glClear(self, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glClear(GLbitfield
    mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glClear

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glClear(GLbitfield mask)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility7glClearEj', mask,
    )

  @overload(int)
  def glDrawBuffer(self, buf: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glDrawBuffer(GLenum
    buf)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    buf : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDrawBuffer(GLenum buf)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glDrawBufferEj', buf,
    )

  @overload(int, int, list)
  def glTexParameteriv(self, target: int, pname: int, params: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTexParameteriv(GLenum target,
    GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glTexParameteriv(GLenum
    #      target, GLenum pname, const GLint *params)
    params = (ctypes.c_int * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glTexParameterivEjj'
        'PKi',
        target, pname, ctypes.addressof(params),
    )

  @overload(int, int, int)
  def glTexParameteri(self, target: int, pname: int, param: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTexParameteri(GLenum target, GLenum
    pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexParameteri(GLenum
    #      target, GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glTexParameteriEjji',
        target, pname, param,
    )

  @overload(int, int, list)
  def glTexParameterfv(self, target: int, pname: int, params: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTexParameterfv(GLenum target,
    GLenum pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glTexParameterfv(GLenum
    #      target, GLenum pname, const GLfloat *params)
    params = (ctypes.c_float * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glTexParameterfvEjj'
        'PKf',
        target, pname, ctypes.addressof(params),
    )

  @overload(int, int, float)
  def glTexParameterf(self, target: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTexParameterf(GLenum target, GLenum
    pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexParameterf(GLenum
    #      target, GLenum pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glTexParameterfEjjf',
        target, pname, param,
    )

  @overload(int, int, int, int)
  def glScissor(self, x: int, y: int, width: int, height: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glScissor(GLint x,
    GLint y, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glScissor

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
    #  void QOpenGLFunctions_4_5_Compatibility::glScissor(GLint x, GLint y,
    #      GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glScissorEiiii',
        x, y, width, height,
    )

  @overload(int, int)
  def glPolygonMode(self, face: int, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glPolygonMode(GLenum
    face, GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    face : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPolygonMode(GLenum face,
    #      GLenum mode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glPolygonModeEjj',
        face, mode,
    )

  @overload(float)
  def glPointSize(self, size: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glPointSize(GLfloat
    size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    size : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPointSize(GLfloat size)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glPointSizeEf', size,
    )

  @overload(float)
  def glLineWidth(self, width: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glLineWidth(GLfloat
    width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    width : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glLineWidth(GLfloat width)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glLineWidthEf',
        width,
    )

  @overload(int, int)
  def glHint(self, target: int, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glHint(GLenum
    target, GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glHint

    Parameters
    ----------

    target : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glHint(GLenum target, GLenum
    #      mode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility6glHintEjj',
        target, mode,
    )

  @overload(int)
  def glFrontFace(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glFrontFace(GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glFrontFace(GLenum mode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glFrontFaceEj', mode,
    )

  @overload(int)
  def glCullFace(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glCullFace(GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glCullFace

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glCullFace(GLenum mode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glCullFaceEj', mode,
    )

  @overload(int)
  def glIsTexture(self, texture: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_5_Compatibility::glIsTexture(GLuint texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Compatibility::glIsTexture(GLuint
    #      texture)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glIsTextureEj',
        texture,
    )

  @overload(int)
  def glGenTextures(self, n: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGenTextures(GLsizei n, GLuint
    *textures)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'textures', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGenTextures(GLsizei n,
    #      GLuint *textures)
    textures = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glGenTexturesEiPj',
        n, ctypes.addressof(textures),
    )
    return textures.value

  @overload(int, list)
  def glDeleteTextures(self, n: int, textures: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDeleteTextures(GLsizei n, const
    GLuint *textures)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    textures : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDeleteTextures(GLsizei n,
    #      const GLuint *textures)
    textures = (ctypes.c_uint * len(textures))(*textures)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glDeleteTexturesEiP'
        'Kj',
        n, ctypes.addressof(textures),
    )

  @overload(int, int)
  def glBindTexture(self, target: int, texture: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glBindTexture(GLenum
    target, GLuint texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    texture : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glBindTexture(GLenum target,
    #      GLuint texture)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glBindTextureEjj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCopyTexSubImage2D(GLenum target,
    GLint level, GLint xoffset, GLint yoffset, GLint x, GLint y, GLsizei
    width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glCopyTexSubImage2D(GLenum
    #      target, GLint level, GLint xoffset, GLint yoffset, GLint x, GLint
    #      y, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glCopyTexSubImage2D'
        'Ejiiiiiii',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCopyTexSubImage1D(GLenum target,
    GLint level, GLint xoffset, GLint x, GLint y, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glCopyTexSubImage1D(GLenum
    #      target, GLint level, GLint xoffset, GLint x, GLint y, GLsizei
    #      width)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glCopyTexSubImage1D'
        'Ejiiiii',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCopyTexImage2D(GLenum target, GLint
    level, GLenum internalformat, GLint x, GLint y, GLsizei width, GLsizei
    height, GLint border)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glCopyTexImage2D(GLenum
    #      target, GLint level, GLenum internalformat, GLint x, GLint y,
    #      GLsizei width, GLsizei height, GLint border)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glCopyTexImage2DEji'
        'jiiiii',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCopyTexImage1D(GLenum target, GLint
    level, GLenum internalformat, GLint x, GLint y, GLsizei width, GLint
    border)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glCopyTexImage1D(GLenum
    #      target, GLint level, GLenum internalformat, GLint x, GLint y,
    #      GLsizei width, GLint border)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glCopyTexImage1DEji'
        'jiiii',
        target, level, internalformat, x, y, width, border,
    )

  @overload(float, float)
  def glPolygonOffset(self, factor: float, units: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glPolygonOffset(GLfloat factor,
    GLfloat units)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    factor : float
      Passed on as it is.

    units : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPolygonOffset(GLfloat
    #      factor, GLfloat units)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glPolygonOffsetEff',
        factor, units,
    )

  @overload(int, int, int)
  def glDrawArrays(self, mode: int, first: int, count: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glDrawArrays(GLenum
    mode, GLint first, GLsizei count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDrawArrays(GLenum mode,
    #      GLint first, GLsizei count)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glDrawArraysEjii',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glBlendColor(GLfloat
    red, GLfloat green, GLfloat blue, GLfloat alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glBlendColor(GLfloat red,
    #      GLfloat green, GLfloat blue, GLfloat alpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glBlendColorEffff',
        red, green, blue, alpha,
    )

  @overload(int)
  def glBlendEquation(self, mode: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBlendEquation(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glBlendEquation(GLenum mode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glBlendEquationEj',
        mode,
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCopyTexSubImage3D(GLenum target,
    GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLint x, GLint
    y, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glCopyTexSubImage3D(GLenum
    #      target, GLint level, GLint xoffset, GLint yoffset, GLint zoffset,
    #      GLint x, GLint y, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glCopyTexSubImage3D'
        'Ejiiiiiiii',
        target, level, xoffset, yoffset, zoffset, x, y, width, height,
    )

  @overload(float, int)
  def glSampleCoverage(self, value: float, invert: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSampleCoverage(GLfloat value,
    GLboolean invert)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    value : float
      Passed on as it is.

    invert : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glSampleCoverage(GLfloat
    #      value, GLboolean invert)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glSampleCoverageEfh',
        value, invert,
    )

  @overload(int)
  def glActiveTexture(self, texture: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glActiveTexture(GLenum texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glActiveTexture(GLenum
    #      texture)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glActiveTextureEj',
        texture,
    )

  @overload(int, list)
  def glPointParameteriv(self, pname: int, params: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glPointParameteriv(GLenum pname,
    const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPointParameteriv(GLenum
    #      pname, const GLint *params)
    params = (ctypes.c_int * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glPointParameterivE'
        'jPKi',
        pname, ctypes.addressof(params),
    )

  @overload(int, int)
  def glPointParameteri(self, pname: int, param: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glPointParameteri(GLenum pname, GLint
    param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPointParameteri(GLenum
    #      pname, GLint param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glPointParameteriEj'
        'i',
        pname, param,
    )

  @overload(int, list)
  def glPointParameterfv(self, pname: int, params: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glPointParameterfv(GLenum pname,
    const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPointParameterfv(GLenum
    #      pname, const GLfloat *params)
    params = (ctypes.c_float * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glPointParameterfvE'
        'jPKf',
        pname, ctypes.addressof(params),
    )

  @overload(int, float)
  def glPointParameterf(self, pname: int, param: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glPointParameterf(GLenum pname,
    GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPointParameterf(GLenum
    #      pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glPointParameterfEj'
        'f',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiDrawArrays(GLenum mode, const
    GLint *first, const GLsizei *count, GLsizei drawcount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiDrawArrays(GLenum
    #      mode, const GLint *first, const GLsizei *count, GLsizei drawcount)
    first = (ctypes.c_int * len(first))(*first)
    count = (ctypes.c_int * len(count))(*count)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glMultiDrawArraysEj'
        'PKiS1_i',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBlendFuncSeparate(GLenum
    sfactorRGB, GLenum dfactorRGB, GLenum sfactorAlpha, GLenum
    dfactorAlpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glBlendFuncSeparate(GLenum
    #      sfactorRGB, GLenum dfactorRGB, GLenum sfactorAlpha, GLenum
    #      dfactorAlpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glBlendFuncSeparate'
        'Ejjjj',
        sfactorRGB, dfactorRGB, sfactorAlpha, dfactorAlpha,
    )

  @overload(int, int)
  def glGetBufferParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetBufferParameteriv(GLenum target,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetBufferParameteriv(GLenum
    #      target, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility22glGetBufferParamete'
        'rivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glUnmapBuffer(self, target: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_5_Compatibility::glUnmapBuffer(GLenum target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Compatibility::glUnmapBuffer(GLenum
    #      target)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glUnmapBufferEj',
        target,
    )

  @overload(int)
  def glIsBuffer(self, buffer: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_5_Compatibility::glIsBuffer(GLuint buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glIsBuffer

    Parameters
    ----------

    buffer : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Compatibility::glIsBuffer(GLuint
    #      buffer)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glIsBufferEj',
        buffer,
    )

  @overload(int)
  def glGenBuffers(self, n: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGenBuffers(GLsizei
    n, GLuint *buffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'buffers', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGenBuffers(GLsizei n,
    #      GLuint *buffers)
    buffers = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glGenBuffersEiPj',
        n, ctypes.addressof(buffers),
    )
    return buffers.value

  @overload(int, list)
  def glDeleteBuffers(self, n: int, buffers: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDeleteBuffers(GLsizei n, const
    GLuint *buffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    buffers : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDeleteBuffers(GLsizei n,
    #      const GLuint *buffers)
    buffers = (ctypes.c_uint * len(buffers))(*buffers)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glDeleteBuffersEiPK'
        'j',
        n, ctypes.addressof(buffers),
    )

  @overload(int, int)
  def glBindBuffer(self, target: int, buffer: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glBindBuffer(GLenum
    target, GLuint buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    buffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glBindBuffer(GLenum target,
    #      GLuint buffer)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glBindBufferEjj',
        target, buffer,
    )

  @overload(int, int)
  def glGetQueryObjectuiv(self, id: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetQueryObjectuiv(GLuint id, GLenum
    pname, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetQueryObjectuiv(GLuint
    #      id, GLenum pname, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glGetQueryObjectuiv'
        'EjjPj',
        id, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetQueryObjectiv(self, id: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetQueryObjectiv(GLuint id, GLenum
    pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetQueryObjectiv(GLuint id,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glGetQueryObjectivE'
        'jjPi',
        id, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetQueryiv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetQueryiv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetQueryiv(GLenum target,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glGetQueryivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glEndQuery(self, target: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glEndQuery(GLenum
    target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glEndQuery

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glEndQuery(GLenum target)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glEndQueryEj',
        target,
    )

  @overload(int, int)
  def glBeginQuery(self, target: int, id: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glBeginQuery(GLenum
    target, GLuint id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    id : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glBeginQuery(GLenum target,
    #      GLuint id)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glBeginQueryEjj',
        target, id,
    )

  @overload(int)
  def glIsQuery(self, id: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_5_Compatibility::glIsQuery(GLuint id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glIsQuery

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Compatibility::glIsQuery(GLuint id)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glIsQueryEj', id,
    )

  @overload(int, list)
  def glDeleteQueries(self, n: int, ids: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDeleteQueries(GLsizei n, const
    GLuint *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    ids : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDeleteQueries(GLsizei n,
    #      const GLuint *ids)
    ids = (ctypes.c_uint * len(ids))(*ids)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glDeleteQueriesEiPK'
        'j',
        n, ctypes.addressof(ids),
    )

  @overload(int)
  def glGenQueries(self, n: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGenQueries(GLsizei
    n, GLuint *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'ids', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGenQueries(GLsizei n,
    #      GLuint *ids)
    ids = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glGenQueriesEiPj',
        n, ctypes.addressof(ids),
    )
    return ids.value

  @overload(int, list)
  def glVertexAttrib4usv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4usv(GLuint index,
    const GLushort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4usv(GLuint
    #      index, const GLushort *v)
    v = (ctypes.c_ushort * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glVertexAttrib4usvE'
        'jPKt',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttrib4uiv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4uiv(GLuint index,
    const GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4uiv(GLuint
    #      index, const GLuint *v)
    v = (ctypes.c_uint * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glVertexAttrib4uivE'
        'jPKj',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttrib4ubv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4ubv(GLuint index,
    const GLubyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4ubv(GLuint
    #      index, const GLubyte *v)
    v = (ctypes.c_ubyte * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glVertexAttrib4ubvE'
        'jPKh',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttrib4sv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4sv(GLuint index, const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4sv(GLuint
    #      index, const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glVertexAttrib4svEj'
        'PKs',
        index, ctypes.addressof(v),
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4s(GLuint index,
    GLshort x, GLshort y, GLshort z, GLshort w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4s(GLuint
    #      index, GLshort x, GLshort y, GLshort z, GLshort w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glVertexAttrib4sEjs'
        'sss',
        index, x, y, z, w,
    )

  @overload(int, list)
  def glVertexAttrib4iv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4iv(GLuint index, const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4iv(GLuint
    #      index, const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glVertexAttrib4ivEj'
        'PKi',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttrib4fv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4fv(GLuint index, const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4fv(GLuint
    #      index, const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glVertexAttrib4fvEj'
        'PKf',
        index, ctypes.addressof(v),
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4f(GLuint index,
    GLfloat x, GLfloat y, GLfloat z, GLfloat w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4f(GLuint
    #      index, GLfloat x, GLfloat y, GLfloat z, GLfloat w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glVertexAttrib4fEjf'
        'fff',
        index, x, y, z, w,
    )

  @overload(int, list)
  def glVertexAttrib4dv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4dv(GLuint index, const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4dv(GLuint
    #      index, const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glVertexAttrib4dvEj'
        'PKd',
        index, ctypes.addressof(v),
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4d(GLuint index,
    GLdouble x, GLdouble y, GLdouble z, GLdouble w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4d(GLuint
    #      index, GLdouble x, GLdouble y, GLdouble z, GLdouble w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glVertexAttrib4dEjd'
        'ddd',
        index, x, y, z, w,
    )

  @overload(int, list)
  def glVertexAttrib4bv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4bv(GLuint index, const
    GLbyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4bv(GLuint
    #      index, const GLbyte *v)
    v = (ctypes.c_byte * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glVertexAttrib4bvEj'
        'PKa',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttrib4Nusv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4Nusv(GLuint index,
    const GLushort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4Nusv(GLuint
    #      index, const GLushort *v)
    v = (ctypes.c_ushort * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glVertexAttrib4Nusv'
        'EjPKt',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttrib4Nuiv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4Nuiv(GLuint index,
    const GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4Nuiv(GLuint
    #      index, const GLuint *v)
    v = (ctypes.c_uint * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glVertexAttrib4Nuiv'
        'EjPKj',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttrib4Nubv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4Nubv(GLuint index,
    const GLubyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4Nubv(GLuint
    #      index, const GLubyte *v)
    v = (ctypes.c_ubyte * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glVertexAttrib4Nubv'
        'EjPKh',
        index, ctypes.addressof(v),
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4Nub(GLuint index,
    GLubyte x, GLubyte y, GLubyte z, GLubyte w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4Nub(GLuint
    #      index, GLubyte x, GLubyte y, GLubyte z, GLubyte w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glVertexAttrib4NubE'
        'jhhhh',
        index, x, y, z, w,
    )

  @overload(int, list)
  def glVertexAttrib4Nsv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4Nsv(GLuint index,
    const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4Nsv(GLuint
    #      index, const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glVertexAttrib4NsvE'
        'jPKs',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttrib4Niv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4Niv(GLuint index,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4Niv(GLuint
    #      index, const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glVertexAttrib4NivE'
        'jPKi',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttrib4Nbv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4Nbv(GLuint index,
    const GLbyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib4Nbv(GLuint
    #      index, const GLbyte *v)
    v = (ctypes.c_byte * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glVertexAttrib4NbvE'
        'jPKa',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttrib3sv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib3sv(GLuint index, const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib3sv(GLuint
    #      index, const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glVertexAttrib3svEj'
        'PKs',
        index, ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glVertexAttrib3s(self, index: int, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib3s(GLuint index,
    GLshort x, GLshort y, GLshort z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib3s(GLuint
    #      index, GLshort x, GLshort y, GLshort z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glVertexAttrib3sEjs'
        'ss',
        index, x, y, z,
    )

  @overload(int, list)
  def glVertexAttrib3fv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib3fv(GLuint index, const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib3fv(GLuint
    #      index, const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glVertexAttrib3fvEj'
        'PKf',
        index, ctypes.addressof(v),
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib3f(GLuint index,
    GLfloat x, GLfloat y, GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib3f(GLuint
    #      index, GLfloat x, GLfloat y, GLfloat z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glVertexAttrib3fEjf'
        'ff',
        index, x, y, z,
    )

  @overload(int, list)
  def glVertexAttrib3dv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib3dv(GLuint index, const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib3dv(GLuint
    #      index, const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glVertexAttrib3dvEj'
        'PKd',
        index, ctypes.addressof(v),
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib3d(GLuint index,
    GLdouble x, GLdouble y, GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib3d(GLuint
    #      index, GLdouble x, GLdouble y, GLdouble z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glVertexAttrib3dEjd'
        'dd',
        index, x, y, z,
    )

  @overload(int, list)
  def glVertexAttrib2sv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib2sv(GLuint index, const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib2sv(GLuint
    #      index, const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glVertexAttrib2svEj'
        'PKs',
        index, ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glVertexAttrib2s(self, index: int, x: int, y: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib2s(GLuint index,
    GLshort x, GLshort y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib2s(GLuint
    #      index, GLshort x, GLshort y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glVertexAttrib2sEjs'
        's',
        index, x, y,
    )

  @overload(int, list)
  def glVertexAttrib2fv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib2fv(GLuint index, const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib2fv(GLuint
    #      index, const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glVertexAttrib2fvEj'
        'PKf',
        index, ctypes.addressof(v),
    )

  @overload(int, float, float)
  def glVertexAttrib2f(self, index: int, x: float, y: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib2f(GLuint index,
    GLfloat x, GLfloat y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib2f(GLuint
    #      index, GLfloat x, GLfloat y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glVertexAttrib2fEjf'
        'f',
        index, x, y,
    )

  @overload(int, list)
  def glVertexAttrib2dv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib2dv(GLuint index, const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib2dv(GLuint
    #      index, const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glVertexAttrib2dvEj'
        'PKd',
        index, ctypes.addressof(v),
    )

  @overload(int, float, float)
  def glVertexAttrib2d(self, index: int, x: float, y: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib2d(GLuint index,
    GLdouble x, GLdouble y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib2d(GLuint
    #      index, GLdouble x, GLdouble y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glVertexAttrib2dEjd'
        'd',
        index, x, y,
    )

  @overload(int, list)
  def glVertexAttrib1sv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib1sv(GLuint index, const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib1sv(GLuint
    #      index, const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glVertexAttrib1svEj'
        'PKs',
        index, ctypes.addressof(v),
    )

  @overload(int, int)
  def glVertexAttrib1s(self, index: int, x: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib1s(GLuint index,
    GLshort x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib1s(GLuint
    #      index, GLshort x)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glVertexAttrib1sEjs',
        index, x,
    )

  @overload(int, list)
  def glVertexAttrib1fv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib1fv(GLuint index, const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib1fv(GLuint
    #      index, const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glVertexAttrib1fvEj'
        'PKf',
        index, ctypes.addressof(v),
    )

  @overload(int, float)
  def glVertexAttrib1f(self, index: int, x: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib1f(GLuint index,
    GLfloat x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib1f(GLuint
    #      index, GLfloat x)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glVertexAttrib1fEjf',
        index, x,
    )

  @overload(int, list)
  def glVertexAttrib1dv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib1dv(GLuint index, const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib1dv(GLuint
    #      index, const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glVertexAttrib1dvEj'
        'PKd',
        index, ctypes.addressof(v),
    )

  @overload(int, float)
  def glVertexAttrib1d(self, index: int, x: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttrib1d(GLuint index,
    GLdouble x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttrib1d(GLuint
    #      index, GLdouble x)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glVertexAttrib1dEjd',
        index, x,
    )

  @overload(int)
  def glValidateProgram(self, program: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glValidateProgram(GLuint program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glValidateProgram(GLuint
    #      program)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glValidateProgramEj',
        program,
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glUniformMatrix4fv(GLint location,
    GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniformMatrix4fv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLfloat
    #      *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glUniformMatrix4fvE'
        'iihPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glUniformMatrix3fv(GLint location,
    GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniformMatrix3fv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLfloat
    #      *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glUniformMatrix3fvE'
        'iihPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glUniformMatrix2fv(GLint location,
    GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniformMatrix2fv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLfloat
    #      *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glUniformMatrix2fvE'
        'iihPKf',
        location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform4iv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform4iv(GLint
    location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform4iv(GLint location,
    #      GLsizei count, const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glUniform4ivEiiPKi',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform3iv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform3iv(GLint
    location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform3iv(GLint location,
    #      GLsizei count, const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glUniform3ivEiiPKi',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform2iv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform2iv(GLint
    location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform2iv(GLint location,
    #      GLsizei count, const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glUniform2ivEiiPKi',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform1iv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform1iv(GLint
    location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform1iv(GLint location,
    #      GLsizei count, const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glUniform1ivEiiPKi',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform4fv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform4fv(GLint
    location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform4fv(GLint location,
    #      GLsizei count, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glUniform4fvEiiPKf',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform3fv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform3fv(GLint
    location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform3fv(GLint location,
    #      GLsizei count, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glUniform3fvEiiPKf',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform2fv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform2fv(GLint
    location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform2fv(GLint location,
    #      GLsizei count, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glUniform2fvEiiPKf',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform1fv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform1fv(GLint
    location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform1fv(GLint location,
    #      GLsizei count, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glUniform1fvEiiPKf',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform4i(GLint
    location, GLint v0, GLint v1, GLint v2, GLint v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform4i(GLint location,
    #      GLint v0, GLint v1, GLint v2, GLint v3)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glUniform4iEiiiii',
        location, v0, v1, v2, v3,
    )

  @overload(int, int, int, int)
  def glUniform3i(self, location: int, v0: int, v1: int, v2: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform3i(GLint
    location, GLint v0, GLint v1, GLint v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform3i(GLint location,
    #      GLint v0, GLint v1, GLint v2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glUniform3iEiiii',
        location, v0, v1, v2,
    )

  @overload(int, int, int)
  def glUniform2i(self, location: int, v0: int, v1: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform2i(GLint
    location, GLint v0, GLint v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.

    v1 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform2i(GLint location,
    #      GLint v0, GLint v1)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glUniform2iEiii',
        location, v0, v1,
    )

  @overload(int, int)
  def glUniform1i(self, location: int, v0: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform1i(GLint
    location, GLint v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform1i(GLint location,
    #      GLint v0)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glUniform1iEii',
        location, v0,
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform4f(GLint
    location, GLfloat v0, GLfloat v1, GLfloat v2, GLfloat v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform4f(GLint location,
    #      GLfloat v0, GLfloat v1, GLfloat v2, GLfloat v3)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glUniform4fEiffff',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform3f(GLint
    location, GLfloat v0, GLfloat v1, GLfloat v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform3f(GLint location,
    #      GLfloat v0, GLfloat v1, GLfloat v2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glUniform3fEifff',
        location, v0, v1, v2,
    )

  @overload(int, float, float)
  def glUniform2f(self, location: int, v0: float, v1: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform2f(GLint
    location, GLfloat v0, GLfloat v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : float
      Passed on as it is.

    v1 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform2f(GLint location,
    #      GLfloat v0, GLfloat v1)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glUniform2fEiff',
        location, v0, v1,
    )

  @overload(int, float)
  def glUniform1f(self, location: int, v0: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform1f(GLint
    location, GLfloat v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform1f(GLint location,
    #      GLfloat v0)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glUniform1fEif',
        location, v0,
    )

  @overload(int)
  def glUseProgram(self, program: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUseProgram(GLuint
    program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glUseProgram(GLuint program)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glUseProgramEj',
        program,
    )

  @overload(int)
  def glLinkProgram(self, program: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glLinkProgram(GLuint
    program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glLinkProgram(GLuint program)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glLinkProgramEj',
        program,
    )

  @overload(int)
  def glIsShader(self, shader: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_5_Compatibility::glIsShader(GLuint shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glIsShader

    Parameters
    ----------

    shader : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Compatibility::glIsShader(GLuint
    #      shader)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glIsShaderEj',
        shader,
    )

  @overload(int)
  def glIsProgram(self, program: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_5_Compatibility::glIsProgram(GLuint program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Compatibility::glIsProgram(GLuint
    #      program)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glIsProgramEj',
        program,
    )

  @overload(int, int)
  def glGetVertexAttribiv(self, index: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetVertexAttribiv(GLuint index,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetVertexAttribiv(GLuint
    #      index, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glGetVertexAttribiv'
        'EjjPi',
        index, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetVertexAttribfv(self, index: int, pname: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetVertexAttribfv(GLuint index,
    GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetVertexAttribfv(GLuint
    #      index, GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glGetVertexAttribfv'
        'EjjPf',
        index, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetVertexAttribdv(self, index: int, pname: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetVertexAttribdv(GLuint index,
    GLenum pname, GLdouble *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetVertexAttribdv(GLuint
    #      index, GLenum pname, GLdouble *params)
    params = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glGetVertexAttribdv'
        'EjjPd',
        index, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetUniformiv(self, program: int, location: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetUniformiv(GLuint program, GLint
    location, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetUniformiv(GLuint
    #      program, GLint location, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glGetUniformivEjiPi',
        program, location, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetUniformfv(self, program: int, location: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetUniformfv(GLuint program, GLint
    location, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetUniformfv(GLuint
    #      program, GLint location, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glGetUniformfvEjiPf',
        program, location, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetShaderiv(self, shader: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetShaderiv(GLuint
    shader, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetShaderiv(GLuint shader,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glGetShaderivEjjPi',
        shader, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetProgramiv(self, program: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetProgramiv(GLuint program, GLenum
    pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetProgramiv(GLuint
    #      program, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glGetProgramivEjjPi',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetAttachedShaders(GLuint program,
    GLsizei maxCount, GLsizei *count, GLuint *shaders)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    maxCount : int
      Passed on as it is.

    Returns
    -------

    Tuple[int, int]
      What Qt left in 'count' and 'shaders', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetAttachedShaders(GLuint
    #      program, GLsizei maxCount, GLsizei *count, GLuint *shaders)
    count = ctypes.c_int()
    shaders = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glGetAttachedShader'
        'sEjiPiPj',
        program, maxCount, ctypes.addressof(count),
        ctypes.addressof(shaders),
    )
    return count.value, shaders.value

  @overload(int)
  def glEnableVertexAttribArray(self, index: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glEnableVertexAttribArray(GLuint
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glEnableVertexAttribArray(
    #      GLuint index)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glEnableVertexAttri'
        'bArrayEj',
        index,
    )

  @overload(int)
  def glDisableVertexAttribArray(self, index: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDisableVertexAttribArray(GLuint
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDisableVertexAttribArray(
    #      GLuint index)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility26glDisableVertexAttr'
        'ibArrayEj',
        index,
    )

  @overload(int, int)
  def glDetachShader(self, program: int, shader: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDetachShader(GLuint program, GLuint
    shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    shader : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDetachShader(GLuint
    #      program, GLuint shader)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glDetachShaderEjj',
        program, shader,
    )

  @overload(int)
  def glDeleteShader(self, shader: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDeleteShader(GLuint shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    shader : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDeleteShader(GLuint shader)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glDeleteShaderEj',
        shader,
    )

  @overload(int)
  def glDeleteProgram(self, program: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDeleteProgram(GLuint program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDeleteProgram(GLuint
    #      program)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glDeleteProgramEj',
        program,
    )

  @overload(int)
  def glCreateShader(self, type: int) -> int:
    """
    Calls Qt's 'GLuint
    QOpenGLFunctions_4_5_Compatibility::glCreateShader(GLenum type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.
    """
    #  GLuint QOpenGLFunctions_4_5_Compatibility::glCreateShader(GLenum type)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glCreateShaderEj',
        type,
    )

  def glCreateProgram(self) -> int:
    """
    Calls Qt's 'GLuint
    QOpenGLFunctions_4_5_Compatibility::glCreateProgram()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html
    """
    #  GLuint QOpenGLFunctions_4_5_Compatibility::glCreateProgram()
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glCreateProgramEv',
    )

  @overload(int)
  def glCompileShader(self, shader: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCompileShader(GLuint shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    shader : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glCompileShader(GLuint
    #      shader)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glCompileShaderEj',
        shader,
    )

  @overload(int, int)
  def glAttachShader(self, program: int, shader: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glAttachShader(GLuint program, GLuint
    shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    shader : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glAttachShader(GLuint
    #      program, GLuint shader)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glAttachShaderEjj',
        program, shader,
    )

  @overload(int, int)
  def glStencilMaskSeparate(self, face: int, mask: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glStencilMaskSeparate(GLenum face,
    GLuint mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    face : int
      Passed on as it is.

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glStencilMaskSeparate(GLenum
    #      face, GLuint mask)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility21glStencilMaskSepara'
        'teEjj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glStencilFuncSeparate(GLenum face,
    GLenum func, GLint ref, GLuint mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glStencilFuncSeparate(GLenum
    #      face, GLenum func, GLint ref, GLuint mask)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility21glStencilFuncSepara'
        'teEjjij',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glStencilOpSeparate(GLenum face,
    GLenum sfail, GLenum dpfail, GLenum dppass)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glStencilOpSeparate(GLenum
    #      face, GLenum sfail, GLenum dpfail, GLenum dppass)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glStencilOpSeparate'
        'Ejjjj',
        face, sfail, dpfail, dppass,
    )

  @overload(int, list)
  def glDrawBuffers(self, n: int, bufs: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDrawBuffers(GLsizei n, const GLenum
    *bufs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    bufs : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDrawBuffers(GLsizei n,
    #      const GLenum *bufs)
    bufs = (ctypes.c_uint * len(bufs))(*bufs)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glDrawBuffersEiPKj',
        n, ctypes.addressof(bufs),
    )

  @overload(int, int)
  def glBlendEquationSeparate(self, modeRGB: int, modeAlpha: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBlendEquationSeparate(GLenum
    modeRGB, GLenum modeAlpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    modeRGB : int
      Passed on as it is.

    modeAlpha : int
      Passed on as it is.
    """
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glBlendEquationSeparate(GLenum
    #      modeRGB, GLenum modeAlpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glBlendEquationSepa'
        'rateEjj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glUniformMatrix4x3fv(GLint location,
    GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniformMatrix4x3fv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLfloat
    #      *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glUniformMatrix4x3f'
        'vEiihPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glUniformMatrix3x4fv(GLint location,
    GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniformMatrix3x4fv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLfloat
    #      *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glUniformMatrix3x4f'
        'vEiihPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glUniformMatrix4x2fv(GLint location,
    GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniformMatrix4x2fv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLfloat
    #      *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glUniformMatrix4x2f'
        'vEiihPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glUniformMatrix2x4fv(GLint location,
    GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniformMatrix2x4fv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLfloat
    #      *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glUniformMatrix2x4f'
        'vEiihPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glUniformMatrix3x2fv(GLint location,
    GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniformMatrix3x2fv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLfloat
    #      *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glUniformMatrix3x2f'
        'vEiihPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glUniformMatrix2x3fv(GLint location,
    GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniformMatrix2x3fv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLfloat
    #      *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glUniformMatrix2x3f'
        'vEiihPKf',
        location, count, transpose, ctypes.addressof(value),
    )

  @overload(int)
  def glIsVertexArray(self, array: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_5_Compatibility::glIsVertexArray(GLuint array)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    array : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Compatibility::glIsVertexArray(GLuint
    #      array)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glIsVertexArrayEj',
        array,
    )

  @overload(int)
  def glGenVertexArrays(self, n: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGenVertexArrays(GLsizei n, GLuint
    *arrays)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'arrays', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGenVertexArrays(GLsizei n,
    #      GLuint *arrays)
    arrays = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glGenVertexArraysEi'
        'Pj',
        n, ctypes.addressof(arrays),
    )
    return arrays.value

  @overload(int, list)
  def glDeleteVertexArrays(self, n: int, arrays: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDeleteVertexArrays(GLsizei n, const
    GLuint *arrays)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    arrays : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDeleteVertexArrays(GLsizei
    #      n, const GLuint *arrays)
    arrays = (ctypes.c_uint * len(arrays))(*arrays)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glDeleteVertexArray'
        'sEiPKj',
        n, ctypes.addressof(arrays),
    )

  @overload(int)
  def glBindVertexArray(self, array: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBindVertexArray(GLuint array)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    array : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glBindVertexArray(GLuint
    #      array)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glBindVertexArrayEj',
        array,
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
    QOpenGLFunctions_4_5_Compatibility::glFlushMappedBufferRange(GLenum
    target, GLintptr offset, GLsizeiptr length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    offset : int
      Passed on as it is.

    length : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glFlushMappedBufferRange(
    #      GLenum target, GLintptr offset, GLsizeiptr length)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility24glFlushMappedBuffer'
        'RangeEjll',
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
    QOpenGLFunctions_4_5_Compatibility::glFramebufferTextureLayer(GLenum
    target, GLenum attachment, GLuint texture, GLint level, GLint layer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glFramebufferTextureLayer(
    #      GLenum target, GLenum attachment, GLuint texture, GLint level,
    #      GLint layer)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glFramebufferTextur'
        'eLayerEjjjii',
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
    QOpenGLFunctions_4_5_Compatibility::glRenderbufferStorageMultisample(
    GLenum target, GLsizei samples, GLenum internalformat, GLsizei width,
    GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::
    #      glRenderbufferStorageMultisample(GLenum target, GLsizei samples,
    #      GLenum internalformat, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility32glRenderbufferStora'
        'geMultisampleEjijii',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBlitFramebuffer(GLint srcX0, GLint
    srcY0, GLint srcX1, GLint srcY1, GLint dstX0, GLint dstY0, GLint dstX1,
    GLint dstY1, GLbitfield mask, GLenum filter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glBlitFramebuffer(GLint
    #      srcX0, GLint srcY0, GLint srcX1, GLint srcY1, GLint dstX0, GLint
    #      dstY0, GLint dstX1, GLint dstY1, GLbitfield mask, GLenum filter)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glBlitFramebufferEi'
        'iiiiiiijj',
        srcX0, srcY0, srcX1, srcY1, dstX0, dstY0, dstX1, dstY1, mask, filter,
    )

  @overload(int)
  def glGenerateMipmap(self, target: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGenerateMipmap(GLenum target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGenerateMipmap(GLenum
    #      target)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glGenerateMipmapEj',
        target,
    )

  @overload(int, int, int)
  def glGetFramebufferAttachmentParameteriv(
      self,
      target: int,
      attachment: int,
      pname: int,
  ) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::
    glGetFramebufferAttachmentParameteriv(GLenum target, GLenum attachment,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::
    #      glGetFramebufferAttachmentParameteriv(GLenum target, GLenum
    #      attachment, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility37glGetFramebufferAtt'
        'achmentParameterivEjjjPi',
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
    QOpenGLFunctions_4_5_Compatibility::glFramebufferRenderbuffer(GLenum
    target, GLenum attachment, GLenum renderbuffertarget, GLuint
    renderbuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glFramebufferRenderbuffer(
    #      GLenum target, GLenum attachment, GLenum renderbuffertarget,
    #      GLuint renderbuffer)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glFramebufferRender'
        'bufferEjjjj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glFramebufferTexture3D(GLenum target,
    GLenum attachment, GLenum textarget, GLuint texture, GLint level, GLint
    zoffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glFramebufferTexture3D(GLenum
    #      target, GLenum attachment, GLenum textarget, GLuint texture, GLint
    #      level, GLint zoffset)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility22glFramebufferTextur'
        'e3DEjjjjii',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glFramebufferTexture2D(GLenum target,
    GLenum attachment, GLenum textarget, GLuint texture, GLint level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glFramebufferTexture2D(GLenum
    #      target, GLenum attachment, GLenum textarget, GLuint texture, GLint
    #      level)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility22glFramebufferTextur'
        'e2DEjjjji',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glFramebufferTexture1D(GLenum target,
    GLenum attachment, GLenum textarget, GLuint texture, GLint level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glFramebufferTexture1D(GLenum
    #      target, GLenum attachment, GLenum textarget, GLuint texture, GLint
    #      level)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility22glFramebufferTextur'
        'e1DEjjjji',
        target, attachment, textarget, texture, level,
    )

  @overload(int)
  def glCheckFramebufferStatus(self, target: int) -> int:
    """
    Calls Qt's 'GLenum
    QOpenGLFunctions_4_5_Compatibility::glCheckFramebufferStatus(GLenum
    target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  GLenum QOpenGLFunctions_4_5_Compatibility::glCheckFramebufferStatus(
    #      GLenum target)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility24glCheckFramebufferS'
        'tatusEj',
        target,
    )

  @overload(int)
  def glGenFramebuffers(self, n: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGenFramebuffers(GLsizei n, GLuint
    *framebuffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'framebuffers', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGenFramebuffers(GLsizei n,
    #      GLuint *framebuffers)
    framebuffers = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glGenFramebuffersEi'
        'Pj',
        n, ctypes.addressof(framebuffers),
    )
    return framebuffers.value

  @overload(int, list)
  def glDeleteFramebuffers(self, n: int, framebuffers: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDeleteFramebuffers(GLsizei n, const
    GLuint *framebuffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    framebuffers : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDeleteFramebuffers(GLsizei
    #      n, const GLuint *framebuffers)
    framebuffers = (ctypes.c_uint * len(framebuffers))(*framebuffers)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glDeleteFramebuffer'
        'sEiPKj',
        n, ctypes.addressof(framebuffers),
    )

  @overload(int, int)
  def glBindFramebuffer(self, target: int, framebuffer: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBindFramebuffer(GLenum target,
    GLuint framebuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    framebuffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glBindFramebuffer(GLenum
    #      target, GLuint framebuffer)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glBindFramebufferEj'
        'j',
        target, framebuffer,
    )

  @overload(int)
  def glIsFramebuffer(self, framebuffer: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_5_Compatibility::glIsFramebuffer(GLuint framebuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Compatibility::glIsFramebuffer(GLuint
    #      framebuffer)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glIsFramebufferEj',
        framebuffer,
    )

  @overload(int, int)
  def glGetRenderbufferParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetRenderbufferParameteriv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetRenderbufferParameteriv(
    #      GLenum target, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility28glGetRenderbufferPa'
        'rameterivEjjPi',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glRenderbufferStorage(GLenum target,
    GLenum internalformat, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glRenderbufferStorage(GLenum
    #      target, GLenum internalformat, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility21glRenderbufferStora'
        'geEjjii',
        target, internalformat, width, height,
    )

  @overload(int)
  def glGenRenderbuffers(self, n: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGenRenderbuffers(GLsizei n, GLuint
    *renderbuffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'renderbuffers', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGenRenderbuffers(GLsizei n,
    #      GLuint *renderbuffers)
    renderbuffers = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glGenRenderbuffersE'
        'iPj',
        n, ctypes.addressof(renderbuffers),
    )
    return renderbuffers.value

  @overload(int, list)
  def glDeleteRenderbuffers(self, n: int, renderbuffers: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDeleteRenderbuffers(GLsizei n,
    const GLuint *renderbuffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    renderbuffers : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDeleteRenderbuffers(GLsizei
    #      n, const GLuint *renderbuffers)
    renderbuffers = (ctypes.c_uint * len(renderbuffers))(*renderbuffers)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility21glDeleteRenderbuffe'
        'rsEiPKj',
        n, ctypes.addressof(renderbuffers),
    )

  @overload(int, int)
  def glBindRenderbuffer(self, target: int, renderbuffer: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBindRenderbuffer(GLenum target,
    GLuint renderbuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    renderbuffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glBindRenderbuffer(GLenum
    #      target, GLuint renderbuffer)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glBindRenderbufferE'
        'jj',
        target, renderbuffer,
    )

  @overload(int)
  def glIsRenderbuffer(self, renderbuffer: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_5_Compatibility::glIsRenderbuffer(GLuint
    renderbuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    renderbuffer : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Compatibility::glIsRenderbuffer(GLuint
    #      renderbuffer)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glIsRenderbufferEj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glClearBufferfi(GLenum buffer, GLint
    drawbuffer, GLfloat depth, GLint stencil)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glClearBufferfi(GLenum
    #      buffer, GLint drawbuffer, GLfloat depth, GLint stencil)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glClearBufferfiEjif'
        'i',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glClearBufferfv(GLenum buffer, GLint
    drawbuffer, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glClearBufferfv(GLenum
    #      buffer, GLint drawbuffer, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glClearBufferfvEjiP'
        'Kf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glClearBufferuiv(GLenum buffer, GLint
    drawbuffer, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glClearBufferuiv(GLenum
    #      buffer, GLint drawbuffer, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glClearBufferuivEji'
        'PKj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glClearBufferiv(GLenum buffer, GLint
    drawbuffer, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glClearBufferiv(GLenum
    #      buffer, GLint drawbuffer, const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glClearBufferivEjiP'
        'Ki',
        buffer, drawbuffer, ctypes.addressof(value),
    )

  @overload(int, int)
  def glGetTexParameterIuiv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetTexParameterIuiv(GLenum target,
    GLenum pname, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetTexParameterIuiv(GLenum
    #      target, GLenum pname, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility21glGetTexParameterIu'
        'ivEjjPj',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexParameterIiv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetTexParameterIiv(GLenum target,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetTexParameterIiv(GLenum
    #      target, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glGetTexParameterIi'
        'vEjjPi',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTexParameterIuiv(GLenum target,
    GLenum pname, const GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glTexParameterIuiv(GLenum
    #      target, GLenum pname, const GLuint *params)
    params = (ctypes.c_uint * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glTexParameterIuivE'
        'jjPKj',
        target, pname, ctypes.addressof(params),
    )

  @overload(int, int, list)
  def glTexParameterIiv(self, target: int, pname: int, params: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTexParameterIiv(GLenum target,
    GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glTexParameterIiv(GLenum
    #      target, GLenum pname, const GLint *params)
    params = (ctypes.c_int * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glTexParameterIivEj'
        'jPKi',
        target, pname, ctypes.addressof(params),
    )

  @overload(int, int, list)
  def glUniform4uiv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform4uiv(GLint
    location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform4uiv(GLint location,
    #      GLsizei count, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glUniform4uivEiiPKj',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform3uiv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform3uiv(GLint
    location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform3uiv(GLint location,
    #      GLsizei count, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glUniform3uivEiiPKj',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform2uiv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform2uiv(GLint
    location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform2uiv(GLint location,
    #      GLsizei count, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glUniform2uivEiiPKj',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform1uiv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform1uiv(GLint
    location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform1uiv(GLint location,
    #      GLsizei count, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glUniform1uivEiiPKj',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform4ui(GLint
    location, GLuint v0, GLuint v1, GLuint v2, GLuint v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform4ui(GLint location,
    #      GLuint v0, GLuint v1, GLuint v2, GLuint v3)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glUniform4uiEijjjj',
        location, v0, v1, v2, v3,
    )

  @overload(int, int, int, int)
  def glUniform3ui(self, location: int, v0: int, v1: int, v2: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform3ui(GLint
    location, GLuint v0, GLuint v1, GLuint v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform3ui(GLint location,
    #      GLuint v0, GLuint v1, GLuint v2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glUniform3uiEijjj',
        location, v0, v1, v2,
    )

  @overload(int, int, int)
  def glUniform2ui(self, location: int, v0: int, v1: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform2ui(GLint
    location, GLuint v0, GLuint v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.

    v1 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform2ui(GLint location,
    #      GLuint v0, GLuint v1)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glUniform2uiEijj',
        location, v0, v1,
    )

  @overload(int, int)
  def glUniform1ui(self, location: int, v0: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform1ui(GLint
    location, GLuint v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform1ui(GLint location,
    #      GLuint v0)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glUniform1uiEij',
        location, v0,
    )

  @overload(int, int)
  def glGetUniformuiv(self, program: int, location: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetUniformuiv(GLuint program, GLint
    location, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetUniformuiv(GLuint
    #      program, GLint location, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glGetUniformuivEjiP'
        'j',
        program, location, ctypes.addressof(params),
    )
    return params.value

  @overload(int, list)
  def glVertexAttribI4usv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribI4usv(GLuint index,
    const GLushort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribI4usv(GLuint
    #      index, const GLushort *v)
    v = (ctypes.c_ushort * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glVertexAttribI4usv'
        'EjPKt',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttribI4ubv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribI4ubv(GLuint index,
    const GLubyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribI4ubv(GLuint
    #      index, const GLubyte *v)
    v = (ctypes.c_ubyte * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glVertexAttribI4ubv'
        'EjPKh',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttribI4sv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribI4sv(GLuint index,
    const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribI4sv(GLuint
    #      index, const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glVertexAttribI4svE'
        'jPKs',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttribI4bv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribI4bv(GLuint index,
    const GLbyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribI4bv(GLuint
    #      index, const GLbyte *v)
    v = (ctypes.c_byte * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glVertexAttribI4bvE'
        'jPKa',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttribI4uiv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribI4uiv(GLuint index,
    const GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribI4uiv(GLuint
    #      index, const GLuint *v)
    v = (ctypes.c_uint * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glVertexAttribI4uiv'
        'EjPKj',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttribI3uiv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribI3uiv(GLuint index,
    const GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribI3uiv(GLuint
    #      index, const GLuint *v)
    v = (ctypes.c_uint * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glVertexAttribI3uiv'
        'EjPKj',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttribI2uiv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribI2uiv(GLuint index,
    const GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribI2uiv(GLuint
    #      index, const GLuint *v)
    v = (ctypes.c_uint * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glVertexAttribI2uiv'
        'EjPKj',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttribI1uiv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribI1uiv(GLuint index,
    const GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribI1uiv(GLuint
    #      index, const GLuint *v)
    v = (ctypes.c_uint * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glVertexAttribI1uiv'
        'EjPKj',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttribI4iv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribI4iv(GLuint index,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribI4iv(GLuint
    #      index, const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glVertexAttribI4ivE'
        'jPKi',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttribI3iv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribI3iv(GLuint index,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribI3iv(GLuint
    #      index, const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glVertexAttribI3ivE'
        'jPKi',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttribI2iv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribI2iv(GLuint index,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribI2iv(GLuint
    #      index, const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glVertexAttribI2ivE'
        'jPKi',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttribI1iv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribI1iv(GLuint index,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribI1iv(GLuint
    #      index, const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glVertexAttribI1ivE'
        'jPKi',
        index, ctypes.addressof(v),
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribI4ui(GLuint index,
    GLuint x, GLuint y, GLuint z, GLuint w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribI4ui(GLuint
    #      index, GLuint x, GLuint y, GLuint z, GLuint w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glVertexAttribI4uiE'
        'jjjjj',
        index, x, y, z, w,
    )

  @overload(int, int, int, int)
  def glVertexAttribI3ui(self, index: int, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribI3ui(GLuint index,
    GLuint x, GLuint y, GLuint z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribI3ui(GLuint
    #      index, GLuint x, GLuint y, GLuint z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glVertexAttribI3uiE'
        'jjjj',
        index, x, y, z,
    )

  @overload(int, int, int)
  def glVertexAttribI2ui(self, index: int, x: int, y: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribI2ui(GLuint index,
    GLuint x, GLuint y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribI2ui(GLuint
    #      index, GLuint x, GLuint y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glVertexAttribI2uiE'
        'jjj',
        index, x, y,
    )

  @overload(int, int)
  def glVertexAttribI1ui(self, index: int, x: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribI1ui(GLuint index,
    GLuint x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribI1ui(GLuint
    #      index, GLuint x)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glVertexAttribI1uiE'
        'jj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribI4i(GLuint index, GLint
    x, GLint y, GLint z, GLint w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribI4i(GLuint
    #      index, GLint x, GLint y, GLint z, GLint w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glVertexAttribI4iEj'
        'iiii',
        index, x, y, z, w,
    )

  @overload(int, int, int, int)
  def glVertexAttribI3i(self, index: int, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribI3i(GLuint index, GLint
    x, GLint y, GLint z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribI3i(GLuint
    #      index, GLint x, GLint y, GLint z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glVertexAttribI3iEj'
        'iii',
        index, x, y, z,
    )

  @overload(int, int, int)
  def glVertexAttribI2i(self, index: int, x: int, y: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribI2i(GLuint index, GLint
    x, GLint y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribI2i(GLuint
    #      index, GLint x, GLint y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glVertexAttribI2iEj'
        'ii',
        index, x, y,
    )

  @overload(int, int)
  def glVertexAttribI1i(self, index: int, x: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribI1i(GLuint index, GLint
    x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribI1i(GLuint
    #      index, GLint x)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glVertexAttribI1iEj'
        'i',
        index, x,
    )

  @overload(int, int)
  def glGetVertexAttribIuiv(self, index: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetVertexAttribIuiv(GLuint index,
    GLenum pname, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetVertexAttribIuiv(GLuint
    #      index, GLenum pname, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility21glGetVertexAttribIu'
        'ivEjjPj',
        index, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetVertexAttribIiv(self, index: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetVertexAttribIiv(GLuint index,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetVertexAttribIiv(GLuint
    #      index, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glGetVertexAttribIi'
        'vEjjPi',
        index, pname, ctypes.addressof(params),
    )
    return params.value

  def glEndConditionalRender(self) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glEndConditionalRender()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glEndConditionalRender()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility22glEndConditionalRen'
        'derEv',
    )

  @overload(int, int)
  def glBeginConditionalRender(self, id: int, mode: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBeginConditionalRender(GLuint id,
    GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    id : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glBeginConditionalRender(
    #      GLuint id, GLenum mode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility24glBeginConditionalR'
        'enderEjj',
        id, mode,
    )

  @overload(int, int)
  def glClampColor(self, target: int, clamp: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glClampColor(GLenum
    target, GLenum clamp)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    clamp : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glClampColor(GLenum target,
    #      GLenum clamp)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glClampColorEjj',
        target, clamp,
    )

  @overload(int, int, int)
  def glBindBufferBase(self, target: int, index: int, buffer: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBindBufferBase(GLenum target,
    GLuint index, GLuint buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.

    buffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glBindBufferBase(GLenum
    #      target, GLuint index, GLuint buffer)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glBindBufferBaseEjj'
        'j',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBindBufferRange(GLenum target,
    GLuint index, GLuint buffer, GLintptr offset, GLsizeiptr size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glBindBufferRange(GLenum
    #      target, GLuint index, GLuint buffer, GLintptr offset, GLsizeiptr
    #      size)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glBindBufferRangeEj'
        'jjll',
        target, index, buffer, offset, size,
    )

  def glEndTransformFeedback(self) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glEndTransformFeedback()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glEndTransformFeedback()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility22glEndTransformFeedb'
        'ackEv',
    )

  @overload(int)
  def glBeginTransformFeedback(self, primitiveMode: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBeginTransformFeedback(GLenum
    primitiveMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    primitiveMode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glBeginTransformFeedback(
    #      GLenum primitiveMode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility24glBeginTransformFee'
        'dbackEj',
        primitiveMode,
    )

  @overload(int, int)
  def glIsEnabledi(self, target: int, index: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_5_Compatibility::glIsEnabledi(GLenum target, GLuint
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Compatibility::glIsEnabledi(GLenum
    #      target, GLuint index)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glIsEnablediEjj',
        target, index,
    )

  @overload(int, int)
  def glDisablei(self, target: int, index: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glDisablei(GLenum
    target, GLuint index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glDisablei

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDisablei(GLenum target,
    #      GLuint index)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glDisableiEjj',
        target, index,
    )

  @overload(int, int)
  def glEnablei(self, target: int, index: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glEnablei(GLenum
    target, GLuint index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glEnablei

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glEnablei(GLenum target,
    #      GLuint index)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glEnableiEjj',
        target, index,
    )

  @overload(int, int)
  def glGetIntegeri_v(self, target: int, index: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetIntegeri_v(GLenum target, GLuint
    index, GLint *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetIntegeri_v(GLenum
    #      target, GLuint index, GLint *data)
    data = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glGetIntegeri_vEjjP'
        'i',
        target, index, ctypes.addressof(data),
    )
    return data.value

  @overload(int, int)
  def glGetBooleani_v(self, target: int, index: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetBooleani_v(GLenum target, GLuint
    index, GLboolean *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetBooleani_v(GLenum
    #      target, GLuint index, GLboolean *data)
    data = ctypes.c_ubyte()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glGetBooleani_vEjjP'
        'h',
        target, index, ctypes.addressof(data),
    )
    return data.value

  @overload(int, int, int, int, int)
  def glColorMaski(self, index: int, r: int, g: int, b: int, a: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColorMaski(GLuint
    index, GLboolean r, GLboolean g, GLboolean b, GLboolean a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glColorMaski(GLuint index,
    #      GLboolean r, GLboolean g, GLboolean b, GLboolean a)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glColorMaskiEjhhhh',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glUniformBlockBinding(GLuint program,
    GLuint uniformBlockIndex, GLuint uniformBlockBinding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    uniformBlockIndex : int
      Passed on as it is.

    uniformBlockBinding : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glUniformBlockBinding(GLuint
    #      program, GLuint uniformBlockIndex, GLuint uniformBlockBinding)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility21glUniformBlockBindi'
        'ngEjjj',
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
    QOpenGLFunctions_4_5_Compatibility::glGetActiveUniformBlockiv(GLuint
    program, GLuint uniformBlockIndex, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetActiveUniformBlockiv(
    #      GLuint program, GLuint uniformBlockIndex, GLenum pname, GLint
    #      *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glGetActiveUniformB'
        'lockivEjjjPi',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetActiveUniformsiv(GLuint program,
    GLsizei uniformCount, const GLuint *uniformIndices, GLenum pname, GLint
    *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetActiveUniformsiv(GLuint
    #      program, GLsizei uniformCount, const GLuint *uniformIndices,
    #      GLenum pname, GLint *params)
    uniformIndices = (ctypes.c_uint * len(uniformIndices))(*uniformIndices)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility21glGetActiveUniforms'
        'ivEjiPKjjPi',
        program, uniformCount, ctypes.addressof(uniformIndices), pname,
        ctypes.addressof(params),
    )
    return params.value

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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCopyBufferSubData(GLenum
    readTarget, GLenum writeTarget, GLintptr readOffset, GLintptr
    writeOffset, GLsizeiptr size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glCopyBufferSubData(GLenum
    #      readTarget, GLenum writeTarget, GLintptr readOffset, GLintptr
    #      writeOffset, GLsizeiptr size)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glCopyBufferSubData'
        'Ejjlll',
        readTarget, writeTarget, readOffset, writeOffset, size,
    )

  @overload(int)
  def glPrimitiveRestartIndex(self, index: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glPrimitiveRestartIndex(GLuint
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glPrimitiveRestartIndex(GLuint
    #      index)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glPrimitiveRestartI'
        'ndexEj',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexBuffer(GLenum
    target, GLenum internalformat, GLuint buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    buffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexBuffer(GLenum target,
    #      GLenum internalformat, GLuint buffer)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glTexBufferEjjj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDrawArraysInstanced(GLenum mode,
    GLint first, GLsizei count, GLsizei instancecount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glDrawArraysInstanced(GLenum
    #      mode, GLint first, GLsizei count, GLsizei instancecount)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility21glDrawArraysInstanc'
        'edEjiii',
        mode, first, count, instancecount,
    )

  @overload(int, int)
  def glSampleMaski(self, maskNumber: int, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glSampleMaski(GLuint
    maskNumber, GLbitfield mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    maskNumber : int
      Passed on as it is.

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glSampleMaski(GLuint
    #      maskNumber, GLbitfield mask)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glSampleMaskiEjj',
        maskNumber, mask,
    )

  @overload(int, int)
  def glGetMultisamplefv(self, pname: int, index: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetMultisamplefv(GLenum pname,
    GLuint index, GLfloat *val)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetMultisamplefv(GLenum
    #      pname, GLuint index, GLfloat *val)
    val = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glGetMultisamplefvE'
        'jjPf',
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
    QOpenGLFunctions_4_5_Compatibility::glTexImage3DMultisample(GLenum
    target, GLsizei samples, GLenum internalformat, GLsizei width, GLsizei
    height, GLsizei depth, GLboolean fixedsamplelocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glTexImage3DMultisample(GLenum
    #      target, GLsizei samples, GLenum internalformat, GLsizei width,
    #      GLsizei height, GLsizei depth, GLboolean fixedsamplelocations)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glTexImage3DMultisa'
        'mpleEjijiiih',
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
    QOpenGLFunctions_4_5_Compatibility::glTexImage2DMultisample(GLenum
    target, GLsizei samples, GLenum internalformat, GLsizei width, GLsizei
    height, GLboolean fixedsamplelocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glTexImage2DMultisample(GLenum
    #      target, GLsizei samples, GLenum internalformat, GLsizei width,
    #      GLsizei height, GLboolean fixedsamplelocations)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glTexImage2DMultisa'
        'mpleEjijiih',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glFramebufferTexture(GLenum target,
    GLenum attachment, GLuint texture, GLint level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glFramebufferTexture(GLenum
    #      target, GLenum attachment, GLuint texture, GLint level)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glFramebufferTextur'
        'eEjjji',
        target, attachment, texture, level,
    )

  @overload(int, int)
  def glGetBufferParameteri64v(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetBufferParameteri64v(GLenum
    target, GLenum pname, GLint64 *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetBufferParameteri64v(
    #      GLenum target, GLenum pname, GLint64 *params)
    params = ctypes.c_longlong()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility24glGetBufferParamete'
        'ri64vEjjPl',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetInteger64i_v(self, target: int, index: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetInteger64i_v(GLenum target,
    GLuint index, GLint64 *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetInteger64i_v(GLenum
    #      target, GLuint index, GLint64 *data)
    data = ctypes.c_longlong()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glGetInteger64i_vEj'
        'jPl',
        target, index, ctypes.addressof(data),
    )
    return data.value

  @overload(int)
  def glGetInteger64v(self, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetInteger64v(GLenum pname, GLint64
    *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'data', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetInteger64v(GLenum pname,
    #      GLint64 *data)
    data = ctypes.c_longlong()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glGetInteger64vEjPl',
        pname, ctypes.addressof(data),
    )
    return data.value

  @overload(int)
  def glProvokingVertex(self, mode: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProvokingVertex(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glProvokingVertex(GLenum
    #      mode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glProvokingVertexEj',
        mode,
    )

  @overload(int, int, int, list)
  def glVertexAttribP4uiv(
      self,
      index: int,
      type: int,
      normalized: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribP4uiv(GLuint index,
    GLenum type, GLboolean normalized, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribP4uiv(GLuint
    #      index, GLenum type, GLboolean normalized, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glVertexAttribP4uiv'
        'EjjhPKj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribP4ui(GLuint index,
    GLenum type, GLboolean normalized, GLuint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribP4ui(GLuint
    #      index, GLenum type, GLboolean normalized, GLuint value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glVertexAttribP4uiE'
        'jjhj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribP3uiv(GLuint index,
    GLenum type, GLboolean normalized, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribP3uiv(GLuint
    #      index, GLenum type, GLboolean normalized, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glVertexAttribP3uiv'
        'EjjhPKj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribP3ui(GLuint index,
    GLenum type, GLboolean normalized, GLuint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribP3ui(GLuint
    #      index, GLenum type, GLboolean normalized, GLuint value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glVertexAttribP3uiE'
        'jjhj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribP2uiv(GLuint index,
    GLenum type, GLboolean normalized, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribP2uiv(GLuint
    #      index, GLenum type, GLboolean normalized, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glVertexAttribP2uiv'
        'EjjhPKj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribP2ui(GLuint index,
    GLenum type, GLboolean normalized, GLuint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribP2ui(GLuint
    #      index, GLenum type, GLboolean normalized, GLuint value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glVertexAttribP2uiE'
        'jjhj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribP1uiv(GLuint index,
    GLenum type, GLboolean normalized, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribP1uiv(GLuint
    #      index, GLenum type, GLboolean normalized, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glVertexAttribP1uiv'
        'EjjhPKj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribP1ui(GLuint index,
    GLenum type, GLboolean normalized, GLuint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribP1ui(GLuint
    #      index, GLenum type, GLboolean normalized, GLuint value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glVertexAttribP1uiE'
        'jjhj',
        index, type, normalized, value,
    )

  @overload(int, int)
  def glVertexAttribDivisor(self, index: int, divisor: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribDivisor(GLuint index,
    GLuint divisor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    divisor : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribDivisor(GLuint
    #      index, GLuint divisor)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility21glVertexAttribDivis'
        'orEjj',
        index, divisor,
    )

  @overload(int, int)
  def glGetQueryObjectui64v(self, id: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetQueryObjectui64v(GLuint id,
    GLenum pname, GLuint64 *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetQueryObjectui64v(GLuint
    #      id, GLenum pname, GLuint64 *params)
    params = ctypes.c_ulonglong()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility21glGetQueryObjectui6'
        '4vEjjPm',
        id, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetQueryObjecti64v(self, id: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetQueryObjecti64v(GLuint id,
    GLenum pname, GLint64 *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetQueryObjecti64v(GLuint
    #      id, GLenum pname, GLint64 *params)
    params = ctypes.c_longlong()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glGetQueryObjecti64'
        'vEjjPl',
        id, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glQueryCounter(self, id: int, target: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glQueryCounter(GLuint id, GLenum
    target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    id : int
      Passed on as it is.

    target : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glQueryCounter(GLuint id,
    #      GLenum target)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glQueryCounterEjj',
        id, target,
    )

  @overload(int, int)
  def glGetSamplerParameterIuiv(self, sampler: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetSamplerParameterIuiv(GLuint
    sampler, GLenum pname, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetSamplerParameterIuiv(
    #      GLuint sampler, GLenum pname, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glGetSamplerParamet'
        'erIuivEjjPj',
        sampler, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetSamplerParameterfv(self, sampler: int, pname: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetSamplerParameterfv(GLuint
    sampler, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glGetSamplerParameterfv(GLuint
    #      sampler, GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glGetSamplerParamet'
        'erfvEjjPf',
        sampler, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetSamplerParameterIiv(self, sampler: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetSamplerParameterIiv(GLuint
    sampler, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetSamplerParameterIiv(
    #      GLuint sampler, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility24glGetSamplerParamet'
        'erIivEjjPi',
        sampler, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetSamplerParameteriv(self, sampler: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetSamplerParameteriv(GLuint
    sampler, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glGetSamplerParameteriv(GLuint
    #      sampler, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glGetSamplerParamet'
        'erivEjjPi',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSamplerParameterIuiv(GLuint
    sampler, GLenum pname, const GLuint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glSamplerParameterIuiv(GLuint
    #      sampler, GLenum pname, const GLuint *param)
    param = (ctypes.c_uint * len(param))(*param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility22glSamplerParameterI'
        'uivEjjPKj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSamplerParameterIiv(GLuint sampler,
    GLenum pname, const GLint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glSamplerParameterIiv(GLuint
    #      sampler, GLenum pname, const GLint *param)
    param = (ctypes.c_int * len(param))(*param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility21glSamplerParameterI'
        'ivEjjPKi',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSamplerParameterfv(GLuint sampler,
    GLenum pname, const GLfloat *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glSamplerParameterfv(GLuint
    #      sampler, GLenum pname, const GLfloat *param)
    param = (ctypes.c_float * len(param))(*param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glSamplerParameterf'
        'vEjjPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSamplerParameterf(GLuint sampler,
    GLenum pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    sampler : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glSamplerParameterf(GLuint
    #      sampler, GLenum pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glSamplerParameterf'
        'Ejjf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSamplerParameteriv(GLuint sampler,
    GLenum pname, const GLint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glSamplerParameteriv(GLuint
    #      sampler, GLenum pname, const GLint *param)
    param = (ctypes.c_int * len(param))(*param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glSamplerParameteri'
        'vEjjPKi',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSamplerParameteri(GLuint sampler,
    GLenum pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    sampler : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glSamplerParameteri(GLuint
    #      sampler, GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glSamplerParameteri'
        'Ejji',
        sampler, pname, param,
    )

  @overload(int, int)
  def glBindSampler(self, unit: int, sampler: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glBindSampler(GLuint
    unit, GLuint sampler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    unit : int
      Passed on as it is.

    sampler : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glBindSampler(GLuint unit,
    #      GLuint sampler)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glBindSamplerEjj',
        unit, sampler,
    )

  @overload(int)
  def glIsSampler(self, sampler: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_5_Compatibility::glIsSampler(GLuint sampler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    sampler : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Compatibility::glIsSampler(GLuint
    #      sampler)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glIsSamplerEj',
        sampler,
    )

  @overload(int, list)
  def glDeleteSamplers(self, count: int, samplers: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDeleteSamplers(GLsizei count, const
    GLuint *samplers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    count : int
      Passed on as it is.

    samplers : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDeleteSamplers(GLsizei
    #      count, const GLuint *samplers)
    samplers = (ctypes.c_uint * len(samplers))(*samplers)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glDeleteSamplersEiP'
        'Kj',
        count, ctypes.addressof(samplers),
    )

  @overload(int)
  def glGenSamplers(self, count: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGenSamplers(GLsizei count, GLuint
    *samplers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    count : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'samplers', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGenSamplers(GLsizei count,
    #      GLuint *samplers)
    samplers = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glGenSamplersEiPj',
        count, ctypes.addressof(samplers),
    )
    return samplers.value

  @overload(int, int, int)
  def glGetQueryIndexediv(self, target: int, index: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetQueryIndexediv(GLenum target,
    GLuint index, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetQueryIndexediv(GLenum
    #      target, GLuint index, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glGetQueryIndexediv'
        'EjjjPi',
        target, index, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glEndQueryIndexed(self, target: int, index: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glEndQueryIndexed(GLenum target,
    GLuint index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glEndQueryIndexed(GLenum
    #      target, GLuint index)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glEndQueryIndexedEj'
        'j',
        target, index,
    )

  @overload(int, int, int)
  def glBeginQueryIndexed(self, target: int, index: int, id: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBeginQueryIndexed(GLenum target,
    GLuint index, GLuint id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.

    id : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glBeginQueryIndexed(GLenum
    #      target, GLuint index, GLuint id)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glBeginQueryIndexed'
        'Ejjj',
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
    QOpenGLFunctions_4_5_Compatibility::glDrawTransformFeedbackStream(GLenum
    mode, GLuint id, GLuint stream)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    id : int
      Passed on as it is.

    stream : int
      Passed on as it is.
    """
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glDrawTransformFeedbackStream(
    #      GLenum mode, GLuint id, GLuint stream)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility29glDrawTransformFeed'
        'backStreamEjjj',
        mode, id, stream,
    )

  @overload(int, int)
  def glDrawTransformFeedback(self, mode: int, id: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDrawTransformFeedback(GLenum mode,
    GLuint id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    id : int
      Passed on as it is.
    """
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glDrawTransformFeedback(GLenum
    #      mode, GLuint id)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glDrawTransformFeed'
        'backEjj',
        mode, id,
    )

  def glResumeTransformFeedback(self) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glResumeTransformFeedback()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glResumeTransformFeedback()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glResumeTransformFe'
        'edbackEv',
    )

  def glPauseTransformFeedback(self) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glPauseTransformFeedback()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPauseTransformFeedback()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility24glPauseTransformFee'
        'dbackEv',
    )

  @overload(int)
  def glIsTransformFeedback(self, id: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_5_Compatibility::glIsTransformFeedback(GLuint id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  GLboolean
    #      QOpenGLFunctions_4_5_Compatibility::glIsTransformFeedback(GLuint
    #      id)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility21glIsTransformFeedba'
        'ckEj',
        id,
    )

  @overload(int)
  def glGenTransformFeedbacks(self, n: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGenTransformFeedbacks(GLsizei n,
    GLuint *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'ids', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGenTransformFeedbacks(
    #      GLsizei n, GLuint *ids)
    ids = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glGenTransformFeedb'
        'acksEiPj',
        n, ctypes.addressof(ids),
    )
    return ids.value

  @overload(int, list)
  def glDeleteTransformFeedbacks(self, n: int, ids: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDeleteTransformFeedbacks(GLsizei n,
    const GLuint *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    ids : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDeleteTransformFeedbacks(
    #      GLsizei n, const GLuint *ids)
    ids = (ctypes.c_uint * len(ids))(*ids)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility26glDeleteTransformFe'
        'edbacksEiPKj',
        n, ctypes.addressof(ids),
    )

  @overload(int, int)
  def glBindTransformFeedback(self, target: int, id: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBindTransformFeedback(GLenum
    target, GLuint id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    id : int
      Passed on as it is.
    """
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glBindTransformFeedback(GLenum
    #      target, GLuint id)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glBindTransformFeed'
        'backEjj',
        target, id,
    )

  @overload(int, list)
  def glPatchParameterfv(self, pname: int, values: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glPatchParameterfv(GLenum pname,
    const GLfloat *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    values : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPatchParameterfv(GLenum
    #      pname, const GLfloat *values)
    values = (ctypes.c_float * len(values))(*values)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glPatchParameterfvE'
        'jPKf',
        pname, ctypes.addressof(values),
    )

  @overload(int, int)
  def glPatchParameteri(self, pname: int, value: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glPatchParameteri(GLenum pname, GLint
    value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    value : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPatchParameteri(GLenum
    #      pname, GLint value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glPatchParameteriEj'
        'i',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetProgramStageiv(GLuint program,
    GLenum shadertype, GLenum pname, GLint *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetProgramStageiv(GLuint
    #      program, GLenum shadertype, GLenum pname, GLint *values)
    values = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glGetProgramStageiv'
        'EjjjPi',
        program, shadertype, pname, ctypes.addressof(values),
    )
    return values.value

  @overload(int, int)
  def glGetUniformSubroutineuiv(self, shadertype: int, location: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetUniformSubroutineuiv(GLenum
    shadertype, GLint location, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetUniformSubroutineuiv(
    #      GLenum shadertype, GLint location, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glGetUniformSubrout'
        'ineuivEjiPj',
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
    QOpenGLFunctions_4_5_Compatibility::glUniformSubroutinesuiv(GLenum
    shadertype, GLsizei count, const GLuint *indices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glUniformSubroutinesuiv(GLenum
    #      shadertype, GLsizei count, const GLuint *indices)
    indices = (ctypes.c_uint * len(indices))(*indices)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glUniformSubroutine'
        'suivEjiPKj',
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
    QOpenGLFunctions_4_5_Compatibility::glGetActiveSubroutineUniformiv(GLuint
    program, GLenum shadertype, GLuint index, GLenum pname, GLint *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::
    #      glGetActiveSubroutineUniformiv(GLuint program, GLenum shadertype,
    #      GLuint index, GLenum pname, GLint *values)
    values = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility30glGetActiveSubrouti'
        'neUniformivEjjjjPi',
        program, shadertype, index, pname, ctypes.addressof(values),
    )
    return values.value

  @overload(int, int)
  def glGetUniformdv(self, program: int, location: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetUniformdv(GLuint program, GLint
    location, GLdouble *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetUniformdv(GLuint
    #      program, GLint location, GLdouble *params)
    params = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glGetUniformdvEjiPd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glUniformMatrix4x3dv(GLint location,
    GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniformMatrix4x3dv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLdouble
    #      *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glUniformMatrix4x3d'
        'vEiihPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glUniformMatrix4x2dv(GLint location,
    GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniformMatrix4x2dv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLdouble
    #      *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glUniformMatrix4x2d'
        'vEiihPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glUniformMatrix3x4dv(GLint location,
    GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniformMatrix3x4dv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLdouble
    #      *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glUniformMatrix3x4d'
        'vEiihPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glUniformMatrix3x2dv(GLint location,
    GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniformMatrix3x2dv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLdouble
    #      *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glUniformMatrix3x2d'
        'vEiihPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glUniformMatrix2x4dv(GLint location,
    GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniformMatrix2x4dv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLdouble
    #      *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glUniformMatrix2x4d'
        'vEiihPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glUniformMatrix2x3dv(GLint location,
    GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniformMatrix2x3dv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLdouble
    #      *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glUniformMatrix2x3d'
        'vEiihPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glUniformMatrix4dv(GLint location,
    GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniformMatrix4dv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLdouble
    #      *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glUniformMatrix4dvE'
        'iihPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glUniformMatrix3dv(GLint location,
    GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniformMatrix3dv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLdouble
    #      *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glUniformMatrix3dvE'
        'iihPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glUniformMatrix2dv(GLint location,
    GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniformMatrix2dv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLdouble
    #      *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glUniformMatrix2dvE'
        'iihPKd',
        location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform4dv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform4dv(GLint
    location, GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform4dv(GLint location,
    #      GLsizei count, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glUniform4dvEiiPKd',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform3dv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform3dv(GLint
    location, GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform3dv(GLint location,
    #      GLsizei count, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glUniform3dvEiiPKd',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform2dv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform2dv(GLint
    location, GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform2dv(GLint location,
    #      GLsizei count, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glUniform2dvEiiPKd',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform1dv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform1dv(GLint
    location, GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform1dv(GLint location,
    #      GLsizei count, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glUniform1dvEiiPKd',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform4d(GLint
    location, GLdouble x, GLdouble y, GLdouble z, GLdouble w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform4d(GLint location,
    #      GLdouble x, GLdouble y, GLdouble z, GLdouble w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glUniform4dEidddd',
        location, x, y, z, w,
    )

  @overload(int, float, float, float)
  def glUniform3d(self, location: int, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform3d(GLint
    location, GLdouble x, GLdouble y, GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform3d(GLint location,
    #      GLdouble x, GLdouble y, GLdouble z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glUniform3dEiddd',
        location, x, y, z,
    )

  @overload(int, float, float)
  def glUniform2d(self, location: int, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform2d(GLint
    location, GLdouble x, GLdouble y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform2d(GLint location,
    #      GLdouble x, GLdouble y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glUniform2dEidd',
        location, x, y,
    )

  @overload(int, float)
  def glUniform1d(self, location: int, x: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glUniform1d(GLint
    location, GLdouble x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    x : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glUniform1d(GLint location,
    #      GLdouble x)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glUniform1dEid',
        location, x,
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBlendFuncSeparatei(GLuint buf,
    GLenum srcRGB, GLenum dstRGB, GLenum srcAlpha, GLenum dstAlpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glBlendFuncSeparatei(GLuint
    #      buf, GLenum srcRGB, GLenum dstRGB, GLenum srcAlpha, GLenum
    #      dstAlpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glBlendFuncSeparate'
        'iEjjjjj',
        buf, srcRGB, dstRGB, srcAlpha, dstAlpha,
    )

  @overload(int, int, int)
  def glBlendFunci(self, buf: int, src: int, dst: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glBlendFunci(GLuint
    buf, GLenum src, GLenum dst)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    buf : int
      Passed on as it is.

    src : int
      Passed on as it is.

    dst : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glBlendFunci(GLuint buf,
    #      GLenum src, GLenum dst)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glBlendFunciEjjj',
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
    QOpenGLFunctions_4_5_Compatibility::glBlendEquationSeparatei(GLuint buf,
    GLenum modeRGB, GLenum modeAlpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    buf : int
      Passed on as it is.

    modeRGB : int
      Passed on as it is.

    modeAlpha : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glBlendEquationSeparatei(
    #      GLuint buf, GLenum modeRGB, GLenum modeAlpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility24glBlendEquationSepa'
        'rateiEjjj',
        buf, modeRGB, modeAlpha,
    )

  @overload(int, int)
  def glBlendEquationi(self, buf: int, mode: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBlendEquationi(GLuint buf, GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    buf : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glBlendEquationi(GLuint buf,
    #      GLenum mode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glBlendEquationiEjj',
        buf, mode,
    )

  @overload(float)
  def glMinSampleShading(self, value: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMinSampleShading(GLfloat value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMinSampleShading(GLfloat
    #      value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glMinSampleShadingE'
        'f',
        value,
    )

  @overload(int, int)
  def glGetDoublei_v(self, target: int, index: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetDoublei_v(GLenum target, GLuint
    index, GLdouble *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetDoublei_v(GLenum target,
    #      GLuint index, GLdouble *data)
    data = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glGetDoublei_vEjjPd',
        target, index, ctypes.addressof(data),
    )
    return data.value

  @overload(int, int)
  def glGetFloati_v(self, target: int, index: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetFloati_v(GLenum
    target, GLuint index, GLfloat *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetFloati_v(GLenum target,
    #      GLuint index, GLfloat *data)
    data = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glGetFloati_vEjjPf',
        target, index, ctypes.addressof(data),
    )
    return data.value

  @overload(int, float, float)
  def glDepthRangeIndexed(self, index: int, n: float, f: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDepthRangeIndexed(GLuint index,
    GLdouble n, GLdouble f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    n : float
      Passed on as it is.

    f : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDepthRangeIndexed(GLuint
    #      index, GLdouble n, GLdouble f)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glDepthRangeIndexed'
        'Ejdd',
        index, n, f,
    )

  @overload(int, int, list)
  def glDepthRangeArrayv(self, first: int, count: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDepthRangeArrayv(GLuint first,
    GLsizei count, const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glDepthRangeArrayv(GLuint
    #      first, GLsizei count, const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glDepthRangeArrayvE'
        'jiPKd',
        first, count, ctypes.addressof(v),
    )

  @overload(int, list)
  def glScissorIndexedv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glScissorIndexedv(GLuint index, const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glScissorIndexedv(GLuint
    #      index, const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glScissorIndexedvEj'
        'PKi',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glScissorIndexed(GLuint index, GLint
    left, GLint bottom, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glScissorIndexed(GLuint
    #      index, GLint left, GLint bottom, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glScissorIndexedEji'
        'iii',
        index, left, bottom, width, height,
    )

  @overload(int, int, list)
  def glScissorArrayv(self, first: int, count: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glScissorArrayv(GLuint first, GLsizei
    count, const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glScissorArrayv(GLuint first,
    #      GLsizei count, const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glScissorArrayvEjiP'
        'Ki',
        first, count, ctypes.addressof(v),
    )

  @overload(int, list)
  def glViewportIndexedfv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glViewportIndexedfv(GLuint index,
    const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glViewportIndexedfv(GLuint
    #      index, const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glViewportIndexedfv'
        'EjPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glViewportIndexedf(GLuint index,
    GLfloat x, GLfloat y, GLfloat w, GLfloat h)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glViewportIndexedf(GLuint
    #      index, GLfloat x, GLfloat y, GLfloat w, GLfloat h)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glViewportIndexedfE'
        'jffff',
        index, x, y, w, h,
    )

  @overload(int, int, list)
  def glViewportArrayv(self, first: int, count: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glViewportArrayv(GLuint first,
    GLsizei count, const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glViewportArrayv(GLuint
    #      first, GLsizei count, const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glViewportArrayvEji'
        'PKf',
        first, count, ctypes.addressof(v),
    )

  @overload(int, int)
  def glGetVertexAttribLdv(self, index: int, pname: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetVertexAttribLdv(GLuint index,
    GLenum pname, GLdouble *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetVertexAttribLdv(GLuint
    #      index, GLenum pname, GLdouble *params)
    params = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glGetVertexAttribLd'
        'vEjjPd',
        index, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, list)
  def glVertexAttribL4dv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribL4dv(GLuint index,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribL4dv(GLuint
    #      index, const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glVertexAttribL4dvE'
        'jPKd',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttribL3dv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribL3dv(GLuint index,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribL3dv(GLuint
    #      index, const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glVertexAttribL3dvE'
        'jPKd',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttribL2dv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribL2dv(GLuint index,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribL2dv(GLuint
    #      index, const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glVertexAttribL2dvE'
        'jPKd',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttribL1dv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribL1dv(GLuint index,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribL1dv(GLuint
    #      index, const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glVertexAttribL1dvE'
        'jPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribL4d(GLuint index,
    GLdouble x, GLdouble y, GLdouble z, GLdouble w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribL4d(GLuint
    #      index, GLdouble x, GLdouble y, GLdouble z, GLdouble w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glVertexAttribL4dEj'
        'dddd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribL3d(GLuint index,
    GLdouble x, GLdouble y, GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribL3d(GLuint
    #      index, GLdouble x, GLdouble y, GLdouble z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glVertexAttribL3dEj'
        'ddd',
        index, x, y, z,
    )

  @overload(int, float, float)
  def glVertexAttribL2d(self, index: int, x: float, y: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribL2d(GLuint index,
    GLdouble x, GLdouble y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribL2d(GLuint
    #      index, GLdouble x, GLdouble y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glVertexAttribL2dEj'
        'dd',
        index, x, y,
    )

  @overload(int, float)
  def glVertexAttribL1d(self, index: int, x: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribL1d(GLuint index,
    GLdouble x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribL1d(GLuint
    #      index, GLdouble x)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glVertexAttribL1dEj'
        'd',
        index, x,
    )

  @overload(int)
  def glValidateProgramPipeline(self, pipeline: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glValidateProgramPipeline(GLuint
    pipeline)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    pipeline : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glValidateProgramPipeline(
    #      GLuint pipeline)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glValidateProgramPi'
        'pelineEj',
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
    QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix4x3dv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix4x3dv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility27glProgramUniformMat'
        'rix4x3dvEjiihPKd',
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
    QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix3x4dv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix3x4dv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility27glProgramUniformMat'
        'rix3x4dvEjiihPKd',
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
    QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix4x2dv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix4x2dv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility27glProgramUniformMat'
        'rix4x2dvEjiihPKd',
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
    QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix2x4dv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix2x4dv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility27glProgramUniformMat'
        'rix2x4dvEjiihPKd',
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
    QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix3x2dv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix3x2dv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility27glProgramUniformMat'
        'rix3x2dvEjiihPKd',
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
    QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix2x3dv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix2x3dv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility27glProgramUniformMat'
        'rix2x3dvEjiihPKd',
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
    QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix4x3fv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix4x3fv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility27glProgramUniformMat'
        'rix4x3fvEjiihPKf',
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
    QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix3x4fv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix3x4fv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility27glProgramUniformMat'
        'rix3x4fvEjiihPKf',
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
    QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix4x2fv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix4x2fv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility27glProgramUniformMat'
        'rix4x2fvEjiihPKf',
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
    QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix2x4fv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix2x4fv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility27glProgramUniformMat'
        'rix2x4fvEjiihPKf',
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
    QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix3x2fv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix3x2fv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility27glProgramUniformMat'
        'rix3x2fvEjiihPKf',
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
    QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix2x3fv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix2x3fv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility27glProgramUniformMat'
        'rix2x3fvEjiihPKf',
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
    QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix4dv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix4dv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glProgramUniformMat'
        'rix4dvEjiihPKd',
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
    QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix3dv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix3dv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glProgramUniformMat'
        'rix3dvEjiihPKd',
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
    QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix2dv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix2dv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glProgramUniformMat'
        'rix2dvEjiihPKd',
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
    QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix4fv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix4fv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glProgramUniformMat'
        'rix4fvEjiihPKf',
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
    QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix3fv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix3fv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glProgramUniformMat'
        'rix3fvEjiihPKf',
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
    QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix2fv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniformMatrix2fv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glProgramUniformMat'
        'rix2fvEjiihPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform4uiv(GLuint program,
    GLint location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform4uiv(GLuint
    #      program, GLint location, GLsizei count, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glProgramUniform4ui'
        'vEjiiPKj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform4ui(GLuint program,
    GLint location, GLuint v0, GLuint v1, GLuint v2, GLuint v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform4ui(GLuint
    #      program, GLint location, GLuint v0, GLuint v1, GLuint v2, GLuint
    #      v3)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glProgramUniform4ui'
        'Ejijjjj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform4dv(GLuint program,
    GLint location, GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform4dv(GLuint
    #      program, GLint location, GLsizei count, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glProgramUniform4dv'
        'EjiiPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform4d(GLuint program,
    GLint location, GLdouble v0, GLdouble v1, GLdouble v2, GLdouble v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform4d(GLuint
    #      program, GLint location, GLdouble v0, GLdouble v1, GLdouble v2,
    #      GLdouble v3)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glProgramUniform4dE'
        'jidddd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform4fv(GLuint program,
    GLint location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform4fv(GLuint
    #      program, GLint location, GLsizei count, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glProgramUniform4fv'
        'EjiiPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform4f(GLuint program,
    GLint location, GLfloat v0, GLfloat v1, GLfloat v2, GLfloat v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform4f(GLuint
    #      program, GLint location, GLfloat v0, GLfloat v1, GLfloat v2,
    #      GLfloat v3)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glProgramUniform4fE'
        'jiffff',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform4iv(GLuint program,
    GLint location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform4iv(GLuint
    #      program, GLint location, GLsizei count, const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glProgramUniform4iv'
        'EjiiPKi',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform4i(GLuint program,
    GLint location, GLint v0, GLint v1, GLint v2, GLint v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform4i(GLuint
    #      program, GLint location, GLint v0, GLint v1, GLint v2, GLint v3)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glProgramUniform4iE'
        'jiiiii',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform3uiv(GLuint program,
    GLint location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform3uiv(GLuint
    #      program, GLint location, GLsizei count, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glProgramUniform3ui'
        'vEjiiPKj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform3ui(GLuint program,
    GLint location, GLuint v0, GLuint v1, GLuint v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform3ui(GLuint
    #      program, GLint location, GLuint v0, GLuint v1, GLuint v2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glProgramUniform3ui'
        'Ejijjj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform3dv(GLuint program,
    GLint location, GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform3dv(GLuint
    #      program, GLint location, GLsizei count, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glProgramUniform3dv'
        'EjiiPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform3d(GLuint program,
    GLint location, GLdouble v0, GLdouble v1, GLdouble v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform3d(GLuint
    #      program, GLint location, GLdouble v0, GLdouble v1, GLdouble v2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glProgramUniform3dE'
        'jiddd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform3fv(GLuint program,
    GLint location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform3fv(GLuint
    #      program, GLint location, GLsizei count, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glProgramUniform3fv'
        'EjiiPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform3f(GLuint program,
    GLint location, GLfloat v0, GLfloat v1, GLfloat v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform3f(GLuint
    #      program, GLint location, GLfloat v0, GLfloat v1, GLfloat v2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glProgramUniform3fE'
        'jifff',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform3iv(GLuint program,
    GLint location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform3iv(GLuint
    #      program, GLint location, GLsizei count, const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glProgramUniform3iv'
        'EjiiPKi',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform3i(GLuint program,
    GLint location, GLint v0, GLint v1, GLint v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform3i(GLuint
    #      program, GLint location, GLint v0, GLint v1, GLint v2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glProgramUniform3iE'
        'jiiii',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform2uiv(GLuint program,
    GLint location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform2uiv(GLuint
    #      program, GLint location, GLsizei count, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glProgramUniform2ui'
        'vEjiiPKj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform2ui(GLuint program,
    GLint location, GLuint v0, GLuint v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform2ui(GLuint
    #      program, GLint location, GLuint v0, GLuint v1)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glProgramUniform2ui'
        'Ejijj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform2dv(GLuint program,
    GLint location, GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform2dv(GLuint
    #      program, GLint location, GLsizei count, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glProgramUniform2dv'
        'EjiiPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform2d(GLuint program,
    GLint location, GLdouble v0, GLdouble v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform2d(GLuint
    #      program, GLint location, GLdouble v0, GLdouble v1)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glProgramUniform2dE'
        'jidd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform2fv(GLuint program,
    GLint location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform2fv(GLuint
    #      program, GLint location, GLsizei count, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glProgramUniform2fv'
        'EjiiPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform2f(GLuint program,
    GLint location, GLfloat v0, GLfloat v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform2f(GLuint
    #      program, GLint location, GLfloat v0, GLfloat v1)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glProgramUniform2fE'
        'jiff',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform2iv(GLuint program,
    GLint location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform2iv(GLuint
    #      program, GLint location, GLsizei count, const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glProgramUniform2iv'
        'EjiiPKi',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform2i(GLuint program,
    GLint location, GLint v0, GLint v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform2i(GLuint
    #      program, GLint location, GLint v0, GLint v1)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glProgramUniform2iE'
        'jiii',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform1uiv(GLuint program,
    GLint location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform1uiv(GLuint
    #      program, GLint location, GLsizei count, const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glProgramUniform1ui'
        'vEjiiPKj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform1ui(GLuint program,
    GLint location, GLuint v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform1ui(GLuint
    #      program, GLint location, GLuint v0)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glProgramUniform1ui'
        'Ejij',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform1dv(GLuint program,
    GLint location, GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform1dv(GLuint
    #      program, GLint location, GLsizei count, const GLdouble *value)
    value = (ctypes.c_double * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glProgramUniform1dv'
        'EjiiPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform1d(GLuint program,
    GLint location, GLdouble v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform1d(GLuint
    #      program, GLint location, GLdouble v0)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glProgramUniform1dE'
        'jid',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform1fv(GLuint program,
    GLint location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform1fv(GLuint
    #      program, GLint location, GLsizei count, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glProgramUniform1fv'
        'EjiiPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform1f(GLuint program,
    GLint location, GLfloat v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform1f(GLuint
    #      program, GLint location, GLfloat v0)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glProgramUniform1fE'
        'jif',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform1iv(GLuint program,
    GLint location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform1iv(GLuint
    #      program, GLint location, GLsizei count, const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glProgramUniform1iv'
        'EjiiPKi',
        program, location, count, ctypes.addressof(value),
    )

  @overload(int, int, int)
  def glProgramUniform1i(self, program: int, location: int, v0: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramUniform1i(GLuint program,
    GLint location, GLint v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramUniform1i(GLuint
    #      program, GLint location, GLint v0)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glProgramUniform1iE'
        'jii',
        program, location, v0,
    )

  @overload(int, int)
  def glGetProgramPipelineiv(self, pipeline: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetProgramPipelineiv(GLuint
    pipeline, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetProgramPipelineiv(GLuint
    #      pipeline, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility22glGetProgramPipelin'
        'eivEjjPi',
        pipeline, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glIsProgramPipeline(self, pipeline: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_5_Compatibility::glIsProgramPipeline(GLuint
    pipeline)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    pipeline : int
      Passed on as it is.
    """
    #  GLboolean
    #      QOpenGLFunctions_4_5_Compatibility::glIsProgramPipeline(GLuint
    #      pipeline)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glIsProgramPipeline'
        'Ej',
        pipeline,
    )

  @overload(int)
  def glGenProgramPipelines(self, n: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGenProgramPipelines(GLsizei n,
    GLuint *pipelines)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'pipelines', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGenProgramPipelines(GLsizei
    #      n, GLuint *pipelines)
    pipelines = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility21glGenProgramPipelin'
        'esEiPj',
        n, ctypes.addressof(pipelines),
    )
    return pipelines.value

  @overload(int, list)
  def glDeleteProgramPipelines(self, n: int, pipelines: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDeleteProgramPipelines(GLsizei n,
    const GLuint *pipelines)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    pipelines : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDeleteProgramPipelines(
    #      GLsizei n, const GLuint *pipelines)
    pipelines = (ctypes.c_uint * len(pipelines))(*pipelines)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility24glDeleteProgramPipe'
        'linesEiPKj',
        n, ctypes.addressof(pipelines),
    )

  @overload(int)
  def glBindProgramPipeline(self, pipeline: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBindProgramPipeline(GLuint
    pipeline)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    pipeline : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glBindProgramPipeline(GLuint
    #      pipeline)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility21glBindProgramPipeli'
        'neEj',
        pipeline,
    )

  @overload(int, int)
  def glActiveShaderProgram(self, pipeline: int, program: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glActiveShaderProgram(GLuint
    pipeline, GLuint program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    pipeline : int
      Passed on as it is.

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glActiveShaderProgram(GLuint
    #      pipeline, GLuint program)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility21glActiveShaderProgr'
        'amEjj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glUseProgramStages(GLuint pipeline,
    GLbitfield stages, GLuint program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    pipeline : int
      Passed on as it is.

    stages : int
      Passed on as it is.

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glUseProgramStages(GLuint
    #      pipeline, GLbitfield stages, GLuint program)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glUseProgramStagesE'
        'jjj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glProgramParameteri(GLuint program,
    GLenum pname, GLint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    value : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glProgramParameteri(GLuint
    #      program, GLenum pname, GLint value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glProgramParameteri'
        'Ejji',
        program, pname, value,
    )

  @overload(float)
  def glClearDepthf(self, dd: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glClearDepthf(GLfloat dd)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    dd : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glClearDepthf(GLfloat dd)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glClearDepthfEf', dd,
    )

  @overload(float, float)
  def glDepthRangef(self, n: float, f: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDepthRangef(GLfloat n, GLfloat f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : float
      Passed on as it is.

    f : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDepthRangef(GLfloat n,
    #      GLfloat f)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glDepthRangefEff',
        n, f,
    )

  @overload(int, int)
  def glGetShaderPrecisionFormat(
      self,
      shadertype: int,
      precisiontype: int,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetShaderPrecisionFormat(GLenum
    shadertype, GLenum precisiontype, GLint *range, GLint *precision)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetShaderPrecisionFormat(
    #      GLenum shadertype, GLenum precisiontype, GLint *range, GLint
    #      *precision)
    range = ctypes.c_int()
    precision = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility26glGetShaderPrecisio'
        'nFormatEjjPiS0_',
        shadertype, precisiontype, ctypes.addressof(range),
        ctypes.addressof(precision),
    )
    return range.value, precision.value

  def glReleaseShaderCompiler(self) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glReleaseShaderCompiler()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glReleaseShaderCompiler()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glReleaseShaderComp'
        'ilerEv',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::
    glDrawTransformFeedbackStreamInstanced(GLenum mode, GLuint id, GLuint
    stream, GLsizei instancecount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::
    #      glDrawTransformFeedbackStreamInstanced(GLenum mode, GLuint id,
    #      GLuint stream, GLsizei instancecount)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility38glDrawTransformFeed'
        'backStreamInstancedEjjji',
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
    QOpenGLFunctions_4_5_Compatibility::glDrawTransformFeedbackInstanced(
    GLenum mode, GLuint id, GLsizei instancecount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    id : int
      Passed on as it is.

    instancecount : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::
    #      glDrawTransformFeedbackInstanced(GLenum mode, GLuint id, GLsizei
    #      instancecount)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility32glDrawTransformFeed'
        'backInstancedEjji',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTexStorage3D(GLenum target, GLsizei
    levels, GLenum internalformat, GLsizei width, GLsizei height, GLsizei
    depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glTexStorage3D(GLenum target,
    #      GLsizei levels, GLenum internalformat, GLsizei width, GLsizei
    #      height, GLsizei depth)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glTexStorage3DEjiji'
        'ii',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTexStorage2D(GLenum target, GLsizei
    levels, GLenum internalformat, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glTexStorage2D(GLenum target,
    #      GLsizei levels, GLenum internalformat, GLsizei width, GLsizei
    #      height)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glTexStorage2DEjiji'
        'i',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTexStorage1D(GLenum target, GLsizei
    levels, GLenum internalformat, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glTexStorage1D(GLenum target,
    #      GLsizei levels, GLenum internalformat, GLsizei width)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glTexStorage1DEjiji',
        target, levels, internalformat, width,
    )

  @overload(int)
  def glMemoryBarrier(self, barriers: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMemoryBarrier(GLbitfield
    barriers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    barriers : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMemoryBarrier(GLbitfield
    #      barriers)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glMemoryBarrierEj',
        barriers,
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBindImageTexture(GLuint unit,
    GLuint texture, GLint level, GLboolean layered, GLint layer, GLenum
    access, GLenum format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glBindImageTexture(GLuint
    #      unit, GLuint texture, GLint level, GLboolean layered, GLint layer,
    #      GLenum access, GLenum format)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glBindImageTextureE'
        'jjihijj',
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
    QOpenGLFunctions_4_5_Compatibility::glGetActiveAtomicCounterBufferiv(
    GLuint program, GLuint bufferIndex, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::
    #      glGetActiveAtomicCounterBufferiv(GLuint program, GLuint
    #      bufferIndex, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility32glGetActiveAtomicCo'
        'unterBufferivEjjjPi',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetInternalformativ(GLenum target,
    GLenum internalformat, GLenum pname, GLsizei bufSize, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetInternalformativ(GLenum
    #      target, GLenum internalformat, GLenum pname, GLsizei bufSize,
    #      GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility21glGetInternalformat'
        'ivEjjjiPi',
        target, internalformat, pname, bufSize, ctypes.addressof(params),
    )
    return params.value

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
    QOpenGLFunctions_4_5_Compatibility::glDrawArraysInstancedBaseInstance(
    GLenum mode, GLint first, GLsizei count, GLsizei instancecount, GLuint
    baseinstance)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::
    #      glDrawArraysInstancedBaseInstance(GLenum mode, GLint first,
    #      GLsizei count, GLsizei instancecount, GLuint baseinstance)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility33glDrawArraysInstanc'
        'edBaseInstanceEjiiij',
        mode, first, count, instancecount, baseinstance,
    )

  def glPopDebugGroup(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glPopDebugGroup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPopDebugGroup()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glPopDebugGroupEv',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDebugMessageControl(GLenum source,
    GLenum type, GLenum severity, GLsizei count, const GLuint *ids, GLboolean
    enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glDebugMessageControl(GLenum
    #      source, GLenum type, GLenum severity, GLsizei count, const GLuint
    #      *ids, GLboolean enabled)
    ids = (ctypes.c_uint * len(ids))(*ids)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility21glDebugMessageContr'
        'olEjjjiPKjh',
        source, type, severity, count, ctypes.addressof(ids), enabled,
    )

  @overload(int, int)
  def glVertexBindingDivisor(self, bindingindex: int, divisor: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexBindingDivisor(GLuint
    bindingindex, GLuint divisor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    bindingindex : int
      Passed on as it is.

    divisor : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexBindingDivisor(GLuint
    #      bindingindex, GLuint divisor)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility22glVertexBindingDivi'
        'sorEjj',
        bindingindex, divisor,
    )

  @overload(int, int)
  def glVertexAttribBinding(
      self,
      attribindex: int,
      bindingindex: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribBinding(GLuint
    attribindex, GLuint bindingindex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    attribindex : int
      Passed on as it is.

    bindingindex : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribBinding(GLuint
    #      attribindex, GLuint bindingindex)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility21glVertexAttribBindi'
        'ngEjj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribLFormat(GLuint
    attribindex, GLint size, GLenum type, GLuint relativeoffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribLFormat(GLuint
    #      attribindex, GLint size, GLenum type, GLuint relativeoffset)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility21glVertexAttribLForm'
        'atEjijj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribIFormat(GLuint
    attribindex, GLint size, GLenum type, GLuint relativeoffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribIFormat(GLuint
    #      attribindex, GLint size, GLenum type, GLuint relativeoffset)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility21glVertexAttribIForm'
        'atEjijj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribFormat(GLuint
    attribindex, GLint size, GLenum type, GLboolean normalized, GLuint
    relativeoffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexAttribFormat(GLuint
    #      attribindex, GLint size, GLenum type, GLboolean normalized, GLuint
    #      relativeoffset)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glVertexAttribForma'
        'tEjijhj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBindVertexBuffer(GLuint
    bindingindex, GLuint buffer, GLintptr offset, GLsizei stride)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glBindVertexBuffer(GLuint
    #      bindingindex, GLuint buffer, GLintptr offset, GLsizei stride)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glBindVertexBufferE'
        'jjli',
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
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTextureView(GLuint
    texture, GLenum target, GLuint origtexture, GLenum internalformat, GLuint
    minlevel, GLuint numlevels, GLuint minlayer, GLuint numlayers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glTextureView(GLuint texture,
    #      GLenum target, GLuint origtexture, GLenum internalformat, GLuint
    #      minlevel, GLuint numlevels, GLuint minlayer, GLuint numlayers)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glTextureViewEjjjjj'
        'jjj',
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
    QOpenGLFunctions_4_5_Compatibility::glTexStorage3DMultisample(GLenum
    target, GLsizei samples, GLenum internalformat, GLsizei width, GLsizei
    height, GLsizei depth, GLboolean fixedsamplelocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glTexStorage3DMultisample(
    #      GLenum target, GLsizei samples, GLenum internalformat, GLsizei
    #      width, GLsizei height, GLsizei depth, GLboolean
    #      fixedsamplelocations)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glTexStorage3DMulti'
        'sampleEjijiiih',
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
    QOpenGLFunctions_4_5_Compatibility::glTexStorage2DMultisample(GLenum
    target, GLsizei samples, GLenum internalformat, GLsizei width, GLsizei
    height, GLboolean fixedsamplelocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glTexStorage2DMultisample(
    #      GLenum target, GLsizei samples, GLenum internalformat, GLsizei
    #      width, GLsizei height, GLboolean fixedsamplelocations)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glTexStorage2DMulti'
        'sampleEjijiih',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTexBufferRange(GLenum target,
    GLenum internalformat, GLuint buffer, GLintptr offset, GLsizeiptr size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glTexBufferRange(GLenum
    #      target, GLenum internalformat, GLuint buffer, GLintptr offset,
    #      GLsizeiptr size)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glTexBufferRangeEjj'
        'jll',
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
    QOpenGLFunctions_4_5_Compatibility::glShaderStorageBlockBinding(GLuint
    program, GLuint storageBlockIndex, GLuint storageBlockBinding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    storageBlockIndex : int
      Passed on as it is.

    storageBlockBinding : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glShaderStorageBlockBinding(
    #      GLuint program, GLuint storageBlockIndex, GLuint
    #      storageBlockBinding)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility27glShaderStorageBloc'
        'kBindingEjjj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetProgramResourceiv(GLuint
    program, GLenum programInterface, GLuint index, GLsizei propCount, const
    GLenum *props, GLsizei bufSize, GLsizei *length, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetProgramResourceiv(GLuint
    #      program, GLenum programInterface, GLuint index, GLsizei propCount,
    #      const GLenum *props, GLsizei bufSize, GLsizei *length, GLint
    #      *params)
    props = (ctypes.c_uint * len(props))(*props)
    length = ctypes.c_int()
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility22glGetProgramResourc'
        'eivEjjjiPKjiPiS2_',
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
    QOpenGLFunctions_4_5_Compatibility::glGetProgramInterfaceiv(GLuint
    program, GLenum programInterface, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glGetProgramInterfaceiv(GLuint
    #      program, GLenum programInterface, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glGetProgramInterfa'
        'ceivEjjjPi',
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
    QOpenGLFunctions_4_5_Compatibility::glInvalidateSubFramebuffer(GLenum
    target, GLsizei numAttachments, const GLenum *attachments, GLint x, GLint
    y, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glInvalidateSubFramebuffer(
    #      GLenum target, GLsizei numAttachments, const GLenum *attachments,
    #      GLint x, GLint y, GLsizei width, GLsizei height)
    attachments = (ctypes.c_uint * len(attachments))(*attachments)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility26glInvalidateSubFram'
        'ebufferEjiPKjiiii',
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
    QOpenGLFunctions_4_5_Compatibility::glInvalidateFramebuffer(GLenum
    target, GLsizei numAttachments, const GLenum *attachments)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glInvalidateFramebuffer(GLenum
    #      target, GLsizei numAttachments, const GLenum *attachments)
    attachments = (ctypes.c_uint * len(attachments))(*attachments)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glInvalidateFramebu'
        'fferEjiPKj',
        target, numAttachments, ctypes.addressof(attachments),
    )

  @overload(int)
  def glInvalidateBufferData(self, buffer: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glInvalidateBufferData(GLuint
    buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    buffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glInvalidateBufferData(GLuint
    #      buffer)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility22glInvalidateBufferD'
        'ataEj',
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
    QOpenGLFunctions_4_5_Compatibility::glInvalidateBufferSubData(GLuint
    buffer, GLintptr offset, GLsizeiptr length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    buffer : int
      Passed on as it is.

    offset : int
      Passed on as it is.

    length : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glInvalidateBufferSubData(
    #      GLuint buffer, GLintptr offset, GLsizeiptr length)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glInvalidateBufferS'
        'ubDataEjll',
        buffer, offset, length,
    )

  @overload(int, int)
  def glInvalidateTexImage(self, texture: int, level: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glInvalidateTexImage(GLuint texture,
    GLint level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    level : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glInvalidateTexImage(GLuint
    #      texture, GLint level)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glInvalidateTexImag'
        'eEji',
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
    QOpenGLFunctions_4_5_Compatibility::glInvalidateTexSubImage(GLuint
    texture, GLint level, GLint xoffset, GLint yoffset, GLint zoffset,
    GLsizei width, GLsizei height, GLsizei depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glInvalidateTexSubImage(GLuint
    #      texture, GLint level, GLint xoffset, GLint yoffset, GLint zoffset,
    #      GLsizei width, GLsizei height, GLsizei depth)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glInvalidateTexSubI'
        'mageEjiiiiiii',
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
    QOpenGLFunctions_4_5_Compatibility::glGetInternalformati64v(GLenum
    target, GLenum internalformat, GLenum pname, GLsizei bufSize, GLint64
    *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glGetInternalformati64v(GLenum
    #      target, GLenum internalformat, GLenum pname, GLsizei bufSize,
    #      GLint64 *params)
    params = ctypes.c_longlong()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glGetInternalformat'
        'i64vEjjjiPl',
        target, internalformat, pname, bufSize, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetFramebufferParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetFramebufferParameteriv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetFramebufferParameteriv(
    #      GLenum target, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility27glGetFramebufferPar'
        'ameterivEjjPi',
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
    QOpenGLFunctions_4_5_Compatibility::glFramebufferParameteri(GLenum
    target, GLenum pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glFramebufferParameteri(GLenum
    #      target, GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glFramebufferParame'
        'teriEjji',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCopyImageSubData(GLuint srcName,
    GLenum srcTarget, GLint srcLevel, GLint srcX, GLint srcY, GLint srcZ,
    GLuint dstName, GLenum dstTarget, GLint dstLevel, GLint dstX, GLint dstY,
    GLint dstZ, GLsizei srcWidth, GLsizei srcHeight, GLsizei srcDepth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glCopyImageSubData(GLuint
    #      srcName, GLenum srcTarget, GLint srcLevel, GLint srcX, GLint srcY,
    #      GLint srcZ, GLuint dstName, GLenum dstTarget, GLint dstLevel,
    #      GLint dstX, GLint dstY, GLint dstZ, GLsizei srcWidth, GLsizei
    #      srcHeight, GLsizei srcDepth)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glCopyImageSubDataE'
        'jjiiiijjiiiiiii',
        srcName, srcTarget, srcLevel, srcX, srcY, srcZ, dstName, dstTarget,
        dstLevel, dstX, dstY, dstZ, srcWidth, srcHeight, srcDepth,
    )

  @overload(int)
  def glDispatchComputeIndirect(self, indirect: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDispatchComputeIndirect(GLintptr
    indirect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    indirect : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDispatchComputeIndirect(
    #      GLintptr indirect)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glDispatchComputeIn'
        'directEl',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDispatchCompute(GLuint
    num_groups_x, GLuint num_groups_y, GLuint num_groups_z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    num_groups_x : int
      Passed on as it is.

    num_groups_y : int
      Passed on as it is.

    num_groups_z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDispatchCompute(GLuint
    #      num_groups_x, GLuint num_groups_y, GLuint num_groups_z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glDispatchComputeEj'
        'jj',
        num_groups_x, num_groups_y, num_groups_z,
    )

  @overload(int, int, list)
  def glBindImageTextures(
      self,
      first: int,
      count: int,
      textures: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBindImageTextures(GLuint first,
    GLsizei count, const GLuint *textures)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.

    textures : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glBindImageTextures(GLuint
    #      first, GLsizei count, const GLuint *textures)
    textures = (ctypes.c_uint * len(textures))(*textures)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glBindImageTextures'
        'EjiPKj',
        first, count, ctypes.addressof(textures),
    )

  @overload(int, int, list)
  def glBindSamplers(self, first: int, count: int, samplers: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBindSamplers(GLuint first, GLsizei
    count, const GLuint *samplers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.

    samplers : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glBindSamplers(GLuint first,
    #      GLsizei count, const GLuint *samplers)
    samplers = (ctypes.c_uint * len(samplers))(*samplers)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glBindSamplersEjiPK'
        'j',
        first, count, ctypes.addressof(samplers),
    )

  @overload(int, int, list)
  def glBindTextures(self, first: int, count: int, textures: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBindTextures(GLuint first, GLsizei
    count, const GLuint *textures)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.

    textures : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glBindTextures(GLuint first,
    #      GLsizei count, const GLuint *textures)
    textures = (ctypes.c_uint * len(textures))(*textures)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glBindTexturesEjiPK'
        'j',
        first, count, ctypes.addressof(textures),
    )

  @overload(int, int, int, list)
  def glBindBuffersBase(
      self,
      target: int,
      first: int,
      count: int,
      buffers: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBindBuffersBase(GLenum target,
    GLuint first, GLsizei count, const GLuint *buffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.

    buffers : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glBindBuffersBase(GLenum
    #      target, GLuint first, GLsizei count, const GLuint *buffers)
    buffers = (ctypes.c_uint * len(buffers))(*buffers)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glBindBuffersBaseEj'
        'jiPKj',
        target, first, count, ctypes.addressof(buffers),
    )

  def glTextureBarrier(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTextureBarrier()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTextureBarrier()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glTextureBarrierEv',
    )

  @overload(int, int, int)
  def glGetnUniformuiv(
      self,
      program: int,
      location: int,
      bufSize: int,
  ) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetnUniformuiv(GLuint program,
    GLint location, GLsizei bufSize, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetnUniformuiv(GLuint
    #      program, GLint location, GLsizei bufSize, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glGetnUniformuivEji'
        'iPj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetnUniformiv(GLuint program, GLint
    location, GLsizei bufSize, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetnUniformiv(GLuint
    #      program, GLint location, GLsizei bufSize, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glGetnUniformivEjii'
        'Pi',
        program, location, bufSize, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int)
  def glGetnUniformfv(
      self,
      program: int,
      location: int,
      bufSize: int,
  ) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetnUniformfv(GLuint program, GLint
    location, GLsizei bufSize, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetnUniformfv(GLuint
    #      program, GLint location, GLsizei bufSize, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glGetnUniformfvEjii'
        'Pf',
        program, location, bufSize, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int)
  def glGetnUniformdv(
      self,
      program: int,
      location: int,
      bufSize: int,
  ) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetnUniformdv(GLuint program, GLint
    location, GLsizei bufSize, GLdouble *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetnUniformdv(GLuint
    #      program, GLint location, GLsizei bufSize, GLdouble *params)
    params = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glGetnUniformdvEjii'
        'Pd',
        program, location, bufSize, ctypes.addressof(params),
    )
    return params.value

  def glGetGraphicsResetStatus(self) -> int:
    """
    Calls Qt's 'GLenum
    QOpenGLFunctions_4_5_Compatibility::glGetGraphicsResetStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html
    """
    #  GLenum QOpenGLFunctions_4_5_Compatibility::glGetGraphicsResetStatus()
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility24glGetGraphicsResetS'
        'tatusEv',
    )

  @overload(int)
  def glMemoryBarrierByRegion(self, barriers: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMemoryBarrierByRegion(GLbitfield
    barriers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    barriers : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMemoryBarrierByRegion(
    #      GLbitfield barriers)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glMemoryBarrierByRe'
        'gionEj',
        barriers,
    )

  @overload(int, int)
  def glCreateQueries(self, target: int, n: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCreateQueries(GLenum target,
    GLsizei n, GLuint *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'ids', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glCreateQueries(GLenum
    #      target, GLsizei n, GLuint *ids)
    ids = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glCreateQueriesEjiP'
        'j',
        target, n, ctypes.addressof(ids),
    )
    return ids.value

  @overload(int)
  def glCreateProgramPipelines(self, n: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCreateProgramPipelines(GLsizei n,
    GLuint *pipelines)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'pipelines', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glCreateProgramPipelines(
    #      GLsizei n, GLuint *pipelines)
    pipelines = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility24glCreateProgramPipe'
        'linesEiPj',
        n, ctypes.addressof(pipelines),
    )
    return pipelines.value

  @overload(int)
  def glCreateSamplers(self, n: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCreateSamplers(GLsizei n, GLuint
    *samplers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'samplers', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glCreateSamplers(GLsizei n,
    #      GLuint *samplers)
    samplers = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glCreateSamplersEiP'
        'j',
        n, ctypes.addressof(samplers),
    )
    return samplers.value

  @overload(int, int, int)
  def glGetVertexArrayIndexed64iv(
      self,
      vaobj: int,
      index: int,
      pname: int,
  ) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetVertexArrayIndexed64iv(GLuint
    vaobj, GLuint index, GLenum pname, GLint64 *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    vaobj : int
      Passed on as it is.

    index : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'param', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetVertexArrayIndexed64iv(
    #      GLuint vaobj, GLuint index, GLenum pname, GLint64 *param)
    param = ctypes.c_longlong()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility27glGetVertexArrayInd'
        'exed64ivEjjjPl',
        vaobj, index, pname, ctypes.addressof(param),
    )
    return param.value

  @overload(int, int, int)
  def glGetVertexArrayIndexediv(
      self,
      vaobj: int,
      index: int,
      pname: int,
  ) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetVertexArrayIndexediv(GLuint
    vaobj, GLuint index, GLenum pname, GLint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    vaobj : int
      Passed on as it is.

    index : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'param', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetVertexArrayIndexediv(
    #      GLuint vaobj, GLuint index, GLenum pname, GLint *param)
    param = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glGetVertexArrayInd'
        'exedivEjjjPi',
        vaobj, index, pname, ctypes.addressof(param),
    )
    return param.value

  @overload(int, int)
  def glGetVertexArrayiv(self, vaobj: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetVertexArrayiv(GLuint vaobj,
    GLenum pname, GLint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    vaobj : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'param', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetVertexArrayiv(GLuint
    #      vaobj, GLenum pname, GLint *param)
    param = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glGetVertexArrayivE'
        'jjPi',
        vaobj, pname, ctypes.addressof(param),
    )
    return param.value

  @overload(int, int, int)
  def glVertexArrayBindingDivisor(
      self,
      vaobj: int,
      bindingindex: int,
      divisor: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexArrayBindingDivisor(GLuint
    vaobj, GLuint bindingindex, GLuint divisor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    vaobj : int
      Passed on as it is.

    bindingindex : int
      Passed on as it is.

    divisor : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexArrayBindingDivisor(
    #      GLuint vaobj, GLuint bindingindex, GLuint divisor)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility27glVertexArrayBindin'
        'gDivisorEjjj',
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
    QOpenGLFunctions_4_5_Compatibility::glVertexArrayAttribLFormat(GLuint
    vaobj, GLuint attribindex, GLint size, GLenum type, GLuint
    relativeoffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexArrayAttribLFormat(
    #      GLuint vaobj, GLuint attribindex, GLint size, GLenum type, GLuint
    #      relativeoffset)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility26glVertexArrayAttrib'
        'LFormatEjjijj',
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
    QOpenGLFunctions_4_5_Compatibility::glVertexArrayAttribIFormat(GLuint
    vaobj, GLuint attribindex, GLint size, GLenum type, GLuint
    relativeoffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexArrayAttribIFormat(
    #      GLuint vaobj, GLuint attribindex, GLint size, GLenum type, GLuint
    #      relativeoffset)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility26glVertexArrayAttrib'
        'IFormatEjjijj',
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
    QOpenGLFunctions_4_5_Compatibility::glVertexArrayAttribFormat(GLuint
    vaobj, GLuint attribindex, GLint size, GLenum type, GLboolean normalized,
    GLuint relativeoffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexArrayAttribFormat(
    #      GLuint vaobj, GLuint attribindex, GLint size, GLenum type,
    #      GLboolean normalized, GLuint relativeoffset)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glVertexArrayAttrib'
        'FormatEjjijhj',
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
    QOpenGLFunctions_4_5_Compatibility::glVertexArrayAttribBinding(GLuint
    vaobj, GLuint attribindex, GLuint bindingindex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    vaobj : int
      Passed on as it is.

    attribindex : int
      Passed on as it is.

    bindingindex : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexArrayAttribBinding(
    #      GLuint vaobj, GLuint attribindex, GLuint bindingindex)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility26glVertexArrayAttrib'
        'BindingEjjj',
        vaobj, attribindex, bindingindex,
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
    QOpenGLFunctions_4_5_Compatibility::glVertexArrayVertexBuffer(GLuint
    vaobj, GLuint bindingindex, GLuint buffer, GLintptr offset, GLsizei
    stride)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexArrayVertexBuffer(
    #      GLuint vaobj, GLuint bindingindex, GLuint buffer, GLintptr offset,
    #      GLsizei stride)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glVertexArrayVertex'
        'BufferEjjjli',
        vaobj, bindingindex, buffer, offset, stride,
    )

  @overload(int, int)
  def glVertexArrayElementBuffer(self, vaobj: int, buffer: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexArrayElementBuffer(GLuint
    vaobj, GLuint buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    vaobj : int
      Passed on as it is.

    buffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexArrayElementBuffer(
    #      GLuint vaobj, GLuint buffer)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility26glVertexArrayElemen'
        'tBufferEjj',
        vaobj, buffer,
    )

  @overload(int, int)
  def glEnableVertexArrayAttrib(self, vaobj: int, index: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glEnableVertexArrayAttrib(GLuint
    vaobj, GLuint index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    vaobj : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glEnableVertexArrayAttrib(
    #      GLuint vaobj, GLuint index)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glEnableVertexArray'
        'AttribEjj',
        vaobj, index,
    )

  @overload(int, int)
  def glDisableVertexArrayAttrib(self, vaobj: int, index: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDisableVertexArrayAttrib(GLuint
    vaobj, GLuint index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    vaobj : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDisableVertexArrayAttrib(
    #      GLuint vaobj, GLuint index)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility26glDisableVertexArra'
        'yAttribEjj',
        vaobj, index,
    )

  @overload(int)
  def glCreateVertexArrays(self, n: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCreateVertexArrays(GLsizei n,
    GLuint *arrays)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'arrays', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glCreateVertexArrays(GLsizei
    #      n, GLuint *arrays)
    arrays = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glCreateVertexArray'
        'sEiPj',
        n, ctypes.addressof(arrays),
    )
    return arrays.value

  @overload(int, int)
  def glGetTextureParameteriv(self, texture: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetTextureParameteriv(GLuint
    texture, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glGetTextureParameteriv(GLuint
    #      texture, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glGetTextureParamet'
        'erivEjjPi',
        texture, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTextureParameterIuiv(self, texture: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetTextureParameterIuiv(GLuint
    texture, GLenum pname, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetTextureParameterIuiv(
    #      GLuint texture, GLenum pname, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glGetTextureParamet'
        'erIuivEjjPj',
        texture, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTextureParameterIiv(self, texture: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetTextureParameterIiv(GLuint
    texture, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetTextureParameterIiv(
    #      GLuint texture, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility24glGetTextureParamet'
        'erIivEjjPi',
        texture, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTextureParameterfv(self, texture: int, pname: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetTextureParameterfv(GLuint
    texture, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'params', in that order.
    """
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glGetTextureParameterfv(GLuint
    #      texture, GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glGetTextureParamet'
        'erfvEjjPf',
        texture, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int)
  def glGetTextureLevelParameteriv(
      self,
      texture: int,
      level: int,
      pname: int,
  ) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetTextureLevelParameteriv(GLuint
    texture, GLint level, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    texture : int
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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetTextureLevelParameteriv(
    #      GLuint texture, GLint level, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility28glGetTextureLevelPa'
        'rameterivEjijPi',
        texture, level, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int)
  def glGetTextureLevelParameterfv(
      self,
      texture: int,
      level: int,
      pname: int,
  ) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetTextureLevelParameterfv(GLuint
    texture, GLint level, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    texture : int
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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetTextureLevelParameterfv(
    #      GLuint texture, GLint level, GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility28glGetTextureLevelPa'
        'rameterfvEjijPf',
        texture, level, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glBindTextureUnit(self, unit: int, texture: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBindTextureUnit(GLuint unit, GLuint
    texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    unit : int
      Passed on as it is.

    texture : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glBindTextureUnit(GLuint
    #      unit, GLuint texture)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glBindTextureUnitEj'
        'j',
        unit, texture,
    )

  @overload(int)
  def glGenerateTextureMipmap(self, texture: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGenerateTextureMipmap(GLuint
    texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.
    """
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glGenerateTextureMipmap(GLuint
    #      texture)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glGenerateTextureMi'
        'pmapEj',
        texture,
    )

  @overload(int, int, list)
  def glTextureParameteriv(
      self,
      texture: int,
      pname: int,
      param: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTextureParameteriv(GLuint texture,
    GLenum pname, const GLint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTextureParameteriv(GLuint
    #      texture, GLenum pname, const GLint *param)
    param = (ctypes.c_int * len(param))(*param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glTextureParameteri'
        'vEjjPKi',
        texture, pname, ctypes.addressof(param),
    )

  @overload(int, int, list)
  def glTextureParameterIuiv(
      self,
      texture: int,
      pname: int,
      params: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTextureParameterIuiv(GLuint
    texture, GLenum pname, const GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTextureParameterIuiv(GLuint
    #      texture, GLenum pname, const GLuint *params)
    params = (ctypes.c_uint * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility22glTextureParameterI'
        'uivEjjPKj',
        texture, pname, ctypes.addressof(params),
    )

  @overload(int, int, list)
  def glTextureParameterIiv(
      self,
      texture: int,
      pname: int,
      params: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTextureParameterIiv(GLuint texture,
    GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTextureParameterIiv(GLuint
    #      texture, GLenum pname, const GLint *params)
    params = (ctypes.c_int * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility21glTextureParameterI'
        'ivEjjPKi',
        texture, pname, ctypes.addressof(params),
    )

  @overload(int, int, int)
  def glTextureParameteri(
      self,
      texture: int,
      pname: int,
      param: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTextureParameteri(GLuint texture,
    GLenum pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTextureParameteri(GLuint
    #      texture, GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glTextureParameteri'
        'Ejji',
        texture, pname, param,
    )

  @overload(int, int, list)
  def glTextureParameterfv(
      self,
      texture: int,
      pname: int,
      param: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTextureParameterfv(GLuint texture,
    GLenum pname, const GLfloat *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTextureParameterfv(GLuint
    #      texture, GLenum pname, const GLfloat *param)
    param = (ctypes.c_float * len(param))(*param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glTextureParameterf'
        'vEjjPKf',
        texture, pname, ctypes.addressof(param),
    )

  @overload(int, int, float)
  def glTextureParameterf(
      self,
      texture: int,
      pname: int,
      param: float,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTextureParameterf(GLuint texture,
    GLenum pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTextureParameterf(GLuint
    #      texture, GLenum pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glTextureParameterf'
        'Ejjf',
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
    QOpenGLFunctions_4_5_Compatibility::glCopyTextureSubImage3D(GLuint
    texture, GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLint
    x, GLint y, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glCopyTextureSubImage3D(GLuint
    #      texture, GLint level, GLint xoffset, GLint yoffset, GLint zoffset,
    #      GLint x, GLint y, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glCopyTextureSubIma'
        'ge3DEjiiiiiiii',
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
    QOpenGLFunctions_4_5_Compatibility::glCopyTextureSubImage2D(GLuint
    texture, GLint level, GLint xoffset, GLint yoffset, GLint x, GLint y,
    GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glCopyTextureSubImage2D(GLuint
    #      texture, GLint level, GLint xoffset, GLint yoffset, GLint x, GLint
    #      y, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glCopyTextureSubIma'
        'ge2DEjiiiiiii',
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
    QOpenGLFunctions_4_5_Compatibility::glCopyTextureSubImage1D(GLuint
    texture, GLint level, GLint xoffset, GLint x, GLint y, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glCopyTextureSubImage1D(GLuint
    #      texture, GLint level, GLint xoffset, GLint x, GLint y, GLsizei
    #      width)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glCopyTextureSubIma'
        'ge1DEjiiiii',
        texture, level, xoffset, x, y, width,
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
    QOpenGLFunctions_4_5_Compatibility::glTextureStorage3DMultisample(GLuint
    texture, GLsizei samples, GLenum internalformat, GLsizei width, GLsizei
    height, GLsizei depth, GLboolean fixedsamplelocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glTextureStorage3DMultisample(
    #      GLuint texture, GLsizei samples, GLenum internalformat, GLsizei
    #      width, GLsizei height, GLsizei depth, GLboolean
    #      fixedsamplelocations)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility29glTextureStorage3DM'
        'ultisampleEjijiiih',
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
    QOpenGLFunctions_4_5_Compatibility::glTextureStorage2DMultisample(GLuint
    texture, GLsizei samples, GLenum internalformat, GLsizei width, GLsizei
    height, GLboolean fixedsamplelocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glTextureStorage2DMultisample(
    #      GLuint texture, GLsizei samples, GLenum internalformat, GLsizei
    #      width, GLsizei height, GLboolean fixedsamplelocations)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility29glTextureStorage2DM'
        'ultisampleEjijiih',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTextureStorage3D(GLuint texture,
    GLsizei levels, GLenum internalformat, GLsizei width, GLsizei height,
    GLsizei depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glTextureStorage3D(GLuint
    #      texture, GLsizei levels, GLenum internalformat, GLsizei width,
    #      GLsizei height, GLsizei depth)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glTextureStorage3DE'
        'jijiii',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTextureStorage2D(GLuint texture,
    GLsizei levels, GLenum internalformat, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glTextureStorage2D(GLuint
    #      texture, GLsizei levels, GLenum internalformat, GLsizei width,
    #      GLsizei height)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glTextureStorage2DE'
        'jijii',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTextureStorage1D(GLuint texture,
    GLsizei levels, GLenum internalformat, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glTextureStorage1D(GLuint
    #      texture, GLsizei levels, GLenum internalformat, GLsizei width)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glTextureStorage1DE'
        'jiji',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTextureBufferRange(GLuint texture,
    GLenum internalformat, GLuint buffer, GLintptr offset, GLsizei size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glTextureBufferRange(GLuint
    #      texture, GLenum internalformat, GLuint buffer, GLintptr offset,
    #      GLsizei size)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glTextureBufferRang'
        'eEjjjli',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTextureBuffer(GLuint texture,
    GLenum internalformat, GLuint buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    buffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTextureBuffer(GLuint
    #      texture, GLenum internalformat, GLuint buffer)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glTextureBufferEjjj',
        texture, internalformat, buffer,
    )

  @overload(int, int)
  def glCreateTextures(self, target: int, n: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCreateTextures(GLenum target,
    GLsizei n, GLuint *textures)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'textures', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glCreateTextures(GLenum
    #      target, GLsizei n, GLuint *textures)
    textures = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glCreateTexturesEji'
        'Pj',
        target, n, ctypes.addressof(textures),
    )
    return textures.value

  @overload(int, int)
  def glGetNamedRenderbufferParameteriv(
      self,
      renderbuffer: int,
      pname: int,
  ) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetNamedRenderbufferParameteriv(
    GLuint renderbuffer, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    renderbuffer : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::
    #      glGetNamedRenderbufferParameteriv(GLuint renderbuffer, GLenum
    #      pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility33glGetNamedRenderbuf'
        'ferParameterivEjjPi',
        renderbuffer, pname, ctypes.addressof(params),
    )
    return params.value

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
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::
    glNamedRenderbufferStorageMultisample(GLuint renderbuffer, GLsizei
    samples, GLenum internalformat, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::
    #      glNamedRenderbufferStorageMultisample(GLuint renderbuffer, GLsizei
    #      samples, GLenum internalformat, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility37glNamedRenderbuffer'
        'StorageMultisampleEjijii',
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
    QOpenGLFunctions_4_5_Compatibility::glNamedRenderbufferStorage(GLuint
    renderbuffer, GLenum internalformat, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glNamedRenderbufferStorage(
    #      GLuint renderbuffer, GLenum internalformat, GLsizei width, GLsizei
    #      height)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility26glNamedRenderbuffer'
        'StorageEjjii',
        renderbuffer, internalformat, width, height,
    )

  @overload(int)
  def glCreateRenderbuffers(self, n: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCreateRenderbuffers(GLsizei n,
    GLuint *renderbuffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'renderbuffers', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glCreateRenderbuffers(GLsizei
    #      n, GLuint *renderbuffers)
    renderbuffers = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility21glCreateRenderbuffe'
        'rsEiPj',
        n, ctypes.addressof(renderbuffers),
    )
    return renderbuffers.value

  @overload(int, int, int)
  def glGetNamedFramebufferAttachmentParameteriv(
      self,
      framebuffer: int,
      attachment: int,
      pname: int,
  ) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::
    glGetNamedFramebufferAttachmentParameteriv(GLuint framebuffer, GLenum
    attachment, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    framebuffer : int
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
    #  void QOpenGLFunctions_4_5_Compatibility::
    #      glGetNamedFramebufferAttachmentParameteriv(GLuint framebuffer,
    #      GLenum attachment, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility42glGetNamedFramebuff'
        'erAttachmentParameterivEjjjPi',
        framebuffer, attachment, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetNamedFramebufferParameteriv(
      self,
      framebuffer: int,
      pname: int,
  ) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetNamedFramebufferParameteriv(
    GLuint framebuffer, GLenum pname, GLint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'param', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::
    #      glGetNamedFramebufferParameteriv(GLuint framebuffer, GLenum pname,
    #      GLint *param)
    param = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility32glGetNamedFramebuff'
        'erParameterivEjjPi',
        framebuffer, pname, ctypes.addressof(param),
    )
    return param.value

  @overload(int, int)
  def glCheckNamedFramebufferStatus(
      self,
      framebuffer: int,
      target: int,
  ) -> int:
    """
    Calls Qt's 'GLenum
    QOpenGLFunctions_4_5_Compatibility::glCheckNamedFramebufferStatus(GLuint
    framebuffer, GLenum target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.

    target : int
      Passed on as it is.
    """
    #  GLenum
    #      QOpenGLFunctions_4_5_Compatibility::glCheckNamedFramebufferStatus(
    #      GLuint framebuffer, GLenum target)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility29glCheckNamedFramebu'
        'fferStatusEjj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBlitNamedFramebuffer(GLuint
    readFramebuffer, GLuint drawFramebuffer, GLint srcX0, GLint srcY0, GLint
    srcX1, GLint srcY1, GLint dstX0, GLint dstY0, GLint dstX1, GLint dstY1,
    GLbitfield mask, GLenum filter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glBlitNamedFramebuffer(GLuint
    #      readFramebuffer, GLuint drawFramebuffer, GLint srcX0, GLint srcY0,
    #      GLint srcX1, GLint srcY1, GLint dstX0, GLint dstY0, GLint dstX1,
    #      GLint dstY1, GLbitfield mask, GLenum filter)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility22glBlitNamedFramebuf'
        'ferEjjiiiiiiiijj',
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
    QOpenGLFunctions_4_5_Compatibility::glClearNamedFramebufferfi(GLuint
    framebuffer, GLenum buffer, GLfloat depth, GLint stencil)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glClearNamedFramebufferfi(
    #      GLuint framebuffer, GLenum buffer, GLfloat depth, GLint stencil)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glClearNamedFramebu'
        'fferfiEjjfi',
        framebuffer, buffer, depth, stencil,
    )

  @overload(int, int, int, list)
  def glClearNamedFramebufferfv(
      self,
      framebuffer: int,
      buffer: int,
      drawbuffer: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glClearNamedFramebufferfv(GLuint
    framebuffer, GLenum buffer, GLint drawbuffer, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.

    buffer : int
      Passed on as it is.

    drawbuffer : int
      Passed on as it is.

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glClearNamedFramebufferfv(
    #      GLuint framebuffer, GLenum buffer, GLint drawbuffer, const GLfloat
    #      *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glClearNamedFramebu'
        'fferfvEjjiPKf',
        framebuffer, buffer, drawbuffer, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glClearNamedFramebufferuiv(
      self,
      framebuffer: int,
      buffer: int,
      drawbuffer: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glClearNamedFramebufferuiv(GLuint
    framebuffer, GLenum buffer, GLint drawbuffer, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.

    buffer : int
      Passed on as it is.

    drawbuffer : int
      Passed on as it is.

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glClearNamedFramebufferuiv(
    #      GLuint framebuffer, GLenum buffer, GLint drawbuffer, const GLuint
    #      *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility26glClearNamedFramebu'
        'fferuivEjjiPKj',
        framebuffer, buffer, drawbuffer, ctypes.addressof(value),
    )

  @overload(int, int, int, list)
  def glClearNamedFramebufferiv(
      self,
      framebuffer: int,
      buffer: int,
      drawbuffer: int,
      value: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glClearNamedFramebufferiv(GLuint
    framebuffer, GLenum buffer, GLint drawbuffer, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.

    buffer : int
      Passed on as it is.

    drawbuffer : int
      Passed on as it is.

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glClearNamedFramebufferiv(
    #      GLuint framebuffer, GLenum buffer, GLint drawbuffer, const GLint
    #      *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glClearNamedFramebu'
        'fferivEjjiPKi',
        framebuffer, buffer, drawbuffer, ctypes.addressof(value),
    )

  @overload(int, int, list, int, int, int, int)
  def glInvalidateNamedFramebufferSubData(
      self,
      framebuffer: int,
      numAttachments: int,
      attachments: list,
      x: int,
      y: int,
      width: int,
      height: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glInvalidateNamedFramebufferSubData(
    GLuint framebuffer, GLsizei numAttachments, const GLenum *attachments,
    GLint x, GLint y, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    framebuffer : int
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
    #  void QOpenGLFunctions_4_5_Compatibility::
    #      glInvalidateNamedFramebufferSubData(GLuint framebuffer, GLsizei
    #      numAttachments, const GLenum *attachments, GLint x, GLint y,
    #      GLsizei width, GLsizei height)
    attachments = (ctypes.c_uint * len(attachments))(*attachments)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility35glInvalidateNamedFr'
        'amebufferSubDataEjiPKjiiii',
        framebuffer, numAttachments, ctypes.addressof(attachments), x, y,
        width, height,
    )

  @overload(int, int, list)
  def glInvalidateNamedFramebufferData(
      self,
      framebuffer: int,
      numAttachments: int,
      attachments: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glInvalidateNamedFramebufferData(
    GLuint framebuffer, GLsizei numAttachments, const GLenum *attachments)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.

    numAttachments : int
      Passed on as it is.

    attachments : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::
    #      glInvalidateNamedFramebufferData(GLuint framebuffer, GLsizei
    #      numAttachments, const GLenum *attachments)
    attachments = (ctypes.c_uint * len(attachments))(*attachments)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility32glInvalidateNamedFr'
        'amebufferDataEjiPKj',
        framebuffer, numAttachments, ctypes.addressof(attachments),
    )

  @overload(int, int)
  def glNamedFramebufferReadBuffer(self, framebuffer: int, src: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glNamedFramebufferReadBuffer(GLuint
    framebuffer, GLenum src)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.

    src : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glNamedFramebufferReadBuffer(
    #      GLuint framebuffer, GLenum src)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility28glNamedFramebufferR'
        'eadBufferEjj',
        framebuffer, src,
    )

  @overload(int, int, list)
  def glNamedFramebufferDrawBuffers(
      self,
      framebuffer: int,
      n: int,
      bufs: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glNamedFramebufferDrawBuffers(GLuint
    framebuffer, GLsizei n, const GLenum *bufs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.

    n : int
      Passed on as it is.

    bufs : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glNamedFramebufferDrawBuffers(
    #      GLuint framebuffer, GLsizei n, const GLenum *bufs)
    bufs = (ctypes.c_uint * len(bufs))(*bufs)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility29glNamedFramebufferD'
        'rawBuffersEjiPKj',
        framebuffer, n, ctypes.addressof(bufs),
    )

  @overload(int, int)
  def glNamedFramebufferDrawBuffer(self, framebuffer: int, buf: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glNamedFramebufferDrawBuffer(GLuint
    framebuffer, GLenum buf)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.

    buf : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glNamedFramebufferDrawBuffer(
    #      GLuint framebuffer, GLenum buf)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility28glNamedFramebufferD'
        'rawBufferEjj',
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
    QOpenGLFunctions_4_5_Compatibility::glNamedFramebufferTextureLayer(GLuint
    framebuffer, GLenum attachment, GLuint texture, GLint level, GLint
    layer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::
    #      glNamedFramebufferTextureLayer(GLuint framebuffer, GLenum
    #      attachment, GLuint texture, GLint level, GLint layer)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility30glNamedFramebufferT'
        'extureLayerEjjjii',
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
    QOpenGLFunctions_4_5_Compatibility::glNamedFramebufferTexture(GLuint
    framebuffer, GLenum attachment, GLuint texture, GLint level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glNamedFramebufferTexture(
    #      GLuint framebuffer, GLenum attachment, GLuint texture, GLint
    #      level)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glNamedFramebufferT'
        'extureEjjji',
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
    QOpenGLFunctions_4_5_Compatibility::glNamedFramebufferParameteri(GLuint
    framebuffer, GLenum pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glNamedFramebufferParameteri(
    #      GLuint framebuffer, GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility28glNamedFramebufferP'
        'arameteriEjji',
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
    QOpenGLFunctions_4_5_Compatibility::glNamedFramebufferRenderbuffer(GLuint
    framebuffer, GLenum attachment, GLenum renderbuffertarget, GLuint
    renderbuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::
    #      glNamedFramebufferRenderbuffer(GLuint framebuffer, GLenum
    #      attachment, GLenum renderbuffertarget, GLuint renderbuffer)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility30glNamedFramebufferR'
        'enderbufferEjjjj',
        framebuffer, attachment, renderbuffertarget, renderbuffer,
    )

  @overload(int)
  def glCreateFramebuffers(self, n: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCreateFramebuffers(GLsizei n,
    GLuint *framebuffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'framebuffers', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glCreateFramebuffers(GLsizei
    #      n, GLuint *framebuffers)
    framebuffers = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glCreateFramebuffer'
        'sEiPj',
        n, ctypes.addressof(framebuffers),
    )
    return framebuffers.value

  @overload(int, int)
  def glGetNamedBufferParameteri64v(self, buffer: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetNamedBufferParameteri64v(GLuint
    buffer, GLenum pname, GLint64 *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    buffer : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glGetNamedBufferParameteri64v(
    #      GLuint buffer, GLenum pname, GLint64 *params)
    params = ctypes.c_longlong()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility29glGetNamedBufferPar'
        'ameteri64vEjjPl',
        buffer, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetNamedBufferParameteriv(self, buffer: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetNamedBufferParameteriv(GLuint
    buffer, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    buffer : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetNamedBufferParameteriv(
    #      GLuint buffer, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility27glGetNamedBufferPar'
        'ameterivEjjPi',
        buffer, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int)
  def glFlushMappedNamedBufferRange(
      self,
      buffer: int,
      offset: int,
      length: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glFlushMappedNamedBufferRange(GLuint
    buffer, GLintptr offset, GLsizeiptr length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    buffer : int
      Passed on as it is.

    offset : int
      Passed on as it is.

    length : int
      Passed on as it is.
    """
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glFlushMappedNamedBufferRange(
    #      GLuint buffer, GLintptr offset, GLsizeiptr length)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility29glFlushMappedNamedB'
        'ufferRangeEjll',
        buffer, offset, length,
    )

  @overload(int)
  def glUnmapNamedBuffer(self, buffer: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_5_Compatibility::glUnmapNamedBuffer(GLuint buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    buffer : int
      Passed on as it is.
    """
    #  GLboolean
    #      QOpenGLFunctions_4_5_Compatibility::glUnmapNamedBuffer(GLuint
    #      buffer)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glUnmapNamedBufferE'
        'j',
        buffer,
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
    QOpenGLFunctions_4_5_Compatibility::glCopyNamedBufferSubData(GLuint
    readBuffer, GLuint writeBuffer, GLintptr readOffset, GLintptr
    writeOffset, GLsizeiptr size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glCopyNamedBufferSubData(
    #      GLuint readBuffer, GLuint writeBuffer, GLintptr readOffset,
    #      GLintptr writeOffset, GLsizeiptr size)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility24glCopyNamedBufferSu'
        'bDataEjjlll',
        readBuffer, writeBuffer, readOffset, writeOffset, size,
    )

  @overload(int)
  def glCreateBuffers(self, n: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCreateBuffers(GLsizei n, GLuint
    *buffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'buffers', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glCreateBuffers(GLsizei n,
    #      GLuint *buffers)
    buffers = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glCreateBuffersEiPj',
        n, ctypes.addressof(buffers),
    )
    return buffers.value

  @overload(int, int, int)
  def glGetTransformFeedbacki64_v(
      self,
      xfb: int,
      pname: int,
      index: int,
  ) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetTransformFeedbacki64_v(GLuint
    xfb, GLenum pname, GLuint index, GLint64 *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    xfb : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    index : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'param', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetTransformFeedbacki64_v(
    #      GLuint xfb, GLenum pname, GLuint index, GLint64 *param)
    param = ctypes.c_longlong()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility27glGetTransformFeedb'
        'acki64_vEjjjPl',
        xfb, pname, index, ctypes.addressof(param),
    )
    return param.value

  @overload(int, int, int)
  def glGetTransformFeedbacki_v(
      self,
      xfb: int,
      pname: int,
      index: int,
  ) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetTransformFeedbacki_v(GLuint xfb,
    GLenum pname, GLuint index, GLint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    xfb : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    index : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'param', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetTransformFeedbacki_v(
    #      GLuint xfb, GLenum pname, GLuint index, GLint *param)
    param = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glGetTransformFeedb'
        'acki_vEjjjPi',
        xfb, pname, index, ctypes.addressof(param),
    )
    return param.value

  @overload(int, int)
  def glGetTransformFeedbackiv(self, xfb: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetTransformFeedbackiv(GLuint xfb,
    GLenum pname, GLint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    xfb : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'param', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetTransformFeedbackiv(
    #      GLuint xfb, GLenum pname, GLint *param)
    param = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility24glGetTransformFeedb'
        'ackivEjjPi',
        xfb, pname, ctypes.addressof(param),
    )
    return param.value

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
    QOpenGLFunctions_4_5_Compatibility::glTransformFeedbackBufferRange(GLuint
    xfb, GLuint index, GLuint buffer, GLintptr offset, GLsizeiptr size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::
    #      glTransformFeedbackBufferRange(GLuint xfb, GLuint index, GLuint
    #      buffer, GLintptr offset, GLsizeiptr size)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility30glTransformFeedback'
        'BufferRangeEjjjll',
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
    QOpenGLFunctions_4_5_Compatibility::glTransformFeedbackBufferBase(GLuint
    xfb, GLuint index, GLuint buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    xfb : int
      Passed on as it is.

    index : int
      Passed on as it is.

    buffer : int
      Passed on as it is.
    """
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glTransformFeedbackBufferBase(
    #      GLuint xfb, GLuint index, GLuint buffer)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility29glTransformFeedback'
        'BufferBaseEjjj',
        xfb, index, buffer,
    )

  @overload(int)
  def glCreateTransformFeedbacks(self, n: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCreateTransformFeedbacks(GLsizei n,
    GLuint *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'ids', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glCreateTransformFeedbacks(
    #      GLsizei n, GLuint *ids)
    ids = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility26glCreateTransformFe'
        'edbacksEiPj',
        n, ctypes.addressof(ids),
    )
    return ids.value

  @overload(int, int)
  def glClipControl(self, origin: int, depth: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glClipControl(GLenum
    origin, GLenum depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    origin : int
      Passed on as it is.

    depth : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glClipControl(GLenum origin,
    #      GLenum depth)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glClipControlEjj',
        origin, depth,
    )

  @overload(float, float, float)
  def glTranslatef(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTranslatef(GLfloat
    x, GLfloat y, GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTranslatef(GLfloat x,
    #      GLfloat y, GLfloat z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glTranslatefEfff',
        x, y, z,
    )

  @overload(float, float, float)
  def glTranslated(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTranslated(GLdouble x, GLdouble y,
    GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTranslated(GLdouble x,
    #      GLdouble y, GLdouble z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glTranslatedEddd',
        x, y, z,
    )

  @overload(float, float, float)
  def glScalef(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glScalef(GLfloat x,
    GLfloat y, GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glScalef

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glScalef(GLfloat x, GLfloat
    #      y, GLfloat z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility8glScalefEfff',
        x, y, z,
    )

  @overload(float, float, float)
  def glScaled(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glScaled(GLdouble x,
    GLdouble y, GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glScaled

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glScaled(GLdouble x, GLdouble
    #      y, GLdouble z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility8glScaledEddd',
        x, y, z,
    )

  @overload(float, float, float, float)
  def glRotatef(self, angle: float, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glRotatef(GLfloat
    angle, GLfloat x, GLfloat y, GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glRotatef

    Parameters
    ----------

    angle : float
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRotatef(GLfloat angle,
    #      GLfloat x, GLfloat y, GLfloat z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glRotatefEffff',
        angle, x, y, z,
    )

  @overload(float, float, float, float)
  def glRotated(self, angle: float, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glRotated(GLdouble
    angle, GLdouble x, GLdouble y, GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glRotated

    Parameters
    ----------

    angle : float
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRotated(GLdouble angle,
    #      GLdouble x, GLdouble y, GLdouble z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glRotatedEdddd',
        angle, x, y, z,
    )

  def glPushMatrix(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glPushMatrix()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPushMatrix()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glPushMatrixEv',
    )

  def glPopMatrix(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glPopMatrix()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPopMatrix()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glPopMatrixEv',
    )

  @overload(float, float, float, float, float, float)
  def glOrtho(
      self,
      left: float,
      right: float,
      bottom: float,
      top: float,
      zNear: float,
      zFar: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glOrtho(GLdouble
    left, GLdouble right, GLdouble bottom, GLdouble top, GLdouble zNear,
    GLdouble zFar)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glOrtho

    Parameters
    ----------

    left : float
      Passed on as it is.

    right : float
      Passed on as it is.

    bottom : float
      Passed on as it is.

    top : float
      Passed on as it is.

    zNear : float
      Passed on as it is.

    zFar : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glOrtho(GLdouble left,
    #      GLdouble right, GLdouble bottom, GLdouble top, GLdouble zNear,
    #      GLdouble zFar)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility7glOrthoEdddddd',
        left, right, bottom, top, zNear, zFar,
    )

  @overload(list)
  def glMultMatrixd(self, m: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glMultMatrixd(const
    GLdouble *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    m : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultMatrixd(const GLdouble
    #      *m)
    m = (ctypes.c_double * len(m))(*m)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glMultMatrixdEPKd',
        ctypes.addressof(m),
    )

  @overload(list)
  def glMultMatrixf(self, m: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glMultMatrixf(const
    GLfloat *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    m : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultMatrixf(const GLfloat
    #      *m)
    m = (ctypes.c_float * len(m))(*m)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glMultMatrixfEPKf',
        ctypes.addressof(m),
    )

  @overload(int)
  def glMatrixMode(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glMatrixMode(GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMatrixMode(GLenum mode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glMatrixModeEj',
        mode,
    )

  @overload(list)
  def glLoadMatrixd(self, m: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glLoadMatrixd(const
    GLdouble *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    m : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glLoadMatrixd(const GLdouble
    #      *m)
    m = (ctypes.c_double * len(m))(*m)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glLoadMatrixdEPKd',
        ctypes.addressof(m),
    )

  @overload(list)
  def glLoadMatrixf(self, m: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glLoadMatrixf(const
    GLfloat *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    m : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glLoadMatrixf(const GLfloat
    #      *m)
    m = (ctypes.c_float * len(m))(*m)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glLoadMatrixfEPKf',
        ctypes.addressof(m),
    )

  def glLoadIdentity(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glLoadIdentity()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glLoadIdentity()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glLoadIdentityEv',
    )

  @overload(float, float, float, float, float, float)
  def glFrustum(
      self,
      left: float,
      right: float,
      bottom: float,
      top: float,
      zNear: float,
      zFar: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glFrustum(GLdouble
    left, GLdouble right, GLdouble bottom, GLdouble top, GLdouble zNear,
    GLdouble zFar)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glFrustum

    Parameters
    ----------

    left : float
      Passed on as it is.

    right : float
      Passed on as it is.

    bottom : float
      Passed on as it is.

    top : float
      Passed on as it is.

    zNear : float
      Passed on as it is.

    zFar : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glFrustum(GLdouble left,
    #      GLdouble right, GLdouble bottom, GLdouble top, GLdouble zNear,
    #      GLdouble zFar)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glFrustumEdddddd',
        left, right, bottom, top, zNear, zFar,
    )

  @overload(int)
  def glIsList(self, list: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_5_Compatibility::glIsList(GLuint
    list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glIsList

    Parameters
    ----------

    list : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_5_Compatibility::glIsList(GLuint list)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility8glIsListEj', list,
    )

  @overload(int, int)
  def glGetTexGeniv(self, coord: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetTexGeniv(GLenum
    coord, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    coord : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetTexGeniv(GLenum coord,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glGetTexGenivEjjPi',
        coord, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexGenfv(self, coord: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetTexGenfv(GLenum
    coord, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    coord : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetTexGenfv(GLenum coord,
    #      GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glGetTexGenfvEjjPf',
        coord, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexGendv(self, coord: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetTexGendv(GLenum
    coord, GLenum pname, GLdouble *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    coord : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetTexGendv(GLenum coord,
    #      GLenum pname, GLdouble *params)
    params = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glGetTexGendvEjjPd',
        coord, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexEnviv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetTexEnviv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetTexEnviv(GLenum target,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glGetTexEnvivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexEnvfv(self, target: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetTexEnvfv(GLenum
    target, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetTexEnvfv(GLenum target,
    #      GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glGetTexEnvfvEjjPf',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  def glGetPolygonStipple(self) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetPolygonStipple(GLubyte *mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Returns
    -------

    int
      What Qt left in 'mask', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetPolygonStipple(GLubyte
    #      *mask)
    mask = ctypes.c_ubyte()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glGetPolygonStipple'
        'EPh',
        ctypes.addressof(mask),
    )
    return mask.value

  @overload(int)
  def glGetPixelMapusv(self, map: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetPixelMapusv(GLenum map, GLushort
    *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    map : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'values', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetPixelMapusv(GLenum map,
    #      GLushort *values)
    values = ctypes.c_ushort()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glGetPixelMapusvEjP'
        't',
        map, ctypes.addressof(values),
    )
    return values.value

  @overload(int)
  def glGetPixelMapuiv(self, map: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetPixelMapuiv(GLenum map, GLuint
    *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    map : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'values', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetPixelMapuiv(GLenum map,
    #      GLuint *values)
    values = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glGetPixelMapuivEjP'
        'j',
        map, ctypes.addressof(values),
    )
    return values.value

  @overload(int)
  def glGetPixelMapfv(self, map: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetPixelMapfv(GLenum map, GLfloat
    *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    map : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'values', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetPixelMapfv(GLenum map,
    #      GLfloat *values)
    values = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glGetPixelMapfvEjPf',
        map, ctypes.addressof(values),
    )
    return values.value

  @overload(int, int)
  def glGetMaterialiv(self, face: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetMaterialiv(GLenum face, GLenum
    pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    face : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetMaterialiv(GLenum face,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glGetMaterialivEjjP'
        'i',
        face, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetMaterialfv(self, face: int, pname: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetMaterialfv(GLenum face, GLenum
    pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    face : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetMaterialfv(GLenum face,
    #      GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glGetMaterialfvEjjP'
        'f',
        face, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetMapiv(self, target: int, query: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetMapiv(GLenum
    target, GLenum query, GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glGetMapiv

    Parameters
    ----------

    target : int
      Passed on as it is.

    query : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'v', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetMapiv(GLenum target,
    #      GLenum query, GLint *v)
    v = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glGetMapivEjjPi',
        target, query, ctypes.addressof(v),
    )
    return v.value

  @overload(int, int)
  def glGetMapfv(self, target: int, query: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetMapfv(GLenum
    target, GLenum query, GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glGetMapfv

    Parameters
    ----------

    target : int
      Passed on as it is.

    query : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'v', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetMapfv(GLenum target,
    #      GLenum query, GLfloat *v)
    v = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glGetMapfvEjjPf',
        target, query, ctypes.addressof(v),
    )
    return v.value

  @overload(int, int)
  def glGetMapdv(self, target: int, query: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetMapdv(GLenum
    target, GLenum query, GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glGetMapdv

    Parameters
    ----------

    target : int
      Passed on as it is.

    query : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'v', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetMapdv(GLenum target,
    #      GLenum query, GLdouble *v)
    v = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glGetMapdvEjjPd',
        target, query, ctypes.addressof(v),
    )
    return v.value

  @overload(int, int)
  def glGetLightiv(self, light: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetLightiv(GLenum
    light, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    light : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetLightiv(GLenum light,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glGetLightivEjjPi',
        light, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetLightfv(self, light: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetLightfv(GLenum
    light, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    light : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetLightfv(GLenum light,
    #      GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glGetLightfvEjjPf',
        light, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glGetClipPlane(self, plane: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetClipPlane(GLenum plane, GLdouble
    *equation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    plane : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'equation', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetClipPlane(GLenum plane,
    #      GLdouble *equation)
    equation = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glGetClipPlaneEjPd',
        plane, ctypes.addressof(equation),
    )
    return equation.value

  @overload(int, int, int, int, int)
  def glCopyPixels(
      self,
      x: int,
      y: int,
      width: int,
      height: int,
      type: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glCopyPixels(GLint
    x, GLint y, GLsizei width, GLsizei height, GLenum type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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

    type : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glCopyPixels(GLint x, GLint
    #      y, GLsizei width, GLsizei height, GLenum type)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glCopyPixelsEiiiij',
        x, y, width, height, type,
    )

  @overload(int, int, list)
  def glPixelMapusv(self, map: int, mapsize: int, values: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glPixelMapusv(GLenum
    map, GLsizei mapsize, const GLushort *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    map : int
      Passed on as it is.

    mapsize : int
      Passed on as it is.

    values : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPixelMapusv(GLenum map,
    #      GLsizei mapsize, const GLushort *values)
    values = (ctypes.c_ushort * len(values))(*values)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glPixelMapusvEjiPKt',
        map, mapsize, ctypes.addressof(values),
    )

  @overload(int, int, list)
  def glPixelMapuiv(self, map: int, mapsize: int, values: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glPixelMapuiv(GLenum
    map, GLsizei mapsize, const GLuint *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    map : int
      Passed on as it is.

    mapsize : int
      Passed on as it is.

    values : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPixelMapuiv(GLenum map,
    #      GLsizei mapsize, const GLuint *values)
    values = (ctypes.c_uint * len(values))(*values)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glPixelMapuivEjiPKj',
        map, mapsize, ctypes.addressof(values),
    )

  @overload(int, int, list)
  def glPixelMapfv(self, map: int, mapsize: int, values: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glPixelMapfv(GLenum
    map, GLsizei mapsize, const GLfloat *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    map : int
      Passed on as it is.

    mapsize : int
      Passed on as it is.

    values : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPixelMapfv(GLenum map,
    #      GLsizei mapsize, const GLfloat *values)
    values = (ctypes.c_float * len(values))(*values)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glPixelMapfvEjiPKf',
        map, mapsize, ctypes.addressof(values),
    )

  @overload(int, int)
  def glPixelTransferi(self, pname: int, param: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glPixelTransferi(GLenum pname, GLint
    param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPixelTransferi(GLenum
    #      pname, GLint param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glPixelTransferiEji',
        pname, param,
    )

  @overload(int, float)
  def glPixelTransferf(self, pname: int, param: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glPixelTransferf(GLenum pname,
    GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPixelTransferf(GLenum
    #      pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glPixelTransferfEjf',
        pname, param,
    )

  @overload(float, float)
  def glPixelZoom(self, xfactor: float, yfactor: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glPixelZoom(GLfloat
    xfactor, GLfloat yfactor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    xfactor : float
      Passed on as it is.

    yfactor : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPixelZoom(GLfloat xfactor,
    #      GLfloat yfactor)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glPixelZoomEff',
        xfactor, yfactor,
    )

  @overload(int, float)
  def glAlphaFunc(self, func: int, ref: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glAlphaFunc(GLenum
    func, GLfloat ref)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    func : int
      Passed on as it is.

    ref : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glAlphaFunc(GLenum func,
    #      GLfloat ref)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glAlphaFuncEjf',
        func, ref,
    )

  @overload(int, int)
  def glEvalPoint2(self, i: int, j: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glEvalPoint2(GLint
    i, GLint j)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    i : int
      Passed on as it is.

    j : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glEvalPoint2(GLint i, GLint
    #      j)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glEvalPoint2Eii',
        i, j,
    )

  @overload(int, int, int, int, int)
  def glEvalMesh2(
      self,
      mode: int,
      i1: int,
      i2: int,
      j1: int,
      j2: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glEvalMesh2(GLenum
    mode, GLint i1, GLint i2, GLint j1, GLint j2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    i1 : int
      Passed on as it is.

    i2 : int
      Passed on as it is.

    j1 : int
      Passed on as it is.

    j2 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glEvalMesh2(GLenum mode,
    #      GLint i1, GLint i2, GLint j1, GLint j2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glEvalMesh2Ejiiii',
        mode, i1, i2, j1, j2,
    )

  @overload(int)
  def glEvalPoint1(self, i: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glEvalPoint1(GLint
    i)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glEvalPoint1(GLint i)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glEvalPoint1Ei', i,
    )

  @overload(int, int, int)
  def glEvalMesh1(self, mode: int, i1: int, i2: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glEvalMesh1(GLenum
    mode, GLint i1, GLint i2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    i1 : int
      Passed on as it is.

    i2 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glEvalMesh1(GLenum mode,
    #      GLint i1, GLint i2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glEvalMesh1Ejii',
        mode, i1, i2,
    )

  @overload(list)
  def glEvalCoord2fv(self, u: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glEvalCoord2fv(const
    GLfloat *u)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    u : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glEvalCoord2fv(const GLfloat
    #      *u)
    u = (ctypes.c_float * len(u))(*u)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glEvalCoord2fvEPKf',
        ctypes.addressof(u),
    )

  @overload(float, float)
  def glEvalCoord2f(self, u: float, v: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glEvalCoord2f(GLfloat u, GLfloat v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    u : float
      Passed on as it is.

    v : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glEvalCoord2f(GLfloat u,
    #      GLfloat v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glEvalCoord2fEff',
        u, v,
    )

  @overload(list)
  def glEvalCoord2dv(self, u: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glEvalCoord2dv(const
    GLdouble *u)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    u : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glEvalCoord2dv(const GLdouble
    #      *u)
    u = (ctypes.c_double * len(u))(*u)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glEvalCoord2dvEPKd',
        ctypes.addressof(u),
    )

  @overload(float, float)
  def glEvalCoord2d(self, u: float, v: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glEvalCoord2d(GLdouble u, GLdouble
    v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    u : float
      Passed on as it is.

    v : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glEvalCoord2d(GLdouble u,
    #      GLdouble v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glEvalCoord2dEdd',
        u, v,
    )

  @overload(list)
  def glEvalCoord1fv(self, u: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glEvalCoord1fv(const
    GLfloat *u)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    u : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glEvalCoord1fv(const GLfloat
    #      *u)
    u = (ctypes.c_float * len(u))(*u)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glEvalCoord1fvEPKf',
        ctypes.addressof(u),
    )

  @overload(float)
  def glEvalCoord1f(self, u: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glEvalCoord1f(GLfloat u)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    u : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glEvalCoord1f(GLfloat u)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glEvalCoord1fEf', u,
    )

  @overload(list)
  def glEvalCoord1dv(self, u: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glEvalCoord1dv(const
    GLdouble *u)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    u : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glEvalCoord1dv(const GLdouble
    #      *u)
    u = (ctypes.c_double * len(u))(*u)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glEvalCoord1dvEPKd',
        ctypes.addressof(u),
    )

  @overload(float)
  def glEvalCoord1d(self, u: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glEvalCoord1d(GLdouble u)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    u : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glEvalCoord1d(GLdouble u)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glEvalCoord1dEd', u,
    )

  @overload(int, float, float, int, float, float)
  def glMapGrid2f(
      self,
      un: int,
      u1: float,
      u2: float,
      vn: int,
      v1: float,
      v2: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glMapGrid2f(GLint
    un, GLfloat u1, GLfloat u2, GLint vn, GLfloat v1, GLfloat v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    un : int
      Passed on as it is.

    u1 : float
      Passed on as it is.

    u2 : float
      Passed on as it is.

    vn : int
      Passed on as it is.

    v1 : float
      Passed on as it is.

    v2 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMapGrid2f(GLint un, GLfloat
    #      u1, GLfloat u2, GLint vn, GLfloat v1, GLfloat v2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glMapGrid2fEiffiff',
        un, u1, u2, vn, v1, v2,
    )

  @overload(int, float, float, int, float, float)
  def glMapGrid2d(
      self,
      un: int,
      u1: float,
      u2: float,
      vn: int,
      v1: float,
      v2: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glMapGrid2d(GLint
    un, GLdouble u1, GLdouble u2, GLint vn, GLdouble v1, GLdouble v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    un : int
      Passed on as it is.

    u1 : float
      Passed on as it is.

    u2 : float
      Passed on as it is.

    vn : int
      Passed on as it is.

    v1 : float
      Passed on as it is.

    v2 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMapGrid2d(GLint un,
    #      GLdouble u1, GLdouble u2, GLint vn, GLdouble v1, GLdouble v2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glMapGrid2dEiddidd',
        un, u1, u2, vn, v1, v2,
    )

  @overload(int, float, float)
  def glMapGrid1f(self, un: int, u1: float, u2: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glMapGrid1f(GLint
    un, GLfloat u1, GLfloat u2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    un : int
      Passed on as it is.

    u1 : float
      Passed on as it is.

    u2 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMapGrid1f(GLint un, GLfloat
    #      u1, GLfloat u2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glMapGrid1fEiff',
        un, u1, u2,
    )

  @overload(int, float, float)
  def glMapGrid1d(self, un: int, u1: float, u2: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glMapGrid1d(GLint
    un, GLdouble u1, GLdouble u2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    un : int
      Passed on as it is.

    u1 : float
      Passed on as it is.

    u2 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMapGrid1d(GLint un,
    #      GLdouble u1, GLdouble u2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glMapGrid1dEidd',
        un, u1, u2,
    )

  @overload(int, float, float, int, int, float, float, int, int, list)
  def glMap2f(
      self,
      target: int,
      u1: float,
      u2: float,
      ustride: int,
      uorder: int,
      v1: float,
      v2: float,
      vstride: int,
      vorder: int,
      points: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glMap2f(GLenum
    target, GLfloat u1, GLfloat u2, GLint ustride, GLint uorder, GLfloat v1,
    GLfloat v2, GLint vstride, GLint vorder, const GLfloat *points)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glMap2f

    Parameters
    ----------

    target : int
      Passed on as it is.

    u1 : float
      Passed on as it is.

    u2 : float
      Passed on as it is.

    ustride : int
      Passed on as it is.

    uorder : int
      Passed on as it is.

    v1 : float
      Passed on as it is.

    v2 : float
      Passed on as it is.

    vstride : int
      Passed on as it is.

    vorder : int
      Passed on as it is.

    points : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMap2f(GLenum target,
    #      GLfloat u1, GLfloat u2, GLint ustride, GLint uorder, GLfloat v1,
    #      GLfloat v2, GLint vstride, GLint vorder, const GLfloat *points)
    points = (ctypes.c_float * len(points))(*points)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility7glMap2fEjffiiffiiPKf',
        target, u1, u2, ustride, uorder, v1, v2, vstride, vorder,
        ctypes.addressof(points),
    )

  @overload(int, float, float, int, int, float, float, int, int, list)
  def glMap2d(
      self,
      target: int,
      u1: float,
      u2: float,
      ustride: int,
      uorder: int,
      v1: float,
      v2: float,
      vstride: int,
      vorder: int,
      points: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glMap2d(GLenum
    target, GLdouble u1, GLdouble u2, GLint ustride, GLint uorder, GLdouble
    v1, GLdouble v2, GLint vstride, GLint vorder, const GLdouble *points)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glMap2d

    Parameters
    ----------

    target : int
      Passed on as it is.

    u1 : float
      Passed on as it is.

    u2 : float
      Passed on as it is.

    ustride : int
      Passed on as it is.

    uorder : int
      Passed on as it is.

    v1 : float
      Passed on as it is.

    v2 : float
      Passed on as it is.

    vstride : int
      Passed on as it is.

    vorder : int
      Passed on as it is.

    points : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMap2d(GLenum target,
    #      GLdouble u1, GLdouble u2, GLint ustride, GLint uorder, GLdouble
    #      v1, GLdouble v2, GLint vstride, GLint vorder, const GLdouble
    #      *points)
    points = (ctypes.c_double * len(points))(*points)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility7glMap2dEjddiiddiiPKd',
        target, u1, u2, ustride, uorder, v1, v2, vstride, vorder,
        ctypes.addressof(points),
    )

  @overload(int, float, float, int, int, list)
  def glMap1f(
      self,
      target: int,
      u1: float,
      u2: float,
      stride: int,
      order: int,
      points: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glMap1f(GLenum
    target, GLfloat u1, GLfloat u2, GLint stride, GLint order, const GLfloat
    *points)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glMap1f

    Parameters
    ----------

    target : int
      Passed on as it is.

    u1 : float
      Passed on as it is.

    u2 : float
      Passed on as it is.

    stride : int
      Passed on as it is.

    order : int
      Passed on as it is.

    points : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMap1f(GLenum target,
    #      GLfloat u1, GLfloat u2, GLint stride, GLint order, const GLfloat
    #      *points)
    points = (ctypes.c_float * len(points))(*points)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility7glMap1fEjffiiPKf',
        target, u1, u2, stride, order, ctypes.addressof(points),
    )

  @overload(int, float, float, int, int, list)
  def glMap1d(
      self,
      target: int,
      u1: float,
      u2: float,
      stride: int,
      order: int,
      points: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glMap1d(GLenum
    target, GLdouble u1, GLdouble u2, GLint stride, GLint order, const
    GLdouble *points)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glMap1d

    Parameters
    ----------

    target : int
      Passed on as it is.

    u1 : float
      Passed on as it is.

    u2 : float
      Passed on as it is.

    stride : int
      Passed on as it is.

    order : int
      Passed on as it is.

    points : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMap1d(GLenum target,
    #      GLdouble u1, GLdouble u2, GLint stride, GLint order, const
    #      GLdouble *points)
    points = (ctypes.c_double * len(points))(*points)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility7glMap1dEjddiiPKd',
        target, u1, u2, stride, order, ctypes.addressof(points),
    )

  @overload(int)
  def glPushAttrib(self, mask: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glPushAttrib(GLbitfield mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPushAttrib(GLbitfield mask)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glPushAttribEj',
        mask,
    )

  def glPopAttrib(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glPopAttrib()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPopAttrib()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glPopAttribEv',
    )

  @overload(int, float)
  def glAccum(self, op: int, value: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glAccum(GLenum op,
    GLfloat value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glAccum

    Parameters
    ----------

    op : int
      Passed on as it is.

    value : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glAccum(GLenum op, GLfloat
    #      value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility7glAccumEjf',
        op, value,
    )

  @overload(int)
  def glIndexMask(self, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glIndexMask(GLuint
    mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glIndexMask(GLuint mask)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glIndexMaskEj', mask,
    )

  @overload(float)
  def glClearIndex(self, c: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glClearIndex(GLfloat
    c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    c : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glClearIndex(GLfloat c)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glClearIndexEf', c,
    )

  @overload(float, float, float, float)
  def glClearAccum(
      self,
      red: float,
      green: float,
      blue: float,
      alpha: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glClearAccum(GLfloat
    red, GLfloat green, GLfloat blue, GLfloat alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glClearAccum(GLfloat red,
    #      GLfloat green, GLfloat blue, GLfloat alpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glClearAccumEffff',
        red, green, blue, alpha,
    )

  @overload(int)
  def glPushName(self, name: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glPushName(GLuint
    name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glPushName

    Parameters
    ----------

    name : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPushName(GLuint name)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glPushNameEj', name,
    )

  def glPopName(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glPopName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glPopName
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPopName()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glPopNameEv',
    )

  @overload(float)
  def glPassThrough(self, token: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glPassThrough(GLfloat token)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    token : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPassThrough(GLfloat token)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glPassThroughEf',
        token,
    )

  @overload(int)
  def glLoadName(self, name: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glLoadName(GLuint
    name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glLoadName

    Parameters
    ----------

    name : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glLoadName(GLuint name)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glLoadNameEj', name,
    )

  def glInitNames(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glInitNames()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glInitNames()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glInitNamesEv',
    )

  @overload(int)
  def glRenderMode(self, mode: int) -> int:
    """
    Calls Qt's 'GLint QOpenGLFunctions_4_5_Compatibility::glRenderMode(GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  GLint QOpenGLFunctions_4_5_Compatibility::glRenderMode(GLenum mode)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glRenderModeEj',
        mode,
    )

  @overload(int)
  def glSelectBuffer(self, size: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSelectBuffer(GLsizei size, GLuint
    *buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    size : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'buffer', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glSelectBuffer(GLsizei size,
    #      GLuint *buffer)
    buffer = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glSelectBufferEiPj',
        size, ctypes.addressof(buffer),
    )
    return buffer.value

  @overload(int, int)
  def glFeedbackBuffer(self, size: int, type: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glFeedbackBuffer(GLsizei size, GLenum
    type, GLfloat *buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    size : int
      Passed on as it is.

    type : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'buffer', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glFeedbackBuffer(GLsizei
    #      size, GLenum type, GLfloat *buffer)
    buffer = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glFeedbackBufferEij'
        'Pf',
        size, type, ctypes.addressof(buffer),
    )
    return buffer.value

  @overload(int, int, list)
  def glTexGeniv(self, coord: int, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexGeniv(GLenum
    coord, GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glTexGeniv

    Parameters
    ----------

    coord : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexGeniv(GLenum coord,
    #      GLenum pname, const GLint *params)
    params = (ctypes.c_int * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glTexGenivEjjPKi',
        coord, pname, ctypes.addressof(params),
    )

  @overload(int, int, int)
  def glTexGeni(self, coord: int, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexGeni(GLenum
    coord, GLenum pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glTexGeni

    Parameters
    ----------

    coord : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexGeni(GLenum coord,
    #      GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glTexGeniEjji',
        coord, pname, param,
    )

  @overload(int, int, list)
  def glTexGenfv(self, coord: int, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexGenfv(GLenum
    coord, GLenum pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glTexGenfv

    Parameters
    ----------

    coord : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexGenfv(GLenum coord,
    #      GLenum pname, const GLfloat *params)
    params = (ctypes.c_float * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glTexGenfvEjjPKf',
        coord, pname, ctypes.addressof(params),
    )

  @overload(int, int, float)
  def glTexGenf(self, coord: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexGenf(GLenum
    coord, GLenum pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glTexGenf

    Parameters
    ----------

    coord : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexGenf(GLenum coord,
    #      GLenum pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glTexGenfEjjf',
        coord, pname, param,
    )

  @overload(int, int, list)
  def glTexGendv(self, coord: int, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexGendv(GLenum
    coord, GLenum pname, const GLdouble *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glTexGendv

    Parameters
    ----------

    coord : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexGendv(GLenum coord,
    #      GLenum pname, const GLdouble *params)
    params = (ctypes.c_double * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glTexGendvEjjPKd',
        coord, pname, ctypes.addressof(params),
    )

  @overload(int, int, float)
  def glTexGend(self, coord: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexGend(GLenum
    coord, GLenum pname, GLdouble param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glTexGend

    Parameters
    ----------

    coord : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexGend(GLenum coord,
    #      GLenum pname, GLdouble param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glTexGendEjjd',
        coord, pname, param,
    )

  @overload(int, int, list)
  def glTexEnviv(self, target: int, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexEnviv(GLenum
    target, GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glTexEnviv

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
    #  void QOpenGLFunctions_4_5_Compatibility::glTexEnviv(GLenum target,
    #      GLenum pname, const GLint *params)
    params = (ctypes.c_int * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glTexEnvivEjjPKi',
        target, pname, ctypes.addressof(params),
    )

  @overload(int, int, int)
  def glTexEnvi(self, target: int, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexEnvi(GLenum
    target, GLenum pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glTexEnvi

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexEnvi(GLenum target,
    #      GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glTexEnviEjji',
        target, pname, param,
    )

  @overload(int, int, list)
  def glTexEnvfv(self, target: int, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexEnvfv(GLenum
    target, GLenum pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glTexEnvfv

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
    #  void QOpenGLFunctions_4_5_Compatibility::glTexEnvfv(GLenum target,
    #      GLenum pname, const GLfloat *params)
    params = (ctypes.c_float * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glTexEnvfvEjjPKf',
        target, pname, ctypes.addressof(params),
    )

  @overload(int, int, float)
  def glTexEnvf(self, target: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexEnvf(GLenum
    target, GLenum pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glTexEnvf

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexEnvf(GLenum target,
    #      GLenum pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glTexEnvfEjjf',
        target, pname, param,
    )

  @overload(int)
  def glShadeModel(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glShadeModel(GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glShadeModel(GLenum mode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glShadeModelEj',
        mode,
    )

  @overload(list)
  def glPolygonStipple(self, mask: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glPolygonStipple(const GLubyte
    *mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    mask : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPolygonStipple(const
    #      GLubyte *mask)
    mask = (ctypes.c_ubyte * len(mask))(*mask)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glPolygonStippleEPK'
        'h',
        ctypes.addressof(mask),
    )

  @overload(int, int, list)
  def glMaterialiv(self, face: int, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glMaterialiv(GLenum
    face, GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    face : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMaterialiv(GLenum face,
    #      GLenum pname, const GLint *params)
    params = (ctypes.c_int * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glMaterialivEjjPKi',
        face, pname, ctypes.addressof(params),
    )

  @overload(int, int, int)
  def glMateriali(self, face: int, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glMateriali(GLenum
    face, GLenum pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    face : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMateriali(GLenum face,
    #      GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glMaterialiEjji',
        face, pname, param,
    )

  @overload(int, int, list)
  def glMaterialfv(self, face: int, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glMaterialfv(GLenum
    face, GLenum pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    face : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMaterialfv(GLenum face,
    #      GLenum pname, const GLfloat *params)
    params = (ctypes.c_float * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glMaterialfvEjjPKf',
        face, pname, ctypes.addressof(params),
    )

  @overload(int, int, float)
  def glMaterialf(self, face: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glMaterialf(GLenum
    face, GLenum pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    face : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMaterialf(GLenum face,
    #      GLenum pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glMaterialfEjjf',
        face, pname, param,
    )

  @overload(int, int)
  def glLineStipple(self, factor: int, pattern: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glLineStipple(GLint
    factor, GLushort pattern)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    factor : int
      Passed on as it is.

    pattern : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glLineStipple(GLint factor,
    #      GLushort pattern)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glLineStippleEit',
        factor, pattern,
    )

  @overload(int, list)
  def glLightModeliv(self, pname: int, params: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glLightModeliv(GLenum pname, const
    GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glLightModeliv(GLenum pname,
    #      const GLint *params)
    params = (ctypes.c_int * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glLightModelivEjPKi',
        pname, ctypes.addressof(params),
    )

  @overload(int, int)
  def glLightModeli(self, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glLightModeli(GLenum
    pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glLightModeli(GLenum pname,
    #      GLint param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glLightModeliEji',
        pname, param,
    )

  @overload(int, list)
  def glLightModelfv(self, pname: int, params: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glLightModelfv(GLenum pname, const
    GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glLightModelfv(GLenum pname,
    #      const GLfloat *params)
    params = (ctypes.c_float * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glLightModelfvEjPKf',
        pname, ctypes.addressof(params),
    )

  @overload(int, float)
  def glLightModelf(self, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glLightModelf(GLenum
    pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glLightModelf(GLenum pname,
    #      GLfloat param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glLightModelfEjf',
        pname, param,
    )

  @overload(int, int, list)
  def glLightiv(self, light: int, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glLightiv(GLenum
    light, GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glLightiv

    Parameters
    ----------

    light : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glLightiv(GLenum light,
    #      GLenum pname, const GLint *params)
    params = (ctypes.c_int * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glLightivEjjPKi',
        light, pname, ctypes.addressof(params),
    )

  @overload(int, int, int)
  def glLighti(self, light: int, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glLighti(GLenum
    light, GLenum pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glLighti

    Parameters
    ----------

    light : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glLighti(GLenum light, GLenum
    #      pname, GLint param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility8glLightiEjji',
        light, pname, param,
    )

  @overload(int, int, list)
  def glLightfv(self, light: int, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glLightfv(GLenum
    light, GLenum pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glLightfv

    Parameters
    ----------

    light : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glLightfv(GLenum light,
    #      GLenum pname, const GLfloat *params)
    params = (ctypes.c_float * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glLightfvEjjPKf',
        light, pname, ctypes.addressof(params),
    )

  @overload(int, int, float)
  def glLightf(self, light: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glLightf(GLenum
    light, GLenum pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glLightf

    Parameters
    ----------

    light : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glLightf(GLenum light, GLenum
    #      pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility8glLightfEjjf',
        light, pname, param,
    )

  @overload(int, list)
  def glFogiv(self, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glFogiv(GLenum
    pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glFogiv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glFogiv(GLenum pname, const
    #      GLint *params)
    params = (ctypes.c_int * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility7glFogivEjPKi',
        pname, ctypes.addressof(params),
    )

  @overload(int, int)
  def glFogi(self, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glFogi(GLenum pname,
    GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glFogi

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glFogi(GLenum pname, GLint
    #      param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility6glFogiEji',
        pname, param,
    )

  @overload(int, list)
  def glFogfv(self, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glFogfv(GLenum
    pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glFogfv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glFogfv(GLenum pname, const
    #      GLfloat *params)
    params = (ctypes.c_float * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility7glFogfvEjPKf',
        pname, ctypes.addressof(params),
    )

  @overload(int, float)
  def glFogf(self, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glFogf(GLenum pname,
    GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glFogf

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glFogf(GLenum pname, GLfloat
    #      param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility6glFogfEjf',
        pname, param,
    )

  @overload(int, int)
  def glColorMaterial(self, face: int, mode: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glColorMaterial(GLenum face, GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    face : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColorMaterial(GLenum face,
    #      GLenum mode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glColorMaterialEjj',
        face, mode,
    )

  @overload(int, list)
  def glClipPlane(self, plane: int, equation: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glClipPlane(GLenum
    plane, const GLdouble *equation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    plane : int
      Passed on as it is.

    equation : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glClipPlane(GLenum plane,
    #      const GLdouble *equation)
    equation = (ctypes.c_double * len(equation))(*equation)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glClipPlaneEjPKd',
        plane, ctypes.addressof(equation),
    )

  @overload(list)
  def glVertex4sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertex4sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertex4sv(const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glVertex4svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glVertex4s(self, x: int, y: int, z: int, w: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertex4s(GLshort
    x, GLshort y, GLshort z, GLshort w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glVertex4s

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.

    w : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertex4s(GLshort x, GLshort
    #      y, GLshort z, GLshort w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glVertex4sEssss',
        x, y, z, w,
    )

  @overload(list)
  def glVertex4iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertex4iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertex4iv(const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glVertex4ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glVertex4i(self, x: int, y: int, z: int, w: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertex4i(GLint x,
    GLint y, GLint z, GLint w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glVertex4i

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.

    w : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertex4i(GLint x, GLint y,
    #      GLint z, GLint w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glVertex4iEiiii',
        x, y, z, w,
    )

  @overload(list)
  def glVertex4fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertex4fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertex4fv(const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glVertex4fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float, float, float)
  def glVertex4f(self, x: float, y: float, z: float, w: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertex4f(GLfloat
    x, GLfloat y, GLfloat z, GLfloat w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glVertex4f

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.

    w : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertex4f(GLfloat x, GLfloat
    #      y, GLfloat z, GLfloat w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glVertex4fEffff',
        x, y, z, w,
    )

  @overload(list)
  def glVertex4dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertex4dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertex4dv(const GLdouble
    #      *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glVertex4dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float, float, float)
  def glVertex4d(self, x: float, y: float, z: float, w: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertex4d(GLdouble
    x, GLdouble y, GLdouble z, GLdouble w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glVertex4d

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.

    w : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertex4d(GLdouble x,
    #      GLdouble y, GLdouble z, GLdouble w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glVertex4dEdddd',
        x, y, z, w,
    )

  @overload(list)
  def glVertex3sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertex3sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertex3sv(const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glVertex3svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glVertex3s(self, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertex3s(GLshort
    x, GLshort y, GLshort z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glVertex3s

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertex3s(GLshort x, GLshort
    #      y, GLshort z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glVertex3sEsss',
        x, y, z,
    )

  @overload(list)
  def glVertex3iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertex3iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertex3iv(const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glVertex3ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glVertex3i(self, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertex3i(GLint x,
    GLint y, GLint z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glVertex3i

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertex3i(GLint x, GLint y,
    #      GLint z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glVertex3iEiii',
        x, y, z,
    )

  @overload(list)
  def glVertex3fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertex3fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertex3fv(const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glVertex3fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float, float)
  def glVertex3f(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertex3f(GLfloat
    x, GLfloat y, GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glVertex3f

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertex3f(GLfloat x, GLfloat
    #      y, GLfloat z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glVertex3fEfff',
        x, y, z,
    )

  @overload(list)
  def glVertex3dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertex3dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertex3dv(const GLdouble
    #      *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glVertex3dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float, float)
  def glVertex3d(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertex3d(GLdouble
    x, GLdouble y, GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glVertex3d

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertex3d(GLdouble x,
    #      GLdouble y, GLdouble z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glVertex3dEddd',
        x, y, z,
    )

  @overload(list)
  def glVertex2sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertex2sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertex2sv(const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glVertex2svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int)
  def glVertex2s(self, x: int, y: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertex2s(GLshort
    x, GLshort y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glVertex2s

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertex2s(GLshort x, GLshort
    #      y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glVertex2sEss', x, y,
    )

  @overload(list)
  def glVertex2iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertex2iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertex2iv(const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glVertex2ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int)
  def glVertex2i(self, x: int, y: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertex2i(GLint x,
    GLint y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glVertex2i

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertex2i(GLint x, GLint y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glVertex2iEii', x, y,
    )

  @overload(list)
  def glVertex2fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertex2fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertex2fv(const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glVertex2fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float)
  def glVertex2f(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertex2f(GLfloat
    x, GLfloat y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glVertex2f

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertex2f(GLfloat x, GLfloat
    #      y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glVertex2fEff', x, y,
    )

  @overload(list)
  def glVertex2dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertex2dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertex2dv(const GLdouble
    #      *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glVertex2dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float)
  def glVertex2d(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertex2d(GLdouble
    x, GLdouble y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glVertex2d

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertex2d(GLdouble x,
    #      GLdouble y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glVertex2dEdd', x, y,
    )

  @overload(list)
  def glTexCoord4sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord4sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord4sv(const GLshort
    #      *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glTexCoord4svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glTexCoord4s(self, s: int, t: int, r: int, q: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord4s(GLshort
    s, GLshort t, GLshort r, GLshort q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.

    r : int
      Passed on as it is.

    q : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord4s(GLshort s,
    #      GLshort t, GLshort r, GLshort q)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glTexCoord4sEssss',
        s, t, r, q,
    )

  @overload(list)
  def glTexCoord4iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord4iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord4iv(const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glTexCoord4ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glTexCoord4i(self, s: int, t: int, r: int, q: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord4i(GLint
    s, GLint t, GLint r, GLint q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.

    r : int
      Passed on as it is.

    q : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord4i(GLint s, GLint
    #      t, GLint r, GLint q)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glTexCoord4iEiiii',
        s, t, r, q,
    )

  @overload(list)
  def glTexCoord4fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord4fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord4fv(const GLfloat
    #      *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glTexCoord4fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float, float, float)
  def glTexCoord4f(self, s: float, t: float, r: float, q: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord4f(GLfloat
    s, GLfloat t, GLfloat r, GLfloat q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.

    r : float
      Passed on as it is.

    q : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord4f(GLfloat s,
    #      GLfloat t, GLfloat r, GLfloat q)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glTexCoord4fEffff',
        s, t, r, q,
    )

  @overload(list)
  def glTexCoord4dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord4dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord4dv(const GLdouble
    #      *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glTexCoord4dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float, float, float)
  def glTexCoord4d(self, s: float, t: float, r: float, q: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTexCoord4d(GLdouble s, GLdouble t,
    GLdouble r, GLdouble q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.

    r : float
      Passed on as it is.

    q : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord4d(GLdouble s,
    #      GLdouble t, GLdouble r, GLdouble q)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glTexCoord4dEdddd',
        s, t, r, q,
    )

  @overload(list)
  def glTexCoord3sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord3sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord3sv(const GLshort
    #      *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glTexCoord3svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glTexCoord3s(self, s: int, t: int, r: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord3s(GLshort
    s, GLshort t, GLshort r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.

    r : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord3s(GLshort s,
    #      GLshort t, GLshort r)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glTexCoord3sEsss',
        s, t, r,
    )

  @overload(list)
  def glTexCoord3iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord3iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord3iv(const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glTexCoord3ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glTexCoord3i(self, s: int, t: int, r: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord3i(GLint
    s, GLint t, GLint r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.

    r : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord3i(GLint s, GLint
    #      t, GLint r)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glTexCoord3iEiii',
        s, t, r,
    )

  @overload(list)
  def glTexCoord3fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord3fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord3fv(const GLfloat
    #      *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glTexCoord3fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float, float)
  def glTexCoord3f(self, s: float, t: float, r: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord3f(GLfloat
    s, GLfloat t, GLfloat r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.

    r : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord3f(GLfloat s,
    #      GLfloat t, GLfloat r)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glTexCoord3fEfff',
        s, t, r,
    )

  @overload(list)
  def glTexCoord3dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord3dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord3dv(const GLdouble
    #      *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glTexCoord3dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float, float)
  def glTexCoord3d(self, s: float, t: float, r: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTexCoord3d(GLdouble s, GLdouble t,
    GLdouble r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.

    r : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord3d(GLdouble s,
    #      GLdouble t, GLdouble r)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glTexCoord3dEddd',
        s, t, r,
    )

  @overload(list)
  def glTexCoord2sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord2sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord2sv(const GLshort
    #      *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glTexCoord2svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int)
  def glTexCoord2s(self, s: int, t: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord2s(GLshort
    s, GLshort t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord2s(GLshort s,
    #      GLshort t)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glTexCoord2sEss',
        s, t,
    )

  @overload(list)
  def glTexCoord2iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord2iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord2iv(const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glTexCoord2ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int)
  def glTexCoord2i(self, s: int, t: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord2i(GLint
    s, GLint t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord2i(GLint s, GLint
    #      t)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glTexCoord2iEii',
        s, t,
    )

  @overload(list)
  def glTexCoord2fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord2fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord2fv(const GLfloat
    #      *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glTexCoord2fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float)
  def glTexCoord2f(self, s: float, t: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord2f(GLfloat
    s, GLfloat t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord2f(GLfloat s,
    #      GLfloat t)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glTexCoord2fEff',
        s, t,
    )

  @overload(list)
  def glTexCoord2dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord2dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord2dv(const GLdouble
    #      *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glTexCoord2dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float)
  def glTexCoord2d(self, s: float, t: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTexCoord2d(GLdouble s, GLdouble
    t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord2d(GLdouble s,
    #      GLdouble t)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glTexCoord2dEdd',
        s, t,
    )

  @overload(list)
  def glTexCoord1sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord1sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord1sv(const GLshort
    #      *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glTexCoord1svEPKs',
        ctypes.addressof(v),
    )

  @overload(int)
  def glTexCoord1s(self, s: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord1s(GLshort
    s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    s : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord1s(GLshort s)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glTexCoord1sEs', s,
    )

  @overload(list)
  def glTexCoord1iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord1iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord1iv(const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glTexCoord1ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int)
  def glTexCoord1i(self, s: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord1i(GLint
    s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    s : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord1i(GLint s)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glTexCoord1iEi', s,
    )

  @overload(list)
  def glTexCoord1fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord1fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord1fv(const GLfloat
    #      *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glTexCoord1fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float)
  def glTexCoord1f(self, s: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord1f(GLfloat
    s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    s : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord1f(GLfloat s)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glTexCoord1fEf', s,
    )

  @overload(list)
  def glTexCoord1dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoord1dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord1dv(const GLdouble
    #      *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glTexCoord1dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float)
  def glTexCoord1d(self, s: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTexCoord1d(GLdouble s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    s : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoord1d(GLdouble s)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glTexCoord1dEd', s,
    )

  @overload(list, list)
  def glRectsv(self, v1: list, v2: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glRectsv(const
    GLshort *v1, const GLshort *v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glRectsv

    Parameters
    ----------

    v1 : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.

    v2 : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRectsv(const GLshort *v1,
    #      const GLshort *v2)
    v1 = (ctypes.c_short * len(v1))(*v1)
    v2 = (ctypes.c_short * len(v2))(*v2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility8glRectsvEPKsS1_',
        ctypes.addressof(v1), ctypes.addressof(v2),
    )

  @overload(int, int, int, int)
  def glRects(self, x1: int, y1: int, x2: int, y2: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glRects(GLshort x1,
    GLshort y1, GLshort x2, GLshort y2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glRects

    Parameters
    ----------

    x1 : int
      Passed on as it is.

    y1 : int
      Passed on as it is.

    x2 : int
      Passed on as it is.

    y2 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRects(GLshort x1, GLshort
    #      y1, GLshort x2, GLshort y2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility7glRectsEssss',
        x1, y1, x2, y2,
    )

  @overload(list, list)
  def glRectiv(self, v1: list, v2: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glRectiv(const GLint
    *v1, const GLint *v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glRectiv

    Parameters
    ----------

    v1 : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.

    v2 : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRectiv(const GLint *v1,
    #      const GLint *v2)
    v1 = (ctypes.c_int * len(v1))(*v1)
    v2 = (ctypes.c_int * len(v2))(*v2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility8glRectivEPKiS1_',
        ctypes.addressof(v1), ctypes.addressof(v2),
    )

  @overload(int, int, int, int)
  def glRecti(self, x1: int, y1: int, x2: int, y2: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glRecti(GLint x1,
    GLint y1, GLint x2, GLint y2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glRecti

    Parameters
    ----------

    x1 : int
      Passed on as it is.

    y1 : int
      Passed on as it is.

    x2 : int
      Passed on as it is.

    y2 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRecti(GLint x1, GLint y1,
    #      GLint x2, GLint y2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility7glRectiEiiii',
        x1, y1, x2, y2,
    )

  @overload(list, list)
  def glRectfv(self, v1: list, v2: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glRectfv(const
    GLfloat *v1, const GLfloat *v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glRectfv

    Parameters
    ----------

    v1 : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.

    v2 : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRectfv(const GLfloat *v1,
    #      const GLfloat *v2)
    v1 = (ctypes.c_float * len(v1))(*v1)
    v2 = (ctypes.c_float * len(v2))(*v2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility8glRectfvEPKfS1_',
        ctypes.addressof(v1), ctypes.addressof(v2),
    )

  @overload(float, float, float, float)
  def glRectf(self, x1: float, y1: float, x2: float, y2: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glRectf(GLfloat x1,
    GLfloat y1, GLfloat x2, GLfloat y2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glRectf

    Parameters
    ----------

    x1 : float
      Passed on as it is.

    y1 : float
      Passed on as it is.

    x2 : float
      Passed on as it is.

    y2 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRectf(GLfloat x1, GLfloat
    #      y1, GLfloat x2, GLfloat y2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility7glRectfEffff',
        x1, y1, x2, y2,
    )

  @overload(list, list)
  def glRectdv(self, v1: list, v2: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glRectdv(const
    GLdouble *v1, const GLdouble *v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glRectdv

    Parameters
    ----------

    v1 : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.

    v2 : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRectdv(const GLdouble *v1,
    #      const GLdouble *v2)
    v1 = (ctypes.c_double * len(v1))(*v1)
    v2 = (ctypes.c_double * len(v2))(*v2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility8glRectdvEPKdS1_',
        ctypes.addressof(v1), ctypes.addressof(v2),
    )

  @overload(float, float, float, float)
  def glRectd(self, x1: float, y1: float, x2: float, y2: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glRectd(GLdouble x1,
    GLdouble y1, GLdouble x2, GLdouble y2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glRectd

    Parameters
    ----------

    x1 : float
      Passed on as it is.

    y1 : float
      Passed on as it is.

    x2 : float
      Passed on as it is.

    y2 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRectd(GLdouble x1, GLdouble
    #      y1, GLdouble x2, GLdouble y2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility7glRectdEdddd',
        x1, y1, x2, y2,
    )

  @overload(list)
  def glRasterPos4sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glRasterPos4sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRasterPos4sv(const GLshort
    #      *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glRasterPos4svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glRasterPos4s(self, x: int, y: int, z: int, w: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glRasterPos4s(GLshort x, GLshort y,
    GLshort z, GLshort w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.

    w : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRasterPos4s(GLshort x,
    #      GLshort y, GLshort z, GLshort w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glRasterPos4sEssss',
        x, y, z, w,
    )

  @overload(list)
  def glRasterPos4iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glRasterPos4iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRasterPos4iv(const GLint
    #      *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glRasterPos4ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glRasterPos4i(self, x: int, y: int, z: int, w: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glRasterPos4i(GLint
    x, GLint y, GLint z, GLint w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.

    w : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRasterPos4i(GLint x, GLint
    #      y, GLint z, GLint w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glRasterPos4iEiiii',
        x, y, z, w,
    )

  @overload(list)
  def glRasterPos4fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glRasterPos4fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRasterPos4fv(const GLfloat
    #      *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glRasterPos4fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float, float, float)
  def glRasterPos4f(self, x: float, y: float, z: float, w: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glRasterPos4f(GLfloat x, GLfloat y,
    GLfloat z, GLfloat w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.

    w : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRasterPos4f(GLfloat x,
    #      GLfloat y, GLfloat z, GLfloat w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glRasterPos4fEffff',
        x, y, z, w,
    )

  @overload(list)
  def glRasterPos4dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glRasterPos4dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRasterPos4dv(const GLdouble
    #      *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glRasterPos4dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float, float, float)
  def glRasterPos4d(self, x: float, y: float, z: float, w: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glRasterPos4d(GLdouble x, GLdouble y,
    GLdouble z, GLdouble w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.

    w : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRasterPos4d(GLdouble x,
    #      GLdouble y, GLdouble z, GLdouble w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glRasterPos4dEdddd',
        x, y, z, w,
    )

  @overload(list)
  def glRasterPos3sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glRasterPos3sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRasterPos3sv(const GLshort
    #      *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glRasterPos3svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glRasterPos3s(self, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glRasterPos3s(GLshort x, GLshort y,
    GLshort z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRasterPos3s(GLshort x,
    #      GLshort y, GLshort z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glRasterPos3sEsss',
        x, y, z,
    )

  @overload(list)
  def glRasterPos3iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glRasterPos3iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRasterPos3iv(const GLint
    #      *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glRasterPos3ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glRasterPos3i(self, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glRasterPos3i(GLint
    x, GLint y, GLint z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRasterPos3i(GLint x, GLint
    #      y, GLint z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glRasterPos3iEiii',
        x, y, z,
    )

  @overload(list)
  def glRasterPos3fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glRasterPos3fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRasterPos3fv(const GLfloat
    #      *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glRasterPos3fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float, float)
  def glRasterPos3f(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glRasterPos3f(GLfloat x, GLfloat y,
    GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRasterPos3f(GLfloat x,
    #      GLfloat y, GLfloat z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glRasterPos3fEfff',
        x, y, z,
    )

  @overload(list)
  def glRasterPos3dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glRasterPos3dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRasterPos3dv(const GLdouble
    #      *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glRasterPos3dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float, float)
  def glRasterPos3d(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glRasterPos3d(GLdouble x, GLdouble y,
    GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRasterPos3d(GLdouble x,
    #      GLdouble y, GLdouble z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glRasterPos3dEddd',
        x, y, z,
    )

  @overload(list)
  def glRasterPos2sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glRasterPos2sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRasterPos2sv(const GLshort
    #      *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glRasterPos2svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int)
  def glRasterPos2s(self, x: int, y: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glRasterPos2s(GLshort x, GLshort y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRasterPos2s(GLshort x,
    #      GLshort y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glRasterPos2sEss',
        x, y,
    )

  @overload(list)
  def glRasterPos2iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glRasterPos2iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRasterPos2iv(const GLint
    #      *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glRasterPos2ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int)
  def glRasterPos2i(self, x: int, y: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glRasterPos2i(GLint
    x, GLint y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRasterPos2i(GLint x, GLint
    #      y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glRasterPos2iEii',
        x, y,
    )

  @overload(list)
  def glRasterPos2fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glRasterPos2fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRasterPos2fv(const GLfloat
    #      *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glRasterPos2fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float)
  def glRasterPos2f(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glRasterPos2f(GLfloat x, GLfloat y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRasterPos2f(GLfloat x,
    #      GLfloat y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glRasterPos2fEff',
        x, y,
    )

  @overload(list)
  def glRasterPos2dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glRasterPos2dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRasterPos2dv(const GLdouble
    #      *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glRasterPos2dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float)
  def glRasterPos2d(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glRasterPos2d(GLdouble x, GLdouble
    y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glRasterPos2d(GLdouble x,
    #      GLdouble y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glRasterPos2dEdd',
        x, y,
    )

  @overload(list)
  def glNormal3sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glNormal3sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glNormal3sv(const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glNormal3svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glNormal3s(self, nx: int, ny: int, nz: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glNormal3s(GLshort
    nx, GLshort ny, GLshort nz)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glNormal3s

    Parameters
    ----------

    nx : int
      Passed on as it is.

    ny : int
      Passed on as it is.

    nz : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glNormal3s(GLshort nx,
    #      GLshort ny, GLshort nz)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glNormal3sEsss',
        nx, ny, nz,
    )

  @overload(list)
  def glNormal3iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glNormal3iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glNormal3iv(const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glNormal3ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glNormal3i(self, nx: int, ny: int, nz: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glNormal3i(GLint nx,
    GLint ny, GLint nz)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glNormal3i

    Parameters
    ----------

    nx : int
      Passed on as it is.

    ny : int
      Passed on as it is.

    nz : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glNormal3i(GLint nx, GLint
    #      ny, GLint nz)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glNormal3iEiii',
        nx, ny, nz,
    )

  @overload(list)
  def glNormal3fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glNormal3fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glNormal3fv(const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glNormal3fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float, float)
  def glNormal3f(self, nx: float, ny: float, nz: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glNormal3f(GLfloat
    nx, GLfloat ny, GLfloat nz)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glNormal3f

    Parameters
    ----------

    nx : float
      Passed on as it is.

    ny : float
      Passed on as it is.

    nz : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glNormal3f(GLfloat nx,
    #      GLfloat ny, GLfloat nz)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glNormal3fEfff',
        nx, ny, nz,
    )

  @overload(list)
  def glNormal3dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glNormal3dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glNormal3dv(const GLdouble
    #      *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glNormal3dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float, float)
  def glNormal3d(self, nx: float, ny: float, nz: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glNormal3d(GLdouble
    nx, GLdouble ny, GLdouble nz)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glNormal3d

    Parameters
    ----------

    nx : float
      Passed on as it is.

    ny : float
      Passed on as it is.

    nz : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glNormal3d(GLdouble nx,
    #      GLdouble ny, GLdouble nz)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glNormal3dEddd',
        nx, ny, nz,
    )

  @overload(list)
  def glNormal3bv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glNormal3bv(const
    GLbyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glNormal3bv(const GLbyte *v)
    v = (ctypes.c_byte * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glNormal3bvEPKa',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glNormal3b(self, nx: int, ny: int, nz: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glNormal3b(GLbyte
    nx, GLbyte ny, GLbyte nz)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glNormal3b

    Parameters
    ----------

    nx : int
      Passed on as it is.

    ny : int
      Passed on as it is.

    nz : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glNormal3b(GLbyte nx, GLbyte
    #      ny, GLbyte nz)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glNormal3bEaaa',
        nx, ny, nz,
    )

  @overload(list)
  def glIndexsv(self, c: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glIndexsv(const
    GLshort *c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glIndexsv

    Parameters
    ----------

    c : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glIndexsv(const GLshort *c)
    c = (ctypes.c_short * len(c))(*c)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glIndexsvEPKs',
        ctypes.addressof(c),
    )

  @overload(int)
  def glIndexs(self, c: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glIndexs(GLshort
    c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glIndexs

    Parameters
    ----------

    c : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glIndexs(GLshort c)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility8glIndexsEs', c,
    )

  @overload(list)
  def glIndexiv(self, c: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glIndexiv(const
    GLint *c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glIndexiv

    Parameters
    ----------

    c : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glIndexiv(const GLint *c)
    c = (ctypes.c_int * len(c))(*c)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glIndexivEPKi',
        ctypes.addressof(c),
    )

  @overload(int)
  def glIndexi(self, c: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glIndexi(GLint c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glIndexi

    Parameters
    ----------

    c : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glIndexi(GLint c)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility8glIndexiEi', c,
    )

  @overload(list)
  def glIndexfv(self, c: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glIndexfv(const
    GLfloat *c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glIndexfv

    Parameters
    ----------

    c : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glIndexfv(const GLfloat *c)
    c = (ctypes.c_float * len(c))(*c)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glIndexfvEPKf',
        ctypes.addressof(c),
    )

  @overload(float)
  def glIndexf(self, c: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glIndexf(GLfloat
    c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glIndexf

    Parameters
    ----------

    c : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glIndexf(GLfloat c)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility8glIndexfEf', c,
    )

  @overload(list)
  def glIndexdv(self, c: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glIndexdv(const
    GLdouble *c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glIndexdv

    Parameters
    ----------

    c : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glIndexdv(const GLdouble *c)
    c = (ctypes.c_double * len(c))(*c)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glIndexdvEPKd',
        ctypes.addressof(c),
    )

  @overload(float)
  def glIndexd(self, c: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glIndexd(GLdouble
    c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glIndexd

    Parameters
    ----------

    c : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glIndexd(GLdouble c)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility8glIndexdEd', c,
    )

  def glEnd(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glEnd()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glEnd
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glEnd()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility5glEndEv',
    )

  @overload(list)
  def glEdgeFlagv(self, flag: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glEdgeFlagv(const
    GLboolean *flag)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    flag : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glEdgeFlagv(const GLboolean
    #      *flag)
    flag = (ctypes.c_ubyte * len(flag))(*flag)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glEdgeFlagvEPKh',
        ctypes.addressof(flag),
    )

  @overload(int)
  def glEdgeFlag(self, flag: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glEdgeFlag(GLboolean
    flag)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glEdgeFlag

    Parameters
    ----------

    flag : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glEdgeFlag(GLboolean flag)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glEdgeFlagEh', flag,
    )

  @overload(list)
  def glColor4usv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor4usv(const
    GLushort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColor4usv(const GLushort
    #      *v)
    v = (ctypes.c_ushort * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glColor4usvEPKt',
        ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glColor4us(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor4us(GLushort
    red, GLushort green, GLushort blue, GLushort alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glColor4us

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
    #  void QOpenGLFunctions_4_5_Compatibility::glColor4us(GLushort red,
    #      GLushort green, GLushort blue, GLushort alpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glColor4usEtttt',
        red, green, blue, alpha,
    )

  @overload(list)
  def glColor4uiv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor4uiv(const
    GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColor4uiv(const GLuint *v)
    v = (ctypes.c_uint * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glColor4uivEPKj',
        ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glColor4ui(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor4ui(GLuint
    red, GLuint green, GLuint blue, GLuint alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glColor4ui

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
    #  void QOpenGLFunctions_4_5_Compatibility::glColor4ui(GLuint red, GLuint
    #      green, GLuint blue, GLuint alpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glColor4uiEjjjj',
        red, green, blue, alpha,
    )

  @overload(list)
  def glColor4ubv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor4ubv(const
    GLubyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColor4ubv(const GLubyte *v)
    v = (ctypes.c_ubyte * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glColor4ubvEPKh',
        ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glColor4ub(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor4ub(GLubyte
    red, GLubyte green, GLubyte blue, GLubyte alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glColor4ub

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
    #  void QOpenGLFunctions_4_5_Compatibility::glColor4ub(GLubyte red,
    #      GLubyte green, GLubyte blue, GLubyte alpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glColor4ubEhhhh',
        red, green, blue, alpha,
    )

  @overload(list)
  def glColor4sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor4sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glColor4sv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColor4sv(const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glColor4svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glColor4s(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor4s(GLshort
    red, GLshort green, GLshort blue, GLshort alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glColor4s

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
    #  void QOpenGLFunctions_4_5_Compatibility::glColor4s(GLshort red,
    #      GLshort green, GLshort blue, GLshort alpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glColor4sEssss',
        red, green, blue, alpha,
    )

  @overload(list)
  def glColor4iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor4iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glColor4iv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColor4iv(const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glColor4ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glColor4i(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor4i(GLint red,
    GLint green, GLint blue, GLint alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glColor4i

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
    #  void QOpenGLFunctions_4_5_Compatibility::glColor4i(GLint red, GLint
    #      green, GLint blue, GLint alpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glColor4iEiiii',
        red, green, blue, alpha,
    )

  @overload(list)
  def glColor4fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor4fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glColor4fv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColor4fv(const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glColor4fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float, float, float)
  def glColor4f(
      self,
      red: float,
      green: float,
      blue: float,
      alpha: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor4f(GLfloat
    red, GLfloat green, GLfloat blue, GLfloat alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glColor4f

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
    #  void QOpenGLFunctions_4_5_Compatibility::glColor4f(GLfloat red,
    #      GLfloat green, GLfloat blue, GLfloat alpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glColor4fEffff',
        red, green, blue, alpha,
    )

  @overload(list)
  def glColor4dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor4dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glColor4dv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColor4dv(const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glColor4dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float, float, float)
  def glColor4d(
      self,
      red: float,
      green: float,
      blue: float,
      alpha: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor4d(GLdouble
    red, GLdouble green, GLdouble blue, GLdouble alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glColor4d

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
    #  void QOpenGLFunctions_4_5_Compatibility::glColor4d(GLdouble red,
    #      GLdouble green, GLdouble blue, GLdouble alpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glColor4dEdddd',
        red, green, blue, alpha,
    )

  @overload(list)
  def glColor4bv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor4bv(const
    GLbyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glColor4bv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColor4bv(const GLbyte *v)
    v = (ctypes.c_byte * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glColor4bvEPKa',
        ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glColor4b(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor4b(GLbyte
    red, GLbyte green, GLbyte blue, GLbyte alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glColor4b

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
    #  void QOpenGLFunctions_4_5_Compatibility::glColor4b(GLbyte red, GLbyte
    #      green, GLbyte blue, GLbyte alpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glColor4bEaaaa',
        red, green, blue, alpha,
    )

  @overload(list)
  def glColor3usv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor3usv(const
    GLushort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColor3usv(const GLushort
    #      *v)
    v = (ctypes.c_ushort * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glColor3usvEPKt',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glColor3us(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor3us(GLushort
    red, GLushort green, GLushort blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glColor3us

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColor3us(GLushort red,
    #      GLushort green, GLushort blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glColor3usEttt',
        red, green, blue,
    )

  @overload(list)
  def glColor3uiv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor3uiv(const
    GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColor3uiv(const GLuint *v)
    v = (ctypes.c_uint * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glColor3uivEPKj',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glColor3ui(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor3ui(GLuint
    red, GLuint green, GLuint blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glColor3ui

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColor3ui(GLuint red, GLuint
    #      green, GLuint blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glColor3uiEjjj',
        red, green, blue,
    )

  @overload(list)
  def glColor3ubv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor3ubv(const
    GLubyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColor3ubv(const GLubyte *v)
    v = (ctypes.c_ubyte * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glColor3ubvEPKh',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glColor3ub(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor3ub(GLubyte
    red, GLubyte green, GLubyte blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glColor3ub

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColor3ub(GLubyte red,
    #      GLubyte green, GLubyte blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glColor3ubEhhh',
        red, green, blue,
    )

  @overload(list)
  def glColor3sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor3sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glColor3sv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColor3sv(const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glColor3svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glColor3s(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor3s(GLshort
    red, GLshort green, GLshort blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glColor3s

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColor3s(GLshort red,
    #      GLshort green, GLshort blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glColor3sEsss',
        red, green, blue,
    )

  @overload(list)
  def glColor3iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor3iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glColor3iv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColor3iv(const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glColor3ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glColor3i(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor3i(GLint red,
    GLint green, GLint blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glColor3i

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColor3i(GLint red, GLint
    #      green, GLint blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glColor3iEiii',
        red, green, blue,
    )

  @overload(list)
  def glColor3fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor3fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glColor3fv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColor3fv(const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glColor3fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float, float)
  def glColor3f(self, red: float, green: float, blue: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor3f(GLfloat
    red, GLfloat green, GLfloat blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glColor3f

    Parameters
    ----------

    red : float
      Passed on as it is.

    green : float
      Passed on as it is.

    blue : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColor3f(GLfloat red,
    #      GLfloat green, GLfloat blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glColor3fEfff',
        red, green, blue,
    )

  @overload(list)
  def glColor3dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor3dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glColor3dv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColor3dv(const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glColor3dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float, float)
  def glColor3d(self, red: float, green: float, blue: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor3d(GLdouble
    red, GLdouble green, GLdouble blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glColor3d

    Parameters
    ----------

    red : float
      Passed on as it is.

    green : float
      Passed on as it is.

    blue : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColor3d(GLdouble red,
    #      GLdouble green, GLdouble blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glColor3dEddd',
        red, green, blue,
    )

  @overload(list)
  def glColor3bv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor3bv(const
    GLbyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glColor3bv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColor3bv(const GLbyte *v)
    v = (ctypes.c_byte * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glColor3bvEPKa',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glColor3b(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColor3b(GLbyte
    red, GLbyte green, GLbyte blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glColor3b

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColor3b(GLbyte red, GLbyte
    #      green, GLbyte blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glColor3bEaaa',
        red, green, blue,
    )

  @overload(int, int, float, float, float, float, list)
  def glBitmap(
      self,
      width: int,
      height: int,
      xorig: float,
      yorig: float,
      xmove: float,
      ymove: float,
      bitmap: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glBitmap(GLsizei
    width, GLsizei height, GLfloat xorig, GLfloat yorig, GLfloat xmove,
    GLfloat ymove, const GLubyte *bitmap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glBitmap

    Parameters
    ----------

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    xorig : float
      Passed on as it is.

    yorig : float
      Passed on as it is.

    xmove : float
      Passed on as it is.

    ymove : float
      Passed on as it is.

    bitmap : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glBitmap(GLsizei width,
    #      GLsizei height, GLfloat xorig, GLfloat yorig, GLfloat xmove,
    #      GLfloat ymove, const GLubyte *bitmap)
    bitmap = (ctypes.c_ubyte * len(bitmap))(*bitmap)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility8glBitmapEiiffffPKh',
        width, height, xorig, yorig, xmove, ymove, ctypes.addressof(bitmap),
    )

  @overload(int)
  def glBegin(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glBegin(GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glBegin

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glBegin(GLenum mode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility7glBeginEj', mode,
    )

  @overload(int)
  def glListBase(self, base: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glListBase(GLuint
    base)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glListBase

    Parameters
    ----------

    base : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glListBase(GLuint base)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glListBaseEj', base,
    )

  @overload(int)
  def glGenLists(self, range: int) -> int:
    """
    Calls Qt's 'GLuint QOpenGLFunctions_4_5_Compatibility::glGenLists(GLsizei
    range)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glGenLists

    Parameters
    ----------

    range : int
      Passed on as it is.
    """
    #  GLuint QOpenGLFunctions_4_5_Compatibility::glGenLists(GLsizei range)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glGenListsEi', range,
    )

  @overload(int, int)
  def glDeleteLists(self, list: int, range: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glDeleteLists(GLuint
    list, GLsizei range)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    list : int
      Passed on as it is.

    range : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDeleteLists(GLuint list,
    #      GLsizei range)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glDeleteListsEji',
        list, range,
    )

  @overload(int)
  def glCallList(self, list: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glCallList(GLuint
    list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glCallList

    Parameters
    ----------

    list : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glCallList(GLuint list)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glCallListEj', list,
    )

  def glEndList(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glEndList()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glEndList
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glEndList()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glEndListEv',
    )

  @overload(int, int)
  def glNewList(self, list: int, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glNewList(GLuint
    list, GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glNewList

    Parameters
    ----------

    list : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glNewList(GLuint list, GLenum
    #      mode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glNewListEjj',
        list, mode,
    )

  @overload(int)
  def glPushClientAttrib(self, mask: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glPushClientAttrib(GLbitfield mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPushClientAttrib(GLbitfield
    #      mask)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glPushClientAttribE'
        'j',
        mask,
    )

  def glPopClientAttrib(self) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glPopClientAttrib()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPopClientAttrib()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glPopClientAttribEv',
    )

  @overload(list)
  def glIndexubv(self, c: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glIndexubv(const
    GLubyte *c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glIndexubv

    Parameters
    ----------

    c : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glIndexubv(const GLubyte *c)
    c = (ctypes.c_ubyte * len(c))(*c)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility10glIndexubvEPKh',
        ctypes.addressof(c),
    )

  @overload(int)
  def glIndexub(self, c: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glIndexub(GLubyte
    c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glIndexub

    Parameters
    ----------

    c : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glIndexub(GLubyte c)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility9glIndexubEh', c,
    )

  @overload(int, list, list)
  def glPrioritizeTextures(
      self,
      n: int,
      textures: list,
      priorities: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glPrioritizeTextures(GLsizei n, const
    GLuint *textures, const GLfloat *priorities)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    textures : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.

    priorities : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glPrioritizeTextures(GLsizei
    #      n, const GLuint *textures, const GLfloat *priorities)
    textures = (ctypes.c_uint * len(textures))(*textures)
    priorities = (ctypes.c_float * len(priorities))(*priorities)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glPrioritizeTexture'
        'sEiPKjPKf',
        n, ctypes.addressof(textures), ctypes.addressof(priorities),
    )

  @overload(int, list)
  def glAreTexturesResident(self, n: int, textures: list) -> Tuple[int, int]:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_5_Compatibility::glAreTexturesResident(GLsizei n,
    const GLuint *textures, GLboolean *residences)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    textures : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.

    Returns
    -------

    Tuple[int, int]
      What Qt gave back. Then what Qt left in 'residences'.
    """
    #  GLboolean
    #      QOpenGLFunctions_4_5_Compatibility::glAreTexturesResident(GLsizei
    #      n, const GLuint *textures, GLboolean *residences)
    textures = (ctypes.c_uint * len(textures))(*textures)
    residences = ctypes.c_ubyte()
    given = self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility21glAreTexturesReside'
        'ntEiPKjPh',
        n, ctypes.addressof(textures), ctypes.addressof(residences),
    )
    return given, residences.value

  @overload(int)
  def glEnableClientState(self, array: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glEnableClientState(GLenum array)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    array : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glEnableClientState(GLenum
    #      array)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glEnableClientState'
        'Ej',
        array,
    )

  @overload(int)
  def glDisableClientState(self, array: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDisableClientState(GLenum array)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    array : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glDisableClientState(GLenum
    #      array)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glDisableClientStat'
        'eEj',
        array,
    )

  @overload(int)
  def glArrayElement(self, i: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glArrayElement(GLint
    i)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glArrayElement(GLint i)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glArrayElementEi', i,
    )

  @overload(int, int, list)
  def glColorTableParameterfv(
      self,
      target: int,
      pname: int,
      params: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glColorTableParameterfv(GLenum
    target, GLenum pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glColorTableParameterfv(GLenum
    #      target, GLenum pname, const GLfloat *params)
    params = (ctypes.c_float * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glColorTableParamet'
        'erfvEjjPKf',
        target, pname, ctypes.addressof(params),
    )

  @overload(int, int, list)
  def glColorTableParameteriv(
      self,
      target: int,
      pname: int,
      params: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glColorTableParameteriv(GLenum
    target, GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glColorTableParameteriv(GLenum
    #      target, GLenum pname, const GLint *params)
    params = (ctypes.c_int * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glColorTableParamet'
        'erivEjjPKi',
        target, pname, ctypes.addressof(params),
    )

  @overload(int, int, int, int, int)
  def glCopyColorTable(
      self,
      target: int,
      internalformat: int,
      x: int,
      y: int,
      width: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCopyColorTable(GLenum target,
    GLenum internalformat, GLint x, GLint y, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    width : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glCopyColorTable(GLenum
    #      target, GLenum internalformat, GLint x, GLint y, GLsizei width)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glCopyColorTableEjj'
        'iii',
        target, internalformat, x, y, width,
    )

  @overload(int, int)
  def glGetColorTableParameterfv(self, target: int, pname: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetColorTableParameterfv(GLenum
    target, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetColorTableParameterfv(
    #      GLenum target, GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility26glGetColorTablePara'
        'meterfvEjjPf',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetColorTableParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetColorTableParameteriv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetColorTableParameteriv(
    #      GLenum target, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility26glGetColorTablePara'
        'meterivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int, int, int)
  def glCopyColorSubTable(
      self,
      target: int,
      start: int,
      x: int,
      y: int,
      width: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCopyColorSubTable(GLenum target,
    GLsizei start, GLint x, GLint y, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    start : int
      Passed on as it is.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    width : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glCopyColorSubTable(GLenum
    #      target, GLsizei start, GLint x, GLint y, GLsizei width)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glCopyColorSubTable'
        'Ejiiii',
        target, start, x, y, width,
    )

  @overload(int, int, float)
  def glConvolutionParameterf(
      self,
      target: int,
      pname: int,
      params: float,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glConvolutionParameterf(GLenum
    target, GLenum pname, GLfloat params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : float
      Passed on as it is.
    """
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glConvolutionParameterf(GLenum
    #      target, GLenum pname, GLfloat params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glConvolutionParame'
        'terfEjjf',
        target, pname, params,
    )

  @overload(int, int, list)
  def glConvolutionParameterfv(
      self,
      target: int,
      pname: int,
      params: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glConvolutionParameterfv(GLenum
    target, GLenum pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glConvolutionParameterfv(
    #      GLenum target, GLenum pname, const GLfloat *params)
    params = (ctypes.c_float * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility24glConvolutionParame'
        'terfvEjjPKf',
        target, pname, ctypes.addressof(params),
    )

  @overload(int, int, int)
  def glConvolutionParameteri(
      self,
      target: int,
      pname: int,
      params: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glConvolutionParameteri(GLenum
    target, GLenum pname, GLint params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : int
      Passed on as it is.
    """
    #  void
    #      QOpenGLFunctions_4_5_Compatibility::glConvolutionParameteri(GLenum
    #      target, GLenum pname, GLint params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility23glConvolutionParame'
        'teriEjji',
        target, pname, params,
    )

  @overload(int, int, list)
  def glConvolutionParameteriv(
      self,
      target: int,
      pname: int,
      params: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glConvolutionParameteriv(GLenum
    target, GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glConvolutionParameteriv(
    #      GLenum target, GLenum pname, const GLint *params)
    params = (ctypes.c_int * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility24glConvolutionParame'
        'terivEjjPKi',
        target, pname, ctypes.addressof(params),
    )

  @overload(int, int, int, int, int)
  def glCopyConvolutionFilter1D(
      self,
      target: int,
      internalformat: int,
      x: int,
      y: int,
      width: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCopyConvolutionFilter1D(GLenum
    target, GLenum internalformat, GLint x, GLint y, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    width : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glCopyConvolutionFilter1D(
    #      GLenum target, GLenum internalformat, GLint x, GLint y, GLsizei
    #      width)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glCopyConvolutionFi'
        'lter1DEjjiii',
        target, internalformat, x, y, width,
    )

  @overload(int, int, int, int, int, int)
  def glCopyConvolutionFilter2D(
      self,
      target: int,
      internalformat: int,
      x: int,
      y: int,
      width: int,
      height: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCopyConvolutionFilter2D(GLenum
    target, GLenum internalformat, GLint x, GLint y, GLsizei width, GLsizei
    height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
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
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glCopyConvolutionFilter2D(
    #      GLenum target, GLenum internalformat, GLint x, GLint y, GLsizei
    #      width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glCopyConvolutionFi'
        'lter2DEjjiiii',
        target, internalformat, x, y, width, height,
    )

  @overload(int, int)
  def glGetConvolutionParameterfv(self, target: int, pname: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetConvolutionParameterfv(GLenum
    target, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetConvolutionParameterfv(
    #      GLenum target, GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility27glGetConvolutionPar'
        'ameterfvEjjPf',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetConvolutionParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetConvolutionParameteriv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetConvolutionParameteriv(
    #      GLenum target, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility27glGetConvolutionPar'
        'ameterivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetHistogramParameterfv(self, target: int, pname: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetHistogramParameterfv(GLenum
    target, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetHistogramParameterfv(
    #      GLenum target, GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glGetHistogramParam'
        'eterfvEjjPf',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetHistogramParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetHistogramParameteriv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetHistogramParameteriv(
    #      GLenum target, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility25glGetHistogramParam'
        'eterivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetMinmaxParameterfv(self, target: int, pname: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetMinmaxParameterfv(GLenum target,
    GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetMinmaxParameterfv(GLenum
    #      target, GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility22glGetMinmaxParamete'
        'rfvEjjPf',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetMinmaxParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetMinmaxParameteriv(GLenum target,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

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
    #  void QOpenGLFunctions_4_5_Compatibility::glGetMinmaxParameteriv(GLenum
    #      target, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility22glGetMinmaxParamete'
        'rivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int, int)
  def glHistogram(
      self,
      target: int,
      width: int,
      internalformat: int,
      sink: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glHistogram(GLenum
    target, GLsizei width, GLenum internalformat, GLboolean sink)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    width : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    sink : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glHistogram(GLenum target,
    #      GLsizei width, GLenum internalformat, GLboolean sink)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glHistogramEjijh',
        target, width, internalformat, sink,
    )

  @overload(int, int, int)
  def glMinmax(self, target: int, internalformat: int, sink: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glMinmax(GLenum
    target, GLenum internalformat, GLboolean sink)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html#glMinmax

    Parameters
    ----------

    target : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    sink : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMinmax(GLenum target,
    #      GLenum internalformat, GLboolean sink)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility8glMinmaxEjjh',
        target, internalformat, sink,
    )

  @overload(int)
  def glResetHistogram(self, target: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glResetHistogram(GLenum target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glResetHistogram(GLenum
    #      target)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glResetHistogramEj',
        target,
    )

  @overload(int)
  def glResetMinmax(self, target: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glResetMinmax(GLenum
    target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glResetMinmax(GLenum target)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glResetMinmaxEj',
        target,
    )

  @overload(list)
  def glMultTransposeMatrixd(self, m: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultTransposeMatrixd(const GLdouble
    *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    m : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultTransposeMatrixd(const
    #      GLdouble *m)
    m = (ctypes.c_double * len(m))(*m)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility22glMultTransposeMatr'
        'ixdEPKd',
        ctypes.addressof(m),
    )

  @overload(list)
  def glMultTransposeMatrixf(self, m: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultTransposeMatrixf(const GLfloat
    *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    m : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultTransposeMatrixf(const
    #      GLfloat *m)
    m = (ctypes.c_float * len(m))(*m)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility22glMultTransposeMatr'
        'ixfEPKf',
        ctypes.addressof(m),
    )

  @overload(list)
  def glLoadTransposeMatrixd(self, m: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glLoadTransposeMatrixd(const GLdouble
    *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    m : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glLoadTransposeMatrixd(const
    #      GLdouble *m)
    m = (ctypes.c_double * len(m))(*m)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility22glLoadTransposeMatr'
        'ixdEPKd',
        ctypes.addressof(m),
    )

  @overload(list)
  def glLoadTransposeMatrixf(self, m: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glLoadTransposeMatrixf(const GLfloat
    *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    m : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glLoadTransposeMatrixf(const
    #      GLfloat *m)
    m = (ctypes.c_float * len(m))(*m)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility22glLoadTransposeMatr'
        'ixfEPKf',
        ctypes.addressof(m),
    )

  @overload(int, list)
  def glMultiTexCoord4sv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord4sv(GLenum target,
    const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord4sv(GLenum
    #      target, const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glMultiTexCoord4svE'
        'jPKs',
        target, ctypes.addressof(v),
    )

  @overload(int, int, int, int, int)
  def glMultiTexCoord4s(
      self,
      target: int,
      s: int,
      t: int,
      r: int,
      q: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord4s(GLenum target,
    GLshort s, GLshort t, GLshort r, GLshort q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.

    r : int
      Passed on as it is.

    q : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord4s(GLenum
    #      target, GLshort s, GLshort t, GLshort r, GLshort q)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glMultiTexCoord4sEj'
        'ssss',
        target, s, t, r, q,
    )

  @overload(int, list)
  def glMultiTexCoord4iv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord4iv(GLenum target,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord4iv(GLenum
    #      target, const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glMultiTexCoord4ivE'
        'jPKi',
        target, ctypes.addressof(v),
    )

  @overload(int, int, int, int, int)
  def glMultiTexCoord4i(
      self,
      target: int,
      s: int,
      t: int,
      r: int,
      q: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord4i(GLenum target,
    GLint s, GLint t, GLint r, GLint q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.

    r : int
      Passed on as it is.

    q : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord4i(GLenum
    #      target, GLint s, GLint t, GLint r, GLint q)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glMultiTexCoord4iEj'
        'iiii',
        target, s, t, r, q,
    )

  @overload(int, list)
  def glMultiTexCoord4fv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord4fv(GLenum target,
    const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord4fv(GLenum
    #      target, const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glMultiTexCoord4fvE'
        'jPKf',
        target, ctypes.addressof(v),
    )

  @overload(int, float, float, float, float)
  def glMultiTexCoord4f(
      self,
      target: int,
      s: float,
      t: float,
      r: float,
      q: float,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord4f(GLenum target,
    GLfloat s, GLfloat t, GLfloat r, GLfloat q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.

    r : float
      Passed on as it is.

    q : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord4f(GLenum
    #      target, GLfloat s, GLfloat t, GLfloat r, GLfloat q)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glMultiTexCoord4fEj'
        'ffff',
        target, s, t, r, q,
    )

  @overload(int, list)
  def glMultiTexCoord4dv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord4dv(GLenum target,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord4dv(GLenum
    #      target, const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glMultiTexCoord4dvE'
        'jPKd',
        target, ctypes.addressof(v),
    )

  @overload(int, float, float, float, float)
  def glMultiTexCoord4d(
      self,
      target: int,
      s: float,
      t: float,
      r: float,
      q: float,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord4d(GLenum target,
    GLdouble s, GLdouble t, GLdouble r, GLdouble q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.

    r : float
      Passed on as it is.

    q : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord4d(GLenum
    #      target, GLdouble s, GLdouble t, GLdouble r, GLdouble q)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glMultiTexCoord4dEj'
        'dddd',
        target, s, t, r, q,
    )

  @overload(int, list)
  def glMultiTexCoord3sv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord3sv(GLenum target,
    const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord3sv(GLenum
    #      target, const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glMultiTexCoord3svE'
        'jPKs',
        target, ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glMultiTexCoord3s(self, target: int, s: int, t: int, r: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord3s(GLenum target,
    GLshort s, GLshort t, GLshort r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.

    r : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord3s(GLenum
    #      target, GLshort s, GLshort t, GLshort r)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glMultiTexCoord3sEj'
        'sss',
        target, s, t, r,
    )

  @overload(int, list)
  def glMultiTexCoord3iv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord3iv(GLenum target,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord3iv(GLenum
    #      target, const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glMultiTexCoord3ivE'
        'jPKi',
        target, ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glMultiTexCoord3i(self, target: int, s: int, t: int, r: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord3i(GLenum target,
    GLint s, GLint t, GLint r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.

    r : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord3i(GLenum
    #      target, GLint s, GLint t, GLint r)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glMultiTexCoord3iEj'
        'iii',
        target, s, t, r,
    )

  @overload(int, list)
  def glMultiTexCoord3fv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord3fv(GLenum target,
    const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord3fv(GLenum
    #      target, const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glMultiTexCoord3fvE'
        'jPKf',
        target, ctypes.addressof(v),
    )

  @overload(int, float, float, float)
  def glMultiTexCoord3f(
      self,
      target: int,
      s: float,
      t: float,
      r: float,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord3f(GLenum target,
    GLfloat s, GLfloat t, GLfloat r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.

    r : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord3f(GLenum
    #      target, GLfloat s, GLfloat t, GLfloat r)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glMultiTexCoord3fEj'
        'fff',
        target, s, t, r,
    )

  @overload(int, list)
  def glMultiTexCoord3dv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord3dv(GLenum target,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord3dv(GLenum
    #      target, const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glMultiTexCoord3dvE'
        'jPKd',
        target, ctypes.addressof(v),
    )

  @overload(int, float, float, float)
  def glMultiTexCoord3d(
      self,
      target: int,
      s: float,
      t: float,
      r: float,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord3d(GLenum target,
    GLdouble s, GLdouble t, GLdouble r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.

    r : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord3d(GLenum
    #      target, GLdouble s, GLdouble t, GLdouble r)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glMultiTexCoord3dEj'
        'ddd',
        target, s, t, r,
    )

  @overload(int, list)
  def glMultiTexCoord2sv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord2sv(GLenum target,
    const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord2sv(GLenum
    #      target, const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glMultiTexCoord2svE'
        'jPKs',
        target, ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glMultiTexCoord2s(self, target: int, s: int, t: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord2s(GLenum target,
    GLshort s, GLshort t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord2s(GLenum
    #      target, GLshort s, GLshort t)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glMultiTexCoord2sEj'
        'ss',
        target, s, t,
    )

  @overload(int, list)
  def glMultiTexCoord2iv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord2iv(GLenum target,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord2iv(GLenum
    #      target, const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glMultiTexCoord2ivE'
        'jPKi',
        target, ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glMultiTexCoord2i(self, target: int, s: int, t: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord2i(GLenum target,
    GLint s, GLint t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord2i(GLenum
    #      target, GLint s, GLint t)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glMultiTexCoord2iEj'
        'ii',
        target, s, t,
    )

  @overload(int, list)
  def glMultiTexCoord2fv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord2fv(GLenum target,
    const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord2fv(GLenum
    #      target, const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glMultiTexCoord2fvE'
        'jPKf',
        target, ctypes.addressof(v),
    )

  @overload(int, float, float)
  def glMultiTexCoord2f(self, target: int, s: float, t: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord2f(GLenum target,
    GLfloat s, GLfloat t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord2f(GLenum
    #      target, GLfloat s, GLfloat t)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glMultiTexCoord2fEj'
        'ff',
        target, s, t,
    )

  @overload(int, list)
  def glMultiTexCoord2dv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord2dv(GLenum target,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord2dv(GLenum
    #      target, const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glMultiTexCoord2dvE'
        'jPKd',
        target, ctypes.addressof(v),
    )

  @overload(int, float, float)
  def glMultiTexCoord2d(self, target: int, s: float, t: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord2d(GLenum target,
    GLdouble s, GLdouble t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord2d(GLenum
    #      target, GLdouble s, GLdouble t)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glMultiTexCoord2dEj'
        'dd',
        target, s, t,
    )

  @overload(int, list)
  def glMultiTexCoord1sv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord1sv(GLenum target,
    const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord1sv(GLenum
    #      target, const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glMultiTexCoord1svE'
        'jPKs',
        target, ctypes.addressof(v),
    )

  @overload(int, int)
  def glMultiTexCoord1s(self, target: int, s: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord1s(GLenum target,
    GLshort s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord1s(GLenum
    #      target, GLshort s)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glMultiTexCoord1sEj'
        's',
        target, s,
    )

  @overload(int, list)
  def glMultiTexCoord1iv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord1iv(GLenum target,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord1iv(GLenum
    #      target, const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glMultiTexCoord1ivE'
        'jPKi',
        target, ctypes.addressof(v),
    )

  @overload(int, int)
  def glMultiTexCoord1i(self, target: int, s: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord1i(GLenum target,
    GLint s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord1i(GLenum
    #      target, GLint s)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glMultiTexCoord1iEj'
        'i',
        target, s,
    )

  @overload(int, list)
  def glMultiTexCoord1fv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord1fv(GLenum target,
    const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord1fv(GLenum
    #      target, const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glMultiTexCoord1fvE'
        'jPKf',
        target, ctypes.addressof(v),
    )

  @overload(int, float)
  def glMultiTexCoord1f(self, target: int, s: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord1f(GLenum target,
    GLfloat s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord1f(GLenum
    #      target, GLfloat s)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glMultiTexCoord1fEj'
        'f',
        target, s,
    )

  @overload(int, list)
  def glMultiTexCoord1dv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord1dv(GLenum target,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord1dv(GLenum
    #      target, const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glMultiTexCoord1dvE'
        'jPKd',
        target, ctypes.addressof(v),
    )

  @overload(int, float)
  def glMultiTexCoord1d(self, target: int, s: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord1d(GLenum target,
    GLdouble s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoord1d(GLenum
    #      target, GLdouble s)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glMultiTexCoord1dEj'
        'd',
        target, s,
    )

  @overload(int)
  def glClientActiveTexture(self, texture: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glClientActiveTexture(GLenum
    texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glClientActiveTexture(GLenum
    #      texture)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility21glClientActiveTextu'
        'reEj',
        texture,
    )

  @overload(list)
  def glWindowPos3sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glWindowPos3sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glWindowPos3sv(const GLshort
    #      *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glWindowPos3svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glWindowPos3s(self, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glWindowPos3s(GLshort x, GLshort y,
    GLshort z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glWindowPos3s(GLshort x,
    #      GLshort y, GLshort z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glWindowPos3sEsss',
        x, y, z,
    )

  @overload(list)
  def glWindowPos3iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glWindowPos3iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glWindowPos3iv(const GLint
    #      *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glWindowPos3ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glWindowPos3i(self, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glWindowPos3i(GLint
    x, GLint y, GLint z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glWindowPos3i(GLint x, GLint
    #      y, GLint z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glWindowPos3iEiii',
        x, y, z,
    )

  @overload(list)
  def glWindowPos3fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glWindowPos3fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glWindowPos3fv(const GLfloat
    #      *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glWindowPos3fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float, float)
  def glWindowPos3f(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glWindowPos3f(GLfloat x, GLfloat y,
    GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glWindowPos3f(GLfloat x,
    #      GLfloat y, GLfloat z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glWindowPos3fEfff',
        x, y, z,
    )

  @overload(list)
  def glWindowPos3dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glWindowPos3dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glWindowPos3dv(const GLdouble
    #      *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glWindowPos3dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float, float)
  def glWindowPos3d(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glWindowPos3d(GLdouble x, GLdouble y,
    GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glWindowPos3d(GLdouble x,
    #      GLdouble y, GLdouble z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glWindowPos3dEddd',
        x, y, z,
    )

  @overload(list)
  def glWindowPos2sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glWindowPos2sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glWindowPos2sv(const GLshort
    #      *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glWindowPos2svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int)
  def glWindowPos2s(self, x: int, y: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glWindowPos2s(GLshort x, GLshort y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glWindowPos2s(GLshort x,
    #      GLshort y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glWindowPos2sEss',
        x, y,
    )

  @overload(list)
  def glWindowPos2iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glWindowPos2iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glWindowPos2iv(const GLint
    #      *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glWindowPos2ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int)
  def glWindowPos2i(self, x: int, y: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glWindowPos2i(GLint
    x, GLint y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glWindowPos2i(GLint x, GLint
    #      y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glWindowPos2iEii',
        x, y,
    )

  @overload(list)
  def glWindowPos2fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glWindowPos2fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glWindowPos2fv(const GLfloat
    #      *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glWindowPos2fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float)
  def glWindowPos2f(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glWindowPos2f(GLfloat x, GLfloat y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glWindowPos2f(GLfloat x,
    #      GLfloat y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glWindowPos2fEff',
        x, y,
    )

  @overload(list)
  def glWindowPos2dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glWindowPos2dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glWindowPos2dv(const GLdouble
    #      *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glWindowPos2dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float)
  def glWindowPos2d(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glWindowPos2d(GLdouble x, GLdouble
    y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glWindowPos2d(GLdouble x,
    #      GLdouble y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glWindowPos2dEdd',
        x, y,
    )

  @overload(list)
  def glSecondaryColor3usv(self, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3usv(const GLushort
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3usv(const
    #      GLushort *v)
    v = (ctypes.c_ushort * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glSecondaryColor3us'
        'vEPKt',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glSecondaryColor3us(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3us(GLushort red,
    GLushort green, GLushort blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3us(GLushort
    #      red, GLushort green, GLushort blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glSecondaryColor3us'
        'Ettt',
        red, green, blue,
    )

  @overload(list)
  def glSecondaryColor3uiv(self, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3uiv(const GLuint
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3uiv(const
    #      GLuint *v)
    v = (ctypes.c_uint * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glSecondaryColor3ui'
        'vEPKj',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glSecondaryColor3ui(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3ui(GLuint red,
    GLuint green, GLuint blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3ui(GLuint
    #      red, GLuint green, GLuint blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glSecondaryColor3ui'
        'Ejjj',
        red, green, blue,
    )

  @overload(list)
  def glSecondaryColor3ubv(self, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3ubv(const GLubyte
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3ubv(const
    #      GLubyte *v)
    v = (ctypes.c_ubyte * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glSecondaryColor3ub'
        'vEPKh',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glSecondaryColor3ub(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3ub(GLubyte red,
    GLubyte green, GLubyte blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3ub(GLubyte
    #      red, GLubyte green, GLubyte blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glSecondaryColor3ub'
        'Ehhh',
        red, green, blue,
    )

  @overload(list)
  def glSecondaryColor3sv(self, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3sv(const GLshort
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3sv(const
    #      GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glSecondaryColor3sv'
        'EPKs',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glSecondaryColor3s(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3s(GLshort red,
    GLshort green, GLshort blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3s(GLshort
    #      red, GLshort green, GLshort blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glSecondaryColor3sE'
        'sss',
        red, green, blue,
    )

  @overload(list)
  def glSecondaryColor3iv(self, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3iv(const
    #      GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glSecondaryColor3iv'
        'EPKi',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glSecondaryColor3i(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3i(GLint red, GLint
    green, GLint blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3i(GLint red,
    #      GLint green, GLint blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glSecondaryColor3iE'
        'iii',
        red, green, blue,
    )

  @overload(list)
  def glSecondaryColor3fv(self, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3fv(const GLfloat
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3fv(const
    #      GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glSecondaryColor3fv'
        'EPKf',
        ctypes.addressof(v),
    )

  @overload(float, float, float)
  def glSecondaryColor3f(
      self,
      red: float,
      green: float,
      blue: float,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3f(GLfloat red,
    GLfloat green, GLfloat blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    red : float
      Passed on as it is.

    green : float
      Passed on as it is.

    blue : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3f(GLfloat
    #      red, GLfloat green, GLfloat blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glSecondaryColor3fE'
        'fff',
        red, green, blue,
    )

  @overload(list)
  def glSecondaryColor3dv(self, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3dv(const GLdouble
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3dv(const
    #      GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glSecondaryColor3dv'
        'EPKd',
        ctypes.addressof(v),
    )

  @overload(float, float, float)
  def glSecondaryColor3d(
      self,
      red: float,
      green: float,
      blue: float,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3d(GLdouble red,
    GLdouble green, GLdouble blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    red : float
      Passed on as it is.

    green : float
      Passed on as it is.

    blue : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3d(GLdouble
    #      red, GLdouble green, GLdouble blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glSecondaryColor3dE'
        'ddd',
        red, green, blue,
    )

  @overload(list)
  def glSecondaryColor3bv(self, v: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3bv(const GLbyte
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3bv(const
    #      GLbyte *v)
    v = (ctypes.c_byte * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glSecondaryColor3bv'
        'EPKa',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glSecondaryColor3b(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3b(GLbyte red, GLbyte
    green, GLbyte blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glSecondaryColor3b(GLbyte
    #      red, GLbyte green, GLbyte blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility18glSecondaryColor3bE'
        'aaa',
        red, green, blue,
    )

  @overload(list)
  def glFogCoorddv(self, coord: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glFogCoorddv(const
    GLdouble *coord)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    coord : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glFogCoorddv(const GLdouble
    #      *coord)
    coord = (ctypes.c_double * len(coord))(*coord)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glFogCoorddvEPKd',
        ctypes.addressof(coord),
    )

  @overload(float)
  def glFogCoordd(self, coord: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glFogCoordd(GLdouble
    coord)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    coord : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glFogCoordd(GLdouble coord)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glFogCoorddEd',
        coord,
    )

  @overload(list)
  def glFogCoordfv(self, coord: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glFogCoordfv(const
    GLfloat *coord)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    coord : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glFogCoordfv(const GLfloat
    #      *coord)
    coord = (ctypes.c_float * len(coord))(*coord)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glFogCoordfvEPKf',
        ctypes.addressof(coord),
    )

  @overload(float)
  def glFogCoordf(self, coord: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glFogCoordf(GLfloat
    coord)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    coord : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glFogCoordf(GLfloat coord)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glFogCoordfEf',
        coord,
    )

  @overload(int, list)
  def glSecondaryColorP3uiv(self, type: int, color: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSecondaryColorP3uiv(GLenum type,
    const GLuint *color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    color : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glSecondaryColorP3uiv(GLenum
    #      type, const GLuint *color)
    color = (ctypes.c_uint * len(color))(*color)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility21glSecondaryColorP3u'
        'ivEjPKj',
        type, ctypes.addressof(color),
    )

  @overload(int, int)
  def glSecondaryColorP3ui(self, type: int, color: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSecondaryColorP3ui(GLenum type,
    GLuint color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    color : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glSecondaryColorP3ui(GLenum
    #      type, GLuint color)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glSecondaryColorP3u'
        'iEjj',
        type, color,
    )

  @overload(int, list)
  def glColorP4uiv(self, type: int, color: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColorP4uiv(GLenum
    type, const GLuint *color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    color : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColorP4uiv(GLenum type,
    #      const GLuint *color)
    color = (ctypes.c_uint * len(color))(*color)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glColorP4uivEjPKj',
        type, ctypes.addressof(color),
    )

  @overload(int, int)
  def glColorP4ui(self, type: int, color: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColorP4ui(GLenum
    type, GLuint color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    color : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColorP4ui(GLenum type,
    #      GLuint color)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glColorP4uiEjj',
        type, color,
    )

  @overload(int, list)
  def glColorP3uiv(self, type: int, color: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColorP3uiv(GLenum
    type, const GLuint *color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    color : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColorP3uiv(GLenum type,
    #      const GLuint *color)
    color = (ctypes.c_uint * len(color))(*color)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glColorP3uivEjPKj',
        type, ctypes.addressof(color),
    )

  @overload(int, int)
  def glColorP3ui(self, type: int, color: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColorP3ui(GLenum
    type, GLuint color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    color : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glColorP3ui(GLenum type,
    #      GLuint color)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glColorP3uiEjj',
        type, color,
    )

  @overload(int, list)
  def glNormalP3uiv(self, type: int, coords: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glNormalP3uiv(GLenum
    type, const GLuint *coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    coords : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glNormalP3uiv(GLenum type,
    #      const GLuint *coords)
    coords = (ctypes.c_uint * len(coords))(*coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glNormalP3uivEjPKj',
        type, ctypes.addressof(coords),
    )

  @overload(int, int)
  def glNormalP3ui(self, type: int, coords: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glNormalP3ui(GLenum
    type, GLuint coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    coords : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glNormalP3ui(GLenum type,
    #      GLuint coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glNormalP3uiEjj',
        type, coords,
    )

  @overload(int, int, list)
  def glMultiTexCoordP4uiv(
      self,
      texture: int,
      type: int,
      coords: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoordP4uiv(GLenum texture,
    GLenum type, const GLuint *coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    type : int
      Passed on as it is.

    coords : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoordP4uiv(GLenum
    #      texture, GLenum type, const GLuint *coords)
    coords = (ctypes.c_uint * len(coords))(*coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glMultiTexCoordP4ui'
        'vEjjPKj',
        texture, type, ctypes.addressof(coords),
    )

  @overload(int, int, int)
  def glMultiTexCoordP4ui(
      self,
      texture: int,
      type: int,
      coords: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoordP4ui(GLenum texture,
    GLenum type, GLuint coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    type : int
      Passed on as it is.

    coords : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoordP4ui(GLenum
    #      texture, GLenum type, GLuint coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glMultiTexCoordP4ui'
        'Ejjj',
        texture, type, coords,
    )

  @overload(int, int, list)
  def glMultiTexCoordP3uiv(
      self,
      texture: int,
      type: int,
      coords: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoordP3uiv(GLenum texture,
    GLenum type, const GLuint *coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    type : int
      Passed on as it is.

    coords : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoordP3uiv(GLenum
    #      texture, GLenum type, const GLuint *coords)
    coords = (ctypes.c_uint * len(coords))(*coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glMultiTexCoordP3ui'
        'vEjjPKj',
        texture, type, ctypes.addressof(coords),
    )

  @overload(int, int, int)
  def glMultiTexCoordP3ui(
      self,
      texture: int,
      type: int,
      coords: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoordP3ui(GLenum texture,
    GLenum type, GLuint coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    type : int
      Passed on as it is.

    coords : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoordP3ui(GLenum
    #      texture, GLenum type, GLuint coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glMultiTexCoordP3ui'
        'Ejjj',
        texture, type, coords,
    )

  @overload(int, int, list)
  def glMultiTexCoordP2uiv(
      self,
      texture: int,
      type: int,
      coords: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoordP2uiv(GLenum texture,
    GLenum type, const GLuint *coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    type : int
      Passed on as it is.

    coords : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoordP2uiv(GLenum
    #      texture, GLenum type, const GLuint *coords)
    coords = (ctypes.c_uint * len(coords))(*coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glMultiTexCoordP2ui'
        'vEjjPKj',
        texture, type, ctypes.addressof(coords),
    )

  @overload(int, int, int)
  def glMultiTexCoordP2ui(
      self,
      texture: int,
      type: int,
      coords: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoordP2ui(GLenum texture,
    GLenum type, GLuint coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    type : int
      Passed on as it is.

    coords : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoordP2ui(GLenum
    #      texture, GLenum type, GLuint coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glMultiTexCoordP2ui'
        'Ejjj',
        texture, type, coords,
    )

  @overload(int, int, list)
  def glMultiTexCoordP1uiv(
      self,
      texture: int,
      type: int,
      coords: list,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoordP1uiv(GLenum texture,
    GLenum type, const GLuint *coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    type : int
      Passed on as it is.

    coords : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoordP1uiv(GLenum
    #      texture, GLenum type, const GLuint *coords)
    coords = (ctypes.c_uint * len(coords))(*coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glMultiTexCoordP1ui'
        'vEjjPKj',
        texture, type, ctypes.addressof(coords),
    )

  @overload(int, int, int)
  def glMultiTexCoordP1ui(
      self,
      texture: int,
      type: int,
      coords: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiTexCoordP1ui(GLenum texture,
    GLenum type, GLuint coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    type : int
      Passed on as it is.

    coords : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glMultiTexCoordP1ui(GLenum
    #      texture, GLenum type, GLuint coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility19glMultiTexCoordP1ui'
        'Ejjj',
        texture, type, coords,
    )

  @overload(int, list)
  def glTexCoordP4uiv(self, type: int, coords: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTexCoordP4uiv(GLenum type, const
    GLuint *coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    coords : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoordP4uiv(GLenum type,
    #      const GLuint *coords)
    coords = (ctypes.c_uint * len(coords))(*coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glTexCoordP4uivEjPK'
        'j',
        type, ctypes.addressof(coords),
    )

  @overload(int, int)
  def glTexCoordP4ui(self, type: int, coords: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTexCoordP4ui(GLenum type, GLuint
    coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    coords : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoordP4ui(GLenum type,
    #      GLuint coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glTexCoordP4uiEjj',
        type, coords,
    )

  @overload(int, list)
  def glTexCoordP3uiv(self, type: int, coords: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTexCoordP3uiv(GLenum type, const
    GLuint *coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    coords : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoordP3uiv(GLenum type,
    #      const GLuint *coords)
    coords = (ctypes.c_uint * len(coords))(*coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glTexCoordP3uivEjPK'
        'j',
        type, ctypes.addressof(coords),
    )

  @overload(int, int)
  def glTexCoordP3ui(self, type: int, coords: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTexCoordP3ui(GLenum type, GLuint
    coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    coords : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoordP3ui(GLenum type,
    #      GLuint coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glTexCoordP3uiEjj',
        type, coords,
    )

  @overload(int, list)
  def glTexCoordP2uiv(self, type: int, coords: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTexCoordP2uiv(GLenum type, const
    GLuint *coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    coords : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoordP2uiv(GLenum type,
    #      const GLuint *coords)
    coords = (ctypes.c_uint * len(coords))(*coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glTexCoordP2uivEjPK'
        'j',
        type, ctypes.addressof(coords),
    )

  @overload(int, int)
  def glTexCoordP2ui(self, type: int, coords: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTexCoordP2ui(GLenum type, GLuint
    coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    coords : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoordP2ui(GLenum type,
    #      GLuint coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glTexCoordP2uiEjj',
        type, coords,
    )

  @overload(int, list)
  def glTexCoordP1uiv(self, type: int, coords: list) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTexCoordP1uiv(GLenum type, const
    GLuint *coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    coords : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoordP1uiv(GLenum type,
    #      const GLuint *coords)
    coords = (ctypes.c_uint * len(coords))(*coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility15glTexCoordP1uivEjPK'
        'j',
        type, ctypes.addressof(coords),
    )

  @overload(int, int)
  def glTexCoordP1ui(self, type: int, coords: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTexCoordP1ui(GLenum type, GLuint
    coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    coords : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glTexCoordP1ui(GLenum type,
    #      GLuint coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility14glTexCoordP1uiEjj',
        type, coords,
    )

  @overload(int, list)
  def glVertexP4uiv(self, type: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertexP4uiv(GLenum
    type, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexP4uiv(GLenum type,
    #      const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glVertexP4uivEjPKj',
        type, ctypes.addressof(value),
    )

  @overload(int, int)
  def glVertexP4ui(self, type: int, value: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertexP4ui(GLenum
    type, GLuint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    value : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexP4ui(GLenum type,
    #      GLuint value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glVertexP4uiEjj',
        type, value,
    )

  @overload(int, list)
  def glVertexP3uiv(self, type: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertexP3uiv(GLenum
    type, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexP3uiv(GLenum type,
    #      const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glVertexP3uivEjPKj',
        type, ctypes.addressof(value),
    )

  @overload(int, int)
  def glVertexP3ui(self, type: int, value: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertexP3ui(GLenum
    type, GLuint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    value : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexP3ui(GLenum type,
    #      GLuint value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glVertexP3uiEjj',
        type, value,
    )

  @overload(int, list)
  def glVertexP2uiv(self, type: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertexP2uiv(GLenum
    type, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    value : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexP2uiv(GLenum type,
    #      const GLuint *value)
    value = (ctypes.c_uint * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility13glVertexP2uivEjPKj',
        type, ctypes.addressof(value),
    )

  @overload(int, int)
  def glVertexP2ui(self, type: int, value: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertexP2ui(GLenum
    type, GLuint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    value : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glVertexP2ui(GLenum type,
    #      GLuint value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility12glVertexP2uiEjj',
        type, value,
    )

  @overload(int)
  def glGetnPolygonStipple(self, bufSize: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetnPolygonStipple(GLsizei bufSize,
    GLubyte *pattern)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    bufSize : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'pattern', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetnPolygonStipple(GLsizei
    #      bufSize, GLubyte *pattern)
    pattern = ctypes.c_ubyte()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility20glGetnPolygonStippl'
        'eEiPh',
        bufSize, ctypes.addressof(pattern),
    )
    return pattern.value

  @overload(int, int)
  def glGetnPixelMapusv(self, map: int, bufSize: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetnPixelMapusv(GLenum map, GLsizei
    bufSize, GLushort *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    map : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'values', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetnPixelMapusv(GLenum map,
    #      GLsizei bufSize, GLushort *values)
    values = ctypes.c_ushort()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glGetnPixelMapusvEj'
        'iPt',
        map, bufSize, ctypes.addressof(values),
    )
    return values.value

  @overload(int, int)
  def glGetnPixelMapuiv(self, map: int, bufSize: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetnPixelMapuiv(GLenum map, GLsizei
    bufSize, GLuint *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    map : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'values', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetnPixelMapuiv(GLenum map,
    #      GLsizei bufSize, GLuint *values)
    values = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility17glGetnPixelMapuivEj'
        'iPj',
        map, bufSize, ctypes.addressof(values),
    )
    return values.value

  @overload(int, int)
  def glGetnPixelMapfv(self, map: int, bufSize: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetnPixelMapfv(GLenum map, GLsizei
    bufSize, GLfloat *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    map : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'values', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetnPixelMapfv(GLenum map,
    #      GLsizei bufSize, GLfloat *values)
    values = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility16glGetnPixelMapfvEji'
        'Pf',
        map, bufSize, ctypes.addressof(values),
    )
    return values.value

  @overload(int, int, int)
  def glGetnMapiv(self, target: int, query: int, bufSize: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetnMapiv(GLenum
    target, GLenum query, GLsizei bufSize, GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    query : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'v', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetnMapiv(GLenum target,
    #      GLenum query, GLsizei bufSize, GLint *v)
    v = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glGetnMapivEjjiPi',
        target, query, bufSize, ctypes.addressof(v),
    )
    return v.value

  @overload(int, int, int)
  def glGetnMapfv(self, target: int, query: int, bufSize: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetnMapfv(GLenum
    target, GLenum query, GLsizei bufSize, GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    query : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'v', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetnMapfv(GLenum target,
    #      GLenum query, GLsizei bufSize, GLfloat *v)
    v = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glGetnMapfvEjjiPf',
        target, query, bufSize, ctypes.addressof(v),
    )
    return v.value

  @overload(int, int, int)
  def glGetnMapdv(self, target: int, query: int, bufSize: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetnMapdv(GLenum
    target, GLenum query, GLsizei bufSize, GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    query : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'v', in that order.
    """
    #  void QOpenGLFunctions_4_5_Compatibility::glGetnMapdv(GLenum target,
    #      GLenum query, GLsizei bufSize, GLdouble *v)
    v = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_5_Compatibility11glGetnMapdvEjjiPd',
        target, query, bufSize, ctypes.addressof(v),
    )
    return v.value

  @staticmethod
  def glBindAttribLocation(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBindAttribLocation(GLuint program,
    GLuint index, const GLchar *name)': takes the address of numbers,
    'GLchar', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glBindAttribLocation' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glBindAttribLocation(GLuint "
        "program, GLuint index, const GLchar *name)': takes the address of "
        "numbers, 'GLchar', whose size is not the same on every system.")

  @staticmethod
  def glBindBuffersRange(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glBindBuffersRange(GLenum
    target, GLuint first, GLsizei count, const GLuint *buffers, const
    GLintptr *offsets, const GLsizeiptr *sizes)': takes the address of
    numbers, 'GLintptr', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glBindBuffersRange' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glBindBuffersRange(GLenum "
        "target, GLuint first, GLsizei count, const GLuint *buffers, const "
        "GLintptr *offsets, const GLsizeiptr *sizes)': takes the address of "
        "numbers, 'GLintptr', whose size is not the same on every system.")

  @staticmethod
  def glBindFragDataLocation(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBindFragDataLocation(GLuint
    program, GLuint color, const GLchar *name)': takes the address of
    numbers, 'GLchar', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glBindFragDataLocation' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glBindFragDataLocation(GLuint "
        "program, GLuint color, const GLchar *name)': takes the address of "
        "numbers, 'GLchar', whose size is not the same on every system.")

  @staticmethod
  def glBindFragDataLocationIndexed(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glBindFragDataLocationIndexed(GLuint
    program, GLuint colorNumber, GLuint index, const GLchar *name)': takes
    the address of numbers, 'GLchar', whose size is not the same on every
    system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glBindFragDataLocationIndexed' "
        "has no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glBindFragDataLocationIndexed(G"
        "Luint program, GLuint colorNumber, GLuint index, const GLchar "
        "*name)': takes the address of numbers, 'GLchar', whose size is not "
        "the same on every system.")

  @staticmethod
  def glBindVertexBuffers(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glBindVertexBuffers(GLuint
    first, GLsizei count, const GLuint *buffers, const GLintptr *offsets,
    const GLsizei *strides)': takes the address of numbers, 'GLintptr', whose
    size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glBindVertexBuffers' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glBindVertexBuffers(GLuint "
        "first, GLsizei count, const GLuint *buffers, const GLintptr "
        "*offsets, const GLsizei *strides)': takes the address of numbers, "
        "'GLintptr', whose size is not the same on every system.")

  @staticmethod
  def glBufferData(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glBufferData(GLenum
    target, GLsizeiptr size, const void *data, GLenum usage)': names 'void',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glBufferData' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glBufferData(GLenum target, "
        "GLsizeiptr size, const void *data, GLenum usage)': names 'void', "
        "which has no cute class yet.")

  @staticmethod
  def glBufferStorage(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glBufferStorage(GLenum
    target, GLsizeiptr size, const void *data, GLbitfield flags)': names
    'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glBufferStorage' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glBufferStorage(GLenum target, "
        "GLsizeiptr size, const void *data, GLbitfield flags)': names "
        "'void', which has no cute class yet.")

  @staticmethod
  def glBufferSubData(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glBufferSubData(GLenum
    target, GLintptr offset, GLsizeiptr size, const void *data)': names
    'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glBufferSubData' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glBufferSubData(GLenum target, "
        "GLintptr offset, GLsizeiptr size, const void *data)': names "
        "'void', which has no cute class yet.")

  @staticmethod
  def glCallLists(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glCallLists(GLsizei n,
    GLenum type, const void *lists)': names 'void', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glCallLists' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glCallLists(GLsizei n, GLenum "
        "type, const void *lists)': names 'void', which has no cute class "
        "yet.")

  @staticmethod
  def glClearBufferData(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glClearBufferData(GLenum
    target, GLenum internalformat, GLenum format, GLenum type, const void
    *data)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glClearBufferData' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glClearBufferData(GLenum "
        "target, GLenum internalformat, GLenum format, GLenum type, const "
        "void *data)': names 'void', which has no cute class yet.")

  @staticmethod
  def glClearBufferSubData(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glClearBufferSubData(GLenum target,
    GLenum internalformat, GLintptr offset, GLsizeiptr size, GLenum format,
    GLenum type, const void *data)': names 'void', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glClearBufferSubData' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glClearBufferSubData(GLenum "
        "target, GLenum internalformat, GLintptr offset, GLsizeiptr size, "
        "GLenum format, GLenum type, const void *data)': names 'void', "
        "which has no cute class yet.")

  @staticmethod
  def glClearNamedBufferData(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glClearNamedBufferData(GLuint buffer,
    GLenum internalformat, GLenum format, GLenum type, const void *data)':
    names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glClearNamedBufferData' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glClearNamedBufferData(GLuint "
        "buffer, GLenum internalformat, GLenum format, GLenum type, const "
        "void *data)': names 'void', which has no cute class yet.")

  @staticmethod
  def glClearNamedBufferSubData(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glClearNamedBufferSubData(GLuint
    buffer, GLenum internalformat, GLintptr offset, GLsizeiptr size, GLenum
    format, GLenum type, const void *data)': names 'void', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glClearNamedBufferSubData' has "
        "no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glClearNamedBufferSubData(GLuin"
        "t buffer, GLenum internalformat, GLintptr offset, GLsizeiptr size, "
        "GLenum format, GLenum type, const void *data)': names 'void', "
        "which has no cute class yet.")

  @staticmethod
  def glClearTexImage(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glClearTexImage(GLuint
    texture, GLint level, GLenum format, GLenum type, const void *data)':
    names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glClearTexImage' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glClearTexImage(GLuint "
        "texture, GLint level, GLenum format, GLenum type, const void "
        "*data)': names 'void', which has no cute class yet.")

  @staticmethod
  def glClearTexSubImage(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glClearTexSubImage(GLuint
    texture, GLint level, GLint xoffset, GLint yoffset, GLint zoffset,
    GLsizei width, GLsizei height, GLsizei depth, GLenum format, GLenum type,
    const void *data)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glClearTexSubImage' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glClearTexSubImage(GLuint "
        "texture, GLint level, GLint xoffset, GLint yoffset, GLint zoffset, "
        "GLsizei width, GLsizei height, GLsizei depth, GLenum format, "
        "GLenum type, const void *data)': names 'void', which has no cute "
        "class yet.")

  @staticmethod
  def glClientWaitSync(*__, **_) -> Never:
    """
    Qt's 'GLenum QOpenGLFunctions_4_5_Compatibility::glClientWaitSync(GLsync
    sync, GLbitfield flags, GLuint64 timeout)': names 'struct __GLsync',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glClientWaitSync' has no cute "
        "function yet. Qt's 'GLenum "
        "QOpenGLFunctions_4_5_Compatibility::glClientWaitSync(GLsync sync, "
        "GLbitfield flags, GLuint64 timeout)': names 'struct __GLsync', "
        "which has no cute class yet.")

  @staticmethod
  def glColorPointer(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColorPointer(GLint size,
    GLenum type, GLsizei stride, const void *pointer)': names 'void', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glColorPointer' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glColorPointer(GLint size, "
        "GLenum type, GLsizei stride, const void *pointer)': names 'void', "
        "which has no cute class yet.")

  @staticmethod
  def glColorSubTable(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColorSubTable(GLenum
    target, GLsizei start, GLsizei count, GLenum format, GLenum type, const
    void *data)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glColorSubTable' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glColorSubTable(GLenum target, "
        "GLsizei start, GLsizei count, GLenum format, GLenum type, const "
        "void *data)': names 'void', which has no cute class yet.")

  @staticmethod
  def glColorTable(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glColorTable(GLenum
    target, GLenum internalformat, GLsizei width, GLenum format, GLenum type,
    const void *table)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glColorTable' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glColorTable(GLenum target, "
        "GLenum internalformat, GLsizei width, GLenum format, GLenum type, "
        "const void *table)': names 'void', which has no cute class yet.")

  @staticmethod
  def glCompressedTexImage1D(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCompressedTexImage1D(GLenum target,
    GLint level, GLenum internalformat, GLsizei width, GLint border, GLsizei
    imageSize, const void *data)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glCompressedTexImage1D' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glCompressedTexImage1D(GLenum "
        "target, GLint level, GLenum internalformat, GLsizei width, GLint "
        "border, GLsizei imageSize, const void *data)': names 'void', which "
        "has no cute class yet.")

  @staticmethod
  def glCompressedTexImage2D(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCompressedTexImage2D(GLenum target,
    GLint level, GLenum internalformat, GLsizei width, GLsizei height, GLint
    border, GLsizei imageSize, const void *data)': names 'void', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glCompressedTexImage2D' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glCompressedTexImage2D(GLenum "
        "target, GLint level, GLenum internalformat, GLsizei width, GLsizei "
        "height, GLint border, GLsizei imageSize, const void *data)': names "
        "'void', which has no cute class yet.")

  @staticmethod
  def glCompressedTexImage3D(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCompressedTexImage3D(GLenum target,
    GLint level, GLenum internalformat, GLsizei width, GLsizei height,
    GLsizei depth, GLint border, GLsizei imageSize, const void *data)': names
    'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glCompressedTexImage3D' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glCompressedTexImage3D(GLenum "
        "target, GLint level, GLenum internalformat, GLsizei width, GLsizei "
        "height, GLsizei depth, GLint border, GLsizei imageSize, const void "
        "*data)': names 'void', which has no cute class yet.")

  @staticmethod
  def glCompressedTexSubImage1D(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCompressedTexSubImage1D(GLenum
    target, GLint level, GLint xoffset, GLsizei width, GLenum format, GLsizei
    imageSize, const void *data)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glCompressedTexSubImage1D' has "
        "no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glCompressedTexSubImage1D(GLenu"
        "m target, GLint level, GLint xoffset, GLsizei width, GLenum "
        "format, GLsizei imageSize, const void *data)': names 'void', which "
        "has no cute class yet.")

  @staticmethod
  def glCompressedTexSubImage2D(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCompressedTexSubImage2D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei
    height, GLenum format, GLsizei imageSize, const void *data)': names
    'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glCompressedTexSubImage2D' has "
        "no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glCompressedTexSubImage2D(GLenu"
        "m target, GLint level, GLint xoffset, GLint yoffset, GLsizei "
        "width, GLsizei height, GLenum format, GLsizei imageSize, const "
        "void *data)': names 'void', which has no cute class yet.")

  @staticmethod
  def glCompressedTexSubImage3D(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCompressedTexSubImage3D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei
    width, GLsizei height, GLsizei depth, GLenum format, GLsizei imageSize,
    const void *data)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glCompressedTexSubImage3D' has "
        "no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glCompressedTexSubImage3D(GLenu"
        "m target, GLint level, GLint xoffset, GLint yoffset, GLint "
        "zoffset, GLsizei width, GLsizei height, GLsizei depth, GLenum "
        "format, GLsizei imageSize, const void *data)': names 'void', which "
        "has no cute class yet.")

  @staticmethod
  def glCompressedTextureSubImage1D(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCompressedTextureSubImage1D(GLuint
    texture, GLint level, GLint xoffset, GLsizei width, GLenum format,
    GLsizei imageSize, const void *data)': names 'void', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glCompressedTextureSubImage1D' "
        "has no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glCompressedTextureSubImage1D(G"
        "Luint texture, GLint level, GLint xoffset, GLsizei width, GLenum "
        "format, GLsizei imageSize, const void *data)': names 'void', which "
        "has no cute class yet.")

  @staticmethod
  def glCompressedTextureSubImage2D(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCompressedTextureSubImage2D(GLuint
    texture, GLint level, GLint xoffset, GLint yoffset, GLsizei width,
    GLsizei height, GLenum format, GLsizei imageSize, const void *data)':
    names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glCompressedTextureSubImage2D' "
        "has no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glCompressedTextureSubImage2D(G"
        "Luint texture, GLint level, GLint xoffset, GLint yoffset, GLsizei "
        "width, GLsizei height, GLenum format, GLsizei imageSize, const "
        "void *data)': names 'void', which has no cute class yet.")

  @staticmethod
  def glCompressedTextureSubImage3D(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glCompressedTextureSubImage3D(GLuint
    texture, GLint level, GLint xoffset, GLint yoffset, GLint zoffset,
    GLsizei width, GLsizei height, GLsizei depth, GLenum format, GLsizei
    imageSize, const void *data)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glCompressedTextureSubImage3D' "
        "has no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glCompressedTextureSubImage3D(G"
        "Luint texture, GLint level, GLint xoffset, GLint yoffset, GLint "
        "zoffset, GLsizei width, GLsizei height, GLsizei depth, GLenum "
        "format, GLsizei imageSize, const void *data)': names 'void', which "
        "has no cute class yet.")

  @staticmethod
  def glConvolutionFilter1D(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glConvolutionFilter1D(GLenum target,
    GLenum internalformat, GLsizei width, GLenum format, GLenum type, const
    void *image)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glConvolutionFilter1D' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glConvolutionFilter1D(GLenum "
        "target, GLenum internalformat, GLsizei width, GLenum format, "
        "GLenum type, const void *image)': names 'void', which has no cute "
        "class yet.")

  @staticmethod
  def glConvolutionFilter2D(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glConvolutionFilter2D(GLenum target,
    GLenum internalformat, GLsizei width, GLsizei height, GLenum format,
    GLenum type, const void *image)': names 'void', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glConvolutionFilter2D' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glConvolutionFilter2D(GLenum "
        "target, GLenum internalformat, GLsizei width, GLsizei height, "
        "GLenum format, GLenum type, const void *image)': names 'void', "
        "which has no cute class yet.")

  @staticmethod
  def glCreateShaderProgramv(*__, **_) -> Never:
    """
    Qt's 'GLuint
    QOpenGLFunctions_4_5_Compatibility::glCreateShaderProgramv(GLenum type,
    GLsizei count, const GLchar *const *strings)': names 'GLchar *const',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glCreateShaderProgramv' has no "
        "cute function yet. Qt's 'GLuint "
        "QOpenGLFunctions_4_5_Compatibility::glCreateShaderProgramv(GLenum "
        "type, GLsizei count, const GLchar *const *strings)': names 'GLchar "
        "*const', which has no cute class yet.")

  @staticmethod
  def glDebugMessageCallback(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDebugMessageCallback(GLDEBUGPROC
    callback, const void *userParam)': takes a type Python has no way to hand
    over yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glDebugMessageCallback' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glDebugMessageCallback(GLDEBUGP"
        "ROC callback, const void *userParam)': takes a type Python has no "
        "way to hand over yet.")

  @staticmethod
  def glDebugMessageInsert(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDebugMessageInsert(GLenum source,
    GLenum type, GLuint id, GLenum severity, GLsizei length, const GLchar
    *buf)': takes the address of numbers, 'GLchar', whose size is not the
    same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glDebugMessageInsert' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glDebugMessageInsert(GLenum "
        "source, GLenum type, GLuint id, GLenum severity, GLsizei length, "
        "const GLchar *buf)': takes the address of numbers, 'GLchar', whose "
        "size is not the same on every system.")

  @staticmethod
  def glDeleteSync(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glDeleteSync(GLsync
    sync)': names 'struct __GLsync', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glDeleteSync' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glDeleteSync(GLsync sync)': "
        "names 'struct __GLsync', which has no cute class yet.")

  @staticmethod
  def glDrawArraysIndirect(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDrawArraysIndirect(GLenum mode,
    const void *indirect)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glDrawArraysIndirect' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glDrawArraysIndirect(GLenum "
        "mode, const void *indirect)': names 'void', which has no cute "
        "class yet.")

  @staticmethod
  def glDrawElements(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glDrawElements(GLenum
    mode, GLsizei count, GLenum type, const void *indices)': names 'void',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glDrawElements' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glDrawElements(GLenum mode, "
        "GLsizei count, GLenum type, const void *indices)': names 'void', "
        "which has no cute class yet.")

  @staticmethod
  def glDrawElementsBaseVertex(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDrawElementsBaseVertex(GLenum mode,
    GLsizei count, GLenum type, const void *indices, GLint basevertex)':
    names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glDrawElementsBaseVertex' has "
        "no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glDrawElementsBaseVertex(GLenum"
        " mode, GLsizei count, GLenum type, const void *indices, GLint "
        "basevertex)': names 'void', which has no cute class yet.")

  @staticmethod
  def glDrawElementsIndirect(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDrawElementsIndirect(GLenum mode,
    GLenum type, const void *indirect)': names 'void', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glDrawElementsIndirect' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glDrawElementsIndirect(GLenum "
        "mode, GLenum type, const void *indirect)': names 'void', which has "
        "no cute class yet.")

  @staticmethod
  def glDrawElementsInstanced(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDrawElementsInstanced(GLenum mode,
    GLsizei count, GLenum type, const void *indices, GLsizei instancecount)':
    names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glDrawElementsInstanced' has "
        "no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glDrawElementsInstanced(GLenum "
        "mode, GLsizei count, GLenum type, const void *indices, GLsizei "
        "instancecount)': names 'void', which has no cute class yet.")

  @staticmethod
  def glDrawElementsInstancedBaseInstance(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDrawElementsInstancedBaseInstance(
    GLenum mode, GLsizei count, GLenum type, const void *indices, GLsizei
    instancecount, GLuint baseinstance)': names 'void', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glDrawElementsInstancedBaseInst"
        "ance' has no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glDrawElementsInstancedBaseInst"
        "ance(GLenum mode, GLsizei count, GLenum type, const void *indices, "
        "GLsizei instancecount, GLuint baseinstance)': names 'void', which "
        "has no cute class yet.")

  @staticmethod
  def glDrawElementsInstancedBaseVertex(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDrawElementsInstancedBaseVertex(
    GLenum mode, GLsizei count, GLenum type, const void *indices, GLsizei
    instancecount, GLint basevertex)': names 'void', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glDrawElementsInstancedBaseVert"
        "ex' has no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glDrawElementsInstancedBaseVert"
        "ex(GLenum mode, GLsizei count, GLenum type, const void *indices, "
        "GLsizei instancecount, GLint basevertex)': names 'void', which has "
        "no cute class yet.")

  @staticmethod
  def glDrawElementsInstancedBaseVertexBaseInstance(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::
    glDrawElementsInstancedBaseVertexBaseInstance(GLenum mode, GLsizei count,
    GLenum type, const void *indices, GLsizei instancecount, GLint
    basevertex, GLuint baseinstance)': names 'void', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glDrawElementsInstancedBaseVert"
        "exBaseInstance' has no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glDrawElementsInstancedBaseVert"
        "exBaseInstance(GLenum mode, GLsizei count, GLenum type, const void "
        "*indices, GLsizei instancecount, GLint basevertex, GLuint "
        "baseinstance)': names 'void', which has no cute class yet.")

  @staticmethod
  def glDrawPixels(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glDrawPixels(GLsizei
    width, GLsizei height, GLenum format, GLenum type, const void *pixels)':
    names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glDrawPixels' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glDrawPixels(GLsizei width, "
        "GLsizei height, GLenum format, GLenum type, const void *pixels)': "
        "names 'void', which has no cute class yet.")

  @staticmethod
  def glDrawRangeElements(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glDrawRangeElements(GLenum
    mode, GLuint start, GLuint end, GLsizei count, GLenum type, const void
    *indices)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glDrawRangeElements' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glDrawRangeElements(GLenum "
        "mode, GLuint start, GLuint end, GLsizei count, GLenum type, const "
        "void *indices)': names 'void', which has no cute class yet.")

  @staticmethod
  def glDrawRangeElementsBaseVertex(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glDrawRangeElementsBaseVertex(GLenum
    mode, GLuint start, GLuint end, GLsizei count, GLenum type, const void
    *indices, GLint basevertex)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glDrawRangeElementsBaseVertex' "
        "has no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glDrawRangeElementsBaseVertex(G"
        "Lenum mode, GLuint start, GLuint end, GLsizei count, GLenum type, "
        "const void *indices, GLint basevertex)': names 'void', which has "
        "no cute class yet.")

  @staticmethod
  def glEdgeFlagPointer(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glEdgeFlagPointer(GLsizei
    stride, const void *pointer)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glEdgeFlagPointer' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glEdgeFlagPointer(GLsizei "
        "stride, const void *pointer)': names 'void', which has no cute "
        "class yet.")

  @staticmethod
  def glFenceSync(*__, **_) -> Never:
    """
    Qt's 'GLsync QOpenGLFunctions_4_5_Compatibility::glFenceSync(GLenum
    condition, GLbitfield flags)': gives a type Python has no way to take
    yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glFenceSync' has no cute "
        "function yet. Qt's 'GLsync "
        "QOpenGLFunctions_4_5_Compatibility::glFenceSync(GLenum condition, "
        "GLbitfield flags)': gives a type Python has no way to take yet.")

  @staticmethod
  def glFogCoordPointer(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glFogCoordPointer(GLenum
    type, GLsizei stride, const void *pointer)': names 'void', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glFogCoordPointer' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glFogCoordPointer(GLenum type, "
        "GLsizei stride, const void *pointer)': names 'void', which has no "
        "cute class yet.")

  @staticmethod
  def glGetActiveAttrib(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetActiveAttrib(GLuint
    program, GLuint index, GLsizei bufSize, GLsizei *length, GLint *size,
    GLenum *type, GLchar *name)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetActiveAttrib' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetActiveAttrib(GLuint "
        "program, GLuint index, GLsizei bufSize, GLsizei *length, GLint "
        "*size, GLenum *type, GLchar *name)': takes the address of numbers "
        "Qt writes, 'GLchar', and Python cannot know how many Qt writes "
        "there.")

  @staticmethod
  def glGetActiveSubroutineName(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetActiveSubroutineName(GLuint
    program, GLenum shadertype, GLuint index, GLsizei bufsize, GLsizei
    *length, GLchar *name)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetActiveSubroutineName' has "
        "no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetActiveSubroutineName(GLuin"
        "t program, GLenum shadertype, GLuint index, GLsizei bufsize, "
        "GLsizei *length, GLchar *name)': takes the address of numbers Qt "
        "writes, 'GLchar', and Python cannot know how many Qt writes there.")

  @staticmethod
  def glGetActiveSubroutineUniformName(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetActiveSubroutineUniformName(
    GLuint program, GLenum shadertype, GLuint index, GLsizei bufsize, GLsizei
    *length, GLchar *name)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetActiveSubroutineUniformNam"
        "e' has no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetActiveSubroutineUniformNam"
        "e(GLuint program, GLenum shadertype, GLuint index, GLsizei "
        "bufsize, GLsizei *length, GLchar *name)': takes the address of "
        "numbers Qt writes, 'GLchar', and Python cannot know how many Qt "
        "writes there.")

  @staticmethod
  def glGetActiveUniform(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetActiveUniform(GLuint
    program, GLuint index, GLsizei bufSize, GLsizei *length, GLint *size,
    GLenum *type, GLchar *name)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetActiveUniform' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetActiveUniform(GLuint "
        "program, GLuint index, GLsizei bufSize, GLsizei *length, GLint "
        "*size, GLenum *type, GLchar *name)': takes the address of numbers "
        "Qt writes, 'GLchar', and Python cannot know how many Qt writes "
        "there.")

  @staticmethod
  def glGetActiveUniformBlockName(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetActiveUniformBlockName(GLuint
    program, GLuint uniformBlockIndex, GLsizei bufSize, GLsizei *length,
    GLchar *uniformBlockName)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetActiveUniformBlockName' "
        "has no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetActiveUniformBlockName(GLu"
        "int program, GLuint uniformBlockIndex, GLsizei bufSize, GLsizei "
        "*length, GLchar *uniformBlockName)': takes the address of numbers "
        "Qt writes, 'GLchar', and Python cannot know how many Qt writes "
        "there.")

  @staticmethod
  def glGetActiveUniformName(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetActiveUniformName(GLuint
    program, GLuint uniformIndex, GLsizei bufSize, GLsizei *length, GLchar
    *uniformName)': takes the address of numbers Qt writes, 'GLchar', and
    Python cannot know how many Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetActiveUniformName' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetActiveUniformName(GLuint "
        "program, GLuint uniformIndex, GLsizei bufSize, GLsizei *length, "
        "GLchar *uniformName)': takes the address of numbers Qt writes, "
        "'GLchar', and Python cannot know how many Qt writes there.")

  @staticmethod
  def glGetAttribLocation(*__, **_) -> Never:
    """
    Qt's 'GLint
    QOpenGLFunctions_4_5_Compatibility::glGetAttribLocation(GLuint program,
    const GLchar *name)': takes the address of numbers, 'GLchar', whose size
    is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetAttribLocation' has no "
        "cute function yet. Qt's 'GLint "
        "QOpenGLFunctions_4_5_Compatibility::glGetAttribLocation(GLuint "
        "program, const GLchar *name)': takes the address of numbers, "
        "'GLchar', whose size is not the same on every system.")

  @staticmethod
  def glGetBufferPointerv(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetBufferPointerv(GLenum
    target, GLenum pname, void **params)': takes a type Python has no way to
    hand over yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetBufferPointerv' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetBufferPointerv(GLenum "
        "target, GLenum pname, void **params)': takes a type Python has no "
        "way to hand over yet.")

  @staticmethod
  def glGetBufferSubData(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetBufferSubData(GLenum
    target, GLintptr offset, GLsizeiptr size, void *data)': names 'void',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetBufferSubData' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetBufferSubData(GLenum "
        "target, GLintptr offset, GLsizeiptr size, void *data)': names "
        "'void', which has no cute class yet.")

  @staticmethod
  def glGetColorTable(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetColorTable(GLenum
    target, GLenum format, GLenum type, void *table)': names 'void', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetColorTable' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetColorTable(GLenum target, "
        "GLenum format, GLenum type, void *table)': names 'void', which has "
        "no cute class yet.")

  @staticmethod
  def glGetCompressedTexImage(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetCompressedTexImage(GLenum
    target, GLint level, void *img)': names 'void', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetCompressedTexImage' has "
        "no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetCompressedTexImage(GLenum "
        "target, GLint level, void *img)': names 'void', which has no cute "
        "class yet.")

  @staticmethod
  def glGetCompressedTextureImage(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetCompressedTextureImage(GLuint
    texture, GLint level, GLsizei bufSize, void *pixels)': names 'void',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetCompressedTextureImage' "
        "has no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetCompressedTextureImage(GLu"
        "int texture, GLint level, GLsizei bufSize, void *pixels)': names "
        "'void', which has no cute class yet.")

  @staticmethod
  def glGetCompressedTextureSubImage(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetCompressedTextureSubImage(GLuint
    texture, GLint level, GLint xoffset, GLint yoffset, GLint zoffset,
    GLsizei width, GLsizei height, GLsizei depth, GLsizei bufSize, void
    *pixels)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetCompressedTextureSubImage'"
        " has no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetCompressedTextureSubImage("
        "GLuint texture, GLint level, GLint xoffset, GLint yoffset, GLint "
        "zoffset, GLsizei width, GLsizei height, GLsizei depth, GLsizei "
        "bufSize, void *pixels)': names 'void', which has no cute class yet."
    )

  @staticmethod
  def glGetConvolutionFilter(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetConvolutionFilter(GLenum target,
    GLenum format, GLenum type, void *image)': names 'void', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetConvolutionFilter' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetConvolutionFilter(GLenum "
        "target, GLenum format, GLenum type, void *image)': names 'void', "
        "which has no cute class yet.")

  @staticmethod
  def glGetDebugMessageLog(*__, **_) -> Never:
    """
    Qt's 'GLuint
    QOpenGLFunctions_4_5_Compatibility::glGetDebugMessageLog(GLuint count,
    GLsizei bufSize, GLenum *sources, GLenum *types, GLuint *ids, GLenum
    *severities, GLsizei *lengths, GLchar *messageLog)': takes the address of
    numbers Qt writes, 'GLchar', and Python cannot know how many Qt writes
    there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetDebugMessageLog' has no "
        "cute function yet. Qt's 'GLuint "
        "QOpenGLFunctions_4_5_Compatibility::glGetDebugMessageLog(GLuint "
        "count, GLsizei bufSize, GLenum *sources, GLenum *types, GLuint "
        "*ids, GLenum *severities, GLsizei *lengths, GLchar *messageLog)': "
        "takes the address of numbers Qt writes, 'GLchar', and Python "
        "cannot know how many Qt writes there.")

  @staticmethod
  def glGetFragDataIndex(*__, **_) -> Never:
    """
    Qt's 'GLint QOpenGLFunctions_4_5_Compatibility::glGetFragDataIndex(GLuint
    program, const GLchar *name)': takes the address of numbers, 'GLchar',
    whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetFragDataIndex' has no "
        "cute function yet. Qt's 'GLint "
        "QOpenGLFunctions_4_5_Compatibility::glGetFragDataIndex(GLuint "
        "program, const GLchar *name)': takes the address of numbers, "
        "'GLchar', whose size is not the same on every system.")

  @staticmethod
  def glGetFragDataLocation(*__, **_) -> Never:
    """
    Qt's 'GLint
    QOpenGLFunctions_4_5_Compatibility::glGetFragDataLocation(GLuint program,
    const GLchar *name)': takes the address of numbers, 'GLchar', whose size
    is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetFragDataLocation' has no "
        "cute function yet. Qt's 'GLint "
        "QOpenGLFunctions_4_5_Compatibility::glGetFragDataLocation(GLuint "
        "program, const GLchar *name)': takes the address of numbers, "
        "'GLchar', whose size is not the same on every system.")

  @staticmethod
  def glGetHistogram(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetHistogram(GLenum
    target, GLboolean reset, GLenum format, GLenum type, void *values)':
    names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetHistogram' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetHistogram(GLenum target, "
        "GLboolean reset, GLenum format, GLenum type, void *values)': names "
        "'void', which has no cute class yet.")

  @staticmethod
  def glGetMinmax(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetMinmax(GLenum target,
    GLboolean reset, GLenum format, GLenum type, void *values)': names
    'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetMinmax' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetMinmax(GLenum target, "
        "GLboolean reset, GLenum format, GLenum type, void *values)': names "
        "'void', which has no cute class yet.")

  @staticmethod
  def glGetNamedBufferPointerv(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetNamedBufferPointerv(GLuint
    buffer, GLenum pname, void **params)': takes a type Python has no way to
    hand over yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetNamedBufferPointerv' has "
        "no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetNamedBufferPointerv(GLuint"
        " buffer, GLenum pname, void **params)': takes a type Python has no "
        "way to hand over yet.")

  @staticmethod
  def glGetNamedBufferSubData(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetNamedBufferSubData(GLuint
    buffer, GLintptr offset, GLsizeiptr size, void *data)': names 'void',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetNamedBufferSubData' has "
        "no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetNamedBufferSubData(GLuint "
        "buffer, GLintptr offset, GLsizeiptr size, void *data)': names "
        "'void', which has no cute class yet.")

  @staticmethod
  def glGetObjectLabel(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetObjectLabel(GLenum
    identifier, GLuint name, GLsizei bufSize, GLsizei *length, GLchar
    *label)': takes the address of numbers Qt writes, 'GLchar', and Python
    cannot know how many Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetObjectLabel' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetObjectLabel(GLenum "
        "identifier, GLuint name, GLsizei bufSize, GLsizei *length, GLchar "
        "*label)': takes the address of numbers Qt writes, 'GLchar', and "
        "Python cannot know how many Qt writes there.")

  @staticmethod
  def glGetObjectPtrLabel(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetObjectPtrLabel(const
    void *ptr, GLsizei bufSize, GLsizei *length, GLchar *label)': names
    'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetObjectPtrLabel' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetObjectPtrLabel(const void "
        "*ptr, GLsizei bufSize, GLsizei *length, GLchar *label)': names "
        "'void', which has no cute class yet.")

  @staticmethod
  def glGetPointerv(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetPointerv(GLenum
    pname, void **params)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetPointerv' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetPointerv(GLenum pname, "
        "void **params)': takes a type Python has no way to hand over yet.")

  @staticmethod
  def glGetProgramBinary(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetProgramBinary(GLuint
    program, GLsizei bufSize, GLsizei *length, GLenum *binaryFormat, void
    *binary)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetProgramBinary' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetProgramBinary(GLuint "
        "program, GLsizei bufSize, GLsizei *length, GLenum *binaryFormat, "
        "void *binary)': names 'void', which has no cute class yet.")

  @staticmethod
  def glGetProgramInfoLog(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetProgramInfoLog(GLuint
    program, GLsizei bufSize, GLsizei *length, GLchar *infoLog)': takes the
    address of numbers Qt writes, 'GLchar', and Python cannot know how many
    Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetProgramInfoLog' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetProgramInfoLog(GLuint "
        "program, GLsizei bufSize, GLsizei *length, GLchar *infoLog)': "
        "takes the address of numbers Qt writes, 'GLchar', and Python "
        "cannot know how many Qt writes there.")

  @staticmethod
  def glGetProgramPipelineInfoLog(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetProgramPipelineInfoLog(GLuint
    pipeline, GLsizei bufSize, GLsizei *length, GLchar *infoLog)': takes the
    address of numbers Qt writes, 'GLchar', and Python cannot know how many
    Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetProgramPipelineInfoLog' "
        "has no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetProgramPipelineInfoLog(GLu"
        "int pipeline, GLsizei bufSize, GLsizei *length, GLchar *infoLog)': "
        "takes the address of numbers Qt writes, 'GLchar', and Python "
        "cannot know how many Qt writes there.")

  @staticmethod
  def glGetProgramResourceIndex(*__, **_) -> Never:
    """
    Qt's 'GLuint
    QOpenGLFunctions_4_5_Compatibility::glGetProgramResourceIndex(GLuint
    program, GLenum programInterface, const GLchar *name)': takes the address
    of numbers, 'GLchar', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetProgramResourceIndex' has "
        "no cute function yet. Qt's 'GLuint "
        "QOpenGLFunctions_4_5_Compatibility::glGetProgramResourceIndex(GLuin"
        "t program, GLenum programInterface, const GLchar *name)': takes "
        "the address of numbers, 'GLchar', whose size is not the same on "
        "every system.")

  @staticmethod
  def glGetProgramResourceLocation(*__, **_) -> Never:
    """
    Qt's 'GLint
    QOpenGLFunctions_4_5_Compatibility::glGetProgramResourceLocation(GLuint
    program, GLenum programInterface, const GLchar *name)': takes the address
    of numbers, 'GLchar', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetProgramResourceLocation' "
        "has no cute function yet. Qt's 'GLint "
        "QOpenGLFunctions_4_5_Compatibility::glGetProgramResourceLocation(GL"
        "uint program, GLenum programInterface, const GLchar *name)': takes "
        "the address of numbers, 'GLchar', whose size is not the same on "
        "every system.")

  @staticmethod
  def glGetProgramResourceLocationIndex(*__, **_) -> Never:
    """
    Qt's 'GLint
    QOpenGLFunctions_4_5_Compatibility::glGetProgramResourceLocationIndex(
    GLuint program, GLenum programInterface, const GLchar *name)': takes the
    address of numbers, 'GLchar', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetProgramResourceLocationInd"
        "ex' has no cute function yet. Qt's 'GLint "
        "QOpenGLFunctions_4_5_Compatibility::glGetProgramResourceLocationInd"
        "ex(GLuint program, GLenum programInterface, const GLchar *name)': "
        "takes the address of numbers, 'GLchar', whose size is not the same "
        "on every system.")

  @staticmethod
  def glGetProgramResourceName(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetProgramResourceName(GLuint
    program, GLenum programInterface, GLuint index, GLsizei bufSize, GLsizei
    *length, GLchar *name)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetProgramResourceName' has "
        "no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetProgramResourceName(GLuint"
        " program, GLenum programInterface, GLuint index, GLsizei bufSize, "
        "GLsizei *length, GLchar *name)': takes the address of numbers Qt "
        "writes, 'GLchar', and Python cannot know how many Qt writes there.")

  @staticmethod
  def glGetSeparableFilter(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetSeparableFilter(GLenum target,
    GLenum format, GLenum type, void *row, void *column, void *span)': names
    'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetSeparableFilter' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetSeparableFilter(GLenum "
        "target, GLenum format, GLenum type, void *row, void *column, void "
        "*span)': names 'void', which has no cute class yet.")

  @staticmethod
  def glGetShaderInfoLog(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetShaderInfoLog(GLuint
    shader, GLsizei bufSize, GLsizei *length, GLchar *infoLog)': takes the
    address of numbers Qt writes, 'GLchar', and Python cannot know how many
    Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetShaderInfoLog' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetShaderInfoLog(GLuint "
        "shader, GLsizei bufSize, GLsizei *length, GLchar *infoLog)': takes "
        "the address of numbers Qt writes, 'GLchar', and Python cannot know "
        "how many Qt writes there.")

  @staticmethod
  def glGetShaderSource(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetShaderSource(GLuint
    shader, GLsizei bufSize, GLsizei *length, GLchar *source)': takes the
    address of numbers Qt writes, 'GLchar', and Python cannot know how many
    Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetShaderSource' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetShaderSource(GLuint "
        "shader, GLsizei bufSize, GLsizei *length, GLchar *source)': takes "
        "the address of numbers Qt writes, 'GLchar', and Python cannot know "
        "how many Qt writes there.")

  @staticmethod
  def glGetString(*__, **_) -> Never:
    """
    Qt's 'const GLubyte
    *QOpenGLFunctions_4_5_Compatibility::glGetString(GLenum name)': gives
    'unsigned char', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetString' has no cute "
        "function yet. Qt's 'const GLubyte "
        "*QOpenGLFunctions_4_5_Compatibility::glGetString(GLenum name)': "
        "gives 'unsigned char', which has no cute class yet.")

  @staticmethod
  def glGetStringi(*__, **_) -> Never:
    """
    Qt's 'const GLubyte
    *QOpenGLFunctions_4_5_Compatibility::glGetStringi(GLenum name, GLuint
    index)': gives 'unsigned char', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetStringi' has no cute "
        "function yet. Qt's 'const GLubyte "
        "*QOpenGLFunctions_4_5_Compatibility::glGetStringi(GLenum name, "
        "GLuint index)': gives 'unsigned char', which has no cute class yet."
    )

  @staticmethod
  def glGetSubroutineIndex(*__, **_) -> Never:
    """
    Qt's 'GLuint
    QOpenGLFunctions_4_5_Compatibility::glGetSubroutineIndex(GLuint program,
    GLenum shadertype, const GLchar *name)': takes the address of numbers,
    'GLchar', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetSubroutineIndex' has no "
        "cute function yet. Qt's 'GLuint "
        "QOpenGLFunctions_4_5_Compatibility::glGetSubroutineIndex(GLuint "
        "program, GLenum shadertype, const GLchar *name)': takes the "
        "address of numbers, 'GLchar', whose size is not the same on every "
        "system.")

  @staticmethod
  def glGetSubroutineUniformLocation(*__, **_) -> Never:
    """
    Qt's 'GLint
    QOpenGLFunctions_4_5_Compatibility::glGetSubroutineUniformLocation(GLuint
    program, GLenum shadertype, const GLchar *name)': takes the address of
    numbers, 'GLchar', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetSubroutineUniformLocation'"
        " has no cute function yet. Qt's 'GLint "
        "QOpenGLFunctions_4_5_Compatibility::glGetSubroutineUniformLocation("
        "GLuint program, GLenum shadertype, const GLchar *name)': takes the "
        "address of numbers, 'GLchar', whose size is not the same on every "
        "system.")

  @staticmethod
  def glGetSynciv(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetSynciv(GLsync sync,
    GLenum pname, GLsizei bufSize, GLsizei *length, GLint *values)': names
    'struct __GLsync', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetSynciv' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetSynciv(GLsync sync, "
        "GLenum pname, GLsizei bufSize, GLsizei *length, GLint *values)': "
        "names 'struct __GLsync', which has no cute class yet.")

  @staticmethod
  def glGetTexImage(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetTexImage(GLenum
    target, GLint level, GLenum format, GLenum type, void *pixels)': names
    'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetTexImage' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetTexImage(GLenum target, "
        "GLint level, GLenum format, GLenum type, void *pixels)': names "
        "'void', which has no cute class yet.")

  @staticmethod
  def glGetTextureImage(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetTextureImage(GLuint
    texture, GLint level, GLenum format, GLenum type, GLsizei bufSize, void
    *pixels)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetTextureImage' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetTextureImage(GLuint "
        "texture, GLint level, GLenum format, GLenum type, GLsizei bufSize, "
        "void *pixels)': names 'void', which has no cute class yet.")

  @staticmethod
  def glGetTextureSubImage(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetTextureSubImage(GLuint texture,
    GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei width,
    GLsizei height, GLsizei depth, GLenum format, GLenum type, GLsizei
    bufSize, void *pixels)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetTextureSubImage' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetTextureSubImage(GLuint "
        "texture, GLint level, GLint xoffset, GLint yoffset, GLint zoffset, "
        "GLsizei width, GLsizei height, GLsizei depth, GLenum format, "
        "GLenum type, GLsizei bufSize, void *pixels)': names 'void', which "
        "has no cute class yet.")

  @staticmethod
  def glGetTransformFeedbackVarying(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetTransformFeedbackVarying(GLuint
    program, GLuint index, GLsizei bufSize, GLsizei *length, GLsizei *size,
    GLenum *type, GLchar *name)': takes the address of numbers Qt writes,
    'GLchar', and Python cannot know how many Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetTransformFeedbackVarying' "
        "has no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetTransformFeedbackVarying(G"
        "Luint program, GLuint index, GLsizei bufSize, GLsizei *length, "
        "GLsizei *size, GLenum *type, GLchar *name)': takes the address of "
        "numbers Qt writes, 'GLchar', and Python cannot know how many Qt "
        "writes there.")

  @staticmethod
  def glGetUniformBlockIndex(*__, **_) -> Never:
    """
    Qt's 'GLuint
    QOpenGLFunctions_4_5_Compatibility::glGetUniformBlockIndex(GLuint
    program, const GLchar *uniformBlockName)': takes the address of numbers,
    'GLchar', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetUniformBlockIndex' has no "
        "cute function yet. Qt's 'GLuint "
        "QOpenGLFunctions_4_5_Compatibility::glGetUniformBlockIndex(GLuint "
        "program, const GLchar *uniformBlockName)': takes the address of "
        "numbers, 'GLchar', whose size is not the same on every system.")

  @staticmethod
  def glGetUniformIndices(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetUniformIndices(GLuint
    program, GLsizei uniformCount, const GLchar *const *uniformNames, GLuint
    *uniformIndices)': names 'GLchar *const', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetUniformIndices' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetUniformIndices(GLuint "
        "program, GLsizei uniformCount, const GLchar *const *uniformNames, "
        "GLuint *uniformIndices)': names 'GLchar *const', which has no cute "
        "class yet.")

  @staticmethod
  def glGetUniformLocation(*__, **_) -> Never:
    """
    Qt's 'GLint
    QOpenGLFunctions_4_5_Compatibility::glGetUniformLocation(GLuint program,
    const GLchar *name)': takes the address of numbers, 'GLchar', whose size
    is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetUniformLocation' has no "
        "cute function yet. Qt's 'GLint "
        "QOpenGLFunctions_4_5_Compatibility::glGetUniformLocation(GLuint "
        "program, const GLchar *name)': takes the address of numbers, "
        "'GLchar', whose size is not the same on every system.")

  @staticmethod
  def glGetVertexAttribPointerv(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetVertexAttribPointerv(GLuint
    index, GLenum pname, void **pointer)': takes a type Python has no way to
    hand over yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetVertexAttribPointerv' has "
        "no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetVertexAttribPointerv(GLuin"
        "t index, GLenum pname, void **pointer)': takes a type Python has "
        "no way to hand over yet.")

  @staticmethod
  def glGetnColorTable(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetnColorTable(GLenum
    target, GLenum format, GLenum type, GLsizei bufSize, void *table)': names
    'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetnColorTable' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetnColorTable(GLenum "
        "target, GLenum format, GLenum type, GLsizei bufSize, void "
        "*table)': names 'void', which has no cute class yet.")

  @staticmethod
  def glGetnCompressedTexImage(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetnCompressedTexImage(GLenum
    target, GLint lod, GLsizei bufSize, void *pixels)': names 'void', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetnCompressedTexImage' has "
        "no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetnCompressedTexImage(GLenum"
        " target, GLint lod, GLsizei bufSize, void *pixels)': names 'void', "
        "which has no cute class yet.")

  @staticmethod
  def glGetnConvolutionFilter(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetnConvolutionFilter(GLenum
    target, GLenum format, GLenum type, GLsizei bufSize, void *image)': names
    'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetnConvolutionFilter' has "
        "no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetnConvolutionFilter(GLenum "
        "target, GLenum format, GLenum type, GLsizei bufSize, void "
        "*image)': names 'void', which has no cute class yet.")

  @staticmethod
  def glGetnHistogram(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetnHistogram(GLenum
    target, GLboolean reset, GLenum format, GLenum type, GLsizei bufSize,
    void *values)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetnHistogram' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetnHistogram(GLenum target, "
        "GLboolean reset, GLenum format, GLenum type, GLsizei bufSize, void "
        "*values)': names 'void', which has no cute class yet.")

  @staticmethod
  def glGetnMinmax(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetnMinmax(GLenum
    target, GLboolean reset, GLenum format, GLenum type, GLsizei bufSize,
    void *values)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetnMinmax' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetnMinmax(GLenum target, "
        "GLboolean reset, GLenum format, GLenum type, GLsizei bufSize, void "
        "*values)': names 'void', which has no cute class yet.")

  @staticmethod
  def glGetnSeparableFilter(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glGetnSeparableFilter(GLenum target,
    GLenum format, GLenum type, GLsizei rowBufSize, void *row, GLsizei
    columnBufSize, void *column, void *span)': names 'void', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetnSeparableFilter' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetnSeparableFilter(GLenum "
        "target, GLenum format, GLenum type, GLsizei rowBufSize, void *row, "
        "GLsizei columnBufSize, void *column, void *span)': names 'void', "
        "which has no cute class yet.")

  @staticmethod
  def glGetnTexImage(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glGetnTexImage(GLenum
    target, GLint level, GLenum format, GLenum type, GLsizei bufSize, void
    *pixels)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glGetnTexImage' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glGetnTexImage(GLenum target, "
        "GLint level, GLenum format, GLenum type, GLsizei bufSize, void "
        "*pixels)': names 'void', which has no cute class yet.")

  @staticmethod
  def glIndexPointer(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glIndexPointer(GLenum
    type, GLsizei stride, const void *pointer)': names 'void', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glIndexPointer' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glIndexPointer(GLenum type, "
        "GLsizei stride, const void *pointer)': names 'void', which has no "
        "cute class yet.")

  @staticmethod
  def glInterleavedArrays(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glInterleavedArrays(GLenum
    format, GLsizei stride, const void *pointer)': names 'void', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glInterleavedArrays' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glInterleavedArrays(GLenum "
        "format, GLsizei stride, const void *pointer)': names 'void', which "
        "has no cute class yet.")

  @staticmethod
  def glIsSync(*__, **_) -> Never:
    """
    Qt's 'GLboolean QOpenGLFunctions_4_5_Compatibility::glIsSync(GLsync
    sync)': names 'struct __GLsync', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glIsSync' has no cute function "
        "yet. Qt's 'GLboolean "
        "QOpenGLFunctions_4_5_Compatibility::glIsSync(GLsync sync)': names "
        "'struct __GLsync', which has no cute class yet.")

  @staticmethod
  def glMapBuffer(*__, **_) -> Never:
    """
    Qt's 'void *QOpenGLFunctions_4_5_Compatibility::glMapBuffer(GLenum
    target, GLenum access)': gives 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glMapBuffer' has no cute "
        "function yet. Qt's 'void "
        "*QOpenGLFunctions_4_5_Compatibility::glMapBuffer(GLenum target, "
        "GLenum access)': gives 'void', which has no cute class yet.")

  @staticmethod
  def glMapBufferRange(*__, **_) -> Never:
    """
    Qt's 'void *QOpenGLFunctions_4_5_Compatibility::glMapBufferRange(GLenum
    target, GLintptr offset, GLsizeiptr length, GLbitfield access)': gives
    'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glMapBufferRange' has no cute "
        "function yet. Qt's 'void "
        "*QOpenGLFunctions_4_5_Compatibility::glMapBufferRange(GLenum "
        "target, GLintptr offset, GLsizeiptr length, GLbitfield access)': "
        "gives 'void', which has no cute class yet.")

  @staticmethod
  def glMapNamedBuffer(*__, **_) -> Never:
    """
    Qt's 'void *QOpenGLFunctions_4_5_Compatibility::glMapNamedBuffer(GLuint
    buffer, GLenum access)': gives 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glMapNamedBuffer' has no cute "
        "function yet. Qt's 'void "
        "*QOpenGLFunctions_4_5_Compatibility::glMapNamedBuffer(GLuint "
        "buffer, GLenum access)': gives 'void', which has no cute class yet."
    )

  @staticmethod
  def glMapNamedBufferRange(*__, **_) -> Never:
    """
    Qt's 'void
    *QOpenGLFunctions_4_5_Compatibility::glMapNamedBufferRange(GLuint buffer,
    GLintptr offset, GLsizeiptr length, GLbitfield access)': gives 'void',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glMapNamedBufferRange' has no "
        "cute function yet. Qt's 'void "
        "*QOpenGLFunctions_4_5_Compatibility::glMapNamedBufferRange(GLuint "
        "buffer, GLintptr offset, GLsizeiptr length, GLbitfield access)': "
        "gives 'void', which has no cute class yet.")

  @staticmethod
  def glMultiDrawArraysIndirect(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiDrawArraysIndirect(GLenum
    mode, const void *indirect, GLsizei drawcount, GLsizei stride)': names
    'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glMultiDrawArraysIndirect' has "
        "no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glMultiDrawArraysIndirect(GLenu"
        "m mode, const void *indirect, GLsizei drawcount, GLsizei stride)': "
        "names 'void', which has no cute class yet.")

  @staticmethod
  def glMultiDrawElements(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glMultiDrawElements(GLenum
    mode, const GLsizei *count, GLenum type, const void *const *indices,
    GLsizei drawcount)': names 'void *const', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glMultiDrawElements' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glMultiDrawElements(GLenum "
        "mode, const GLsizei *count, GLenum type, const void *const "
        "*indices, GLsizei drawcount)': names 'void *const', which has no "
        "cute class yet.")

  @staticmethod
  def glMultiDrawElementsBaseVertex(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiDrawElementsBaseVertex(GLenum
    mode, const GLsizei *count, GLenum type, const void *const *indices,
    GLsizei drawcount, const GLint *basevertex)': names 'void *const', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glMultiDrawElementsBaseVertex' "
        "has no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glMultiDrawElementsBaseVertex(G"
        "Lenum mode, const GLsizei *count, GLenum type, const void *const "
        "*indices, GLsizei drawcount, const GLint *basevertex)': names "
        "'void *const', which has no cute class yet.")

  @staticmethod
  def glMultiDrawElementsIndirect(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glMultiDrawElementsIndirect(GLenum
    mode, GLenum type, const void *indirect, GLsizei drawcount, GLsizei
    stride)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glMultiDrawElementsIndirect' "
        "has no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glMultiDrawElementsIndirect(GLe"
        "num mode, GLenum type, const void *indirect, GLsizei drawcount, "
        "GLsizei stride)': names 'void', which has no cute class yet.")

  @staticmethod
  def glNamedBufferData(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glNamedBufferData(GLuint
    buffer, GLsizeiptr size, const void *data, GLenum usage)': names 'void',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glNamedBufferData' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glNamedBufferData(GLuint "
        "buffer, GLsizeiptr size, const void *data, GLenum usage)': names "
        "'void', which has no cute class yet.")

  @staticmethod
  def glNamedBufferStorage(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glNamedBufferStorage(GLuint buffer,
    GLsizeiptr size, const void *data, GLbitfield flags)': names 'void',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glNamedBufferStorage' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glNamedBufferStorage(GLuint "
        "buffer, GLsizeiptr size, const void *data, GLbitfield flags)': "
        "names 'void', which has no cute class yet.")

  @staticmethod
  def glNamedBufferSubData(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glNamedBufferSubData(GLuint buffer,
    GLintptr offset, GLsizeiptr size, const void *data)': names 'void', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glNamedBufferSubData' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glNamedBufferSubData(GLuint "
        "buffer, GLintptr offset, GLsizeiptr size, const void *data)': "
        "names 'void', which has no cute class yet.")

  @staticmethod
  def glNormalPointer(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glNormalPointer(GLenum
    type, GLsizei stride, const void *pointer)': names 'void', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glNormalPointer' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glNormalPointer(GLenum type, "
        "GLsizei stride, const void *pointer)': names 'void', which has no "
        "cute class yet.")

  @staticmethod
  def glObjectLabel(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glObjectLabel(GLenum
    identifier, GLuint name, GLsizei length, const GLchar *label)': takes the
    address of numbers, 'GLchar', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glObjectLabel' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glObjectLabel(GLenum "
        "identifier, GLuint name, GLsizei length, const GLchar *label)': "
        "takes the address of numbers, 'GLchar', whose size is not the same "
        "on every system.")

  @staticmethod
  def glObjectPtrLabel(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glObjectPtrLabel(const
    void *ptr, GLsizei length, const GLchar *label)': names 'void', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glObjectPtrLabel' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glObjectPtrLabel(const void "
        "*ptr, GLsizei length, const GLchar *label)': names 'void', which "
        "has no cute class yet.")

  @staticmethod
  def glProgramBinary(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glProgramBinary(GLuint
    program, GLenum binaryFormat, const void *binary, GLsizei length)': names
    'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glProgramBinary' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glProgramBinary(GLuint "
        "program, GLenum binaryFormat, const void *binary, GLsizei "
        "length)': names 'void', which has no cute class yet.")

  @staticmethod
  def glPushDebugGroup(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glPushDebugGroup(GLenum
    source, GLuint id, GLsizei length, const GLchar *message)': takes the
    address of numbers, 'GLchar', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glPushDebugGroup' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glPushDebugGroup(GLenum "
        "source, GLuint id, GLsizei length, const GLchar *message)': takes "
        "the address of numbers, 'GLchar', whose size is not the same on "
        "every system.")

  @staticmethod
  def glReadPixels(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glReadPixels(GLint x,
    GLint y, GLsizei width, GLsizei height, GLenum format, GLenum type, void
    *pixels)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glReadPixels' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glReadPixels(GLint x, GLint y, "
        "GLsizei width, GLsizei height, GLenum format, GLenum type, void "
        "*pixels)': names 'void', which has no cute class yet.")

  @staticmethod
  def glReadnPixels(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glReadnPixels(GLint x,
    GLint y, GLsizei width, GLsizei height, GLenum format, GLenum type,
    GLsizei bufSize, void *data)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glReadnPixels' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glReadnPixels(GLint x, GLint "
        "y, GLsizei width, GLsizei height, GLenum format, GLenum type, "
        "GLsizei bufSize, void *data)': names 'void', which has no cute "
        "class yet.")

  @staticmethod
  def glSecondaryColorPointer(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glSecondaryColorPointer(GLint size,
    GLenum type, GLsizei stride, const void *pointer)': names 'void', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glSecondaryColorPointer' has "
        "no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glSecondaryColorPointer(GLint "
        "size, GLenum type, GLsizei stride, const void *pointer)': names "
        "'void', which has no cute class yet.")

  @staticmethod
  def glSeparableFilter2D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glSeparableFilter2D(GLenum
    target, GLenum internalformat, GLsizei width, GLsizei height, GLenum
    format, GLenum type, const void *row, const void *column)': names 'void',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glSeparableFilter2D' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glSeparableFilter2D(GLenum "
        "target, GLenum internalformat, GLsizei width, GLsizei height, "
        "GLenum format, GLenum type, const void *row, const void *column)': "
        "names 'void', which has no cute class yet.")

  @staticmethod
  def glShaderBinary(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glShaderBinary(GLsizei
    count, const GLuint *shaders, GLenum binaryformat, const void *binary,
    GLsizei length)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glShaderBinary' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glShaderBinary(GLsizei count, "
        "const GLuint *shaders, GLenum binaryformat, const void *binary, "
        "GLsizei length)': names 'void', which has no cute class yet.")

  @staticmethod
  def glShaderSource(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glShaderSource(GLuint
    shader, GLsizei count, const GLchar *const *string, const GLint
    *length)': names 'GLchar *const', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glShaderSource' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glShaderSource(GLuint shader, "
        "GLsizei count, const GLchar *const *string, const GLint *length)': "
        "names 'GLchar *const', which has no cute class yet.")

  @staticmethod
  def glTexCoordPointer(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexCoordPointer(GLint
    size, GLenum type, GLsizei stride, const void *pointer)': names 'void',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glTexCoordPointer' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glTexCoordPointer(GLint size, "
        "GLenum type, GLsizei stride, const void *pointer)': names 'void', "
        "which has no cute class yet.")

  @staticmethod
  def glTexImage1D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexImage1D(GLenum
    target, GLint level, GLint internalformat, GLsizei width, GLint border,
    GLenum format, GLenum type, const void *pixels)': names 'void', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glTexImage1D' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glTexImage1D(GLenum target, "
        "GLint level, GLint internalformat, GLsizei width, GLint border, "
        "GLenum format, GLenum type, const void *pixels)': names 'void', "
        "which has no cute class yet.")

  @staticmethod
  def glTexImage2D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexImage2D(GLenum
    target, GLint level, GLint internalformat, GLsizei width, GLsizei height,
    GLint border, GLenum format, GLenum type, const void *pixels)': names
    'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glTexImage2D' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glTexImage2D(GLenum target, "
        "GLint level, GLint internalformat, GLsizei width, GLsizei height, "
        "GLint border, GLenum format, GLenum type, const void *pixels)': "
        "names 'void', which has no cute class yet.")

  @staticmethod
  def glTexImage3D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexImage3D(GLenum
    target, GLint level, GLint internalformat, GLsizei width, GLsizei height,
    GLsizei depth, GLint border, GLenum format, GLenum type, const void
    *pixels)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glTexImage3D' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glTexImage3D(GLenum target, "
        "GLint level, GLint internalformat, GLsizei width, GLsizei height, "
        "GLsizei depth, GLint border, GLenum format, GLenum type, const "
        "void *pixels)': names 'void', which has no cute class yet.")

  @staticmethod
  def glTexSubImage1D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexSubImage1D(GLenum
    target, GLint level, GLint xoffset, GLsizei width, GLenum format, GLenum
    type, const void *pixels)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glTexSubImage1D' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glTexSubImage1D(GLenum target, "
        "GLint level, GLint xoffset, GLsizei width, GLenum format, GLenum "
        "type, const void *pixels)': names 'void', which has no cute class "
        "yet.")

  @staticmethod
  def glTexSubImage2D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexSubImage2D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei
    height, GLenum format, GLenum type, const void *pixels)': names 'void',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glTexSubImage2D' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glTexSubImage2D(GLenum target, "
        "GLint level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei "
        "height, GLenum format, GLenum type, const void *pixels)': names "
        "'void', which has no cute class yet.")

  @staticmethod
  def glTexSubImage3D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTexSubImage3D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei
    width, GLsizei height, GLsizei depth, GLenum format, GLenum type, const
    void *pixels)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glTexSubImage3D' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glTexSubImage3D(GLenum target, "
        "GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei "
        "width, GLsizei height, GLsizei depth, GLenum format, GLenum type, "
        "const void *pixels)': names 'void', which has no cute class yet.")

  @staticmethod
  def glTextureSubImage1D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTextureSubImage1D(GLuint
    texture, GLint level, GLint xoffset, GLsizei width, GLenum format, GLenum
    type, const void *pixels)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glTextureSubImage1D' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glTextureSubImage1D(GLuint "
        "texture, GLint level, GLint xoffset, GLsizei width, GLenum format, "
        "GLenum type, const void *pixels)': names 'void', which has no cute "
        "class yet.")

  @staticmethod
  def glTextureSubImage2D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTextureSubImage2D(GLuint
    texture, GLint level, GLint xoffset, GLint yoffset, GLsizei width,
    GLsizei height, GLenum format, GLenum type, const void *pixels)': names
    'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glTextureSubImage2D' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glTextureSubImage2D(GLuint "
        "texture, GLint level, GLint xoffset, GLint yoffset, GLsizei width, "
        "GLsizei height, GLenum format, GLenum type, const void *pixels)': "
        "names 'void', which has no cute class yet.")

  @staticmethod
  def glTextureSubImage3D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glTextureSubImage3D(GLuint
    texture, GLint level, GLint xoffset, GLint yoffset, GLint zoffset,
    GLsizei width, GLsizei height, GLsizei depth, GLenum format, GLenum type,
    const void *pixels)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glTextureSubImage3D' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glTextureSubImage3D(GLuint "
        "texture, GLint level, GLint xoffset, GLint yoffset, GLint zoffset, "
        "GLsizei width, GLsizei height, GLsizei depth, GLenum format, "
        "GLenum type, const void *pixels)': names 'void', which has no cute "
        "class yet.")

  @staticmethod
  def glTransformFeedbackVaryings(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glTransformFeedbackVaryings(GLuint
    program, GLsizei count, const GLchar *const *varyings, GLenum
    bufferMode)': names 'GLchar *const', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glTransformFeedbackVaryings' "
        "has no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glTransformFeedbackVaryings(GLu"
        "int program, GLsizei count, const GLchar *const *varyings, GLenum "
        "bufferMode)': names 'GLchar *const', which has no cute class yet.")

  @staticmethod
  def glVertexArrayVertexBuffers(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexArrayVertexBuffers(GLuint
    vaobj, GLuint first, GLsizei count, const GLuint *buffers, const GLintptr
    *offsets, const GLsizei *strides)': takes the address of numbers,
    'GLintptr', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glVertexArrayVertexBuffers' "
        "has no cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glVertexArrayVertexBuffers(GLui"
        "nt vaobj, GLuint first, GLsizei count, const GLuint *buffers, "
        "const GLintptr *offsets, const GLsizei *strides)': takes the "
        "address of numbers, 'GLintptr', whose size is not the same on "
        "every system.")

  @staticmethod
  def glVertexAttribIPointer(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribIPointer(GLuint index,
    GLint size, GLenum type, GLsizei stride, const void *pointer)': names
    'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glVertexAttribIPointer' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glVertexAttribIPointer(GLuint "
        "index, GLint size, GLenum type, GLsizei stride, const void "
        "*pointer)': names 'void', which has no cute class yet.")

  @staticmethod
  def glVertexAttribLPointer(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribLPointer(GLuint index,
    GLint size, GLenum type, GLsizei stride, const void *pointer)': names
    'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glVertexAttribLPointer' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glVertexAttribLPointer(GLuint "
        "index, GLint size, GLenum type, GLsizei stride, const void "
        "*pointer)': names 'void', which has no cute class yet.")

  @staticmethod
  def glVertexAttribPointer(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGLFunctions_4_5_Compatibility::glVertexAttribPointer(GLuint index,
    GLint size, GLenum type, GLboolean normalized, GLsizei stride, const void
    *pointer)': names 'void', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glVertexAttribPointer' has no "
        "cute function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glVertexAttribPointer(GLuint "
        "index, GLint size, GLenum type, GLboolean normalized, GLsizei "
        "stride, const void *pointer)': names 'void', which has no cute "
        "class yet.")

  @staticmethod
  def glVertexPointer(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glVertexPointer(GLint
    size, GLenum type, GLsizei stride, const void *pointer)': names 'void',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glVertexPointer' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glVertexPointer(GLint size, "
        "GLenum type, GLsizei stride, const void *pointer)': names 'void', "
        "which has no cute class yet.")

  @staticmethod
  def glWaitSync(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_5_Compatibility::glWaitSync(GLsync sync,
    GLbitfield flags, GLuint64 timeout)': names 'struct __GLsync', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_Compatibility.glWaitSync' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_4_5_Compatibility::glWaitSync(GLsync sync, "
        "GLbitfield flags, GLuint64 timeout)': names 'struct __GLsync', "
        "which has no cute class yet.")
