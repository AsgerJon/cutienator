"""
QOpenGLFunctions_4_4_Compatibility binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/qopenglfunctions_4_4_compatibility.h, Qt 6.12.0. Changes made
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
  from typing import Optional, Tuple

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


class QOpenGLFunctions_4_4_Compatibility(QAbstractOpenGLFunctions):
  """
  The cute side of Qt's QOpenGLFunctions_4_4_Compatibility: a plain Python
  object standing in front of one C++ QOpenGLFunctions_4_4_Compatibility.

  It is built on the cute 'QAbstractOpenGLFunctions', as Qt's
  QOpenGLFunctions_4_4_Compatibility is built on Qt's
  QAbstractOpenGLFunctions, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_4_4_Compatibility that has a ritual
  and that Python can call so far, 957 names in all:
  'initializeOpenGLFunctions', 'glViewport', 'glDepthRange', 'glIsEnabled',
  'glGetTexLevelParameteriv', 'glGetTexLevelParameterfv',
  'glGetTexParameteriv', 'glGetTexParameterfv', 'glGetTexImage',
  'glGetString', 'glGetIntegerv', 'glGetFloatv', 'glGetError',
  'glGetDoublev', 'glGetBooleanv', 'glReadPixels', 'glReadBuffer',
  'glPixelStorei', 'glPixelStoref', 'glDepthFunc', 'glStencilOp',
  'glStencilFunc', 'glLogicOp', 'glBlendFunc', 'glFlush', 'glFinish',
  'glEnable', 'glDisable', 'glDepthMask', 'glColorMask', 'glStencilMask',
  'glClearDepth', 'glClearStencil', 'glClearColor', 'glClear',
  'glDrawBuffer', 'glTexImage2D', 'glTexImage1D', 'glTexParameteriv',
  'glTexParameteri', 'glTexParameterfv', 'glTexParameterf', 'glScissor',
  'glPolygonMode', 'glPointSize', 'glLineWidth', 'glHint', 'glFrontFace',
  'glCullFace', 'glIsTexture', 'glGenTextures', 'glDeleteTextures',
  'glBindTexture', 'glTexSubImage2D', 'glTexSubImage1D',
  'glCopyTexSubImage2D', 'glCopyTexSubImage1D', 'glCopyTexImage2D',
  'glCopyTexImage1D', 'glPolygonOffset', 'glDrawElements', 'glDrawArrays',
  'glBlendColor', 'glBlendEquation', 'glCopyTexSubImage3D',
  'glTexSubImage3D', 'glTexImage3D', 'glDrawRangeElements',
  'glGetCompressedTexImage', 'glCompressedTexSubImage1D',
  'glCompressedTexSubImage2D', 'glCompressedTexSubImage3D',
  'glCompressedTexImage1D', 'glCompressedTexImage2D',
  'glCompressedTexImage3D', 'glSampleCoverage', 'glActiveTexture',
  'glPointParameteriv', 'glPointParameteri', 'glPointParameterfv',
  'glPointParameterf', 'glMultiDrawElements', 'glMultiDrawArrays',
  'glBlendFuncSeparate', 'glGetBufferPointerv', 'glGetBufferParameteriv',
  'glUnmapBuffer', 'glMapBuffer', 'glGetBufferSubData', 'glBufferSubData',
  'glBufferData', 'glIsBuffer', 'glGenBuffers', 'glDeleteBuffers',
  'glBindBuffer', 'glGetQueryObjectuiv', 'glGetQueryObjectiv',
  'glGetQueryiv', 'glEndQuery', 'glBeginQuery', 'glIsQuery',
  'glDeleteQueries', 'glGenQueries', 'glVertexAttribPointer',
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
  'glClearTexImage', 'glBufferStorage', 'glTranslatef', 'glTranslated',
  'glScalef', 'glScaled', 'glRotatef', 'glRotated', 'glPushMatrix',
  'glPopMatrix', 'glOrtho', 'glMultMatrixd', 'glMultMatrixf', 'glMatrixMode',
  'glLoadMatrixd', 'glLoadMatrixf', 'glLoadIdentity', 'glFrustum',
  'glIsList', 'glGetTexGeniv', 'glGetTexGenfv', 'glGetTexGendv',
  'glGetTexEnviv', 'glGetTexEnvfv', 'glGetPolygonStipple',
  'glGetPixelMapusv', 'glGetPixelMapuiv', 'glGetPixelMapfv',
  'glGetMaterialiv', 'glGetMaterialfv', 'glGetMapiv', 'glGetMapfv',
  'glGetMapdv', 'glGetLightiv', 'glGetLightfv', 'glGetClipPlane',
  'glDrawPixels', 'glCopyPixels', 'glPixelMapusv', 'glPixelMapuiv',
  'glPixelMapfv', 'glPixelTransferi', 'glPixelTransferf', 'glPixelZoom',
  'glAlphaFunc', 'glEvalPoint2', 'glEvalMesh2', 'glEvalPoint1',
  'glEvalMesh1', 'glEvalCoord2fv', 'glEvalCoord2f', 'glEvalCoord2dv',
  'glEvalCoord2d', 'glEvalCoord1fv', 'glEvalCoord1f', 'glEvalCoord1dv',
  'glEvalCoord1d', 'glMapGrid2f', 'glMapGrid2d', 'glMapGrid1f',
  'glMapGrid1d', 'glMap2f', 'glMap2d', 'glMap1f', 'glMap1d', 'glPushAttrib',
  'glPopAttrib', 'glAccum', 'glIndexMask', 'glClearIndex', 'glClearAccum',
  'glPushName', 'glPopName', 'glPassThrough', 'glLoadName', 'glInitNames',
  'glRenderMode', 'glSelectBuffer', 'glFeedbackBuffer', 'glTexGeniv',
  'glTexGeni', 'glTexGenfv', 'glTexGenf', 'glTexGendv', 'glTexGend',
  'glTexEnviv', 'glTexEnvi', 'glTexEnvfv', 'glTexEnvf', 'glShadeModel',
  'glPolygonStipple', 'glMaterialiv', 'glMateriali', 'glMaterialfv',
  'glMaterialf', 'glLineStipple', 'glLightModeliv', 'glLightModeli',
  'glLightModelfv', 'glLightModelf', 'glLightiv', 'glLighti', 'glLightfv',
  'glLightf', 'glFogiv', 'glFogi', 'glFogfv', 'glFogf', 'glColorMaterial',
  'glClipPlane', 'glVertex4sv', 'glVertex4s', 'glVertex4iv', 'glVertex4i',
  'glVertex4fv', 'glVertex4f', 'glVertex4dv', 'glVertex4d', 'glVertex3sv',
  'glVertex3s', 'glVertex3iv', 'glVertex3i', 'glVertex3fv', 'glVertex3f',
  'glVertex3dv', 'glVertex3d', 'glVertex2sv', 'glVertex2s', 'glVertex2iv',
  'glVertex2i', 'glVertex2fv', 'glVertex2f', 'glVertex2dv', 'glVertex2d',
  'glTexCoord4sv', 'glTexCoord4s', 'glTexCoord4iv', 'glTexCoord4i',
  'glTexCoord4fv', 'glTexCoord4f', 'glTexCoord4dv', 'glTexCoord4d',
  'glTexCoord3sv', 'glTexCoord3s', 'glTexCoord3iv', 'glTexCoord3i',
  'glTexCoord3fv', 'glTexCoord3f', 'glTexCoord3dv', 'glTexCoord3d',
  'glTexCoord2sv', 'glTexCoord2s', 'glTexCoord2iv', 'glTexCoord2i',
  'glTexCoord2fv', 'glTexCoord2f', 'glTexCoord2dv', 'glTexCoord2d',
  'glTexCoord1sv', 'glTexCoord1s', 'glTexCoord1iv', 'glTexCoord1i',
  'glTexCoord1fv', 'glTexCoord1f', 'glTexCoord1dv', 'glTexCoord1d',
  'glRectsv', 'glRects', 'glRectiv', 'glRecti', 'glRectfv', 'glRectf',
  'glRectdv', 'glRectd', 'glRasterPos4sv', 'glRasterPos4s', 'glRasterPos4iv',
  'glRasterPos4i', 'glRasterPos4fv', 'glRasterPos4f', 'glRasterPos4dv',
  'glRasterPos4d', 'glRasterPos3sv', 'glRasterPos3s', 'glRasterPos3iv',
  'glRasterPos3i', 'glRasterPos3fv', 'glRasterPos3f', 'glRasterPos3dv',
  'glRasterPos3d', 'glRasterPos2sv', 'glRasterPos2s', 'glRasterPos2iv',
  'glRasterPos2i', 'glRasterPos2fv', 'glRasterPos2f', 'glRasterPos2dv',
  'glRasterPos2d', 'glNormal3sv', 'glNormal3s', 'glNormal3iv', 'glNormal3i',
  'glNormal3fv', 'glNormal3f', 'glNormal3dv', 'glNormal3d', 'glNormal3bv',
  'glNormal3b', 'glIndexsv', 'glIndexs', 'glIndexiv', 'glIndexi',
  'glIndexfv', 'glIndexf', 'glIndexdv', 'glIndexd', 'glEnd', 'glEdgeFlagv',
  'glEdgeFlag', 'glColor4usv', 'glColor4us', 'glColor4uiv', 'glColor4ui',
  'glColor4ubv', 'glColor4ub', 'glColor4sv', 'glColor4s', 'glColor4iv',
  'glColor4i', 'glColor4fv', 'glColor4f', 'glColor4dv', 'glColor4d',
  'glColor4bv', 'glColor4b', 'glColor3usv', 'glColor3us', 'glColor3uiv',
  'glColor3ui', 'glColor3ubv', 'glColor3ub', 'glColor3sv', 'glColor3s',
  'glColor3iv', 'glColor3i', 'glColor3fv', 'glColor3f', 'glColor3dv',
  'glColor3d', 'glColor3bv', 'glColor3b', 'glBitmap', 'glBegin',
  'glListBase', 'glGenLists', 'glDeleteLists', 'glCallLists', 'glCallList',
  'glEndList', 'glNewList', 'glPushClientAttrib', 'glPopClientAttrib',
  'glIndexubv', 'glIndexub', 'glPrioritizeTextures', 'glAreTexturesResident',
  'glVertexPointer', 'glTexCoordPointer', 'glNormalPointer',
  'glInterleavedArrays', 'glGetPointerv', 'glIndexPointer',
  'glEnableClientState', 'glEdgeFlagPointer', 'glDisableClientState',
  'glColorPointer', 'glArrayElement', 'glColorTable',
  'glColorTableParameterfv', 'glColorTableParameteriv', 'glCopyColorTable',
  'glGetColorTable', 'glGetColorTableParameterfv',
  'glGetColorTableParameteriv', 'glColorSubTable', 'glCopyColorSubTable',
  'glConvolutionFilter1D', 'glConvolutionFilter2D',
  'glConvolutionParameterf', 'glConvolutionParameterfv',
  'glConvolutionParameteri', 'glConvolutionParameteriv',
  'glCopyConvolutionFilter1D', 'glCopyConvolutionFilter2D',
  'glGetConvolutionFilter', 'glGetConvolutionParameterfv',
  'glGetConvolutionParameteriv', 'glGetSeparableFilter',
  'glSeparableFilter2D', 'glGetHistogram', 'glGetHistogramParameterfv',
  'glGetHistogramParameteriv', 'glGetMinmax', 'glGetMinmaxParameterfv',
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
  'glWindowPos2f', 'glWindowPos2dv', 'glWindowPos2d',
  'glSecondaryColorPointer', 'glSecondaryColor3usv', 'glSecondaryColor3us',
  'glSecondaryColor3uiv', 'glSecondaryColor3ui', 'glSecondaryColor3ubv',
  'glSecondaryColor3ub', 'glSecondaryColor3sv', 'glSecondaryColor3s',
  'glSecondaryColor3iv', 'glSecondaryColor3i', 'glSecondaryColor3fv',
  'glSecondaryColor3f', 'glSecondaryColor3dv', 'glSecondaryColor3d',
  'glSecondaryColor3bv', 'glSecondaryColor3b', 'glFogCoordPointer',
  'glFogCoorddv', 'glFogCoordd', 'glFogCoordfv', 'glFogCoordf',
  'glSecondaryColorP3uiv', 'glSecondaryColorP3ui', 'glColorP4uiv',
  'glColorP4ui', 'glColorP3uiv', 'glColorP3ui', 'glNormalP3uiv',
  'glNormalP3ui', 'glMultiTexCoordP4uiv', 'glMultiTexCoordP4ui',
  'glMultiTexCoordP3uiv', 'glMultiTexCoordP3ui', 'glMultiTexCoordP2uiv',
  'glMultiTexCoordP2ui', 'glMultiTexCoordP1uiv', 'glMultiTexCoordP1ui',
  'glTexCoordP4uiv', 'glTexCoordP4ui', 'glTexCoordP3uiv', 'glTexCoordP3ui',
  'glTexCoordP2uiv', 'glTexCoordP2ui', 'glTexCoordP1uiv', 'glTexCoordP1ui',
  'glVertexP4uiv', 'glVertexP4ui', 'glVertexP3uiv', 'glVertexP3ui',
  'glVertexP2uiv', 'glVertexP2ui', 'isContextCompatible', 'versionProfile'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QOpenGLFunctions_4_4_Compatibility that Python can read are
  attributes, 23 in all: 'd_1_0_Core', 'd_1_1_Core', 'd_1_2_Core',
  'd_1_3_Core', 'd_1_4_Core', 'd_1_5_Core', 'd_2_0_Core', 'd_2_1_Core',
  'd_3_0_Core', 'd_3_1_Core', 'd_3_2_Core', 'd_3_3_Core', 'd_4_0_Core',
  'd_4_1_Core', 'd_4_2_Core', 'd_4_3_Core', 'd_4_4_Core', 'd_1_0_Deprecated',
  'd_1_1_Deprecated', 'd_1_2_Deprecated', 'd_1_3_Deprecated',
  'd_1_4_Deprecated', 'd_3_3_Deprecated'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QOpenGLFunctions_4_4_Compatibility::~QOpenGLFunctions_4_4_Compatibility(
    )': the destructor: Python never removes a C++
    QOpenGLFunctions_4_4_Compatibility.

  What to expect
  --------------

  - The C++ QOpenGLFunctions_4_4_Compatibility is created at the first use,
    not by 'QOpenGLFunctions_4_4_Compatibility(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOpenGLFunctions_4_4_Compatibility.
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
    QOpenGLFunctions_4_4_Compatibility::isContextCompatible(QOpenGLContext
    *context)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    context : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QOpenGLFunctions_4_4_Compatibility::isContextCompatible(
    #      QOpenGLContext *context)
    return Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19isContextCompatible'
        'EP14QOpenGLContext',
        CuteMixin._addressOf(context),
    )

  @staticmethod
  def versionProfile() -> QOpenGLVersionProfile:
    """
    Calls Qt's 'QOpenGLVersionProfile
    QOpenGLFunctions_4_4_Compatibility::versionProfile()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Returns
    -------

    QOpenGLVersionProfile
      A new cute QOpenGLVersionProfile around the copy Qt gave back. Python
      owns it.
    """
    #  QOpenGLVersionProfile
    #      QOpenGLFunctions_4_4_Compatibility::versionProfile()
    address = Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14versionProfileEv',
    )
    from . import QOpenGLVersionProfile
    return QOpenGLVersionProfile._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_4_4_Compatibility'

  #  A C++ QOpenGLFunctions_4_4_Compatibility Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QOpenGLFunctions_4_4_Compatibility'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLFunctions_4_4_Compatibility, each read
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
  d_1_0_Deprecated = Field()
  d_1_1_Deprecated = Field()
  d_1_2_Deprecated = Field()
  d_1_3_Deprecated = Field()
  d_1_4_Deprecated = Field()
  d_3_3_Deprecated = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_1_0_Core.GET
  def _getD_1_0_Core(self) -> Optional[QOpenGLFunctions_1_0_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_0_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_1_0_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_0_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_1_0_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_4_Compatibility10d_1_0_Core',
    )
    from . import QOpenGLFunctions_1_0_CoreBackend
    return QOpenGLFunctions_1_0_CoreBackend._cuteAt(address)

  @d_1_1_Core.GET
  def _getD_1_1_Core(self) -> Optional[QOpenGLFunctions_1_1_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_1_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_1_1_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_1_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_1_1_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_4_Compatibility10d_1_1_Core',
    )
    from . import QOpenGLFunctions_1_1_CoreBackend
    return QOpenGLFunctions_1_1_CoreBackend._cuteAt(address)

  @d_1_2_Core.GET
  def _getD_1_2_Core(self) -> Optional[QOpenGLFunctions_1_2_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_2_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_1_2_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_2_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_1_2_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_4_Compatibility10d_1_2_Core',
    )
    from . import QOpenGLFunctions_1_2_CoreBackend
    return QOpenGLFunctions_1_2_CoreBackend._cuteAt(address)

  @d_1_3_Core.GET
  def _getD_1_3_Core(self) -> Optional[QOpenGLFunctions_1_3_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_3_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_1_3_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_3_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_1_3_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_4_Compatibility10d_1_3_Core',
    )
    from . import QOpenGLFunctions_1_3_CoreBackend
    return QOpenGLFunctions_1_3_CoreBackend._cuteAt(address)

  @d_1_4_Core.GET
  def _getD_1_4_Core(self) -> Optional[QOpenGLFunctions_1_4_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_4_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_1_4_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_4_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_1_4_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_4_Compatibility10d_1_4_Core',
    )
    from . import QOpenGLFunctions_1_4_CoreBackend
    return QOpenGLFunctions_1_4_CoreBackend._cuteAt(address)

  @d_1_5_Core.GET
  def _getD_1_5_Core(self) -> Optional[QOpenGLFunctions_1_5_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_5_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_1_5_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_5_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_1_5_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_4_Compatibility10d_1_5_Core',
    )
    from . import QOpenGLFunctions_1_5_CoreBackend
    return QOpenGLFunctions_1_5_CoreBackend._cuteAt(address)

  @d_2_0_Core.GET
  def _getD_2_0_Core(self) -> Optional[QOpenGLFunctions_2_0_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_2_0_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_2_0_Core'.
    """
    #  reads the data member QOpenGLFunctions_2_0_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_2_0_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_4_Compatibility10d_2_0_Core',
    )
    from . import QOpenGLFunctions_2_0_CoreBackend
    return QOpenGLFunctions_2_0_CoreBackend._cuteAt(address)

  @d_2_1_Core.GET
  def _getD_2_1_Core(self) -> Optional[QOpenGLFunctions_2_1_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_2_1_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_2_1_Core'.
    """
    #  reads the data member QOpenGLFunctions_2_1_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_2_1_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_4_Compatibility10d_2_1_Core',
    )
    from . import QOpenGLFunctions_2_1_CoreBackend
    return QOpenGLFunctions_2_1_CoreBackend._cuteAt(address)

  @d_3_0_Core.GET
  def _getD_3_0_Core(self) -> Optional[QOpenGLFunctions_3_0_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_3_0_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_3_0_Core'.
    """
    #  reads the data member QOpenGLFunctions_3_0_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_3_0_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_4_Compatibility10d_3_0_Core',
    )
    from . import QOpenGLFunctions_3_0_CoreBackend
    return QOpenGLFunctions_3_0_CoreBackend._cuteAt(address)

  @d_3_1_Core.GET
  def _getD_3_1_Core(self) -> Optional[QOpenGLFunctions_3_1_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_3_1_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_3_1_Core'.
    """
    #  reads the data member QOpenGLFunctions_3_1_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_3_1_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_4_Compatibility10d_3_1_Core',
    )
    from . import QOpenGLFunctions_3_1_CoreBackend
    return QOpenGLFunctions_3_1_CoreBackend._cuteAt(address)

  @d_3_2_Core.GET
  def _getD_3_2_Core(self) -> Optional[QOpenGLFunctions_3_2_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_3_2_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_3_2_Core'.
    """
    #  reads the data member QOpenGLFunctions_3_2_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_3_2_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_4_Compatibility10d_3_2_Core',
    )
    from . import QOpenGLFunctions_3_2_CoreBackend
    return QOpenGLFunctions_3_2_CoreBackend._cuteAt(address)

  @d_3_3_Core.GET
  def _getD_3_3_Core(self) -> Optional[QOpenGLFunctions_3_3_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_3_3_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_3_3_Core'.
    """
    #  reads the data member QOpenGLFunctions_3_3_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_3_3_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_4_Compatibility10d_3_3_Core',
    )
    from . import QOpenGLFunctions_3_3_CoreBackend
    return QOpenGLFunctions_3_3_CoreBackend._cuteAt(address)

  @d_4_0_Core.GET
  def _getD_4_0_Core(self) -> Optional[QOpenGLFunctions_4_0_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_4_0_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_4_0_Core'.
    """
    #  reads the data member QOpenGLFunctions_4_0_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_4_0_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_4_Compatibility10d_4_0_Core',
    )
    from . import QOpenGLFunctions_4_0_CoreBackend
    return QOpenGLFunctions_4_0_CoreBackend._cuteAt(address)

  @d_4_1_Core.GET
  def _getD_4_1_Core(self) -> Optional[QOpenGLFunctions_4_1_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_4_1_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_4_1_Core'.
    """
    #  reads the data member QOpenGLFunctions_4_1_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_4_1_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_4_Compatibility10d_4_1_Core',
    )
    from . import QOpenGLFunctions_4_1_CoreBackend
    return QOpenGLFunctions_4_1_CoreBackend._cuteAt(address)

  @d_4_2_Core.GET
  def _getD_4_2_Core(self) -> Optional[QOpenGLFunctions_4_2_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_4_2_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_4_2_Core'.
    """
    #  reads the data member QOpenGLFunctions_4_2_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_4_2_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_4_Compatibility10d_4_2_Core',
    )
    from . import QOpenGLFunctions_4_2_CoreBackend
    return QOpenGLFunctions_4_2_CoreBackend._cuteAt(address)

  @d_4_3_Core.GET
  def _getD_4_3_Core(self) -> Optional[QOpenGLFunctions_4_3_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_4_3_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_4_3_Core'.
    """
    #  reads the data member QOpenGLFunctions_4_3_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_4_3_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_4_Compatibility10d_4_3_Core',
    )
    from . import QOpenGLFunctions_4_3_CoreBackend
    return QOpenGLFunctions_4_3_CoreBackend._cuteAt(address)

  @d_4_4_Core.GET
  def _getD_4_4_Core(self) -> Optional[QOpenGLFunctions_4_4_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_4_4_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_4_4_Core'.
    """
    #  reads the data member QOpenGLFunctions_4_4_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_4_4_Core
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_4_Compatibility10d_4_4_Core',
    )
    from . import QOpenGLFunctions_4_4_CoreBackend
    return QOpenGLFunctions_4_4_CoreBackend._cuteAt(address)

  @d_1_0_Deprecated.GET
  def _getD_1_0_Deprecated(
      self,
  ) -> Optional[QOpenGLFunctions_1_0_DeprecatedBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_0_DeprecatedBackend *
    QOpenGLFunctions_4_4_Compatibility::d_1_0_Deprecated'.
    """
    #  reads the data member QOpenGLFunctions_1_0_DeprecatedBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_1_0_Deprecated
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_4_Compatibility16d_1_0_Deprecated',
    )
    from . import QOpenGLFunctions_1_0_DeprecatedBackend
    return QOpenGLFunctions_1_0_DeprecatedBackend._cuteAt(address)

  @d_1_1_Deprecated.GET
  def _getD_1_1_Deprecated(
      self,
  ) -> Optional[QOpenGLFunctions_1_1_DeprecatedBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_1_DeprecatedBackend *
    QOpenGLFunctions_4_4_Compatibility::d_1_1_Deprecated'.
    """
    #  reads the data member QOpenGLFunctions_1_1_DeprecatedBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_1_1_Deprecated
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_4_Compatibility16d_1_1_Deprecated',
    )
    from . import QOpenGLFunctions_1_1_DeprecatedBackend
    return QOpenGLFunctions_1_1_DeprecatedBackend._cuteAt(address)

  @d_1_2_Deprecated.GET
  def _getD_1_2_Deprecated(
      self,
  ) -> Optional[QOpenGLFunctions_1_2_DeprecatedBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_2_DeprecatedBackend *
    QOpenGLFunctions_4_4_Compatibility::d_1_2_Deprecated'.
    """
    #  reads the data member QOpenGLFunctions_1_2_DeprecatedBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_1_2_Deprecated
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_4_Compatibility16d_1_2_Deprecated',
    )
    from . import QOpenGLFunctions_1_2_DeprecatedBackend
    return QOpenGLFunctions_1_2_DeprecatedBackend._cuteAt(address)

  @d_1_3_Deprecated.GET
  def _getD_1_3_Deprecated(
      self,
  ) -> Optional[QOpenGLFunctions_1_3_DeprecatedBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_3_DeprecatedBackend *
    QOpenGLFunctions_4_4_Compatibility::d_1_3_Deprecated'.
    """
    #  reads the data member QOpenGLFunctions_1_3_DeprecatedBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_1_3_Deprecated
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_4_Compatibility16d_1_3_Deprecated',
    )
    from . import QOpenGLFunctions_1_3_DeprecatedBackend
    return QOpenGLFunctions_1_3_DeprecatedBackend._cuteAt(address)

  @d_1_4_Deprecated.GET
  def _getD_1_4_Deprecated(
      self,
  ) -> Optional[QOpenGLFunctions_1_4_DeprecatedBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_4_DeprecatedBackend *
    QOpenGLFunctions_4_4_Compatibility::d_1_4_Deprecated'.
    """
    #  reads the data member QOpenGLFunctions_1_4_DeprecatedBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_1_4_Deprecated
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_4_Compatibility16d_1_4_Deprecated',
    )
    from . import QOpenGLFunctions_1_4_DeprecatedBackend
    return QOpenGLFunctions_1_4_DeprecatedBackend._cuteAt(address)

  @d_3_3_Deprecated.GET
  def _getD_3_3_Deprecated(
      self,
  ) -> Optional[QOpenGLFunctions_3_3_DeprecatedBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_3_3_DeprecatedBackend *
    QOpenGLFunctions_4_4_Compatibility::d_3_3_Deprecated'.
    """
    #  reads the data member QOpenGLFunctions_3_3_DeprecatedBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_3_3_Deprecated
    address = self.uglySide.call(
        'ritual_get_34QOpenGLFunctions_4_4_Compatibility16d_3_3_Deprecated',
    )
    from . import QOpenGLFunctions_3_3_DeprecatedBackend
    return QOpenGLFunctions_3_3_DeprecatedBackend._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_1_0_Core.SET
  def _setD_1_0_Core(self, value: QOpenGLFunctions_1_0_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_0_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_1_0_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_0_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_0_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_0_Core', value, QOpenGLFunctions_1_0_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_0_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_1_0_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_4_Compatibility10d_1_0_Core',
        self._addressOf(value),
    )

  @d_1_1_Core.SET
  def _setD_1_1_Core(self, value: QOpenGLFunctions_1_1_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_1_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_1_1_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_1_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_1_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_1_Core', value, QOpenGLFunctions_1_1_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_1_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_1_1_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_4_Compatibility10d_1_1_Core',
        self._addressOf(value),
    )

  @d_1_2_Core.SET
  def _setD_1_2_Core(self, value: QOpenGLFunctions_1_2_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_2_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_1_2_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_2_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_2_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_2_Core', value, QOpenGLFunctions_1_2_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_2_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_1_2_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_4_Compatibility10d_1_2_Core',
        self._addressOf(value),
    )

  @d_1_3_Core.SET
  def _setD_1_3_Core(self, value: QOpenGLFunctions_1_3_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_3_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_1_3_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_3_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_3_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_3_Core', value, QOpenGLFunctions_1_3_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_3_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_1_3_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_4_Compatibility10d_1_3_Core',
        self._addressOf(value),
    )

  @d_1_4_Core.SET
  def _setD_1_4_Core(self, value: QOpenGLFunctions_1_4_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_4_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_1_4_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_4_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_4_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_4_Core', value, QOpenGLFunctions_1_4_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_4_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_1_4_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_4_Compatibility10d_1_4_Core',
        self._addressOf(value),
    )

  @d_1_5_Core.SET
  def _setD_1_5_Core(self, value: QOpenGLFunctions_1_5_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_5_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_1_5_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_5_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_5_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_5_Core', value, QOpenGLFunctions_1_5_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_5_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_1_5_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_4_Compatibility10d_1_5_Core',
        self._addressOf(value),
    )

  @d_2_0_Core.SET
  def _setD_2_0_Core(self, value: QOpenGLFunctions_2_0_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_2_0_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_2_0_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_2_0_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_2_0_CoreBackend, NoneType)):
      raise TypeException(
          'd_2_0_Core', value, QOpenGLFunctions_2_0_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_2_0_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_2_0_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_4_Compatibility10d_2_0_Core',
        self._addressOf(value),
    )

  @d_2_1_Core.SET
  def _setD_2_1_Core(self, value: QOpenGLFunctions_2_1_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_2_1_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_2_1_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_2_1_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_2_1_CoreBackend, NoneType)):
      raise TypeException(
          'd_2_1_Core', value, QOpenGLFunctions_2_1_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_2_1_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_2_1_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_4_Compatibility10d_2_1_Core',
        self._addressOf(value),
    )

  @d_3_0_Core.SET
  def _setD_3_0_Core(self, value: QOpenGLFunctions_3_0_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_3_0_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_3_0_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_3_0_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_3_0_CoreBackend, NoneType)):
      raise TypeException(
          'd_3_0_Core', value, QOpenGLFunctions_3_0_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_3_0_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_3_0_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_4_Compatibility10d_3_0_Core',
        self._addressOf(value),
    )

  @d_3_1_Core.SET
  def _setD_3_1_Core(self, value: QOpenGLFunctions_3_1_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_3_1_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_3_1_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_3_1_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_3_1_CoreBackend, NoneType)):
      raise TypeException(
          'd_3_1_Core', value, QOpenGLFunctions_3_1_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_3_1_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_3_1_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_4_Compatibility10d_3_1_Core',
        self._addressOf(value),
    )

  @d_3_2_Core.SET
  def _setD_3_2_Core(self, value: QOpenGLFunctions_3_2_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_3_2_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_3_2_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_3_2_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_3_2_CoreBackend, NoneType)):
      raise TypeException(
          'd_3_2_Core', value, QOpenGLFunctions_3_2_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_3_2_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_3_2_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_4_Compatibility10d_3_2_Core',
        self._addressOf(value),
    )

  @d_3_3_Core.SET
  def _setD_3_3_Core(self, value: QOpenGLFunctions_3_3_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_3_3_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_3_3_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_3_3_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_3_3_CoreBackend, NoneType)):
      raise TypeException(
          'd_3_3_Core', value, QOpenGLFunctions_3_3_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_3_3_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_3_3_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_4_Compatibility10d_3_3_Core',
        self._addressOf(value),
    )

  @d_4_0_Core.SET
  def _setD_4_0_Core(self, value: QOpenGLFunctions_4_0_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_4_0_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_4_0_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_4_0_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_4_0_CoreBackend, NoneType)):
      raise TypeException(
          'd_4_0_Core', value, QOpenGLFunctions_4_0_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_4_0_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_4_0_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_4_Compatibility10d_4_0_Core',
        self._addressOf(value),
    )

  @d_4_1_Core.SET
  def _setD_4_1_Core(self, value: QOpenGLFunctions_4_1_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_4_1_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_4_1_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_4_1_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_4_1_CoreBackend, NoneType)):
      raise TypeException(
          'd_4_1_Core', value, QOpenGLFunctions_4_1_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_4_1_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_4_1_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_4_Compatibility10d_4_1_Core',
        self._addressOf(value),
    )

  @d_4_2_Core.SET
  def _setD_4_2_Core(self, value: QOpenGLFunctions_4_2_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_4_2_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_4_2_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_4_2_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_4_2_CoreBackend, NoneType)):
      raise TypeException(
          'd_4_2_Core', value, QOpenGLFunctions_4_2_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_4_2_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_4_2_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_4_Compatibility10d_4_2_Core',
        self._addressOf(value),
    )

  @d_4_3_Core.SET
  def _setD_4_3_Core(self, value: QOpenGLFunctions_4_3_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_4_3_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_4_3_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_4_3_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_4_3_CoreBackend, NoneType)):
      raise TypeException(
          'd_4_3_Core', value, QOpenGLFunctions_4_3_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_4_3_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_4_3_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_4_Compatibility10d_4_3_Core',
        self._addressOf(value),
    )

  @d_4_4_Core.SET
  def _setD_4_4_Core(self, value: QOpenGLFunctions_4_4_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_4_4_CoreBackend *
    QOpenGLFunctions_4_4_Compatibility::d_4_4_Core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_4_4_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_4_4_CoreBackend, NoneType)):
      raise TypeException(
          'd_4_4_Core', value, QOpenGLFunctions_4_4_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_4_4_CoreBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_4_4_Core
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_4_Compatibility10d_4_4_Core',
        self._addressOf(value),
    )

  @d_1_0_Deprecated.SET
  def _setD_1_0_Deprecated(
      self,
      value: QOpenGLFunctions_1_0_DeprecatedBackend,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_0_DeprecatedBackend *
    QOpenGLFunctions_4_4_Compatibility::d_1_0_Deprecated'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_0_DeprecatedBackend
    if not isinstance(value, (QOpenGLFunctions_1_0_DeprecatedBackend, NoneType)):
      raise TypeException(
          'd_1_0_Deprecated', value, QOpenGLFunctions_1_0_DeprecatedBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_0_DeprecatedBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_1_0_Deprecated
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_4_Compatibility16d_1_0_Deprecated',
        self._addressOf(value),
    )

  @d_1_1_Deprecated.SET
  def _setD_1_1_Deprecated(
      self,
      value: QOpenGLFunctions_1_1_DeprecatedBackend,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_1_DeprecatedBackend *
    QOpenGLFunctions_4_4_Compatibility::d_1_1_Deprecated'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_1_DeprecatedBackend
    if not isinstance(value, (QOpenGLFunctions_1_1_DeprecatedBackend, NoneType)):
      raise TypeException(
          'd_1_1_Deprecated', value, QOpenGLFunctions_1_1_DeprecatedBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_1_DeprecatedBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_1_1_Deprecated
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_4_Compatibility16d_1_1_Deprecated',
        self._addressOf(value),
    )

  @d_1_2_Deprecated.SET
  def _setD_1_2_Deprecated(
      self,
      value: QOpenGLFunctions_1_2_DeprecatedBackend,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_2_DeprecatedBackend *
    QOpenGLFunctions_4_4_Compatibility::d_1_2_Deprecated'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_2_DeprecatedBackend
    if not isinstance(value, (QOpenGLFunctions_1_2_DeprecatedBackend, NoneType)):
      raise TypeException(
          'd_1_2_Deprecated', value, QOpenGLFunctions_1_2_DeprecatedBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_2_DeprecatedBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_1_2_Deprecated
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_4_Compatibility16d_1_2_Deprecated',
        self._addressOf(value),
    )

  @d_1_3_Deprecated.SET
  def _setD_1_3_Deprecated(
      self,
      value: QOpenGLFunctions_1_3_DeprecatedBackend,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_3_DeprecatedBackend *
    QOpenGLFunctions_4_4_Compatibility::d_1_3_Deprecated'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_3_DeprecatedBackend
    if not isinstance(value, (QOpenGLFunctions_1_3_DeprecatedBackend, NoneType)):
      raise TypeException(
          'd_1_3_Deprecated', value, QOpenGLFunctions_1_3_DeprecatedBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_3_DeprecatedBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_1_3_Deprecated
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_4_Compatibility16d_1_3_Deprecated',
        self._addressOf(value),
    )

  @d_1_4_Deprecated.SET
  def _setD_1_4_Deprecated(
      self,
      value: QOpenGLFunctions_1_4_DeprecatedBackend,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_4_DeprecatedBackend *
    QOpenGLFunctions_4_4_Compatibility::d_1_4_Deprecated'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_4_DeprecatedBackend
    if not isinstance(value, (QOpenGLFunctions_1_4_DeprecatedBackend, NoneType)):
      raise TypeException(
          'd_1_4_Deprecated', value, QOpenGLFunctions_1_4_DeprecatedBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_4_DeprecatedBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_1_4_Deprecated
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_4_Compatibility16d_1_4_Deprecated',
        self._addressOf(value),
    )

  @d_3_3_Deprecated.SET
  def _setD_3_3_Deprecated(
      self,
      value: QOpenGLFunctions_3_3_DeprecatedBackend,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_3_3_DeprecatedBackend *
    QOpenGLFunctions_4_4_Compatibility::d_3_3_Deprecated'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_3_3_DeprecatedBackend
    if not isinstance(value, (QOpenGLFunctions_3_3_DeprecatedBackend, NoneType)):
      raise TypeException(
          'd_3_3_Deprecated', value, QOpenGLFunctions_3_3_DeprecatedBackend, NoneType)
    #  writes the data member QOpenGLFunctions_3_3_DeprecatedBackend *
    #      QOpenGLFunctions_4_4_Compatibility::d_3_3_Deprecated
    self.uglySide.call(
        'ritual_set_34QOpenGLFunctions_4_4_Compatibility16d_3_3_Deprecated',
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
    'QOpenGLFunctions_4_4_Compatibility::QOpenGLFunctions_4_4_Compatibility(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html
    """
    #  QOpenGLFunctions_4_4_Compatibility::
    #      QOpenGLFunctions_4_4_Compatibility()
    self._noteCreation(
        QOpenGLFunctions_4_4_Compatibility, lambda: Rituals.callFrom(
            'QtOpenGL', 'ritual_ZN34QOpenGLFunctions_4_4_CompatibilityC1Ev',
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
    QOpenGLFunctions_4_4_Compatibility::initializeOpenGLFunctions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html
    """
    #  bool QOpenGLFunctions_4_4_Compatibility::initializeOpenGLFunctions()
    ritual = (
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25initializeOpenGLFun'
        'ctionsEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN34QOpenGLFunctions_4_4_Compatibility25initializeOpe'
          'nGLFunctionsEv')
    return self.uglySide.call(ritual)

  @overload(int, int, int, int)
  def glViewport(self, x: int, y: int, width: int, height: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glViewport(GLint x,
    GLint y, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glViewport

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
    #  void QOpenGLFunctions_4_4_Compatibility::glViewport(GLint x, GLint y,
    #      GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glViewportEiiii',
        x, y, width, height,
    )

  @overload(float, float)
  def glDepthRange(self, nearVal: float, farVal: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDepthRange(GLdouble nearVal,
    GLdouble farVal)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    nearVal : float
      Passed on as it is.

    farVal : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDepthRange(GLdouble
    #      nearVal, GLdouble farVal)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glDepthRangeEdd',
        nearVal, farVal,
    )

  @overload(int)
  def glIsEnabled(self, cap: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_4_Compatibility::glIsEnabled(GLenum cap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    cap : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_4_Compatibility::glIsEnabled(GLenum cap)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glIsEnabledEj', cap,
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
    QOpenGLFunctions_4_4_Compatibility::glGetTexLevelParameteriv(GLenum
    target, GLint level, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetTexLevelParameteriv(
    #      GLenum target, GLint level, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility24glGetTexLevelParame'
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
    QOpenGLFunctions_4_4_Compatibility::glGetTexLevelParameterfv(GLenum
    target, GLint level, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetTexLevelParameterfv(
    #      GLenum target, GLint level, GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility24glGetTexLevelParame'
        'terfvEjijPf',
        target, level, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetTexParameteriv(GLenum target,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetTexParameteriv(GLenum
    #      target, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glGetTexParameteriv'
        'EjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexParameterfv(self, target: int, pname: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetTexParameterfv(GLenum target,
    GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetTexParameterfv(GLenum
    #      target, GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glGetTexParameterfv'
        'EjjPf',
        target, pname, ctypes.addressof(params),
    )
    return params.value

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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glGetTexImage(GLenum
    target, GLint level, GLenum format, GLenum type, void *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetTexImage(GLenum target,
    #      GLint level, GLenum format, GLenum type, void *pixels)
    pixels = self._memoryOf(pixels, None, True)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glGetTexImageEjijjP'
        'v',
        target, level, format, type, pixels[0],
    )

  @overload(int)
  def glGetString(self, name: int) -> Optional[int]:
    """
    Calls Qt's 'const GLubyte
    *QOpenGLFunctions_4_4_Compatibility::glGetString(GLenum name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    name : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const GLubyte *', as a number; None when
      Qt gave back no address.
    """
    #  const GLubyte *QOpenGLFunctions_4_4_Compatibility::glGetString(GLenum
    #      name)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glGetStringEj', name,
    )

  @overload(int)
  def glGetIntegerv(self, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glGetIntegerv(GLenum
    pname, GLint *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'data', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetIntegerv(GLenum pname,
    #      GLint *data)
    data = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glGetIntegervEjPi',
        pname, ctypes.addressof(data),
    )
    return data.value

  @overload(int)
  def glGetFloatv(self, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glGetFloatv(GLenum
    pname, GLfloat *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'data', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetFloatv(GLenum pname,
    #      GLfloat *data)
    data = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glGetFloatvEjPf',
        pname, ctypes.addressof(data),
    )
    return data.value

  def glGetError(self) -> int:
    """
    Calls Qt's 'GLenum QOpenGLFunctions_4_4_Compatibility::glGetError()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glGetError
    """
    #  GLenum QOpenGLFunctions_4_4_Compatibility::glGetError()
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glGetErrorEv',
    )

  @overload(int)
  def glGetDoublev(self, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glGetDoublev(GLenum
    pname, GLdouble *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'data', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetDoublev(GLenum pname,
    #      GLdouble *data)
    data = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glGetDoublevEjPd',
        pname, ctypes.addressof(data),
    )
    return data.value

  @overload(int)
  def glGetBooleanv(self, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glGetBooleanv(GLenum
    pname, GLboolean *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'data', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetBooleanv(GLenum pname,
    #      GLboolean *data)
    data = ctypes.c_ubyte()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glGetBooleanvEjPh',
        pname, ctypes.addressof(data),
    )
    return data.value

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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glReadPixels(GLint
    x, GLint y, GLsizei width, GLsizei height, GLenum format, GLenum type,
    void *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glReadPixels(GLint x, GLint
    #      y, GLsizei width, GLsizei height, GLenum format, GLenum type, void
    #      *pixels)
    pixels = self._memoryOf(pixels, None, True)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glReadPixelsEiiiijj'
        'Pv',
        x, y, width, height, format, type, pixels[0],
    )

  @overload(int)
  def glReadBuffer(self, src: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glReadBuffer(GLenum
    src)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    src : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glReadBuffer(GLenum src)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glReadBufferEj', src,
    )

  @overload(int, int)
  def glPixelStorei(self, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glPixelStorei(GLenum
    pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPixelStorei(GLenum pname,
    #      GLint param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glPixelStoreiEji',
        pname, param,
    )

  @overload(int, float)
  def glPixelStoref(self, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glPixelStoref(GLenum
    pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPixelStoref(GLenum pname,
    #      GLfloat param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glPixelStorefEjf',
        pname, param,
    )

  @overload(int)
  def glDepthFunc(self, func: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glDepthFunc(GLenum
    func)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    func : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDepthFunc(GLenum func)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glDepthFuncEj', func,
    )

  @overload(int, int, int)
  def glStencilOp(self, fail: int, zfail: int, zpass: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glStencilOp(GLenum
    fail, GLenum zfail, GLenum zpass)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    fail : int
      Passed on as it is.

    zfail : int
      Passed on as it is.

    zpass : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glStencilOp(GLenum fail,
    #      GLenum zfail, GLenum zpass)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glStencilOpEjjj',
        fail, zfail, zpass,
    )

  @overload(int, int, int)
  def glStencilFunc(self, func: int, ref: int, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glStencilFunc(GLenum
    func, GLint ref, GLuint mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    func : int
      Passed on as it is.

    ref : int
      Passed on as it is.

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glStencilFunc(GLenum func,
    #      GLint ref, GLuint mask)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glStencilFuncEjij',
        func, ref, mask,
    )

  @overload(int)
  def glLogicOp(self, opcode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glLogicOp(GLenum
    opcode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glLogicOp

    Parameters
    ----------

    opcode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glLogicOp(GLenum opcode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glLogicOpEj', opcode,
    )

  @overload(int, int)
  def glBlendFunc(self, sfactor: int, dfactor: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glBlendFunc(GLenum
    sfactor, GLenum dfactor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    sfactor : int
      Passed on as it is.

    dfactor : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBlendFunc(GLenum sfactor,
    #      GLenum dfactor)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glBlendFuncEjj',
        sfactor, dfactor,
    )

  def glFlush(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glFlush()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glFlush
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glFlush()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility7glFlushEv',
    )

  def glFinish(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glFinish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glFinish
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glFinish()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility8glFinishEv',
    )

  @overload(int)
  def glEnable(self, cap: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glEnable(GLenum
    cap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glEnable

    Parameters
    ----------

    cap : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glEnable(GLenum cap)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility8glEnableEj', cap,
    )

  @overload(int)
  def glDisable(self, cap: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glDisable(GLenum
    cap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glDisable

    Parameters
    ----------

    cap : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDisable(GLenum cap)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glDisableEj', cap,
    )

  @overload(int)
  def glDepthMask(self, flag: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDepthMask(GLboolean flag)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    flag : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDepthMask(GLboolean flag)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glDepthMaskEh', flag,
    )

  @overload(int, int, int, int)
  def glColorMask(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glColorMask(GLboolean red, GLboolean
    green, GLboolean blue, GLboolean alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glColorMask(GLboolean red,
    #      GLboolean green, GLboolean blue, GLboolean alpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glColorMaskEhhhh',
        red, green, blue, alpha,
    )

  @overload(int)
  def glStencilMask(self, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glStencilMask(GLuint
    mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glStencilMask(GLuint mask)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glStencilMaskEj',
        mask,
    )

  @overload(float)
  def glClearDepth(self, depth: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glClearDepth(GLdouble depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    depth : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glClearDepth(GLdouble depth)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glClearDepthEd',
        depth,
    )

  @overload(int)
  def glClearStencil(self, s: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glClearStencil(GLint
    s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    s : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glClearStencil(GLint s)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glClearStencilEi', s,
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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glClearColor(GLfloat
    red, GLfloat green, GLfloat blue, GLfloat alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glClearColor(GLfloat red,
    #      GLfloat green, GLfloat blue, GLfloat alpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glClearColorEffff',
        red, green, blue, alpha,
    )

  @overload(int)
  def glClear(self, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glClear(GLbitfield
    mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glClear

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glClear(GLbitfield mask)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility7glClearEj', mask,
    )

  @overload(int)
  def glDrawBuffer(self, buf: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glDrawBuffer(GLenum
    buf)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    buf : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDrawBuffer(GLenum buf)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glDrawBufferEj', buf,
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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexImage2D(GLenum
    target, GLint level, GLint internalformat, GLsizei width, GLsizei height,
    GLint border, GLenum format, GLenum type, const void *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexImage2D(GLenum target,
    #      GLint level, GLint internalformat, GLsizei width, GLsizei height,
    #      GLint border, GLenum format, GLenum type, const void *pixels)
    pixels = self._memoryOf(pixels, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glTexImage2DEjiiiii'
        'jjPKv',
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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexImage1D(GLenum
    target, GLint level, GLint internalformat, GLsizei width, GLint border,
    GLenum format, GLenum type, const void *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexImage1D(GLenum target,
    #      GLint level, GLint internalformat, GLsizei width, GLint border,
    #      GLenum format, GLenum type, const void *pixels)
    pixels = self._memoryOf(pixels, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glTexImage1DEjiiiij'
        'jPKv',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glTexParameteriv(GLenum target,
    GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexParameteriv(GLenum
    #      target, GLenum pname, const GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glTexParameterivEjj'
        'PKi',
        target, pname, params[0],
    )

  @overload(int, int, int)
  def glTexParameteri(self, target: int, pname: int, param: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glTexParameteri(GLenum target, GLenum
    pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexParameteri(GLenum
    #      target, GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glTexParameteriEjji',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glTexParameterfv(GLenum target,
    GLenum pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexParameterfv(GLenum
    #      target, GLenum pname, const GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glTexParameterfvEjj'
        'PKf',
        target, pname, params[0],
    )

  @overload(int, int, float)
  def glTexParameterf(self, target: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glTexParameterf(GLenum target, GLenum
    pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexParameterf(GLenum
    #      target, GLenum pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glTexParameterfEjjf',
        target, pname, param,
    )

  @overload(int, int, int, int)
  def glScissor(self, x: int, y: int, width: int, height: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glScissor(GLint x,
    GLint y, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glScissor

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
    #  void QOpenGLFunctions_4_4_Compatibility::glScissor(GLint x, GLint y,
    #      GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glScissorEiiii',
        x, y, width, height,
    )

  @overload(int, int)
  def glPolygonMode(self, face: int, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glPolygonMode(GLenum
    face, GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    face : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPolygonMode(GLenum face,
    #      GLenum mode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glPolygonModeEjj',
        face, mode,
    )

  @overload(float)
  def glPointSize(self, size: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glPointSize(GLfloat
    size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    size : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPointSize(GLfloat size)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glPointSizeEf', size,
    )

  @overload(float)
  def glLineWidth(self, width: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glLineWidth(GLfloat
    width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    width : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glLineWidth(GLfloat width)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glLineWidthEf',
        width,
    )

  @overload(int, int)
  def glHint(self, target: int, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glHint(GLenum
    target, GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glHint

    Parameters
    ----------

    target : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glHint(GLenum target, GLenum
    #      mode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility6glHintEjj',
        target, mode,
    )

  @overload(int)
  def glFrontFace(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glFrontFace(GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glFrontFace(GLenum mode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glFrontFaceEj', mode,
    )

  @overload(int)
  def glCullFace(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glCullFace(GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glCullFace

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glCullFace(GLenum mode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glCullFaceEj', mode,
    )

  @overload(int)
  def glIsTexture(self, texture: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_4_Compatibility::glIsTexture(GLuint texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_4_Compatibility::glIsTexture(GLuint
    #      texture)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glIsTextureEj',
        texture,
    )

  @overload(int)
  def glGenTextures(self, n: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGenTextures(GLsizei n, GLuint
    *textures)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'textures', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGenTextures(GLsizei n,
    #      GLuint *textures)
    textures = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glGenTexturesEiPj',
        n, ctypes.addressof(textures),
    )
    return textures.value

  @overload(int, object)
  def glDeleteTextures(self, n: int, textures: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDeleteTextures(GLsizei n, const
    GLuint *textures)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    textures : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDeleteTextures(GLsizei n,
    #      const GLuint *textures)
    textures = self._memoryOf(textures, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glDeleteTexturesEiP'
        'Kj',
        n, textures[0],
    )

  @overload(int, int)
  def glBindTexture(self, target: int, texture: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glBindTexture(GLenum
    target, GLuint texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    texture : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBindTexture(GLenum target,
    #      GLuint texture)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glBindTextureEjj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glTexSubImage2D(GLenum target, GLint
    level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei height,
    GLenum format, GLenum type, const void *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexSubImage2D(GLenum
    #      target, GLint level, GLint xoffset, GLint yoffset, GLsizei width,
    #      GLsizei height, GLenum format, GLenum type, const void *pixels)
    pixels = self._memoryOf(pixels, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glTexSubImage2DEjii'
        'iiijjPKv',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glTexSubImage1D(GLenum target, GLint
    level, GLint xoffset, GLsizei width, GLenum format, GLenum type, const
    void *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexSubImage1D(GLenum
    #      target, GLint level, GLint xoffset, GLsizei width, GLenum format,
    #      GLenum type, const void *pixels)
    pixels = self._memoryOf(pixels, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glTexSubImage1DEjii'
        'ijjPKv',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glCopyTexSubImage2D(GLenum target,
    GLint level, GLint xoffset, GLint yoffset, GLint x, GLint y, GLsizei
    width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glCopyTexSubImage2D(GLenum
    #      target, GLint level, GLint xoffset, GLint yoffset, GLint x, GLint
    #      y, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glCopyTexSubImage2D'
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
    QOpenGLFunctions_4_4_Compatibility::glCopyTexSubImage1D(GLenum target,
    GLint level, GLint xoffset, GLint x, GLint y, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glCopyTexSubImage1D(GLenum
    #      target, GLint level, GLint xoffset, GLint x, GLint y, GLsizei
    #      width)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glCopyTexSubImage1D'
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
    QOpenGLFunctions_4_4_Compatibility::glCopyTexImage2D(GLenum target, GLint
    level, GLenum internalformat, GLint x, GLint y, GLsizei width, GLsizei
    height, GLint border)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glCopyTexImage2D(GLenum
    #      target, GLint level, GLenum internalformat, GLint x, GLint y,
    #      GLsizei width, GLsizei height, GLint border)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glCopyTexImage2DEji'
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
    QOpenGLFunctions_4_4_Compatibility::glCopyTexImage1D(GLenum target, GLint
    level, GLenum internalformat, GLint x, GLint y, GLsizei width, GLint
    border)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glCopyTexImage1D(GLenum
    #      target, GLint level, GLenum internalformat, GLint x, GLint y,
    #      GLsizei width, GLint border)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glCopyTexImage1DEji'
        'jiiii',
        target, level, internalformat, x, y, width, border,
    )

  @overload(float, float)
  def glPolygonOffset(self, factor: float, units: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glPolygonOffset(GLfloat factor,
    GLfloat units)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    factor : float
      Passed on as it is.

    units : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPolygonOffset(GLfloat
    #      factor, GLfloat units)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glPolygonOffsetEff',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDrawElements(GLenum mode, GLsizei
    count, GLenum type, const void *indices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDrawElements(GLenum mode,
    #      GLsizei count, GLenum type, const void *indices)
    indices = self._memoryOf(indices, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glDrawElementsEjijP'
        'Kv',
        mode, count, type, indices[0],
    )

  @overload(int, int, int)
  def glDrawArrays(self, mode: int, first: int, count: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glDrawArrays(GLenum
    mode, GLint first, GLsizei count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDrawArrays(GLenum mode,
    #      GLint first, GLsizei count)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glDrawArraysEjii',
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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glBlendColor(GLfloat
    red, GLfloat green, GLfloat blue, GLfloat alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glBlendColor(GLfloat red,
    #      GLfloat green, GLfloat blue, GLfloat alpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glBlendColorEffff',
        red, green, blue, alpha,
    )

  @overload(int)
  def glBlendEquation(self, mode: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glBlendEquation(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBlendEquation(GLenum mode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glBlendEquationEj',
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
    QOpenGLFunctions_4_4_Compatibility::glCopyTexSubImage3D(GLenum target,
    GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLint x, GLint
    y, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glCopyTexSubImage3D(GLenum
    #      target, GLint level, GLint xoffset, GLint yoffset, GLint zoffset,
    #      GLint x, GLint y, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glCopyTexSubImage3D'
        'Ejiiiiiiii',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glTexSubImage3D(GLenum target, GLint
    level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei width,
    GLsizei height, GLsizei depth, GLenum format, GLenum type, const void
    *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexSubImage3D(GLenum
    #      target, GLint level, GLint xoffset, GLint yoffset, GLint zoffset,
    #      GLsizei width, GLsizei height, GLsizei depth, GLenum format,
    #      GLenum type, const void *pixels)
    pixels = self._memoryOf(pixels, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glTexSubImage3DEjii'
        'iiiiijjPKv',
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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexImage3D(GLenum
    target, GLint level, GLint internalformat, GLsizei width, GLsizei height,
    GLsizei depth, GLint border, GLenum format, GLenum type, const void
    *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexImage3D(GLenum target,
    #      GLint level, GLint internalformat, GLsizei width, GLsizei height,
    #      GLsizei depth, GLint border, GLenum format, GLenum type, const
    #      void *pixels)
    pixels = self._memoryOf(pixels, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glTexImage3DEjiiiii'
        'ijjPKv',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDrawRangeElements(GLenum mode,
    GLuint start, GLuint end, GLsizei count, GLenum type, const void
    *indices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDrawRangeElements(GLenum
    #      mode, GLuint start, GLuint end, GLsizei count, GLenum type, const
    #      void *indices)
    indices = self._memoryOf(indices, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glDrawRangeElements'
        'EjjjijPKv',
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
    QOpenGLFunctions_4_4_Compatibility::glGetCompressedTexImage(GLenum
    target, GLint level, void *img)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
      Passed on as it is.

    img : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void
    #      QOpenGLFunctions_4_4_Compatibility::glGetCompressedTexImage(GLenum
    #      target, GLint level, void *img)
    img = self._memoryOf(img, None, True)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility23glGetCompressedTexI'
        'mageEjiPv',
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
    QOpenGLFunctions_4_4_Compatibility::glCompressedTexSubImage1D(GLenum
    target, GLint level, GLint xoffset, GLsizei width, GLenum format, GLsizei
    imageSize, const void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glCompressedTexSubImage1D(
    #      GLenum target, GLint level, GLint xoffset, GLsizei width, GLenum
    #      format, GLsizei imageSize, const void *data)
    data = self._memoryOf(data, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glCompressedTexSubI'
        'mage1DEjiiijiPKv',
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
    QOpenGLFunctions_4_4_Compatibility::glCompressedTexSubImage2D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei
    height, GLenum format, GLsizei imageSize, const void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glCompressedTexSubImage2D(
    #      GLenum target, GLint level, GLint xoffset, GLint yoffset, GLsizei
    #      width, GLsizei height, GLenum format, GLsizei imageSize, const
    #      void *data)
    data = self._memoryOf(data, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glCompressedTexSubI'
        'mage2DEjiiiiijiPKv',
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
    QOpenGLFunctions_4_4_Compatibility::glCompressedTexSubImage3D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei
    width, GLsizei height, GLsizei depth, GLenum format, GLsizei imageSize,
    const void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glCompressedTexSubImage3D(
    #      GLenum target, GLint level, GLint xoffset, GLint yoffset, GLint
    #      zoffset, GLsizei width, GLsizei height, GLsizei depth, GLenum
    #      format, GLsizei imageSize, const void *data)
    data = self._memoryOf(data, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glCompressedTexSubI'
        'mage3DEjiiiiiiijiPKv',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glCompressedTexImage1D(GLenum target,
    GLint level, GLenum internalformat, GLsizei width, GLint border, GLsizei
    imageSize, const void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glCompressedTexImage1D(GLenum
    #      target, GLint level, GLenum internalformat, GLsizei width, GLint
    #      border, GLsizei imageSize, const void *data)
    data = self._memoryOf(data, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glCompressedTexImag'
        'e1DEjijiiiPKv',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glCompressedTexImage2D(GLenum target,
    GLint level, GLenum internalformat, GLsizei width, GLsizei height, GLint
    border, GLsizei imageSize, const void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glCompressedTexImage2D(GLenum
    #      target, GLint level, GLenum internalformat, GLsizei width, GLsizei
    #      height, GLint border, GLsizei imageSize, const void *data)
    data = self._memoryOf(data, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glCompressedTexImag'
        'e2DEjijiiiiPKv',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glCompressedTexImage3D(GLenum target,
    GLint level, GLenum internalformat, GLsizei width, GLsizei height,
    GLsizei depth, GLint border, GLsizei imageSize, const void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glCompressedTexImage3D(GLenum
    #      target, GLint level, GLenum internalformat, GLsizei width, GLsizei
    #      height, GLsizei depth, GLint border, GLsizei imageSize, const void
    #      *data)
    data = self._memoryOf(data, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glCompressedTexImag'
        'e3DEjijiiiiiPKv',
        target, level, internalformat, width, height, depth, border,
        imageSize, data[0],
    )

  @overload(float, int)
  def glSampleCoverage(self, value: float, invert: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glSampleCoverage(GLfloat value,
    GLboolean invert)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    value : float
      Passed on as it is.

    invert : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSampleCoverage(GLfloat
    #      value, GLboolean invert)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glSampleCoverageEfh',
        value, invert,
    )

  @overload(int)
  def glActiveTexture(self, texture: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glActiveTexture(GLenum texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glActiveTexture(GLenum
    #      texture)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glActiveTextureEj',
        texture,
    )

  @overload(int, object)
  def glPointParameteriv(self, pname: int, params: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glPointParameteriv(GLenum pname,
    const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPointParameteriv(GLenum
    #      pname, const GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glPointParameterivE'
        'jPKi',
        pname, params[0],
    )

  @overload(int, int)
  def glPointParameteri(self, pname: int, param: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glPointParameteri(GLenum pname, GLint
    param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPointParameteri(GLenum
    #      pname, GLint param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glPointParameteriEj'
        'i',
        pname, param,
    )

  @overload(int, object)
  def glPointParameterfv(self, pname: int, params: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glPointParameterfv(GLenum pname,
    const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPointParameterfv(GLenum
    #      pname, const GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glPointParameterfvE'
        'jPKf',
        pname, params[0],
    )

  @overload(int, float)
  def glPointParameterf(self, pname: int, param: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glPointParameterf(GLenum pname,
    GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPointParameterf(GLenum
    #      pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glPointParameterfEj'
        'f',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiDrawElements(GLenum mode,
    const GLsizei *count, GLenum type, const void *const *indices, GLsizei
    drawcount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    count : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    type : int
      Passed on as it is.

    indices : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    drawcount : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiDrawElements(GLenum
    #      mode, const GLsizei *count, GLenum type, const void *const
    #      *indices, GLsizei drawcount)
    count = self._memoryOf(count, ctypes.c_int, False)
    indices = self._memoryOf(indices, ctypes.c_void_p, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glMultiDrawElements'
        'EjPKijPKPKvi',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiDrawArrays(GLenum mode, const
    GLint *first, const GLsizei *count, GLsizei drawcount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    first : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    count : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    drawcount : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiDrawArrays(GLenum
    #      mode, const GLint *first, const GLsizei *count, GLsizei drawcount)
    first = self._memoryOf(first, ctypes.c_int, False)
    count = self._memoryOf(count, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glMultiDrawArraysEj'
        'PKiS1_i',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glBlendFuncSeparate(GLenum
    sfactorRGB, GLenum dfactorRGB, GLenum sfactorAlpha, GLenum
    dfactorAlpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glBlendFuncSeparate(GLenum
    #      sfactorRGB, GLenum dfactorRGB, GLenum sfactorAlpha, GLenum
    #      dfactorAlpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glBlendFuncSeparate'
        'Ejjjj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetBufferPointerv(GLenum target,
    GLenum pname, void **params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetBufferPointerv(GLenum
    #      target, GLenum pname, void **params)
    params = self._memoryOf(params, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glGetBufferPointerv'
        'EjjPPv',
        target, pname, params[0],
    )

  @overload(int, int)
  def glGetBufferParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetBufferParameteriv(GLenum target,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetBufferParameteriv(GLenum
    #      target, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glGetBufferParamete'
        'rivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glUnmapBuffer(self, target: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_4_Compatibility::glUnmapBuffer(GLenum target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_4_Compatibility::glUnmapBuffer(GLenum
    #      target)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glUnmapBufferEj',
        target,
    )

  @overload(int, int)
  def glMapBuffer(self, target: int, access: int) -> Optional[int]:
    """
    Calls Qt's 'void *QOpenGLFunctions_4_4_Compatibility::glMapBuffer(GLenum
    target, GLenum access)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void *QOpenGLFunctions_4_4_Compatibility::glMapBuffer(GLenum target,
    #      GLenum access)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glMapBufferEjj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetBufferSubData(GLenum target,
    GLintptr offset, GLsizeiptr size, void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetBufferSubData(GLenum
    #      target, GLintptr offset, GLsizeiptr size, void *data)
    data = self._memoryOf(data, None, True)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glGetBufferSubDataE'
        'jllPv',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glBufferSubData(GLenum target,
    GLintptr offset, GLsizeiptr size, const void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBufferSubData(GLenum
    #      target, GLintptr offset, GLsizeiptr size, const void *data)
    data = self._memoryOf(data, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glBufferSubDataEjll'
        'PKv',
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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glBufferData(GLenum
    target, GLsizeiptr size, const void *data, GLenum usage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    size : int
      Passed on as it is.

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    usage : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBufferData(GLenum target,
    #      GLsizeiptr size, const void *data, GLenum usage)
    data = self._memoryOf(data, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glBufferDataEjlPKvj',
        target, size, data[0], usage,
    )

  @overload(int)
  def glIsBuffer(self, buffer: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_4_Compatibility::glIsBuffer(GLuint buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glIsBuffer

    Parameters
    ----------

    buffer : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_4_Compatibility::glIsBuffer(GLuint
    #      buffer)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glIsBufferEj',
        buffer,
    )

  @overload(int)
  def glGenBuffers(self, n: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glGenBuffers(GLsizei
    n, GLuint *buffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'buffers', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGenBuffers(GLsizei n,
    #      GLuint *buffers)
    buffers = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glGenBuffersEiPj',
        n, ctypes.addressof(buffers),
    )
    return buffers.value

  @overload(int, object)
  def glDeleteBuffers(self, n: int, buffers: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDeleteBuffers(GLsizei n, const
    GLuint *buffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    buffers : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDeleteBuffers(GLsizei n,
    #      const GLuint *buffers)
    buffers = self._memoryOf(buffers, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glDeleteBuffersEiPK'
        'j',
        n, buffers[0],
    )

  @overload(int, int)
  def glBindBuffer(self, target: int, buffer: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glBindBuffer(GLenum
    target, GLuint buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    buffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBindBuffer(GLenum target,
    #      GLuint buffer)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glBindBufferEjj',
        target, buffer,
    )

  @overload(int, int)
  def glGetQueryObjectuiv(self, id: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetQueryObjectuiv(GLuint id, GLenum
    pname, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetQueryObjectuiv(GLuint
    #      id, GLenum pname, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glGetQueryObjectuiv'
        'EjjPj',
        id, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetQueryObjectiv(self, id: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetQueryObjectiv(GLuint id, GLenum
    pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetQueryObjectiv(GLuint id,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glGetQueryObjectivE'
        'jjPi',
        id, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetQueryiv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glGetQueryiv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetQueryiv(GLenum target,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glGetQueryivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glEndQuery(self, target: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glEndQuery(GLenum
    target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glEndQuery

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glEndQuery(GLenum target)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glEndQueryEj',
        target,
    )

  @overload(int, int)
  def glBeginQuery(self, target: int, id: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glBeginQuery(GLenum
    target, GLuint id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    id : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBeginQuery(GLenum target,
    #      GLuint id)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glBeginQueryEjj',
        target, id,
    )

  @overload(int)
  def glIsQuery(self, id: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_4_Compatibility::glIsQuery(GLuint id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glIsQuery

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_4_Compatibility::glIsQuery(GLuint id)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glIsQueryEj', id,
    )

  @overload(int, object)
  def glDeleteQueries(self, n: int, ids: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDeleteQueries(GLsizei n, const
    GLuint *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    ids : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDeleteQueries(GLsizei n,
    #      const GLuint *ids)
    ids = self._memoryOf(ids, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glDeleteQueriesEiPK'
        'j',
        n, ids[0],
    )

  @overload(int)
  def glGenQueries(self, n: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glGenQueries(GLsizei
    n, GLuint *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'ids', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGenQueries(GLsizei n,
    #      GLuint *ids)
    ids = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glGenQueriesEiPj',
        n, ctypes.addressof(ids),
    )
    return ids.value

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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribPointer(GLuint index,
    GLint size, GLenum type, GLboolean normalized, GLsizei stride, const void
    *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribPointer(GLuint
    #      index, GLint size, GLenum type, GLboolean normalized, GLsizei
    #      stride, const void *pointer)
    pointer = self._memoryOf(pointer, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glVertexAttribPoint'
        'erEjijhiPKv',
        index, size, type, normalized, stride, pointer[0],
    )

  @overload(int, object)
  def glVertexAttrib4usv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4usv(GLuint index,
    const GLushort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4usv(GLuint
    #      index, const GLushort *v)
    v = self._memoryOf(v, ctypes.c_ushort, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glVertexAttrib4usvE'
        'jPKt',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttrib4uiv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4uiv(GLuint index,
    const GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4uiv(GLuint
    #      index, const GLuint *v)
    v = self._memoryOf(v, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glVertexAttrib4uivE'
        'jPKj',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttrib4ubv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4ubv(GLuint index,
    const GLubyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4ubv(GLuint
    #      index, const GLubyte *v)
    v = self._memoryOf(v, ctypes.c_ubyte, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glVertexAttrib4ubvE'
        'jPKh',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttrib4sv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4sv(GLuint index, const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4sv(GLuint
    #      index, const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glVertexAttrib4svEj'
        'PKs',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4s(GLuint index,
    GLshort x, GLshort y, GLshort z, GLshort w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4s(GLuint
    #      index, GLshort x, GLshort y, GLshort z, GLshort w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glVertexAttrib4sEjs'
        'sss',
        index, x, y, z, w,
    )

  @overload(int, object)
  def glVertexAttrib4iv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4iv(GLuint index, const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4iv(GLuint
    #      index, const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glVertexAttrib4ivEj'
        'PKi',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttrib4fv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4fv(GLuint index, const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4fv(GLuint
    #      index, const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glVertexAttrib4fvEj'
        'PKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4f(GLuint index,
    GLfloat x, GLfloat y, GLfloat z, GLfloat w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4f(GLuint
    #      index, GLfloat x, GLfloat y, GLfloat z, GLfloat w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glVertexAttrib4fEjf'
        'fff',
        index, x, y, z, w,
    )

  @overload(int, object)
  def glVertexAttrib4dv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4dv(GLuint index, const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4dv(GLuint
    #      index, const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glVertexAttrib4dvEj'
        'PKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4d(GLuint index,
    GLdouble x, GLdouble y, GLdouble z, GLdouble w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4d(GLuint
    #      index, GLdouble x, GLdouble y, GLdouble z, GLdouble w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glVertexAttrib4dEjd'
        'ddd',
        index, x, y, z, w,
    )

  @overload(int, object)
  def glVertexAttrib4bv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4bv(GLuint index, const
    GLbyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4bv(GLuint
    #      index, const GLbyte *v)
    v = self._memoryOf(v, ctypes.c_byte, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glVertexAttrib4bvEj'
        'PKa',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttrib4Nusv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4Nusv(GLuint index,
    const GLushort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4Nusv(GLuint
    #      index, const GLushort *v)
    v = self._memoryOf(v, ctypes.c_ushort, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glVertexAttrib4Nusv'
        'EjPKt',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttrib4Nuiv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4Nuiv(GLuint index,
    const GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4Nuiv(GLuint
    #      index, const GLuint *v)
    v = self._memoryOf(v, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glVertexAttrib4Nuiv'
        'EjPKj',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttrib4Nubv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4Nubv(GLuint index,
    const GLubyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4Nubv(GLuint
    #      index, const GLubyte *v)
    v = self._memoryOf(v, ctypes.c_ubyte, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glVertexAttrib4Nubv'
        'EjPKh',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4Nub(GLuint index,
    GLubyte x, GLubyte y, GLubyte z, GLubyte w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4Nub(GLuint
    #      index, GLubyte x, GLubyte y, GLubyte z, GLubyte w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glVertexAttrib4NubE'
        'jhhhh',
        index, x, y, z, w,
    )

  @overload(int, object)
  def glVertexAttrib4Nsv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4Nsv(GLuint index,
    const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4Nsv(GLuint
    #      index, const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glVertexAttrib4NsvE'
        'jPKs',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttrib4Niv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4Niv(GLuint index,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4Niv(GLuint
    #      index, const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glVertexAttrib4NivE'
        'jPKi',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttrib4Nbv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4Nbv(GLuint index,
    const GLbyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib4Nbv(GLuint
    #      index, const GLbyte *v)
    v = self._memoryOf(v, ctypes.c_byte, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glVertexAttrib4NbvE'
        'jPKa',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttrib3sv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib3sv(GLuint index, const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib3sv(GLuint
    #      index, const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glVertexAttrib3svEj'
        'PKs',
        index, v[0],
    )

  @overload(int, int, int, int)
  def glVertexAttrib3s(self, index: int, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib3s(GLuint index,
    GLshort x, GLshort y, GLshort z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib3s(GLuint
    #      index, GLshort x, GLshort y, GLshort z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glVertexAttrib3sEjs'
        'ss',
        index, x, y, z,
    )

  @overload(int, object)
  def glVertexAttrib3fv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib3fv(GLuint index, const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib3fv(GLuint
    #      index, const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glVertexAttrib3fvEj'
        'PKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib3f(GLuint index,
    GLfloat x, GLfloat y, GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib3f(GLuint
    #      index, GLfloat x, GLfloat y, GLfloat z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glVertexAttrib3fEjf'
        'ff',
        index, x, y, z,
    )

  @overload(int, object)
  def glVertexAttrib3dv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib3dv(GLuint index, const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib3dv(GLuint
    #      index, const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glVertexAttrib3dvEj'
        'PKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib3d(GLuint index,
    GLdouble x, GLdouble y, GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib3d(GLuint
    #      index, GLdouble x, GLdouble y, GLdouble z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glVertexAttrib3dEjd'
        'dd',
        index, x, y, z,
    )

  @overload(int, object)
  def glVertexAttrib2sv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib2sv(GLuint index, const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib2sv(GLuint
    #      index, const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glVertexAttrib2svEj'
        'PKs',
        index, v[0],
    )

  @overload(int, int, int)
  def glVertexAttrib2s(self, index: int, x: int, y: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib2s(GLuint index,
    GLshort x, GLshort y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib2s(GLuint
    #      index, GLshort x, GLshort y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glVertexAttrib2sEjs'
        's',
        index, x, y,
    )

  @overload(int, object)
  def glVertexAttrib2fv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib2fv(GLuint index, const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib2fv(GLuint
    #      index, const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glVertexAttrib2fvEj'
        'PKf',
        index, v[0],
    )

  @overload(int, float, float)
  def glVertexAttrib2f(self, index: int, x: float, y: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib2f(GLuint index,
    GLfloat x, GLfloat y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib2f(GLuint
    #      index, GLfloat x, GLfloat y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glVertexAttrib2fEjf'
        'f',
        index, x, y,
    )

  @overload(int, object)
  def glVertexAttrib2dv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib2dv(GLuint index, const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib2dv(GLuint
    #      index, const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glVertexAttrib2dvEj'
        'PKd',
        index, v[0],
    )

  @overload(int, float, float)
  def glVertexAttrib2d(self, index: int, x: float, y: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib2d(GLuint index,
    GLdouble x, GLdouble y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib2d(GLuint
    #      index, GLdouble x, GLdouble y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glVertexAttrib2dEjd'
        'd',
        index, x, y,
    )

  @overload(int, object)
  def glVertexAttrib1sv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib1sv(GLuint index, const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib1sv(GLuint
    #      index, const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glVertexAttrib1svEj'
        'PKs',
        index, v[0],
    )

  @overload(int, int)
  def glVertexAttrib1s(self, index: int, x: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib1s(GLuint index,
    GLshort x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib1s(GLuint
    #      index, GLshort x)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glVertexAttrib1sEjs',
        index, x,
    )

  @overload(int, object)
  def glVertexAttrib1fv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib1fv(GLuint index, const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib1fv(GLuint
    #      index, const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glVertexAttrib1fvEj'
        'PKf',
        index, v[0],
    )

  @overload(int, float)
  def glVertexAttrib1f(self, index: int, x: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib1f(GLuint index,
    GLfloat x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib1f(GLuint
    #      index, GLfloat x)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glVertexAttrib1fEjf',
        index, x,
    )

  @overload(int, object)
  def glVertexAttrib1dv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib1dv(GLuint index, const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib1dv(GLuint
    #      index, const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glVertexAttrib1dvEj'
        'PKd',
        index, v[0],
    )

  @overload(int, float)
  def glVertexAttrib1d(self, index: int, x: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttrib1d(GLuint index,
    GLdouble x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttrib1d(GLuint
    #      index, GLdouble x)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glVertexAttrib1dEjd',
        index, x,
    )

  @overload(int)
  def glValidateProgram(self, program: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glValidateProgram(GLuint program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glValidateProgram(GLuint
    #      program)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glValidateProgramEj',
        program,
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glUniformMatrix4fv(GLint location,
    GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniformMatrix4fv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLfloat
    #      *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glUniformMatrix4fvE'
        'iihPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glUniformMatrix3fv(GLint location,
    GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniformMatrix3fv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLfloat
    #      *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glUniformMatrix3fvE'
        'iihPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glUniformMatrix2fv(GLint location,
    GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniformMatrix2fv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLfloat
    #      *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glUniformMatrix2fvE'
        'iihPKf',
        location, count, transpose, value[0],
    )

  @overload(int, int, object)
  def glUniform4iv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform4iv(GLint
    location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform4iv(GLint location,
    #      GLsizei count, const GLint *value)
    value = self._memoryOf(value, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glUniform4ivEiiPKi',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform3iv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform3iv(GLint
    location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform3iv(GLint location,
    #      GLsizei count, const GLint *value)
    value = self._memoryOf(value, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glUniform3ivEiiPKi',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform2iv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform2iv(GLint
    location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform2iv(GLint location,
    #      GLsizei count, const GLint *value)
    value = self._memoryOf(value, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glUniform2ivEiiPKi',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform1iv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform1iv(GLint
    location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform1iv(GLint location,
    #      GLsizei count, const GLint *value)
    value = self._memoryOf(value, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glUniform1ivEiiPKi',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform4fv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform4fv(GLint
    location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform4fv(GLint location,
    #      GLsizei count, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glUniform4fvEiiPKf',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform3fv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform3fv(GLint
    location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform3fv(GLint location,
    #      GLsizei count, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glUniform3fvEiiPKf',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform2fv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform2fv(GLint
    location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform2fv(GLint location,
    #      GLsizei count, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glUniform2fvEiiPKf',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform1fv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform1fv(GLint
    location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform1fv(GLint location,
    #      GLsizei count, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glUniform1fvEiiPKf',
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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform4i(GLint
    location, GLint v0, GLint v1, GLint v2, GLint v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform4i(GLint location,
    #      GLint v0, GLint v1, GLint v2, GLint v3)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glUniform4iEiiiii',
        location, v0, v1, v2, v3,
    )

  @overload(int, int, int, int)
  def glUniform3i(self, location: int, v0: int, v1: int, v2: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform3i(GLint
    location, GLint v0, GLint v1, GLint v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform3i(GLint location,
    #      GLint v0, GLint v1, GLint v2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glUniform3iEiiii',
        location, v0, v1, v2,
    )

  @overload(int, int, int)
  def glUniform2i(self, location: int, v0: int, v1: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform2i(GLint
    location, GLint v0, GLint v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.

    v1 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform2i(GLint location,
    #      GLint v0, GLint v1)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glUniform2iEiii',
        location, v0, v1,
    )

  @overload(int, int)
  def glUniform1i(self, location: int, v0: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform1i(GLint
    location, GLint v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform1i(GLint location,
    #      GLint v0)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glUniform1iEii',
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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform4f(GLint
    location, GLfloat v0, GLfloat v1, GLfloat v2, GLfloat v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform4f(GLint location,
    #      GLfloat v0, GLfloat v1, GLfloat v2, GLfloat v3)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glUniform4fEiffff',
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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform3f(GLint
    location, GLfloat v0, GLfloat v1, GLfloat v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform3f(GLint location,
    #      GLfloat v0, GLfloat v1, GLfloat v2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glUniform3fEifff',
        location, v0, v1, v2,
    )

  @overload(int, float, float)
  def glUniform2f(self, location: int, v0: float, v1: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform2f(GLint
    location, GLfloat v0, GLfloat v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : float
      Passed on as it is.

    v1 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform2f(GLint location,
    #      GLfloat v0, GLfloat v1)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glUniform2fEiff',
        location, v0, v1,
    )

  @overload(int, float)
  def glUniform1f(self, location: int, v0: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform1f(GLint
    location, GLfloat v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform1f(GLint location,
    #      GLfloat v0)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glUniform1fEif',
        location, v0,
    )

  @overload(int)
  def glUseProgram(self, program: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUseProgram(GLuint
    program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUseProgram(GLuint program)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glUseProgramEj',
        program,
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glShaderSource(GLuint shader, GLsizei
    count, const GLchar *const *string, const GLint *length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    shader : int
      Passed on as it is.

    count : int
      Passed on as it is.

    string : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of texts,
      each a str or bytes, is passed on as the addresses of the texts, each
      ending in a zero byte. An int is taken as an address and passed on as
      it is, and None as no address.

    length : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glShaderSource(GLuint shader,
    #      GLsizei count, const GLchar *const *string, const GLint *length)
    string = self._memoryOf(string, ctypes.c_char_p, False)
    length = self._memoryOf(length, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glShaderSourceEjiPK'
        'PKcPKi',
        shader, count, string[0], length[0],
    )

  @overload(int)
  def glLinkProgram(self, program: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glLinkProgram(GLuint
    program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glLinkProgram(GLuint program)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glLinkProgramEj',
        program,
    )

  @overload(int)
  def glIsShader(self, shader: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_4_Compatibility::glIsShader(GLuint shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glIsShader

    Parameters
    ----------

    shader : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_4_Compatibility::glIsShader(GLuint
    #      shader)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glIsShaderEj',
        shader,
    )

  @overload(int)
  def glIsProgram(self, program: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_4_Compatibility::glIsProgram(GLuint program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_4_Compatibility::glIsProgram(GLuint
    #      program)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glIsProgramEj',
        program,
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
    QOpenGLFunctions_4_4_Compatibility::glGetVertexAttribPointerv(GLuint
    index, GLenum pname, void **pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    pointer : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetVertexAttribPointerv(
    #      GLuint index, GLenum pname, void **pointer)
    pointer = self._memoryOf(pointer, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glGetVertexAttribPo'
        'intervEjjPPv',
        index, pname, pointer[0],
    )

  @overload(int, int)
  def glGetVertexAttribiv(self, index: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetVertexAttribiv(GLuint index,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetVertexAttribiv(GLuint
    #      index, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glGetVertexAttribiv'
        'EjjPi',
        index, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetVertexAttribfv(self, index: int, pname: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetVertexAttribfv(GLuint index,
    GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetVertexAttribfv(GLuint
    #      index, GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glGetVertexAttribfv'
        'EjjPf',
        index, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetVertexAttribdv(self, index: int, pname: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetVertexAttribdv(GLuint index,
    GLenum pname, GLdouble *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetVertexAttribdv(GLuint
    #      index, GLenum pname, GLdouble *params)
    params = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glGetVertexAttribdv'
        'EjjPd',
        index, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetUniformiv(self, program: int, location: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetUniformiv(GLuint program, GLint
    location, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetUniformiv(GLuint
    #      program, GLint location, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glGetUniformivEjiPi',
        program, location, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetUniformfv(self, program: int, location: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetUniformfv(GLuint program, GLint
    location, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetUniformfv(GLuint
    #      program, GLint location, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glGetUniformfvEjiPf',
        program, location, ctypes.addressof(params),
    )
    return params.value

  @overload(int, object)
  def glGetUniformLocation(self, program: int, name: object) -> int:
    """
    Calls Qt's 'GLint
    QOpenGLFunctions_4_4_Compatibility::glGetUniformLocation(GLuint program,
    const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    name : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A str is passed on as its
      bytes in UTF-8, with a zero byte after them. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  GLint QOpenGLFunctions_4_4_Compatibility::glGetUniformLocation(GLuint
    #      program, const GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glGetUniformLocatio'
        'nEjPKc',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetShaderSource(GLuint shader,
    GLsizei bufSize, GLsizei *length, GLchar *source)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    shader : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    source : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    int
      What Qt left in 'length', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetShaderSource(GLuint
    #      shader, GLsizei bufSize, GLsizei *length, GLchar *source)
    source = self._memoryOf(source, ctypes.c_char, True)
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glGetShaderSourceEj'
        'iPiPc',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetShaderInfoLog(GLuint shader,
    GLsizei bufSize, GLsizei *length, GLchar *infoLog)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    shader : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    infoLog : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    int
      What Qt left in 'length', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetShaderInfoLog(GLuint
    #      shader, GLsizei bufSize, GLsizei *length, GLchar *infoLog)
    infoLog = self._memoryOf(infoLog, ctypes.c_char, True)
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glGetShaderInfoLogE'
        'jiPiPc',
        shader, bufSize, ctypes.addressof(length), infoLog[0],
    )
    return length.value

  @overload(int, int)
  def glGetShaderiv(self, shader: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glGetShaderiv(GLuint
    shader, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetShaderiv(GLuint shader,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glGetShaderivEjjPi',
        shader, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, object)
  def glGetProgramInfoLog(
      self,
      program: int,
      bufSize: int,
      infoLog: object,
  ) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetProgramInfoLog(GLuint program,
    GLsizei bufSize, GLsizei *length, GLchar *infoLog)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    infoLog : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    int
      What Qt left in 'length', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetProgramInfoLog(GLuint
    #      program, GLsizei bufSize, GLsizei *length, GLchar *infoLog)
    infoLog = self._memoryOf(infoLog, ctypes.c_char, True)
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glGetProgramInfoLog'
        'EjiPiPc',
        program, bufSize, ctypes.addressof(length), infoLog[0],
    )
    return length.value

  @overload(int, int)
  def glGetProgramiv(self, program: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetProgramiv(GLuint program, GLenum
    pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetProgramiv(GLuint
    #      program, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glGetProgramivEjjPi',
        program, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, object)
  def glGetAttribLocation(self, program: int, name: object) -> int:
    """
    Calls Qt's 'GLint
    QOpenGLFunctions_4_4_Compatibility::glGetAttribLocation(GLuint program,
    const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    name : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A str is passed on as its
      bytes in UTF-8, with a zero byte after them. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  GLint QOpenGLFunctions_4_4_Compatibility::glGetAttribLocation(GLuint
    #      program, const GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glGetAttribLocation'
        'EjPKc',
        program, name[0],
    )

  @overload(int, int)
  def glGetAttachedShaders(
      self,
      program: int,
      maxCount: int,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetAttachedShaders(GLuint program,
    GLsizei maxCount, GLsizei *count, GLuint *shaders)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetAttachedShaders(GLuint
    #      program, GLsizei maxCount, GLsizei *count, GLuint *shaders)
    count = ctypes.c_int()
    shaders = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glGetAttachedShader'
        'sEjiPiPj',
        program, maxCount, ctypes.addressof(count),
        ctypes.addressof(shaders),
    )
    return count.value, shaders.value

  @overload(int, int, int, object)
  def glGetActiveUniform(
      self,
      program: int,
      index: int,
      bufSize: int,
      name: object,
  ) -> Tuple[int, int, int]:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetActiveUniform(GLuint program,
    GLuint index, GLsizei bufSize, GLsizei *length, GLint *size, GLenum
    *type, GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    Tuple[int, int, int]
      What Qt left in 'length', 'size' and 'type', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetActiveUniform(GLuint
    #      program, GLuint index, GLsizei bufSize, GLsizei *length, GLint
    #      *size, GLenum *type, GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, True)
    length = ctypes.c_int()
    size = ctypes.c_int()
    type = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glGetActiveUniformE'
        'jjiPiS0_PjPc',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetActiveAttrib(GLuint program,
    GLuint index, GLsizei bufSize, GLsizei *length, GLint *size, GLenum
    *type, GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    Tuple[int, int, int]
      What Qt left in 'length', 'size' and 'type', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetActiveAttrib(GLuint
    #      program, GLuint index, GLsizei bufSize, GLsizei *length, GLint
    #      *size, GLenum *type, GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, True)
    length = ctypes.c_int()
    size = ctypes.c_int()
    type = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glGetActiveAttribEj'
        'jiPiS0_PjPc',
        program, index, bufSize, ctypes.addressof(length),
        ctypes.addressof(size), ctypes.addressof(type), name[0],
    )
    return length.value, size.value, type.value

  @overload(int)
  def glEnableVertexAttribArray(self, index: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glEnableVertexAttribArray(GLuint
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glEnableVertexAttribArray(
    #      GLuint index)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glEnableVertexAttri'
        'bArrayEj',
        index,
    )

  @overload(int)
  def glDisableVertexAttribArray(self, index: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDisableVertexAttribArray(GLuint
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDisableVertexAttribArray(
    #      GLuint index)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility26glDisableVertexAttr'
        'ibArrayEj',
        index,
    )

  @overload(int, int)
  def glDetachShader(self, program: int, shader: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDetachShader(GLuint program, GLuint
    shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    shader : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDetachShader(GLuint
    #      program, GLuint shader)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glDetachShaderEjj',
        program, shader,
    )

  @overload(int)
  def glDeleteShader(self, shader: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDeleteShader(GLuint shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    shader : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDeleteShader(GLuint shader)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glDeleteShaderEj',
        shader,
    )

  @overload(int)
  def glDeleteProgram(self, program: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDeleteProgram(GLuint program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDeleteProgram(GLuint
    #      program)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glDeleteProgramEj',
        program,
    )

  @overload(int)
  def glCreateShader(self, type: int) -> int:
    """
    Calls Qt's 'GLuint
    QOpenGLFunctions_4_4_Compatibility::glCreateShader(GLenum type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.
    """
    #  GLuint QOpenGLFunctions_4_4_Compatibility::glCreateShader(GLenum type)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glCreateShaderEj',
        type,
    )

  def glCreateProgram(self) -> int:
    """
    Calls Qt's 'GLuint
    QOpenGLFunctions_4_4_Compatibility::glCreateProgram()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html
    """
    #  GLuint QOpenGLFunctions_4_4_Compatibility::glCreateProgram()
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glCreateProgramEv',
    )

  @overload(int)
  def glCompileShader(self, shader: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glCompileShader(GLuint shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    shader : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glCompileShader(GLuint
    #      shader)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glCompileShaderEj',
        shader,
    )

  @overload(int, int, object)
  def glBindAttribLocation(
      self,
      program: int,
      index: int,
      name: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glBindAttribLocation(GLuint program,
    GLuint index, const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    index : int
      Passed on as it is.

    name : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A str is passed on as its
      bytes in UTF-8, with a zero byte after them. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBindAttribLocation(GLuint
    #      program, GLuint index, const GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glBindAttribLocatio'
        'nEjjPKc',
        program, index, name[0],
    )

  @overload(int, int)
  def glAttachShader(self, program: int, shader: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glAttachShader(GLuint program, GLuint
    shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    shader : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glAttachShader(GLuint
    #      program, GLuint shader)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glAttachShaderEjj',
        program, shader,
    )

  @overload(int, int)
  def glStencilMaskSeparate(self, face: int, mask: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glStencilMaskSeparate(GLenum face,
    GLuint mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    face : int
      Passed on as it is.

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glStencilMaskSeparate(GLenum
    #      face, GLuint mask)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glStencilMaskSepara'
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
    QOpenGLFunctions_4_4_Compatibility::glStencilFuncSeparate(GLenum face,
    GLenum func, GLint ref, GLuint mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glStencilFuncSeparate(GLenum
    #      face, GLenum func, GLint ref, GLuint mask)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glStencilFuncSepara'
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
    QOpenGLFunctions_4_4_Compatibility::glStencilOpSeparate(GLenum face,
    GLenum sfail, GLenum dpfail, GLenum dppass)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glStencilOpSeparate(GLenum
    #      face, GLenum sfail, GLenum dpfail, GLenum dppass)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glStencilOpSeparate'
        'Ejjjj',
        face, sfail, dpfail, dppass,
    )

  @overload(int, object)
  def glDrawBuffers(self, n: int, bufs: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDrawBuffers(GLsizei n, const GLenum
    *bufs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    bufs : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDrawBuffers(GLsizei n,
    #      const GLenum *bufs)
    bufs = self._memoryOf(bufs, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glDrawBuffersEiPKj',
        n, bufs[0],
    )

  @overload(int, int)
  def glBlendEquationSeparate(self, modeRGB: int, modeAlpha: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glBlendEquationSeparate(GLenum
    modeRGB, GLenum modeAlpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    modeRGB : int
      Passed on as it is.

    modeAlpha : int
      Passed on as it is.
    """
    #  void
    #      QOpenGLFunctions_4_4_Compatibility::glBlendEquationSeparate(GLenum
    #      modeRGB, GLenum modeAlpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility23glBlendEquationSepa'
        'rateEjj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glUniformMatrix4x3fv(GLint location,
    GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniformMatrix4x3fv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLfloat
    #      *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glUniformMatrix4x3f'
        'vEiihPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glUniformMatrix3x4fv(GLint location,
    GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniformMatrix3x4fv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLfloat
    #      *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glUniformMatrix3x4f'
        'vEiihPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glUniformMatrix4x2fv(GLint location,
    GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniformMatrix4x2fv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLfloat
    #      *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glUniformMatrix4x2f'
        'vEiihPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glUniformMatrix2x4fv(GLint location,
    GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniformMatrix2x4fv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLfloat
    #      *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glUniformMatrix2x4f'
        'vEiihPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glUniformMatrix3x2fv(GLint location,
    GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniformMatrix3x2fv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLfloat
    #      *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glUniformMatrix3x2f'
        'vEiihPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glUniformMatrix2x3fv(GLint location,
    GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniformMatrix2x3fv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLfloat
    #      *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glUniformMatrix2x3f'
        'vEiihPKf',
        location, count, transpose, value[0],
    )

  @overload(int)
  def glIsVertexArray(self, array: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_4_Compatibility::glIsVertexArray(GLuint array)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    array : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_4_Compatibility::glIsVertexArray(GLuint
    #      array)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glIsVertexArrayEj',
        array,
    )

  @overload(int)
  def glGenVertexArrays(self, n: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGenVertexArrays(GLsizei n, GLuint
    *arrays)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'arrays', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGenVertexArrays(GLsizei n,
    #      GLuint *arrays)
    arrays = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glGenVertexArraysEi'
        'Pj',
        n, ctypes.addressof(arrays),
    )
    return arrays.value

  @overload(int, object)
  def glDeleteVertexArrays(self, n: int, arrays: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDeleteVertexArrays(GLsizei n, const
    GLuint *arrays)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    arrays : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDeleteVertexArrays(GLsizei
    #      n, const GLuint *arrays)
    arrays = self._memoryOf(arrays, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glDeleteVertexArray'
        'sEiPKj',
        n, arrays[0],
    )

  @overload(int)
  def glBindVertexArray(self, array: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glBindVertexArray(GLuint array)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    array : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBindVertexArray(GLuint
    #      array)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glBindVertexArrayEj',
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
    QOpenGLFunctions_4_4_Compatibility::glFlushMappedBufferRange(GLenum
    target, GLintptr offset, GLsizeiptr length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    offset : int
      Passed on as it is.

    length : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glFlushMappedBufferRange(
    #      GLenum target, GLintptr offset, GLsizeiptr length)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility24glFlushMappedBuffer'
        'RangeEjll',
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
    Calls Qt's 'void
    *QOpenGLFunctions_4_4_Compatibility::glMapBufferRange(GLenum target,
    GLintptr offset, GLsizeiptr length, GLbitfield access)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void *QOpenGLFunctions_4_4_Compatibility::glMapBufferRange(GLenum
    #      target, GLintptr offset, GLsizeiptr length, GLbitfield access)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glMapBufferRangeEjl'
        'lj',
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
    QOpenGLFunctions_4_4_Compatibility::glFramebufferTextureLayer(GLenum
    target, GLenum attachment, GLuint texture, GLint level, GLint layer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glFramebufferTextureLayer(
    #      GLenum target, GLenum attachment, GLuint texture, GLint level,
    #      GLint layer)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glFramebufferTextur'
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
    QOpenGLFunctions_4_4_Compatibility::glRenderbufferStorageMultisample(
    GLenum target, GLsizei samples, GLenum internalformat, GLsizei width,
    GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::
    #      glRenderbufferStorageMultisample(GLenum target, GLsizei samples,
    #      GLenum internalformat, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility32glRenderbufferStora'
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
    QOpenGLFunctions_4_4_Compatibility::glBlitFramebuffer(GLint srcX0, GLint
    srcY0, GLint srcX1, GLint srcY1, GLint dstX0, GLint dstY0, GLint dstX1,
    GLint dstY1, GLbitfield mask, GLenum filter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glBlitFramebuffer(GLint
    #      srcX0, GLint srcY0, GLint srcX1, GLint srcY1, GLint dstX0, GLint
    #      dstY0, GLint dstX1, GLint dstY1, GLbitfield mask, GLenum filter)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glBlitFramebufferEi'
        'iiiiiiijj',
        srcX0, srcY0, srcX1, srcY1, dstX0, dstY0, dstX1, dstY1, mask, filter,
    )

  @overload(int)
  def glGenerateMipmap(self, target: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGenerateMipmap(GLenum target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGenerateMipmap(GLenum
    #      target)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glGenerateMipmapEj',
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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::
    glGetFramebufferAttachmentParameteriv(GLenum target, GLenum attachment,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::
    #      glGetFramebufferAttachmentParameteriv(GLenum target, GLenum
    #      attachment, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility37glGetFramebufferAtt'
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
    QOpenGLFunctions_4_4_Compatibility::glFramebufferRenderbuffer(GLenum
    target, GLenum attachment, GLenum renderbuffertarget, GLuint
    renderbuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glFramebufferRenderbuffer(
    #      GLenum target, GLenum attachment, GLenum renderbuffertarget,
    #      GLuint renderbuffer)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glFramebufferRender'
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
    QOpenGLFunctions_4_4_Compatibility::glFramebufferTexture3D(GLenum target,
    GLenum attachment, GLenum textarget, GLuint texture, GLint level, GLint
    zoffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glFramebufferTexture3D(GLenum
    #      target, GLenum attachment, GLenum textarget, GLuint texture, GLint
    #      level, GLint zoffset)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glFramebufferTextur'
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
    QOpenGLFunctions_4_4_Compatibility::glFramebufferTexture2D(GLenum target,
    GLenum attachment, GLenum textarget, GLuint texture, GLint level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glFramebufferTexture2D(GLenum
    #      target, GLenum attachment, GLenum textarget, GLuint texture, GLint
    #      level)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glFramebufferTextur'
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
    QOpenGLFunctions_4_4_Compatibility::glFramebufferTexture1D(GLenum target,
    GLenum attachment, GLenum textarget, GLuint texture, GLint level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glFramebufferTexture1D(GLenum
    #      target, GLenum attachment, GLenum textarget, GLuint texture, GLint
    #      level)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glFramebufferTextur'
        'e1DEjjjji',
        target, attachment, textarget, texture, level,
    )

  @overload(int)
  def glCheckFramebufferStatus(self, target: int) -> int:
    """
    Calls Qt's 'GLenum
    QOpenGLFunctions_4_4_Compatibility::glCheckFramebufferStatus(GLenum
    target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  GLenum QOpenGLFunctions_4_4_Compatibility::glCheckFramebufferStatus(
    #      GLenum target)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility24glCheckFramebufferS'
        'tatusEj',
        target,
    )

  @overload(int)
  def glGenFramebuffers(self, n: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGenFramebuffers(GLsizei n, GLuint
    *framebuffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'framebuffers', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGenFramebuffers(GLsizei n,
    #      GLuint *framebuffers)
    framebuffers = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glGenFramebuffersEi'
        'Pj',
        n, ctypes.addressof(framebuffers),
    )
    return framebuffers.value

  @overload(int, object)
  def glDeleteFramebuffers(self, n: int, framebuffers: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDeleteFramebuffers(GLsizei n, const
    GLuint *framebuffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    framebuffers : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDeleteFramebuffers(GLsizei
    #      n, const GLuint *framebuffers)
    framebuffers = self._memoryOf(framebuffers, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glDeleteFramebuffer'
        'sEiPKj',
        n, framebuffers[0],
    )

  @overload(int, int)
  def glBindFramebuffer(self, target: int, framebuffer: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glBindFramebuffer(GLenum target,
    GLuint framebuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    framebuffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBindFramebuffer(GLenum
    #      target, GLuint framebuffer)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glBindFramebufferEj'
        'j',
        target, framebuffer,
    )

  @overload(int)
  def glIsFramebuffer(self, framebuffer: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_4_Compatibility::glIsFramebuffer(GLuint framebuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    framebuffer : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_4_Compatibility::glIsFramebuffer(GLuint
    #      framebuffer)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glIsFramebufferEj',
        framebuffer,
    )

  @overload(int, int)
  def glGetRenderbufferParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetRenderbufferParameteriv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetRenderbufferParameteriv(
    #      GLenum target, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility28glGetRenderbufferPa'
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
    QOpenGLFunctions_4_4_Compatibility::glRenderbufferStorage(GLenum target,
    GLenum internalformat, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glRenderbufferStorage(GLenum
    #      target, GLenum internalformat, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glRenderbufferStora'
        'geEjjii',
        target, internalformat, width, height,
    )

  @overload(int)
  def glGenRenderbuffers(self, n: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGenRenderbuffers(GLsizei n, GLuint
    *renderbuffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'renderbuffers', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGenRenderbuffers(GLsizei n,
    #      GLuint *renderbuffers)
    renderbuffers = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glGenRenderbuffersE'
        'iPj',
        n, ctypes.addressof(renderbuffers),
    )
    return renderbuffers.value

  @overload(int, object)
  def glDeleteRenderbuffers(self, n: int, renderbuffers: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDeleteRenderbuffers(GLsizei n,
    const GLuint *renderbuffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    renderbuffers : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDeleteRenderbuffers(GLsizei
    #      n, const GLuint *renderbuffers)
    renderbuffers = self._memoryOf(renderbuffers, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glDeleteRenderbuffe'
        'rsEiPKj',
        n, renderbuffers[0],
    )

  @overload(int, int)
  def glBindRenderbuffer(self, target: int, renderbuffer: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glBindRenderbuffer(GLenum target,
    GLuint renderbuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    renderbuffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBindRenderbuffer(GLenum
    #      target, GLuint renderbuffer)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glBindRenderbufferE'
        'jj',
        target, renderbuffer,
    )

  @overload(int)
  def glIsRenderbuffer(self, renderbuffer: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_4_Compatibility::glIsRenderbuffer(GLuint
    renderbuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    renderbuffer : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_4_Compatibility::glIsRenderbuffer(GLuint
    #      renderbuffer)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glIsRenderbufferEj',
        renderbuffer,
    )

  @overload(int, int)
  def glGetStringi(self, name: int, index: int) -> Optional[int]:
    """
    Calls Qt's 'const GLubyte
    *QOpenGLFunctions_4_4_Compatibility::glGetStringi(GLenum name, GLuint
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    name : int
      Passed on as it is.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const GLubyte *', as a number; None when
      Qt gave back no address.
    """
    #  const GLubyte *QOpenGLFunctions_4_4_Compatibility::glGetStringi(GLenum
    #      name, GLuint index)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glGetStringiEjj',
        name, index,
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
    QOpenGLFunctions_4_4_Compatibility::glClearBufferfi(GLenum buffer, GLint
    drawbuffer, GLfloat depth, GLint stencil)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glClearBufferfi(GLenum
    #      buffer, GLint drawbuffer, GLfloat depth, GLint stencil)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glClearBufferfiEjif'
        'i',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glClearBufferfv(GLenum buffer, GLint
    drawbuffer, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    buffer : int
      Passed on as it is.

    drawbuffer : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glClearBufferfv(GLenum
    #      buffer, GLint drawbuffer, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glClearBufferfvEjiP'
        'Kf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glClearBufferuiv(GLenum buffer, GLint
    drawbuffer, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    buffer : int
      Passed on as it is.

    drawbuffer : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glClearBufferuiv(GLenum
    #      buffer, GLint drawbuffer, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glClearBufferuivEji'
        'PKj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glClearBufferiv(GLenum buffer, GLint
    drawbuffer, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    buffer : int
      Passed on as it is.

    drawbuffer : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glClearBufferiv(GLenum
    #      buffer, GLint drawbuffer, const GLint *value)
    value = self._memoryOf(value, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glClearBufferivEjiP'
        'Ki',
        buffer, drawbuffer, value[0],
    )

  @overload(int, int)
  def glGetTexParameterIuiv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetTexParameterIuiv(GLenum target,
    GLenum pname, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetTexParameterIuiv(GLenum
    #      target, GLenum pname, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glGetTexParameterIu'
        'ivEjjPj',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexParameterIiv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetTexParameterIiv(GLenum target,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetTexParameterIiv(GLenum
    #      target, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glGetTexParameterIi'
        'vEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, object)
  def glTexParameterIuiv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glTexParameterIuiv(GLenum target,
    GLenum pname, const GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexParameterIuiv(GLenum
    #      target, GLenum pname, const GLuint *params)
    params = self._memoryOf(params, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glTexParameterIuivE'
        'jjPKj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glTexParameterIiv(GLenum target,
    GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexParameterIiv(GLenum
    #      target, GLenum pname, const GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glTexParameterIivEj'
        'jPKi',
        target, pname, params[0],
    )

  @overload(int, int, object)
  def glUniform4uiv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform4uiv(GLint
    location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform4uiv(GLint location,
    #      GLsizei count, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glUniform4uivEiiPKj',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform3uiv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform3uiv(GLint
    location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform3uiv(GLint location,
    #      GLsizei count, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glUniform3uivEiiPKj',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform2uiv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform2uiv(GLint
    location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform2uiv(GLint location,
    #      GLsizei count, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glUniform2uivEiiPKj',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform1uiv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform1uiv(GLint
    location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform1uiv(GLint location,
    #      GLsizei count, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glUniform1uivEiiPKj',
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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform4ui(GLint
    location, GLuint v0, GLuint v1, GLuint v2, GLuint v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform4ui(GLint location,
    #      GLuint v0, GLuint v1, GLuint v2, GLuint v3)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glUniform4uiEijjjj',
        location, v0, v1, v2, v3,
    )

  @overload(int, int, int, int)
  def glUniform3ui(self, location: int, v0: int, v1: int, v2: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform3ui(GLint
    location, GLuint v0, GLuint v1, GLuint v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform3ui(GLint location,
    #      GLuint v0, GLuint v1, GLuint v2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glUniform3uiEijjj',
        location, v0, v1, v2,
    )

  @overload(int, int, int)
  def glUniform2ui(self, location: int, v0: int, v1: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform2ui(GLint
    location, GLuint v0, GLuint v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.

    v1 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform2ui(GLint location,
    #      GLuint v0, GLuint v1)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glUniform2uiEijj',
        location, v0, v1,
    )

  @overload(int, int)
  def glUniform1ui(self, location: int, v0: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform1ui(GLint
    location, GLuint v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform1ui(GLint location,
    #      GLuint v0)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glUniform1uiEij',
        location, v0,
    )

  @overload(int, object)
  def glGetFragDataLocation(self, program: int, name: object) -> int:
    """
    Calls Qt's 'GLint
    QOpenGLFunctions_4_4_Compatibility::glGetFragDataLocation(GLuint program,
    const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    name : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A str is passed on as its
      bytes in UTF-8, with a zero byte after them. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  GLint QOpenGLFunctions_4_4_Compatibility::glGetFragDataLocation(GLuint
    #      program, const GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glGetFragDataLocati'
        'onEjPKc',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glBindFragDataLocation(GLuint
    program, GLuint color, const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    color : int
      Passed on as it is.

    name : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A str is passed on as its
      bytes in UTF-8, with a zero byte after them. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBindFragDataLocation(GLuint
    #      program, GLuint color, const GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glBindFragDataLocat'
        'ionEjjPKc',
        program, color, name[0],
    )

  @overload(int, int)
  def glGetUniformuiv(self, program: int, location: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetUniformuiv(GLuint program, GLint
    location, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetUniformuiv(GLuint
    #      program, GLint location, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glGetUniformuivEjiP'
        'j',
        program, location, ctypes.addressof(params),
    )
    return params.value

  @overload(int, object)
  def glVertexAttribI4usv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribI4usv(GLuint index,
    const GLushort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribI4usv(GLuint
    #      index, const GLushort *v)
    v = self._memoryOf(v, ctypes.c_ushort, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glVertexAttribI4usv'
        'EjPKt',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribI4ubv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribI4ubv(GLuint index,
    const GLubyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribI4ubv(GLuint
    #      index, const GLubyte *v)
    v = self._memoryOf(v, ctypes.c_ubyte, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glVertexAttribI4ubv'
        'EjPKh',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribI4sv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribI4sv(GLuint index,
    const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribI4sv(GLuint
    #      index, const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glVertexAttribI4svE'
        'jPKs',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribI4bv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribI4bv(GLuint index,
    const GLbyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribI4bv(GLuint
    #      index, const GLbyte *v)
    v = self._memoryOf(v, ctypes.c_byte, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glVertexAttribI4bvE'
        'jPKa',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribI4uiv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribI4uiv(GLuint index,
    const GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribI4uiv(GLuint
    #      index, const GLuint *v)
    v = self._memoryOf(v, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glVertexAttribI4uiv'
        'EjPKj',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribI3uiv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribI3uiv(GLuint index,
    const GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribI3uiv(GLuint
    #      index, const GLuint *v)
    v = self._memoryOf(v, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glVertexAttribI3uiv'
        'EjPKj',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribI2uiv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribI2uiv(GLuint index,
    const GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribI2uiv(GLuint
    #      index, const GLuint *v)
    v = self._memoryOf(v, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glVertexAttribI2uiv'
        'EjPKj',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribI1uiv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribI1uiv(GLuint index,
    const GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribI1uiv(GLuint
    #      index, const GLuint *v)
    v = self._memoryOf(v, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glVertexAttribI1uiv'
        'EjPKj',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribI4iv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribI4iv(GLuint index,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribI4iv(GLuint
    #      index, const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glVertexAttribI4ivE'
        'jPKi',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribI3iv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribI3iv(GLuint index,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribI3iv(GLuint
    #      index, const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glVertexAttribI3ivE'
        'jPKi',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribI2iv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribI2iv(GLuint index,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribI2iv(GLuint
    #      index, const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glVertexAttribI2ivE'
        'jPKi',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribI1iv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribI1iv(GLuint index,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribI1iv(GLuint
    #      index, const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glVertexAttribI1ivE'
        'jPKi',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribI4ui(GLuint index,
    GLuint x, GLuint y, GLuint z, GLuint w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribI4ui(GLuint
    #      index, GLuint x, GLuint y, GLuint z, GLuint w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glVertexAttribI4uiE'
        'jjjjj',
        index, x, y, z, w,
    )

  @overload(int, int, int, int)
  def glVertexAttribI3ui(self, index: int, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribI3ui(GLuint index,
    GLuint x, GLuint y, GLuint z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribI3ui(GLuint
    #      index, GLuint x, GLuint y, GLuint z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glVertexAttribI3uiE'
        'jjjj',
        index, x, y, z,
    )

  @overload(int, int, int)
  def glVertexAttribI2ui(self, index: int, x: int, y: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribI2ui(GLuint index,
    GLuint x, GLuint y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribI2ui(GLuint
    #      index, GLuint x, GLuint y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glVertexAttribI2uiE'
        'jjj',
        index, x, y,
    )

  @overload(int, int)
  def glVertexAttribI1ui(self, index: int, x: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribI1ui(GLuint index,
    GLuint x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribI1ui(GLuint
    #      index, GLuint x)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glVertexAttribI1uiE'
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
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribI4i(GLuint index, GLint
    x, GLint y, GLint z, GLint w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribI4i(GLuint
    #      index, GLint x, GLint y, GLint z, GLint w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glVertexAttribI4iEj'
        'iiii',
        index, x, y, z, w,
    )

  @overload(int, int, int, int)
  def glVertexAttribI3i(self, index: int, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribI3i(GLuint index, GLint
    x, GLint y, GLint z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribI3i(GLuint
    #      index, GLint x, GLint y, GLint z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glVertexAttribI3iEj'
        'iii',
        index, x, y, z,
    )

  @overload(int, int, int)
  def glVertexAttribI2i(self, index: int, x: int, y: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribI2i(GLuint index, GLint
    x, GLint y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribI2i(GLuint
    #      index, GLint x, GLint y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glVertexAttribI2iEj'
        'ii',
        index, x, y,
    )

  @overload(int, int)
  def glVertexAttribI1i(self, index: int, x: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribI1i(GLuint index, GLint
    x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribI1i(GLuint
    #      index, GLint x)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glVertexAttribI1iEj'
        'i',
        index, x,
    )

  @overload(int, int)
  def glGetVertexAttribIuiv(self, index: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetVertexAttribIuiv(GLuint index,
    GLenum pname, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetVertexAttribIuiv(GLuint
    #      index, GLenum pname, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glGetVertexAttribIu'
        'ivEjjPj',
        index, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetVertexAttribIiv(self, index: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetVertexAttribIiv(GLuint index,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetVertexAttribIiv(GLuint
    #      index, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glGetVertexAttribIi'
        'vEjjPi',
        index, pname, ctypes.addressof(params),
    )
    return params.value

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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribIPointer(GLuint index,
    GLint size, GLenum type, GLsizei stride, const void *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribIPointer(GLuint
    #      index, GLint size, GLenum type, GLsizei stride, const void
    #      *pointer)
    pointer = self._memoryOf(pointer, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glVertexAttribIPoin'
        'terEjijiPKv',
        index, size, type, stride, pointer[0],
    )

  def glEndConditionalRender(self) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glEndConditionalRender()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glEndConditionalRender()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glEndConditionalRen'
        'derEv',
    )

  @overload(int, int)
  def glBeginConditionalRender(self, id: int, mode: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glBeginConditionalRender(GLuint id,
    GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    id : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBeginConditionalRender(
    #      GLuint id, GLenum mode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility24glBeginConditionalR'
        'enderEjj',
        id, mode,
    )

  @overload(int, int)
  def glClampColor(self, target: int, clamp: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glClampColor(GLenum
    target, GLenum clamp)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    clamp : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glClampColor(GLenum target,
    #      GLenum clamp)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glClampColorEjj',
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
    QOpenGLFunctions_4_4_Compatibility::glGetTransformFeedbackVarying(GLuint
    program, GLuint index, GLsizei bufSize, GLsizei *length, GLsizei *size,
    GLenum *type, GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    Tuple[int, int, int]
      What Qt left in 'length', 'size' and 'type', in that order.
    """
    #  void
    #      QOpenGLFunctions_4_4_Compatibility::glGetTransformFeedbackVarying(
    #      GLuint program, GLuint index, GLsizei bufSize, GLsizei *length,
    #      GLsizei *size, GLenum *type, GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, True)
    length = ctypes.c_int()
    size = ctypes.c_int()
    type = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility29glGetTransformFeedb'
        'ackVaryingEjjiPiS0_PjPc',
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
    QOpenGLFunctions_4_4_Compatibility::glTransformFeedbackVaryings(GLuint
    program, GLsizei count, const GLchar *const *varyings, GLenum
    bufferMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    count : int
      Passed on as it is.

    varyings : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of texts,
      each a str or bytes, is passed on as the addresses of the texts, each
      ending in a zero byte. An int is taken as an address and passed on as
      it is, and None as no address.

    bufferMode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTransformFeedbackVaryings(
    #      GLuint program, GLsizei count, const GLchar *const *varyings,
    #      GLenum bufferMode)
    varyings = self._memoryOf(varyings, ctypes.c_char_p, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility27glTransformFeedback'
        'VaryingsEjiPKPKcj',
        program, count, varyings[0], bufferMode,
    )

  @overload(int, int, int)
  def glBindBufferBase(self, target: int, index: int, buffer: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glBindBufferBase(GLenum target,
    GLuint index, GLuint buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.

    buffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBindBufferBase(GLenum
    #      target, GLuint index, GLuint buffer)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glBindBufferBaseEjj'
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
    QOpenGLFunctions_4_4_Compatibility::glBindBufferRange(GLenum target,
    GLuint index, GLuint buffer, GLintptr offset, GLsizeiptr size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glBindBufferRange(GLenum
    #      target, GLuint index, GLuint buffer, GLintptr offset, GLsizeiptr
    #      size)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glBindBufferRangeEj'
        'jjll',
        target, index, buffer, offset, size,
    )

  def glEndTransformFeedback(self) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glEndTransformFeedback()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glEndTransformFeedback()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glEndTransformFeedb'
        'ackEv',
    )

  @overload(int)
  def glBeginTransformFeedback(self, primitiveMode: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glBeginTransformFeedback(GLenum
    primitiveMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    primitiveMode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBeginTransformFeedback(
    #      GLenum primitiveMode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility24glBeginTransformFee'
        'dbackEj',
        primitiveMode,
    )

  @overload(int, int)
  def glIsEnabledi(self, target: int, index: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_4_Compatibility::glIsEnabledi(GLenum target, GLuint
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_4_Compatibility::glIsEnabledi(GLenum
    #      target, GLuint index)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glIsEnablediEjj',
        target, index,
    )

  @overload(int, int)
  def glDisablei(self, target: int, index: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glDisablei(GLenum
    target, GLuint index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glDisablei

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDisablei(GLenum target,
    #      GLuint index)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glDisableiEjj',
        target, index,
    )

  @overload(int, int)
  def glEnablei(self, target: int, index: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glEnablei(GLenum
    target, GLuint index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glEnablei

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glEnablei(GLenum target,
    #      GLuint index)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glEnableiEjj',
        target, index,
    )

  @overload(int, int)
  def glGetIntegeri_v(self, target: int, index: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetIntegeri_v(GLenum target, GLuint
    index, GLint *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetIntegeri_v(GLenum
    #      target, GLuint index, GLint *data)
    data = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glGetIntegeri_vEjjP'
        'i',
        target, index, ctypes.addressof(data),
    )
    return data.value

  @overload(int, int)
  def glGetBooleani_v(self, target: int, index: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetBooleani_v(GLenum target, GLuint
    index, GLboolean *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetBooleani_v(GLenum
    #      target, GLuint index, GLboolean *data)
    data = ctypes.c_ubyte()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glGetBooleani_vEjjP'
        'h',
        target, index, ctypes.addressof(data),
    )
    return data.value

  @overload(int, int, int, int, int)
  def glColorMaski(self, index: int, r: int, g: int, b: int, a: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColorMaski(GLuint
    index, GLboolean r, GLboolean g, GLboolean b, GLboolean a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glColorMaski(GLuint index,
    #      GLboolean r, GLboolean g, GLboolean b, GLboolean a)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glColorMaskiEjhhhh',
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
    QOpenGLFunctions_4_4_Compatibility::glUniformBlockBinding(GLuint program,
    GLuint uniformBlockIndex, GLuint uniformBlockBinding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    uniformBlockIndex : int
      Passed on as it is.

    uniformBlockBinding : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniformBlockBinding(GLuint
    #      program, GLuint uniformBlockIndex, GLuint uniformBlockBinding)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glUniformBlockBindi'
        'ngEjjj',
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
    QOpenGLFunctions_4_4_Compatibility::glGetActiveUniformBlockName(GLuint
    program, GLuint uniformBlockIndex, GLsizei bufSize, GLsizei *length,
    GLchar *uniformBlockName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    int
      What Qt left in 'length', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetActiveUniformBlockName(
    #      GLuint program, GLuint uniformBlockIndex, GLsizei bufSize, GLsizei
    #      *length, GLchar *uniformBlockName)
    uniformBlockName = self._memoryOf(uniformBlockName, ctypes.c_char, True)
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility27glGetActiveUniformB'
        'lockNameEjjiPiPc',
        program, uniformBlockIndex, bufSize, ctypes.addressof(length),
        uniformBlockName[0],
    )
    return length.value

  @overload(int, int, int)
  def glGetActiveUniformBlockiv(
      self,
      program: int,
      uniformBlockIndex: int,
      pname: int,
  ) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetActiveUniformBlockiv(GLuint
    program, GLuint uniformBlockIndex, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetActiveUniformBlockiv(
    #      GLuint program, GLuint uniformBlockIndex, GLenum pname, GLint
    #      *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glGetActiveUniformB'
        'lockivEjjjPi',
        program, uniformBlockIndex, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, object)
  def glGetUniformBlockIndex(
      self,
      program: int,
      uniformBlockName: object,
  ) -> int:
    """
    Calls Qt's 'GLuint
    QOpenGLFunctions_4_4_Compatibility::glGetUniformBlockIndex(GLuint
    program, const GLchar *uniformBlockName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    uniformBlockName : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A str is passed on as its
      bytes in UTF-8, with a zero byte after them. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  GLuint
    #      QOpenGLFunctions_4_4_Compatibility::glGetUniformBlockIndex(GLuint
    #      program, const GLchar *uniformBlockName)
    uniformBlockName = self._memoryOf(uniformBlockName, ctypes.c_char, False)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glGetUniformBlockIn'
        'dexEjPKc',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetActiveUniformName(GLuint
    program, GLuint uniformIndex, GLsizei bufSize, GLsizei *length, GLchar
    *uniformName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    int
      What Qt left in 'length', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetActiveUniformName(GLuint
    #      program, GLuint uniformIndex, GLsizei bufSize, GLsizei *length,
    #      GLchar *uniformName)
    uniformName = self._memoryOf(uniformName, ctypes.c_char, True)
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glGetActiveUniformN'
        'ameEjjiPiPc',
        program, uniformIndex, bufSize, ctypes.addressof(length),
        uniformName[0],
    )
    return length.value

  @overload(int, int, object, int)
  def glGetActiveUniformsiv(
      self,
      program: int,
      uniformCount: int,
      uniformIndices: object,
      pname: int,
  ) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetActiveUniformsiv(GLuint program,
    GLsizei uniformCount, const GLuint *uniformIndices, GLenum pname, GLint
    *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    uniformCount : int
      Passed on as it is.

    uniformIndices : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetActiveUniformsiv(GLuint
    #      program, GLsizei uniformCount, const GLuint *uniformIndices,
    #      GLenum pname, GLint *params)
    uniformIndices = self._memoryOf(uniformIndices, ctypes.c_uint, False)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glGetActiveUniforms'
        'ivEjiPKjjPi',
        program, uniformCount, uniformIndices[0], pname,
        ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, object)
  def glGetUniformIndices(
      self,
      program: int,
      uniformCount: int,
      uniformNames: object,
  ) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetUniformIndices(GLuint program,
    GLsizei uniformCount, const GLchar *const *uniformNames, GLuint
    *uniformIndices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    uniformCount : int
      Passed on as it is.

    uniformNames : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of texts,
      each a str or bytes, is passed on as the addresses of the texts, each
      ending in a zero byte. An int is taken as an address and passed on as
      it is, and None as no address.

    Returns
    -------

    int
      What Qt left in 'uniformIndices', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetUniformIndices(GLuint
    #      program, GLsizei uniformCount, const GLchar *const *uniformNames,
    #      GLuint *uniformIndices)
    uniformNames = self._memoryOf(uniformNames, ctypes.c_char_p, False)
    uniformIndices = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glGetUniformIndices'
        'EjiPKPKcPj',
        program, uniformCount, uniformNames[0],
        ctypes.addressof(uniformIndices),
    )
    return uniformIndices.value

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
    QOpenGLFunctions_4_4_Compatibility::glCopyBufferSubData(GLenum
    readTarget, GLenum writeTarget, GLintptr readOffset, GLintptr
    writeOffset, GLsizeiptr size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glCopyBufferSubData(GLenum
    #      readTarget, GLenum writeTarget, GLintptr readOffset, GLintptr
    #      writeOffset, GLsizeiptr size)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glCopyBufferSubData'
        'Ejjlll',
        readTarget, writeTarget, readOffset, writeOffset, size,
    )

  @overload(int)
  def glPrimitiveRestartIndex(self, index: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glPrimitiveRestartIndex(GLuint
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void
    #      QOpenGLFunctions_4_4_Compatibility::glPrimitiveRestartIndex(GLuint
    #      index)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility23glPrimitiveRestartI'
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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexBuffer(GLenum
    target, GLenum internalformat, GLuint buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    buffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexBuffer(GLenum target,
    #      GLenum internalformat, GLuint buffer)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glTexBufferEjjj',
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
    QOpenGLFunctions_4_4_Compatibility::glDrawElementsInstanced(GLenum mode,
    GLsizei count, GLenum type, const void *indices, GLsizei instancecount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    instancecount : int
      Passed on as it is.
    """
    #  void
    #      QOpenGLFunctions_4_4_Compatibility::glDrawElementsInstanced(GLenum
    #      mode, GLsizei count, GLenum type, const void *indices, GLsizei
    #      instancecount)
    indices = self._memoryOf(indices, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility23glDrawElementsInsta'
        'ncedEjijPKvi',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDrawArraysInstanced(GLenum mode,
    GLint first, GLsizei count, GLsizei instancecount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glDrawArraysInstanced(GLenum
    #      mode, GLint first, GLsizei count, GLsizei instancecount)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glDrawArraysInstanc'
        'edEjiii',
        mode, first, count, instancecount,
    )

  @overload(int, int)
  def glSampleMaski(self, maskNumber: int, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glSampleMaski(GLuint
    maskNumber, GLbitfield mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    maskNumber : int
      Passed on as it is.

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSampleMaski(GLuint
    #      maskNumber, GLbitfield mask)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glSampleMaskiEjj',
        maskNumber, mask,
    )

  @overload(int, int)
  def glGetMultisamplefv(self, pname: int, index: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetMultisamplefv(GLenum pname,
    GLuint index, GLfloat *val)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetMultisamplefv(GLenum
    #      pname, GLuint index, GLfloat *val)
    val = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glGetMultisamplefvE'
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
    QOpenGLFunctions_4_4_Compatibility::glTexImage3DMultisample(GLenum
    target, GLsizei samples, GLenum internalformat, GLsizei width, GLsizei
    height, GLsizei depth, GLboolean fixedsamplelocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #      QOpenGLFunctions_4_4_Compatibility::glTexImage3DMultisample(GLenum
    #      target, GLsizei samples, GLenum internalformat, GLsizei width,
    #      GLsizei height, GLsizei depth, GLboolean fixedsamplelocations)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility23glTexImage3DMultisa'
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
    QOpenGLFunctions_4_4_Compatibility::glTexImage2DMultisample(GLenum
    target, GLsizei samples, GLenum internalformat, GLsizei width, GLsizei
    height, GLboolean fixedsamplelocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #      QOpenGLFunctions_4_4_Compatibility::glTexImage2DMultisample(GLenum
    #      target, GLsizei samples, GLenum internalformat, GLsizei width,
    #      GLsizei height, GLboolean fixedsamplelocations)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility23glTexImage2DMultisa'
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
    QOpenGLFunctions_4_4_Compatibility::glFramebufferTexture(GLenum target,
    GLenum attachment, GLuint texture, GLint level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glFramebufferTexture(GLenum
    #      target, GLenum attachment, GLuint texture, GLint level)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glFramebufferTextur'
        'eEjjji',
        target, attachment, texture, level,
    )

  @overload(int, int)
  def glGetBufferParameteri64v(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetBufferParameteri64v(GLenum
    target, GLenum pname, GLint64 *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetBufferParameteri64v(
    #      GLenum target, GLenum pname, GLint64 *params)
    params = ctypes.c_longlong()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility24glGetBufferParamete'
        'ri64vEjjPl',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetInteger64i_v(self, target: int, index: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetInteger64i_v(GLenum target,
    GLuint index, GLint64 *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetInteger64i_v(GLenum
    #      target, GLuint index, GLint64 *data)
    data = ctypes.c_longlong()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glGetInteger64i_vEj'
        'jPl',
        target, index, ctypes.addressof(data),
    )
    return data.value

  @overload(int, int, int)
  @overload(NoneType, int, int)
  def glGetSynciv(
      self,
      sync: Optional[int],
      pname: int,
      bufSize: int,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glGetSynciv(GLsync
    sync, GLenum pname, GLsizei bufSize, GLsizei *length, GLint *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    sync : Optional[int]
      The address of a 'struct __GLsync', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.

    pname : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    Returns
    -------

    Tuple[int, int]
      What Qt left in 'length' and 'values', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetSynciv(GLsync sync,
    #      GLenum pname, GLsizei bufSize, GLsizei *length, GLint *values)
    length = ctypes.c_int()
    values = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glGetSyncivEP8__GLs'
        'yncjiPiS2_',
        sync, pname, bufSize, ctypes.addressof(length),
        ctypes.addressof(values),
    )
    return length.value, values.value

  @overload(int)
  def glGetInteger64v(self, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetInteger64v(GLenum pname, GLint64
    *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'data', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetInteger64v(GLenum pname,
    #      GLint64 *data)
    data = ctypes.c_longlong()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glGetInteger64vEjPl',
        pname, ctypes.addressof(data),
    )
    return data.value

  @overload(int, int, int)
  @overload(NoneType, int, int)
  def glWaitSync(
      self,
      sync: Optional[int],
      flags: int,
      timeout: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glWaitSync(GLsync
    sync, GLbitfield flags, GLuint64 timeout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glWaitSync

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
    #  void QOpenGLFunctions_4_4_Compatibility::glWaitSync(GLsync sync,
    #      GLbitfield flags, GLuint64 timeout)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glWaitSyncEP8__GLsy'
        'ncjm',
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
    Calls Qt's 'GLenum
    QOpenGLFunctions_4_4_Compatibility::glClientWaitSync(GLsync sync,
    GLbitfield flags, GLuint64 timeout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  GLenum QOpenGLFunctions_4_4_Compatibility::glClientWaitSync(GLsync
    #      sync, GLbitfield flags, GLuint64 timeout)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glClientWaitSyncEP8'
        '__GLsyncjm',
        sync, flags, timeout,
    )

  @overload(int)
  @overload(NoneType)
  def glDeleteSync(self, sync: Optional[int]) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glDeleteSync(GLsync
    sync)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    sync : Optional[int]
      The address of a 'struct __GLsync', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDeleteSync(GLsync sync)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glDeleteSyncEP8__GL'
        'sync',
        sync,
    )

  @overload(int)
  @overload(NoneType)
  def glIsSync(self, sync: Optional[int]) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_4_Compatibility::glIsSync(GLsync
    sync)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glIsSync

    Parameters
    ----------

    sync : Optional[int]
      The address of a 'struct __GLsync', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.
    """
    #  GLboolean QOpenGLFunctions_4_4_Compatibility::glIsSync(GLsync sync)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility8glIsSyncEP8__GLsync',
        sync,
    )

  @overload(int, int)
  def glFenceSync(self, condition: int, flags: int) -> Optional[int]:
    """
    Calls Qt's 'GLsync QOpenGLFunctions_4_4_Compatibility::glFenceSync(GLenum
    condition, GLbitfield flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  GLsync QOpenGLFunctions_4_4_Compatibility::glFenceSync(GLenum
    #      condition, GLbitfield flags)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glFenceSyncEjj',
        condition, flags,
    )

  @overload(int)
  def glProvokingVertex(self, mode: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProvokingVertex(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProvokingVertex(GLenum
    #      mode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glProvokingVertexEj',
        mode,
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
    QOpenGLFunctions_4_4_Compatibility::glMultiDrawElementsBaseVertex(GLenum
    mode, const GLsizei *count, GLenum type, const void *const *indices,
    GLsizei drawcount, const GLint *basevertex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    count : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    type : int
      Passed on as it is.

    indices : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    drawcount : int
      Passed on as it is.

    basevertex : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void
    #      QOpenGLFunctions_4_4_Compatibility::glMultiDrawElementsBaseVertex(
    #      GLenum mode, const GLsizei *count, GLenum type, const void *const
    #      *indices, GLsizei drawcount, const GLint *basevertex)
    count = self._memoryOf(count, ctypes.c_int, False)
    indices = self._memoryOf(indices, ctypes.c_void_p, False)
    basevertex = self._memoryOf(basevertex, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility29glMultiDrawElements'
        'BaseVertexEjPKijPKPKviS1_',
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
    QOpenGLFunctions_4_4_Compatibility::glDrawElementsInstancedBaseVertex(
    GLenum mode, GLsizei count, GLenum type, const void *indices, GLsizei
    instancecount, GLint basevertex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    instancecount : int
      Passed on as it is.

    basevertex : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::
    #      glDrawElementsInstancedBaseVertex(GLenum mode, GLsizei count,
    #      GLenum type, const void *indices, GLsizei instancecount, GLint
    #      basevertex)
    indices = self._memoryOf(indices, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility33glDrawElementsInsta'
        'ncedBaseVertexEjijPKvii',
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
    QOpenGLFunctions_4_4_Compatibility::glDrawRangeElementsBaseVertex(GLenum
    mode, GLuint start, GLuint end, GLsizei count, GLenum type, const void
    *indices, GLint basevertex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    basevertex : int
      Passed on as it is.
    """
    #  void
    #      QOpenGLFunctions_4_4_Compatibility::glDrawRangeElementsBaseVertex(
    #      GLenum mode, GLuint start, GLuint end, GLsizei count, GLenum type,
    #      const void *indices, GLint basevertex)
    indices = self._memoryOf(indices, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility29glDrawRangeElements'
        'BaseVertexEjjjijPKvi',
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
    QOpenGLFunctions_4_4_Compatibility::glDrawElementsBaseVertex(GLenum mode,
    GLsizei count, GLenum type, const void *indices, GLint basevertex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    basevertex : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDrawElementsBaseVertex(
    #      GLenum mode, GLsizei count, GLenum type, const void *indices,
    #      GLint basevertex)
    indices = self._memoryOf(indices, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility24glDrawElementsBaseV'
        'ertexEjijPKvi',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribP4uiv(GLuint index,
    GLenum type, GLboolean normalized, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribP4uiv(GLuint
    #      index, GLenum type, GLboolean normalized, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glVertexAttribP4uiv'
        'EjjhPKj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribP4ui(GLuint index,
    GLenum type, GLboolean normalized, GLuint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribP4ui(GLuint
    #      index, GLenum type, GLboolean normalized, GLuint value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glVertexAttribP4uiE'
        'jjhj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribP3uiv(GLuint index,
    GLenum type, GLboolean normalized, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribP3uiv(GLuint
    #      index, GLenum type, GLboolean normalized, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glVertexAttribP3uiv'
        'EjjhPKj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribP3ui(GLuint index,
    GLenum type, GLboolean normalized, GLuint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribP3ui(GLuint
    #      index, GLenum type, GLboolean normalized, GLuint value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glVertexAttribP3uiE'
        'jjhj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribP2uiv(GLuint index,
    GLenum type, GLboolean normalized, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribP2uiv(GLuint
    #      index, GLenum type, GLboolean normalized, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glVertexAttribP2uiv'
        'EjjhPKj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribP2ui(GLuint index,
    GLenum type, GLboolean normalized, GLuint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribP2ui(GLuint
    #      index, GLenum type, GLboolean normalized, GLuint value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glVertexAttribP2uiE'
        'jjhj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribP1uiv(GLuint index,
    GLenum type, GLboolean normalized, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribP1uiv(GLuint
    #      index, GLenum type, GLboolean normalized, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glVertexAttribP1uiv'
        'EjjhPKj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribP1ui(GLuint index,
    GLenum type, GLboolean normalized, GLuint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribP1ui(GLuint
    #      index, GLenum type, GLboolean normalized, GLuint value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glVertexAttribP1uiE'
        'jjhj',
        index, type, normalized, value,
    )

  @overload(int, int)
  def glVertexAttribDivisor(self, index: int, divisor: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribDivisor(GLuint index,
    GLuint divisor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    divisor : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribDivisor(GLuint
    #      index, GLuint divisor)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glVertexAttribDivis'
        'orEjj',
        index, divisor,
    )

  @overload(int, int)
  def glGetQueryObjectui64v(self, id: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetQueryObjectui64v(GLuint id,
    GLenum pname, GLuint64 *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetQueryObjectui64v(GLuint
    #      id, GLenum pname, GLuint64 *params)
    params = ctypes.c_ulonglong()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glGetQueryObjectui6'
        '4vEjjPm',
        id, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetQueryObjecti64v(self, id: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetQueryObjecti64v(GLuint id,
    GLenum pname, GLint64 *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetQueryObjecti64v(GLuint
    #      id, GLenum pname, GLint64 *params)
    params = ctypes.c_longlong()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glGetQueryObjecti64'
        'vEjjPl',
        id, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glQueryCounter(self, id: int, target: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glQueryCounter(GLuint id, GLenum
    target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    id : int
      Passed on as it is.

    target : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glQueryCounter(GLuint id,
    #      GLenum target)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glQueryCounterEjj',
        id, target,
    )

  @overload(int, int)
  def glGetSamplerParameterIuiv(self, sampler: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetSamplerParameterIuiv(GLuint
    sampler, GLenum pname, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetSamplerParameterIuiv(
    #      GLuint sampler, GLenum pname, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glGetSamplerParamet'
        'erIuivEjjPj',
        sampler, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetSamplerParameterfv(self, sampler: int, pname: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetSamplerParameterfv(GLuint
    sampler, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #      QOpenGLFunctions_4_4_Compatibility::glGetSamplerParameterfv(GLuint
    #      sampler, GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility23glGetSamplerParamet'
        'erfvEjjPf',
        sampler, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetSamplerParameterIiv(self, sampler: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetSamplerParameterIiv(GLuint
    sampler, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetSamplerParameterIiv(
    #      GLuint sampler, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility24glGetSamplerParamet'
        'erIivEjjPi',
        sampler, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetSamplerParameteriv(self, sampler: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetSamplerParameteriv(GLuint
    sampler, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #      QOpenGLFunctions_4_4_Compatibility::glGetSamplerParameteriv(GLuint
    #      sampler, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility23glGetSamplerParamet'
        'erivEjjPi',
        sampler, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, object)
  def glSamplerParameterIuiv(
      self,
      sampler: int,
      pname: int,
      param: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glSamplerParameterIuiv(GLuint
    sampler, GLenum pname, const GLuint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    sampler : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSamplerParameterIuiv(GLuint
    #      sampler, GLenum pname, const GLuint *param)
    param = self._memoryOf(param, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glSamplerParameterI'
        'uivEjjPKj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glSamplerParameterIiv(GLuint sampler,
    GLenum pname, const GLint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    sampler : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSamplerParameterIiv(GLuint
    #      sampler, GLenum pname, const GLint *param)
    param = self._memoryOf(param, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glSamplerParameterI'
        'ivEjjPKi',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glSamplerParameterfv(GLuint sampler,
    GLenum pname, const GLfloat *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    sampler : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSamplerParameterfv(GLuint
    #      sampler, GLenum pname, const GLfloat *param)
    param = self._memoryOf(param, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glSamplerParameterf'
        'vEjjPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glSamplerParameterf(GLuint sampler,
    GLenum pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    sampler : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSamplerParameterf(GLuint
    #      sampler, GLenum pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glSamplerParameterf'
        'Ejjf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glSamplerParameteriv(GLuint sampler,
    GLenum pname, const GLint *param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    sampler : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSamplerParameteriv(GLuint
    #      sampler, GLenum pname, const GLint *param)
    param = self._memoryOf(param, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glSamplerParameteri'
        'vEjjPKi',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glSamplerParameteri(GLuint sampler,
    GLenum pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    sampler : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSamplerParameteri(GLuint
    #      sampler, GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glSamplerParameteri'
        'Ejji',
        sampler, pname, param,
    )

  @overload(int, int)
  def glBindSampler(self, unit: int, sampler: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glBindSampler(GLuint
    unit, GLuint sampler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    unit : int
      Passed on as it is.

    sampler : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBindSampler(GLuint unit,
    #      GLuint sampler)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glBindSamplerEjj',
        unit, sampler,
    )

  @overload(int)
  def glIsSampler(self, sampler: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_4_Compatibility::glIsSampler(GLuint sampler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    sampler : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_4_Compatibility::glIsSampler(GLuint
    #      sampler)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glIsSamplerEj',
        sampler,
    )

  @overload(int, object)
  def glDeleteSamplers(self, count: int, samplers: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDeleteSamplers(GLsizei count, const
    GLuint *samplers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    count : int
      Passed on as it is.

    samplers : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDeleteSamplers(GLsizei
    #      count, const GLuint *samplers)
    samplers = self._memoryOf(samplers, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glDeleteSamplersEiP'
        'Kj',
        count, samplers[0],
    )

  @overload(int)
  def glGenSamplers(self, count: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGenSamplers(GLsizei count, GLuint
    *samplers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    count : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'samplers', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGenSamplers(GLsizei count,
    #      GLuint *samplers)
    samplers = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glGenSamplersEiPj',
        count, ctypes.addressof(samplers),
    )
    return samplers.value

  @overload(int, object)
  def glGetFragDataIndex(self, program: int, name: object) -> int:
    """
    Calls Qt's 'GLint
    QOpenGLFunctions_4_4_Compatibility::glGetFragDataIndex(GLuint program,
    const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    name : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A str is passed on as its
      bytes in UTF-8, with a zero byte after them. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  GLint QOpenGLFunctions_4_4_Compatibility::glGetFragDataIndex(GLuint
    #      program, const GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glGetFragDataIndexE'
        'jPKc',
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
    QOpenGLFunctions_4_4_Compatibility::glBindFragDataLocationIndexed(GLuint
    program, GLuint colorNumber, GLuint index, const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A str is passed on as its
      bytes in UTF-8, with a zero byte after them. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void
    #      QOpenGLFunctions_4_4_Compatibility::glBindFragDataLocationIndexed(
    #      GLuint program, GLuint colorNumber, GLuint index, const GLchar
    #      *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility29glBindFragDataLocat'
        'ionIndexedEjjjPKc',
        program, colorNumber, index, name[0],
    )

  @overload(int, int, int)
  def glGetQueryIndexediv(self, target: int, index: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetQueryIndexediv(GLenum target,
    GLuint index, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetQueryIndexediv(GLenum
    #      target, GLuint index, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glGetQueryIndexediv'
        'EjjjPi',
        target, index, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glEndQueryIndexed(self, target: int, index: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glEndQueryIndexed(GLenum target,
    GLuint index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glEndQueryIndexed(GLenum
    #      target, GLuint index)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glEndQueryIndexedEj'
        'j',
        target, index,
    )

  @overload(int, int, int)
  def glBeginQueryIndexed(self, target: int, index: int, id: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glBeginQueryIndexed(GLenum target,
    GLuint index, GLuint id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    index : int
      Passed on as it is.

    id : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBeginQueryIndexed(GLenum
    #      target, GLuint index, GLuint id)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glBeginQueryIndexed'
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
    QOpenGLFunctions_4_4_Compatibility::glDrawTransformFeedbackStream(GLenum
    mode, GLuint id, GLuint stream)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #      QOpenGLFunctions_4_4_Compatibility::glDrawTransformFeedbackStream(
    #      GLenum mode, GLuint id, GLuint stream)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility29glDrawTransformFeed'
        'backStreamEjjj',
        mode, id, stream,
    )

  @overload(int, int)
  def glDrawTransformFeedback(self, mode: int, id: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDrawTransformFeedback(GLenum mode,
    GLuint id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    id : int
      Passed on as it is.
    """
    #  void
    #      QOpenGLFunctions_4_4_Compatibility::glDrawTransformFeedback(GLenum
    #      mode, GLuint id)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility23glDrawTransformFeed'
        'backEjj',
        mode, id,
    )

  def glResumeTransformFeedback(self) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glResumeTransformFeedback()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glResumeTransformFeedback()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glResumeTransformFe'
        'edbackEv',
    )

  def glPauseTransformFeedback(self) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glPauseTransformFeedback()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPauseTransformFeedback()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility24glPauseTransformFee'
        'dbackEv',
    )

  @overload(int)
  def glIsTransformFeedback(self, id: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_4_Compatibility::glIsTransformFeedback(GLuint id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  GLboolean
    #      QOpenGLFunctions_4_4_Compatibility::glIsTransformFeedback(GLuint
    #      id)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glIsTransformFeedba'
        'ckEj',
        id,
    )

  @overload(int)
  def glGenTransformFeedbacks(self, n: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGenTransformFeedbacks(GLsizei n,
    GLuint *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'ids', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGenTransformFeedbacks(
    #      GLsizei n, GLuint *ids)
    ids = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility23glGenTransformFeedb'
        'acksEiPj',
        n, ctypes.addressof(ids),
    )
    return ids.value

  @overload(int, object)
  def glDeleteTransformFeedbacks(self, n: int, ids: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDeleteTransformFeedbacks(GLsizei n,
    const GLuint *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    ids : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDeleteTransformFeedbacks(
    #      GLsizei n, const GLuint *ids)
    ids = self._memoryOf(ids, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility26glDeleteTransformFe'
        'edbacksEiPKj',
        n, ids[0],
    )

  @overload(int, int)
  def glBindTransformFeedback(self, target: int, id: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glBindTransformFeedback(GLenum
    target, GLuint id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    id : int
      Passed on as it is.
    """
    #  void
    #      QOpenGLFunctions_4_4_Compatibility::glBindTransformFeedback(GLenum
    #      target, GLuint id)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility23glBindTransformFeed'
        'backEjj',
        target, id,
    )

  @overload(int, object)
  def glPatchParameterfv(self, pname: int, values: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glPatchParameterfv(GLenum pname,
    const GLfloat *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    values : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPatchParameterfv(GLenum
    #      pname, const GLfloat *values)
    values = self._memoryOf(values, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glPatchParameterfvE'
        'jPKf',
        pname, values[0],
    )

  @overload(int, int)
  def glPatchParameteri(self, pname: int, value: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glPatchParameteri(GLenum pname, GLint
    value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    value : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPatchParameteri(GLenum
    #      pname, GLint value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glPatchParameteriEj'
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
    QOpenGLFunctions_4_4_Compatibility::glGetProgramStageiv(GLuint program,
    GLenum shadertype, GLenum pname, GLint *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetProgramStageiv(GLuint
    #      program, GLenum shadertype, GLenum pname, GLint *values)
    values = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glGetProgramStageiv'
        'EjjjPi',
        program, shadertype, pname, ctypes.addressof(values),
    )
    return values.value

  @overload(int, int)
  def glGetUniformSubroutineuiv(self, shadertype: int, location: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetUniformSubroutineuiv(GLenum
    shadertype, GLint location, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetUniformSubroutineuiv(
    #      GLenum shadertype, GLint location, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glGetUniformSubrout'
        'ineuivEjiPj',
        shadertype, location, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, object)
  def glUniformSubroutinesuiv(
      self,
      shadertype: int,
      count: int,
      indices: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glUniformSubroutinesuiv(GLenum
    shadertype, GLsizei count, const GLuint *indices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    shadertype : int
      Passed on as it is.

    count : int
      Passed on as it is.

    indices : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void
    #      QOpenGLFunctions_4_4_Compatibility::glUniformSubroutinesuiv(GLenum
    #      shadertype, GLsizei count, const GLuint *indices)
    indices = self._memoryOf(indices, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility23glUniformSubroutine'
        'suivEjiPKj',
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
    QOpenGLFunctions_4_4_Compatibility::glGetActiveSubroutineName(GLuint
    program, GLenum shadertype, GLuint index, GLsizei bufsize, GLsizei
    *length, GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    int
      What Qt left in 'length', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetActiveSubroutineName(
    #      GLuint program, GLenum shadertype, GLuint index, GLsizei bufsize,
    #      GLsizei *length, GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, True)
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glGetActiveSubrouti'
        'neNameEjjjiPiPc',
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
    QOpenGLFunctions_4_4_Compatibility::glGetActiveSubroutineUniformName(
    GLuint program, GLenum shadertype, GLuint index, GLsizei bufsize, GLsizei
    *length, GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    int
      What Qt left in 'length', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::
    #      glGetActiveSubroutineUniformName(GLuint program, GLenum
    #      shadertype, GLuint index, GLsizei bufsize, GLsizei *length, GLchar
    #      *name)
    name = self._memoryOf(name, ctypes.c_char, True)
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility32glGetActiveSubrouti'
        'neUniformNameEjjjiPiPc',
        program, shadertype, index, bufsize, ctypes.addressof(length),
        name[0],
    )
    return length.value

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
    QOpenGLFunctions_4_4_Compatibility::glGetActiveSubroutineUniformiv(GLuint
    program, GLenum shadertype, GLuint index, GLenum pname, GLint *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::
    #      glGetActiveSubroutineUniformiv(GLuint program, GLenum shadertype,
    #      GLuint index, GLenum pname, GLint *values)
    values = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility30glGetActiveSubrouti'
        'neUniformivEjjjjPi',
        program, shadertype, index, pname, ctypes.addressof(values),
    )
    return values.value

  @overload(int, int, object)
  def glGetSubroutineIndex(
      self,
      program: int,
      shadertype: int,
      name: object,
  ) -> int:
    """
    Calls Qt's 'GLuint
    QOpenGLFunctions_4_4_Compatibility::glGetSubroutineIndex(GLuint program,
    GLenum shadertype, const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    shadertype : int
      Passed on as it is.

    name : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A str is passed on as its
      bytes in UTF-8, with a zero byte after them. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  GLuint QOpenGLFunctions_4_4_Compatibility::glGetSubroutineIndex(GLuint
    #      program, GLenum shadertype, const GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glGetSubroutineInde'
        'xEjjPKc',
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
    QOpenGLFunctions_4_4_Compatibility::glGetSubroutineUniformLocation(GLuint
    program, GLenum shadertype, const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    shadertype : int
      Passed on as it is.

    name : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A str is passed on as its
      bytes in UTF-8, with a zero byte after them. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  GLint QOpenGLFunctions_4_4_Compatibility::
    #      glGetSubroutineUniformLocation(GLuint program, GLenum shadertype,
    #      const GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility30glGetSubroutineUnif'
        'ormLocationEjjPKc',
        program, shadertype, name[0],
    )

  @overload(int, int)
  def glGetUniformdv(self, program: int, location: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetUniformdv(GLuint program, GLint
    location, GLdouble *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetUniformdv(GLuint
    #      program, GLint location, GLdouble *params)
    params = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glGetUniformdvEjiPd',
        program, location, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int, object)
  def glUniformMatrix4x3dv(
      self,
      location: int,
      count: int,
      transpose: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glUniformMatrix4x3dv(GLint location,
    GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniformMatrix4x3dv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLdouble
    #      *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glUniformMatrix4x3d'
        'vEiihPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glUniformMatrix4x2dv(GLint location,
    GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniformMatrix4x2dv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLdouble
    #      *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glUniformMatrix4x2d'
        'vEiihPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glUniformMatrix3x4dv(GLint location,
    GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniformMatrix3x4dv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLdouble
    #      *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glUniformMatrix3x4d'
        'vEiihPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glUniformMatrix3x2dv(GLint location,
    GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniformMatrix3x2dv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLdouble
    #      *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glUniformMatrix3x2d'
        'vEiihPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glUniformMatrix2x4dv(GLint location,
    GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniformMatrix2x4dv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLdouble
    #      *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glUniformMatrix2x4d'
        'vEiihPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glUniformMatrix2x3dv(GLint location,
    GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniformMatrix2x3dv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLdouble
    #      *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glUniformMatrix2x3d'
        'vEiihPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glUniformMatrix4dv(GLint location,
    GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniformMatrix4dv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLdouble
    #      *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glUniformMatrix4dvE'
        'iihPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glUniformMatrix3dv(GLint location,
    GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniformMatrix3dv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLdouble
    #      *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glUniformMatrix3dvE'
        'iihPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glUniformMatrix2dv(GLint location,
    GLsizei count, GLboolean transpose, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniformMatrix2dv(GLint
    #      location, GLsizei count, GLboolean transpose, const GLdouble
    #      *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glUniformMatrix2dvE'
        'iihPKd',
        location, count, transpose, value[0],
    )

  @overload(int, int, object)
  def glUniform4dv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform4dv(GLint
    location, GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform4dv(GLint location,
    #      GLsizei count, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glUniform4dvEiiPKd',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform3dv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform3dv(GLint
    location, GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform3dv(GLint location,
    #      GLsizei count, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glUniform3dvEiiPKd',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform2dv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform2dv(GLint
    location, GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform2dv(GLint location,
    #      GLsizei count, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glUniform2dvEiiPKd',
        location, count, value[0],
    )

  @overload(int, int, object)
  def glUniform1dv(self, location: int, count: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform1dv(GLint
    location, GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    count : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform1dv(GLint location,
    #      GLsizei count, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glUniform1dvEiiPKd',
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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform4d(GLint
    location, GLdouble x, GLdouble y, GLdouble z, GLdouble w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform4d(GLint location,
    #      GLdouble x, GLdouble y, GLdouble z, GLdouble w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glUniform4dEidddd',
        location, x, y, z, w,
    )

  @overload(int, float, float, float)
  def glUniform3d(self, location: int, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform3d(GLint
    location, GLdouble x, GLdouble y, GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform3d(GLint location,
    #      GLdouble x, GLdouble y, GLdouble z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glUniform3dEiddd',
        location, x, y, z,
    )

  @overload(int, float, float)
  def glUniform2d(self, location: int, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform2d(GLint
    location, GLdouble x, GLdouble y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform2d(GLint location,
    #      GLdouble x, GLdouble y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glUniform2dEidd',
        location, x, y,
    )

  @overload(int, float)
  def glUniform1d(self, location: int, x: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glUniform1d(GLint
    location, GLdouble x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    location : int
      Passed on as it is.

    x : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUniform1d(GLint location,
    #      GLdouble x)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glUniform1dEid',
        location, x,
    )

  @overload(int, int, object)
  def glDrawElementsIndirect(
      self,
      mode: int,
      type: int,
      indirect: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDrawElementsIndirect(GLenum mode,
    GLenum type, const void *indirect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    type : int
      Passed on as it is.

    indirect : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDrawElementsIndirect(GLenum
    #      mode, GLenum type, const void *indirect)
    indirect = self._memoryOf(indirect, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glDrawElementsIndir'
        'ectEjjPKv',
        mode, type, indirect[0],
    )

  @overload(int, object)
  def glDrawArraysIndirect(self, mode: int, indirect: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDrawArraysIndirect(GLenum mode,
    const void *indirect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    indirect : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDrawArraysIndirect(GLenum
    #      mode, const void *indirect)
    indirect = self._memoryOf(indirect, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glDrawArraysIndirec'
        'tEjPKv',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glBlendFuncSeparatei(GLuint buf,
    GLenum srcRGB, GLenum dstRGB, GLenum srcAlpha, GLenum dstAlpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glBlendFuncSeparatei(GLuint
    #      buf, GLenum srcRGB, GLenum dstRGB, GLenum srcAlpha, GLenum
    #      dstAlpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glBlendFuncSeparate'
        'iEjjjjj',
        buf, srcRGB, dstRGB, srcAlpha, dstAlpha,
    )

  @overload(int, int, int)
  def glBlendFunci(self, buf: int, src: int, dst: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glBlendFunci(GLuint
    buf, GLenum src, GLenum dst)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    buf : int
      Passed on as it is.

    src : int
      Passed on as it is.

    dst : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBlendFunci(GLuint buf,
    #      GLenum src, GLenum dst)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glBlendFunciEjjj',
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
    QOpenGLFunctions_4_4_Compatibility::glBlendEquationSeparatei(GLuint buf,
    GLenum modeRGB, GLenum modeAlpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    buf : int
      Passed on as it is.

    modeRGB : int
      Passed on as it is.

    modeAlpha : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBlendEquationSeparatei(
    #      GLuint buf, GLenum modeRGB, GLenum modeAlpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility24glBlendEquationSepa'
        'rateiEjjj',
        buf, modeRGB, modeAlpha,
    )

  @overload(int, int)
  def glBlendEquationi(self, buf: int, mode: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glBlendEquationi(GLuint buf, GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    buf : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBlendEquationi(GLuint buf,
    #      GLenum mode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glBlendEquationiEjj',
        buf, mode,
    )

  @overload(float)
  def glMinSampleShading(self, value: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMinSampleShading(GLfloat value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMinSampleShading(GLfloat
    #      value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glMinSampleShadingE'
        'f',
        value,
    )

  @overload(int, int)
  def glGetDoublei_v(self, target: int, index: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetDoublei_v(GLenum target, GLuint
    index, GLdouble *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetDoublei_v(GLenum target,
    #      GLuint index, GLdouble *data)
    data = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glGetDoublei_vEjjPd',
        target, index, ctypes.addressof(data),
    )
    return data.value

  @overload(int, int)
  def glGetFloati_v(self, target: int, index: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glGetFloati_v(GLenum
    target, GLuint index, GLfloat *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetFloati_v(GLenum target,
    #      GLuint index, GLfloat *data)
    data = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glGetFloati_vEjjPf',
        target, index, ctypes.addressof(data),
    )
    return data.value

  @overload(int, float, float)
  def glDepthRangeIndexed(self, index: int, n: float, f: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDepthRangeIndexed(GLuint index,
    GLdouble n, GLdouble f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    n : float
      Passed on as it is.

    f : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDepthRangeIndexed(GLuint
    #      index, GLdouble n, GLdouble f)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glDepthRangeIndexed'
        'Ejdd',
        index, n, f,
    )

  @overload(int, int, object)
  def glDepthRangeArrayv(self, first: int, count: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDepthRangeArrayv(GLuint first,
    GLsizei count, const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDepthRangeArrayv(GLuint
    #      first, GLsizei count, const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glDepthRangeArrayvE'
        'jiPKd',
        first, count, v[0],
    )

  @overload(int, object)
  def glScissorIndexedv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glScissorIndexedv(GLuint index, const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glScissorIndexedv(GLuint
    #      index, const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glScissorIndexedvEj'
        'PKi',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glScissorIndexed(GLuint index, GLint
    left, GLint bottom, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glScissorIndexed(GLuint
    #      index, GLint left, GLint bottom, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glScissorIndexedEji'
        'iii',
        index, left, bottom, width, height,
    )

  @overload(int, int, object)
  def glScissorArrayv(self, first: int, count: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glScissorArrayv(GLuint first, GLsizei
    count, const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glScissorArrayv(GLuint first,
    #      GLsizei count, const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glScissorArrayvEjiP'
        'Ki',
        first, count, v[0],
    )

  @overload(int, object)
  def glViewportIndexedfv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glViewportIndexedfv(GLuint index,
    const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glViewportIndexedfv(GLuint
    #      index, const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glViewportIndexedfv'
        'EjPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glViewportIndexedf(GLuint index,
    GLfloat x, GLfloat y, GLfloat w, GLfloat h)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glViewportIndexedf(GLuint
    #      index, GLfloat x, GLfloat y, GLfloat w, GLfloat h)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glViewportIndexedfE'
        'jffff',
        index, x, y, w, h,
    )

  @overload(int, int, object)
  def glViewportArrayv(self, first: int, count: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glViewportArrayv(GLuint first,
    GLsizei count, const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glViewportArrayv(GLuint
    #      first, GLsizei count, const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glViewportArrayvEji'
        'PKf',
        first, count, v[0],
    )

  @overload(int, int)
  def glGetVertexAttribLdv(self, index: int, pname: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetVertexAttribLdv(GLuint index,
    GLenum pname, GLdouble *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetVertexAttribLdv(GLuint
    #      index, GLenum pname, GLdouble *params)
    params = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glGetVertexAttribLd'
        'vEjjPd',
        index, pname, ctypes.addressof(params),
    )
    return params.value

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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribLPointer(GLuint index,
    GLint size, GLenum type, GLsizei stride, const void *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribLPointer(GLuint
    #      index, GLint size, GLenum type, GLsizei stride, const void
    #      *pointer)
    pointer = self._memoryOf(pointer, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glVertexAttribLPoin'
        'terEjijiPKv',
        index, size, type, stride, pointer[0],
    )

  @overload(int, object)
  def glVertexAttribL4dv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribL4dv(GLuint index,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribL4dv(GLuint
    #      index, const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glVertexAttribL4dvE'
        'jPKd',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribL3dv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribL3dv(GLuint index,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribL3dv(GLuint
    #      index, const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glVertexAttribL3dvE'
        'jPKd',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribL2dv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribL2dv(GLuint index,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribL2dv(GLuint
    #      index, const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glVertexAttribL2dvE'
        'jPKd',
        index, v[0],
    )

  @overload(int, object)
  def glVertexAttribL1dv(self, index: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribL1dv(GLuint index,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribL1dv(GLuint
    #      index, const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glVertexAttribL1dvE'
        'jPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribL4d(GLuint index,
    GLdouble x, GLdouble y, GLdouble z, GLdouble w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribL4d(GLuint
    #      index, GLdouble x, GLdouble y, GLdouble z, GLdouble w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glVertexAttribL4dEj'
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
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribL3d(GLuint index,
    GLdouble x, GLdouble y, GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribL3d(GLuint
    #      index, GLdouble x, GLdouble y, GLdouble z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glVertexAttribL3dEj'
        'ddd',
        index, x, y, z,
    )

  @overload(int, float, float)
  def glVertexAttribL2d(self, index: int, x: float, y: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribL2d(GLuint index,
    GLdouble x, GLdouble y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribL2d(GLuint
    #      index, GLdouble x, GLdouble y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glVertexAttribL2dEj'
        'dd',
        index, x, y,
    )

  @overload(int, float)
  def glVertexAttribL1d(self, index: int, x: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribL1d(GLuint index,
    GLdouble x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribL1d(GLuint
    #      index, GLdouble x)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glVertexAttribL1dEj'
        'd',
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
    QOpenGLFunctions_4_4_Compatibility::glGetProgramPipelineInfoLog(GLuint
    pipeline, GLsizei bufSize, GLsizei *length, GLchar *infoLog)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    pipeline : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    infoLog : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    int
      What Qt left in 'length', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetProgramPipelineInfoLog(
    #      GLuint pipeline, GLsizei bufSize, GLsizei *length, GLchar
    #      *infoLog)
    infoLog = self._memoryOf(infoLog, ctypes.c_char, True)
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility27glGetProgramPipelin'
        'eInfoLogEjiPiPc',
        pipeline, bufSize, ctypes.addressof(length), infoLog[0],
    )
    return length.value

  @overload(int)
  def glValidateProgramPipeline(self, pipeline: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glValidateProgramPipeline(GLuint
    pipeline)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    pipeline : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glValidateProgramPipeline(
    #      GLuint pipeline)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glValidateProgramPi'
        'pelineEj',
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
    QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix4x3dv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix4x3dv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility27glProgramUniformMat'
        'rix4x3dvEjiihPKd',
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
    QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix3x4dv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix3x4dv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility27glProgramUniformMat'
        'rix3x4dvEjiihPKd',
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
    QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix4x2dv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix4x2dv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility27glProgramUniformMat'
        'rix4x2dvEjiihPKd',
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
    QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix2x4dv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix2x4dv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility27glProgramUniformMat'
        'rix2x4dvEjiihPKd',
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
    QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix3x2dv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix3x2dv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility27glProgramUniformMat'
        'rix3x2dvEjiihPKd',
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
    QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix2x3dv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix2x3dv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility27glProgramUniformMat'
        'rix2x3dvEjiihPKd',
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
    QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix4x3fv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix4x3fv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility27glProgramUniformMat'
        'rix4x3fvEjiihPKf',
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
    QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix3x4fv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix3x4fv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility27glProgramUniformMat'
        'rix3x4fvEjiihPKf',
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
    QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix4x2fv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix4x2fv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility27glProgramUniformMat'
        'rix4x2fvEjiihPKf',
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
    QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix2x4fv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix2x4fv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility27glProgramUniformMat'
        'rix2x4fvEjiihPKf',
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
    QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix3x2fv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix3x2fv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility27glProgramUniformMat'
        'rix3x2fvEjiihPKf',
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
    QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix2x3fv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix2x3fv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility27glProgramUniformMat'
        'rix2x3fvEjiihPKf',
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
    QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix4dv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix4dv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glProgramUniformMat'
        'rix4dvEjiihPKd',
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
    QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix3dv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix3dv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glProgramUniformMat'
        'rix3dvEjiihPKd',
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
    QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix2dv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix2dv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glProgramUniformMat'
        'rix2dvEjiihPKd',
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
    QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix4fv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix4fv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glProgramUniformMat'
        'rix4fvEjiihPKf',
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
    QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix3fv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix3fv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glProgramUniformMat'
        'rix3fvEjiihPKf',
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
    QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix2fv(GLuint
    program, GLint location, GLsizei count, GLboolean transpose, const
    GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniformMatrix2fv(
    #      GLuint program, GLint location, GLsizei count, GLboolean
    #      transpose, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glProgramUniformMat'
        'rix2fvEjiihPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform4uiv(GLuint program,
    GLint location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform4uiv(GLuint
    #      program, GLint location, GLsizei count, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glProgramUniform4ui'
        'vEjiiPKj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform4ui(GLuint program,
    GLint location, GLuint v0, GLuint v1, GLuint v2, GLuint v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform4ui(GLuint
    #      program, GLint location, GLuint v0, GLuint v1, GLuint v2, GLuint
    #      v3)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glProgramUniform4ui'
        'Ejijjjj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform4dv(GLuint program,
    GLint location, GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform4dv(GLuint
    #      program, GLint location, GLsizei count, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glProgramUniform4dv'
        'EjiiPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform4d(GLuint program,
    GLint location, GLdouble v0, GLdouble v1, GLdouble v2, GLdouble v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform4d(GLuint
    #      program, GLint location, GLdouble v0, GLdouble v1, GLdouble v2,
    #      GLdouble v3)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glProgramUniform4dE'
        'jidddd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform4fv(GLuint program,
    GLint location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform4fv(GLuint
    #      program, GLint location, GLsizei count, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glProgramUniform4fv'
        'EjiiPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform4f(GLuint program,
    GLint location, GLfloat v0, GLfloat v1, GLfloat v2, GLfloat v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform4f(GLuint
    #      program, GLint location, GLfloat v0, GLfloat v1, GLfloat v2,
    #      GLfloat v3)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glProgramUniform4fE'
        'jiffff',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform4iv(GLuint program,
    GLint location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform4iv(GLuint
    #      program, GLint location, GLsizei count, const GLint *value)
    value = self._memoryOf(value, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glProgramUniform4iv'
        'EjiiPKi',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform4i(GLuint program,
    GLint location, GLint v0, GLint v1, GLint v2, GLint v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform4i(GLuint
    #      program, GLint location, GLint v0, GLint v1, GLint v2, GLint v3)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glProgramUniform4iE'
        'jiiiii',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform3uiv(GLuint program,
    GLint location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform3uiv(GLuint
    #      program, GLint location, GLsizei count, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glProgramUniform3ui'
        'vEjiiPKj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform3ui(GLuint program,
    GLint location, GLuint v0, GLuint v1, GLuint v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform3ui(GLuint
    #      program, GLint location, GLuint v0, GLuint v1, GLuint v2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glProgramUniform3ui'
        'Ejijjj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform3dv(GLuint program,
    GLint location, GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform3dv(GLuint
    #      program, GLint location, GLsizei count, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glProgramUniform3dv'
        'EjiiPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform3d(GLuint program,
    GLint location, GLdouble v0, GLdouble v1, GLdouble v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform3d(GLuint
    #      program, GLint location, GLdouble v0, GLdouble v1, GLdouble v2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glProgramUniform3dE'
        'jiddd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform3fv(GLuint program,
    GLint location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform3fv(GLuint
    #      program, GLint location, GLsizei count, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glProgramUniform3fv'
        'EjiiPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform3f(GLuint program,
    GLint location, GLfloat v0, GLfloat v1, GLfloat v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform3f(GLuint
    #      program, GLint location, GLfloat v0, GLfloat v1, GLfloat v2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glProgramUniform3fE'
        'jifff',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform3iv(GLuint program,
    GLint location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform3iv(GLuint
    #      program, GLint location, GLsizei count, const GLint *value)
    value = self._memoryOf(value, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glProgramUniform3iv'
        'EjiiPKi',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform3i(GLuint program,
    GLint location, GLint v0, GLint v1, GLint v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform3i(GLuint
    #      program, GLint location, GLint v0, GLint v1, GLint v2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glProgramUniform3iE'
        'jiiii',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform2uiv(GLuint program,
    GLint location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform2uiv(GLuint
    #      program, GLint location, GLsizei count, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glProgramUniform2ui'
        'vEjiiPKj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform2ui(GLuint program,
    GLint location, GLuint v0, GLuint v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform2ui(GLuint
    #      program, GLint location, GLuint v0, GLuint v1)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glProgramUniform2ui'
        'Ejijj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform2dv(GLuint program,
    GLint location, GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform2dv(GLuint
    #      program, GLint location, GLsizei count, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glProgramUniform2dv'
        'EjiiPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform2d(GLuint program,
    GLint location, GLdouble v0, GLdouble v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform2d(GLuint
    #      program, GLint location, GLdouble v0, GLdouble v1)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glProgramUniform2dE'
        'jidd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform2fv(GLuint program,
    GLint location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform2fv(GLuint
    #      program, GLint location, GLsizei count, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glProgramUniform2fv'
        'EjiiPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform2f(GLuint program,
    GLint location, GLfloat v0, GLfloat v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform2f(GLuint
    #      program, GLint location, GLfloat v0, GLfloat v1)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glProgramUniform2fE'
        'jiff',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform2iv(GLuint program,
    GLint location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform2iv(GLuint
    #      program, GLint location, GLsizei count, const GLint *value)
    value = self._memoryOf(value, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glProgramUniform2iv'
        'EjiiPKi',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform2i(GLuint program,
    GLint location, GLint v0, GLint v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform2i(GLuint
    #      program, GLint location, GLint v0, GLint v1)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glProgramUniform2iE'
        'jiii',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform1uiv(GLuint program,
    GLint location, GLsizei count, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform1uiv(GLuint
    #      program, GLint location, GLsizei count, const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glProgramUniform1ui'
        'vEjiiPKj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform1ui(GLuint program,
    GLint location, GLuint v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform1ui(GLuint
    #      program, GLint location, GLuint v0)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glProgramUniform1ui'
        'Ejij',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform1dv(GLuint program,
    GLint location, GLsizei count, const GLdouble *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform1dv(GLuint
    #      program, GLint location, GLsizei count, const GLdouble *value)
    value = self._memoryOf(value, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glProgramUniform1dv'
        'EjiiPKd',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform1d(GLuint program,
    GLint location, GLdouble v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform1d(GLuint
    #      program, GLint location, GLdouble v0)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glProgramUniform1dE'
        'jid',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform1fv(GLuint program,
    GLint location, GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform1fv(GLuint
    #      program, GLint location, GLsizei count, const GLfloat *value)
    value = self._memoryOf(value, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glProgramUniform1fv'
        'EjiiPKf',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform1f(GLuint program,
    GLint location, GLfloat v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform1f(GLuint
    #      program, GLint location, GLfloat v0)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glProgramUniform1fE'
        'jif',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform1iv(GLuint program,
    GLint location, GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform1iv(GLuint
    #      program, GLint location, GLsizei count, const GLint *value)
    value = self._memoryOf(value, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glProgramUniform1iv'
        'EjiiPKi',
        program, location, count, value[0],
    )

  @overload(int, int, int)
  def glProgramUniform1i(self, program: int, location: int, v0: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramUniform1i(GLuint program,
    GLint location, GLint v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramUniform1i(GLuint
    #      program, GLint location, GLint v0)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glProgramUniform1iE'
        'jii',
        program, location, v0,
    )

  @overload(int, int)
  def glGetProgramPipelineiv(self, pipeline: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetProgramPipelineiv(GLuint
    pipeline, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetProgramPipelineiv(GLuint
    #      pipeline, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glGetProgramPipelin'
        'eivEjjPi',
        pipeline, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glIsProgramPipeline(self, pipeline: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_4_Compatibility::glIsProgramPipeline(GLuint
    pipeline)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    pipeline : int
      Passed on as it is.
    """
    #  GLboolean
    #      QOpenGLFunctions_4_4_Compatibility::glIsProgramPipeline(GLuint
    #      pipeline)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glIsProgramPipeline'
        'Ej',
        pipeline,
    )

  @overload(int)
  def glGenProgramPipelines(self, n: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGenProgramPipelines(GLsizei n,
    GLuint *pipelines)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'pipelines', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGenProgramPipelines(GLsizei
    #      n, GLuint *pipelines)
    pipelines = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glGenProgramPipelin'
        'esEiPj',
        n, ctypes.addressof(pipelines),
    )
    return pipelines.value

  @overload(int, object)
  def glDeleteProgramPipelines(self, n: int, pipelines: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDeleteProgramPipelines(GLsizei n,
    const GLuint *pipelines)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    pipelines : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDeleteProgramPipelines(
    #      GLsizei n, const GLuint *pipelines)
    pipelines = self._memoryOf(pipelines, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility24glDeleteProgramPipe'
        'linesEiPKj',
        n, pipelines[0],
    )

  @overload(int)
  def glBindProgramPipeline(self, pipeline: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glBindProgramPipeline(GLuint
    pipeline)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    pipeline : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBindProgramPipeline(GLuint
    #      pipeline)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glBindProgramPipeli'
        'neEj',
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
    QOpenGLFunctions_4_4_Compatibility::glCreateShaderProgramv(GLenum type,
    GLsizei count, const GLchar *const *strings)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    count : int
      Passed on as it is.

    strings : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of texts,
      each a str or bytes, is passed on as the addresses of the texts, each
      ending in a zero byte. An int is taken as an address and passed on as
      it is, and None as no address.
    """
    #  GLuint
    #      QOpenGLFunctions_4_4_Compatibility::glCreateShaderProgramv(GLenum
    #      type, GLsizei count, const GLchar *const *strings)
    strings = self._memoryOf(strings, ctypes.c_char_p, False)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glCreateShaderProgr'
        'amvEjiPKPKc',
        type, count, strings[0],
    )

  @overload(int, int)
  def glActiveShaderProgram(self, pipeline: int, program: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glActiveShaderProgram(GLuint
    pipeline, GLuint program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    pipeline : int
      Passed on as it is.

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glActiveShaderProgram(GLuint
    #      pipeline, GLuint program)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glActiveShaderProgr'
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
    QOpenGLFunctions_4_4_Compatibility::glUseProgramStages(GLuint pipeline,
    GLbitfield stages, GLuint program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    pipeline : int
      Passed on as it is.

    stages : int
      Passed on as it is.

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glUseProgramStages(GLuint
    #      pipeline, GLbitfield stages, GLuint program)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glUseProgramStagesE'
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
    QOpenGLFunctions_4_4_Compatibility::glProgramParameteri(GLuint program,
    GLenum pname, GLint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    value : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramParameteri(GLuint
    #      program, GLenum pname, GLint value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glProgramParameteri'
        'Ejji',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glProgramBinary(GLuint program,
    GLenum binaryFormat, const void *binary, GLsizei length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    binaryFormat : int
      Passed on as it is.

    binary : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    length : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glProgramBinary(GLuint
    #      program, GLenum binaryFormat, const void *binary, GLsizei length)
    binary = self._memoryOf(binary, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glProgramBinaryEjjP'
        'Kvi',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetProgramBinary(GLuint program,
    GLsizei bufSize, GLsizei *length, GLenum *binaryFormat, void *binary)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    binary : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    Tuple[int, int]
      What Qt left in 'length' and 'binaryFormat', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetProgramBinary(GLuint
    #      program, GLsizei bufSize, GLsizei *length, GLenum *binaryFormat,
    #      void *binary)
    binary = self._memoryOf(binary, None, True)
    length = ctypes.c_int()
    binaryFormat = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glGetProgramBinaryE'
        'jiPiPjPv',
        program, bufSize, ctypes.addressof(length),
        ctypes.addressof(binaryFormat), binary[0],
    )
    return length.value, binaryFormat.value

  @overload(float)
  def glClearDepthf(self, dd: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glClearDepthf(GLfloat dd)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    dd : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glClearDepthf(GLfloat dd)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glClearDepthfEf', dd,
    )

  @overload(float, float)
  def glDepthRangef(self, n: float, f: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDepthRangef(GLfloat n, GLfloat f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    n : float
      Passed on as it is.

    f : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDepthRangef(GLfloat n,
    #      GLfloat f)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glDepthRangefEff',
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
    QOpenGLFunctions_4_4_Compatibility::glGetShaderPrecisionFormat(GLenum
    shadertype, GLenum precisiontype, GLint *range, GLint *precision)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetShaderPrecisionFormat(
    #      GLenum shadertype, GLenum precisiontype, GLint *range, GLint
    #      *precision)
    range = ctypes.c_int()
    precision = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility26glGetShaderPrecisio'
        'nFormatEjjPiS0_',
        shadertype, precisiontype, ctypes.addressof(range),
        ctypes.addressof(precision),
    )
    return range.value, precision.value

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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glShaderBinary(GLsizei count, const
    GLuint *shaders, GLenum binaryformat, const void *binary, GLsizei
    length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    count : int
      Passed on as it is.

    shaders : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    binaryformat : int
      Passed on as it is.

    binary : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    length : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glShaderBinary(GLsizei count,
    #      const GLuint *shaders, GLenum binaryformat, const void *binary,
    #      GLsizei length)
    shaders = self._memoryOf(shaders, ctypes.c_uint, False)
    binary = self._memoryOf(binary, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glShaderBinaryEiPKj'
        'jPKvi',
        count, shaders[0], binaryformat, binary[0], length,
    )

  def glReleaseShaderCompiler(self) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glReleaseShaderCompiler()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glReleaseShaderCompiler()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility23glReleaseShaderComp'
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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::
    glDrawTransformFeedbackStreamInstanced(GLenum mode, GLuint id, GLuint
    stream, GLsizei instancecount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::
    #      glDrawTransformFeedbackStreamInstanced(GLenum mode, GLuint id,
    #      GLuint stream, GLsizei instancecount)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility38glDrawTransformFeed'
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
    QOpenGLFunctions_4_4_Compatibility::glDrawTransformFeedbackInstanced(
    GLenum mode, GLuint id, GLsizei instancecount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    id : int
      Passed on as it is.

    instancecount : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::
    #      glDrawTransformFeedbackInstanced(GLenum mode, GLuint id, GLsizei
    #      instancecount)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility32glDrawTransformFeed'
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
    QOpenGLFunctions_4_4_Compatibility::glTexStorage3D(GLenum target, GLsizei
    levels, GLenum internalformat, GLsizei width, GLsizei height, GLsizei
    depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glTexStorage3D(GLenum target,
    #      GLsizei levels, GLenum internalformat, GLsizei width, GLsizei
    #      height, GLsizei depth)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glTexStorage3DEjiji'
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
    QOpenGLFunctions_4_4_Compatibility::glTexStorage2D(GLenum target, GLsizei
    levels, GLenum internalformat, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glTexStorage2D(GLenum target,
    #      GLsizei levels, GLenum internalformat, GLsizei width, GLsizei
    #      height)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glTexStorage2DEjiji'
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
    QOpenGLFunctions_4_4_Compatibility::glTexStorage1D(GLenum target, GLsizei
    levels, GLenum internalformat, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glTexStorage1D(GLenum target,
    #      GLsizei levels, GLenum internalformat, GLsizei width)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glTexStorage1DEjiji',
        target, levels, internalformat, width,
    )

  @overload(int)
  def glMemoryBarrier(self, barriers: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMemoryBarrier(GLbitfield
    barriers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    barriers : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMemoryBarrier(GLbitfield
    #      barriers)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glMemoryBarrierEj',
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
    QOpenGLFunctions_4_4_Compatibility::glBindImageTexture(GLuint unit,
    GLuint texture, GLint level, GLboolean layered, GLint layer, GLenum
    access, GLenum format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glBindImageTexture(GLuint
    #      unit, GLuint texture, GLint level, GLboolean layered, GLint layer,
    #      GLenum access, GLenum format)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glBindImageTextureE'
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
    QOpenGLFunctions_4_4_Compatibility::glGetActiveAtomicCounterBufferiv(
    GLuint program, GLuint bufferIndex, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::
    #      glGetActiveAtomicCounterBufferiv(GLuint program, GLuint
    #      bufferIndex, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility32glGetActiveAtomicCo'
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
    QOpenGLFunctions_4_4_Compatibility::glGetInternalformativ(GLenum target,
    GLenum internalformat, GLenum pname, GLsizei bufSize, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetInternalformativ(GLenum
    #      target, GLenum internalformat, GLenum pname, GLsizei bufSize,
    #      GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glGetInternalformat'
        'ivEjjjiPi',
        target, internalformat, pname, bufSize, ctypes.addressof(params),
    )
    return params.value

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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::
    glDrawElementsInstancedBaseVertexBaseInstance(GLenum mode, GLsizei count,
    GLenum type, const void *indices, GLsizei instancecount, GLint
    basevertex, GLuint baseinstance)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    instancecount : int
      Passed on as it is.

    basevertex : int
      Passed on as it is.

    baseinstance : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::
    #      glDrawElementsInstancedBaseVertexBaseInstance(GLenum mode, GLsizei
    #      count, GLenum type, const void *indices, GLsizei instancecount,
    #      GLint basevertex, GLuint baseinstance)
    indices = self._memoryOf(indices, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility45glDrawElementsInsta'
        'ncedBaseVertexBaseInstanceEjijPKviij',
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
    QOpenGLFunctions_4_4_Compatibility::glDrawElementsInstancedBaseInstance(
    GLenum mode, GLsizei count, GLenum type, const void *indices, GLsizei
    instancecount, GLuint baseinstance)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    instancecount : int
      Passed on as it is.

    baseinstance : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::
    #      glDrawElementsInstancedBaseInstance(GLenum mode, GLsizei count,
    #      GLenum type, const void *indices, GLsizei instancecount, GLuint
    #      baseinstance)
    indices = self._memoryOf(indices, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility35glDrawElementsInsta'
        'ncedBaseInstanceEjijPKvij',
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
    QOpenGLFunctions_4_4_Compatibility::glDrawArraysInstancedBaseInstance(
    GLenum mode, GLint first, GLsizei count, GLsizei instancecount, GLuint
    baseinstance)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::
    #      glDrawArraysInstancedBaseInstance(GLenum mode, GLint first,
    #      GLsizei count, GLsizei instancecount, GLuint baseinstance)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility33glDrawArraysInstanc'
        'edBaseInstanceEjiiij',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetObjectPtrLabel(const void *ptr,
    GLsizei bufSize, GLsizei *length, GLchar *label)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    int
      What Qt left in 'length', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetObjectPtrLabel(const
    #      void *ptr, GLsizei bufSize, GLsizei *length, GLchar *label)
    ptr = self._memoryOf(ptr, None, False)
    label = self._memoryOf(label, ctypes.c_char, True)
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glGetObjectPtrLabel'
        'EPKviPiPc',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glObjectPtrLabel(const void *ptr,
    GLsizei length, const GLchar *label)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A str is passed on as its
      bytes in UTF-8, with a zero byte after them. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glObjectPtrLabel(const void
    #      *ptr, GLsizei length, const GLchar *label)
    ptr = self._memoryOf(ptr, None, False)
    label = self._memoryOf(label, ctypes.c_char, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glObjectPtrLabelEPK'
        'viPKc',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetObjectLabel(GLenum identifier,
    GLuint name, GLsizei bufSize, GLsizei *length, GLchar *label)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    int
      What Qt left in 'length', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetObjectLabel(GLenum
    #      identifier, GLuint name, GLsizei bufSize, GLsizei *length, GLchar
    #      *label)
    label = self._memoryOf(label, ctypes.c_char, True)
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glGetObjectLabelEjj'
        'iPiPc',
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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glObjectLabel(GLenum
    identifier, GLuint name, GLsizei length, const GLchar *label)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A str is passed on as its
      bytes in UTF-8, with a zero byte after them. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glObjectLabel(GLenum
    #      identifier, GLuint name, GLsizei length, const GLchar *label)
    label = self._memoryOf(label, ctypes.c_char, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glObjectLabelEjjiPK'
        'c',
        identifier, name, length, label[0],
    )

  def glPopDebugGroup(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glPopDebugGroup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPopDebugGroup()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glPopDebugGroupEv',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glPushDebugGroup(GLenum source,
    GLuint id, GLsizei length, const GLchar *message)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A str is passed on as its
      bytes in UTF-8, with a zero byte after them. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPushDebugGroup(GLenum
    #      source, GLuint id, GLsizei length, const GLchar *message)
    message = self._memoryOf(message, ctypes.c_char, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glPushDebugGroupEjj'
        'iPKc',
        source, id, length, message[0],
    )

  @overload(int, int, object)
  def glGetDebugMessageLog(
      self,
      count: int,
      bufSize: int,
      messageLog: object,
  ) -> Tuple[int, int, int, int, int, int]:
    """
    Calls Qt's 'GLuint
    QOpenGLFunctions_4_4_Compatibility::glGetDebugMessageLog(GLuint count,
    GLsizei bufSize, GLenum *sources, GLenum *types, GLuint *ids, GLenum
    *severities, GLsizei *lengths, GLchar *messageLog)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    count : int
      Passed on as it is.

    bufSize : int
      Passed on as it is.

    messageLog : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    Tuple[int, int, int, int, int, int]
      What Qt gave back. Then what Qt left in 'sources', 'types', 'ids',
      'severities' and 'lengths'.
    """
    #  GLuint QOpenGLFunctions_4_4_Compatibility::glGetDebugMessageLog(GLuint
    #      count, GLsizei bufSize, GLenum *sources, GLenum *types, GLuint
    #      *ids, GLenum *severities, GLsizei *lengths, GLchar *messageLog)
    messageLog = self._memoryOf(messageLog, ctypes.c_char, True)
    sources = ctypes.c_uint()
    types = ctypes.c_uint()
    ids = ctypes.c_uint()
    severities = ctypes.c_uint()
    lengths = ctypes.c_int()
    given = self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glGetDebugMessageLo'
        'gEjiPjS0_S0_S0_PiPc',
        count, bufSize, ctypes.addressof(sources), ctypes.addressof(types),
        ctypes.addressof(ids), ctypes.addressof(severities),
        ctypes.addressof(lengths), messageLog[0],
    )
    return (
        given, sources.value, types.value, ids.value, severities.value,
        lengths.value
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
    QOpenGLFunctions_4_4_Compatibility::glDebugMessageCallback(GLDEBUGPROC
    callback, const void *userParam)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glDebugMessageCallback(
    #      GLDEBUGPROC callback, const void *userParam)
    userParam = self._memoryOf(userParam, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glDebugMessageCallb'
        'ackEPFvjjjjiPKcPKvES3_',
        callback, userParam[0],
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDebugMessageInsert(GLenum source,
    GLenum type, GLuint id, GLenum severity, GLsizei length, const GLchar
    *buf)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A str is passed on as its
      bytes in UTF-8, with a zero byte after them. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDebugMessageInsert(GLenum
    #      source, GLenum type, GLuint id, GLenum severity, GLsizei length,
    #      const GLchar *buf)
    buf = self._memoryOf(buf, ctypes.c_char, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glDebugMessageInser'
        'tEjjjjiPKc',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDebugMessageControl(GLenum source,
    GLenum type, GLenum severity, GLsizei count, const GLuint *ids, GLboolean
    enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    enabled : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDebugMessageControl(GLenum
    #      source, GLenum type, GLenum severity, GLsizei count, const GLuint
    #      *ids, GLboolean enabled)
    ids = self._memoryOf(ids, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glDebugMessageContr'
        'olEjjjiPKjh',
        source, type, severity, count, ids[0], enabled,
    )

  @overload(int, int)
  def glVertexBindingDivisor(self, bindingindex: int, divisor: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexBindingDivisor(GLuint
    bindingindex, GLuint divisor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    bindingindex : int
      Passed on as it is.

    divisor : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexBindingDivisor(GLuint
    #      bindingindex, GLuint divisor)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glVertexBindingDivi'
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
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribBinding(GLuint
    attribindex, GLuint bindingindex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    attribindex : int
      Passed on as it is.

    bindingindex : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribBinding(GLuint
    #      attribindex, GLuint bindingindex)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glVertexAttribBindi'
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
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribLFormat(GLuint
    attribindex, GLint size, GLenum type, GLuint relativeoffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribLFormat(GLuint
    #      attribindex, GLint size, GLenum type, GLuint relativeoffset)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glVertexAttribLForm'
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
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribIFormat(GLuint
    attribindex, GLint size, GLenum type, GLuint relativeoffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribIFormat(GLuint
    #      attribindex, GLint size, GLenum type, GLuint relativeoffset)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glVertexAttribIForm'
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
    QOpenGLFunctions_4_4_Compatibility::glVertexAttribFormat(GLuint
    attribindex, GLint size, GLenum type, GLboolean normalized, GLuint
    relativeoffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexAttribFormat(GLuint
    #      attribindex, GLint size, GLenum type, GLboolean normalized, GLuint
    #      relativeoffset)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glVertexAttribForma'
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
    QOpenGLFunctions_4_4_Compatibility::glBindVertexBuffer(GLuint
    bindingindex, GLuint buffer, GLintptr offset, GLsizei stride)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glBindVertexBuffer(GLuint
    #      bindingindex, GLuint buffer, GLintptr offset, GLsizei stride)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glBindVertexBufferE'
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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTextureView(GLuint
    texture, GLenum target, GLuint origtexture, GLenum internalformat, GLuint
    minlevel, GLuint numlevels, GLuint minlayer, GLuint numlayers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glTextureView(GLuint texture,
    #      GLenum target, GLuint origtexture, GLenum internalformat, GLuint
    #      minlevel, GLuint numlevels, GLuint minlayer, GLuint numlayers)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glTextureViewEjjjjj'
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
    QOpenGLFunctions_4_4_Compatibility::glTexStorage3DMultisample(GLenum
    target, GLsizei samples, GLenum internalformat, GLsizei width, GLsizei
    height, GLsizei depth, GLboolean fixedsamplelocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glTexStorage3DMultisample(
    #      GLenum target, GLsizei samples, GLenum internalformat, GLsizei
    #      width, GLsizei height, GLsizei depth, GLboolean
    #      fixedsamplelocations)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glTexStorage3DMulti'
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
    QOpenGLFunctions_4_4_Compatibility::glTexStorage2DMultisample(GLenum
    target, GLsizei samples, GLenum internalformat, GLsizei width, GLsizei
    height, GLboolean fixedsamplelocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glTexStorage2DMultisample(
    #      GLenum target, GLsizei samples, GLenum internalformat, GLsizei
    #      width, GLsizei height, GLboolean fixedsamplelocations)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glTexStorage2DMulti'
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
    QOpenGLFunctions_4_4_Compatibility::glTexBufferRange(GLenum target,
    GLenum internalformat, GLuint buffer, GLintptr offset, GLsizeiptr size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glTexBufferRange(GLenum
    #      target, GLenum internalformat, GLuint buffer, GLintptr offset,
    #      GLsizeiptr size)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glTexBufferRangeEjj'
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
    QOpenGLFunctions_4_4_Compatibility::glShaderStorageBlockBinding(GLuint
    program, GLuint storageBlockIndex, GLuint storageBlockBinding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    storageBlockIndex : int
      Passed on as it is.

    storageBlockBinding : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glShaderStorageBlockBinding(
    #      GLuint program, GLuint storageBlockIndex, GLuint
    #      storageBlockBinding)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility27glShaderStorageBloc'
        'kBindingEjjj',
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
    QOpenGLFunctions_4_4_Compatibility::glGetProgramResourceLocationIndex(
    GLuint program, GLenum programInterface, const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    programInterface : int
      Passed on as it is.

    name : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A str is passed on as its
      bytes in UTF-8, with a zero byte after them. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  GLint QOpenGLFunctions_4_4_Compatibility::
    #      glGetProgramResourceLocationIndex(GLuint program, GLenum
    #      programInterface, const GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility33glGetProgramResourc'
        'eLocationIndexEjjPKc',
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
    QOpenGLFunctions_4_4_Compatibility::glGetProgramResourceLocation(GLuint
    program, GLenum programInterface, const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    programInterface : int
      Passed on as it is.

    name : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A str is passed on as its
      bytes in UTF-8, with a zero byte after them. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  GLint
    #      QOpenGLFunctions_4_4_Compatibility::glGetProgramResourceLocation(
    #      GLuint program, GLenum programInterface, const GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility28glGetProgramResourc'
        'eLocationEjjPKc',
        program, programInterface, name[0],
    )

  @overload(int, int, int, int, object, int)
  def glGetProgramResourceiv(
      self,
      program: int,
      programInterface: int,
      index: int,
      propCount: int,
      props: object,
      bufSize: int,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetProgramResourceiv(GLuint
    program, GLenum programInterface, GLuint index, GLsizei propCount, const
    GLenum *props, GLsizei bufSize, GLsizei *length, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    bufSize : int
      Passed on as it is.

    Returns
    -------

    Tuple[int, int]
      What Qt left in 'length' and 'params', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetProgramResourceiv(GLuint
    #      program, GLenum programInterface, GLuint index, GLsizei propCount,
    #      const GLenum *props, GLsizei bufSize, GLsizei *length, GLint
    #      *params)
    props = self._memoryOf(props, ctypes.c_uint, False)
    length = ctypes.c_int()
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glGetProgramResourc'
        'eivEjjjiPKjiPiS2_',
        program, programInterface, index, propCount, props[0], bufSize,
        ctypes.addressof(length), ctypes.addressof(params),
    )
    return length.value, params.value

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
    QOpenGLFunctions_4_4_Compatibility::glGetProgramResourceName(GLuint
    program, GLenum programInterface, GLuint index, GLsizei bufSize, GLsizei
    *length, GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    int
      What Qt left in 'length', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetProgramResourceName(
    #      GLuint program, GLenum programInterface, GLuint index, GLsizei
    #      bufSize, GLsizei *length, GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, True)
    length = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility24glGetProgramResourc'
        'eNameEjjjiPiPc',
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
    QOpenGLFunctions_4_4_Compatibility::glGetProgramResourceIndex(GLuint
    program, GLenum programInterface, const GLchar *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    program : int
      Passed on as it is.

    programInterface : int
      Passed on as it is.

    name : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A str is passed on as its
      bytes in UTF-8, with a zero byte after them. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  GLuint QOpenGLFunctions_4_4_Compatibility::glGetProgramResourceIndex(
    #      GLuint program, GLenum programInterface, const GLchar *name)
    name = self._memoryOf(name, ctypes.c_char, False)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glGetProgramResourc'
        'eIndexEjjPKc',
        program, programInterface, name[0],
    )

  @overload(int, int, int)
  def glGetProgramInterfaceiv(
      self,
      program: int,
      programInterface: int,
      pname: int,
  ) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetProgramInterfaceiv(GLuint
    program, GLenum programInterface, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #      QOpenGLFunctions_4_4_Compatibility::glGetProgramInterfaceiv(GLuint
    #      program, GLenum programInterface, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility23glGetProgramInterfa'
        'ceivEjjjPi',
        program, programInterface, pname, ctypes.addressof(params),
    )
    return params.value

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
    QOpenGLFunctions_4_4_Compatibility::glMultiDrawElementsIndirect(GLenum
    mode, GLenum type, const void *indirect, GLsizei drawcount, GLsizei
    stride)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    type : int
      Passed on as it is.

    indirect : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    drawcount : int
      Passed on as it is.

    stride : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiDrawElementsIndirect(
    #      GLenum mode, GLenum type, const void *indirect, GLsizei drawcount,
    #      GLsizei stride)
    indirect = self._memoryOf(indirect, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility27glMultiDrawElements'
        'IndirectEjjPKvii',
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
    QOpenGLFunctions_4_4_Compatibility::glMultiDrawArraysIndirect(GLenum
    mode, const void *indirect, GLsizei drawcount, GLsizei stride)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    indirect : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    drawcount : int
      Passed on as it is.

    stride : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiDrawArraysIndirect(
    #      GLenum mode, const void *indirect, GLsizei drawcount, GLsizei
    #      stride)
    indirect = self._memoryOf(indirect, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glMultiDrawArraysIn'
        'directEjPKvii',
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
    QOpenGLFunctions_4_4_Compatibility::glInvalidateSubFramebuffer(GLenum
    target, GLsizei numAttachments, const GLenum *attachments, GLint x, GLint
    y, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    numAttachments : int
      Passed on as it is.

    attachments : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glInvalidateSubFramebuffer(
    #      GLenum target, GLsizei numAttachments, const GLenum *attachments,
    #      GLint x, GLint y, GLsizei width, GLsizei height)
    attachments = self._memoryOf(attachments, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility26glInvalidateSubFram'
        'ebufferEjiPKjiiii',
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
    QOpenGLFunctions_4_4_Compatibility::glInvalidateFramebuffer(GLenum
    target, GLsizei numAttachments, const GLenum *attachments)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    numAttachments : int
      Passed on as it is.

    attachments : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void
    #      QOpenGLFunctions_4_4_Compatibility::glInvalidateFramebuffer(GLenum
    #      target, GLsizei numAttachments, const GLenum *attachments)
    attachments = self._memoryOf(attachments, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility23glInvalidateFramebu'
        'fferEjiPKj',
        target, numAttachments, attachments[0],
    )

  @overload(int)
  def glInvalidateBufferData(self, buffer: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glInvalidateBufferData(GLuint
    buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    buffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glInvalidateBufferData(GLuint
    #      buffer)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glInvalidateBufferD'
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
    QOpenGLFunctions_4_4_Compatibility::glInvalidateBufferSubData(GLuint
    buffer, GLintptr offset, GLsizeiptr length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    buffer : int
      Passed on as it is.

    offset : int
      Passed on as it is.

    length : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glInvalidateBufferSubData(
    #      GLuint buffer, GLintptr offset, GLsizeiptr length)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glInvalidateBufferS'
        'ubDataEjll',
        buffer, offset, length,
    )

  @overload(int, int)
  def glInvalidateTexImage(self, texture: int, level: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glInvalidateTexImage(GLuint texture,
    GLint level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    level : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glInvalidateTexImage(GLuint
    #      texture, GLint level)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glInvalidateTexImag'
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
    QOpenGLFunctions_4_4_Compatibility::glInvalidateTexSubImage(GLuint
    texture, GLint level, GLint xoffset, GLint yoffset, GLint zoffset,
    GLsizei width, GLsizei height, GLsizei depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #      QOpenGLFunctions_4_4_Compatibility::glInvalidateTexSubImage(GLuint
    #      texture, GLint level, GLint xoffset, GLint yoffset, GLint zoffset,
    #      GLsizei width, GLsizei height, GLsizei depth)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility23glInvalidateTexSubI'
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
    QOpenGLFunctions_4_4_Compatibility::glGetInternalformati64v(GLenum
    target, GLenum internalformat, GLenum pname, GLsizei bufSize, GLint64
    *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #      QOpenGLFunctions_4_4_Compatibility::glGetInternalformati64v(GLenum
    #      target, GLenum internalformat, GLenum pname, GLsizei bufSize,
    #      GLint64 *params)
    params = ctypes.c_longlong()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility23glGetInternalformat'
        'i64vEjjjiPl',
        target, internalformat, pname, bufSize, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetFramebufferParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetFramebufferParameteriv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetFramebufferParameteriv(
    #      GLenum target, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility27glGetFramebufferPar'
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
    QOpenGLFunctions_4_4_Compatibility::glFramebufferParameteri(GLenum
    target, GLenum pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #      QOpenGLFunctions_4_4_Compatibility::glFramebufferParameteri(GLenum
    #      target, GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility23glFramebufferParame'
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
    QOpenGLFunctions_4_4_Compatibility::glCopyImageSubData(GLuint srcName,
    GLenum srcTarget, GLint srcLevel, GLint srcX, GLint srcY, GLint srcZ,
    GLuint dstName, GLenum dstTarget, GLint dstLevel, GLint dstX, GLint dstY,
    GLint dstZ, GLsizei srcWidth, GLsizei srcHeight, GLsizei srcDepth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glCopyImageSubData(GLuint
    #      srcName, GLenum srcTarget, GLint srcLevel, GLint srcX, GLint srcY,
    #      GLint srcZ, GLuint dstName, GLenum dstTarget, GLint dstLevel,
    #      GLint dstX, GLint dstY, GLint dstZ, GLsizei srcWidth, GLsizei
    #      srcHeight, GLsizei srcDepth)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glCopyImageSubDataE'
        'jjiiiijjiiiiiii',
        srcName, srcTarget, srcLevel, srcX, srcY, srcZ, dstName, dstTarget,
        dstLevel, dstX, dstY, dstZ, srcWidth, srcHeight, srcDepth,
    )

  @overload(int)
  def glDispatchComputeIndirect(self, indirect: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDispatchComputeIndirect(GLintptr
    indirect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    indirect : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDispatchComputeIndirect(
    #      GLintptr indirect)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glDispatchComputeIn'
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
    QOpenGLFunctions_4_4_Compatibility::glDispatchCompute(GLuint
    num_groups_x, GLuint num_groups_y, GLuint num_groups_z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    num_groups_x : int
      Passed on as it is.

    num_groups_y : int
      Passed on as it is.

    num_groups_z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDispatchCompute(GLuint
    #      num_groups_x, GLuint num_groups_y, GLuint num_groups_z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glDispatchComputeEj'
        'jj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glClearBufferSubData(GLenum target,
    GLenum internalformat, GLintptr offset, GLsizeiptr size, GLenum format,
    GLenum type, const void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glClearBufferSubData(GLenum
    #      target, GLenum internalformat, GLintptr offset, GLsizeiptr size,
    #      GLenum format, GLenum type, const void *data)
    data = self._memoryOf(data, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glClearBufferSubDat'
        'aEjjlljjPKv',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glClearBufferData(GLenum target,
    GLenum internalformat, GLenum format, GLenum type, const void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glClearBufferData(GLenum
    #      target, GLenum internalformat, GLenum format, GLenum type, const
    #      void *data)
    data = self._memoryOf(data, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glClearBufferDataEj'
        'jjjPKv',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glBindVertexBuffers(GLuint first,
    GLsizei count, const GLuint *buffers, const GLintptr *offsets, const
    GLsizei *strides)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.

    buffers : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    offsets : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    strides : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBindVertexBuffers(GLuint
    #      first, GLsizei count, const GLuint *buffers, const GLintptr
    #      *offsets, const GLsizei *strides)
    buffers = self._memoryOf(buffers, ctypes.c_uint, False)
    offsets = self._memoryOf(offsets, None, False)
    strides = self._memoryOf(strides, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glBindVertexBuffers'
        'EjiPKjPKlPKi',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glBindImageTextures(GLuint first,
    GLsizei count, const GLuint *textures)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.

    textures : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBindImageTextures(GLuint
    #      first, GLsizei count, const GLuint *textures)
    textures = self._memoryOf(textures, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glBindImageTextures'
        'EjiPKj',
        first, count, textures[0],
    )

  @overload(int, int, object)
  def glBindSamplers(self, first: int, count: int, samplers: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glBindSamplers(GLuint first, GLsizei
    count, const GLuint *samplers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.

    samplers : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBindSamplers(GLuint first,
    #      GLsizei count, const GLuint *samplers)
    samplers = self._memoryOf(samplers, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glBindSamplersEjiPK'
        'j',
        first, count, samplers[0],
    )

  @overload(int, int, object)
  def glBindTextures(self, first: int, count: int, textures: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glBindTextures(GLuint first, GLsizei
    count, const GLuint *textures)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.

    textures : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBindTextures(GLuint first,
    #      GLsizei count, const GLuint *textures)
    textures = self._memoryOf(textures, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glBindTexturesEjiPK'
        'j',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glBindBuffersRange(GLenum target,
    GLuint first, GLsizei count, const GLuint *buffers, const GLintptr
    *offsets, const GLsizeiptr *sizes)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    offsets : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    sizes : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBindBuffersRange(GLenum
    #      target, GLuint first, GLsizei count, const GLuint *buffers, const
    #      GLintptr *offsets, const GLsizeiptr *sizes)
    buffers = self._memoryOf(buffers, ctypes.c_uint, False)
    offsets = self._memoryOf(offsets, None, False)
    sizes = self._memoryOf(sizes, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glBindBuffersRangeE'
        'jjiPKjPKlS3_',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glBindBuffersBase(GLenum target,
    GLuint first, GLsizei count, const GLuint *buffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBindBuffersBase(GLenum
    #      target, GLuint first, GLsizei count, const GLuint *buffers)
    buffers = self._memoryOf(buffers, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glBindBuffersBaseEj'
        'jiPKj',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glClearTexSubImage(GLuint texture,
    GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei width,
    GLsizei height, GLsizei depth, GLenum format, GLenum type, const void
    *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glClearTexSubImage(GLuint
    #      texture, GLint level, GLint xoffset, GLint yoffset, GLint zoffset,
    #      GLsizei width, GLsizei height, GLsizei depth, GLenum format,
    #      GLenum type, const void *data)
    data = self._memoryOf(data, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glClearTexSubImageE'
        'jiiiiiiijjPKv',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glClearTexImage(GLuint texture, GLint
    level, GLenum format, GLenum type, const void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glClearTexImage(GLuint
    #      texture, GLint level, GLenum format, GLenum type, const void
    #      *data)
    data = self._memoryOf(data, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glClearTexImageEjij'
        'jPKv',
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
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glBufferStorage(GLenum target,
    GLsizeiptr size, const void *data, GLbitfield flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    size : int
      Passed on as it is.

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    flags : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBufferStorage(GLenum
    #      target, GLsizeiptr size, const void *data, GLbitfield flags)
    data = self._memoryOf(data, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glBufferStorageEjlP'
        'Kvj',
        target, size, data[0], flags,
    )

  @overload(float, float, float)
  def glTranslatef(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTranslatef(GLfloat
    x, GLfloat y, GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTranslatef(GLfloat x,
    #      GLfloat y, GLfloat z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glTranslatefEfff',
        x, y, z,
    )

  @overload(float, float, float)
  def glTranslated(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glTranslated(GLdouble x, GLdouble y,
    GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTranslated(GLdouble x,
    #      GLdouble y, GLdouble z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glTranslatedEddd',
        x, y, z,
    )

  @overload(float, float, float)
  def glScalef(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glScalef(GLfloat x,
    GLfloat y, GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glScalef

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glScalef(GLfloat x, GLfloat
    #      y, GLfloat z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility8glScalefEfff',
        x, y, z,
    )

  @overload(float, float, float)
  def glScaled(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glScaled(GLdouble x,
    GLdouble y, GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glScaled

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glScaled(GLdouble x, GLdouble
    #      y, GLdouble z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility8glScaledEddd',
        x, y, z,
    )

  @overload(float, float, float, float)
  def glRotatef(self, angle: float, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glRotatef(GLfloat
    angle, GLfloat x, GLfloat y, GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glRotatef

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
    #  void QOpenGLFunctions_4_4_Compatibility::glRotatef(GLfloat angle,
    #      GLfloat x, GLfloat y, GLfloat z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glRotatefEffff',
        angle, x, y, z,
    )

  @overload(float, float, float, float)
  def glRotated(self, angle: float, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glRotated(GLdouble
    angle, GLdouble x, GLdouble y, GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glRotated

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
    #  void QOpenGLFunctions_4_4_Compatibility::glRotated(GLdouble angle,
    #      GLdouble x, GLdouble y, GLdouble z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glRotatedEdddd',
        angle, x, y, z,
    )

  def glPushMatrix(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glPushMatrix()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPushMatrix()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glPushMatrixEv',
    )

  def glPopMatrix(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glPopMatrix()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPopMatrix()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glPopMatrixEv',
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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glOrtho(GLdouble
    left, GLdouble right, GLdouble bottom, GLdouble top, GLdouble zNear,
    GLdouble zFar)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glOrtho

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
    #  void QOpenGLFunctions_4_4_Compatibility::glOrtho(GLdouble left,
    #      GLdouble right, GLdouble bottom, GLdouble top, GLdouble zNear,
    #      GLdouble zFar)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility7glOrthoEdddddd',
        left, right, bottom, top, zNear, zFar,
    )

  @overload(object)
  def glMultMatrixd(self, m: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glMultMatrixd(const
    GLdouble *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    m : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultMatrixd(const GLdouble
    #      *m)
    m = self._memoryOf(m, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glMultMatrixdEPKd',
        m[0],
    )

  @overload(object)
  def glMultMatrixf(self, m: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glMultMatrixf(const
    GLfloat *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    m : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultMatrixf(const GLfloat
    #      *m)
    m = self._memoryOf(m, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glMultMatrixfEPKf',
        m[0],
    )

  @overload(int)
  def glMatrixMode(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glMatrixMode(GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMatrixMode(GLenum mode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glMatrixModeEj',
        mode,
    )

  @overload(object)
  def glLoadMatrixd(self, m: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glLoadMatrixd(const
    GLdouble *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    m : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glLoadMatrixd(const GLdouble
    #      *m)
    m = self._memoryOf(m, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glLoadMatrixdEPKd',
        m[0],
    )

  @overload(object)
  def glLoadMatrixf(self, m: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glLoadMatrixf(const
    GLfloat *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    m : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glLoadMatrixf(const GLfloat
    #      *m)
    m = self._memoryOf(m, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glLoadMatrixfEPKf',
        m[0],
    )

  def glLoadIdentity(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glLoadIdentity()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glLoadIdentity()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glLoadIdentityEv',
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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glFrustum(GLdouble
    left, GLdouble right, GLdouble bottom, GLdouble top, GLdouble zNear,
    GLdouble zFar)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glFrustum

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
    #  void QOpenGLFunctions_4_4_Compatibility::glFrustum(GLdouble left,
    #      GLdouble right, GLdouble bottom, GLdouble top, GLdouble zNear,
    #      GLdouble zFar)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glFrustumEdddddd',
        left, right, bottom, top, zNear, zFar,
    )

  @overload(int)
  def glIsList(self, list: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_4_4_Compatibility::glIsList(GLuint
    list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glIsList

    Parameters
    ----------

    list : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_4_4_Compatibility::glIsList(GLuint list)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility8glIsListEj', list,
    )

  @overload(int, int)
  def glGetTexGeniv(self, coord: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glGetTexGeniv(GLenum
    coord, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetTexGeniv(GLenum coord,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glGetTexGenivEjjPi',
        coord, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexGenfv(self, coord: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glGetTexGenfv(GLenum
    coord, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetTexGenfv(GLenum coord,
    #      GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glGetTexGenfvEjjPf',
        coord, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexGendv(self, coord: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glGetTexGendv(GLenum
    coord, GLenum pname, GLdouble *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetTexGendv(GLenum coord,
    #      GLenum pname, GLdouble *params)
    params = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glGetTexGendvEjjPd',
        coord, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexEnviv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glGetTexEnviv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetTexEnviv(GLenum target,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glGetTexEnvivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexEnvfv(self, target: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glGetTexEnvfv(GLenum
    target, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetTexEnvfv(GLenum target,
    #      GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glGetTexEnvfvEjjPf',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  def glGetPolygonStipple(self) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetPolygonStipple(GLubyte *mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Returns
    -------

    int
      What Qt left in 'mask', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetPolygonStipple(GLubyte
    #      *mask)
    mask = ctypes.c_ubyte()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glGetPolygonStipple'
        'EPh',
        ctypes.addressof(mask),
    )
    return mask.value

  @overload(int)
  def glGetPixelMapusv(self, map: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetPixelMapusv(GLenum map, GLushort
    *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    map : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'values', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetPixelMapusv(GLenum map,
    #      GLushort *values)
    values = ctypes.c_ushort()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glGetPixelMapusvEjP'
        't',
        map, ctypes.addressof(values),
    )
    return values.value

  @overload(int)
  def glGetPixelMapuiv(self, map: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetPixelMapuiv(GLenum map, GLuint
    *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    map : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'values', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetPixelMapuiv(GLenum map,
    #      GLuint *values)
    values = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glGetPixelMapuivEjP'
        'j',
        map, ctypes.addressof(values),
    )
    return values.value

  @overload(int)
  def glGetPixelMapfv(self, map: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetPixelMapfv(GLenum map, GLfloat
    *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    map : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'values', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetPixelMapfv(GLenum map,
    #      GLfloat *values)
    values = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glGetPixelMapfvEjPf',
        map, ctypes.addressof(values),
    )
    return values.value

  @overload(int, int)
  def glGetMaterialiv(self, face: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetMaterialiv(GLenum face, GLenum
    pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetMaterialiv(GLenum face,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glGetMaterialivEjjP'
        'i',
        face, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetMaterialfv(self, face: int, pname: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetMaterialfv(GLenum face, GLenum
    pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetMaterialfv(GLenum face,
    #      GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glGetMaterialfvEjjP'
        'f',
        face, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetMapiv(self, target: int, query: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glGetMapiv(GLenum
    target, GLenum query, GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glGetMapiv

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetMapiv(GLenum target,
    #      GLenum query, GLint *v)
    v = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glGetMapivEjjPi',
        target, query, ctypes.addressof(v),
    )
    return v.value

  @overload(int, int)
  def glGetMapfv(self, target: int, query: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glGetMapfv(GLenum
    target, GLenum query, GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glGetMapfv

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetMapfv(GLenum target,
    #      GLenum query, GLfloat *v)
    v = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glGetMapfvEjjPf',
        target, query, ctypes.addressof(v),
    )
    return v.value

  @overload(int, int)
  def glGetMapdv(self, target: int, query: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glGetMapdv(GLenum
    target, GLenum query, GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glGetMapdv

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetMapdv(GLenum target,
    #      GLenum query, GLdouble *v)
    v = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glGetMapdvEjjPd',
        target, query, ctypes.addressof(v),
    )
    return v.value

  @overload(int, int)
  def glGetLightiv(self, light: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glGetLightiv(GLenum
    light, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetLightiv(GLenum light,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glGetLightivEjjPi',
        light, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetLightfv(self, light: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glGetLightfv(GLenum
    light, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetLightfv(GLenum light,
    #      GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glGetLightfvEjjPf',
        light, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glGetClipPlane(self, plane: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetClipPlane(GLenum plane, GLdouble
    *equation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    plane : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'equation', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetClipPlane(GLenum plane,
    #      GLdouble *equation)
    equation = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glGetClipPlaneEjPd',
        plane, ctypes.addressof(equation),
    )
    return equation.value

  @overload(int, int, int, int, object)
  def glDrawPixels(
      self,
      width: int,
      height: int,
      format: int,
      type: int,
      pixels: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glDrawPixels(GLsizei
    width, GLsizei height, GLenum format, GLenum type, const void *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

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
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDrawPixels(GLsizei width,
    #      GLsizei height, GLenum format, GLenum type, const void *pixels)
    pixels = self._memoryOf(pixels, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glDrawPixelsEiijjPK'
        'v',
        width, height, format, type, pixels[0],
    )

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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glCopyPixels(GLint
    x, GLint y, GLsizei width, GLsizei height, GLenum type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glCopyPixels(GLint x, GLint
    #      y, GLsizei width, GLsizei height, GLenum type)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glCopyPixelsEiiiij',
        x, y, width, height, type,
    )

  @overload(int, int, object)
  def glPixelMapusv(self, map: int, mapsize: int, values: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glPixelMapusv(GLenum
    map, GLsizei mapsize, const GLushort *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    map : int
      Passed on as it is.

    mapsize : int
      Passed on as it is.

    values : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPixelMapusv(GLenum map,
    #      GLsizei mapsize, const GLushort *values)
    values = self._memoryOf(values, ctypes.c_ushort, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glPixelMapusvEjiPKt',
        map, mapsize, values[0],
    )

  @overload(int, int, object)
  def glPixelMapuiv(self, map: int, mapsize: int, values: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glPixelMapuiv(GLenum
    map, GLsizei mapsize, const GLuint *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    map : int
      Passed on as it is.

    mapsize : int
      Passed on as it is.

    values : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPixelMapuiv(GLenum map,
    #      GLsizei mapsize, const GLuint *values)
    values = self._memoryOf(values, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glPixelMapuivEjiPKj',
        map, mapsize, values[0],
    )

  @overload(int, int, object)
  def glPixelMapfv(self, map: int, mapsize: int, values: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glPixelMapfv(GLenum
    map, GLsizei mapsize, const GLfloat *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    map : int
      Passed on as it is.

    mapsize : int
      Passed on as it is.

    values : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPixelMapfv(GLenum map,
    #      GLsizei mapsize, const GLfloat *values)
    values = self._memoryOf(values, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glPixelMapfvEjiPKf',
        map, mapsize, values[0],
    )

  @overload(int, int)
  def glPixelTransferi(self, pname: int, param: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glPixelTransferi(GLenum pname, GLint
    param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPixelTransferi(GLenum
    #      pname, GLint param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glPixelTransferiEji',
        pname, param,
    )

  @overload(int, float)
  def glPixelTransferf(self, pname: int, param: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glPixelTransferf(GLenum pname,
    GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPixelTransferf(GLenum
    #      pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glPixelTransferfEjf',
        pname, param,
    )

  @overload(float, float)
  def glPixelZoom(self, xfactor: float, yfactor: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glPixelZoom(GLfloat
    xfactor, GLfloat yfactor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    xfactor : float
      Passed on as it is.

    yfactor : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPixelZoom(GLfloat xfactor,
    #      GLfloat yfactor)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glPixelZoomEff',
        xfactor, yfactor,
    )

  @overload(int, float)
  def glAlphaFunc(self, func: int, ref: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glAlphaFunc(GLenum
    func, GLfloat ref)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    func : int
      Passed on as it is.

    ref : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glAlphaFunc(GLenum func,
    #      GLfloat ref)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glAlphaFuncEjf',
        func, ref,
    )

  @overload(int, int)
  def glEvalPoint2(self, i: int, j: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glEvalPoint2(GLint
    i, GLint j)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    i : int
      Passed on as it is.

    j : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glEvalPoint2(GLint i, GLint
    #      j)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glEvalPoint2Eii',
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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glEvalMesh2(GLenum
    mode, GLint i1, GLint i2, GLint j1, GLint j2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glEvalMesh2(GLenum mode,
    #      GLint i1, GLint i2, GLint j1, GLint j2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glEvalMesh2Ejiiii',
        mode, i1, i2, j1, j2,
    )

  @overload(int)
  def glEvalPoint1(self, i: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glEvalPoint1(GLint
    i)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glEvalPoint1(GLint i)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glEvalPoint1Ei', i,
    )

  @overload(int, int, int)
  def glEvalMesh1(self, mode: int, i1: int, i2: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glEvalMesh1(GLenum
    mode, GLint i1, GLint i2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.

    i1 : int
      Passed on as it is.

    i2 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glEvalMesh1(GLenum mode,
    #      GLint i1, GLint i2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glEvalMesh1Ejii',
        mode, i1, i2,
    )

  @overload(object)
  def glEvalCoord2fv(self, u: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glEvalCoord2fv(const
    GLfloat *u)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    u : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glEvalCoord2fv(const GLfloat
    #      *u)
    u = self._memoryOf(u, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glEvalCoord2fvEPKf',
        u[0],
    )

  @overload(float, float)
  def glEvalCoord2f(self, u: float, v: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glEvalCoord2f(GLfloat u, GLfloat v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    u : float
      Passed on as it is.

    v : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glEvalCoord2f(GLfloat u,
    #      GLfloat v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glEvalCoord2fEff',
        u, v,
    )

  @overload(object)
  def glEvalCoord2dv(self, u: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glEvalCoord2dv(const
    GLdouble *u)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    u : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glEvalCoord2dv(const GLdouble
    #      *u)
    u = self._memoryOf(u, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glEvalCoord2dvEPKd',
        u[0],
    )

  @overload(float, float)
  def glEvalCoord2d(self, u: float, v: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glEvalCoord2d(GLdouble u, GLdouble
    v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    u : float
      Passed on as it is.

    v : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glEvalCoord2d(GLdouble u,
    #      GLdouble v)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glEvalCoord2dEdd',
        u, v,
    )

  @overload(object)
  def glEvalCoord1fv(self, u: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glEvalCoord1fv(const
    GLfloat *u)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    u : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glEvalCoord1fv(const GLfloat
    #      *u)
    u = self._memoryOf(u, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glEvalCoord1fvEPKf',
        u[0],
    )

  @overload(float)
  def glEvalCoord1f(self, u: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glEvalCoord1f(GLfloat u)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    u : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glEvalCoord1f(GLfloat u)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glEvalCoord1fEf', u,
    )

  @overload(object)
  def glEvalCoord1dv(self, u: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glEvalCoord1dv(const
    GLdouble *u)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    u : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glEvalCoord1dv(const GLdouble
    #      *u)
    u = self._memoryOf(u, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glEvalCoord1dvEPKd',
        u[0],
    )

  @overload(float)
  def glEvalCoord1d(self, u: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glEvalCoord1d(GLdouble u)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    u : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glEvalCoord1d(GLdouble u)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glEvalCoord1dEd', u,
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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glMapGrid2f(GLint
    un, GLfloat u1, GLfloat u2, GLint vn, GLfloat v1, GLfloat v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glMapGrid2f(GLint un, GLfloat
    #      u1, GLfloat u2, GLint vn, GLfloat v1, GLfloat v2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glMapGrid2fEiffiff',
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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glMapGrid2d(GLint
    un, GLdouble u1, GLdouble u2, GLint vn, GLdouble v1, GLdouble v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glMapGrid2d(GLint un,
    #      GLdouble u1, GLdouble u2, GLint vn, GLdouble v1, GLdouble v2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glMapGrid2dEiddidd',
        un, u1, u2, vn, v1, v2,
    )

  @overload(int, float, float)
  def glMapGrid1f(self, un: int, u1: float, u2: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glMapGrid1f(GLint
    un, GLfloat u1, GLfloat u2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    un : int
      Passed on as it is.

    u1 : float
      Passed on as it is.

    u2 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMapGrid1f(GLint un, GLfloat
    #      u1, GLfloat u2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glMapGrid1fEiff',
        un, u1, u2,
    )

  @overload(int, float, float)
  def glMapGrid1d(self, un: int, u1: float, u2: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glMapGrid1d(GLint
    un, GLdouble u1, GLdouble u2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    un : int
      Passed on as it is.

    u1 : float
      Passed on as it is.

    u2 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMapGrid1d(GLint un,
    #      GLdouble u1, GLdouble u2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glMapGrid1dEidd',
        un, u1, u2,
    )

  @overload(int, float, float, int, int, float, float, int, int, object)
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
      points: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glMap2f(GLenum
    target, GLfloat u1, GLfloat u2, GLint ustride, GLint uorder, GLfloat v1,
    GLfloat v2, GLint vstride, GLint vorder, const GLfloat *points)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glMap2f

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

    points : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMap2f(GLenum target,
    #      GLfloat u1, GLfloat u2, GLint ustride, GLint uorder, GLfloat v1,
    #      GLfloat v2, GLint vstride, GLint vorder, const GLfloat *points)
    points = self._memoryOf(points, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility7glMap2fEjffiiffiiPKf',
        target, u1, u2, ustride, uorder, v1, v2, vstride, vorder, points[0],
    )

  @overload(int, float, float, int, int, float, float, int, int, object)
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
      points: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glMap2d(GLenum
    target, GLdouble u1, GLdouble u2, GLint ustride, GLint uorder, GLdouble
    v1, GLdouble v2, GLint vstride, GLint vorder, const GLdouble *points)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glMap2d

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

    points : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMap2d(GLenum target,
    #      GLdouble u1, GLdouble u2, GLint ustride, GLint uorder, GLdouble
    #      v1, GLdouble v2, GLint vstride, GLint vorder, const GLdouble
    #      *points)
    points = self._memoryOf(points, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility7glMap2dEjddiiddiiPKd',
        target, u1, u2, ustride, uorder, v1, v2, vstride, vorder, points[0],
    )

  @overload(int, float, float, int, int, object)
  def glMap1f(
      self,
      target: int,
      u1: float,
      u2: float,
      stride: int,
      order: int,
      points: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glMap1f(GLenum
    target, GLfloat u1, GLfloat u2, GLint stride, GLint order, const GLfloat
    *points)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glMap1f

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

    points : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMap1f(GLenum target,
    #      GLfloat u1, GLfloat u2, GLint stride, GLint order, const GLfloat
    #      *points)
    points = self._memoryOf(points, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility7glMap1fEjffiiPKf',
        target, u1, u2, stride, order, points[0],
    )

  @overload(int, float, float, int, int, object)
  def glMap1d(
      self,
      target: int,
      u1: float,
      u2: float,
      stride: int,
      order: int,
      points: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glMap1d(GLenum
    target, GLdouble u1, GLdouble u2, GLint stride, GLint order, const
    GLdouble *points)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glMap1d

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

    points : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMap1d(GLenum target,
    #      GLdouble u1, GLdouble u2, GLint stride, GLint order, const
    #      GLdouble *points)
    points = self._memoryOf(points, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility7glMap1dEjddiiPKd',
        target, u1, u2, stride, order, points[0],
    )

  @overload(int)
  def glPushAttrib(self, mask: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glPushAttrib(GLbitfield mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPushAttrib(GLbitfield mask)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glPushAttribEj',
        mask,
    )

  def glPopAttrib(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glPopAttrib()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPopAttrib()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glPopAttribEv',
    )

  @overload(int, float)
  def glAccum(self, op: int, value: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glAccum(GLenum op,
    GLfloat value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glAccum

    Parameters
    ----------

    op : int
      Passed on as it is.

    value : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glAccum(GLenum op, GLfloat
    #      value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility7glAccumEjf',
        op, value,
    )

  @overload(int)
  def glIndexMask(self, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glIndexMask(GLuint
    mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glIndexMask(GLuint mask)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glIndexMaskEj', mask,
    )

  @overload(float)
  def glClearIndex(self, c: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glClearIndex(GLfloat
    c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    c : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glClearIndex(GLfloat c)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glClearIndexEf', c,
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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glClearAccum(GLfloat
    red, GLfloat green, GLfloat blue, GLfloat alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glClearAccum(GLfloat red,
    #      GLfloat green, GLfloat blue, GLfloat alpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glClearAccumEffff',
        red, green, blue, alpha,
    )

  @overload(int)
  def glPushName(self, name: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glPushName(GLuint
    name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glPushName

    Parameters
    ----------

    name : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPushName(GLuint name)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glPushNameEj', name,
    )

  def glPopName(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glPopName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glPopName
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPopName()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glPopNameEv',
    )

  @overload(float)
  def glPassThrough(self, token: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glPassThrough(GLfloat token)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    token : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPassThrough(GLfloat token)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glPassThroughEf',
        token,
    )

  @overload(int)
  def glLoadName(self, name: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glLoadName(GLuint
    name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glLoadName

    Parameters
    ----------

    name : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glLoadName(GLuint name)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glLoadNameEj', name,
    )

  def glInitNames(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glInitNames()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glInitNames()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glInitNamesEv',
    )

  @overload(int)
  def glRenderMode(self, mode: int) -> int:
    """
    Calls Qt's 'GLint QOpenGLFunctions_4_4_Compatibility::glRenderMode(GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  GLint QOpenGLFunctions_4_4_Compatibility::glRenderMode(GLenum mode)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glRenderModeEj',
        mode,
    )

  @overload(int)
  def glSelectBuffer(self, size: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glSelectBuffer(GLsizei size, GLuint
    *buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    size : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'buffer', in that order.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSelectBuffer(GLsizei size,
    #      GLuint *buffer)
    buffer = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glSelectBufferEiPj',
        size, ctypes.addressof(buffer),
    )
    return buffer.value

  @overload(int, int)
  def glFeedbackBuffer(self, size: int, type: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glFeedbackBuffer(GLsizei size, GLenum
    type, GLfloat *buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glFeedbackBuffer(GLsizei
    #      size, GLenum type, GLfloat *buffer)
    buffer = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glFeedbackBufferEij'
        'Pf',
        size, type, ctypes.addressof(buffer),
    )
    return buffer.value

  @overload(int, int, object)
  def glTexGeniv(self, coord: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexGeniv(GLenum
    coord, GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glTexGeniv

    Parameters
    ----------

    coord : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexGeniv(GLenum coord,
    #      GLenum pname, const GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glTexGenivEjjPKi',
        coord, pname, params[0],
    )

  @overload(int, int, int)
  def glTexGeni(self, coord: int, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexGeni(GLenum
    coord, GLenum pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glTexGeni

    Parameters
    ----------

    coord : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexGeni(GLenum coord,
    #      GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glTexGeniEjji',
        coord, pname, param,
    )

  @overload(int, int, object)
  def glTexGenfv(self, coord: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexGenfv(GLenum
    coord, GLenum pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glTexGenfv

    Parameters
    ----------

    coord : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexGenfv(GLenum coord,
    #      GLenum pname, const GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glTexGenfvEjjPKf',
        coord, pname, params[0],
    )

  @overload(int, int, float)
  def glTexGenf(self, coord: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexGenf(GLenum
    coord, GLenum pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glTexGenf

    Parameters
    ----------

    coord : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexGenf(GLenum coord,
    #      GLenum pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glTexGenfEjjf',
        coord, pname, param,
    )

  @overload(int, int, object)
  def glTexGendv(self, coord: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexGendv(GLenum
    coord, GLenum pname, const GLdouble *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glTexGendv

    Parameters
    ----------

    coord : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexGendv(GLenum coord,
    #      GLenum pname, const GLdouble *params)
    params = self._memoryOf(params, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glTexGendvEjjPKd',
        coord, pname, params[0],
    )

  @overload(int, int, float)
  def glTexGend(self, coord: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexGend(GLenum
    coord, GLenum pname, GLdouble param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glTexGend

    Parameters
    ----------

    coord : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexGend(GLenum coord,
    #      GLenum pname, GLdouble param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glTexGendEjjd',
        coord, pname, param,
    )

  @overload(int, int, object)
  def glTexEnviv(self, target: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexEnviv(GLenum
    target, GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glTexEnviv

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexEnviv(GLenum target,
    #      GLenum pname, const GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glTexEnvivEjjPKi',
        target, pname, params[0],
    )

  @overload(int, int, int)
  def glTexEnvi(self, target: int, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexEnvi(GLenum
    target, GLenum pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glTexEnvi

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexEnvi(GLenum target,
    #      GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glTexEnviEjji',
        target, pname, param,
    )

  @overload(int, int, object)
  def glTexEnvfv(self, target: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexEnvfv(GLenum
    target, GLenum pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glTexEnvfv

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexEnvfv(GLenum target,
    #      GLenum pname, const GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glTexEnvfvEjjPKf',
        target, pname, params[0],
    )

  @overload(int, int, float)
  def glTexEnvf(self, target: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexEnvf(GLenum
    target, GLenum pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glTexEnvf

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexEnvf(GLenum target,
    #      GLenum pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glTexEnvfEjjf',
        target, pname, param,
    )

  @overload(int)
  def glShadeModel(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glShadeModel(GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glShadeModel(GLenum mode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glShadeModelEj',
        mode,
    )

  @overload(object)
  def glPolygonStipple(self, mask: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glPolygonStipple(const GLubyte
    *mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    mask : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPolygonStipple(const
    #      GLubyte *mask)
    mask = self._memoryOf(mask, ctypes.c_ubyte, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glPolygonStippleEPK'
        'h',
        mask[0],
    )

  @overload(int, int, object)
  def glMaterialiv(self, face: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glMaterialiv(GLenum
    face, GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    face : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMaterialiv(GLenum face,
    #      GLenum pname, const GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glMaterialivEjjPKi',
        face, pname, params[0],
    )

  @overload(int, int, int)
  def glMateriali(self, face: int, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glMateriali(GLenum
    face, GLenum pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    face : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMateriali(GLenum face,
    #      GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glMaterialiEjji',
        face, pname, param,
    )

  @overload(int, int, object)
  def glMaterialfv(self, face: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glMaterialfv(GLenum
    face, GLenum pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    face : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMaterialfv(GLenum face,
    #      GLenum pname, const GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glMaterialfvEjjPKf',
        face, pname, params[0],
    )

  @overload(int, int, float)
  def glMaterialf(self, face: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glMaterialf(GLenum
    face, GLenum pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    face : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMaterialf(GLenum face,
    #      GLenum pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glMaterialfEjjf',
        face, pname, param,
    )

  @overload(int, int)
  def glLineStipple(self, factor: int, pattern: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glLineStipple(GLint
    factor, GLushort pattern)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    factor : int
      Passed on as it is.

    pattern : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glLineStipple(GLint factor,
    #      GLushort pattern)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glLineStippleEit',
        factor, pattern,
    )

  @overload(int, object)
  def glLightModeliv(self, pname: int, params: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glLightModeliv(GLenum pname, const
    GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glLightModeliv(GLenum pname,
    #      const GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glLightModelivEjPKi',
        pname, params[0],
    )

  @overload(int, int)
  def glLightModeli(self, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glLightModeli(GLenum
    pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glLightModeli(GLenum pname,
    #      GLint param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glLightModeliEji',
        pname, param,
    )

  @overload(int, object)
  def glLightModelfv(self, pname: int, params: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glLightModelfv(GLenum pname, const
    GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glLightModelfv(GLenum pname,
    #      const GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glLightModelfvEjPKf',
        pname, params[0],
    )

  @overload(int, float)
  def glLightModelf(self, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glLightModelf(GLenum
    pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glLightModelf(GLenum pname,
    #      GLfloat param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glLightModelfEjf',
        pname, param,
    )

  @overload(int, int, object)
  def glLightiv(self, light: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glLightiv(GLenum
    light, GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glLightiv

    Parameters
    ----------

    light : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glLightiv(GLenum light,
    #      GLenum pname, const GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glLightivEjjPKi',
        light, pname, params[0],
    )

  @overload(int, int, int)
  def glLighti(self, light: int, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glLighti(GLenum
    light, GLenum pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glLighti

    Parameters
    ----------

    light : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glLighti(GLenum light, GLenum
    #      pname, GLint param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility8glLightiEjji',
        light, pname, param,
    )

  @overload(int, int, object)
  def glLightfv(self, light: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glLightfv(GLenum
    light, GLenum pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glLightfv

    Parameters
    ----------

    light : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glLightfv(GLenum light,
    #      GLenum pname, const GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glLightfvEjjPKf',
        light, pname, params[0],
    )

  @overload(int, int, float)
  def glLightf(self, light: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glLightf(GLenum
    light, GLenum pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glLightf

    Parameters
    ----------

    light : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glLightf(GLenum light, GLenum
    #      pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility8glLightfEjjf',
        light, pname, param,
    )

  @overload(int, object)
  def glFogiv(self, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glFogiv(GLenum
    pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glFogiv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glFogiv(GLenum pname, const
    #      GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility7glFogivEjPKi',
        pname, params[0],
    )

  @overload(int, int)
  def glFogi(self, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glFogi(GLenum pname,
    GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glFogi

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glFogi(GLenum pname, GLint
    #      param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility6glFogiEji',
        pname, param,
    )

  @overload(int, object)
  def glFogfv(self, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glFogfv(GLenum
    pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glFogfv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glFogfv(GLenum pname, const
    #      GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility7glFogfvEjPKf',
        pname, params[0],
    )

  @overload(int, float)
  def glFogf(self, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glFogf(GLenum pname,
    GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glFogf

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glFogf(GLenum pname, GLfloat
    #      param)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility6glFogfEjf',
        pname, param,
    )

  @overload(int, int)
  def glColorMaterial(self, face: int, mode: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glColorMaterial(GLenum face, GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    face : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColorMaterial(GLenum face,
    #      GLenum mode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glColorMaterialEjj',
        face, mode,
    )

  @overload(int, object)
  def glClipPlane(self, plane: int, equation: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glClipPlane(GLenum
    plane, const GLdouble *equation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    plane : int
      Passed on as it is.

    equation : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glClipPlane(GLenum plane,
    #      const GLdouble *equation)
    equation = self._memoryOf(equation, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glClipPlaneEjPKd',
        plane, equation[0],
    )

  @overload(object)
  def glVertex4sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertex4sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertex4sv(const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glVertex4svEPKs',
        v[0],
    )

  @overload(int, int, int, int)
  def glVertex4s(self, x: int, y: int, z: int, w: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertex4s(GLshort
    x, GLshort y, GLshort z, GLshort w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glVertex4s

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
    #  void QOpenGLFunctions_4_4_Compatibility::glVertex4s(GLshort x, GLshort
    #      y, GLshort z, GLshort w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glVertex4sEssss',
        x, y, z, w,
    )

  @overload(object)
  def glVertex4iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertex4iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertex4iv(const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glVertex4ivEPKi',
        v[0],
    )

  @overload(int, int, int, int)
  def glVertex4i(self, x: int, y: int, z: int, w: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertex4i(GLint x,
    GLint y, GLint z, GLint w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glVertex4i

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
    #  void QOpenGLFunctions_4_4_Compatibility::glVertex4i(GLint x, GLint y,
    #      GLint z, GLint w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glVertex4iEiiii',
        x, y, z, w,
    )

  @overload(object)
  def glVertex4fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertex4fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertex4fv(const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glVertex4fvEPKf',
        v[0],
    )

  @overload(float, float, float, float)
  def glVertex4f(self, x: float, y: float, z: float, w: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertex4f(GLfloat
    x, GLfloat y, GLfloat z, GLfloat w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glVertex4f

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
    #  void QOpenGLFunctions_4_4_Compatibility::glVertex4f(GLfloat x, GLfloat
    #      y, GLfloat z, GLfloat w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glVertex4fEffff',
        x, y, z, w,
    )

  @overload(object)
  def glVertex4dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertex4dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertex4dv(const GLdouble
    #      *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glVertex4dvEPKd',
        v[0],
    )

  @overload(float, float, float, float)
  def glVertex4d(self, x: float, y: float, z: float, w: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertex4d(GLdouble
    x, GLdouble y, GLdouble z, GLdouble w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glVertex4d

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
    #  void QOpenGLFunctions_4_4_Compatibility::glVertex4d(GLdouble x,
    #      GLdouble y, GLdouble z, GLdouble w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glVertex4dEdddd',
        x, y, z, w,
    )

  @overload(object)
  def glVertex3sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertex3sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertex3sv(const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glVertex3svEPKs',
        v[0],
    )

  @overload(int, int, int)
  def glVertex3s(self, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertex3s(GLshort
    x, GLshort y, GLshort z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glVertex3s

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertex3s(GLshort x, GLshort
    #      y, GLshort z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glVertex3sEsss',
        x, y, z,
    )

  @overload(object)
  def glVertex3iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertex3iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertex3iv(const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glVertex3ivEPKi',
        v[0],
    )

  @overload(int, int, int)
  def glVertex3i(self, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertex3i(GLint x,
    GLint y, GLint z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glVertex3i

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertex3i(GLint x, GLint y,
    #      GLint z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glVertex3iEiii',
        x, y, z,
    )

  @overload(object)
  def glVertex3fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertex3fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertex3fv(const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glVertex3fvEPKf',
        v[0],
    )

  @overload(float, float, float)
  def glVertex3f(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertex3f(GLfloat
    x, GLfloat y, GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glVertex3f

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertex3f(GLfloat x, GLfloat
    #      y, GLfloat z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glVertex3fEfff',
        x, y, z,
    )

  @overload(object)
  def glVertex3dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertex3dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertex3dv(const GLdouble
    #      *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glVertex3dvEPKd',
        v[0],
    )

  @overload(float, float, float)
  def glVertex3d(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertex3d(GLdouble
    x, GLdouble y, GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glVertex3d

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertex3d(GLdouble x,
    #      GLdouble y, GLdouble z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glVertex3dEddd',
        x, y, z,
    )

  @overload(object)
  def glVertex2sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertex2sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertex2sv(const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glVertex2svEPKs',
        v[0],
    )

  @overload(int, int)
  def glVertex2s(self, x: int, y: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertex2s(GLshort
    x, GLshort y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glVertex2s

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertex2s(GLshort x, GLshort
    #      y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glVertex2sEss', x, y,
    )

  @overload(object)
  def glVertex2iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertex2iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertex2iv(const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glVertex2ivEPKi',
        v[0],
    )

  @overload(int, int)
  def glVertex2i(self, x: int, y: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertex2i(GLint x,
    GLint y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glVertex2i

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertex2i(GLint x, GLint y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glVertex2iEii', x, y,
    )

  @overload(object)
  def glVertex2fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertex2fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertex2fv(const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glVertex2fvEPKf',
        v[0],
    )

  @overload(float, float)
  def glVertex2f(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertex2f(GLfloat
    x, GLfloat y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glVertex2f

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertex2f(GLfloat x, GLfloat
    #      y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glVertex2fEff', x, y,
    )

  @overload(object)
  def glVertex2dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertex2dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertex2dv(const GLdouble
    #      *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glVertex2dvEPKd',
        v[0],
    )

  @overload(float, float)
  def glVertex2d(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertex2d(GLdouble
    x, GLdouble y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glVertex2d

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertex2d(GLdouble x,
    #      GLdouble y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glVertex2dEdd', x, y,
    )

  @overload(object)
  def glTexCoord4sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord4sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord4sv(const GLshort
    #      *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glTexCoord4svEPKs',
        v[0],
    )

  @overload(int, int, int, int)
  def glTexCoord4s(self, s: int, t: int, r: int, q: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord4s(GLshort
    s, GLshort t, GLshort r, GLshort q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord4s(GLshort s,
    #      GLshort t, GLshort r, GLshort q)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glTexCoord4sEssss',
        s, t, r, q,
    )

  @overload(object)
  def glTexCoord4iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord4iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord4iv(const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glTexCoord4ivEPKi',
        v[0],
    )

  @overload(int, int, int, int)
  def glTexCoord4i(self, s: int, t: int, r: int, q: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord4i(GLint
    s, GLint t, GLint r, GLint q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord4i(GLint s, GLint
    #      t, GLint r, GLint q)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glTexCoord4iEiiii',
        s, t, r, q,
    )

  @overload(object)
  def glTexCoord4fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord4fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord4fv(const GLfloat
    #      *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glTexCoord4fvEPKf',
        v[0],
    )

  @overload(float, float, float, float)
  def glTexCoord4f(self, s: float, t: float, r: float, q: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord4f(GLfloat
    s, GLfloat t, GLfloat r, GLfloat q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord4f(GLfloat s,
    #      GLfloat t, GLfloat r, GLfloat q)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glTexCoord4fEffff',
        s, t, r, q,
    )

  @overload(object)
  def glTexCoord4dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord4dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord4dv(const GLdouble
    #      *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glTexCoord4dvEPKd',
        v[0],
    )

  @overload(float, float, float, float)
  def glTexCoord4d(self, s: float, t: float, r: float, q: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glTexCoord4d(GLdouble s, GLdouble t,
    GLdouble r, GLdouble q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord4d(GLdouble s,
    #      GLdouble t, GLdouble r, GLdouble q)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glTexCoord4dEdddd',
        s, t, r, q,
    )

  @overload(object)
  def glTexCoord3sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord3sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord3sv(const GLshort
    #      *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glTexCoord3svEPKs',
        v[0],
    )

  @overload(int, int, int)
  def glTexCoord3s(self, s: int, t: int, r: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord3s(GLshort
    s, GLshort t, GLshort r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.

    r : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord3s(GLshort s,
    #      GLshort t, GLshort r)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glTexCoord3sEsss',
        s, t, r,
    )

  @overload(object)
  def glTexCoord3iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord3iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord3iv(const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glTexCoord3ivEPKi',
        v[0],
    )

  @overload(int, int, int)
  def glTexCoord3i(self, s: int, t: int, r: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord3i(GLint
    s, GLint t, GLint r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.

    r : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord3i(GLint s, GLint
    #      t, GLint r)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glTexCoord3iEiii',
        s, t, r,
    )

  @overload(object)
  def glTexCoord3fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord3fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord3fv(const GLfloat
    #      *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glTexCoord3fvEPKf',
        v[0],
    )

  @overload(float, float, float)
  def glTexCoord3f(self, s: float, t: float, r: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord3f(GLfloat
    s, GLfloat t, GLfloat r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.

    r : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord3f(GLfloat s,
    #      GLfloat t, GLfloat r)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glTexCoord3fEfff',
        s, t, r,
    )

  @overload(object)
  def glTexCoord3dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord3dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord3dv(const GLdouble
    #      *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glTexCoord3dvEPKd',
        v[0],
    )

  @overload(float, float, float)
  def glTexCoord3d(self, s: float, t: float, r: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glTexCoord3d(GLdouble s, GLdouble t,
    GLdouble r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.

    r : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord3d(GLdouble s,
    #      GLdouble t, GLdouble r)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glTexCoord3dEddd',
        s, t, r,
    )

  @overload(object)
  def glTexCoord2sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord2sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord2sv(const GLshort
    #      *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glTexCoord2svEPKs',
        v[0],
    )

  @overload(int, int)
  def glTexCoord2s(self, s: int, t: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord2s(GLshort
    s, GLshort t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord2s(GLshort s,
    #      GLshort t)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glTexCoord2sEss',
        s, t,
    )

  @overload(object)
  def glTexCoord2iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord2iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord2iv(const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glTexCoord2ivEPKi',
        v[0],
    )

  @overload(int, int)
  def glTexCoord2i(self, s: int, t: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord2i(GLint
    s, GLint t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord2i(GLint s, GLint
    #      t)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glTexCoord2iEii',
        s, t,
    )

  @overload(object)
  def glTexCoord2fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord2fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord2fv(const GLfloat
    #      *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glTexCoord2fvEPKf',
        v[0],
    )

  @overload(float, float)
  def glTexCoord2f(self, s: float, t: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord2f(GLfloat
    s, GLfloat t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord2f(GLfloat s,
    #      GLfloat t)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glTexCoord2fEff',
        s, t,
    )

  @overload(object)
  def glTexCoord2dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord2dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord2dv(const GLdouble
    #      *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glTexCoord2dvEPKd',
        v[0],
    )

  @overload(float, float)
  def glTexCoord2d(self, s: float, t: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glTexCoord2d(GLdouble s, GLdouble
    t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord2d(GLdouble s,
    #      GLdouble t)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glTexCoord2dEdd',
        s, t,
    )

  @overload(object)
  def glTexCoord1sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord1sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord1sv(const GLshort
    #      *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glTexCoord1svEPKs',
        v[0],
    )

  @overload(int)
  def glTexCoord1s(self, s: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord1s(GLshort
    s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    s : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord1s(GLshort s)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glTexCoord1sEs', s,
    )

  @overload(object)
  def glTexCoord1iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord1iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord1iv(const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glTexCoord1ivEPKi',
        v[0],
    )

  @overload(int)
  def glTexCoord1i(self, s: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord1i(GLint
    s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    s : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord1i(GLint s)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glTexCoord1iEi', s,
    )

  @overload(object)
  def glTexCoord1fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord1fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord1fv(const GLfloat
    #      *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glTexCoord1fvEPKf',
        v[0],
    )

  @overload(float)
  def glTexCoord1f(self, s: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord1f(GLfloat
    s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    s : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord1f(GLfloat s)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glTexCoord1fEf', s,
    )

  @overload(object)
  def glTexCoord1dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glTexCoord1dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord1dv(const GLdouble
    #      *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glTexCoord1dvEPKd',
        v[0],
    )

  @overload(float)
  def glTexCoord1d(self, s: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glTexCoord1d(GLdouble s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    s : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoord1d(GLdouble s)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glTexCoord1dEd', s,
    )

  @overload(object, object)
  def glRectsv(self, v1: object, v2: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glRectsv(const
    GLshort *v1, const GLshort *v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glRectsv

    Parameters
    ----------

    v1 : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    v2 : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glRectsv(const GLshort *v1,
    #      const GLshort *v2)
    v1 = self._memoryOf(v1, ctypes.c_short, False)
    v2 = self._memoryOf(v2, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility8glRectsvEPKsS1_',
        v1[0], v2[0],
    )

  @overload(int, int, int, int)
  def glRects(self, x1: int, y1: int, x2: int, y2: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glRects(GLshort x1,
    GLshort y1, GLshort x2, GLshort y2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glRects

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
    #  void QOpenGLFunctions_4_4_Compatibility::glRects(GLshort x1, GLshort
    #      y1, GLshort x2, GLshort y2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility7glRectsEssss',
        x1, y1, x2, y2,
    )

  @overload(object, object)
  def glRectiv(self, v1: object, v2: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glRectiv(const GLint
    *v1, const GLint *v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glRectiv

    Parameters
    ----------

    v1 : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    v2 : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glRectiv(const GLint *v1,
    #      const GLint *v2)
    v1 = self._memoryOf(v1, ctypes.c_int, False)
    v2 = self._memoryOf(v2, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility8glRectivEPKiS1_',
        v1[0], v2[0],
    )

  @overload(int, int, int, int)
  def glRecti(self, x1: int, y1: int, x2: int, y2: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glRecti(GLint x1,
    GLint y1, GLint x2, GLint y2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glRecti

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
    #  void QOpenGLFunctions_4_4_Compatibility::glRecti(GLint x1, GLint y1,
    #      GLint x2, GLint y2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility7glRectiEiiii',
        x1, y1, x2, y2,
    )

  @overload(object, object)
  def glRectfv(self, v1: object, v2: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glRectfv(const
    GLfloat *v1, const GLfloat *v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glRectfv

    Parameters
    ----------

    v1 : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    v2 : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glRectfv(const GLfloat *v1,
    #      const GLfloat *v2)
    v1 = self._memoryOf(v1, ctypes.c_float, False)
    v2 = self._memoryOf(v2, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility8glRectfvEPKfS1_',
        v1[0], v2[0],
    )

  @overload(float, float, float, float)
  def glRectf(self, x1: float, y1: float, x2: float, y2: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glRectf(GLfloat x1,
    GLfloat y1, GLfloat x2, GLfloat y2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glRectf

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
    #  void QOpenGLFunctions_4_4_Compatibility::glRectf(GLfloat x1, GLfloat
    #      y1, GLfloat x2, GLfloat y2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility7glRectfEffff',
        x1, y1, x2, y2,
    )

  @overload(object, object)
  def glRectdv(self, v1: object, v2: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glRectdv(const
    GLdouble *v1, const GLdouble *v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glRectdv

    Parameters
    ----------

    v1 : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    v2 : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glRectdv(const GLdouble *v1,
    #      const GLdouble *v2)
    v1 = self._memoryOf(v1, ctypes.c_double, False)
    v2 = self._memoryOf(v2, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility8glRectdvEPKdS1_',
        v1[0], v2[0],
    )

  @overload(float, float, float, float)
  def glRectd(self, x1: float, y1: float, x2: float, y2: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glRectd(GLdouble x1,
    GLdouble y1, GLdouble x2, GLdouble y2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glRectd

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
    #  void QOpenGLFunctions_4_4_Compatibility::glRectd(GLdouble x1, GLdouble
    #      y1, GLdouble x2, GLdouble y2)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility7glRectdEdddd',
        x1, y1, x2, y2,
    )

  @overload(object)
  def glRasterPos4sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glRasterPos4sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glRasterPos4sv(const GLshort
    #      *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glRasterPos4svEPKs',
        v[0],
    )

  @overload(int, int, int, int)
  def glRasterPos4s(self, x: int, y: int, z: int, w: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glRasterPos4s(GLshort x, GLshort y,
    GLshort z, GLshort w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glRasterPos4s(GLshort x,
    #      GLshort y, GLshort z, GLshort w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glRasterPos4sEssss',
        x, y, z, w,
    )

  @overload(object)
  def glRasterPos4iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glRasterPos4iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glRasterPos4iv(const GLint
    #      *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glRasterPos4ivEPKi',
        v[0],
    )

  @overload(int, int, int, int)
  def glRasterPos4i(self, x: int, y: int, z: int, w: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glRasterPos4i(GLint
    x, GLint y, GLint z, GLint w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glRasterPos4i(GLint x, GLint
    #      y, GLint z, GLint w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glRasterPos4iEiiii',
        x, y, z, w,
    )

  @overload(object)
  def glRasterPos4fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glRasterPos4fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glRasterPos4fv(const GLfloat
    #      *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glRasterPos4fvEPKf',
        v[0],
    )

  @overload(float, float, float, float)
  def glRasterPos4f(self, x: float, y: float, z: float, w: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glRasterPos4f(GLfloat x, GLfloat y,
    GLfloat z, GLfloat w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glRasterPos4f(GLfloat x,
    #      GLfloat y, GLfloat z, GLfloat w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glRasterPos4fEffff',
        x, y, z, w,
    )

  @overload(object)
  def glRasterPos4dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glRasterPos4dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glRasterPos4dv(const GLdouble
    #      *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glRasterPos4dvEPKd',
        v[0],
    )

  @overload(float, float, float, float)
  def glRasterPos4d(self, x: float, y: float, z: float, w: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glRasterPos4d(GLdouble x, GLdouble y,
    GLdouble z, GLdouble w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glRasterPos4d(GLdouble x,
    #      GLdouble y, GLdouble z, GLdouble w)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glRasterPos4dEdddd',
        x, y, z, w,
    )

  @overload(object)
  def glRasterPos3sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glRasterPos3sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glRasterPos3sv(const GLshort
    #      *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glRasterPos3svEPKs',
        v[0],
    )

  @overload(int, int, int)
  def glRasterPos3s(self, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glRasterPos3s(GLshort x, GLshort y,
    GLshort z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glRasterPos3s(GLshort x,
    #      GLshort y, GLshort z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glRasterPos3sEsss',
        x, y, z,
    )

  @overload(object)
  def glRasterPos3iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glRasterPos3iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glRasterPos3iv(const GLint
    #      *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glRasterPos3ivEPKi',
        v[0],
    )

  @overload(int, int, int)
  def glRasterPos3i(self, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glRasterPos3i(GLint
    x, GLint y, GLint z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glRasterPos3i(GLint x, GLint
    #      y, GLint z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glRasterPos3iEiii',
        x, y, z,
    )

  @overload(object)
  def glRasterPos3fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glRasterPos3fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glRasterPos3fv(const GLfloat
    #      *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glRasterPos3fvEPKf',
        v[0],
    )

  @overload(float, float, float)
  def glRasterPos3f(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glRasterPos3f(GLfloat x, GLfloat y,
    GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glRasterPos3f(GLfloat x,
    #      GLfloat y, GLfloat z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glRasterPos3fEfff',
        x, y, z,
    )

  @overload(object)
  def glRasterPos3dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glRasterPos3dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glRasterPos3dv(const GLdouble
    #      *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glRasterPos3dvEPKd',
        v[0],
    )

  @overload(float, float, float)
  def glRasterPos3d(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glRasterPos3d(GLdouble x, GLdouble y,
    GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glRasterPos3d(GLdouble x,
    #      GLdouble y, GLdouble z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glRasterPos3dEddd',
        x, y, z,
    )

  @overload(object)
  def glRasterPos2sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glRasterPos2sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glRasterPos2sv(const GLshort
    #      *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glRasterPos2svEPKs',
        v[0],
    )

  @overload(int, int)
  def glRasterPos2s(self, x: int, y: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glRasterPos2s(GLshort x, GLshort y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glRasterPos2s(GLshort x,
    #      GLshort y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glRasterPos2sEss',
        x, y,
    )

  @overload(object)
  def glRasterPos2iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glRasterPos2iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glRasterPos2iv(const GLint
    #      *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glRasterPos2ivEPKi',
        v[0],
    )

  @overload(int, int)
  def glRasterPos2i(self, x: int, y: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glRasterPos2i(GLint
    x, GLint y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glRasterPos2i(GLint x, GLint
    #      y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glRasterPos2iEii',
        x, y,
    )

  @overload(object)
  def glRasterPos2fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glRasterPos2fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glRasterPos2fv(const GLfloat
    #      *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glRasterPos2fvEPKf',
        v[0],
    )

  @overload(float, float)
  def glRasterPos2f(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glRasterPos2f(GLfloat x, GLfloat y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glRasterPos2f(GLfloat x,
    #      GLfloat y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glRasterPos2fEff',
        x, y,
    )

  @overload(object)
  def glRasterPos2dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glRasterPos2dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glRasterPos2dv(const GLdouble
    #      *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glRasterPos2dvEPKd',
        v[0],
    )

  @overload(float, float)
  def glRasterPos2d(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glRasterPos2d(GLdouble x, GLdouble
    y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glRasterPos2d(GLdouble x,
    #      GLdouble y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glRasterPos2dEdd',
        x, y,
    )

  @overload(object)
  def glNormal3sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glNormal3sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glNormal3sv(const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glNormal3svEPKs',
        v[0],
    )

  @overload(int, int, int)
  def glNormal3s(self, nx: int, ny: int, nz: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glNormal3s(GLshort
    nx, GLshort ny, GLshort nz)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glNormal3s

    Parameters
    ----------

    nx : int
      Passed on as it is.

    ny : int
      Passed on as it is.

    nz : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glNormal3s(GLshort nx,
    #      GLshort ny, GLshort nz)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glNormal3sEsss',
        nx, ny, nz,
    )

  @overload(object)
  def glNormal3iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glNormal3iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glNormal3iv(const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glNormal3ivEPKi',
        v[0],
    )

  @overload(int, int, int)
  def glNormal3i(self, nx: int, ny: int, nz: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glNormal3i(GLint nx,
    GLint ny, GLint nz)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glNormal3i

    Parameters
    ----------

    nx : int
      Passed on as it is.

    ny : int
      Passed on as it is.

    nz : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glNormal3i(GLint nx, GLint
    #      ny, GLint nz)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glNormal3iEiii',
        nx, ny, nz,
    )

  @overload(object)
  def glNormal3fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glNormal3fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glNormal3fv(const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glNormal3fvEPKf',
        v[0],
    )

  @overload(float, float, float)
  def glNormal3f(self, nx: float, ny: float, nz: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glNormal3f(GLfloat
    nx, GLfloat ny, GLfloat nz)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glNormal3f

    Parameters
    ----------

    nx : float
      Passed on as it is.

    ny : float
      Passed on as it is.

    nz : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glNormal3f(GLfloat nx,
    #      GLfloat ny, GLfloat nz)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glNormal3fEfff',
        nx, ny, nz,
    )

  @overload(object)
  def glNormal3dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glNormal3dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glNormal3dv(const GLdouble
    #      *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glNormal3dvEPKd',
        v[0],
    )

  @overload(float, float, float)
  def glNormal3d(self, nx: float, ny: float, nz: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glNormal3d(GLdouble
    nx, GLdouble ny, GLdouble nz)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glNormal3d

    Parameters
    ----------

    nx : float
      Passed on as it is.

    ny : float
      Passed on as it is.

    nz : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glNormal3d(GLdouble nx,
    #      GLdouble ny, GLdouble nz)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glNormal3dEddd',
        nx, ny, nz,
    )

  @overload(object)
  def glNormal3bv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glNormal3bv(const
    GLbyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glNormal3bv(const GLbyte *v)
    v = self._memoryOf(v, ctypes.c_byte, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glNormal3bvEPKa',
        v[0],
    )

  @overload(int, int, int)
  def glNormal3b(self, nx: int, ny: int, nz: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glNormal3b(GLbyte
    nx, GLbyte ny, GLbyte nz)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glNormal3b

    Parameters
    ----------

    nx : int
      Passed on as it is.

    ny : int
      Passed on as it is.

    nz : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glNormal3b(GLbyte nx, GLbyte
    #      ny, GLbyte nz)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glNormal3bEaaa',
        nx, ny, nz,
    )

  @overload(object)
  def glIndexsv(self, c: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glIndexsv(const
    GLshort *c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glIndexsv

    Parameters
    ----------

    c : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glIndexsv(const GLshort *c)
    c = self._memoryOf(c, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glIndexsvEPKs', c[0],
    )

  @overload(int)
  def glIndexs(self, c: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glIndexs(GLshort
    c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glIndexs

    Parameters
    ----------

    c : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glIndexs(GLshort c)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility8glIndexsEs', c,
    )

  @overload(object)
  def glIndexiv(self, c: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glIndexiv(const
    GLint *c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glIndexiv

    Parameters
    ----------

    c : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glIndexiv(const GLint *c)
    c = self._memoryOf(c, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glIndexivEPKi', c[0],
    )

  @overload(int)
  def glIndexi(self, c: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glIndexi(GLint c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glIndexi

    Parameters
    ----------

    c : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glIndexi(GLint c)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility8glIndexiEi', c,
    )

  @overload(object)
  def glIndexfv(self, c: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glIndexfv(const
    GLfloat *c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glIndexfv

    Parameters
    ----------

    c : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glIndexfv(const GLfloat *c)
    c = self._memoryOf(c, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glIndexfvEPKf', c[0],
    )

  @overload(float)
  def glIndexf(self, c: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glIndexf(GLfloat
    c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glIndexf

    Parameters
    ----------

    c : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glIndexf(GLfloat c)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility8glIndexfEf', c,
    )

  @overload(object)
  def glIndexdv(self, c: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glIndexdv(const
    GLdouble *c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glIndexdv

    Parameters
    ----------

    c : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glIndexdv(const GLdouble *c)
    c = self._memoryOf(c, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glIndexdvEPKd', c[0],
    )

  @overload(float)
  def glIndexd(self, c: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glIndexd(GLdouble
    c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glIndexd

    Parameters
    ----------

    c : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glIndexd(GLdouble c)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility8glIndexdEd', c,
    )

  def glEnd(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glEnd()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glEnd
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glEnd()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility5glEndEv',
    )

  @overload(object)
  def glEdgeFlagv(self, flag: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glEdgeFlagv(const
    GLboolean *flag)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    flag : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glEdgeFlagv(const GLboolean
    #      *flag)
    flag = self._memoryOf(flag, ctypes.c_ubyte, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glEdgeFlagvEPKh',
        flag[0],
    )

  @overload(int)
  def glEdgeFlag(self, flag: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glEdgeFlag(GLboolean
    flag)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glEdgeFlag

    Parameters
    ----------

    flag : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glEdgeFlag(GLboolean flag)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glEdgeFlagEh', flag,
    )

  @overload(object)
  def glColor4usv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor4usv(const
    GLushort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColor4usv(const GLushort
    #      *v)
    v = self._memoryOf(v, ctypes.c_ushort, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glColor4usvEPKt',
        v[0],
    )

  @overload(int, int, int, int)
  def glColor4us(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor4us(GLushort
    red, GLushort green, GLushort blue, GLushort alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glColor4us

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
    #  void QOpenGLFunctions_4_4_Compatibility::glColor4us(GLushort red,
    #      GLushort green, GLushort blue, GLushort alpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glColor4usEtttt',
        red, green, blue, alpha,
    )

  @overload(object)
  def glColor4uiv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor4uiv(const
    GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColor4uiv(const GLuint *v)
    v = self._memoryOf(v, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glColor4uivEPKj',
        v[0],
    )

  @overload(int, int, int, int)
  def glColor4ui(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor4ui(GLuint
    red, GLuint green, GLuint blue, GLuint alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glColor4ui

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
    #  void QOpenGLFunctions_4_4_Compatibility::glColor4ui(GLuint red, GLuint
    #      green, GLuint blue, GLuint alpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glColor4uiEjjjj',
        red, green, blue, alpha,
    )

  @overload(object)
  def glColor4ubv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor4ubv(const
    GLubyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColor4ubv(const GLubyte *v)
    v = self._memoryOf(v, ctypes.c_ubyte, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glColor4ubvEPKh',
        v[0],
    )

  @overload(int, int, int, int)
  def glColor4ub(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor4ub(GLubyte
    red, GLubyte green, GLubyte blue, GLubyte alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glColor4ub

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
    #  void QOpenGLFunctions_4_4_Compatibility::glColor4ub(GLubyte red,
    #      GLubyte green, GLubyte blue, GLubyte alpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glColor4ubEhhhh',
        red, green, blue, alpha,
    )

  @overload(object)
  def glColor4sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor4sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glColor4sv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColor4sv(const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glColor4svEPKs',
        v[0],
    )

  @overload(int, int, int, int)
  def glColor4s(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor4s(GLshort
    red, GLshort green, GLshort blue, GLshort alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glColor4s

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
    #  void QOpenGLFunctions_4_4_Compatibility::glColor4s(GLshort red,
    #      GLshort green, GLshort blue, GLshort alpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glColor4sEssss',
        red, green, blue, alpha,
    )

  @overload(object)
  def glColor4iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor4iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glColor4iv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColor4iv(const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glColor4ivEPKi',
        v[0],
    )

  @overload(int, int, int, int)
  def glColor4i(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor4i(GLint red,
    GLint green, GLint blue, GLint alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glColor4i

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
    #  void QOpenGLFunctions_4_4_Compatibility::glColor4i(GLint red, GLint
    #      green, GLint blue, GLint alpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glColor4iEiiii',
        red, green, blue, alpha,
    )

  @overload(object)
  def glColor4fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor4fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glColor4fv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColor4fv(const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glColor4fvEPKf',
        v[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor4f(GLfloat
    red, GLfloat green, GLfloat blue, GLfloat alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glColor4f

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
    #  void QOpenGLFunctions_4_4_Compatibility::glColor4f(GLfloat red,
    #      GLfloat green, GLfloat blue, GLfloat alpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glColor4fEffff',
        red, green, blue, alpha,
    )

  @overload(object)
  def glColor4dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor4dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glColor4dv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColor4dv(const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glColor4dvEPKd',
        v[0],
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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor4d(GLdouble
    red, GLdouble green, GLdouble blue, GLdouble alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glColor4d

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
    #  void QOpenGLFunctions_4_4_Compatibility::glColor4d(GLdouble red,
    #      GLdouble green, GLdouble blue, GLdouble alpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glColor4dEdddd',
        red, green, blue, alpha,
    )

  @overload(object)
  def glColor4bv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor4bv(const
    GLbyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glColor4bv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColor4bv(const GLbyte *v)
    v = self._memoryOf(v, ctypes.c_byte, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glColor4bvEPKa',
        v[0],
    )

  @overload(int, int, int, int)
  def glColor4b(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor4b(GLbyte
    red, GLbyte green, GLbyte blue, GLbyte alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glColor4b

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
    #  void QOpenGLFunctions_4_4_Compatibility::glColor4b(GLbyte red, GLbyte
    #      green, GLbyte blue, GLbyte alpha)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glColor4bEaaaa',
        red, green, blue, alpha,
    )

  @overload(object)
  def glColor3usv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor3usv(const
    GLushort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColor3usv(const GLushort
    #      *v)
    v = self._memoryOf(v, ctypes.c_ushort, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glColor3usvEPKt',
        v[0],
    )

  @overload(int, int, int)
  def glColor3us(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor3us(GLushort
    red, GLushort green, GLushort blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glColor3us

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColor3us(GLushort red,
    #      GLushort green, GLushort blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glColor3usEttt',
        red, green, blue,
    )

  @overload(object)
  def glColor3uiv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor3uiv(const
    GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColor3uiv(const GLuint *v)
    v = self._memoryOf(v, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glColor3uivEPKj',
        v[0],
    )

  @overload(int, int, int)
  def glColor3ui(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor3ui(GLuint
    red, GLuint green, GLuint blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glColor3ui

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColor3ui(GLuint red, GLuint
    #      green, GLuint blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glColor3uiEjjj',
        red, green, blue,
    )

  @overload(object)
  def glColor3ubv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor3ubv(const
    GLubyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColor3ubv(const GLubyte *v)
    v = self._memoryOf(v, ctypes.c_ubyte, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glColor3ubvEPKh',
        v[0],
    )

  @overload(int, int, int)
  def glColor3ub(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor3ub(GLubyte
    red, GLubyte green, GLubyte blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glColor3ub

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColor3ub(GLubyte red,
    #      GLubyte green, GLubyte blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glColor3ubEhhh',
        red, green, blue,
    )

  @overload(object)
  def glColor3sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor3sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glColor3sv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColor3sv(const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glColor3svEPKs',
        v[0],
    )

  @overload(int, int, int)
  def glColor3s(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor3s(GLshort
    red, GLshort green, GLshort blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glColor3s

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColor3s(GLshort red,
    #      GLshort green, GLshort blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glColor3sEsss',
        red, green, blue,
    )

  @overload(object)
  def glColor3iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor3iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glColor3iv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColor3iv(const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glColor3ivEPKi',
        v[0],
    )

  @overload(int, int, int)
  def glColor3i(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor3i(GLint red,
    GLint green, GLint blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glColor3i

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColor3i(GLint red, GLint
    #      green, GLint blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glColor3iEiii',
        red, green, blue,
    )

  @overload(object)
  def glColor3fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor3fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glColor3fv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColor3fv(const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glColor3fvEPKf',
        v[0],
    )

  @overload(float, float, float)
  def glColor3f(self, red: float, green: float, blue: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor3f(GLfloat
    red, GLfloat green, GLfloat blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glColor3f

    Parameters
    ----------

    red : float
      Passed on as it is.

    green : float
      Passed on as it is.

    blue : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColor3f(GLfloat red,
    #      GLfloat green, GLfloat blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glColor3fEfff',
        red, green, blue,
    )

  @overload(object)
  def glColor3dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor3dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glColor3dv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColor3dv(const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glColor3dvEPKd',
        v[0],
    )

  @overload(float, float, float)
  def glColor3d(self, red: float, green: float, blue: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor3d(GLdouble
    red, GLdouble green, GLdouble blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glColor3d

    Parameters
    ----------

    red : float
      Passed on as it is.

    green : float
      Passed on as it is.

    blue : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColor3d(GLdouble red,
    #      GLdouble green, GLdouble blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glColor3dEddd',
        red, green, blue,
    )

  @overload(object)
  def glColor3bv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor3bv(const
    GLbyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glColor3bv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColor3bv(const GLbyte *v)
    v = self._memoryOf(v, ctypes.c_byte, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glColor3bvEPKa',
        v[0],
    )

  @overload(int, int, int)
  def glColor3b(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColor3b(GLbyte
    red, GLbyte green, GLbyte blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glColor3b

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColor3b(GLbyte red, GLbyte
    #      green, GLbyte blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glColor3bEaaa',
        red, green, blue,
    )

  @overload(int, int, float, float, float, float, object)
  def glBitmap(
      self,
      width: int,
      height: int,
      xorig: float,
      yorig: float,
      xmove: float,
      ymove: float,
      bitmap: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glBitmap(GLsizei
    width, GLsizei height, GLfloat xorig, GLfloat yorig, GLfloat xmove,
    GLfloat ymove, const GLubyte *bitmap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glBitmap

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

    bitmap : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBitmap(GLsizei width,
    #      GLsizei height, GLfloat xorig, GLfloat yorig, GLfloat xmove,
    #      GLfloat ymove, const GLubyte *bitmap)
    bitmap = self._memoryOf(bitmap, ctypes.c_ubyte, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility8glBitmapEiiffffPKh',
        width, height, xorig, yorig, xmove, ymove, bitmap[0],
    )

  @overload(int)
  def glBegin(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glBegin(GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glBegin

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glBegin(GLenum mode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility7glBeginEj', mode,
    )

  @overload(int)
  def glListBase(self, base: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glListBase(GLuint
    base)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glListBase

    Parameters
    ----------

    base : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glListBase(GLuint base)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glListBaseEj', base,
    )

  @overload(int)
  def glGenLists(self, range: int) -> int:
    """
    Calls Qt's 'GLuint QOpenGLFunctions_4_4_Compatibility::glGenLists(GLsizei
    range)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glGenLists

    Parameters
    ----------

    range : int
      Passed on as it is.
    """
    #  GLuint QOpenGLFunctions_4_4_Compatibility::glGenLists(GLsizei range)
    return self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glGenListsEi', range,
    )

  @overload(int, int)
  def glDeleteLists(self, list: int, range: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glDeleteLists(GLuint
    list, GLsizei range)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    list : int
      Passed on as it is.

    range : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDeleteLists(GLuint list,
    #      GLsizei range)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glDeleteListsEji',
        list, range,
    )

  @overload(int, int, object)
  def glCallLists(self, n: int, type: int, lists: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glCallLists(GLsizei
    n, GLenum type, const void *lists)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    type : int
      Passed on as it is.

    lists : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glCallLists(GLsizei n, GLenum
    #      type, const void *lists)
    lists = self._memoryOf(lists, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glCallListsEijPKv',
        n, type, lists[0],
    )

  @overload(int)
  def glCallList(self, list: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glCallList(GLuint
    list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glCallList

    Parameters
    ----------

    list : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glCallList(GLuint list)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glCallListEj', list,
    )

  def glEndList(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glEndList()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glEndList
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glEndList()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glEndListEv',
    )

  @overload(int, int)
  def glNewList(self, list: int, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glNewList(GLuint
    list, GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glNewList

    Parameters
    ----------

    list : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glNewList(GLuint list, GLenum
    #      mode)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glNewListEjj',
        list, mode,
    )

  @overload(int)
  def glPushClientAttrib(self, mask: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glPushClientAttrib(GLbitfield mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPushClientAttrib(GLbitfield
    #      mask)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glPushClientAttribE'
        'j',
        mask,
    )

  def glPopClientAttrib(self) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glPopClientAttrib()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPopClientAttrib()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glPopClientAttribEv',
    )

  @overload(object)
  def glIndexubv(self, c: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glIndexubv(const
    GLubyte *c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glIndexubv

    Parameters
    ----------

    c : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glIndexubv(const GLubyte *c)
    c = self._memoryOf(c, ctypes.c_ubyte, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility10glIndexubvEPKh',
        c[0],
    )

  @overload(int)
  def glIndexub(self, c: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glIndexub(GLubyte
    c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glIndexub

    Parameters
    ----------

    c : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glIndexub(GLubyte c)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility9glIndexubEh', c,
    )

  @overload(int, object, object)
  def glPrioritizeTextures(
      self,
      n: int,
      textures: object,
      priorities: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glPrioritizeTextures(GLsizei n, const
    GLuint *textures, const GLfloat *priorities)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    textures : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    priorities : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glPrioritizeTextures(GLsizei
    #      n, const GLuint *textures, const GLfloat *priorities)
    textures = self._memoryOf(textures, ctypes.c_uint, False)
    priorities = self._memoryOf(priorities, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glPrioritizeTexture'
        'sEiPKjPKf',
        n, textures[0], priorities[0],
    )

  @overload(int, object)
  def glAreTexturesResident(
      self,
      n: int,
      textures: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'GLboolean
    QOpenGLFunctions_4_4_Compatibility::glAreTexturesResident(GLsizei n,
    const GLuint *textures, GLboolean *residences)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    textures : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    Returns
    -------

    Tuple[int, int]
      What Qt gave back. Then what Qt left in 'residences'.
    """
    #  GLboolean
    #      QOpenGLFunctions_4_4_Compatibility::glAreTexturesResident(GLsizei
    #      n, const GLuint *textures, GLboolean *residences)
    textures = self._memoryOf(textures, ctypes.c_uint, False)
    residences = ctypes.c_ubyte()
    given = self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glAreTexturesReside'
        'ntEiPKjPh',
        n, textures[0], ctypes.addressof(residences),
    )
    return given, residences.value

  @overload(int, int, int, object)
  def glVertexPointer(
      self,
      size: int,
      type: int,
      stride: int,
      pointer: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glVertexPointer(GLint size, GLenum
    type, GLsizei stride, const void *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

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
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexPointer(GLint size,
    #      GLenum type, GLsizei stride, const void *pointer)
    pointer = self._memoryOf(pointer, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glVertexPointerEiji'
        'PKv',
        size, type, stride, pointer[0],
    )

  @overload(int, int, int, object)
  def glTexCoordPointer(
      self,
      size: int,
      type: int,
      stride: int,
      pointer: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glTexCoordPointer(GLint size, GLenum
    type, GLsizei stride, const void *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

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
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoordPointer(GLint size,
    #      GLenum type, GLsizei stride, const void *pointer)
    pointer = self._memoryOf(pointer, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glTexCoordPointerEi'
        'jiPKv',
        size, type, stride, pointer[0],
    )

  @overload(int, int, object)
  def glNormalPointer(self, type: int, stride: int, pointer: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glNormalPointer(GLenum type, GLsizei
    stride, const void *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    stride : int
      Passed on as it is.

    pointer : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glNormalPointer(GLenum type,
    #      GLsizei stride, const void *pointer)
    pointer = self._memoryOf(pointer, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glNormalPointerEjiP'
        'Kv',
        type, stride, pointer[0],
    )

  @overload(int, int, object)
  def glInterleavedArrays(
      self,
      format: int,
      stride: int,
      pointer: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glInterleavedArrays(GLenum format,
    GLsizei stride, const void *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    format : int
      Passed on as it is.

    stride : int
      Passed on as it is.

    pointer : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glInterleavedArrays(GLenum
    #      format, GLsizei stride, const void *pointer)
    pointer = self._memoryOf(pointer, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glInterleavedArrays'
        'EjiPKv',
        format, stride, pointer[0],
    )

  @overload(int, object)
  def glGetPointerv(self, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glGetPointerv(GLenum
    pname, void **params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetPointerv(GLenum pname,
    #      void **params)
    params = self._memoryOf(params, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glGetPointervEjPPv',
        pname, params[0],
    )

  @overload(int, int, object)
  def glIndexPointer(self, type: int, stride: int, pointer: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glIndexPointer(GLenum type, GLsizei
    stride, const void *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    stride : int
      Passed on as it is.

    pointer : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glIndexPointer(GLenum type,
    #      GLsizei stride, const void *pointer)
    pointer = self._memoryOf(pointer, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glIndexPointerEjiPK'
        'v',
        type, stride, pointer[0],
    )

  @overload(int)
  def glEnableClientState(self, array: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glEnableClientState(GLenum array)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    array : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glEnableClientState(GLenum
    #      array)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glEnableClientState'
        'Ej',
        array,
    )

  @overload(int, object)
  def glEdgeFlagPointer(self, stride: int, pointer: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glEdgeFlagPointer(GLsizei stride,
    const void *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    stride : int
      Passed on as it is.

    pointer : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glEdgeFlagPointer(GLsizei
    #      stride, const void *pointer)
    pointer = self._memoryOf(pointer, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glEdgeFlagPointerEi'
        'PKv',
        stride, pointer[0],
    )

  @overload(int)
  def glDisableClientState(self, array: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glDisableClientState(GLenum array)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    array : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glDisableClientState(GLenum
    #      array)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glDisableClientStat'
        'eEj',
        array,
    )

  @overload(int, int, int, object)
  def glColorPointer(
      self,
      size: int,
      type: int,
      stride: int,
      pointer: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColorPointer(GLint
    size, GLenum type, GLsizei stride, const void *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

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
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColorPointer(GLint size,
    #      GLenum type, GLsizei stride, const void *pointer)
    pointer = self._memoryOf(pointer, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glColorPointerEijiP'
        'Kv',
        size, type, stride, pointer[0],
    )

  @overload(int)
  def glArrayElement(self, i: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glArrayElement(GLint
    i)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glArrayElement(GLint i)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glArrayElementEi', i,
    )

  @overload(int, int, int, int, int, object)
  def glColorTable(
      self,
      target: int,
      internalformat: int,
      width: int,
      format: int,
      type: int,
      table: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColorTable(GLenum
    target, GLenum internalformat, GLsizei width, GLenum format, GLenum type,
    const void *table)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    table : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColorTable(GLenum target,
    #      GLenum internalformat, GLsizei width, GLenum format, GLenum type,
    #      const void *table)
    table = self._memoryOf(table, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glColorTableEjjijjP'
        'Kv',
        target, internalformat, width, format, type, table[0],
    )

  @overload(int, int, object)
  def glColorTableParameterfv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glColorTableParameterfv(GLenum
    target, GLenum pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void
    #      QOpenGLFunctions_4_4_Compatibility::glColorTableParameterfv(GLenum
    #      target, GLenum pname, const GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility23glColorTableParamet'
        'erfvEjjPKf',
        target, pname, params[0],
    )

  @overload(int, int, object)
  def glColorTableParameteriv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glColorTableParameteriv(GLenum
    target, GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void
    #      QOpenGLFunctions_4_4_Compatibility::glColorTableParameteriv(GLenum
    #      target, GLenum pname, const GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility23glColorTableParamet'
        'erivEjjPKi',
        target, pname, params[0],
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
    QOpenGLFunctions_4_4_Compatibility::glCopyColorTable(GLenum target,
    GLenum internalformat, GLint x, GLint y, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glCopyColorTable(GLenum
    #      target, GLenum internalformat, GLint x, GLint y, GLsizei width)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glCopyColorTableEjj'
        'iii',
        target, internalformat, x, y, width,
    )

  @overload(int, int, int, object)
  def glGetColorTable(
      self,
      target: int,
      format: int,
      type: int,
      table: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetColorTable(GLenum target, GLenum
    format, GLenum type, void *table)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    table : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetColorTable(GLenum
    #      target, GLenum format, GLenum type, void *table)
    table = self._memoryOf(table, None, True)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glGetColorTableEjjj'
        'Pv',
        target, format, type, table[0],
    )

  @overload(int, int)
  def glGetColorTableParameterfv(self, target: int, pname: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetColorTableParameterfv(GLenum
    target, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetColorTableParameterfv(
    #      GLenum target, GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility26glGetColorTablePara'
        'meterfvEjjPf',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetColorTableParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetColorTableParameteriv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetColorTableParameteriv(
    #      GLenum target, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility26glGetColorTablePara'
        'meterivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int, int, int, object)
  def glColorSubTable(
      self,
      target: int,
      start: int,
      count: int,
      format: int,
      type: int,
      data: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glColorSubTable(GLenum target,
    GLsizei start, GLsizei count, GLenum format, GLenum type, const void
    *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    start : int
      Passed on as it is.

    count : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColorSubTable(GLenum
    #      target, GLsizei start, GLsizei count, GLenum format, GLenum type,
    #      const void *data)
    data = self._memoryOf(data, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glColorSubTableEjii'
        'jjPKv',
        target, start, count, format, type, data[0],
    )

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
    QOpenGLFunctions_4_4_Compatibility::glCopyColorSubTable(GLenum target,
    GLsizei start, GLint x, GLint y, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glCopyColorSubTable(GLenum
    #      target, GLsizei start, GLint x, GLint y, GLsizei width)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glCopyColorSubTable'
        'Ejiiii',
        target, start, x, y, width,
    )

  @overload(int, int, int, int, int, object)
  def glConvolutionFilter1D(
      self,
      target: int,
      internalformat: int,
      width: int,
      format: int,
      type: int,
      image: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glConvolutionFilter1D(GLenum target,
    GLenum internalformat, GLsizei width, GLenum format, GLenum type, const
    void *image)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    image : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glConvolutionFilter1D(GLenum
    #      target, GLenum internalformat, GLsizei width, GLenum format,
    #      GLenum type, const void *image)
    image = self._memoryOf(image, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glConvolutionFilter'
        '1DEjjijjPKv',
        target, internalformat, width, format, type, image[0],
    )

  @overload(int, int, int, int, int, int, object)
  def glConvolutionFilter2D(
      self,
      target: int,
      internalformat: int,
      width: int,
      height: int,
      format: int,
      type: int,
      image: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glConvolutionFilter2D(GLenum target,
    GLenum internalformat, GLsizei width, GLsizei height, GLenum format,
    GLenum type, const void *image)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    image : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glConvolutionFilter2D(GLenum
    #      target, GLenum internalformat, GLsizei width, GLsizei height,
    #      GLenum format, GLenum type, const void *image)
    image = self._memoryOf(image, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glConvolutionFilter'
        '2DEjjiijjPKv',
        target, internalformat, width, height, format, type, image[0],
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
    QOpenGLFunctions_4_4_Compatibility::glConvolutionParameterf(GLenum
    target, GLenum pname, GLfloat params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #      QOpenGLFunctions_4_4_Compatibility::glConvolutionParameterf(GLenum
    #      target, GLenum pname, GLfloat params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility23glConvolutionParame'
        'terfEjjf',
        target, pname, params,
    )

  @overload(int, int, object)
  def glConvolutionParameterfv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glConvolutionParameterfv(GLenum
    target, GLenum pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glConvolutionParameterfv(
    #      GLenum target, GLenum pname, const GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility24glConvolutionParame'
        'terfvEjjPKf',
        target, pname, params[0],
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
    QOpenGLFunctions_4_4_Compatibility::glConvolutionParameteri(GLenum
    target, GLenum pname, GLint params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #      QOpenGLFunctions_4_4_Compatibility::glConvolutionParameteri(GLenum
    #      target, GLenum pname, GLint params)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility23glConvolutionParame'
        'teriEjji',
        target, pname, params,
    )

  @overload(int, int, object)
  def glConvolutionParameteriv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glConvolutionParameteriv(GLenum
    target, GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glConvolutionParameteriv(
    #      GLenum target, GLenum pname, const GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility24glConvolutionParame'
        'terivEjjPKi',
        target, pname, params[0],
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
    QOpenGLFunctions_4_4_Compatibility::glCopyConvolutionFilter1D(GLenum
    target, GLenum internalformat, GLint x, GLint y, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glCopyConvolutionFilter1D(
    #      GLenum target, GLenum internalformat, GLint x, GLint y, GLsizei
    #      width)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glCopyConvolutionFi'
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
    QOpenGLFunctions_4_4_Compatibility::glCopyConvolutionFilter2D(GLenum
    target, GLenum internalformat, GLint x, GLint y, GLsizei width, GLsizei
    height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glCopyConvolutionFilter2D(
    #      GLenum target, GLenum internalformat, GLint x, GLint y, GLsizei
    #      width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glCopyConvolutionFi'
        'lter2DEjjiiii',
        target, internalformat, x, y, width, height,
    )

  @overload(int, int, int, object)
  def glGetConvolutionFilter(
      self,
      target: int,
      format: int,
      type: int,
      image: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetConvolutionFilter(GLenum target,
    GLenum format, GLenum type, void *image)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    image : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetConvolutionFilter(GLenum
    #      target, GLenum format, GLenum type, void *image)
    image = self._memoryOf(image, None, True)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glGetConvolutionFil'
        'terEjjjPv',
        target, format, type, image[0],
    )

  @overload(int, int)
  def glGetConvolutionParameterfv(self, target: int, pname: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetConvolutionParameterfv(GLenum
    target, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetConvolutionParameterfv(
    #      GLenum target, GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility27glGetConvolutionPar'
        'ameterfvEjjPf',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetConvolutionParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetConvolutionParameteriv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetConvolutionParameteriv(
    #      GLenum target, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility27glGetConvolutionPar'
        'ameterivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int, object, object, object)
  def glGetSeparableFilter(
      self,
      target: int,
      format: int,
      type: int,
      row: object,
      column: object,
      span: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetSeparableFilter(GLenum target,
    GLenum format, GLenum type, void *row, void *column, void *span)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    row : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    column : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    span : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetSeparableFilter(GLenum
    #      target, GLenum format, GLenum type, void *row, void *column, void
    #      *span)
    row = self._memoryOf(row, None, True)
    column = self._memoryOf(column, None, True)
    span = self._memoryOf(span, None, True)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glGetSeparableFilte'
        'rEjjjPvS0_S0_',
        target, format, type, row[0], column[0], span[0],
    )

  @overload(int, int, int, int, int, int, object, object)
  def glSeparableFilter2D(
      self,
      target: int,
      internalformat: int,
      width: int,
      height: int,
      format: int,
      type: int,
      row: object,
      column: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glSeparableFilter2D(GLenum target,
    GLenum internalformat, GLsizei width, GLsizei height, GLenum format,
    GLenum type, const void *row, const void *column)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    row : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    column : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSeparableFilter2D(GLenum
    #      target, GLenum internalformat, GLsizei width, GLsizei height,
    #      GLenum format, GLenum type, const void *row, const void *column)
    row = self._memoryOf(row, None, False)
    column = self._memoryOf(column, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glSeparableFilter2D'
        'EjjiijjPKvS1_',
        target, internalformat, width, height, format, type, row[0],
        column[0],
    )

  @overload(int, int, int, int, object)
  def glGetHistogram(
      self,
      target: int,
      reset: int,
      format: int,
      type: int,
      values: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetHistogram(GLenum target,
    GLboolean reset, GLenum format, GLenum type, void *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    reset : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    values : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetHistogram(GLenum target,
    #      GLboolean reset, GLenum format, GLenum type, void *values)
    values = self._memoryOf(values, None, True)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glGetHistogramEjhjj'
        'Pv',
        target, reset, format, type, values[0],
    )

  @overload(int, int)
  def glGetHistogramParameterfv(self, target: int, pname: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetHistogramParameterfv(GLenum
    target, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetHistogramParameterfv(
    #      GLenum target, GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glGetHistogramParam'
        'eterfvEjjPf',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetHistogramParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetHistogramParameteriv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetHistogramParameteriv(
    #      GLenum target, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility25glGetHistogramParam'
        'eterivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int, int, object)
  def glGetMinmax(
      self,
      target: int,
      reset: int,
      format: int,
      type: int,
      values: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glGetMinmax(GLenum
    target, GLboolean reset, GLenum format, GLenum type, void *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    reset : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    values : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glGetMinmax(GLenum target,
    #      GLboolean reset, GLenum format, GLenum type, void *values)
    values = self._memoryOf(values, None, True)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glGetMinmaxEjhjjPv',
        target, reset, format, type, values[0],
    )

  @overload(int, int)
  def glGetMinmaxParameterfv(self, target: int, pname: int) -> float:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetMinmaxParameterfv(GLenum target,
    GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetMinmaxParameterfv(GLenum
    #      target, GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glGetMinmaxParamete'
        'rfvEjjPf',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetMinmaxParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glGetMinmaxParameteriv(GLenum target,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glGetMinmaxParameteriv(GLenum
    #      target, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glGetMinmaxParamete'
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
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glHistogram(GLenum
    target, GLsizei width, GLenum internalformat, GLboolean sink)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glHistogram(GLenum target,
    #      GLsizei width, GLenum internalformat, GLboolean sink)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glHistogramEjijh',
        target, width, internalformat, sink,
    )

  @overload(int, int, int)
  def glMinmax(self, target: int, internalformat: int, sink: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glMinmax(GLenum
    target, GLenum internalformat, GLboolean sink)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html#glMinmax

    Parameters
    ----------

    target : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    sink : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMinmax(GLenum target,
    #      GLenum internalformat, GLboolean sink)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility8glMinmaxEjjh',
        target, internalformat, sink,
    )

  @overload(int)
  def glResetHistogram(self, target: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glResetHistogram(GLenum target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glResetHistogram(GLenum
    #      target)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility16glResetHistogramEj',
        target,
    )

  @overload(int)
  def glResetMinmax(self, target: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glResetMinmax(GLenum
    target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glResetMinmax(GLenum target)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glResetMinmaxEj',
        target,
    )

  @overload(object)
  def glMultTransposeMatrixd(self, m: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultTransposeMatrixd(const GLdouble
    *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    m : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultTransposeMatrixd(const
    #      GLdouble *m)
    m = self._memoryOf(m, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glMultTransposeMatr'
        'ixdEPKd',
        m[0],
    )

  @overload(object)
  def glMultTransposeMatrixf(self, m: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultTransposeMatrixf(const GLfloat
    *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    m : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultTransposeMatrixf(const
    #      GLfloat *m)
    m = self._memoryOf(m, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glMultTransposeMatr'
        'ixfEPKf',
        m[0],
    )

  @overload(object)
  def glLoadTransposeMatrixd(self, m: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glLoadTransposeMatrixd(const GLdouble
    *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    m : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glLoadTransposeMatrixd(const
    #      GLdouble *m)
    m = self._memoryOf(m, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glLoadTransposeMatr'
        'ixdEPKd',
        m[0],
    )

  @overload(object)
  def glLoadTransposeMatrixf(self, m: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glLoadTransposeMatrixf(const GLfloat
    *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    m : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glLoadTransposeMatrixf(const
    #      GLfloat *m)
    m = self._memoryOf(m, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility22glLoadTransposeMatr'
        'ixfEPKf',
        m[0],
    )

  @overload(int, object)
  def glMultiTexCoord4sv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord4sv(GLenum target,
    const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord4sv(GLenum
    #      target, const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glMultiTexCoord4svE'
        'jPKs',
        target, v[0],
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
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord4s(GLenum target,
    GLshort s, GLshort t, GLshort r, GLshort q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord4s(GLenum
    #      target, GLshort s, GLshort t, GLshort r, GLshort q)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glMultiTexCoord4sEj'
        'ssss',
        target, s, t, r, q,
    )

  @overload(int, object)
  def glMultiTexCoord4iv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord4iv(GLenum target,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord4iv(GLenum
    #      target, const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glMultiTexCoord4ivE'
        'jPKi',
        target, v[0],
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
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord4i(GLenum target,
    GLint s, GLint t, GLint r, GLint q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord4i(GLenum
    #      target, GLint s, GLint t, GLint r, GLint q)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glMultiTexCoord4iEj'
        'iiii',
        target, s, t, r, q,
    )

  @overload(int, object)
  def glMultiTexCoord4fv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord4fv(GLenum target,
    const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord4fv(GLenum
    #      target, const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glMultiTexCoord4fvE'
        'jPKf',
        target, v[0],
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
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord4f(GLenum target,
    GLfloat s, GLfloat t, GLfloat r, GLfloat q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord4f(GLenum
    #      target, GLfloat s, GLfloat t, GLfloat r, GLfloat q)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glMultiTexCoord4fEj'
        'ffff',
        target, s, t, r, q,
    )

  @overload(int, object)
  def glMultiTexCoord4dv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord4dv(GLenum target,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord4dv(GLenum
    #      target, const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glMultiTexCoord4dvE'
        'jPKd',
        target, v[0],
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
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord4d(GLenum target,
    GLdouble s, GLdouble t, GLdouble r, GLdouble q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord4d(GLenum
    #      target, GLdouble s, GLdouble t, GLdouble r, GLdouble q)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glMultiTexCoord4dEj'
        'dddd',
        target, s, t, r, q,
    )

  @overload(int, object)
  def glMultiTexCoord3sv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord3sv(GLenum target,
    const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord3sv(GLenum
    #      target, const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glMultiTexCoord3svE'
        'jPKs',
        target, v[0],
    )

  @overload(int, int, int, int)
  def glMultiTexCoord3s(self, target: int, s: int, t: int, r: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord3s(GLenum target,
    GLshort s, GLshort t, GLshort r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord3s(GLenum
    #      target, GLshort s, GLshort t, GLshort r)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glMultiTexCoord3sEj'
        'sss',
        target, s, t, r,
    )

  @overload(int, object)
  def glMultiTexCoord3iv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord3iv(GLenum target,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord3iv(GLenum
    #      target, const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glMultiTexCoord3ivE'
        'jPKi',
        target, v[0],
    )

  @overload(int, int, int, int)
  def glMultiTexCoord3i(self, target: int, s: int, t: int, r: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord3i(GLenum target,
    GLint s, GLint t, GLint r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord3i(GLenum
    #      target, GLint s, GLint t, GLint r)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glMultiTexCoord3iEj'
        'iii',
        target, s, t, r,
    )

  @overload(int, object)
  def glMultiTexCoord3fv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord3fv(GLenum target,
    const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord3fv(GLenum
    #      target, const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glMultiTexCoord3fvE'
        'jPKf',
        target, v[0],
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
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord3f(GLenum target,
    GLfloat s, GLfloat t, GLfloat r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord3f(GLenum
    #      target, GLfloat s, GLfloat t, GLfloat r)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glMultiTexCoord3fEj'
        'fff',
        target, s, t, r,
    )

  @overload(int, object)
  def glMultiTexCoord3dv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord3dv(GLenum target,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord3dv(GLenum
    #      target, const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glMultiTexCoord3dvE'
        'jPKd',
        target, v[0],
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
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord3d(GLenum target,
    GLdouble s, GLdouble t, GLdouble r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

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
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord3d(GLenum
    #      target, GLdouble s, GLdouble t, GLdouble r)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glMultiTexCoord3dEj'
        'ddd',
        target, s, t, r,
    )

  @overload(int, object)
  def glMultiTexCoord2sv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord2sv(GLenum target,
    const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord2sv(GLenum
    #      target, const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glMultiTexCoord2svE'
        'jPKs',
        target, v[0],
    )

  @overload(int, int, int)
  def glMultiTexCoord2s(self, target: int, s: int, t: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord2s(GLenum target,
    GLshort s, GLshort t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord2s(GLenum
    #      target, GLshort s, GLshort t)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glMultiTexCoord2sEj'
        'ss',
        target, s, t,
    )

  @overload(int, object)
  def glMultiTexCoord2iv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord2iv(GLenum target,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord2iv(GLenum
    #      target, const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glMultiTexCoord2ivE'
        'jPKi',
        target, v[0],
    )

  @overload(int, int, int)
  def glMultiTexCoord2i(self, target: int, s: int, t: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord2i(GLenum target,
    GLint s, GLint t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord2i(GLenum
    #      target, GLint s, GLint t)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glMultiTexCoord2iEj'
        'ii',
        target, s, t,
    )

  @overload(int, object)
  def glMultiTexCoord2fv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord2fv(GLenum target,
    const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord2fv(GLenum
    #      target, const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glMultiTexCoord2fvE'
        'jPKf',
        target, v[0],
    )

  @overload(int, float, float)
  def glMultiTexCoord2f(self, target: int, s: float, t: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord2f(GLenum target,
    GLfloat s, GLfloat t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord2f(GLenum
    #      target, GLfloat s, GLfloat t)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glMultiTexCoord2fEj'
        'ff',
        target, s, t,
    )

  @overload(int, object)
  def glMultiTexCoord2dv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord2dv(GLenum target,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord2dv(GLenum
    #      target, const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glMultiTexCoord2dvE'
        'jPKd',
        target, v[0],
    )

  @overload(int, float, float)
  def glMultiTexCoord2d(self, target: int, s: float, t: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord2d(GLenum target,
    GLdouble s, GLdouble t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord2d(GLenum
    #      target, GLdouble s, GLdouble t)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glMultiTexCoord2dEj'
        'dd',
        target, s, t,
    )

  @overload(int, object)
  def glMultiTexCoord1sv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord1sv(GLenum target,
    const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord1sv(GLenum
    #      target, const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glMultiTexCoord1svE'
        'jPKs',
        target, v[0],
    )

  @overload(int, int)
  def glMultiTexCoord1s(self, target: int, s: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord1s(GLenum target,
    GLshort s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord1s(GLenum
    #      target, GLshort s)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glMultiTexCoord1sEj'
        's',
        target, s,
    )

  @overload(int, object)
  def glMultiTexCoord1iv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord1iv(GLenum target,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord1iv(GLenum
    #      target, const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glMultiTexCoord1ivE'
        'jPKi',
        target, v[0],
    )

  @overload(int, int)
  def glMultiTexCoord1i(self, target: int, s: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord1i(GLenum target,
    GLint s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord1i(GLenum
    #      target, GLint s)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glMultiTexCoord1iEj'
        'i',
        target, s,
    )

  @overload(int, object)
  def glMultiTexCoord1fv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord1fv(GLenum target,
    const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord1fv(GLenum
    #      target, const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glMultiTexCoord1fvE'
        'jPKf',
        target, v[0],
    )

  @overload(int, float)
  def glMultiTexCoord1f(self, target: int, s: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord1f(GLenum target,
    GLfloat s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord1f(GLenum
    #      target, GLfloat s)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glMultiTexCoord1fEj'
        'f',
        target, s,
    )

  @overload(int, object)
  def glMultiTexCoord1dv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord1dv(GLenum target,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord1dv(GLenum
    #      target, const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glMultiTexCoord1dvE'
        'jPKd',
        target, v[0],
    )

  @overload(int, float)
  def glMultiTexCoord1d(self, target: int, s: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord1d(GLenum target,
    GLdouble s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoord1d(GLenum
    #      target, GLdouble s)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glMultiTexCoord1dEj'
        'd',
        target, s,
    )

  @overload(int)
  def glClientActiveTexture(self, texture: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glClientActiveTexture(GLenum
    texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glClientActiveTexture(GLenum
    #      texture)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glClientActiveTextu'
        'reEj',
        texture,
    )

  @overload(object)
  def glWindowPos3sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glWindowPos3sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glWindowPos3sv(const GLshort
    #      *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glWindowPos3svEPKs',
        v[0],
    )

  @overload(int, int, int)
  def glWindowPos3s(self, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glWindowPos3s(GLshort x, GLshort y,
    GLshort z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glWindowPos3s(GLshort x,
    #      GLshort y, GLshort z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glWindowPos3sEsss',
        x, y, z,
    )

  @overload(object)
  def glWindowPos3iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glWindowPos3iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glWindowPos3iv(const GLint
    #      *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glWindowPos3ivEPKi',
        v[0],
    )

  @overload(int, int, int)
  def glWindowPos3i(self, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glWindowPos3i(GLint
    x, GLint y, GLint z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glWindowPos3i(GLint x, GLint
    #      y, GLint z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glWindowPos3iEiii',
        x, y, z,
    )

  @overload(object)
  def glWindowPos3fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glWindowPos3fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glWindowPos3fv(const GLfloat
    #      *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glWindowPos3fvEPKf',
        v[0],
    )

  @overload(float, float, float)
  def glWindowPos3f(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glWindowPos3f(GLfloat x, GLfloat y,
    GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glWindowPos3f(GLfloat x,
    #      GLfloat y, GLfloat z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glWindowPos3fEfff',
        x, y, z,
    )

  @overload(object)
  def glWindowPos3dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glWindowPos3dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glWindowPos3dv(const GLdouble
    #      *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glWindowPos3dvEPKd',
        v[0],
    )

  @overload(float, float, float)
  def glWindowPos3d(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glWindowPos3d(GLdouble x, GLdouble y,
    GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glWindowPos3d(GLdouble x,
    #      GLdouble y, GLdouble z)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glWindowPos3dEddd',
        x, y, z,
    )

  @overload(object)
  def glWindowPos2sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glWindowPos2sv(const
    GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glWindowPos2sv(const GLshort
    #      *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glWindowPos2svEPKs',
        v[0],
    )

  @overload(int, int)
  def glWindowPos2s(self, x: int, y: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glWindowPos2s(GLshort x, GLshort y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glWindowPos2s(GLshort x,
    #      GLshort y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glWindowPos2sEss',
        x, y,
    )

  @overload(object)
  def glWindowPos2iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glWindowPos2iv(const
    GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glWindowPos2iv(const GLint
    #      *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glWindowPos2ivEPKi',
        v[0],
    )

  @overload(int, int)
  def glWindowPos2i(self, x: int, y: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glWindowPos2i(GLint
    x, GLint y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glWindowPos2i(GLint x, GLint
    #      y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glWindowPos2iEii',
        x, y,
    )

  @overload(object)
  def glWindowPos2fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glWindowPos2fv(const
    GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glWindowPos2fv(const GLfloat
    #      *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glWindowPos2fvEPKf',
        v[0],
    )

  @overload(float, float)
  def glWindowPos2f(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glWindowPos2f(GLfloat x, GLfloat y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glWindowPos2f(GLfloat x,
    #      GLfloat y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glWindowPos2fEff',
        x, y,
    )

  @overload(object)
  def glWindowPos2dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glWindowPos2dv(const
    GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glWindowPos2dv(const GLdouble
    #      *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glWindowPos2dvEPKd',
        v[0],
    )

  @overload(float, float)
  def glWindowPos2d(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glWindowPos2d(GLdouble x, GLdouble
    y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glWindowPos2d(GLdouble x,
    #      GLdouble y)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glWindowPos2dEdd',
        x, y,
    )

  @overload(int, int, int, object)
  def glSecondaryColorPointer(
      self,
      size: int,
      type: int,
      stride: int,
      pointer: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glSecondaryColorPointer(GLint size,
    GLenum type, GLsizei stride, const void *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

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
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSecondaryColorPointer(GLint
    #      size, GLenum type, GLsizei stride, const void *pointer)
    pointer = self._memoryOf(pointer, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility23glSecondaryColorPoi'
        'nterEijiPKv',
        size, type, stride, pointer[0],
    )

  @overload(object)
  def glSecondaryColor3usv(self, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3usv(const GLushort
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3usv(const
    #      GLushort *v)
    v = self._memoryOf(v, ctypes.c_ushort, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glSecondaryColor3us'
        'vEPKt',
        v[0],
    )

  @overload(int, int, int)
  def glSecondaryColor3us(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3us(GLushort red,
    GLushort green, GLushort blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3us(GLushort
    #      red, GLushort green, GLushort blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glSecondaryColor3us'
        'Ettt',
        red, green, blue,
    )

  @overload(object)
  def glSecondaryColor3uiv(self, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3uiv(const GLuint
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3uiv(const
    #      GLuint *v)
    v = self._memoryOf(v, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glSecondaryColor3ui'
        'vEPKj',
        v[0],
    )

  @overload(int, int, int)
  def glSecondaryColor3ui(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3ui(GLuint red,
    GLuint green, GLuint blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3ui(GLuint
    #      red, GLuint green, GLuint blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glSecondaryColor3ui'
        'Ejjj',
        red, green, blue,
    )

  @overload(object)
  def glSecondaryColor3ubv(self, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3ubv(const GLubyte
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3ubv(const
    #      GLubyte *v)
    v = self._memoryOf(v, ctypes.c_ubyte, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glSecondaryColor3ub'
        'vEPKh',
        v[0],
    )

  @overload(int, int, int)
  def glSecondaryColor3ub(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3ub(GLubyte red,
    GLubyte green, GLubyte blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3ub(GLubyte
    #      red, GLubyte green, GLubyte blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glSecondaryColor3ub'
        'Ehhh',
        red, green, blue,
    )

  @overload(object)
  def glSecondaryColor3sv(self, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3sv(const GLshort
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3sv(const
    #      GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glSecondaryColor3sv'
        'EPKs',
        v[0],
    )

  @overload(int, int, int)
  def glSecondaryColor3s(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3s(GLshort red,
    GLshort green, GLshort blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3s(GLshort
    #      red, GLshort green, GLshort blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glSecondaryColor3sE'
        'sss',
        red, green, blue,
    )

  @overload(object)
  def glSecondaryColor3iv(self, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3iv(const
    #      GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glSecondaryColor3iv'
        'EPKi',
        v[0],
    )

  @overload(int, int, int)
  def glSecondaryColor3i(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3i(GLint red, GLint
    green, GLint blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3i(GLint red,
    #      GLint green, GLint blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glSecondaryColor3iE'
        'iii',
        red, green, blue,
    )

  @overload(object)
  def glSecondaryColor3fv(self, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3fv(const GLfloat
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3fv(const
    #      GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glSecondaryColor3fv'
        'EPKf',
        v[0],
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
    QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3f(GLfloat red,
    GLfloat green, GLfloat blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    red : float
      Passed on as it is.

    green : float
      Passed on as it is.

    blue : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3f(GLfloat
    #      red, GLfloat green, GLfloat blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glSecondaryColor3fE'
        'fff',
        red, green, blue,
    )

  @overload(object)
  def glSecondaryColor3dv(self, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3dv(const GLdouble
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3dv(const
    #      GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glSecondaryColor3dv'
        'EPKd',
        v[0],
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
    QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3d(GLdouble red,
    GLdouble green, GLdouble blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    red : float
      Passed on as it is.

    green : float
      Passed on as it is.

    blue : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3d(GLdouble
    #      red, GLdouble green, GLdouble blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glSecondaryColor3dE'
        'ddd',
        red, green, blue,
    )

  @overload(object)
  def glSecondaryColor3bv(self, v: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3bv(const GLbyte
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3bv(const
    #      GLbyte *v)
    v = self._memoryOf(v, ctypes.c_byte, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glSecondaryColor3bv'
        'EPKa',
        v[0],
    )

  @overload(int, int, int)
  def glSecondaryColor3b(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3b(GLbyte red, GLbyte
    green, GLbyte blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSecondaryColor3b(GLbyte
    #      red, GLbyte green, GLbyte blue)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility18glSecondaryColor3bE'
        'aaa',
        red, green, blue,
    )

  @overload(int, int, object)
  def glFogCoordPointer(
      self,
      type: int,
      stride: int,
      pointer: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glFogCoordPointer(GLenum type,
    GLsizei stride, const void *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    stride : int
      Passed on as it is.

    pointer : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glFogCoordPointer(GLenum
    #      type, GLsizei stride, const void *pointer)
    pointer = self._memoryOf(pointer, None, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility17glFogCoordPointerEj'
        'iPKv',
        type, stride, pointer[0],
    )

  @overload(object)
  def glFogCoorddv(self, coord: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glFogCoorddv(const
    GLdouble *coord)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    coord : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glFogCoorddv(const GLdouble
    #      *coord)
    coord = self._memoryOf(coord, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glFogCoorddvEPKd',
        coord[0],
    )

  @overload(float)
  def glFogCoordd(self, coord: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glFogCoordd(GLdouble
    coord)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    coord : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glFogCoordd(GLdouble coord)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glFogCoorddEd',
        coord,
    )

  @overload(object)
  def glFogCoordfv(self, coord: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glFogCoordfv(const
    GLfloat *coord)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    coord : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glFogCoordfv(const GLfloat
    #      *coord)
    coord = self._memoryOf(coord, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glFogCoordfvEPKf',
        coord[0],
    )

  @overload(float)
  def glFogCoordf(self, coord: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glFogCoordf(GLfloat
    coord)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    coord : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glFogCoordf(GLfloat coord)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glFogCoordfEf',
        coord,
    )

  @overload(int, object)
  def glSecondaryColorP3uiv(self, type: int, color: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glSecondaryColorP3uiv(GLenum type,
    const GLuint *color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    color : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSecondaryColorP3uiv(GLenum
    #      type, const GLuint *color)
    color = self._memoryOf(color, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility21glSecondaryColorP3u'
        'ivEjPKj',
        type, color[0],
    )

  @overload(int, int)
  def glSecondaryColorP3ui(self, type: int, color: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glSecondaryColorP3ui(GLenum type,
    GLuint color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    color : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glSecondaryColorP3ui(GLenum
    #      type, GLuint color)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glSecondaryColorP3u'
        'iEjj',
        type, color,
    )

  @overload(int, object)
  def glColorP4uiv(self, type: int, color: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColorP4uiv(GLenum
    type, const GLuint *color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    color : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColorP4uiv(GLenum type,
    #      const GLuint *color)
    color = self._memoryOf(color, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glColorP4uivEjPKj',
        type, color[0],
    )

  @overload(int, int)
  def glColorP4ui(self, type: int, color: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColorP4ui(GLenum
    type, GLuint color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    color : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColorP4ui(GLenum type,
    #      GLuint color)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glColorP4uiEjj',
        type, color,
    )

  @overload(int, object)
  def glColorP3uiv(self, type: int, color: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColorP3uiv(GLenum
    type, const GLuint *color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    color : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColorP3uiv(GLenum type,
    #      const GLuint *color)
    color = self._memoryOf(color, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glColorP3uivEjPKj',
        type, color[0],
    )

  @overload(int, int)
  def glColorP3ui(self, type: int, color: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glColorP3ui(GLenum
    type, GLuint color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    color : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glColorP3ui(GLenum type,
    #      GLuint color)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility11glColorP3uiEjj',
        type, color,
    )

  @overload(int, object)
  def glNormalP3uiv(self, type: int, coords: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glNormalP3uiv(GLenum
    type, const GLuint *coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    coords : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glNormalP3uiv(GLenum type,
    #      const GLuint *coords)
    coords = self._memoryOf(coords, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glNormalP3uivEjPKj',
        type, coords[0],
    )

  @overload(int, int)
  def glNormalP3ui(self, type: int, coords: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glNormalP3ui(GLenum
    type, GLuint coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    coords : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glNormalP3ui(GLenum type,
    #      GLuint coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glNormalP3uiEjj',
        type, coords,
    )

  @overload(int, int, object)
  def glMultiTexCoordP4uiv(
      self,
      texture: int,
      type: int,
      coords: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoordP4uiv(GLenum texture,
    GLenum type, const GLuint *coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    type : int
      Passed on as it is.

    coords : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoordP4uiv(GLenum
    #      texture, GLenum type, const GLuint *coords)
    coords = self._memoryOf(coords, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glMultiTexCoordP4ui'
        'vEjjPKj',
        texture, type, coords[0],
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
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoordP4ui(GLenum texture,
    GLenum type, GLuint coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    type : int
      Passed on as it is.

    coords : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoordP4ui(GLenum
    #      texture, GLenum type, GLuint coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glMultiTexCoordP4ui'
        'Ejjj',
        texture, type, coords,
    )

  @overload(int, int, object)
  def glMultiTexCoordP3uiv(
      self,
      texture: int,
      type: int,
      coords: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoordP3uiv(GLenum texture,
    GLenum type, const GLuint *coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    type : int
      Passed on as it is.

    coords : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoordP3uiv(GLenum
    #      texture, GLenum type, const GLuint *coords)
    coords = self._memoryOf(coords, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glMultiTexCoordP3ui'
        'vEjjPKj',
        texture, type, coords[0],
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
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoordP3ui(GLenum texture,
    GLenum type, GLuint coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    type : int
      Passed on as it is.

    coords : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoordP3ui(GLenum
    #      texture, GLenum type, GLuint coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glMultiTexCoordP3ui'
        'Ejjj',
        texture, type, coords,
    )

  @overload(int, int, object)
  def glMultiTexCoordP2uiv(
      self,
      texture: int,
      type: int,
      coords: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoordP2uiv(GLenum texture,
    GLenum type, const GLuint *coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    type : int
      Passed on as it is.

    coords : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoordP2uiv(GLenum
    #      texture, GLenum type, const GLuint *coords)
    coords = self._memoryOf(coords, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glMultiTexCoordP2ui'
        'vEjjPKj',
        texture, type, coords[0],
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
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoordP2ui(GLenum texture,
    GLenum type, GLuint coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    type : int
      Passed on as it is.

    coords : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoordP2ui(GLenum
    #      texture, GLenum type, GLuint coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glMultiTexCoordP2ui'
        'Ejjj',
        texture, type, coords,
    )

  @overload(int, int, object)
  def glMultiTexCoordP1uiv(
      self,
      texture: int,
      type: int,
      coords: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoordP1uiv(GLenum texture,
    GLenum type, const GLuint *coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    type : int
      Passed on as it is.

    coords : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoordP1uiv(GLenum
    #      texture, GLenum type, const GLuint *coords)
    coords = self._memoryOf(coords, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility20glMultiTexCoordP1ui'
        'vEjjPKj',
        texture, type, coords[0],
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
    QOpenGLFunctions_4_4_Compatibility::glMultiTexCoordP1ui(GLenum texture,
    GLenum type, GLuint coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    type : int
      Passed on as it is.

    coords : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glMultiTexCoordP1ui(GLenum
    #      texture, GLenum type, GLuint coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility19glMultiTexCoordP1ui'
        'Ejjj',
        texture, type, coords,
    )

  @overload(int, object)
  def glTexCoordP4uiv(self, type: int, coords: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glTexCoordP4uiv(GLenum type, const
    GLuint *coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    coords : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoordP4uiv(GLenum type,
    #      const GLuint *coords)
    coords = self._memoryOf(coords, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glTexCoordP4uivEjPK'
        'j',
        type, coords[0],
    )

  @overload(int, int)
  def glTexCoordP4ui(self, type: int, coords: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glTexCoordP4ui(GLenum type, GLuint
    coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    coords : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoordP4ui(GLenum type,
    #      GLuint coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glTexCoordP4uiEjj',
        type, coords,
    )

  @overload(int, object)
  def glTexCoordP3uiv(self, type: int, coords: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glTexCoordP3uiv(GLenum type, const
    GLuint *coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    coords : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoordP3uiv(GLenum type,
    #      const GLuint *coords)
    coords = self._memoryOf(coords, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glTexCoordP3uivEjPK'
        'j',
        type, coords[0],
    )

  @overload(int, int)
  def glTexCoordP3ui(self, type: int, coords: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glTexCoordP3ui(GLenum type, GLuint
    coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    coords : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoordP3ui(GLenum type,
    #      GLuint coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glTexCoordP3uiEjj',
        type, coords,
    )

  @overload(int, object)
  def glTexCoordP2uiv(self, type: int, coords: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glTexCoordP2uiv(GLenum type, const
    GLuint *coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    coords : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoordP2uiv(GLenum type,
    #      const GLuint *coords)
    coords = self._memoryOf(coords, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glTexCoordP2uivEjPK'
        'j',
        type, coords[0],
    )

  @overload(int, int)
  def glTexCoordP2ui(self, type: int, coords: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glTexCoordP2ui(GLenum type, GLuint
    coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    coords : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoordP2ui(GLenum type,
    #      GLuint coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glTexCoordP2uiEjj',
        type, coords,
    )

  @overload(int, object)
  def glTexCoordP1uiv(self, type: int, coords: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glTexCoordP1uiv(GLenum type, const
    GLuint *coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    coords : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoordP1uiv(GLenum type,
    #      const GLuint *coords)
    coords = self._memoryOf(coords, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility15glTexCoordP1uivEjPK'
        'j',
        type, coords[0],
    )

  @overload(int, int)
  def glTexCoordP1ui(self, type: int, coords: int) -> None:
    """
    Calls Qt's 'void
    QOpenGLFunctions_4_4_Compatibility::glTexCoordP1ui(GLenum type, GLuint
    coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    coords : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glTexCoordP1ui(GLenum type,
    #      GLuint coords)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility14glTexCoordP1uiEjj',
        type, coords,
    )

  @overload(int, object)
  def glVertexP4uiv(self, type: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertexP4uiv(GLenum
    type, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexP4uiv(GLenum type,
    #      const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glVertexP4uivEjPKj',
        type, value[0],
    )

  @overload(int, int)
  def glVertexP4ui(self, type: int, value: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertexP4ui(GLenum
    type, GLuint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    value : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexP4ui(GLenum type,
    #      GLuint value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glVertexP4uiEjj',
        type, value,
    )

  @overload(int, object)
  def glVertexP3uiv(self, type: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertexP3uiv(GLenum
    type, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexP3uiv(GLenum type,
    #      const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glVertexP3uivEjPKj',
        type, value[0],
    )

  @overload(int, int)
  def glVertexP3ui(self, type: int, value: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertexP3ui(GLenum
    type, GLuint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    value : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexP3ui(GLenum type,
    #      GLuint value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glVertexP3uiEjj',
        type, value,
    )

  @overload(int, object)
  def glVertexP2uiv(self, type: int, value: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertexP2uiv(GLenum
    type, const GLuint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexP2uiv(GLenum type,
    #      const GLuint *value)
    value = self._memoryOf(value, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility13glVertexP2uivEjPKj',
        type, value[0],
    )

  @overload(int, int)
  def glVertexP2ui(self, type: int, value: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_4_4_Compatibility::glVertexP2ui(GLenum
    type, GLuint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_4_compatibility.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    value : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_4_4_Compatibility::glVertexP2ui(GLenum type,
    #      GLuint value)
    self.uglySide.call(
        'ritual_ZN34QOpenGLFunctions_4_4_Compatibility12glVertexP2uiEjj',
        type, value,
    )
