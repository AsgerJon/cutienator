"""
QOpenGLFunctions_2_1 binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/qopenglfunctions_2_1.h, Qt 6.12.0. Changes made here are lost.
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


class QOpenGLFunctions_2_1(QAbstractOpenGLFunctions):
  """
  The cute side of Qt's QOpenGLFunctions_2_1: a plain Python object standing
  in front of one C++ QOpenGLFunctions_2_1.

  It is built on the cute 'QAbstractOpenGLFunctions', as Qt's
  QOpenGLFunctions_2_1 is built on Qt's QAbstractOpenGLFunctions, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_2_1 that has a ritual and that
  Python can call so far, 529 names in all: 'initializeOpenGLFunctions',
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
  'glCullFace', 'glIndexubv', 'glIndexub', 'glIsTexture', 'glGenTextures',
  'glDeleteTextures', 'glBindTexture', 'glCopyTexSubImage2D',
  'glCopyTexSubImage1D', 'glCopyTexImage2D', 'glCopyTexImage1D',
  'glPolygonOffset', 'glDrawArrays', 'glCopyTexSubImage3D',
  'glBlendEquation', 'glBlendColor', 'glSampleCoverage', 'glActiveTexture',
  'glPointParameteriv', 'glPointParameteri', 'glPointParameterfv',
  'glPointParameterf', 'glMultiDrawArrays', 'glBlendFuncSeparate',
  'glGetBufferParameteriv', 'glUnmapBuffer', 'glIsBuffer', 'glGenBuffers',
  'glDeleteBuffers', 'glBindBuffer', 'glGetQueryObjectuiv',
  'glGetQueryObjectiv', 'glGetQueryiv', 'glEndQuery', 'glBeginQuery',
  'glIsQuery', 'glDeleteQueries', 'glGenQueries', 'glValidateProgram',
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
  'glTranslatef', 'glTranslated', 'glScalef', 'glScaled', 'glRotatef',
  'glRotated', 'glPushMatrix', 'glPopMatrix', 'glOrtho', 'glMultMatrixd',
  'glMultMatrixf', 'glMatrixMode', 'glLoadMatrixd', 'glLoadMatrixf',
  'glLoadIdentity', 'glFrustum', 'glIsList', 'glGetTexGeniv',
  'glGetTexGenfv', 'glGetTexGendv', 'glGetTexEnviv', 'glGetTexEnvfv',
  'glGetPolygonStipple', 'glGetPixelMapusv', 'glGetPixelMapuiv',
  'glGetPixelMapfv', 'glGetMaterialiv', 'glGetMaterialfv', 'glGetMapiv',
  'glGetMapfv', 'glGetMapdv', 'glGetLightiv', 'glGetLightfv',
  'glGetClipPlane', 'glCopyPixels', 'glPixelMapusv', 'glPixelMapuiv',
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
  'glListBase', 'glGenLists', 'glDeleteLists', 'glCallList', 'glEndList',
  'glNewList', 'glPushClientAttrib', 'glPopClientAttrib',
  'glPrioritizeTextures', 'glAreTexturesResident', 'glEnableClientState',
  'glDisableClientState', 'glArrayElement', 'glResetMinmax',
  'glResetHistogram', 'glMinmax', 'glHistogram', 'glGetMinmaxParameteriv',
  'glGetMinmaxParameterfv', 'glGetHistogramParameteriv',
  'glGetHistogramParameterfv', 'glGetConvolutionParameteriv',
  'glGetConvolutionParameterfv', 'glCopyConvolutionFilter2D',
  'glCopyConvolutionFilter1D', 'glConvolutionParameteriv',
  'glConvolutionParameteri', 'glConvolutionParameterfv',
  'glConvolutionParameterf', 'glCopyColorSubTable',
  'glGetColorTableParameteriv', 'glGetColorTableParameterfv',
  'glCopyColorTable', 'glColorTableParameteriv', 'glColorTableParameterfv',
  'glMultTransposeMatrixd', 'glMultTransposeMatrixf',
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
  'isContextCompatible', 'versionProfile'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QOpenGLFunctions_2_1 that
  Python can read are attributes, 13 in all: 'd_1_0_Core', 'd_1_1_Core',
  'd_1_2_Core', 'd_1_3_Core', 'd_1_4_Core', 'd_1_5_Core', 'd_2_0_Core',
  'd_2_1_Core', 'd_1_0_Deprecated', 'd_1_1_Deprecated', 'd_1_2_Deprecated',
  'd_1_3_Deprecated', 'd_1_4_Deprecated'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLFunctions_2_1::~QOpenGLFunctions_2_1()': the destructor:
    Python never removes a C++ QOpenGLFunctions_2_1.
  - Qt's 'void QOpenGLFunctions_2_1::glGetTexImage(GLenum target, GLint
    level, GLenum format, GLenum type, GLvoid *pixels)': names 'GLvoid',
    which has no cute class yet.
  - Qt's 'const GLubyte *QOpenGLFunctions_2_1::glGetString(GLenum name)':
    gives 'unsigned char', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glReadPixels(GLint x, GLint y, GLsizei
    width, GLsizei height, GLenum format, GLenum type, GLvoid *pixels)':
    names 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glTexImage2D(GLenum target, GLint level,
    GLint internalformat, GLsizei width, GLsizei height, GLint border, GLenum
    format, GLenum type, const GLvoid *pixels)': names 'GLvoid', which has no
    cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glTexImage1D(GLenum target, GLint level,
    GLint internalformat, GLsizei width, GLint border, GLenum format, GLenum
    type, const GLvoid *pixels)': names 'GLvoid', which has no cute class
    yet.
  - Qt's 'void QOpenGLFunctions_2_1::glTexSubImage2D(GLenum target, GLint
    level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei height,
    GLenum format, GLenum type, const GLvoid *pixels)': names 'GLvoid', which
    has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glTexSubImage1D(GLenum target, GLint
    level, GLint xoffset, GLsizei width, GLenum format, GLenum type, const
    GLvoid *pixels)': names 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glGetPointerv(GLenum pname, GLvoid
    **params)': takes a type Python has no way to hand over yet.
  - Qt's 'void QOpenGLFunctions_2_1::glDrawElements(GLenum mode, GLsizei
    count, GLenum type, const GLvoid *indices)': names 'GLvoid', which has no
    cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glTexSubImage3D(GLenum target, GLint
    level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei width,
    GLsizei height, GLsizei depth, GLenum format, GLenum type, const GLvoid
    *pixels)': names 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glTexImage3D(GLenum target, GLint level,
    GLint internalformat, GLsizei width, GLsizei height, GLsizei depth, GLint
    border, GLenum format, GLenum type, const GLvoid *pixels)': names
    'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glDrawRangeElements(GLenum mode, GLuint
    start, GLuint end, GLsizei count, GLenum type, const GLvoid *indices)':
    names 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glGetCompressedTexImage(GLenum target,
    GLint level, GLvoid *img)': names 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glCompressedTexSubImage1D(GLenum target,
    GLint level, GLint xoffset, GLsizei width, GLenum format, GLsizei
    imageSize, const GLvoid *data)': names 'GLvoid', which has no cute class
    yet.
  - Qt's 'void QOpenGLFunctions_2_1::glCompressedTexSubImage2D(GLenum target,
    GLint level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei height,
    GLenum format, GLsizei imageSize, const GLvoid *data)': names 'GLvoid',
    which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glCompressedTexSubImage3D(GLenum target,
    GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei width,
    GLsizei height, GLsizei depth, GLenum format, GLsizei imageSize, const
    GLvoid *data)': names 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glCompressedTexImage1D(GLenum target,
    GLint level, GLenum internalformat, GLsizei width, GLint border, GLsizei
    imageSize, const GLvoid *data)': names 'GLvoid', which has no cute class
    yet.
  - Qt's 'void QOpenGLFunctions_2_1::glCompressedTexImage2D(GLenum target,
    GLint level, GLenum internalformat, GLsizei width, GLsizei height, GLint
    border, GLsizei imageSize, const GLvoid *data)': names 'GLvoid', which
    has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glCompressedTexImage3D(GLenum target,
    GLint level, GLenum internalformat, GLsizei width, GLsizei height,
    GLsizei depth, GLint border, GLsizei imageSize, const GLvoid *data)':
    names 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glMultiDrawElements(GLenum mode, const
    GLsizei *count, GLenum type, const GLvoid *const *indices, GLsizei
    drawcount)': names 'GLvoid *const', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glGetBufferPointerv(GLenum target,
    GLenum pname, GLvoid **params)': takes a type Python has no way to hand
    over yet.
  - Qt's 'GLvoid *QOpenGLFunctions_2_1::glMapBuffer(GLenum target, GLenum
    access)': gives 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glGetBufferSubData(GLenum target,
    GLintptr offset, GLsizeiptr size, GLvoid *data)': names 'GLvoid', which
    has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glBufferSubData(GLenum target, GLintptr
    offset, GLsizeiptr size, const GLvoid *data)': names 'GLvoid', which has
    no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glBufferData(GLenum target, GLsizeiptr
    size, const GLvoid *data, GLenum usage)': names 'GLvoid', which has no
    cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glVertexAttribPointer(GLuint index,
    GLint size, GLenum type, GLboolean normalized, GLsizei stride, const
    GLvoid *pointer)': names 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glShaderSource(GLuint shader, GLsizei
    count, const GLchar *const *string, const GLint *length)': names 'GLchar
    *const', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glGetVertexAttribPointerv(GLuint index,
    GLenum pname, GLvoid **pointer)': takes a type Python has no way to hand
    over yet.
  - Qt's 'GLint QOpenGLFunctions_2_1::glGetUniformLocation(GLuint program,
    const GLchar *name)': takes the address of numbers, 'GLchar', whose size
    is not the same on every system.
  - Qt's 'void QOpenGLFunctions_2_1::glGetShaderSource(GLuint shader, GLsizei
    bufSize, GLsizei *length, GLchar *source)': takes the address of numbers
    Qt writes, 'GLchar', and Python cannot know how many Qt writes there.
  - Qt's 'void QOpenGLFunctions_2_1::glGetShaderInfoLog(GLuint shader,
    GLsizei bufSize, GLsizei *length, GLchar *infoLog)': takes the address of
    numbers Qt writes, 'GLchar', and Python cannot know how many Qt writes
    there.
  - Qt's 'void QOpenGLFunctions_2_1::glGetProgramInfoLog(GLuint program,
    GLsizei bufSize, GLsizei *length, GLchar *infoLog)': takes the address of
    numbers Qt writes, 'GLchar', and Python cannot know how many Qt writes
    there.
  - Qt's 'GLint QOpenGLFunctions_2_1::glGetAttribLocation(GLuint program,
    const GLchar *name)': takes the address of numbers, 'GLchar', whose size
    is not the same on every system.
  - Qt's 'void QOpenGLFunctions_2_1::glGetActiveUniform(GLuint program,
    GLuint index, GLsizei bufSize, GLsizei *length, GLint *size, GLenum
    *type, GLchar *name)': takes the address of numbers Qt writes, 'GLchar',
    and Python cannot know how many Qt writes there.
  - Qt's 'void QOpenGLFunctions_2_1::glGetActiveAttrib(GLuint program, GLuint
    index, GLsizei bufSize, GLsizei *length, GLint *size, GLenum *type,
    GLchar *name)': takes the address of numbers Qt writes, 'GLchar', and
    Python cannot know how many Qt writes there.
  - Qt's 'void QOpenGLFunctions_2_1::glBindAttribLocation(GLuint program,
    GLuint index, const GLchar *name)': takes the address of numbers,
    'GLchar', whose size is not the same on every system.
  - Qt's 'void QOpenGLFunctions_2_1::glDrawPixels(GLsizei width, GLsizei
    height, GLenum format, GLenum type, const GLvoid *pixels)': names
    'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glCallLists(GLsizei n, GLenum type,
    const GLvoid *lists)': names 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glVertexPointer(GLint size, GLenum type,
    GLsizei stride, const GLvoid *pointer)': names 'GLvoid', which has no
    cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glTexCoordPointer(GLint size, GLenum
    type, GLsizei stride, const GLvoid *pointer)': names 'GLvoid', which has
    no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glNormalPointer(GLenum type, GLsizei
    stride, const GLvoid *pointer)': names 'GLvoid', which has no cute class
    yet.
  - Qt's 'void QOpenGLFunctions_2_1::glInterleavedArrays(GLenum format,
    GLsizei stride, const GLvoid *pointer)': names 'GLvoid', which has no
    cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glIndexPointer(GLenum type, GLsizei
    stride, const GLvoid *pointer)': names 'GLvoid', which has no cute class
    yet.
  - Qt's 'void QOpenGLFunctions_2_1::glEdgeFlagPointer(GLsizei stride, const
    GLvoid *pointer)': names 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glColorPointer(GLint size, GLenum type,
    GLsizei stride, const GLvoid *pointer)': names 'GLvoid', which has no
    cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glGetMinmax(GLenum target, GLboolean
    reset, GLenum format, GLenum type, GLvoid *values)': names 'GLvoid',
    which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glGetHistogram(GLenum target, GLboolean
    reset, GLenum format, GLenum type, GLvoid *values)': names 'GLvoid',
    which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glSeparableFilter2D(GLenum target,
    GLenum internalformat, GLsizei width, GLsizei height, GLenum format,
    GLenum type, const GLvoid *row, const GLvoid *column)': names 'GLvoid',
    which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glGetSeparableFilter(GLenum target,
    GLenum format, GLenum type, GLvoid *row, GLvoid *column, GLvoid *span)':
    names 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glGetConvolutionFilter(GLenum target,
    GLenum format, GLenum type, GLvoid *image)': names 'GLvoid', which has no
    cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glConvolutionFilter2D(GLenum target,
    GLenum internalformat, GLsizei width, GLsizei height, GLenum format,
    GLenum type, const GLvoid *image)': names 'GLvoid', which has no cute
    class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glConvolutionFilter1D(GLenum target,
    GLenum internalformat, GLsizei width, GLenum format, GLenum type, const
    GLvoid *image)': names 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glColorSubTable(GLenum target, GLsizei
    start, GLsizei count, GLenum format, GLenum type, const GLvoid *data)':
    names 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glGetColorTable(GLenum target, GLenum
    format, GLenum type, GLvoid *table)': names 'GLvoid', which has no cute
    class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glColorTable(GLenum target, GLenum
    internalformat, GLsizei width, GLenum format, GLenum type, const GLvoid
    *table)': names 'GLvoid', which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glSecondaryColorPointer(GLint size,
    GLenum type, GLsizei stride, const GLvoid *pointer)': names 'GLvoid',
    which has no cute class yet.
  - Qt's 'void QOpenGLFunctions_2_1::glFogCoordPointer(GLenum type, GLsizei
    stride, const GLvoid *pointer)': names 'GLvoid', which has no cute class
    yet.
  - Qt's 'reads the data member void *
    QOpenGLFunctions_2_1::m_reserved_2_0_Deprecated': gives 'void', which has
    no cute class yet.

  What to expect
  --------------

  - The C++ QOpenGLFunctions_2_1 is created at the first use, not by
    'QOpenGLFunctions_2_1(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOpenGLFunctions_2_1.
  - Each name of Qt's QOpenGLFunctions_2_1 that has no cute function yet,
    'glBindAttribLocation', 'glBufferData', 'glBufferSubData', 'glCallLists',
    'glColorPointer', 'glColorSubTable', 'glColorTable',
    'glCompressedTexImage1D', 'glCompressedTexImage2D',
    'glCompressedTexImage3D', 'glCompressedTexSubImage1D',
    'glCompressedTexSubImage2D', 'glCompressedTexSubImage3D',
    'glConvolutionFilter1D', 'glConvolutionFilter2D', 'glDrawElements',
    'glDrawPixels', 'glDrawRangeElements', 'glEdgeFlagPointer',
    'glFogCoordPointer', 'glGetActiveAttrib', 'glGetActiveUniform',
    'glGetAttribLocation', 'glGetBufferPointerv', 'glGetBufferSubData',
    'glGetColorTable', 'glGetCompressedTexImage', 'glGetConvolutionFilter',
    'glGetHistogram', 'glGetMinmax', 'glGetPointerv', 'glGetProgramInfoLog',
    'glGetSeparableFilter', 'glGetShaderInfoLog', 'glGetShaderSource',
    'glGetString', 'glGetTexImage', 'glGetUniformLocation',
    'glGetVertexAttribPointerv', 'glIndexPointer', 'glInterleavedArrays',
    'glMapBuffer', 'glMultiDrawElements', 'glNormalPointer', 'glReadPixels',
    'glSecondaryColorPointer', 'glSeparableFilter2D', 'glShaderSource',
    'glTexCoordPointer', 'glTexImage1D', 'glTexImage2D', 'glTexImage3D',
    'glTexSubImage1D', 'glTexSubImage2D', 'glTexSubImage3D',
    'glVertexAttribPointer', 'glVertexPointer', holds a function that raises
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
    Calls Qt's 'bool QOpenGLFunctions_2_1::isContextCompatible(QOpenGLContext
    *context)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#isContextCompatible

    Parameters
    ----------

    context : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QOpenGLFunctions_2_1::isContextCompatible(QOpenGLContext
    #      *context)
    return Rituals.call(
        'ritual_ZN20QOpenGLFunctions_2_119isContextCompatibleEP14QOpenGLCon'
        'text',
        CuteMixin._addressOf(context),
    )

  @staticmethod
  def versionProfile() -> QOpenGLVersionProfile:
    """
    Calls Qt's 'QOpenGLVersionProfile
    QOpenGLFunctions_2_1::versionProfile()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#versionProfile

    Returns
    -------

    QOpenGLVersionProfile
      A new cute QOpenGLVersionProfile around the copy Qt gave back. Python
      owns it.
    """
    #  QOpenGLVersionProfile QOpenGLFunctions_2_1::versionProfile()
    address = Rituals.call(
        'ritual_ZN20QOpenGLFunctions_2_114versionProfileEv',
    )
    from . import QOpenGLVersionProfile
    return QOpenGLVersionProfile._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_2_1'

  #  A C++ QOpenGLFunctions_2_1 Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QOpenGLFunctions_2_1'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLFunctions_2_1, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d_1_0_Core = Field()
  d_1_1_Core = Field()
  d_1_2_Core = Field()
  d_1_3_Core = Field()
  d_1_4_Core = Field()
  d_1_5_Core = Field()
  d_2_0_Core = Field()
  d_2_1_Core = Field()
  d_1_0_Deprecated = Field()
  d_1_1_Deprecated = Field()
  d_1_2_Deprecated = Field()
  d_1_3_Deprecated = Field()
  d_1_4_Deprecated = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_1_0_Core.GET
  def _getD_1_0_Core(self) -> Optional[QOpenGLFunctions_1_0_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_0_CoreBackend *
    QOpenGLFunctions_2_1::d_1_0_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_0_CoreBackend *
    #      QOpenGLFunctions_2_1::d_1_0_Core
    address = self.uglySide.call(
        'ritual_get_20QOpenGLFunctions_2_110d_1_0_Core',
    )
    from . import QOpenGLFunctions_1_0_CoreBackend
    return QOpenGLFunctions_1_0_CoreBackend._cuteAt(address)

  @d_1_1_Core.GET
  def _getD_1_1_Core(self) -> Optional[QOpenGLFunctions_1_1_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_1_CoreBackend *
    QOpenGLFunctions_2_1::d_1_1_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_1_CoreBackend *
    #      QOpenGLFunctions_2_1::d_1_1_Core
    address = self.uglySide.call(
        'ritual_get_20QOpenGLFunctions_2_110d_1_1_Core',
    )
    from . import QOpenGLFunctions_1_1_CoreBackend
    return QOpenGLFunctions_1_1_CoreBackend._cuteAt(address)

  @d_1_2_Core.GET
  def _getD_1_2_Core(self) -> Optional[QOpenGLFunctions_1_2_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_2_CoreBackend *
    QOpenGLFunctions_2_1::d_1_2_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_2_CoreBackend *
    #      QOpenGLFunctions_2_1::d_1_2_Core
    address = self.uglySide.call(
        'ritual_get_20QOpenGLFunctions_2_110d_1_2_Core',
    )
    from . import QOpenGLFunctions_1_2_CoreBackend
    return QOpenGLFunctions_1_2_CoreBackend._cuteAt(address)

  @d_1_3_Core.GET
  def _getD_1_3_Core(self) -> Optional[QOpenGLFunctions_1_3_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_3_CoreBackend *
    QOpenGLFunctions_2_1::d_1_3_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_3_CoreBackend *
    #      QOpenGLFunctions_2_1::d_1_3_Core
    address = self.uglySide.call(
        'ritual_get_20QOpenGLFunctions_2_110d_1_3_Core',
    )
    from . import QOpenGLFunctions_1_3_CoreBackend
    return QOpenGLFunctions_1_3_CoreBackend._cuteAt(address)

  @d_1_4_Core.GET
  def _getD_1_4_Core(self) -> Optional[QOpenGLFunctions_1_4_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_4_CoreBackend *
    QOpenGLFunctions_2_1::d_1_4_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_4_CoreBackend *
    #      QOpenGLFunctions_2_1::d_1_4_Core
    address = self.uglySide.call(
        'ritual_get_20QOpenGLFunctions_2_110d_1_4_Core',
    )
    from . import QOpenGLFunctions_1_4_CoreBackend
    return QOpenGLFunctions_1_4_CoreBackend._cuteAt(address)

  @d_1_5_Core.GET
  def _getD_1_5_Core(self) -> Optional[QOpenGLFunctions_1_5_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_5_CoreBackend *
    QOpenGLFunctions_2_1::d_1_5_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_5_CoreBackend *
    #      QOpenGLFunctions_2_1::d_1_5_Core
    address = self.uglySide.call(
        'ritual_get_20QOpenGLFunctions_2_110d_1_5_Core',
    )
    from . import QOpenGLFunctions_1_5_CoreBackend
    return QOpenGLFunctions_1_5_CoreBackend._cuteAt(address)

  @d_2_0_Core.GET
  def _getD_2_0_Core(self) -> Optional[QOpenGLFunctions_2_0_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_2_0_CoreBackend *
    QOpenGLFunctions_2_1::d_2_0_Core'.
    """
    #  reads the data member QOpenGLFunctions_2_0_CoreBackend *
    #      QOpenGLFunctions_2_1::d_2_0_Core
    address = self.uglySide.call(
        'ritual_get_20QOpenGLFunctions_2_110d_2_0_Core',
    )
    from . import QOpenGLFunctions_2_0_CoreBackend
    return QOpenGLFunctions_2_0_CoreBackend._cuteAt(address)

  @d_2_1_Core.GET
  def _getD_2_1_Core(self) -> Optional[QOpenGLFunctions_2_1_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_2_1_CoreBackend *
    QOpenGLFunctions_2_1::d_2_1_Core'.
    """
    #  reads the data member QOpenGLFunctions_2_1_CoreBackend *
    #      QOpenGLFunctions_2_1::d_2_1_Core
    address = self.uglySide.call(
        'ritual_get_20QOpenGLFunctions_2_110d_2_1_Core',
    )
    from . import QOpenGLFunctions_2_1_CoreBackend
    return QOpenGLFunctions_2_1_CoreBackend._cuteAt(address)

  @d_1_0_Deprecated.GET
  def _getD_1_0_Deprecated(
      self,
  ) -> Optional[QOpenGLFunctions_1_0_DeprecatedBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_0_DeprecatedBackend *
    QOpenGLFunctions_2_1::d_1_0_Deprecated'.
    """
    #  reads the data member QOpenGLFunctions_1_0_DeprecatedBackend *
    #      QOpenGLFunctions_2_1::d_1_0_Deprecated
    address = self.uglySide.call(
        'ritual_get_20QOpenGLFunctions_2_116d_1_0_Deprecated',
    )
    from . import QOpenGLFunctions_1_0_DeprecatedBackend
    return QOpenGLFunctions_1_0_DeprecatedBackend._cuteAt(address)

  @d_1_1_Deprecated.GET
  def _getD_1_1_Deprecated(
      self,
  ) -> Optional[QOpenGLFunctions_1_1_DeprecatedBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_1_DeprecatedBackend *
    QOpenGLFunctions_2_1::d_1_1_Deprecated'.
    """
    #  reads the data member QOpenGLFunctions_1_1_DeprecatedBackend *
    #      QOpenGLFunctions_2_1::d_1_1_Deprecated
    address = self.uglySide.call(
        'ritual_get_20QOpenGLFunctions_2_116d_1_1_Deprecated',
    )
    from . import QOpenGLFunctions_1_1_DeprecatedBackend
    return QOpenGLFunctions_1_1_DeprecatedBackend._cuteAt(address)

  @d_1_2_Deprecated.GET
  def _getD_1_2_Deprecated(
      self,
  ) -> Optional[QOpenGLFunctions_1_2_DeprecatedBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_2_DeprecatedBackend *
    QOpenGLFunctions_2_1::d_1_2_Deprecated'.
    """
    #  reads the data member QOpenGLFunctions_1_2_DeprecatedBackend *
    #      QOpenGLFunctions_2_1::d_1_2_Deprecated
    address = self.uglySide.call(
        'ritual_get_20QOpenGLFunctions_2_116d_1_2_Deprecated',
    )
    from . import QOpenGLFunctions_1_2_DeprecatedBackend
    return QOpenGLFunctions_1_2_DeprecatedBackend._cuteAt(address)

  @d_1_3_Deprecated.GET
  def _getD_1_3_Deprecated(
      self,
  ) -> Optional[QOpenGLFunctions_1_3_DeprecatedBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_3_DeprecatedBackend *
    QOpenGLFunctions_2_1::d_1_3_Deprecated'.
    """
    #  reads the data member QOpenGLFunctions_1_3_DeprecatedBackend *
    #      QOpenGLFunctions_2_1::d_1_3_Deprecated
    address = self.uglySide.call(
        'ritual_get_20QOpenGLFunctions_2_116d_1_3_Deprecated',
    )
    from . import QOpenGLFunctions_1_3_DeprecatedBackend
    return QOpenGLFunctions_1_3_DeprecatedBackend._cuteAt(address)

  @d_1_4_Deprecated.GET
  def _getD_1_4_Deprecated(
      self,
  ) -> Optional[QOpenGLFunctions_1_4_DeprecatedBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_4_DeprecatedBackend *
    QOpenGLFunctions_2_1::d_1_4_Deprecated'.
    """
    #  reads the data member QOpenGLFunctions_1_4_DeprecatedBackend *
    #      QOpenGLFunctions_2_1::d_1_4_Deprecated
    address = self.uglySide.call(
        'ritual_get_20QOpenGLFunctions_2_116d_1_4_Deprecated',
    )
    from . import QOpenGLFunctions_1_4_DeprecatedBackend
    return QOpenGLFunctions_1_4_DeprecatedBackend._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_1_0_Core.SET
  def _setD_1_0_Core(self, value: QOpenGLFunctions_1_0_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_0_CoreBackend *
    QOpenGLFunctions_2_1::d_1_0_Core'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_0_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_0_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_0_Core', value, QOpenGLFunctions_1_0_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_0_CoreBackend *
    #      QOpenGLFunctions_2_1::d_1_0_Core
    self.uglySide.call(
        'ritual_set_20QOpenGLFunctions_2_110d_1_0_Core',
        self._addressOf(value),
    )

  @d_1_1_Core.SET
  def _setD_1_1_Core(self, value: QOpenGLFunctions_1_1_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_1_CoreBackend *
    QOpenGLFunctions_2_1::d_1_1_Core'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_1_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_1_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_1_Core', value, QOpenGLFunctions_1_1_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_1_CoreBackend *
    #      QOpenGLFunctions_2_1::d_1_1_Core
    self.uglySide.call(
        'ritual_set_20QOpenGLFunctions_2_110d_1_1_Core',
        self._addressOf(value),
    )

  @d_1_2_Core.SET
  def _setD_1_2_Core(self, value: QOpenGLFunctions_1_2_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_2_CoreBackend *
    QOpenGLFunctions_2_1::d_1_2_Core'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_2_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_2_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_2_Core', value, QOpenGLFunctions_1_2_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_2_CoreBackend *
    #      QOpenGLFunctions_2_1::d_1_2_Core
    self.uglySide.call(
        'ritual_set_20QOpenGLFunctions_2_110d_1_2_Core',
        self._addressOf(value),
    )

  @d_1_3_Core.SET
  def _setD_1_3_Core(self, value: QOpenGLFunctions_1_3_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_3_CoreBackend *
    QOpenGLFunctions_2_1::d_1_3_Core'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_3_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_3_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_3_Core', value, QOpenGLFunctions_1_3_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_3_CoreBackend *
    #      QOpenGLFunctions_2_1::d_1_3_Core
    self.uglySide.call(
        'ritual_set_20QOpenGLFunctions_2_110d_1_3_Core',
        self._addressOf(value),
    )

  @d_1_4_Core.SET
  def _setD_1_4_Core(self, value: QOpenGLFunctions_1_4_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_4_CoreBackend *
    QOpenGLFunctions_2_1::d_1_4_Core'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_4_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_4_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_4_Core', value, QOpenGLFunctions_1_4_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_4_CoreBackend *
    #      QOpenGLFunctions_2_1::d_1_4_Core
    self.uglySide.call(
        'ritual_set_20QOpenGLFunctions_2_110d_1_4_Core',
        self._addressOf(value),
    )

  @d_1_5_Core.SET
  def _setD_1_5_Core(self, value: QOpenGLFunctions_1_5_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_5_CoreBackend *
    QOpenGLFunctions_2_1::d_1_5_Core'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_5_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_5_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_5_Core', value, QOpenGLFunctions_1_5_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_5_CoreBackend *
    #      QOpenGLFunctions_2_1::d_1_5_Core
    self.uglySide.call(
        'ritual_set_20QOpenGLFunctions_2_110d_1_5_Core',
        self._addressOf(value),
    )

  @d_2_0_Core.SET
  def _setD_2_0_Core(self, value: QOpenGLFunctions_2_0_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_2_0_CoreBackend *
    QOpenGLFunctions_2_1::d_2_0_Core'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_2_0_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_2_0_CoreBackend, NoneType)):
      raise TypeException(
          'd_2_0_Core', value, QOpenGLFunctions_2_0_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_2_0_CoreBackend *
    #      QOpenGLFunctions_2_1::d_2_0_Core
    self.uglySide.call(
        'ritual_set_20QOpenGLFunctions_2_110d_2_0_Core',
        self._addressOf(value),
    )

  @d_2_1_Core.SET
  def _setD_2_1_Core(self, value: QOpenGLFunctions_2_1_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_2_1_CoreBackend *
    QOpenGLFunctions_2_1::d_2_1_Core'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_2_1_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_2_1_CoreBackend, NoneType)):
      raise TypeException(
          'd_2_1_Core', value, QOpenGLFunctions_2_1_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_2_1_CoreBackend *
    #      QOpenGLFunctions_2_1::d_2_1_Core
    self.uglySide.call(
        'ritual_set_20QOpenGLFunctions_2_110d_2_1_Core',
        self._addressOf(value),
    )

  @d_1_0_Deprecated.SET
  def _setD_1_0_Deprecated(
      self,
      value: QOpenGLFunctions_1_0_DeprecatedBackend,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_0_DeprecatedBackend *
    QOpenGLFunctions_2_1::d_1_0_Deprecated'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_0_DeprecatedBackend
    if not isinstance(value, (QOpenGLFunctions_1_0_DeprecatedBackend, NoneType)):
      raise TypeException(
          'd_1_0_Deprecated', value, QOpenGLFunctions_1_0_DeprecatedBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_0_DeprecatedBackend *
    #      QOpenGLFunctions_2_1::d_1_0_Deprecated
    self.uglySide.call(
        'ritual_set_20QOpenGLFunctions_2_116d_1_0_Deprecated',
        self._addressOf(value),
    )

  @d_1_1_Deprecated.SET
  def _setD_1_1_Deprecated(
      self,
      value: QOpenGLFunctions_1_1_DeprecatedBackend,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_1_DeprecatedBackend *
    QOpenGLFunctions_2_1::d_1_1_Deprecated'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_1_DeprecatedBackend
    if not isinstance(value, (QOpenGLFunctions_1_1_DeprecatedBackend, NoneType)):
      raise TypeException(
          'd_1_1_Deprecated', value, QOpenGLFunctions_1_1_DeprecatedBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_1_DeprecatedBackend *
    #      QOpenGLFunctions_2_1::d_1_1_Deprecated
    self.uglySide.call(
        'ritual_set_20QOpenGLFunctions_2_116d_1_1_Deprecated',
        self._addressOf(value),
    )

  @d_1_2_Deprecated.SET
  def _setD_1_2_Deprecated(
      self,
      value: QOpenGLFunctions_1_2_DeprecatedBackend,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_2_DeprecatedBackend *
    QOpenGLFunctions_2_1::d_1_2_Deprecated'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_2_DeprecatedBackend
    if not isinstance(value, (QOpenGLFunctions_1_2_DeprecatedBackend, NoneType)):
      raise TypeException(
          'd_1_2_Deprecated', value, QOpenGLFunctions_1_2_DeprecatedBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_2_DeprecatedBackend *
    #      QOpenGLFunctions_2_1::d_1_2_Deprecated
    self.uglySide.call(
        'ritual_set_20QOpenGLFunctions_2_116d_1_2_Deprecated',
        self._addressOf(value),
    )

  @d_1_3_Deprecated.SET
  def _setD_1_3_Deprecated(
      self,
      value: QOpenGLFunctions_1_3_DeprecatedBackend,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_3_DeprecatedBackend *
    QOpenGLFunctions_2_1::d_1_3_Deprecated'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_3_DeprecatedBackend
    if not isinstance(value, (QOpenGLFunctions_1_3_DeprecatedBackend, NoneType)):
      raise TypeException(
          'd_1_3_Deprecated', value, QOpenGLFunctions_1_3_DeprecatedBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_3_DeprecatedBackend *
    #      QOpenGLFunctions_2_1::d_1_3_Deprecated
    self.uglySide.call(
        'ritual_set_20QOpenGLFunctions_2_116d_1_3_Deprecated',
        self._addressOf(value),
    )

  @d_1_4_Deprecated.SET
  def _setD_1_4_Deprecated(
      self,
      value: QOpenGLFunctions_1_4_DeprecatedBackend,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_4_DeprecatedBackend *
    QOpenGLFunctions_2_1::d_1_4_Deprecated'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_4_DeprecatedBackend
    if not isinstance(value, (QOpenGLFunctions_1_4_DeprecatedBackend, NoneType)):
      raise TypeException(
          'd_1_4_Deprecated', value, QOpenGLFunctions_1_4_DeprecatedBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_4_DeprecatedBackend *
    #      QOpenGLFunctions_2_1::d_1_4_Deprecated
    self.uglySide.call(
        'ritual_set_20QOpenGLFunctions_2_116d_1_4_Deprecated',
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
    'QOpenGLFunctions_2_1::QOpenGLFunctions_2_1()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#QOpenGLFunctions_2_1
    """
    #  QOpenGLFunctions_2_1::QOpenGLFunctions_2_1()
    self._noteCreation(QOpenGLFunctions_2_1, lambda: Rituals.call(
        'ritual_ZN20QOpenGLFunctions_2_1C1Ev',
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
    Calls Qt's 'bool QOpenGLFunctions_2_1::initializeOpenGLFunctions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html
    """
    #  bool QOpenGLFunctions_2_1::initializeOpenGLFunctions()
    ritual = 'ritual_ZN20QOpenGLFunctions_2_125initializeOpenGLFunctionsEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QOpenGLFunctions_2_125initializeOpenGLFunctionsEv')
    return self.uglySide.call(ritual)

  @overload(int, int, int, int)
  def glViewport(self, x: int, y: int, width: int, height: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glViewport(GLint x, GLint y,
    GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glViewport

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
    #  void QOpenGLFunctions_2_1::glViewport(GLint x, GLint y, GLsizei width,
    #      GLsizei height)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glViewportEiiii',
        x, y, width, height,
    )

  @overload(float, float)
  def glDepthRange(self, nearVal: float, farVal: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glDepthRange(GLdouble nearVal,
    GLdouble farVal)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glDepthRange

    Parameters
    ----------

    nearVal : float
      Passed on as it is.

    farVal : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glDepthRange(GLdouble nearVal, GLdouble
    #      farVal)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glDepthRangeEdd', nearVal, farVal,
    )

  @overload(int)
  def glIsEnabled(self, cap: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_2_1::glIsEnabled(GLenum cap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glIsEnabled

    Parameters
    ----------

    cap : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_2_1::glIsEnabled(GLenum cap)
    return self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glIsEnabledEj', cap,
    )

  @overload(int, int, int)
  def glGetTexLevelParameteriv(
      self,
      target: int,
      level: int,
      pname: int,
  ) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetTexLevelParameteriv(GLenum
    target, GLint level, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetTexLevelParameteriv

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
    #  void QOpenGLFunctions_2_1::glGetTexLevelParameteriv(GLenum target,
    #      GLint level, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_124glGetTexLevelParameterivEjijPi',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetTexLevelParameterfv(GLenum
    target, GLint level, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetTexLevelParameterfv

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
    #  void QOpenGLFunctions_2_1::glGetTexLevelParameterfv(GLenum target,
    #      GLint level, GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_124glGetTexLevelParameterfvEjijPf',
        target, level, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetTexParameteriv(GLenum target,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetTexParameteriv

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
    #  void QOpenGLFunctions_2_1::glGetTexParameteriv(GLenum target, GLenum
    #      pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_119glGetTexParameterivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexParameterfv(self, target: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetTexParameterfv(GLenum target,
    GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetTexParameterfv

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
    #  void QOpenGLFunctions_2_1::glGetTexParameterfv(GLenum target, GLenum
    #      pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_119glGetTexParameterfvEjjPf',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glGetIntegerv(self, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetIntegerv(GLenum pname, GLint
    *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetIntegerv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_2_1::glGetIntegerv(GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glGetIntegervEjPi',
        pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glGetFloatv(self, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetFloatv(GLenum pname, GLfloat
    *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetFloatv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_2_1::glGetFloatv(GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glGetFloatvEjPf',
        pname, ctypes.addressof(params),
    )
    return params.value

  def glGetError(self) -> int:
    """
    Calls Qt's 'GLenum QOpenGLFunctions_2_1::glGetError()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetError
    """
    #  GLenum QOpenGLFunctions_2_1::glGetError()
    return self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glGetErrorEv',
    )

  @overload(int)
  def glGetDoublev(self, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetDoublev(GLenum pname,
    GLdouble *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetDoublev

    Parameters
    ----------

    pname : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_2_1::glGetDoublev(GLenum pname, GLdouble
    #      *params)
    params = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glGetDoublevEjPd',
        pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glGetBooleanv(self, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetBooleanv(GLenum pname,
    GLboolean *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetBooleanv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_2_1::glGetBooleanv(GLenum pname, GLboolean
    #      *params)
    params = ctypes.c_ubyte()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glGetBooleanvEjPh',
        pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glReadBuffer(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glReadBuffer(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glReadBuffer

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glReadBuffer(GLenum mode)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glReadBufferEj', mode,
    )

  @overload(int, int)
  def glPixelStorei(self, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glPixelStorei(GLenum pname, GLint
    param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glPixelStorei

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glPixelStorei(GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glPixelStoreiEji', pname, param,
    )

  @overload(int, float)
  def glPixelStoref(self, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glPixelStoref(GLenum pname,
    GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glPixelStoref

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glPixelStoref(GLenum pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glPixelStorefEjf', pname, param,
    )

  @overload(int)
  def glDepthFunc(self, func: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glDepthFunc(GLenum func)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glDepthFunc

    Parameters
    ----------

    func : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glDepthFunc(GLenum func)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glDepthFuncEj', func,
    )

  @overload(int, int, int)
  def glStencilOp(self, fail: int, zfail: int, zpass: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glStencilOp(GLenum fail, GLenum
    zfail, GLenum zpass)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glStencilOp

    Parameters
    ----------

    fail : int
      Passed on as it is.

    zfail : int
      Passed on as it is.

    zpass : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glStencilOp(GLenum fail, GLenum zfail,
    #      GLenum zpass)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glStencilOpEjjj',
        fail, zfail, zpass,
    )

  @overload(int, int, int)
  def glStencilFunc(self, func: int, ref: int, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glStencilFunc(GLenum func, GLint
    ref, GLuint mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glStencilFunc

    Parameters
    ----------

    func : int
      Passed on as it is.

    ref : int
      Passed on as it is.

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glStencilFunc(GLenum func, GLint ref,
    #      GLuint mask)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glStencilFuncEjij',
        func, ref, mask,
    )

  @overload(int)
  def glLogicOp(self, opcode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glLogicOp(GLenum opcode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glLogicOp

    Parameters
    ----------

    opcode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glLogicOp(GLenum opcode)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_19glLogicOpEj', opcode)

  @overload(int, int)
  def glBlendFunc(self, sfactor: int, dfactor: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glBlendFunc(GLenum sfactor, GLenum
    dfactor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glBlendFunc

    Parameters
    ----------

    sfactor : int
      Passed on as it is.

    dfactor : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glBlendFunc(GLenum sfactor, GLenum dfactor)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glBlendFuncEjj', sfactor, dfactor,
    )

  def glFlush(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glFlush()'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glFlush
    """
    #  void QOpenGLFunctions_2_1::glFlush()
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_17glFlushEv')

  def glFinish(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glFinish()'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glFinish
    """
    #  void QOpenGLFunctions_2_1::glFinish()
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_18glFinishEv')

  @overload(int)
  def glEnable(self, cap: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glEnable(GLenum cap)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glEnable

    Parameters
    ----------

    cap : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glEnable(GLenum cap)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_18glEnableEj', cap)

  @overload(int)
  def glDisable(self, cap: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glDisable(GLenum cap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glDisable

    Parameters
    ----------

    cap : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glDisable(GLenum cap)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_19glDisableEj', cap)

  @overload(int)
  def glDepthMask(self, flag: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glDepthMask(GLboolean flag)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glDepthMask

    Parameters
    ----------

    flag : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glDepthMask(GLboolean flag)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glDepthMaskEh', flag,
    )

  @overload(int, int, int, int)
  def glColorMask(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColorMask(GLboolean red,
    GLboolean green, GLboolean blue, GLboolean alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColorMask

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
    #  void QOpenGLFunctions_2_1::glColorMask(GLboolean red, GLboolean green,
    #      GLboolean blue, GLboolean alpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glColorMaskEhhhh',
        red, green, blue, alpha,
    )

  @overload(int)
  def glStencilMask(self, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glStencilMask(GLuint mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glStencilMask

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glStencilMask(GLuint mask)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glStencilMaskEj', mask,
    )

  @overload(float)
  def glClearDepth(self, depth: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glClearDepth(GLdouble depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glClearDepth

    Parameters
    ----------

    depth : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glClearDepth(GLdouble depth)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glClearDepthEd', depth,
    )

  @overload(int)
  def glClearStencil(self, s: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glClearStencil(GLint s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glClearStencil

    Parameters
    ----------

    s : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glClearStencil(GLint s)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glClearStencilEi', s,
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glClearColor(GLfloat red, GLfloat
    green, GLfloat blue, GLfloat alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glClearColor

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
    #  void QOpenGLFunctions_2_1::glClearColor(GLfloat red, GLfloat green,
    #      GLfloat blue, GLfloat alpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glClearColorEffff',
        red, green, blue, alpha,
    )

  @overload(int)
  def glClear(self, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glClear(GLbitfield mask)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glClear

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glClear(GLbitfield mask)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_17glClearEj', mask)

  @overload(int)
  def glDrawBuffer(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glDrawBuffer(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glDrawBuffer

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glDrawBuffer(GLenum mode)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glDrawBufferEj', mode,
    )

  @overload(int, int, list)
  def glTexParameteriv(self, target: int, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexParameteriv(GLenum target,
    GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexParameteriv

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
    #  void QOpenGLFunctions_2_1::glTexParameteriv(GLenum target, GLenum
    #      pname, const GLint *params)
    params = (ctypes.c_int * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_116glTexParameterivEjjPKi',
        target, pname, ctypes.addressof(params),
    )

  @overload(int, int, int)
  def glTexParameteri(self, target: int, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexParameteri(GLenum target,
    GLenum pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexParameteri

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glTexParameteri(GLenum target, GLenum
    #      pname, GLint param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_115glTexParameteriEjji',
        target, pname, param,
    )

  @overload(int, int, list)
  def glTexParameterfv(self, target: int, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexParameterfv(GLenum target,
    GLenum pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexParameterfv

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
    #  void QOpenGLFunctions_2_1::glTexParameterfv(GLenum target, GLenum
    #      pname, const GLfloat *params)
    params = (ctypes.c_float * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_116glTexParameterfvEjjPKf',
        target, pname, ctypes.addressof(params),
    )

  @overload(int, int, float)
  def glTexParameterf(self, target: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexParameterf(GLenum target,
    GLenum pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexParameterf

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glTexParameterf(GLenum target, GLenum
    #      pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_115glTexParameterfEjjf',
        target, pname, param,
    )

  @overload(int, int, int, int)
  def glScissor(self, x: int, y: int, width: int, height: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glScissor(GLint x, GLint y,
    GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glScissor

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
    #  void QOpenGLFunctions_2_1::glScissor(GLint x, GLint y, GLsizei width,
    #      GLsizei height)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glScissorEiiii',
        x, y, width, height,
    )

  @overload(int, int)
  def glPolygonMode(self, face: int, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glPolygonMode(GLenum face, GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glPolygonMode

    Parameters
    ----------

    face : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glPolygonMode(GLenum face, GLenum mode)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glPolygonModeEjj', face, mode,
    )

  @overload(float)
  def glPointSize(self, size: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glPointSize(GLfloat size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glPointSize

    Parameters
    ----------

    size : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glPointSize(GLfloat size)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glPointSizeEf', size,
    )

  @overload(float)
  def glLineWidth(self, width: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glLineWidth(GLfloat width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glLineWidth

    Parameters
    ----------

    width : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glLineWidth(GLfloat width)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glLineWidthEf', width,
    )

  @overload(int, int)
  def glHint(self, target: int, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glHint(GLenum target, GLenum
    mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glHint

    Parameters
    ----------

    target : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glHint(GLenum target, GLenum mode)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_16glHintEjj', target, mode,
    )

  @overload(int)
  def glFrontFace(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glFrontFace(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glFrontFace

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glFrontFace(GLenum mode)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glFrontFaceEj', mode,
    )

  @overload(int)
  def glCullFace(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glCullFace(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glCullFace

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glCullFace(GLenum mode)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_110glCullFaceEj', mode)

  @overload(list)
  def glIndexubv(self, c: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glIndexubv(const GLubyte *c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glIndexubv

    Parameters
    ----------

    c : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glIndexubv(const GLubyte *c)
    c = (ctypes.c_ubyte * len(c))(*c)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glIndexubvEPKh',
        ctypes.addressof(c),
    )

  @overload(int)
  def glIndexub(self, c: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glIndexub(GLubyte c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glIndexub

    Parameters
    ----------

    c : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glIndexub(GLubyte c)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_19glIndexubEh', c)

  @overload(int)
  def glIsTexture(self, texture: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_2_1::glIsTexture(GLuint texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glIsTexture

    Parameters
    ----------

    texture : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_2_1::glIsTexture(GLuint texture)
    return self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glIsTextureEj', texture,
    )

  @overload(int)
  def glGenTextures(self, n: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGenTextures(GLsizei n, GLuint
    *textures)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGenTextures

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'textures', in that order.
    """
    #  void QOpenGLFunctions_2_1::glGenTextures(GLsizei n, GLuint *textures)
    textures = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glGenTexturesEiPj',
        n, ctypes.addressof(textures),
    )
    return textures.value

  @overload(int, list)
  def glDeleteTextures(self, n: int, textures: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glDeleteTextures(GLsizei n, const
    GLuint *textures)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glDeleteTextures

    Parameters
    ----------

    n : int
      Passed on as it is.

    textures : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glDeleteTextures(GLsizei n, const GLuint
    #      *textures)
    textures = (ctypes.c_uint * len(textures))(*textures)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_116glDeleteTexturesEiPKj',
        n, ctypes.addressof(textures),
    )

  @overload(int, int)
  def glBindTexture(self, target: int, texture: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glBindTexture(GLenum target,
    GLuint texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glBindTexture

    Parameters
    ----------

    target : int
      Passed on as it is.

    texture : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glBindTexture(GLenum target, GLuint
    #      texture)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glBindTextureEjj', target, texture,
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glCopyTexSubImage2D(GLenum target,
    GLint level, GLint xoffset, GLint yoffset, GLint x, GLint y, GLsizei
    width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glCopyTexSubImage2D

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
    #  void QOpenGLFunctions_2_1::glCopyTexSubImage2D(GLenum target, GLint
    #      level, GLint xoffset, GLint yoffset, GLint x, GLint y, GLsizei
    #      width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_119glCopyTexSubImage2DEjiiiiiii',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glCopyTexSubImage1D(GLenum target,
    GLint level, GLint xoffset, GLint x, GLint y, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glCopyTexSubImage1D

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
    #  void QOpenGLFunctions_2_1::glCopyTexSubImage1D(GLenum target, GLint
    #      level, GLint xoffset, GLint x, GLint y, GLsizei width)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_119glCopyTexSubImage1DEjiiiii',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glCopyTexImage2D(GLenum target,
    GLint level, GLenum internalformat, GLint x, GLint y, GLsizei width,
    GLsizei height, GLint border)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glCopyTexImage2D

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
    #  void QOpenGLFunctions_2_1::glCopyTexImage2D(GLenum target, GLint
    #      level, GLenum internalformat, GLint x, GLint y, GLsizei width,
    #      GLsizei height, GLint border)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_116glCopyTexImage2DEjijiiiii',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glCopyTexImage1D(GLenum target,
    GLint level, GLenum internalformat, GLint x, GLint y, GLsizei width,
    GLint border)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glCopyTexImage1D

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
    #  void QOpenGLFunctions_2_1::glCopyTexImage1D(GLenum target, GLint
    #      level, GLenum internalformat, GLint x, GLint y, GLsizei width,
    #      GLint border)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_116glCopyTexImage1DEjijiiii',
        target, level, internalformat, x, y, width, border,
    )

  @overload(float, float)
  def glPolygonOffset(self, factor: float, units: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glPolygonOffset(GLfloat factor,
    GLfloat units)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glPolygonOffset

    Parameters
    ----------

    factor : float
      Passed on as it is.

    units : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glPolygonOffset(GLfloat factor, GLfloat
    #      units)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_115glPolygonOffsetEff', factor, units,
    )

  @overload(int, int, int)
  def glDrawArrays(self, mode: int, first: int, count: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glDrawArrays(GLenum mode, GLint
    first, GLsizei count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glDrawArrays

    Parameters
    ----------

    mode : int
      Passed on as it is.

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glDrawArrays(GLenum mode, GLint first,
    #      GLsizei count)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glDrawArraysEjii',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glCopyTexSubImage3D(GLenum target,
    GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLint x, GLint
    y, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glCopyTexSubImage3D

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
    #  void QOpenGLFunctions_2_1::glCopyTexSubImage3D(GLenum target, GLint
    #      level, GLint xoffset, GLint yoffset, GLint zoffset, GLint x, GLint
    #      y, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_119glCopyTexSubImage3DEjiiiiiiii',
        target, level, xoffset, yoffset, zoffset, x, y, width, height,
    )

  @overload(int)
  def glBlendEquation(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glBlendEquation(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glBlendEquation

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glBlendEquation(GLenum mode)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_115glBlendEquationEj', mode,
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glBlendColor(GLfloat red, GLfloat
    green, GLfloat blue, GLfloat alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glBlendColor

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
    #  void QOpenGLFunctions_2_1::glBlendColor(GLfloat red, GLfloat green,
    #      GLfloat blue, GLfloat alpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glBlendColorEffff',
        red, green, blue, alpha,
    )

  @overload(float, int)
  def glSampleCoverage(self, value: float, invert: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glSampleCoverage(GLfloat value,
    GLboolean invert)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glSampleCoverage

    Parameters
    ----------

    value : float
      Passed on as it is.

    invert : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glSampleCoverage(GLfloat value, GLboolean
    #      invert)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_116glSampleCoverageEfh',
        value, invert,
    )

  @overload(int)
  def glActiveTexture(self, texture: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glActiveTexture(GLenum texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glActiveTexture

    Parameters
    ----------

    texture : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glActiveTexture(GLenum texture)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_115glActiveTextureEj', texture,
    )

  @overload(int, list)
  def glPointParameteriv(self, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glPointParameteriv(GLenum pname,
    const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glPointParameteriv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glPointParameteriv(GLenum pname, const
    #      GLint *params)
    params = (ctypes.c_int * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glPointParameterivEjPKi',
        pname, ctypes.addressof(params),
    )

  @overload(int, int)
  def glPointParameteri(self, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glPointParameteri(GLenum pname,
    GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glPointParameteri

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glPointParameteri(GLenum pname, GLint
    #      param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glPointParameteriEji',
        pname, param,
    )

  @overload(int, list)
  def glPointParameterfv(self, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glPointParameterfv(GLenum pname,
    const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glPointParameterfv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glPointParameterfv(GLenum pname, const
    #      GLfloat *params)
    params = (ctypes.c_float * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glPointParameterfvEjPKf',
        pname, ctypes.addressof(params),
    )

  @overload(int, float)
  def glPointParameterf(self, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glPointParameterf(GLenum pname,
    GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glPointParameterf

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glPointParameterf(GLenum pname, GLfloat
    #      param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glPointParameterfEjf',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiDrawArrays(GLenum mode,
    const GLint *first, const GLsizei *count, GLsizei drawcount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiDrawArrays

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
    #  void QOpenGLFunctions_2_1::glMultiDrawArrays(GLenum mode, const GLint
    #      *first, const GLsizei *count, GLsizei drawcount)
    first = (ctypes.c_int * len(first))(*first)
    count = (ctypes.c_int * len(count))(*count)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glMultiDrawArraysEjPKiS1_i',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glBlendFuncSeparate(GLenum
    sfactorRGB, GLenum dfactorRGB, GLenum sfactorAlpha, GLenum
    dfactorAlpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glBlendFuncSeparate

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
    #  void QOpenGLFunctions_2_1::glBlendFuncSeparate(GLenum sfactorRGB,
    #      GLenum dfactorRGB, GLenum sfactorAlpha, GLenum dfactorAlpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_119glBlendFuncSeparateEjjjj',
        sfactorRGB, dfactorRGB, sfactorAlpha, dfactorAlpha,
    )

  @overload(int, int)
  def glGetBufferParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetBufferParameteriv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetBufferParameteriv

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
    #  void QOpenGLFunctions_2_1::glGetBufferParameteriv(GLenum target,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_122glGetBufferParameterivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glUnmapBuffer(self, target: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_2_1::glUnmapBuffer(GLenum
    target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUnmapBuffer

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_2_1::glUnmapBuffer(GLenum target)
    return self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glUnmapBufferEj', target,
    )

  @overload(int)
  def glIsBuffer(self, buffer: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_2_1::glIsBuffer(GLuint buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glIsBuffer

    Parameters
    ----------

    buffer : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_2_1::glIsBuffer(GLuint buffer)
    return self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glIsBufferEj', buffer,
    )

  @overload(int)
  def glGenBuffers(self, n: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGenBuffers(GLsizei n, GLuint
    *buffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGenBuffers

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'buffers', in that order.
    """
    #  void QOpenGLFunctions_2_1::glGenBuffers(GLsizei n, GLuint *buffers)
    buffers = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glGenBuffersEiPj',
        n, ctypes.addressof(buffers),
    )
    return buffers.value

  @overload(int, list)
  def glDeleteBuffers(self, n: int, buffers: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glDeleteBuffers(GLsizei n, const
    GLuint *buffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glDeleteBuffers

    Parameters
    ----------

    n : int
      Passed on as it is.

    buffers : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glDeleteBuffers(GLsizei n, const GLuint
    #      *buffers)
    buffers = (ctypes.c_uint * len(buffers))(*buffers)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_115glDeleteBuffersEiPKj',
        n, ctypes.addressof(buffers),
    )

  @overload(int, int)
  def glBindBuffer(self, target: int, buffer: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glBindBuffer(GLenum target, GLuint
    buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glBindBuffer

    Parameters
    ----------

    target : int
      Passed on as it is.

    buffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glBindBuffer(GLenum target, GLuint buffer)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glBindBufferEjj', target, buffer,
    )

  @overload(int, int)
  def glGetQueryObjectuiv(self, id: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetQueryObjectuiv(GLuint id,
    GLenum pname, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetQueryObjectuiv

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
    #  void QOpenGLFunctions_2_1::glGetQueryObjectuiv(GLuint id, GLenum
    #      pname, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_119glGetQueryObjectuivEjjPj',
        id, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetQueryObjectiv(self, id: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetQueryObjectiv(GLuint id,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetQueryObjectiv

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
    #  void QOpenGLFunctions_2_1::glGetQueryObjectiv(GLuint id, GLenum pname,
    #      GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glGetQueryObjectivEjjPi',
        id, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetQueryiv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetQueryiv(GLenum target, GLenum
    pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetQueryiv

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
    #  void QOpenGLFunctions_2_1::glGetQueryiv(GLenum target, GLenum pname,
    #      GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glGetQueryivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glEndQuery(self, target: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glEndQuery(GLenum target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glEndQuery

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glEndQuery(GLenum target)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glEndQueryEj', target,
    )

  @overload(int, int)
  def glBeginQuery(self, target: int, id: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glBeginQuery(GLenum target, GLuint
    id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glBeginQuery

    Parameters
    ----------

    target : int
      Passed on as it is.

    id : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glBeginQuery(GLenum target, GLuint id)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glBeginQueryEjj', target, id,
    )

  @overload(int)
  def glIsQuery(self, id: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_2_1::glIsQuery(GLuint id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glIsQuery

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_2_1::glIsQuery(GLuint id)
    return self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glIsQueryEj', id,
    )

  @overload(int, list)
  def glDeleteQueries(self, n: int, ids: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glDeleteQueries(GLsizei n, const
    GLuint *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glDeleteQueries

    Parameters
    ----------

    n : int
      Passed on as it is.

    ids : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glDeleteQueries(GLsizei n, const GLuint
    #      *ids)
    ids = (ctypes.c_uint * len(ids))(*ids)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_115glDeleteQueriesEiPKj',
        n, ctypes.addressof(ids),
    )

  @overload(int)
  def glGenQueries(self, n: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGenQueries(GLsizei n, GLuint
    *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGenQueries

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'ids', in that order.
    """
    #  void QOpenGLFunctions_2_1::glGenQueries(GLsizei n, GLuint *ids)
    ids = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glGenQueriesEiPj',
        n, ctypes.addressof(ids),
    )
    return ids.value

  @overload(int)
  def glValidateProgram(self, program: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glValidateProgram(GLuint
    program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glValidateProgram

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glValidateProgram(GLuint program)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glValidateProgramEj', program,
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glUniformMatrix4fv(GLint location,
    GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUniformMatrix4fv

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
    #  void QOpenGLFunctions_2_1::glUniformMatrix4fv(GLint location, GLsizei
    #      count, GLboolean transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glUniformMatrix4fvEiihPKf',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glUniformMatrix3fv(GLint location,
    GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUniformMatrix3fv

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
    #  void QOpenGLFunctions_2_1::glUniformMatrix3fv(GLint location, GLsizei
    #      count, GLboolean transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glUniformMatrix3fvEiihPKf',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glUniformMatrix2fv(GLint location,
    GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUniformMatrix2fv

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
    #  void QOpenGLFunctions_2_1::glUniformMatrix2fv(GLint location, GLsizei
    #      count, GLboolean transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glUniformMatrix2fvEiihPKf',
        location, count, transpose, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform4iv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glUniform4iv(GLint location,
    GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUniform4iv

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
    #  void QOpenGLFunctions_2_1::glUniform4iv(GLint location, GLsizei count,
    #      const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glUniform4ivEiiPKi',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform3iv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glUniform3iv(GLint location,
    GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUniform3iv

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
    #  void QOpenGLFunctions_2_1::glUniform3iv(GLint location, GLsizei count,
    #      const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glUniform3ivEiiPKi',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform2iv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glUniform2iv(GLint location,
    GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUniform2iv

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
    #  void QOpenGLFunctions_2_1::glUniform2iv(GLint location, GLsizei count,
    #      const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glUniform2ivEiiPKi',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform1iv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glUniform1iv(GLint location,
    GLsizei count, const GLint *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUniform1iv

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
    #  void QOpenGLFunctions_2_1::glUniform1iv(GLint location, GLsizei count,
    #      const GLint *value)
    value = (ctypes.c_int * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glUniform1ivEiiPKi',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform4fv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glUniform4fv(GLint location,
    GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUniform4fv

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
    #  void QOpenGLFunctions_2_1::glUniform4fv(GLint location, GLsizei count,
    #      const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glUniform4fvEiiPKf',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform3fv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glUniform3fv(GLint location,
    GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUniform3fv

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
    #  void QOpenGLFunctions_2_1::glUniform3fv(GLint location, GLsizei count,
    #      const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glUniform3fvEiiPKf',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform2fv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glUniform2fv(GLint location,
    GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUniform2fv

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
    #  void QOpenGLFunctions_2_1::glUniform2fv(GLint location, GLsizei count,
    #      const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glUniform2fvEiiPKf',
        location, count, ctypes.addressof(value),
    )

  @overload(int, int, list)
  def glUniform1fv(self, location: int, count: int, value: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glUniform1fv(GLint location,
    GLsizei count, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUniform1fv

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
    #  void QOpenGLFunctions_2_1::glUniform1fv(GLint location, GLsizei count,
    #      const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glUniform1fvEiiPKf',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glUniform4i(GLint location, GLint
    v0, GLint v1, GLint v2, GLint v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUniform4i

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
    #  void QOpenGLFunctions_2_1::glUniform4i(GLint location, GLint v0, GLint
    #      v1, GLint v2, GLint v3)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glUniform4iEiiiii',
        location, v0, v1, v2, v3,
    )

  @overload(int, int, int, int)
  def glUniform3i(self, location: int, v0: int, v1: int, v2: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glUniform3i(GLint location, GLint
    v0, GLint v1, GLint v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUniform3i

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
    #  void QOpenGLFunctions_2_1::glUniform3i(GLint location, GLint v0, GLint
    #      v1, GLint v2)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glUniform3iEiiii',
        location, v0, v1, v2,
    )

  @overload(int, int, int)
  def glUniform2i(self, location: int, v0: int, v1: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glUniform2i(GLint location, GLint
    v0, GLint v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUniform2i

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.

    v1 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glUniform2i(GLint location, GLint v0, GLint
    #      v1)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glUniform2iEiii', location, v0, v1,
    )

  @overload(int, int)
  def glUniform1i(self, location: int, v0: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glUniform1i(GLint location, GLint
    v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUniform1i

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glUniform1i(GLint location, GLint v0)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glUniform1iEii', location, v0,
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glUniform4f(GLint location,
    GLfloat v0, GLfloat v1, GLfloat v2, GLfloat v3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUniform4f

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
    #  void QOpenGLFunctions_2_1::glUniform4f(GLint location, GLfloat v0,
    #      GLfloat v1, GLfloat v2, GLfloat v3)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glUniform4fEiffff',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glUniform3f(GLint location,
    GLfloat v0, GLfloat v1, GLfloat v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUniform3f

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
    #  void QOpenGLFunctions_2_1::glUniform3f(GLint location, GLfloat v0,
    #      GLfloat v1, GLfloat v2)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glUniform3fEifff',
        location, v0, v1, v2,
    )

  @overload(int, float, float)
  def glUniform2f(self, location: int, v0: float, v1: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glUniform2f(GLint location,
    GLfloat v0, GLfloat v1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUniform2f

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : float
      Passed on as it is.

    v1 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glUniform2f(GLint location, GLfloat v0,
    #      GLfloat v1)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glUniform2fEiff', location, v0, v1,
    )

  @overload(int, float)
  def glUniform1f(self, location: int, v0: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glUniform1f(GLint location,
    GLfloat v0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUniform1f

    Parameters
    ----------

    location : int
      Passed on as it is.

    v0 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glUniform1f(GLint location, GLfloat v0)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glUniform1fEif', location, v0,
    )

  @overload(int)
  def glUseProgram(self, program: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glUseProgram(GLuint program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUseProgram

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glUseProgram(GLuint program)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glUseProgramEj', program,
    )

  @overload(int)
  def glLinkProgram(self, program: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glLinkProgram(GLuint program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glLinkProgram

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glLinkProgram(GLuint program)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glLinkProgramEj', program,
    )

  @overload(int)
  def glIsShader(self, shader: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_2_1::glIsShader(GLuint shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glIsShader

    Parameters
    ----------

    shader : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_2_1::glIsShader(GLuint shader)
    return self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glIsShaderEj', shader,
    )

  @overload(int)
  def glIsProgram(self, program: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_2_1::glIsProgram(GLuint program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glIsProgram

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_2_1::glIsProgram(GLuint program)
    return self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glIsProgramEj', program,
    )

  @overload(int, int)
  def glGetVertexAttribiv(self, index: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetVertexAttribiv(GLuint index,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetVertexAttribiv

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
    #  void QOpenGLFunctions_2_1::glGetVertexAttribiv(GLuint index, GLenum
    #      pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_119glGetVertexAttribivEjjPi',
        index, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetVertexAttribfv(self, index: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetVertexAttribfv(GLuint index,
    GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetVertexAttribfv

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
    #  void QOpenGLFunctions_2_1::glGetVertexAttribfv(GLuint index, GLenum
    #      pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_119glGetVertexAttribfvEjjPf',
        index, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetVertexAttribdv(self, index: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetVertexAttribdv(GLuint index,
    GLenum pname, GLdouble *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetVertexAttribdv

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
    #  void QOpenGLFunctions_2_1::glGetVertexAttribdv(GLuint index, GLenum
    #      pname, GLdouble *params)
    params = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_119glGetVertexAttribdvEjjPd',
        index, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetUniformiv(self, program: int, location: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetUniformiv(GLuint program,
    GLint location, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetUniformiv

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
    #  void QOpenGLFunctions_2_1::glGetUniformiv(GLuint program, GLint
    #      location, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glGetUniformivEjiPi',
        program, location, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetUniformfv(self, program: int, location: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetUniformfv(GLuint program,
    GLint location, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetUniformfv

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
    #  void QOpenGLFunctions_2_1::glGetUniformfv(GLuint program, GLint
    #      location, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glGetUniformfvEjiPf',
        program, location, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetShaderiv(self, shader: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetShaderiv(GLuint shader,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetShaderiv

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
    #  void QOpenGLFunctions_2_1::glGetShaderiv(GLuint shader, GLenum pname,
    #      GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glGetShaderivEjjPi',
        shader, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetProgramiv(self, program: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetProgramiv(GLuint program,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetProgramiv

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
    #  void QOpenGLFunctions_2_1::glGetProgramiv(GLuint program, GLenum
    #      pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glGetProgramivEjjPi',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetAttachedShaders(GLuint
    program, GLsizei maxCount, GLsizei *count, GLuint *obj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetAttachedShaders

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
    #  void QOpenGLFunctions_2_1::glGetAttachedShaders(GLuint program,
    #      GLsizei maxCount, GLsizei *count, GLuint *obj)
    count = ctypes.c_int()
    obj = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_120glGetAttachedShadersEjiPiPj',
        program, maxCount, ctypes.addressof(count), ctypes.addressof(obj),
    )
    return count.value, obj.value

  @overload(int)
  def glEnableVertexAttribArray(self, index: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glEnableVertexAttribArray(GLuint
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glEnableVertexAttribArray(GLuint index)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_125glEnableVertexAttribArrayEj',
        index,
    )

  @overload(int)
  def glDisableVertexAttribArray(self, index: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glDisableVertexAttribArray(GLuint
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glDisableVertexAttribArray(GLuint index)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_126glDisableVertexAttribArrayEj',
        index,
    )

  @overload(int, int)
  def glDetachShader(self, program: int, shader: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glDetachShader(GLuint program,
    GLuint shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glDetachShader

    Parameters
    ----------

    program : int
      Passed on as it is.

    shader : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glDetachShader(GLuint program, GLuint
    #      shader)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glDetachShaderEjj',
        program, shader,
    )

  @overload(int)
  def glDeleteShader(self, shader: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glDeleteShader(GLuint shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glDeleteShader

    Parameters
    ----------

    shader : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glDeleteShader(GLuint shader)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glDeleteShaderEj', shader,
    )

  @overload(int)
  def glDeleteProgram(self, program: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glDeleteProgram(GLuint program)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glDeleteProgram

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glDeleteProgram(GLuint program)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_115glDeleteProgramEj', program,
    )

  @overload(int)
  def glCreateShader(self, type: int) -> int:
    """
    Calls Qt's 'GLuint QOpenGLFunctions_2_1::glCreateShader(GLenum type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glCreateShader

    Parameters
    ----------

    type : int
      Passed on as it is.
    """
    #  GLuint QOpenGLFunctions_2_1::glCreateShader(GLenum type)
    return self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glCreateShaderEj', type,
    )

  def glCreateProgram(self) -> int:
    """
    Calls Qt's 'GLuint QOpenGLFunctions_2_1::glCreateProgram()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glCreateProgram
    """
    #  GLuint QOpenGLFunctions_2_1::glCreateProgram()
    return self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_115glCreateProgramEv',
    )

  @overload(int)
  def glCompileShader(self, shader: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glCompileShader(GLuint shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glCompileShader

    Parameters
    ----------

    shader : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glCompileShader(GLuint shader)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_115glCompileShaderEj', shader,
    )

  @overload(int, int)
  def glAttachShader(self, program: int, shader: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glAttachShader(GLuint program,
    GLuint shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glAttachShader

    Parameters
    ----------

    program : int
      Passed on as it is.

    shader : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glAttachShader(GLuint program, GLuint
    #      shader)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glAttachShaderEjj',
        program, shader,
    )

  @overload(int, int)
  def glStencilMaskSeparate(self, face: int, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glStencilMaskSeparate(GLenum face,
    GLuint mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glStencilMaskSeparate

    Parameters
    ----------

    face : int
      Passed on as it is.

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glStencilMaskSeparate(GLenum face, GLuint
    #      mask)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_121glStencilMaskSeparateEjj',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glStencilFuncSeparate(GLenum face,
    GLenum func, GLint ref, GLuint mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glStencilFuncSeparate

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
    #  void QOpenGLFunctions_2_1::glStencilFuncSeparate(GLenum face, GLenum
    #      func, GLint ref, GLuint mask)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_121glStencilFuncSeparateEjjij',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glStencilOpSeparate(GLenum face,
    GLenum sfail, GLenum dpfail, GLenum dppass)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glStencilOpSeparate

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
    #  void QOpenGLFunctions_2_1::glStencilOpSeparate(GLenum face, GLenum
    #      sfail, GLenum dpfail, GLenum dppass)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_119glStencilOpSeparateEjjjj',
        face, sfail, dpfail, dppass,
    )

  @overload(int, list)
  def glDrawBuffers(self, n: int, bufs: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glDrawBuffers(GLsizei n, const
    GLenum *bufs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glDrawBuffers

    Parameters
    ----------

    n : int
      Passed on as it is.

    bufs : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glDrawBuffers(GLsizei n, const GLenum
    #      *bufs)
    bufs = (ctypes.c_uint * len(bufs))(*bufs)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glDrawBuffersEiPKj',
        n, ctypes.addressof(bufs),
    )

  @overload(int, int)
  def glBlendEquationSeparate(self, modeRGB: int, modeAlpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glBlendEquationSeparate(GLenum
    modeRGB, GLenum modeAlpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glBlendEquationSeparate

    Parameters
    ----------

    modeRGB : int
      Passed on as it is.

    modeAlpha : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glBlendEquationSeparate(GLenum modeRGB,
    #      GLenum modeAlpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_123glBlendEquationSeparateEjj',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glUniformMatrix4x3fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUniformMatrix4x3fv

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
    #  void QOpenGLFunctions_2_1::glUniformMatrix4x3fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_120glUniformMatrix4x3fvEiihPKf',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glUniformMatrix3x4fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUniformMatrix3x4fv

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
    #  void QOpenGLFunctions_2_1::glUniformMatrix3x4fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_120glUniformMatrix3x4fvEiihPKf',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glUniformMatrix4x2fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUniformMatrix4x2fv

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
    #  void QOpenGLFunctions_2_1::glUniformMatrix4x2fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_120glUniformMatrix4x2fvEiihPKf',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glUniformMatrix2x4fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUniformMatrix2x4fv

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
    #  void QOpenGLFunctions_2_1::glUniformMatrix2x4fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_120glUniformMatrix2x4fvEiihPKf',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glUniformMatrix3x2fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUniformMatrix3x2fv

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
    #  void QOpenGLFunctions_2_1::glUniformMatrix3x2fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_120glUniformMatrix3x2fvEiihPKf',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glUniformMatrix2x3fv(GLint
    location, GLsizei count, GLboolean transpose, const GLfloat *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glUniformMatrix2x3fv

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
    #  void QOpenGLFunctions_2_1::glUniformMatrix2x3fv(GLint location,
    #      GLsizei count, GLboolean transpose, const GLfloat *value)
    value = (ctypes.c_float * len(value))(*value)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_120glUniformMatrix2x3fvEiihPKf',
        location, count, transpose, ctypes.addressof(value),
    )

  @overload(float, float, float)
  def glTranslatef(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTranslatef(GLfloat x, GLfloat y,
    GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTranslatef

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glTranslatef(GLfloat x, GLfloat y, GLfloat
    #      z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glTranslatefEfff', x, y, z,
    )

  @overload(float, float, float)
  def glTranslated(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTranslated(GLdouble x, GLdouble
    y, GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTranslated

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glTranslated(GLdouble x, GLdouble y,
    #      GLdouble z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glTranslatedEddd', x, y, z,
    )

  @overload(float, float, float)
  def glScalef(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glScalef(GLfloat x, GLfloat y,
    GLfloat z)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glScalef

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glScalef(GLfloat x, GLfloat y, GLfloat z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_18glScalefEfff', x, y, z,
    )

  @overload(float, float, float)
  def glScaled(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glScaled(GLdouble x, GLdouble y,
    GLdouble z)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glScaled

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glScaled(GLdouble x, GLdouble y, GLdouble
    #      z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_18glScaledEddd', x, y, z,
    )

  @overload(float, float, float, float)
  def glRotatef(self, angle: float, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRotatef(GLfloat angle, GLfloat
    x, GLfloat y, GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRotatef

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
    #  void QOpenGLFunctions_2_1::glRotatef(GLfloat angle, GLfloat x, GLfloat
    #      y, GLfloat z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glRotatefEffff', angle, x, y, z,
    )

  @overload(float, float, float, float)
  def glRotated(self, angle: float, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRotated(GLdouble angle, GLdouble
    x, GLdouble y, GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRotated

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
    #  void QOpenGLFunctions_2_1::glRotated(GLdouble angle, GLdouble x,
    #      GLdouble y, GLdouble z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glRotatedEdddd', angle, x, y, z,
    )

  def glPushMatrix(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glPushMatrix()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glPushMatrix
    """
    #  void QOpenGLFunctions_2_1::glPushMatrix()
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_112glPushMatrixEv')

  def glPopMatrix(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glPopMatrix()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glPopMatrix
    """
    #  void QOpenGLFunctions_2_1::glPopMatrix()
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_111glPopMatrixEv')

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
    Calls Qt's 'void QOpenGLFunctions_2_1::glOrtho(GLdouble left, GLdouble
    right, GLdouble bottom, GLdouble top, GLdouble zNear, GLdouble zFar)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glOrtho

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
    #  void QOpenGLFunctions_2_1::glOrtho(GLdouble left, GLdouble right,
    #      GLdouble bottom, GLdouble top, GLdouble zNear, GLdouble zFar)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_17glOrthoEdddddd',
        left, right, bottom, top, zNear, zFar,
    )

  @overload(list)
  def glMultMatrixd(self, m: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultMatrixd(const GLdouble *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultMatrixd

    Parameters
    ----------

    m : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glMultMatrixd(const GLdouble *m)
    m = (ctypes.c_double * len(m))(*m)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glMultMatrixdEPKd',
        ctypes.addressof(m),
    )

  @overload(list)
  def glMultMatrixf(self, m: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultMatrixf(const GLfloat *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultMatrixf

    Parameters
    ----------

    m : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glMultMatrixf(const GLfloat *m)
    m = (ctypes.c_float * len(m))(*m)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glMultMatrixfEPKf',
        ctypes.addressof(m),
    )

  @overload(int)
  def glMatrixMode(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMatrixMode(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMatrixMode

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glMatrixMode(GLenum mode)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glMatrixModeEj', mode,
    )

  @overload(list)
  def glLoadMatrixd(self, m: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glLoadMatrixd(const GLdouble *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glLoadMatrixd

    Parameters
    ----------

    m : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glLoadMatrixd(const GLdouble *m)
    m = (ctypes.c_double * len(m))(*m)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glLoadMatrixdEPKd',
        ctypes.addressof(m),
    )

  @overload(list)
  def glLoadMatrixf(self, m: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glLoadMatrixf(const GLfloat *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glLoadMatrixf

    Parameters
    ----------

    m : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glLoadMatrixf(const GLfloat *m)
    m = (ctypes.c_float * len(m))(*m)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glLoadMatrixfEPKf',
        ctypes.addressof(m),
    )

  def glLoadIdentity(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glLoadIdentity()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glLoadIdentity
    """
    #  void QOpenGLFunctions_2_1::glLoadIdentity()
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_114glLoadIdentityEv')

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
    Calls Qt's 'void QOpenGLFunctions_2_1::glFrustum(GLdouble left, GLdouble
    right, GLdouble bottom, GLdouble top, GLdouble zNear, GLdouble zFar)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glFrustum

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
    #  void QOpenGLFunctions_2_1::glFrustum(GLdouble left, GLdouble right,
    #      GLdouble bottom, GLdouble top, GLdouble zNear, GLdouble zFar)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glFrustumEdddddd',
        left, right, bottom, top, zNear, zFar,
    )

  @overload(int)
  def glIsList(self, list: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_2_1::glIsList(GLuint list)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glIsList

    Parameters
    ----------

    list : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_2_1::glIsList(GLuint list)
    return self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_18glIsListEj', list,
    )

  @overload(int, int)
  def glGetTexGeniv(self, coord: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetTexGeniv(GLenum coord, GLenum
    pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetTexGeniv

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
    #  void QOpenGLFunctions_2_1::glGetTexGeniv(GLenum coord, GLenum pname,
    #      GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glGetTexGenivEjjPi',
        coord, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexGenfv(self, coord: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetTexGenfv(GLenum coord, GLenum
    pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetTexGenfv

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
    #  void QOpenGLFunctions_2_1::glGetTexGenfv(GLenum coord, GLenum pname,
    #      GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glGetTexGenfvEjjPf',
        coord, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexGendv(self, coord: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetTexGendv(GLenum coord, GLenum
    pname, GLdouble *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetTexGendv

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
    #  void QOpenGLFunctions_2_1::glGetTexGendv(GLenum coord, GLenum pname,
    #      GLdouble *params)
    params = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glGetTexGendvEjjPd',
        coord, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexEnviv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetTexEnviv(GLenum target,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetTexEnviv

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
    #  void QOpenGLFunctions_2_1::glGetTexEnviv(GLenum target, GLenum pname,
    #      GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glGetTexEnvivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexEnvfv(self, target: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetTexEnvfv(GLenum target,
    GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetTexEnvfv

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
    #  void QOpenGLFunctions_2_1::glGetTexEnvfv(GLenum target, GLenum pname,
    #      GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glGetTexEnvfvEjjPf',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  def glGetPolygonStipple(self) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetPolygonStipple(GLubyte
    *mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetPolygonStipple

    Returns
    -------

    int
      What Qt left in 'mask', in that order.
    """
    #  void QOpenGLFunctions_2_1::glGetPolygonStipple(GLubyte *mask)
    mask = ctypes.c_ubyte()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_119glGetPolygonStippleEPh',
        ctypes.addressof(mask),
    )
    return mask.value

  @overload(int)
  def glGetPixelMapusv(self, map: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetPixelMapusv(GLenum map,
    GLushort *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetPixelMapusv

    Parameters
    ----------

    map : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'values', in that order.
    """
    #  void QOpenGLFunctions_2_1::glGetPixelMapusv(GLenum map, GLushort
    #      *values)
    values = ctypes.c_ushort()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_116glGetPixelMapusvEjPt',
        map, ctypes.addressof(values),
    )
    return values.value

  @overload(int)
  def glGetPixelMapuiv(self, map: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetPixelMapuiv(GLenum map,
    GLuint *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetPixelMapuiv

    Parameters
    ----------

    map : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'values', in that order.
    """
    #  void QOpenGLFunctions_2_1::glGetPixelMapuiv(GLenum map, GLuint
    #      *values)
    values = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_116glGetPixelMapuivEjPj',
        map, ctypes.addressof(values),
    )
    return values.value

  @overload(int)
  def glGetPixelMapfv(self, map: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetPixelMapfv(GLenum map,
    GLfloat *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetPixelMapfv

    Parameters
    ----------

    map : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'values', in that order.
    """
    #  void QOpenGLFunctions_2_1::glGetPixelMapfv(GLenum map, GLfloat
    #      *values)
    values = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_115glGetPixelMapfvEjPf',
        map, ctypes.addressof(values),
    )
    return values.value

  @overload(int, int)
  def glGetMaterialiv(self, face: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetMaterialiv(GLenum face,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetMaterialiv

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
    #  void QOpenGLFunctions_2_1::glGetMaterialiv(GLenum face, GLenum pname,
    #      GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_115glGetMaterialivEjjPi',
        face, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetMaterialfv(self, face: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetMaterialfv(GLenum face,
    GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetMaterialfv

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
    #  void QOpenGLFunctions_2_1::glGetMaterialfv(GLenum face, GLenum pname,
    #      GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_115glGetMaterialfvEjjPf',
        face, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetMapiv(self, target: int, query: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetMapiv(GLenum target, GLenum
    query, GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetMapiv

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
    #  void QOpenGLFunctions_2_1::glGetMapiv(GLenum target, GLenum query,
    #      GLint *v)
    v = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glGetMapivEjjPi',
        target, query, ctypes.addressof(v),
    )
    return v.value

  @overload(int, int)
  def glGetMapfv(self, target: int, query: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetMapfv(GLenum target, GLenum
    query, GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetMapfv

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
    #  void QOpenGLFunctions_2_1::glGetMapfv(GLenum target, GLenum query,
    #      GLfloat *v)
    v = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glGetMapfvEjjPf',
        target, query, ctypes.addressof(v),
    )
    return v.value

  @overload(int, int)
  def glGetMapdv(self, target: int, query: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetMapdv(GLenum target, GLenum
    query, GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetMapdv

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
    #  void QOpenGLFunctions_2_1::glGetMapdv(GLenum target, GLenum query,
    #      GLdouble *v)
    v = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glGetMapdvEjjPd',
        target, query, ctypes.addressof(v),
    )
    return v.value

  @overload(int, int)
  def glGetLightiv(self, light: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetLightiv(GLenum light, GLenum
    pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetLightiv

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
    #  void QOpenGLFunctions_2_1::glGetLightiv(GLenum light, GLenum pname,
    #      GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glGetLightivEjjPi',
        light, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetLightfv(self, light: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetLightfv(GLenum light, GLenum
    pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetLightfv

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
    #  void QOpenGLFunctions_2_1::glGetLightfv(GLenum light, GLenum pname,
    #      GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glGetLightfvEjjPf',
        light, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glGetClipPlane(self, plane: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetClipPlane(GLenum plane,
    GLdouble *equation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetClipPlane

    Parameters
    ----------

    plane : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'equation', in that order.
    """
    #  void QOpenGLFunctions_2_1::glGetClipPlane(GLenum plane, GLdouble
    #      *equation)
    equation = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glGetClipPlaneEjPd',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glCopyPixels(GLint x, GLint y,
    GLsizei width, GLsizei height, GLenum type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glCopyPixels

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
    #  void QOpenGLFunctions_2_1::glCopyPixels(GLint x, GLint y, GLsizei
    #      width, GLsizei height, GLenum type)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glCopyPixelsEiiiij',
        x, y, width, height, type,
    )

  @overload(int, int, list)
  def glPixelMapusv(self, map: int, mapsize: int, values: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glPixelMapusv(GLenum map, GLint
    mapsize, const GLushort *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glPixelMapusv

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
    #  void QOpenGLFunctions_2_1::glPixelMapusv(GLenum map, GLint mapsize,
    #      const GLushort *values)
    values = (ctypes.c_ushort * len(values))(*values)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glPixelMapusvEjiPKt',
        map, mapsize, ctypes.addressof(values),
    )

  @overload(int, int, list)
  def glPixelMapuiv(self, map: int, mapsize: int, values: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glPixelMapuiv(GLenum map, GLint
    mapsize, const GLuint *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glPixelMapuiv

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
    #  void QOpenGLFunctions_2_1::glPixelMapuiv(GLenum map, GLint mapsize,
    #      const GLuint *values)
    values = (ctypes.c_uint * len(values))(*values)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glPixelMapuivEjiPKj',
        map, mapsize, ctypes.addressof(values),
    )

  @overload(int, int, list)
  def glPixelMapfv(self, map: int, mapsize: int, values: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glPixelMapfv(GLenum map, GLint
    mapsize, const GLfloat *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glPixelMapfv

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
    #  void QOpenGLFunctions_2_1::glPixelMapfv(GLenum map, GLint mapsize,
    #      const GLfloat *values)
    values = (ctypes.c_float * len(values))(*values)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glPixelMapfvEjiPKf',
        map, mapsize, ctypes.addressof(values),
    )

  @overload(int, int)
  def glPixelTransferi(self, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glPixelTransferi(GLenum pname,
    GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glPixelTransferi

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glPixelTransferi(GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_116glPixelTransferiEji', pname, param,
    )

  @overload(int, float)
  def glPixelTransferf(self, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glPixelTransferf(GLenum pname,
    GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glPixelTransferf

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glPixelTransferf(GLenum pname, GLfloat
    #      param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_116glPixelTransferfEjf', pname, param,
    )

  @overload(float, float)
  def glPixelZoom(self, xfactor: float, yfactor: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glPixelZoom(GLfloat xfactor,
    GLfloat yfactor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glPixelZoom

    Parameters
    ----------

    xfactor : float
      Passed on as it is.

    yfactor : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glPixelZoom(GLfloat xfactor, GLfloat
    #      yfactor)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glPixelZoomEff', xfactor, yfactor,
    )

  @overload(int, float)
  def glAlphaFunc(self, func: int, ref: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glAlphaFunc(GLenum func, GLfloat
    ref)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glAlphaFunc

    Parameters
    ----------

    func : int
      Passed on as it is.

    ref : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glAlphaFunc(GLenum func, GLfloat ref)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glAlphaFuncEjf', func, ref,
    )

  @overload(int, int)
  def glEvalPoint2(self, i: int, j: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glEvalPoint2(GLint i, GLint j)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glEvalPoint2

    Parameters
    ----------

    i : int
      Passed on as it is.

    j : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glEvalPoint2(GLint i, GLint j)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glEvalPoint2Eii', i, j,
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glEvalMesh2(GLenum mode, GLint i1,
    GLint i2, GLint j1, GLint j2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glEvalMesh2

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
    #  void QOpenGLFunctions_2_1::glEvalMesh2(GLenum mode, GLint i1, GLint
    #      i2, GLint j1, GLint j2)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glEvalMesh2Ejiiii',
        mode, i1, i2, j1, j2,
    )

  @overload(int)
  def glEvalPoint1(self, i: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glEvalPoint1(GLint i)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glEvalPoint1

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glEvalPoint1(GLint i)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_112glEvalPoint1Ei', i)

  @overload(int, int, int)
  def glEvalMesh1(self, mode: int, i1: int, i2: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glEvalMesh1(GLenum mode, GLint i1,
    GLint i2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glEvalMesh1

    Parameters
    ----------

    mode : int
      Passed on as it is.

    i1 : int
      Passed on as it is.

    i2 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glEvalMesh1(GLenum mode, GLint i1, GLint
    #      i2)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glEvalMesh1Ejii', mode, i1, i2,
    )

  @overload(list)
  def glEvalCoord2fv(self, u: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glEvalCoord2fv(const GLfloat *u)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glEvalCoord2fv

    Parameters
    ----------

    u : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glEvalCoord2fv(const GLfloat *u)
    u = (ctypes.c_float * len(u))(*u)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glEvalCoord2fvEPKf',
        ctypes.addressof(u),
    )

  @overload(float, float)
  def glEvalCoord2f(self, u: float, v: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glEvalCoord2f(GLfloat u, GLfloat
    v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glEvalCoord2f

    Parameters
    ----------

    u : float
      Passed on as it is.

    v : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glEvalCoord2f(GLfloat u, GLfloat v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glEvalCoord2fEff', u, v,
    )

  @overload(list)
  def glEvalCoord2dv(self, u: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glEvalCoord2dv(const GLdouble
    *u)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glEvalCoord2dv

    Parameters
    ----------

    u : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glEvalCoord2dv(const GLdouble *u)
    u = (ctypes.c_double * len(u))(*u)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glEvalCoord2dvEPKd',
        ctypes.addressof(u),
    )

  @overload(float, float)
  def glEvalCoord2d(self, u: float, v: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glEvalCoord2d(GLdouble u, GLdouble
    v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glEvalCoord2d

    Parameters
    ----------

    u : float
      Passed on as it is.

    v : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glEvalCoord2d(GLdouble u, GLdouble v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glEvalCoord2dEdd', u, v,
    )

  @overload(list)
  def glEvalCoord1fv(self, u: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glEvalCoord1fv(const GLfloat *u)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glEvalCoord1fv

    Parameters
    ----------

    u : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glEvalCoord1fv(const GLfloat *u)
    u = (ctypes.c_float * len(u))(*u)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glEvalCoord1fvEPKf',
        ctypes.addressof(u),
    )

  @overload(float)
  def glEvalCoord1f(self, u: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glEvalCoord1f(GLfloat u)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glEvalCoord1f

    Parameters
    ----------

    u : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glEvalCoord1f(GLfloat u)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_113glEvalCoord1fEf', u)

  @overload(list)
  def glEvalCoord1dv(self, u: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glEvalCoord1dv(const GLdouble
    *u)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glEvalCoord1dv

    Parameters
    ----------

    u : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glEvalCoord1dv(const GLdouble *u)
    u = (ctypes.c_double * len(u))(*u)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glEvalCoord1dvEPKd',
        ctypes.addressof(u),
    )

  @overload(float)
  def glEvalCoord1d(self, u: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glEvalCoord1d(GLdouble u)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glEvalCoord1d

    Parameters
    ----------

    u : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glEvalCoord1d(GLdouble u)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_113glEvalCoord1dEd', u)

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
    Calls Qt's 'void QOpenGLFunctions_2_1::glMapGrid2f(GLint un, GLfloat u1,
    GLfloat u2, GLint vn, GLfloat v1, GLfloat v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMapGrid2f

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
    #  void QOpenGLFunctions_2_1::glMapGrid2f(GLint un, GLfloat u1, GLfloat
    #      u2, GLint vn, GLfloat v1, GLfloat v2)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glMapGrid2fEiffiff',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glMapGrid2d(GLint un, GLdouble u1,
    GLdouble u2, GLint vn, GLdouble v1, GLdouble v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMapGrid2d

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
    #  void QOpenGLFunctions_2_1::glMapGrid2d(GLint un, GLdouble u1, GLdouble
    #      u2, GLint vn, GLdouble v1, GLdouble v2)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glMapGrid2dEiddidd',
        un, u1, u2, vn, v1, v2,
    )

  @overload(int, float, float)
  def glMapGrid1f(self, un: int, u1: float, u2: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMapGrid1f(GLint un, GLfloat u1,
    GLfloat u2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMapGrid1f

    Parameters
    ----------

    un : int
      Passed on as it is.

    u1 : float
      Passed on as it is.

    u2 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glMapGrid1f(GLint un, GLfloat u1, GLfloat
    #      u2)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glMapGrid1fEiff', un, u1, u2,
    )

  @overload(int, float, float)
  def glMapGrid1d(self, un: int, u1: float, u2: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMapGrid1d(GLint un, GLdouble u1,
    GLdouble u2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMapGrid1d

    Parameters
    ----------

    un : int
      Passed on as it is.

    u1 : float
      Passed on as it is.

    u2 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glMapGrid1d(GLint un, GLdouble u1, GLdouble
    #      u2)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glMapGrid1dEidd', un, u1, u2,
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glMap2f(GLenum target, GLfloat u1,
    GLfloat u2, GLint ustride, GLint uorder, GLfloat v1, GLfloat v2, GLint
    vstride, GLint vorder, const GLfloat *points)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMap2f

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
    #  void QOpenGLFunctions_2_1::glMap2f(GLenum target, GLfloat u1, GLfloat
    #      u2, GLint ustride, GLint uorder, GLfloat v1, GLfloat v2, GLint
    #      vstride, GLint vorder, const GLfloat *points)
    points = (ctypes.c_float * len(points))(*points)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_17glMap2fEjffiiffiiPKf',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glMap2d(GLenum target, GLdouble
    u1, GLdouble u2, GLint ustride, GLint uorder, GLdouble v1, GLdouble v2,
    GLint vstride, GLint vorder, const GLdouble *points)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMap2d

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
    #  void QOpenGLFunctions_2_1::glMap2d(GLenum target, GLdouble u1,
    #      GLdouble u2, GLint ustride, GLint uorder, GLdouble v1, GLdouble
    #      v2, GLint vstride, GLint vorder, const GLdouble *points)
    points = (ctypes.c_double * len(points))(*points)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_17glMap2dEjddiiddiiPKd',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glMap1f(GLenum target, GLfloat u1,
    GLfloat u2, GLint stride, GLint order, const GLfloat *points)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMap1f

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
    #  void QOpenGLFunctions_2_1::glMap1f(GLenum target, GLfloat u1, GLfloat
    #      u2, GLint stride, GLint order, const GLfloat *points)
    points = (ctypes.c_float * len(points))(*points)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_17glMap1fEjffiiPKf',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glMap1d(GLenum target, GLdouble
    u1, GLdouble u2, GLint stride, GLint order, const GLdouble *points)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMap1d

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
    #  void QOpenGLFunctions_2_1::glMap1d(GLenum target, GLdouble u1,
    #      GLdouble u2, GLint stride, GLint order, const GLdouble *points)
    points = (ctypes.c_double * len(points))(*points)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_17glMap1dEjddiiPKd',
        target, u1, u2, stride, order, ctypes.addressof(points),
    )

  @overload(int)
  def glPushAttrib(self, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glPushAttrib(GLbitfield mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glPushAttrib

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glPushAttrib(GLbitfield mask)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glPushAttribEj', mask,
    )

  def glPopAttrib(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glPopAttrib()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glPopAttrib
    """
    #  void QOpenGLFunctions_2_1::glPopAttrib()
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_111glPopAttribEv')

  @overload(int, float)
  def glAccum(self, op: int, value: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glAccum(GLenum op, GLfloat
    value)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glAccum

    Parameters
    ----------

    op : int
      Passed on as it is.

    value : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glAccum(GLenum op, GLfloat value)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_17glAccumEjf', op, value,
    )

  @overload(int)
  def glIndexMask(self, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glIndexMask(GLuint mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glIndexMask

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glIndexMask(GLuint mask)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glIndexMaskEj', mask,
    )

  @overload(float)
  def glClearIndex(self, c: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glClearIndex(GLfloat c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glClearIndex

    Parameters
    ----------

    c : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glClearIndex(GLfloat c)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_112glClearIndexEf', c)

  @overload(float, float, float, float)
  def glClearAccum(
      self,
      red: float,
      green: float,
      blue: float,
      alpha: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glClearAccum(GLfloat red, GLfloat
    green, GLfloat blue, GLfloat alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glClearAccum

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
    #  void QOpenGLFunctions_2_1::glClearAccum(GLfloat red, GLfloat green,
    #      GLfloat blue, GLfloat alpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glClearAccumEffff',
        red, green, blue, alpha,
    )

  @overload(int)
  def glPushName(self, name: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glPushName(GLuint name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glPushName

    Parameters
    ----------

    name : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glPushName(GLuint name)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_110glPushNameEj', name)

  def glPopName(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glPopName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glPopName
    """
    #  void QOpenGLFunctions_2_1::glPopName()
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_19glPopNameEv')

  @overload(float)
  def glPassThrough(self, token: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glPassThrough(GLfloat token)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glPassThrough

    Parameters
    ----------

    token : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glPassThrough(GLfloat token)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glPassThroughEf', token,
    )

  @overload(int)
  def glLoadName(self, name: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glLoadName(GLuint name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glLoadName

    Parameters
    ----------

    name : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glLoadName(GLuint name)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_110glLoadNameEj', name)

  def glInitNames(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glInitNames()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glInitNames
    """
    #  void QOpenGLFunctions_2_1::glInitNames()
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_111glInitNamesEv')

  @overload(int)
  def glRenderMode(self, mode: int) -> int:
    """
    Calls Qt's 'GLint QOpenGLFunctions_2_1::glRenderMode(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRenderMode

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  GLint QOpenGLFunctions_2_1::glRenderMode(GLenum mode)
    return self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glRenderModeEj', mode,
    )

  @overload(int)
  def glSelectBuffer(self, size: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glSelectBuffer(GLsizei size,
    GLuint *buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glSelectBuffer

    Parameters
    ----------

    size : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'buffer', in that order.
    """
    #  void QOpenGLFunctions_2_1::glSelectBuffer(GLsizei size, GLuint
    #      *buffer)
    buffer = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glSelectBufferEiPj',
        size, ctypes.addressof(buffer),
    )
    return buffer.value

  @overload(int, int)
  def glFeedbackBuffer(self, size: int, type: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glFeedbackBuffer(GLsizei size,
    GLenum type, GLfloat *buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glFeedbackBuffer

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
    #  void QOpenGLFunctions_2_1::glFeedbackBuffer(GLsizei size, GLenum type,
    #      GLfloat *buffer)
    buffer = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_116glFeedbackBufferEijPf',
        size, type, ctypes.addressof(buffer),
    )
    return buffer.value

  @overload(int, int, list)
  def glTexGeniv(self, coord: int, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexGeniv(GLenum coord, GLenum
    pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexGeniv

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
    #  void QOpenGLFunctions_2_1::glTexGeniv(GLenum coord, GLenum pname,
    #      const GLint *params)
    params = (ctypes.c_int * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glTexGenivEjjPKi',
        coord, pname, ctypes.addressof(params),
    )

  @overload(int, int, int)
  def glTexGeni(self, coord: int, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexGeni(GLenum coord, GLenum
    pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexGeni

    Parameters
    ----------

    coord : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glTexGeni(GLenum coord, GLenum pname, GLint
    #      param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glTexGeniEjji', coord, pname, param,
    )

  @overload(int, int, list)
  def glTexGenfv(self, coord: int, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexGenfv(GLenum coord, GLenum
    pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexGenfv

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
    #  void QOpenGLFunctions_2_1::glTexGenfv(GLenum coord, GLenum pname,
    #      const GLfloat *params)
    params = (ctypes.c_float * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glTexGenfvEjjPKf',
        coord, pname, ctypes.addressof(params),
    )

  @overload(int, int, float)
  def glTexGenf(self, coord: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexGenf(GLenum coord, GLenum
    pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexGenf

    Parameters
    ----------

    coord : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glTexGenf(GLenum coord, GLenum pname,
    #      GLfloat param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glTexGenfEjjf', coord, pname, param,
    )

  @overload(int, int, list)
  def glTexGendv(self, coord: int, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexGendv(GLenum coord, GLenum
    pname, const GLdouble *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexGendv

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
    #  void QOpenGLFunctions_2_1::glTexGendv(GLenum coord, GLenum pname,
    #      const GLdouble *params)
    params = (ctypes.c_double * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glTexGendvEjjPKd',
        coord, pname, ctypes.addressof(params),
    )

  @overload(int, int, float)
  def glTexGend(self, coord: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexGend(GLenum coord, GLenum
    pname, GLdouble param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexGend

    Parameters
    ----------

    coord : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glTexGend(GLenum coord, GLenum pname,
    #      GLdouble param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glTexGendEjjd', coord, pname, param,
    )

  @overload(int, int, list)
  def glTexEnviv(self, target: int, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexEnviv(GLenum target, GLenum
    pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexEnviv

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
    #  void QOpenGLFunctions_2_1::glTexEnviv(GLenum target, GLenum pname,
    #      const GLint *params)
    params = (ctypes.c_int * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glTexEnvivEjjPKi',
        target, pname, ctypes.addressof(params),
    )

  @overload(int, int, int)
  def glTexEnvi(self, target: int, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexEnvi(GLenum target, GLenum
    pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexEnvi

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glTexEnvi(GLenum target, GLenum pname,
    #      GLint param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glTexEnviEjji',
        target, pname, param,
    )

  @overload(int, int, list)
  def glTexEnvfv(self, target: int, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexEnvfv(GLenum target, GLenum
    pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexEnvfv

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
    #  void QOpenGLFunctions_2_1::glTexEnvfv(GLenum target, GLenum pname,
    #      const GLfloat *params)
    params = (ctypes.c_float * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glTexEnvfvEjjPKf',
        target, pname, ctypes.addressof(params),
    )

  @overload(int, int, float)
  def glTexEnvf(self, target: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexEnvf(GLenum target, GLenum
    pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexEnvf

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glTexEnvf(GLenum target, GLenum pname,
    #      GLfloat param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glTexEnvfEjjf',
        target, pname, param,
    )

  @overload(int)
  def glShadeModel(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glShadeModel(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glShadeModel

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glShadeModel(GLenum mode)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glShadeModelEj', mode,
    )

  @overload(list)
  def glPolygonStipple(self, mask: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glPolygonStipple(const GLubyte
    *mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glPolygonStipple

    Parameters
    ----------

    mask : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glPolygonStipple(const GLubyte *mask)
    mask = (ctypes.c_ubyte * len(mask))(*mask)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_116glPolygonStippleEPKh',
        ctypes.addressof(mask),
    )

  @overload(int, int, list)
  def glMaterialiv(self, face: int, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMaterialiv(GLenum face, GLenum
    pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMaterialiv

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
    #  void QOpenGLFunctions_2_1::glMaterialiv(GLenum face, GLenum pname,
    #      const GLint *params)
    params = (ctypes.c_int * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glMaterialivEjjPKi',
        face, pname, ctypes.addressof(params),
    )

  @overload(int, int, int)
  def glMateriali(self, face: int, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMateriali(GLenum face, GLenum
    pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMateriali

    Parameters
    ----------

    face : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glMateriali(GLenum face, GLenum pname,
    #      GLint param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glMaterialiEjji',
        face, pname, param,
    )

  @overload(int, int, list)
  def glMaterialfv(self, face: int, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMaterialfv(GLenum face, GLenum
    pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMaterialfv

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
    #  void QOpenGLFunctions_2_1::glMaterialfv(GLenum face, GLenum pname,
    #      const GLfloat *params)
    params = (ctypes.c_float * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glMaterialfvEjjPKf',
        face, pname, ctypes.addressof(params),
    )

  @overload(int, int, float)
  def glMaterialf(self, face: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMaterialf(GLenum face, GLenum
    pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMaterialf

    Parameters
    ----------

    face : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glMaterialf(GLenum face, GLenum pname,
    #      GLfloat param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glMaterialfEjjf',
        face, pname, param,
    )

  @overload(int, int)
  def glLineStipple(self, factor: int, pattern: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glLineStipple(GLint factor,
    GLushort pattern)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glLineStipple

    Parameters
    ----------

    factor : int
      Passed on as it is.

    pattern : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glLineStipple(GLint factor, GLushort
    #      pattern)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glLineStippleEit', factor, pattern,
    )

  @overload(int, list)
  def glLightModeliv(self, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glLightModeliv(GLenum pname, const
    GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glLightModeliv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glLightModeliv(GLenum pname, const GLint
    #      *params)
    params = (ctypes.c_int * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glLightModelivEjPKi',
        pname, ctypes.addressof(params),
    )

  @overload(int, int)
  def glLightModeli(self, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glLightModeli(GLenum pname, GLint
    param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glLightModeli

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glLightModeli(GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glLightModeliEji', pname, param,
    )

  @overload(int, list)
  def glLightModelfv(self, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glLightModelfv(GLenum pname, const
    GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glLightModelfv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glLightModelfv(GLenum pname, const GLfloat
    #      *params)
    params = (ctypes.c_float * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glLightModelfvEjPKf',
        pname, ctypes.addressof(params),
    )

  @overload(int, float)
  def glLightModelf(self, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glLightModelf(GLenum pname,
    GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glLightModelf

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glLightModelf(GLenum pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glLightModelfEjf', pname, param,
    )

  @overload(int, int, list)
  def glLightiv(self, light: int, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glLightiv(GLenum light, GLenum
    pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glLightiv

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
    #  void QOpenGLFunctions_2_1::glLightiv(GLenum light, GLenum pname, const
    #      GLint *params)
    params = (ctypes.c_int * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glLightivEjjPKi',
        light, pname, ctypes.addressof(params),
    )

  @overload(int, int, int)
  def glLighti(self, light: int, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glLighti(GLenum light, GLenum
    pname, GLint param)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glLighti

    Parameters
    ----------

    light : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glLighti(GLenum light, GLenum pname, GLint
    #      param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_18glLightiEjji', light, pname, param,
    )

  @overload(int, int, list)
  def glLightfv(self, light: int, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glLightfv(GLenum light, GLenum
    pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glLightfv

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
    #  void QOpenGLFunctions_2_1::glLightfv(GLenum light, GLenum pname, const
    #      GLfloat *params)
    params = (ctypes.c_float * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glLightfvEjjPKf',
        light, pname, ctypes.addressof(params),
    )

  @overload(int, int, float)
  def glLightf(self, light: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glLightf(GLenum light, GLenum
    pname, GLfloat param)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glLightf

    Parameters
    ----------

    light : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glLightf(GLenum light, GLenum pname,
    #      GLfloat param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_18glLightfEjjf', light, pname, param,
    )

  @overload(int, list)
  def glFogiv(self, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glFogiv(GLenum pname, const GLint
    *params)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glFogiv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glFogiv(GLenum pname, const GLint *params)
    params = (ctypes.c_int * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_17glFogivEjPKi',
        pname, ctypes.addressof(params),
    )

  @overload(int, int)
  def glFogi(self, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glFogi(GLenum pname, GLint
    param)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glFogi

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glFogi(GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_16glFogiEji', pname, param,
    )

  @overload(int, list)
  def glFogfv(self, pname: int, params: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glFogfv(GLenum pname, const
    GLfloat *params)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glFogfv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    params : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glFogfv(GLenum pname, const GLfloat
    #      *params)
    params = (ctypes.c_float * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_17glFogfvEjPKf',
        pname, ctypes.addressof(params),
    )

  @overload(int, float)
  def glFogf(self, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glFogf(GLenum pname, GLfloat
    param)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glFogf

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glFogf(GLenum pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_16glFogfEjf', pname, param,
    )

  @overload(int, int)
  def glColorMaterial(self, face: int, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColorMaterial(GLenum face,
    GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColorMaterial

    Parameters
    ----------

    face : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glColorMaterial(GLenum face, GLenum mode)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_115glColorMaterialEjj', face, mode,
    )

  @overload(int, list)
  def glClipPlane(self, plane: int, equation: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glClipPlane(GLenum plane, const
    GLdouble *equation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glClipPlane

    Parameters
    ----------

    plane : int
      Passed on as it is.

    equation : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glClipPlane(GLenum plane, const GLdouble
    #      *equation)
    equation = (ctypes.c_double * len(equation))(*equation)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glClipPlaneEjPKd',
        plane, ctypes.addressof(equation),
    )

  @overload(list)
  def glVertex4sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertex4sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertex4sv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertex4sv(const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glVertex4svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glVertex4s(self, x: int, y: int, z: int, w: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertex4s(GLshort x, GLshort y,
    GLshort z, GLshort w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertex4s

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
    #  void QOpenGLFunctions_2_1::glVertex4s(GLshort x, GLshort y, GLshort z,
    #      GLshort w)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glVertex4sEssss', x, y, z, w,
    )

  @overload(list)
  def glVertex4iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertex4iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertex4iv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertex4iv(const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glVertex4ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glVertex4i(self, x: int, y: int, z: int, w: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertex4i(GLint x, GLint y, GLint
    z, GLint w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertex4i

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
    #  void QOpenGLFunctions_2_1::glVertex4i(GLint x, GLint y, GLint z, GLint
    #      w)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glVertex4iEiiii', x, y, z, w,
    )

  @overload(list)
  def glVertex4fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertex4fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertex4fv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertex4fv(const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glVertex4fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float, float, float)
  def glVertex4f(self, x: float, y: float, z: float, w: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertex4f(GLfloat x, GLfloat y,
    GLfloat z, GLfloat w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertex4f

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
    #  void QOpenGLFunctions_2_1::glVertex4f(GLfloat x, GLfloat y, GLfloat z,
    #      GLfloat w)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glVertex4fEffff', x, y, z, w,
    )

  @overload(list)
  def glVertex4dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertex4dv(const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertex4dv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertex4dv(const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glVertex4dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float, float, float)
  def glVertex4d(self, x: float, y: float, z: float, w: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertex4d(GLdouble x, GLdouble y,
    GLdouble z, GLdouble w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertex4d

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
    #  void QOpenGLFunctions_2_1::glVertex4d(GLdouble x, GLdouble y, GLdouble
    #      z, GLdouble w)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glVertex4dEdddd', x, y, z, w,
    )

  @overload(list)
  def glVertex3sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertex3sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertex3sv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertex3sv(const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glVertex3svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glVertex3s(self, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertex3s(GLshort x, GLshort y,
    GLshort z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertex3s

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glVertex3s(GLshort x, GLshort y, GLshort z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glVertex3sEsss', x, y, z,
    )

  @overload(list)
  def glVertex3iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertex3iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertex3iv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertex3iv(const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glVertex3ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glVertex3i(self, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertex3i(GLint x, GLint y, GLint
    z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertex3i

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glVertex3i(GLint x, GLint y, GLint z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glVertex3iEiii', x, y, z,
    )

  @overload(list)
  def glVertex3fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertex3fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertex3fv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertex3fv(const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glVertex3fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float, float)
  def glVertex3f(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertex3f(GLfloat x, GLfloat y,
    GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertex3f

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glVertex3f(GLfloat x, GLfloat y, GLfloat z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glVertex3fEfff', x, y, z,
    )

  @overload(list)
  def glVertex3dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertex3dv(const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertex3dv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertex3dv(const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glVertex3dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float, float)
  def glVertex3d(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertex3d(GLdouble x, GLdouble y,
    GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertex3d

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glVertex3d(GLdouble x, GLdouble y, GLdouble
    #      z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glVertex3dEddd', x, y, z,
    )

  @overload(list)
  def glVertex2sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertex2sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertex2sv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertex2sv(const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glVertex2svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int)
  def glVertex2s(self, x: int, y: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertex2s(GLshort x, GLshort y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertex2s

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glVertex2s(GLshort x, GLshort y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glVertex2sEss', x, y,
    )

  @overload(list)
  def glVertex2iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertex2iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertex2iv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertex2iv(const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glVertex2ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int)
  def glVertex2i(self, x: int, y: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertex2i(GLint x, GLint y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertex2i

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glVertex2i(GLint x, GLint y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glVertex2iEii', x, y,
    )

  @overload(list)
  def glVertex2fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertex2fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertex2fv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertex2fv(const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glVertex2fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float)
  def glVertex2f(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertex2f(GLfloat x, GLfloat y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertex2f

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glVertex2f(GLfloat x, GLfloat y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glVertex2fEff', x, y,
    )

  @overload(list)
  def glVertex2dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertex2dv(const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertex2dv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertex2dv(const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glVertex2dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float)
  def glVertex2d(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertex2d(GLdouble x, GLdouble
    y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertex2d

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glVertex2d(GLdouble x, GLdouble y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glVertex2dEdd', x, y,
    )

  @overload(list)
  def glTexCoord4sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord4sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord4sv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord4sv(const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glTexCoord4svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glTexCoord4s(self, s: int, t: int, r: int, q: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord4s(GLshort s, GLshort t,
    GLshort r, GLshort q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord4s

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
    #  void QOpenGLFunctions_2_1::glTexCoord4s(GLshort s, GLshort t, GLshort
    #      r, GLshort q)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glTexCoord4sEssss', s, t, r, q,
    )

  @overload(list)
  def glTexCoord4iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord4iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord4iv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord4iv(const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glTexCoord4ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glTexCoord4i(self, s: int, t: int, r: int, q: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord4i(GLint s, GLint t,
    GLint r, GLint q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord4i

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
    #  void QOpenGLFunctions_2_1::glTexCoord4i(GLint s, GLint t, GLint r,
    #      GLint q)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glTexCoord4iEiiii', s, t, r, q,
    )

  @overload(list)
  def glTexCoord4fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord4fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord4fv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord4fv(const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glTexCoord4fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float, float, float)
  def glTexCoord4f(self, s: float, t: float, r: float, q: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord4f(GLfloat s, GLfloat t,
    GLfloat r, GLfloat q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord4f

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
    #  void QOpenGLFunctions_2_1::glTexCoord4f(GLfloat s, GLfloat t, GLfloat
    #      r, GLfloat q)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glTexCoord4fEffff', s, t, r, q,
    )

  @overload(list)
  def glTexCoord4dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord4dv(const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord4dv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord4dv(const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glTexCoord4dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float, float, float)
  def glTexCoord4d(self, s: float, t: float, r: float, q: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord4d(GLdouble s, GLdouble
    t, GLdouble r, GLdouble q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord4d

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
    #  void QOpenGLFunctions_2_1::glTexCoord4d(GLdouble s, GLdouble t,
    #      GLdouble r, GLdouble q)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glTexCoord4dEdddd', s, t, r, q,
    )

  @overload(list)
  def glTexCoord3sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord3sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord3sv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord3sv(const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glTexCoord3svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glTexCoord3s(self, s: int, t: int, r: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord3s(GLshort s, GLshort t,
    GLshort r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord3s

    Parameters
    ----------

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.

    r : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord3s(GLshort s, GLshort t, GLshort
    #      r)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glTexCoord3sEsss', s, t, r,
    )

  @overload(list)
  def glTexCoord3iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord3iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord3iv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord3iv(const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glTexCoord3ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glTexCoord3i(self, s: int, t: int, r: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord3i(GLint s, GLint t,
    GLint r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord3i

    Parameters
    ----------

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.

    r : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord3i(GLint s, GLint t, GLint r)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glTexCoord3iEiii', s, t, r,
    )

  @overload(list)
  def glTexCoord3fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord3fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord3fv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord3fv(const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glTexCoord3fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float, float)
  def glTexCoord3f(self, s: float, t: float, r: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord3f(GLfloat s, GLfloat t,
    GLfloat r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord3f

    Parameters
    ----------

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.

    r : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord3f(GLfloat s, GLfloat t, GLfloat
    #      r)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glTexCoord3fEfff', s, t, r,
    )

  @overload(list)
  def glTexCoord3dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord3dv(const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord3dv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord3dv(const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glTexCoord3dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float, float)
  def glTexCoord3d(self, s: float, t: float, r: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord3d(GLdouble s, GLdouble
    t, GLdouble r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord3d

    Parameters
    ----------

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.

    r : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord3d(GLdouble s, GLdouble t,
    #      GLdouble r)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glTexCoord3dEddd', s, t, r,
    )

  @overload(list)
  def glTexCoord2sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord2sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord2sv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord2sv(const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glTexCoord2svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int)
  def glTexCoord2s(self, s: int, t: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord2s(GLshort s, GLshort
    t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord2s

    Parameters
    ----------

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord2s(GLshort s, GLshort t)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glTexCoord2sEss', s, t,
    )

  @overload(list)
  def glTexCoord2iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord2iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord2iv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord2iv(const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glTexCoord2ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int)
  def glTexCoord2i(self, s: int, t: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord2i(GLint s, GLint t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord2i

    Parameters
    ----------

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord2i(GLint s, GLint t)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glTexCoord2iEii', s, t,
    )

  @overload(list)
  def glTexCoord2fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord2fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord2fv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord2fv(const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glTexCoord2fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float)
  def glTexCoord2f(self, s: float, t: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord2f(GLfloat s, GLfloat
    t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord2f

    Parameters
    ----------

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord2f(GLfloat s, GLfloat t)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glTexCoord2fEff', s, t,
    )

  @overload(list)
  def glTexCoord2dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord2dv(const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord2dv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord2dv(const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glTexCoord2dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float)
  def glTexCoord2d(self, s: float, t: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord2d(GLdouble s, GLdouble
    t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord2d

    Parameters
    ----------

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord2d(GLdouble s, GLdouble t)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glTexCoord2dEdd', s, t,
    )

  @overload(list)
  def glTexCoord1sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord1sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord1sv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord1sv(const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glTexCoord1svEPKs',
        ctypes.addressof(v),
    )

  @overload(int)
  def glTexCoord1s(self, s: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord1s(GLshort s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord1s

    Parameters
    ----------

    s : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord1s(GLshort s)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_112glTexCoord1sEs', s)

  @overload(list)
  def glTexCoord1iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord1iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord1iv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord1iv(const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glTexCoord1ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int)
  def glTexCoord1i(self, s: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord1i(GLint s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord1i

    Parameters
    ----------

    s : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord1i(GLint s)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_112glTexCoord1iEi', s)

  @overload(list)
  def glTexCoord1fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord1fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord1fv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord1fv(const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glTexCoord1fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float)
  def glTexCoord1f(self, s: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord1f(GLfloat s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord1f

    Parameters
    ----------

    s : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord1f(GLfloat s)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_112glTexCoord1fEf', s)

  @overload(list)
  def glTexCoord1dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord1dv(const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord1dv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord1dv(const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glTexCoord1dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float)
  def glTexCoord1d(self, s: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glTexCoord1d(GLdouble s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glTexCoord1d

    Parameters
    ----------

    s : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glTexCoord1d(GLdouble s)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_112glTexCoord1dEd', s)

  @overload(list, list)
  def glRectsv(self, v1: list, v2: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRectsv(const GLshort *v1, const
    GLshort *v2)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRectsv

    Parameters
    ----------

    v1 : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.

    v2 : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glRectsv(const GLshort *v1, const GLshort
    #      *v2)
    v1 = (ctypes.c_short * len(v1))(*v1)
    v2 = (ctypes.c_short * len(v2))(*v2)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_18glRectsvEPKsS1_',
        ctypes.addressof(v1), ctypes.addressof(v2),
    )

  @overload(int, int, int, int)
  def glRects(self, x1: int, y1: int, x2: int, y2: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRects(GLshort x1, GLshort y1,
    GLshort x2, GLshort y2)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRects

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
    #  void QOpenGLFunctions_2_1::glRects(GLshort x1, GLshort y1, GLshort x2,
    #      GLshort y2)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_17glRectsEssss', x1, y1, x2, y2,
    )

  @overload(list, list)
  def glRectiv(self, v1: list, v2: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRectiv(const GLint *v1, const
    GLint *v2)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRectiv

    Parameters
    ----------

    v1 : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.

    v2 : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glRectiv(const GLint *v1, const GLint *v2)
    v1 = (ctypes.c_int * len(v1))(*v1)
    v2 = (ctypes.c_int * len(v2))(*v2)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_18glRectivEPKiS1_',
        ctypes.addressof(v1), ctypes.addressof(v2),
    )

  @overload(int, int, int, int)
  def glRecti(self, x1: int, y1: int, x2: int, y2: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRecti(GLint x1, GLint y1, GLint
    x2, GLint y2)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRecti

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
    #  void QOpenGLFunctions_2_1::glRecti(GLint x1, GLint y1, GLint x2, GLint
    #      y2)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_17glRectiEiiii', x1, y1, x2, y2,
    )

  @overload(list, list)
  def glRectfv(self, v1: list, v2: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRectfv(const GLfloat *v1, const
    GLfloat *v2)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRectfv

    Parameters
    ----------

    v1 : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.

    v2 : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glRectfv(const GLfloat *v1, const GLfloat
    #      *v2)
    v1 = (ctypes.c_float * len(v1))(*v1)
    v2 = (ctypes.c_float * len(v2))(*v2)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_18glRectfvEPKfS1_',
        ctypes.addressof(v1), ctypes.addressof(v2),
    )

  @overload(float, float, float, float)
  def glRectf(self, x1: float, y1: float, x2: float, y2: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRectf(GLfloat x1, GLfloat y1,
    GLfloat x2, GLfloat y2)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRectf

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
    #  void QOpenGLFunctions_2_1::glRectf(GLfloat x1, GLfloat y1, GLfloat x2,
    #      GLfloat y2)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_17glRectfEffff', x1, y1, x2, y2,
    )

  @overload(list, list)
  def glRectdv(self, v1: list, v2: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRectdv(const GLdouble *v1, const
    GLdouble *v2)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRectdv

    Parameters
    ----------

    v1 : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.

    v2 : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glRectdv(const GLdouble *v1, const GLdouble
    #      *v2)
    v1 = (ctypes.c_double * len(v1))(*v1)
    v2 = (ctypes.c_double * len(v2))(*v2)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_18glRectdvEPKdS1_',
        ctypes.addressof(v1), ctypes.addressof(v2),
    )

  @overload(float, float, float, float)
  def glRectd(self, x1: float, y1: float, x2: float, y2: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRectd(GLdouble x1, GLdouble y1,
    GLdouble x2, GLdouble y2)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRectd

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
    #  void QOpenGLFunctions_2_1::glRectd(GLdouble x1, GLdouble y1, GLdouble
    #      x2, GLdouble y2)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_17glRectdEdddd', x1, y1, x2, y2,
    )

  @overload(list)
  def glRasterPos4sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRasterPos4sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRasterPos4sv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glRasterPos4sv(const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glRasterPos4svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glRasterPos4s(self, x: int, y: int, z: int, w: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRasterPos4s(GLshort x, GLshort
    y, GLshort z, GLshort w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRasterPos4s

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
    #  void QOpenGLFunctions_2_1::glRasterPos4s(GLshort x, GLshort y, GLshort
    #      z, GLshort w)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glRasterPos4sEssss', x, y, z, w,
    )

  @overload(list)
  def glRasterPos4iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRasterPos4iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRasterPos4iv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glRasterPos4iv(const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glRasterPos4ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glRasterPos4i(self, x: int, y: int, z: int, w: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRasterPos4i(GLint x, GLint y,
    GLint z, GLint w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRasterPos4i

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
    #  void QOpenGLFunctions_2_1::glRasterPos4i(GLint x, GLint y, GLint z,
    #      GLint w)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glRasterPos4iEiiii', x, y, z, w,
    )

  @overload(list)
  def glRasterPos4fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRasterPos4fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRasterPos4fv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glRasterPos4fv(const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glRasterPos4fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float, float, float)
  def glRasterPos4f(self, x: float, y: float, z: float, w: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRasterPos4f(GLfloat x, GLfloat
    y, GLfloat z, GLfloat w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRasterPos4f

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
    #  void QOpenGLFunctions_2_1::glRasterPos4f(GLfloat x, GLfloat y, GLfloat
    #      z, GLfloat w)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glRasterPos4fEffff', x, y, z, w,
    )

  @overload(list)
  def glRasterPos4dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRasterPos4dv(const GLdouble
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRasterPos4dv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glRasterPos4dv(const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glRasterPos4dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float, float, float)
  def glRasterPos4d(self, x: float, y: float, z: float, w: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRasterPos4d(GLdouble x, GLdouble
    y, GLdouble z, GLdouble w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRasterPos4d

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
    #  void QOpenGLFunctions_2_1::glRasterPos4d(GLdouble x, GLdouble y,
    #      GLdouble z, GLdouble w)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glRasterPos4dEdddd', x, y, z, w,
    )

  @overload(list)
  def glRasterPos3sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRasterPos3sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRasterPos3sv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glRasterPos3sv(const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glRasterPos3svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glRasterPos3s(self, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRasterPos3s(GLshort x, GLshort
    y, GLshort z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRasterPos3s

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glRasterPos3s(GLshort x, GLshort y, GLshort
    #      z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glRasterPos3sEsss', x, y, z,
    )

  @overload(list)
  def glRasterPos3iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRasterPos3iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRasterPos3iv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glRasterPos3iv(const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glRasterPos3ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glRasterPos3i(self, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRasterPos3i(GLint x, GLint y,
    GLint z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRasterPos3i

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glRasterPos3i(GLint x, GLint y, GLint z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glRasterPos3iEiii', x, y, z,
    )

  @overload(list)
  def glRasterPos3fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRasterPos3fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRasterPos3fv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glRasterPos3fv(const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glRasterPos3fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float, float)
  def glRasterPos3f(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRasterPos3f(GLfloat x, GLfloat
    y, GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRasterPos3f

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glRasterPos3f(GLfloat x, GLfloat y, GLfloat
    #      z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glRasterPos3fEfff', x, y, z,
    )

  @overload(list)
  def glRasterPos3dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRasterPos3dv(const GLdouble
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRasterPos3dv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glRasterPos3dv(const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glRasterPos3dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float, float)
  def glRasterPos3d(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRasterPos3d(GLdouble x, GLdouble
    y, GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRasterPos3d

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glRasterPos3d(GLdouble x, GLdouble y,
    #      GLdouble z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glRasterPos3dEddd', x, y, z,
    )

  @overload(list)
  def glRasterPos2sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRasterPos2sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRasterPos2sv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glRasterPos2sv(const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glRasterPos2svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int)
  def glRasterPos2s(self, x: int, y: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRasterPos2s(GLshort x, GLshort
    y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRasterPos2s

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glRasterPos2s(GLshort x, GLshort y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glRasterPos2sEss', x, y,
    )

  @overload(list)
  def glRasterPos2iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRasterPos2iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRasterPos2iv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glRasterPos2iv(const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glRasterPos2ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int)
  def glRasterPos2i(self, x: int, y: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRasterPos2i(GLint x, GLint y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRasterPos2i

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glRasterPos2i(GLint x, GLint y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glRasterPos2iEii', x, y,
    )

  @overload(list)
  def glRasterPos2fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRasterPos2fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRasterPos2fv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glRasterPos2fv(const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glRasterPos2fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float)
  def glRasterPos2f(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRasterPos2f(GLfloat x, GLfloat
    y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRasterPos2f

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glRasterPos2f(GLfloat x, GLfloat y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glRasterPos2fEff', x, y,
    )

  @overload(list)
  def glRasterPos2dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRasterPos2dv(const GLdouble
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRasterPos2dv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glRasterPos2dv(const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glRasterPos2dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float)
  def glRasterPos2d(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glRasterPos2d(GLdouble x, GLdouble
    y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glRasterPos2d

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glRasterPos2d(GLdouble x, GLdouble y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glRasterPos2dEdd', x, y,
    )

  @overload(list)
  def glNormal3sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glNormal3sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glNormal3sv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glNormal3sv(const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glNormal3svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glNormal3s(self, nx: int, ny: int, nz: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glNormal3s(GLshort nx, GLshort ny,
    GLshort nz)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glNormal3s

    Parameters
    ----------

    nx : int
      Passed on as it is.

    ny : int
      Passed on as it is.

    nz : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glNormal3s(GLshort nx, GLshort ny, GLshort
    #      nz)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glNormal3sEsss', nx, ny, nz,
    )

  @overload(list)
  def glNormal3iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glNormal3iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glNormal3iv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glNormal3iv(const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glNormal3ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glNormal3i(self, nx: int, ny: int, nz: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glNormal3i(GLint nx, GLint ny,
    GLint nz)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glNormal3i

    Parameters
    ----------

    nx : int
      Passed on as it is.

    ny : int
      Passed on as it is.

    nz : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glNormal3i(GLint nx, GLint ny, GLint nz)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glNormal3iEiii', nx, ny, nz,
    )

  @overload(list)
  def glNormal3fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glNormal3fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glNormal3fv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glNormal3fv(const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glNormal3fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float, float)
  def glNormal3f(self, nx: float, ny: float, nz: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glNormal3f(GLfloat nx, GLfloat ny,
    GLfloat nz)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glNormal3f

    Parameters
    ----------

    nx : float
      Passed on as it is.

    ny : float
      Passed on as it is.

    nz : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glNormal3f(GLfloat nx, GLfloat ny, GLfloat
    #      nz)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glNormal3fEfff', nx, ny, nz,
    )

  @overload(list)
  def glNormal3dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glNormal3dv(const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glNormal3dv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glNormal3dv(const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glNormal3dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float, float)
  def glNormal3d(self, nx: float, ny: float, nz: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glNormal3d(GLdouble nx, GLdouble
    ny, GLdouble nz)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glNormal3d

    Parameters
    ----------

    nx : float
      Passed on as it is.

    ny : float
      Passed on as it is.

    nz : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glNormal3d(GLdouble nx, GLdouble ny,
    #      GLdouble nz)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glNormal3dEddd', nx, ny, nz,
    )

  @overload(list)
  def glNormal3bv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glNormal3bv(const GLbyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glNormal3bv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glNormal3bv(const GLbyte *v)
    v = (ctypes.c_byte * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glNormal3bvEPKa',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glNormal3b(self, nx: int, ny: int, nz: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glNormal3b(GLbyte nx, GLbyte ny,
    GLbyte nz)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glNormal3b

    Parameters
    ----------

    nx : int
      Passed on as it is.

    ny : int
      Passed on as it is.

    nz : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glNormal3b(GLbyte nx, GLbyte ny, GLbyte nz)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glNormal3bEaaa', nx, ny, nz,
    )

  @overload(list)
  def glIndexsv(self, c: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glIndexsv(const GLshort *c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glIndexsv

    Parameters
    ----------

    c : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glIndexsv(const GLshort *c)
    c = (ctypes.c_short * len(c))(*c)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glIndexsvEPKs', ctypes.addressof(c),
    )

  @overload(int)
  def glIndexs(self, c: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glIndexs(GLshort c)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glIndexs

    Parameters
    ----------

    c : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glIndexs(GLshort c)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_18glIndexsEs', c)

  @overload(list)
  def glIndexiv(self, c: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glIndexiv(const GLint *c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glIndexiv

    Parameters
    ----------

    c : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glIndexiv(const GLint *c)
    c = (ctypes.c_int * len(c))(*c)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glIndexivEPKi', ctypes.addressof(c),
    )

  @overload(int)
  def glIndexi(self, c: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glIndexi(GLint c)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glIndexi

    Parameters
    ----------

    c : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glIndexi(GLint c)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_18glIndexiEi', c)

  @overload(list)
  def glIndexfv(self, c: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glIndexfv(const GLfloat *c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glIndexfv

    Parameters
    ----------

    c : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glIndexfv(const GLfloat *c)
    c = (ctypes.c_float * len(c))(*c)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glIndexfvEPKf', ctypes.addressof(c),
    )

  @overload(float)
  def glIndexf(self, c: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glIndexf(GLfloat c)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glIndexf

    Parameters
    ----------

    c : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glIndexf(GLfloat c)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_18glIndexfEf', c)

  @overload(list)
  def glIndexdv(self, c: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glIndexdv(const GLdouble *c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glIndexdv

    Parameters
    ----------

    c : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glIndexdv(const GLdouble *c)
    c = (ctypes.c_double * len(c))(*c)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glIndexdvEPKd', ctypes.addressof(c),
    )

  @overload(float)
  def glIndexd(self, c: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glIndexd(GLdouble c)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glIndexd

    Parameters
    ----------

    c : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glIndexd(GLdouble c)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_18glIndexdEd', c)

  def glEnd(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glEnd()'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glEnd
    """
    #  void QOpenGLFunctions_2_1::glEnd()
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_15glEndEv')

  @overload(list)
  def glEdgeFlagv(self, flag: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glEdgeFlagv(const GLboolean
    *flag)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glEdgeFlagv

    Parameters
    ----------

    flag : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glEdgeFlagv(const GLboolean *flag)
    flag = (ctypes.c_ubyte * len(flag))(*flag)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glEdgeFlagvEPKh',
        ctypes.addressof(flag),
    )

  @overload(int)
  def glEdgeFlag(self, flag: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glEdgeFlag(GLboolean flag)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glEdgeFlag

    Parameters
    ----------

    flag : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glEdgeFlag(GLboolean flag)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_110glEdgeFlagEh', flag)

  @overload(list)
  def glColor4usv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor4usv(const GLushort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor4usv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glColor4usv(const GLushort *v)
    v = (ctypes.c_ushort * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glColor4usvEPKt',
        ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glColor4us(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor4us(GLushort red, GLushort
    green, GLushort blue, GLushort alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor4us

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
    #  void QOpenGLFunctions_2_1::glColor4us(GLushort red, GLushort green,
    #      GLushort blue, GLushort alpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glColor4usEtttt',
        red, green, blue, alpha,
    )

  @overload(list)
  def glColor4uiv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor4uiv(const GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor4uiv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glColor4uiv(const GLuint *v)
    v = (ctypes.c_uint * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glColor4uivEPKj',
        ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glColor4ui(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor4ui(GLuint red, GLuint
    green, GLuint blue, GLuint alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor4ui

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
    #  void QOpenGLFunctions_2_1::glColor4ui(GLuint red, GLuint green, GLuint
    #      blue, GLuint alpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glColor4uiEjjjj',
        red, green, blue, alpha,
    )

  @overload(list)
  def glColor4ubv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor4ubv(const GLubyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor4ubv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glColor4ubv(const GLubyte *v)
    v = (ctypes.c_ubyte * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glColor4ubvEPKh',
        ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glColor4ub(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor4ub(GLubyte red, GLubyte
    green, GLubyte blue, GLubyte alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor4ub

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
    #  void QOpenGLFunctions_2_1::glColor4ub(GLubyte red, GLubyte green,
    #      GLubyte blue, GLubyte alpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glColor4ubEhhhh',
        red, green, blue, alpha,
    )

  @overload(list)
  def glColor4sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor4sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor4sv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glColor4sv(const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glColor4svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glColor4s(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor4s(GLshort red, GLshort
    green, GLshort blue, GLshort alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor4s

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
    #  void QOpenGLFunctions_2_1::glColor4s(GLshort red, GLshort green,
    #      GLshort blue, GLshort alpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glColor4sEssss',
        red, green, blue, alpha,
    )

  @overload(list)
  def glColor4iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor4iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor4iv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glColor4iv(const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glColor4ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glColor4i(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor4i(GLint red, GLint green,
    GLint blue, GLint alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor4i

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
    #  void QOpenGLFunctions_2_1::glColor4i(GLint red, GLint green, GLint
    #      blue, GLint alpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glColor4iEiiii',
        red, green, blue, alpha,
    )

  @overload(list)
  def glColor4fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor4fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor4fv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glColor4fv(const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glColor4fvEPKf',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor4f(GLfloat red, GLfloat
    green, GLfloat blue, GLfloat alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor4f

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
    #  void QOpenGLFunctions_2_1::glColor4f(GLfloat red, GLfloat green,
    #      GLfloat blue, GLfloat alpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glColor4fEffff',
        red, green, blue, alpha,
    )

  @overload(list)
  def glColor4dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor4dv(const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor4dv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glColor4dv(const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glColor4dvEPKd',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor4d(GLdouble red, GLdouble
    green, GLdouble blue, GLdouble alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor4d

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
    #  void QOpenGLFunctions_2_1::glColor4d(GLdouble red, GLdouble green,
    #      GLdouble blue, GLdouble alpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glColor4dEdddd',
        red, green, blue, alpha,
    )

  @overload(list)
  def glColor4bv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor4bv(const GLbyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor4bv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glColor4bv(const GLbyte *v)
    v = (ctypes.c_byte * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glColor4bvEPKa',
        ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glColor4b(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor4b(GLbyte red, GLbyte
    green, GLbyte blue, GLbyte alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor4b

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
    #  void QOpenGLFunctions_2_1::glColor4b(GLbyte red, GLbyte green, GLbyte
    #      blue, GLbyte alpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glColor4bEaaaa',
        red, green, blue, alpha,
    )

  @overload(list)
  def glColor3usv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor3usv(const GLushort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor3usv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glColor3usv(const GLushort *v)
    v = (ctypes.c_ushort * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glColor3usvEPKt',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glColor3us(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor3us(GLushort red, GLushort
    green, GLushort blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor3us

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glColor3us(GLushort red, GLushort green,
    #      GLushort blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glColor3usEttt', red, green, blue,
    )

  @overload(list)
  def glColor3uiv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor3uiv(const GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor3uiv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glColor3uiv(const GLuint *v)
    v = (ctypes.c_uint * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glColor3uivEPKj',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glColor3ui(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor3ui(GLuint red, GLuint
    green, GLuint blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor3ui

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glColor3ui(GLuint red, GLuint green, GLuint
    #      blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glColor3uiEjjj', red, green, blue,
    )

  @overload(list)
  def glColor3ubv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor3ubv(const GLubyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor3ubv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glColor3ubv(const GLubyte *v)
    v = (ctypes.c_ubyte * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glColor3ubvEPKh',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glColor3ub(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor3ub(GLubyte red, GLubyte
    green, GLubyte blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor3ub

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glColor3ub(GLubyte red, GLubyte green,
    #      GLubyte blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glColor3ubEhhh', red, green, blue,
    )

  @overload(list)
  def glColor3sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor3sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor3sv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glColor3sv(const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glColor3svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glColor3s(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor3s(GLshort red, GLshort
    green, GLshort blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor3s

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glColor3s(GLshort red, GLshort green,
    #      GLshort blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glColor3sEsss', red, green, blue,
    )

  @overload(list)
  def glColor3iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor3iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor3iv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glColor3iv(const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glColor3ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glColor3i(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor3i(GLint red, GLint green,
    GLint blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor3i

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glColor3i(GLint red, GLint green, GLint
    #      blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glColor3iEiii', red, green, blue,
    )

  @overload(list)
  def glColor3fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor3fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor3fv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glColor3fv(const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glColor3fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float, float)
  def glColor3f(self, red: float, green: float, blue: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor3f(GLfloat red, GLfloat
    green, GLfloat blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor3f

    Parameters
    ----------

    red : float
      Passed on as it is.

    green : float
      Passed on as it is.

    blue : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glColor3f(GLfloat red, GLfloat green,
    #      GLfloat blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glColor3fEfff', red, green, blue,
    )

  @overload(list)
  def glColor3dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor3dv(const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor3dv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glColor3dv(const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glColor3dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float, float)
  def glColor3d(self, red: float, green: float, blue: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor3d(GLdouble red, GLdouble
    green, GLdouble blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor3d

    Parameters
    ----------

    red : float
      Passed on as it is.

    green : float
      Passed on as it is.

    blue : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glColor3d(GLdouble red, GLdouble green,
    #      GLdouble blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glColor3dEddd', red, green, blue,
    )

  @overload(list)
  def glColor3bv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor3bv(const GLbyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor3bv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glColor3bv(const GLbyte *v)
    v = (ctypes.c_byte * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glColor3bvEPKa',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glColor3b(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColor3b(GLbyte red, GLbyte
    green, GLbyte blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColor3b

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glColor3b(GLbyte red, GLbyte green, GLbyte
    #      blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glColor3bEaaa', red, green, blue,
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glBitmap(GLsizei width, GLsizei
    height, GLfloat xorig, GLfloat yorig, GLfloat xmove, GLfloat ymove, const
    GLubyte *bitmap)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glBitmap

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
    #  void QOpenGLFunctions_2_1::glBitmap(GLsizei width, GLsizei height,
    #      GLfloat xorig, GLfloat yorig, GLfloat xmove, GLfloat ymove, const
    #      GLubyte *bitmap)
    bitmap = (ctypes.c_ubyte * len(bitmap))(*bitmap)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_18glBitmapEiiffffPKh',
        width, height, xorig, yorig, xmove, ymove, ctypes.addressof(bitmap),
    )

  @overload(int)
  def glBegin(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glBegin(GLenum mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glBegin

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glBegin(GLenum mode)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_17glBeginEj', mode)

  @overload(int)
  def glListBase(self, base: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glListBase(GLuint base)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glListBase

    Parameters
    ----------

    base : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glListBase(GLuint base)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_110glListBaseEj', base)

  @overload(int)
  def glGenLists(self, range: int) -> int:
    """
    Calls Qt's 'GLuint QOpenGLFunctions_2_1::glGenLists(GLsizei range)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGenLists

    Parameters
    ----------

    range : int
      Passed on as it is.
    """
    #  GLuint QOpenGLFunctions_2_1::glGenLists(GLsizei range)
    return self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_110glGenListsEi', range,
    )

  @overload(int, int)
  def glDeleteLists(self, list: int, range: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glDeleteLists(GLuint list, GLsizei
    range)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glDeleteLists

    Parameters
    ----------

    list : int
      Passed on as it is.

    range : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glDeleteLists(GLuint list, GLsizei range)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glDeleteListsEji', list, range,
    )

  @overload(int)
  def glCallList(self, list: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glCallList(GLuint list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glCallList

    Parameters
    ----------

    list : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glCallList(GLuint list)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_110glCallListEj', list)

  def glEndList(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glEndList()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glEndList
    """
    #  void QOpenGLFunctions_2_1::glEndList()
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_2_19glEndListEv')

  @overload(int, int)
  def glNewList(self, list: int, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glNewList(GLuint list, GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glNewList

    Parameters
    ----------

    list : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glNewList(GLuint list, GLenum mode)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_19glNewListEjj', list, mode,
    )

  @overload(int)
  def glPushClientAttrib(self, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glPushClientAttrib(GLbitfield
    mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glPushClientAttrib

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glPushClientAttrib(GLbitfield mask)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glPushClientAttribEj', mask,
    )

  def glPopClientAttrib(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glPopClientAttrib()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glPopClientAttrib
    """
    #  void QOpenGLFunctions_2_1::glPopClientAttrib()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glPopClientAttribEv',
    )

  @overload(int, list, list)
  def glPrioritizeTextures(
      self,
      n: int,
      textures: list,
      priorities: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glPrioritizeTextures(GLsizei n,
    const GLuint *textures, const GLfloat *priorities)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glPrioritizeTextures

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
    #  void QOpenGLFunctions_2_1::glPrioritizeTextures(GLsizei n, const
    #      GLuint *textures, const GLfloat *priorities)
    textures = (ctypes.c_uint * len(textures))(*textures)
    priorities = (ctypes.c_float * len(priorities))(*priorities)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_120glPrioritizeTexturesEiPKjPKf',
        n, ctypes.addressof(textures), ctypes.addressof(priorities),
    )

  @overload(int, list)
  def glAreTexturesResident(self, n: int, textures: list) -> Tuple[int, int]:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_2_1::glAreTexturesResident(GLsizei
    n, const GLuint *textures, GLboolean *residences)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glAreTexturesResident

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
    #  GLboolean QOpenGLFunctions_2_1::glAreTexturesResident(GLsizei n, const
    #      GLuint *textures, GLboolean *residences)
    textures = (ctypes.c_uint * len(textures))(*textures)
    residences = ctypes.c_ubyte()
    given = self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_121glAreTexturesResidentEiPKjPh',
        n, ctypes.addressof(textures), ctypes.addressof(residences),
    )
    return given, residences.value

  @overload(int)
  def glEnableClientState(self, array: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glEnableClientState(GLenum
    array)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glEnableClientState

    Parameters
    ----------

    array : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glEnableClientState(GLenum array)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_119glEnableClientStateEj', array,
    )

  @overload(int)
  def glDisableClientState(self, array: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glDisableClientState(GLenum
    array)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glDisableClientState

    Parameters
    ----------

    array : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glDisableClientState(GLenum array)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_120glDisableClientStateEj', array,
    )

  @overload(int)
  def glArrayElement(self, i: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glArrayElement(GLint i)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glArrayElement

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glArrayElement(GLint i)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glArrayElementEi', i,
    )

  @overload(int)
  def glResetMinmax(self, target: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glResetMinmax(GLenum target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glResetMinmax

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glResetMinmax(GLenum target)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glResetMinmaxEj', target,
    )

  @overload(int)
  def glResetHistogram(self, target: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glResetHistogram(GLenum target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glResetHistogram

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glResetHistogram(GLenum target)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_116glResetHistogramEj', target,
    )

  @overload(int, int, int)
  def glMinmax(self, target: int, internalformat: int, sink: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMinmax(GLenum target, GLenum
    internalformat, GLboolean sink)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMinmax

    Parameters
    ----------

    target : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    sink : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glMinmax(GLenum target, GLenum
    #      internalformat, GLboolean sink)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_18glMinmaxEjjh',
        target, internalformat, sink,
    )

  @overload(int, int, int, int)
  def glHistogram(
      self,
      target: int,
      width: int,
      internalformat: int,
      sink: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glHistogram(GLenum target, GLsizei
    width, GLenum internalformat, GLboolean sink)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glHistogram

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
    #  void QOpenGLFunctions_2_1::glHistogram(GLenum target, GLsizei width,
    #      GLenum internalformat, GLboolean sink)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glHistogramEjijh',
        target, width, internalformat, sink,
    )

  @overload(int, int)
  def glGetMinmaxParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetMinmaxParameteriv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetMinmaxParameteriv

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
    #  void QOpenGLFunctions_2_1::glGetMinmaxParameteriv(GLenum target,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_122glGetMinmaxParameterivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetMinmaxParameterfv(self, target: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetMinmaxParameterfv(GLenum
    target, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glGetMinmaxParameterfv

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
    #  void QOpenGLFunctions_2_1::glGetMinmaxParameterfv(GLenum target,
    #      GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_122glGetMinmaxParameterfvEjjPf',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetHistogramParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetHistogramParameteriv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html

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
    #  void QOpenGLFunctions_2_1::glGetHistogramParameteriv(GLenum target,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_125glGetHistogramParameterivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetHistogramParameterfv(self, target: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetHistogramParameterfv(GLenum
    target, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html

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
    #  void QOpenGLFunctions_2_1::glGetHistogramParameterfv(GLenum target,
    #      GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_125glGetHistogramParameterfvEjjPf',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetConvolutionParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetConvolutionParameteriv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html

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
    #  void QOpenGLFunctions_2_1::glGetConvolutionParameteriv(GLenum target,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_127glGetConvolutionParameterivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetConvolutionParameterfv(self, target: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetConvolutionParameterfv(GLenum
    target, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html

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
    #  void QOpenGLFunctions_2_1::glGetConvolutionParameterfv(GLenum target,
    #      GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_127glGetConvolutionParameterfvEjjPf',
        target, pname, ctypes.addressof(params),
    )
    return params.value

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
    Calls Qt's 'void QOpenGLFunctions_2_1::glCopyConvolutionFilter2D(GLenum
    target, GLenum internalformat, GLint x, GLint y, GLsizei width, GLsizei
    height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html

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
    #  void QOpenGLFunctions_2_1::glCopyConvolutionFilter2D(GLenum target,
    #      GLenum internalformat, GLint x, GLint y, GLsizei width, GLsizei
    #      height)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_125glCopyConvolutionFilter2DEjjiiii',
        target, internalformat, x, y, width, height,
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glCopyConvolutionFilter1D(GLenum
    target, GLenum internalformat, GLint x, GLint y, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html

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
    #  void QOpenGLFunctions_2_1::glCopyConvolutionFilter1D(GLenum target,
    #      GLenum internalformat, GLint x, GLint y, GLsizei width)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_125glCopyConvolutionFilter1DEjjiii',
        target, internalformat, x, y, width,
    )

  @overload(int, int, list)
  def glConvolutionParameteriv(
      self,
      target: int,
      pname: int,
      params: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glConvolutionParameteriv(GLenum
    target, GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glConvolutionParameteriv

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
    #  void QOpenGLFunctions_2_1::glConvolutionParameteriv(GLenum target,
    #      GLenum pname, const GLint *params)
    params = (ctypes.c_int * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_124glConvolutionParameterivEjjPKi',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glConvolutionParameteri(GLenum
    target, GLenum pname, GLint params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glConvolutionParameteri

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glConvolutionParameteri(GLenum target,
    #      GLenum pname, GLint params)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_123glConvolutionParameteriEjji',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glConvolutionParameterfv(GLenum
    target, GLenum pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glConvolutionParameterfv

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
    #  void QOpenGLFunctions_2_1::glConvolutionParameterfv(GLenum target,
    #      GLenum pname, const GLfloat *params)
    params = (ctypes.c_float * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_124glConvolutionParameterfvEjjPKf',
        target, pname, ctypes.addressof(params),
    )

  @overload(int, int, float)
  def glConvolutionParameterf(
      self,
      target: int,
      pname: int,
      params: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glConvolutionParameterf(GLenum
    target, GLenum pname, GLfloat params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glConvolutionParameterf

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glConvolutionParameterf(GLenum target,
    #      GLenum pname, GLfloat params)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_123glConvolutionParameterfEjjf',
        target, pname, params,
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glCopyColorSubTable(GLenum target,
    GLsizei start, GLint x, GLint y, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glCopyColorSubTable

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
    #  void QOpenGLFunctions_2_1::glCopyColorSubTable(GLenum target, GLsizei
    #      start, GLint x, GLint y, GLsizei width)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_119glCopyColorSubTableEjiiii',
        target, start, x, y, width,
    )

  @overload(int, int)
  def glGetColorTableParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetColorTableParameteriv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html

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
    #  void QOpenGLFunctions_2_1::glGetColorTableParameteriv(GLenum target,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_126glGetColorTableParameterivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetColorTableParameterfv(self, target: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glGetColorTableParameterfv(GLenum
    target, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html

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
    #  void QOpenGLFunctions_2_1::glGetColorTableParameterfv(GLenum target,
    #      GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_126glGetColorTableParameterfvEjjPf',
        target, pname, ctypes.addressof(params),
    )
    return params.value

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
    Calls Qt's 'void QOpenGLFunctions_2_1::glCopyColorTable(GLenum target,
    GLenum internalformat, GLint x, GLint y, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glCopyColorTable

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
    #  void QOpenGLFunctions_2_1::glCopyColorTable(GLenum target, GLenum
    #      internalformat, GLint x, GLint y, GLsizei width)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_116glCopyColorTableEjjiii',
        target, internalformat, x, y, width,
    )

  @overload(int, int, list)
  def glColorTableParameteriv(
      self,
      target: int,
      pname: int,
      params: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColorTableParameteriv(GLenum
    target, GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColorTableParameteriv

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
    #  void QOpenGLFunctions_2_1::glColorTableParameteriv(GLenum target,
    #      GLenum pname, const GLint *params)
    params = (ctypes.c_int * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_123glColorTableParameterivEjjPKi',
        target, pname, ctypes.addressof(params),
    )

  @overload(int, int, list)
  def glColorTableParameterfv(
      self,
      target: int,
      pname: int,
      params: list,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glColorTableParameterfv(GLenum
    target, GLenum pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glColorTableParameterfv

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
    #  void QOpenGLFunctions_2_1::glColorTableParameterfv(GLenum target,
    #      GLenum pname, const GLfloat *params)
    params = (ctypes.c_float * len(params))(*params)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_123glColorTableParameterfvEjjPKf',
        target, pname, ctypes.addressof(params),
    )

  @overload(list)
  def glMultTransposeMatrixd(self, m: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultTransposeMatrixd(const
    GLdouble *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultTransposeMatrixd

    Parameters
    ----------

    m : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glMultTransposeMatrixd(const GLdouble *m)
    m = (ctypes.c_double * len(m))(*m)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_122glMultTransposeMatrixdEPKd',
        ctypes.addressof(m),
    )

  @overload(list)
  def glMultTransposeMatrixf(self, m: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultTransposeMatrixf(const
    GLfloat *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultTransposeMatrixf

    Parameters
    ----------

    m : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glMultTransposeMatrixf(const GLfloat *m)
    m = (ctypes.c_float * len(m))(*m)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_122glMultTransposeMatrixfEPKf',
        ctypes.addressof(m),
    )

  @overload(list)
  def glLoadTransposeMatrixd(self, m: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glLoadTransposeMatrixd(const
    GLdouble *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glLoadTransposeMatrixd

    Parameters
    ----------

    m : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glLoadTransposeMatrixd(const GLdouble *m)
    m = (ctypes.c_double * len(m))(*m)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_122glLoadTransposeMatrixdEPKd',
        ctypes.addressof(m),
    )

  @overload(list)
  def glLoadTransposeMatrixf(self, m: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glLoadTransposeMatrixf(const
    GLfloat *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glLoadTransposeMatrixf

    Parameters
    ----------

    m : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glLoadTransposeMatrixf(const GLfloat *m)
    m = (ctypes.c_float * len(m))(*m)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_122glLoadTransposeMatrixfEPKf',
        ctypes.addressof(m),
    )

  @overload(int, list)
  def glMultiTexCoord4sv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord4sv(GLenum target,
    const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord4sv

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glMultiTexCoord4sv(GLenum target, const
    #      GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glMultiTexCoord4svEjPKs',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord4s(GLenum target,
    GLshort s, GLshort t, GLshort r, GLshort q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord4s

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
    #  void QOpenGLFunctions_2_1::glMultiTexCoord4s(GLenum target, GLshort s,
    #      GLshort t, GLshort r, GLshort q)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glMultiTexCoord4sEjssss',
        target, s, t, r, q,
    )

  @overload(int, list)
  def glMultiTexCoord4iv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord4iv(GLenum target,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord4iv

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glMultiTexCoord4iv(GLenum target, const
    #      GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glMultiTexCoord4ivEjPKi',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord4i(GLenum target,
    GLint s, GLint t, GLint r, GLint q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord4i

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
    #  void QOpenGLFunctions_2_1::glMultiTexCoord4i(GLenum target, GLint s,
    #      GLint t, GLint r, GLint q)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glMultiTexCoord4iEjiiii',
        target, s, t, r, q,
    )

  @overload(int, list)
  def glMultiTexCoord4fv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord4fv(GLenum target,
    const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord4fv

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glMultiTexCoord4fv(GLenum target, const
    #      GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glMultiTexCoord4fvEjPKf',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord4f(GLenum target,
    GLfloat s, GLfloat t, GLfloat r, GLfloat q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord4f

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
    #  void QOpenGLFunctions_2_1::glMultiTexCoord4f(GLenum target, GLfloat s,
    #      GLfloat t, GLfloat r, GLfloat q)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glMultiTexCoord4fEjffff',
        target, s, t, r, q,
    )

  @overload(int, list)
  def glMultiTexCoord4dv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord4dv(GLenum target,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord4dv

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glMultiTexCoord4dv(GLenum target, const
    #      GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glMultiTexCoord4dvEjPKd',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord4d(GLenum target,
    GLdouble s, GLdouble t, GLdouble r, GLdouble q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord4d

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
    #  void QOpenGLFunctions_2_1::glMultiTexCoord4d(GLenum target, GLdouble
    #      s, GLdouble t, GLdouble r, GLdouble q)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glMultiTexCoord4dEjdddd',
        target, s, t, r, q,
    )

  @overload(int, list)
  def glMultiTexCoord3sv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord3sv(GLenum target,
    const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord3sv

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glMultiTexCoord3sv(GLenum target, const
    #      GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glMultiTexCoord3svEjPKs',
        target, ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glMultiTexCoord3s(self, target: int, s: int, t: int, r: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord3s(GLenum target,
    GLshort s, GLshort t, GLshort r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord3s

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
    #  void QOpenGLFunctions_2_1::glMultiTexCoord3s(GLenum target, GLshort s,
    #      GLshort t, GLshort r)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glMultiTexCoord3sEjsss',
        target, s, t, r,
    )

  @overload(int, list)
  def glMultiTexCoord3iv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord3iv(GLenum target,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord3iv

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glMultiTexCoord3iv(GLenum target, const
    #      GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glMultiTexCoord3ivEjPKi',
        target, ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glMultiTexCoord3i(self, target: int, s: int, t: int, r: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord3i(GLenum target,
    GLint s, GLint t, GLint r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord3i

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
    #  void QOpenGLFunctions_2_1::glMultiTexCoord3i(GLenum target, GLint s,
    #      GLint t, GLint r)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glMultiTexCoord3iEjiii',
        target, s, t, r,
    )

  @overload(int, list)
  def glMultiTexCoord3fv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord3fv(GLenum target,
    const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord3fv

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glMultiTexCoord3fv(GLenum target, const
    #      GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glMultiTexCoord3fvEjPKf',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord3f(GLenum target,
    GLfloat s, GLfloat t, GLfloat r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord3f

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
    #  void QOpenGLFunctions_2_1::glMultiTexCoord3f(GLenum target, GLfloat s,
    #      GLfloat t, GLfloat r)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glMultiTexCoord3fEjfff',
        target, s, t, r,
    )

  @overload(int, list)
  def glMultiTexCoord3dv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord3dv(GLenum target,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord3dv

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glMultiTexCoord3dv(GLenum target, const
    #      GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glMultiTexCoord3dvEjPKd',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord3d(GLenum target,
    GLdouble s, GLdouble t, GLdouble r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord3d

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
    #  void QOpenGLFunctions_2_1::glMultiTexCoord3d(GLenum target, GLdouble
    #      s, GLdouble t, GLdouble r)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glMultiTexCoord3dEjddd',
        target, s, t, r,
    )

  @overload(int, list)
  def glMultiTexCoord2sv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord2sv(GLenum target,
    const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord2sv

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glMultiTexCoord2sv(GLenum target, const
    #      GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glMultiTexCoord2svEjPKs',
        target, ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glMultiTexCoord2s(self, target: int, s: int, t: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord2s(GLenum target,
    GLshort s, GLshort t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord2s

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glMultiTexCoord2s(GLenum target, GLshort s,
    #      GLshort t)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glMultiTexCoord2sEjss',
        target, s, t,
    )

  @overload(int, list)
  def glMultiTexCoord2iv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord2iv(GLenum target,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord2iv

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glMultiTexCoord2iv(GLenum target, const
    #      GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glMultiTexCoord2ivEjPKi',
        target, ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glMultiTexCoord2i(self, target: int, s: int, t: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord2i(GLenum target,
    GLint s, GLint t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord2i

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glMultiTexCoord2i(GLenum target, GLint s,
    #      GLint t)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glMultiTexCoord2iEjii',
        target, s, t,
    )

  @overload(int, list)
  def glMultiTexCoord2fv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord2fv(GLenum target,
    const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord2fv

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glMultiTexCoord2fv(GLenum target, const
    #      GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glMultiTexCoord2fvEjPKf',
        target, ctypes.addressof(v),
    )

  @overload(int, float, float)
  def glMultiTexCoord2f(self, target: int, s: float, t: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord2f(GLenum target,
    GLfloat s, GLfloat t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord2f

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glMultiTexCoord2f(GLenum target, GLfloat s,
    #      GLfloat t)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glMultiTexCoord2fEjff',
        target, s, t,
    )

  @overload(int, list)
  def glMultiTexCoord2dv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord2dv(GLenum target,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord2dv

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glMultiTexCoord2dv(GLenum target, const
    #      GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glMultiTexCoord2dvEjPKd',
        target, ctypes.addressof(v),
    )

  @overload(int, float, float)
  def glMultiTexCoord2d(self, target: int, s: float, t: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord2d(GLenum target,
    GLdouble s, GLdouble t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord2d

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glMultiTexCoord2d(GLenum target, GLdouble
    #      s, GLdouble t)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glMultiTexCoord2dEjdd',
        target, s, t,
    )

  @overload(int, list)
  def glMultiTexCoord1sv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord1sv(GLenum target,
    const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord1sv

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glMultiTexCoord1sv(GLenum target, const
    #      GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glMultiTexCoord1svEjPKs',
        target, ctypes.addressof(v),
    )

  @overload(int, int)
  def glMultiTexCoord1s(self, target: int, s: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord1s(GLenum target,
    GLshort s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord1s

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glMultiTexCoord1s(GLenum target, GLshort s)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glMultiTexCoord1sEjs', target, s,
    )

  @overload(int, list)
  def glMultiTexCoord1iv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord1iv(GLenum target,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord1iv

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glMultiTexCoord1iv(GLenum target, const
    #      GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glMultiTexCoord1ivEjPKi',
        target, ctypes.addressof(v),
    )

  @overload(int, int)
  def glMultiTexCoord1i(self, target: int, s: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord1i(GLenum target,
    GLint s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord1i

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glMultiTexCoord1i(GLenum target, GLint s)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glMultiTexCoord1iEji', target, s,
    )

  @overload(int, list)
  def glMultiTexCoord1fv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord1fv(GLenum target,
    const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord1fv

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glMultiTexCoord1fv(GLenum target, const
    #      GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glMultiTexCoord1fvEjPKf',
        target, ctypes.addressof(v),
    )

  @overload(int, float)
  def glMultiTexCoord1f(self, target: int, s: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord1f(GLenum target,
    GLfloat s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord1f

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glMultiTexCoord1f(GLenum target, GLfloat s)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glMultiTexCoord1fEjf', target, s,
    )

  @overload(int, list)
  def glMultiTexCoord1dv(self, target: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord1dv(GLenum target,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord1dv

    Parameters
    ----------

    target : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glMultiTexCoord1dv(GLenum target, const
    #      GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glMultiTexCoord1dvEjPKd',
        target, ctypes.addressof(v),
    )

  @overload(int, float)
  def glMultiTexCoord1d(self, target: int, s: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glMultiTexCoord1d(GLenum target,
    GLdouble s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glMultiTexCoord1d

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glMultiTexCoord1d(GLenum target, GLdouble
    #      s)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glMultiTexCoord1dEjd', target, s,
    )

  @overload(int)
  def glClientActiveTexture(self, texture: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glClientActiveTexture(GLenum
    texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glClientActiveTexture

    Parameters
    ----------

    texture : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glClientActiveTexture(GLenum texture)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_121glClientActiveTextureEj', texture,
    )

  @overload(list)
  def glWindowPos3sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glWindowPos3sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glWindowPos3sv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glWindowPos3sv(const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glWindowPos3svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glWindowPos3s(self, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glWindowPos3s(GLshort x, GLshort
    y, GLshort z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glWindowPos3s

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glWindowPos3s(GLshort x, GLshort y, GLshort
    #      z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glWindowPos3sEsss', x, y, z,
    )

  @overload(list)
  def glWindowPos3iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glWindowPos3iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glWindowPos3iv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glWindowPos3iv(const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glWindowPos3ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glWindowPos3i(self, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glWindowPos3i(GLint x, GLint y,
    GLint z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glWindowPos3i

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glWindowPos3i(GLint x, GLint y, GLint z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glWindowPos3iEiii', x, y, z,
    )

  @overload(list)
  def glWindowPos3fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glWindowPos3fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glWindowPos3fv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glWindowPos3fv(const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glWindowPos3fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float, float)
  def glWindowPos3f(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glWindowPos3f(GLfloat x, GLfloat
    y, GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glWindowPos3f

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glWindowPos3f(GLfloat x, GLfloat y, GLfloat
    #      z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glWindowPos3fEfff', x, y, z,
    )

  @overload(list)
  def glWindowPos3dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glWindowPos3dv(const GLdouble
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glWindowPos3dv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glWindowPos3dv(const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glWindowPos3dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float, float)
  def glWindowPos3d(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glWindowPos3d(GLdouble x, GLdouble
    y, GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glWindowPos3d

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glWindowPos3d(GLdouble x, GLdouble y,
    #      GLdouble z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glWindowPos3dEddd', x, y, z,
    )

  @overload(list)
  def glWindowPos2sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glWindowPos2sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glWindowPos2sv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glWindowPos2sv(const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glWindowPos2svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int)
  def glWindowPos2s(self, x: int, y: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glWindowPos2s(GLshort x, GLshort
    y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glWindowPos2s

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glWindowPos2s(GLshort x, GLshort y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glWindowPos2sEss', x, y,
    )

  @overload(list)
  def glWindowPos2iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glWindowPos2iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glWindowPos2iv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glWindowPos2iv(const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glWindowPos2ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int)
  def glWindowPos2i(self, x: int, y: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glWindowPos2i(GLint x, GLint y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glWindowPos2i

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glWindowPos2i(GLint x, GLint y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glWindowPos2iEii', x, y,
    )

  @overload(list)
  def glWindowPos2fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glWindowPos2fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glWindowPos2fv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glWindowPos2fv(const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glWindowPos2fvEPKf',
        ctypes.addressof(v),
    )

  @overload(float, float)
  def glWindowPos2f(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glWindowPos2f(GLfloat x, GLfloat
    y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glWindowPos2f

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glWindowPos2f(GLfloat x, GLfloat y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glWindowPos2fEff', x, y,
    )

  @overload(list)
  def glWindowPos2dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glWindowPos2dv(const GLdouble
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glWindowPos2dv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glWindowPos2dv(const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_114glWindowPos2dvEPKd',
        ctypes.addressof(v),
    )

  @overload(float, float)
  def glWindowPos2d(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glWindowPos2d(GLdouble x, GLdouble
    y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glWindowPos2d

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glWindowPos2d(GLdouble x, GLdouble y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_113glWindowPos2dEdd', x, y,
    )

  @overload(list)
  def glSecondaryColor3usv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glSecondaryColor3usv(const
    GLushort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glSecondaryColor3usv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glSecondaryColor3usv(const GLushort *v)
    v = (ctypes.c_ushort * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_120glSecondaryColor3usvEPKt',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glSecondaryColor3us(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glSecondaryColor3us(GLushort red,
    GLushort green, GLushort blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glSecondaryColor3us

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glSecondaryColor3us(GLushort red, GLushort
    #      green, GLushort blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_119glSecondaryColor3usEttt',
        red, green, blue,
    )

  @overload(list)
  def glSecondaryColor3uiv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glSecondaryColor3uiv(const GLuint
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glSecondaryColor3uiv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glSecondaryColor3uiv(const GLuint *v)
    v = (ctypes.c_uint * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_120glSecondaryColor3uivEPKj',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glSecondaryColor3ui(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glSecondaryColor3ui(GLuint red,
    GLuint green, GLuint blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glSecondaryColor3ui

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glSecondaryColor3ui(GLuint red, GLuint
    #      green, GLuint blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_119glSecondaryColor3uiEjjj',
        red, green, blue,
    )

  @overload(list)
  def glSecondaryColor3ubv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glSecondaryColor3ubv(const GLubyte
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glSecondaryColor3ubv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glSecondaryColor3ubv(const GLubyte *v)
    v = (ctypes.c_ubyte * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_120glSecondaryColor3ubvEPKh',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glSecondaryColor3ub(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glSecondaryColor3ub(GLubyte red,
    GLubyte green, GLubyte blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glSecondaryColor3ub

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glSecondaryColor3ub(GLubyte red, GLubyte
    #      green, GLubyte blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_119glSecondaryColor3ubEhhh',
        red, green, blue,
    )

  @overload(list)
  def glSecondaryColor3sv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glSecondaryColor3sv(const GLshort
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glSecondaryColor3sv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glSecondaryColor3sv(const GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_119glSecondaryColor3svEPKs',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glSecondaryColor3s(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glSecondaryColor3s(GLshort red,
    GLshort green, GLshort blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glSecondaryColor3s

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glSecondaryColor3s(GLshort red, GLshort
    #      green, GLshort blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glSecondaryColor3sEsss',
        red, green, blue,
    )

  @overload(list)
  def glSecondaryColor3iv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glSecondaryColor3iv(const GLint
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glSecondaryColor3iv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glSecondaryColor3iv(const GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_119glSecondaryColor3ivEPKi',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glSecondaryColor3i(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glSecondaryColor3i(GLint red,
    GLint green, GLint blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glSecondaryColor3i

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glSecondaryColor3i(GLint red, GLint green,
    #      GLint blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glSecondaryColor3iEiii',
        red, green, blue,
    )

  @overload(list)
  def glSecondaryColor3fv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glSecondaryColor3fv(const GLfloat
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glSecondaryColor3fv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glSecondaryColor3fv(const GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_119glSecondaryColor3fvEPKf',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glSecondaryColor3f(GLfloat red,
    GLfloat green, GLfloat blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glSecondaryColor3f

    Parameters
    ----------

    red : float
      Passed on as it is.

    green : float
      Passed on as it is.

    blue : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glSecondaryColor3f(GLfloat red, GLfloat
    #      green, GLfloat blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glSecondaryColor3fEfff',
        red, green, blue,
    )

  @overload(list)
  def glSecondaryColor3dv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glSecondaryColor3dv(const GLdouble
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glSecondaryColor3dv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glSecondaryColor3dv(const GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_119glSecondaryColor3dvEPKd',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glSecondaryColor3d(GLdouble red,
    GLdouble green, GLdouble blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glSecondaryColor3d

    Parameters
    ----------

    red : float
      Passed on as it is.

    green : float
      Passed on as it is.

    blue : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glSecondaryColor3d(GLdouble red, GLdouble
    #      green, GLdouble blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glSecondaryColor3dEddd',
        red, green, blue,
    )

  @overload(list)
  def glSecondaryColor3bv(self, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glSecondaryColor3bv(const GLbyte
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glSecondaryColor3bv

    Parameters
    ----------

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glSecondaryColor3bv(const GLbyte *v)
    v = (ctypes.c_byte * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_119glSecondaryColor3bvEPKa',
        ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glSecondaryColor3b(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glSecondaryColor3b(GLbyte red,
    GLbyte green, GLbyte blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glSecondaryColor3b

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glSecondaryColor3b(GLbyte red, GLbyte
    #      green, GLbyte blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glSecondaryColor3bEaaa',
        red, green, blue,
    )

  @overload(list)
  def glFogCoorddv(self, coord: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glFogCoorddv(const GLdouble
    *coord)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glFogCoorddv

    Parameters
    ----------

    coord : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glFogCoorddv(const GLdouble *coord)
    coord = (ctypes.c_double * len(coord))(*coord)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glFogCoorddvEPKd',
        ctypes.addressof(coord),
    )

  @overload(float)
  def glFogCoordd(self, coord: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glFogCoordd(GLdouble coord)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glFogCoordd

    Parameters
    ----------

    coord : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glFogCoordd(GLdouble coord)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glFogCoorddEd', coord,
    )

  @overload(list)
  def glFogCoordfv(self, coord: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glFogCoordfv(const GLfloat
    *coord)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glFogCoordfv

    Parameters
    ----------

    coord : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glFogCoordfv(const GLfloat *coord)
    coord = (ctypes.c_float * len(coord))(*coord)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_112glFogCoordfvEPKf',
        ctypes.addressof(coord),
    )

  @overload(float)
  def glFogCoordf(self, coord: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glFogCoordf(GLfloat coord)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glFogCoordf

    Parameters
    ----------

    coord : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glFogCoordf(GLfloat coord)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_111glFogCoordfEf', coord,
    )

  @overload(int, list)
  def glVertexAttrib4usv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib4usv(GLuint index,
    const GLushort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib4usv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib4usv(GLuint index, const
    #      GLushort *v)
    v = (ctypes.c_ushort * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glVertexAttrib4usvEjPKt',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttrib4uiv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib4uiv(GLuint index,
    const GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib4uiv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib4uiv(GLuint index, const
    #      GLuint *v)
    v = (ctypes.c_uint * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glVertexAttrib4uivEjPKj',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttrib4ubv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib4ubv(GLuint index,
    const GLubyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib4ubv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib4ubv(GLuint index, const
    #      GLubyte *v)
    v = (ctypes.c_ubyte * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glVertexAttrib4ubvEjPKh',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttrib4sv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib4sv(GLuint index,
    const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib4sv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib4sv(GLuint index, const
    #      GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glVertexAttrib4svEjPKs',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib4s(GLuint index,
    GLshort x, GLshort y, GLshort z, GLshort w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib4s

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
    #  void QOpenGLFunctions_2_1::glVertexAttrib4s(GLuint index, GLshort x,
    #      GLshort y, GLshort z, GLshort w)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_116glVertexAttrib4sEjssss',
        index, x, y, z, w,
    )

  @overload(int, list)
  def glVertexAttrib4iv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib4iv(GLuint index,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib4iv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib4iv(GLuint index, const GLint
    #      *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glVertexAttrib4ivEjPKi',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttrib4fv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib4fv(GLuint index,
    const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib4fv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib4fv(GLuint index, const
    #      GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glVertexAttrib4fvEjPKf',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib4f(GLuint index,
    GLfloat x, GLfloat y, GLfloat z, GLfloat w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib4f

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
    #  void QOpenGLFunctions_2_1::glVertexAttrib4f(GLuint index, GLfloat x,
    #      GLfloat y, GLfloat z, GLfloat w)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_116glVertexAttrib4fEjffff',
        index, x, y, z, w,
    )

  @overload(int, list)
  def glVertexAttrib4dv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib4dv(GLuint index,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib4dv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib4dv(GLuint index, const
    #      GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glVertexAttrib4dvEjPKd',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib4d(GLuint index,
    GLdouble x, GLdouble y, GLdouble z, GLdouble w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib4d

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
    #  void QOpenGLFunctions_2_1::glVertexAttrib4d(GLuint index, GLdouble x,
    #      GLdouble y, GLdouble z, GLdouble w)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_116glVertexAttrib4dEjdddd',
        index, x, y, z, w,
    )

  @overload(int, list)
  def glVertexAttrib4bv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib4bv(GLuint index,
    const GLbyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib4bv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib4bv(GLuint index, const
    #      GLbyte *v)
    v = (ctypes.c_byte * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glVertexAttrib4bvEjPKa',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttrib4Nusv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib4Nusv(GLuint index,
    const GLushort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib4Nusv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib4Nusv(GLuint index, const
    #      GLushort *v)
    v = (ctypes.c_ushort * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_119glVertexAttrib4NusvEjPKt',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttrib4Nuiv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib4Nuiv(GLuint index,
    const GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib4Nuiv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib4Nuiv(GLuint index, const
    #      GLuint *v)
    v = (ctypes.c_uint * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_119glVertexAttrib4NuivEjPKj',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttrib4Nubv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib4Nubv(GLuint index,
    const GLubyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib4Nubv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib4Nubv(GLuint index, const
    #      GLubyte *v)
    v = (ctypes.c_ubyte * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_119glVertexAttrib4NubvEjPKh',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib4Nub(GLuint index,
    GLubyte x, GLubyte y, GLubyte z, GLubyte w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib4Nub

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
    #  void QOpenGLFunctions_2_1::glVertexAttrib4Nub(GLuint index, GLubyte x,
    #      GLubyte y, GLubyte z, GLubyte w)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glVertexAttrib4NubEjhhhh',
        index, x, y, z, w,
    )

  @overload(int, list)
  def glVertexAttrib4Nsv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib4Nsv(GLuint index,
    const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib4Nsv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib4Nsv(GLuint index, const
    #      GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glVertexAttrib4NsvEjPKs',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttrib4Niv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib4Niv(GLuint index,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib4Niv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib4Niv(GLuint index, const
    #      GLint *v)
    v = (ctypes.c_int * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glVertexAttrib4NivEjPKi',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttrib4Nbv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib4Nbv(GLuint index,
    const GLbyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib4Nbv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib4Nbv(GLuint index, const
    #      GLbyte *v)
    v = (ctypes.c_byte * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_118glVertexAttrib4NbvEjPKa',
        index, ctypes.addressof(v),
    )

  @overload(int, list)
  def glVertexAttrib3sv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib3sv(GLuint index,
    const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib3sv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib3sv(GLuint index, const
    #      GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glVertexAttrib3svEjPKs',
        index, ctypes.addressof(v),
    )

  @overload(int, int, int, int)
  def glVertexAttrib3s(self, index: int, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib3s(GLuint index,
    GLshort x, GLshort y, GLshort z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib3s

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
    #  void QOpenGLFunctions_2_1::glVertexAttrib3s(GLuint index, GLshort x,
    #      GLshort y, GLshort z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_116glVertexAttrib3sEjsss',
        index, x, y, z,
    )

  @overload(int, list)
  def glVertexAttrib3fv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib3fv(GLuint index,
    const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib3fv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib3fv(GLuint index, const
    #      GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glVertexAttrib3fvEjPKf',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib3f(GLuint index,
    GLfloat x, GLfloat y, GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib3f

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
    #  void QOpenGLFunctions_2_1::glVertexAttrib3f(GLuint index, GLfloat x,
    #      GLfloat y, GLfloat z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_116glVertexAttrib3fEjfff',
        index, x, y, z,
    )

  @overload(int, list)
  def glVertexAttrib3dv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib3dv(GLuint index,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib3dv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib3dv(GLuint index, const
    #      GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glVertexAttrib3dvEjPKd',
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
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib3d(GLuint index,
    GLdouble x, GLdouble y, GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib3d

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
    #  void QOpenGLFunctions_2_1::glVertexAttrib3d(GLuint index, GLdouble x,
    #      GLdouble y, GLdouble z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_116glVertexAttrib3dEjddd',
        index, x, y, z,
    )

  @overload(int, list)
  def glVertexAttrib2sv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib2sv(GLuint index,
    const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib2sv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib2sv(GLuint index, const
    #      GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glVertexAttrib2svEjPKs',
        index, ctypes.addressof(v),
    )

  @overload(int, int, int)
  def glVertexAttrib2s(self, index: int, x: int, y: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib2s(GLuint index,
    GLshort x, GLshort y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib2s

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib2s(GLuint index, GLshort x,
    #      GLshort y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_116glVertexAttrib2sEjss', index, x, y,
    )

  @overload(int, list)
  def glVertexAttrib2fv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib2fv(GLuint index,
    const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib2fv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib2fv(GLuint index, const
    #      GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glVertexAttrib2fvEjPKf',
        index, ctypes.addressof(v),
    )

  @overload(int, float, float)
  def glVertexAttrib2f(self, index: int, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib2f(GLuint index,
    GLfloat x, GLfloat y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib2f

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib2f(GLuint index, GLfloat x,
    #      GLfloat y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_116glVertexAttrib2fEjff', index, x, y,
    )

  @overload(int, list)
  def glVertexAttrib2dv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib2dv(GLuint index,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib2dv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib2dv(GLuint index, const
    #      GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glVertexAttrib2dvEjPKd',
        index, ctypes.addressof(v),
    )

  @overload(int, float, float)
  def glVertexAttrib2d(self, index: int, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib2d(GLuint index,
    GLdouble x, GLdouble y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib2d

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib2d(GLuint index, GLdouble x,
    #      GLdouble y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_116glVertexAttrib2dEjdd', index, x, y,
    )

  @overload(int, list)
  def glVertexAttrib1sv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib1sv(GLuint index,
    const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib1sv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib1sv(GLuint index, const
    #      GLshort *v)
    v = (ctypes.c_short * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glVertexAttrib1svEjPKs',
        index, ctypes.addressof(v),
    )

  @overload(int, int)
  def glVertexAttrib1s(self, index: int, x: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib1s(GLuint index,
    GLshort x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib1s

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib1s(GLuint index, GLshort x)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_116glVertexAttrib1sEjs', index, x,
    )

  @overload(int, list)
  def glVertexAttrib1fv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib1fv(GLuint index,
    const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib1fv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib1fv(GLuint index, const
    #      GLfloat *v)
    v = (ctypes.c_float * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glVertexAttrib1fvEjPKf',
        index, ctypes.addressof(v),
    )

  @overload(int, float)
  def glVertexAttrib1f(self, index: int, x: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib1f(GLuint index,
    GLfloat x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib1f

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib1f(GLuint index, GLfloat x)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_116glVertexAttrib1fEjf', index, x,
    )

  @overload(int, list)
  def glVertexAttrib1dv(self, index: int, v: list) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib1dv(GLuint index,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib1dv

    Parameters
    ----------

    index : int
      Passed on as it is.

    v : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib1dv(GLuint index, const
    #      GLdouble *v)
    v = (ctypes.c_double * len(v))(*v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_117glVertexAttrib1dvEjPKd',
        index, ctypes.addressof(v),
    )

  @overload(int, float)
  def glVertexAttrib1d(self, index: int, x: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_2_1::glVertexAttrib1d(GLuint index,
    GLdouble x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_1.html#glVertexAttrib1d

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_2_1::glVertexAttrib1d(GLuint index, GLdouble x)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_2_116glVertexAttrib1dEjd', index, x,
    )

  @staticmethod
  def glBindAttribLocation(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glBindAttribLocation(GLuint program,
    GLuint index, const GLchar *name)': takes the address of numbers,
    'GLchar', whose size is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glBindAttribLocation' has no cute function "
        "yet. Qt's 'void QOpenGLFunctions_2_1::glBindAttribLocation(GLuint "
        "program, GLuint index, const GLchar *name)': takes the address of "
        "numbers, 'GLchar', whose size is not the same on every system.")

  @staticmethod
  def glBufferData(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glBufferData(GLenum target, GLsizeiptr
    size, const GLvoid *data, GLenum usage)': names 'GLvoid', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glBufferData' has no cute function yet. Qt's "
        "'void QOpenGLFunctions_2_1::glBufferData(GLenum target, GLsizeiptr "
        "size, const GLvoid *data, GLenum usage)': names 'GLvoid', which "
        "has no cute class yet.")

  @staticmethod
  def glBufferSubData(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glBufferSubData(GLenum target, GLintptr
    offset, GLsizeiptr size, const GLvoid *data)': names 'GLvoid', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glBufferSubData' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_2_1::glBufferSubData(GLenum target, "
        "GLintptr offset, GLsizeiptr size, const GLvoid *data)': names "
        "'GLvoid', which has no cute class yet.")

  @staticmethod
  def glCallLists(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glCallLists(GLsizei n, GLenum type,
    const GLvoid *lists)': names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glCallLists' has no cute function yet. Qt's "
        "'void QOpenGLFunctions_2_1::glCallLists(GLsizei n, GLenum type, "
        "const GLvoid *lists)': names 'GLvoid', which has no cute class yet."
    )

  @staticmethod
  def glColorPointer(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glColorPointer(GLint size, GLenum type,
    GLsizei stride, const GLvoid *pointer)': names 'GLvoid', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glColorPointer' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_2_1::glColorPointer(GLint size, GLenum "
        "type, GLsizei stride, const GLvoid *pointer)': names 'GLvoid', "
        "which has no cute class yet.")

  @staticmethod
  def glColorSubTable(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glColorSubTable(GLenum target, GLsizei
    start, GLsizei count, GLenum format, GLenum type, const GLvoid *data)':
    names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glColorSubTable' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_2_1::glColorSubTable(GLenum target, "
        "GLsizei start, GLsizei count, GLenum format, GLenum type, const "
        "GLvoid *data)': names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glColorTable(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glColorTable(GLenum target, GLenum
    internalformat, GLsizei width, GLenum format, GLenum type, const GLvoid
    *table)': names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glColorTable' has no cute function yet. Qt's "
        "'void QOpenGLFunctions_2_1::glColorTable(GLenum target, GLenum "
        "internalformat, GLsizei width, GLenum format, GLenum type, const "
        "GLvoid *table)': names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glCompressedTexImage1D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glCompressedTexImage1D(GLenum target,
    GLint level, GLenum internalformat, GLsizei width, GLint border, GLsizei
    imageSize, const GLvoid *data)': names 'GLvoid', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glCompressedTexImage1D' has no cute function "
        "yet. Qt's 'void "
        "QOpenGLFunctions_2_1::glCompressedTexImage1D(GLenum target, GLint "
        "level, GLenum internalformat, GLsizei width, GLint border, GLsizei "
        "imageSize, const GLvoid *data)': names 'GLvoid', which has no cute "
        "class yet.")

  @staticmethod
  def glCompressedTexImage2D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glCompressedTexImage2D(GLenum target,
    GLint level, GLenum internalformat, GLsizei width, GLsizei height, GLint
    border, GLsizei imageSize, const GLvoid *data)': names 'GLvoid', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glCompressedTexImage2D' has no cute function "
        "yet. Qt's 'void "
        "QOpenGLFunctions_2_1::glCompressedTexImage2D(GLenum target, GLint "
        "level, GLenum internalformat, GLsizei width, GLsizei height, GLint "
        "border, GLsizei imageSize, const GLvoid *data)': names 'GLvoid', "
        "which has no cute class yet.")

  @staticmethod
  def glCompressedTexImage3D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glCompressedTexImage3D(GLenum target,
    GLint level, GLenum internalformat, GLsizei width, GLsizei height,
    GLsizei depth, GLint border, GLsizei imageSize, const GLvoid *data)':
    names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glCompressedTexImage3D' has no cute function "
        "yet. Qt's 'void "
        "QOpenGLFunctions_2_1::glCompressedTexImage3D(GLenum target, GLint "
        "level, GLenum internalformat, GLsizei width, GLsizei height, "
        "GLsizei depth, GLint border, GLsizei imageSize, const GLvoid "
        "*data)': names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glCompressedTexSubImage1D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glCompressedTexSubImage1D(GLenum target,
    GLint level, GLint xoffset, GLsizei width, GLenum format, GLsizei
    imageSize, const GLvoid *data)': names 'GLvoid', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glCompressedTexSubImage1D' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_2_1::glCompressedTexSubImage1D(GLenum target, "
        "GLint level, GLint xoffset, GLsizei width, GLenum format, GLsizei "
        "imageSize, const GLvoid *data)': names 'GLvoid', which has no cute "
        "class yet.")

  @staticmethod
  def glCompressedTexSubImage2D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glCompressedTexSubImage2D(GLenum target,
    GLint level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei height,
    GLenum format, GLsizei imageSize, const GLvoid *data)': names 'GLvoid',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glCompressedTexSubImage2D' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_2_1::glCompressedTexSubImage2D(GLenum target, "
        "GLint level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei "
        "height, GLenum format, GLsizei imageSize, const GLvoid *data)': "
        "names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glCompressedTexSubImage3D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glCompressedTexSubImage3D(GLenum target,
    GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei width,
    GLsizei height, GLsizei depth, GLenum format, GLsizei imageSize, const
    GLvoid *data)': names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glCompressedTexSubImage3D' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_2_1::glCompressedTexSubImage3D(GLenum target, "
        "GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei "
        "width, GLsizei height, GLsizei depth, GLenum format, GLsizei "
        "imageSize, const GLvoid *data)': names 'GLvoid', which has no cute "
        "class yet.")

  @staticmethod
  def glConvolutionFilter1D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glConvolutionFilter1D(GLenum target,
    GLenum internalformat, GLsizei width, GLenum format, GLenum type, const
    GLvoid *image)': names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glConvolutionFilter1D' has no cute function "
        "yet. Qt's 'void QOpenGLFunctions_2_1::glConvolutionFilter1D(GLenum "
        "target, GLenum internalformat, GLsizei width, GLenum format, "
        "GLenum type, const GLvoid *image)': names 'GLvoid', which has no "
        "cute class yet.")

  @staticmethod
  def glConvolutionFilter2D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glConvolutionFilter2D(GLenum target,
    GLenum internalformat, GLsizei width, GLsizei height, GLenum format,
    GLenum type, const GLvoid *image)': names 'GLvoid', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glConvolutionFilter2D' has no cute function "
        "yet. Qt's 'void QOpenGLFunctions_2_1::glConvolutionFilter2D(GLenum "
        "target, GLenum internalformat, GLsizei width, GLsizei height, "
        "GLenum format, GLenum type, const GLvoid *image)': names 'GLvoid', "
        "which has no cute class yet.")

  @staticmethod
  def glDrawElements(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glDrawElements(GLenum mode, GLsizei
    count, GLenum type, const GLvoid *indices)': names 'GLvoid', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glDrawElements' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_2_1::glDrawElements(GLenum mode, "
        "GLsizei count, GLenum type, const GLvoid *indices)': names "
        "'GLvoid', which has no cute class yet.")

  @staticmethod
  def glDrawPixels(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glDrawPixels(GLsizei width, GLsizei
    height, GLenum format, GLenum type, const GLvoid *pixels)': names
    'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glDrawPixels' has no cute function yet. Qt's "
        "'void QOpenGLFunctions_2_1::glDrawPixels(GLsizei width, GLsizei "
        "height, GLenum format, GLenum type, const GLvoid *pixels)': names "
        "'GLvoid', which has no cute class yet.")

  @staticmethod
  def glDrawRangeElements(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glDrawRangeElements(GLenum mode, GLuint
    start, GLuint end, GLsizei count, GLenum type, const GLvoid *indices)':
    names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glDrawRangeElements' has no cute function "
        "yet. Qt's 'void QOpenGLFunctions_2_1::glDrawRangeElements(GLenum "
        "mode, GLuint start, GLuint end, GLsizei count, GLenum type, const "
        "GLvoid *indices)': names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glEdgeFlagPointer(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glEdgeFlagPointer(GLsizei stride, const
    GLvoid *pointer)': names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glEdgeFlagPointer' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_2_1::glEdgeFlagPointer(GLsizei stride, "
        "const GLvoid *pointer)': names 'GLvoid', which has no cute class "
        "yet.")

  @staticmethod
  def glFogCoordPointer(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glFogCoordPointer(GLenum type, GLsizei
    stride, const GLvoid *pointer)': names 'GLvoid', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glFogCoordPointer' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_2_1::glFogCoordPointer(GLenum type, "
        "GLsizei stride, const GLvoid *pointer)': names 'GLvoid', which has "
        "no cute class yet.")

  @staticmethod
  def glGetActiveAttrib(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glGetActiveAttrib(GLuint program, GLuint
    index, GLsizei bufSize, GLsizei *length, GLint *size, GLenum *type,
    GLchar *name)': takes the address of numbers Qt writes, 'GLchar', and
    Python cannot know how many Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glGetActiveAttrib' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_2_1::glGetActiveAttrib(GLuint program, "
        "GLuint index, GLsizei bufSize, GLsizei *length, GLint *size, "
        "GLenum *type, GLchar *name)': takes the address of numbers Qt "
        "writes, 'GLchar', and Python cannot know how many Qt writes there.")

  @staticmethod
  def glGetActiveUniform(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glGetActiveUniform(GLuint program,
    GLuint index, GLsizei bufSize, GLsizei *length, GLint *size, GLenum
    *type, GLchar *name)': takes the address of numbers Qt writes, 'GLchar',
    and Python cannot know how many Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glGetActiveUniform' has no cute function "
        "yet. Qt's 'void QOpenGLFunctions_2_1::glGetActiveUniform(GLuint "
        "program, GLuint index, GLsizei bufSize, GLsizei *length, GLint "
        "*size, GLenum *type, GLchar *name)': takes the address of numbers "
        "Qt writes, 'GLchar', and Python cannot know how many Qt writes "
        "there.")

  @staticmethod
  def glGetAttribLocation(*__, **_) -> Never:
    """
    Qt's 'GLint QOpenGLFunctions_2_1::glGetAttribLocation(GLuint program,
    const GLchar *name)': takes the address of numbers, 'GLchar', whose size
    is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glGetAttribLocation' has no cute function "
        "yet. Qt's 'GLint QOpenGLFunctions_2_1::glGetAttribLocation(GLuint "
        "program, const GLchar *name)': takes the address of numbers, "
        "'GLchar', whose size is not the same on every system.")

  @staticmethod
  def glGetBufferPointerv(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glGetBufferPointerv(GLenum target,
    GLenum pname, GLvoid **params)': takes a type Python has no way to hand
    over yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glGetBufferPointerv' has no cute function "
        "yet. Qt's 'void QOpenGLFunctions_2_1::glGetBufferPointerv(GLenum "
        "target, GLenum pname, GLvoid **params)': takes a type Python has "
        "no way to hand over yet.")

  @staticmethod
  def glGetBufferSubData(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glGetBufferSubData(GLenum target,
    GLintptr offset, GLsizeiptr size, GLvoid *data)': names 'GLvoid', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glGetBufferSubData' has no cute function "
        "yet. Qt's 'void QOpenGLFunctions_2_1::glGetBufferSubData(GLenum "
        "target, GLintptr offset, GLsizeiptr size, GLvoid *data)': names "
        "'GLvoid', which has no cute class yet.")

  @staticmethod
  def glGetColorTable(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glGetColorTable(GLenum target, GLenum
    format, GLenum type, GLvoid *table)': names 'GLvoid', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glGetColorTable' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_2_1::glGetColorTable(GLenum target, "
        "GLenum format, GLenum type, GLvoid *table)': names 'GLvoid', which "
        "has no cute class yet.")

  @staticmethod
  def glGetCompressedTexImage(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glGetCompressedTexImage(GLenum target,
    GLint level, GLvoid *img)': names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glGetCompressedTexImage' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_2_1::glGetCompressedTexImage(GLenum target, GLint "
        "level, GLvoid *img)': names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glGetConvolutionFilter(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glGetConvolutionFilter(GLenum target,
    GLenum format, GLenum type, GLvoid *image)': names 'GLvoid', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glGetConvolutionFilter' has no cute function "
        "yet. Qt's 'void "
        "QOpenGLFunctions_2_1::glGetConvolutionFilter(GLenum target, GLenum "
        "format, GLenum type, GLvoid *image)': names 'GLvoid', which has no "
        "cute class yet.")

  @staticmethod
  def glGetHistogram(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glGetHistogram(GLenum target, GLboolean
    reset, GLenum format, GLenum type, GLvoid *values)': names 'GLvoid',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glGetHistogram' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_2_1::glGetHistogram(GLenum target, "
        "GLboolean reset, GLenum format, GLenum type, GLvoid *values)': "
        "names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glGetMinmax(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glGetMinmax(GLenum target, GLboolean
    reset, GLenum format, GLenum type, GLvoid *values)': names 'GLvoid',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glGetMinmax' has no cute function yet. Qt's "
        "'void QOpenGLFunctions_2_1::glGetMinmax(GLenum target, GLboolean "
        "reset, GLenum format, GLenum type, GLvoid *values)': names "
        "'GLvoid', which has no cute class yet.")

  @staticmethod
  def glGetPointerv(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glGetPointerv(GLenum pname, GLvoid
    **params)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glGetPointerv' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_2_1::glGetPointerv(GLenum pname, "
        "GLvoid **params)': takes a type Python has no way to hand over yet."
    )

  @staticmethod
  def glGetProgramInfoLog(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glGetProgramInfoLog(GLuint program,
    GLsizei bufSize, GLsizei *length, GLchar *infoLog)': takes the address of
    numbers Qt writes, 'GLchar', and Python cannot know how many Qt writes
    there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glGetProgramInfoLog' has no cute function "
        "yet. Qt's 'void QOpenGLFunctions_2_1::glGetProgramInfoLog(GLuint "
        "program, GLsizei bufSize, GLsizei *length, GLchar *infoLog)': "
        "takes the address of numbers Qt writes, 'GLchar', and Python "
        "cannot know how many Qt writes there.")

  @staticmethod
  def glGetSeparableFilter(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glGetSeparableFilter(GLenum target,
    GLenum format, GLenum type, GLvoid *row, GLvoid *column, GLvoid *span)':
    names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glGetSeparableFilter' has no cute function "
        "yet. Qt's 'void QOpenGLFunctions_2_1::glGetSeparableFilter(GLenum "
        "target, GLenum format, GLenum type, GLvoid *row, GLvoid *column, "
        "GLvoid *span)': names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glGetShaderInfoLog(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glGetShaderInfoLog(GLuint shader,
    GLsizei bufSize, GLsizei *length, GLchar *infoLog)': takes the address of
    numbers Qt writes, 'GLchar', and Python cannot know how many Qt writes
    there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glGetShaderInfoLog' has no cute function "
        "yet. Qt's 'void QOpenGLFunctions_2_1::glGetShaderInfoLog(GLuint "
        "shader, GLsizei bufSize, GLsizei *length, GLchar *infoLog)': takes "
        "the address of numbers Qt writes, 'GLchar', and Python cannot know "
        "how many Qt writes there.")

  @staticmethod
  def glGetShaderSource(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glGetShaderSource(GLuint shader, GLsizei
    bufSize, GLsizei *length, GLchar *source)': takes the address of numbers
    Qt writes, 'GLchar', and Python cannot know how many Qt writes there.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glGetShaderSource' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_2_1::glGetShaderSource(GLuint shader, "
        "GLsizei bufSize, GLsizei *length, GLchar *source)': takes the "
        "address of numbers Qt writes, 'GLchar', and Python cannot know how "
        "many Qt writes there.")

  @staticmethod
  def glGetString(*__, **_) -> Never:
    """
    Qt's 'const GLubyte *QOpenGLFunctions_2_1::glGetString(GLenum name)':
    gives 'unsigned char', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glGetString' has no cute function yet. Qt's "
        "'const GLubyte *QOpenGLFunctions_2_1::glGetString(GLenum name)': "
        "gives 'unsigned char', which has no cute class yet.")

  @staticmethod
  def glGetTexImage(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glGetTexImage(GLenum target, GLint
    level, GLenum format, GLenum type, GLvoid *pixels)': names 'GLvoid',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glGetTexImage' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_2_1::glGetTexImage(GLenum target, "
        "GLint level, GLenum format, GLenum type, GLvoid *pixels)': names "
        "'GLvoid', which has no cute class yet.")

  @staticmethod
  def glGetUniformLocation(*__, **_) -> Never:
    """
    Qt's 'GLint QOpenGLFunctions_2_1::glGetUniformLocation(GLuint program,
    const GLchar *name)': takes the address of numbers, 'GLchar', whose size
    is not the same on every system.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glGetUniformLocation' has no cute function "
        "yet. Qt's 'GLint QOpenGLFunctions_2_1::glGetUniformLocation(GLuint "
        "program, const GLchar *name)': takes the address of numbers, "
        "'GLchar', whose size is not the same on every system.")

  @staticmethod
  def glGetVertexAttribPointerv(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glGetVertexAttribPointerv(GLuint index,
    GLenum pname, GLvoid **pointer)': takes a type Python has no way to hand
    over yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glGetVertexAttribPointerv' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_2_1::glGetVertexAttribPointerv(GLuint index, "
        "GLenum pname, GLvoid **pointer)': takes a type Python has no way "
        "to hand over yet.")

  @staticmethod
  def glIndexPointer(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glIndexPointer(GLenum type, GLsizei
    stride, const GLvoid *pointer)': names 'GLvoid', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glIndexPointer' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_2_1::glIndexPointer(GLenum type, "
        "GLsizei stride, const GLvoid *pointer)': names 'GLvoid', which has "
        "no cute class yet.")

  @staticmethod
  def glInterleavedArrays(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glInterleavedArrays(GLenum format,
    GLsizei stride, const GLvoid *pointer)': names 'GLvoid', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glInterleavedArrays' has no cute function "
        "yet. Qt's 'void QOpenGLFunctions_2_1::glInterleavedArrays(GLenum "
        "format, GLsizei stride, const GLvoid *pointer)': names 'GLvoid', "
        "which has no cute class yet.")

  @staticmethod
  def glMapBuffer(*__, **_) -> Never:
    """
    Qt's 'GLvoid *QOpenGLFunctions_2_1::glMapBuffer(GLenum target, GLenum
    access)': gives 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glMapBuffer' has no cute function yet. Qt's "
        "'GLvoid *QOpenGLFunctions_2_1::glMapBuffer(GLenum target, GLenum "
        "access)': gives 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glMultiDrawElements(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glMultiDrawElements(GLenum mode, const
    GLsizei *count, GLenum type, const GLvoid *const *indices, GLsizei
    drawcount)': names 'GLvoid *const', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glMultiDrawElements' has no cute function "
        "yet. Qt's 'void QOpenGLFunctions_2_1::glMultiDrawElements(GLenum "
        "mode, const GLsizei *count, GLenum type, const GLvoid *const "
        "*indices, GLsizei drawcount)': names 'GLvoid *const', which has no "
        "cute class yet.")

  @staticmethod
  def glNormalPointer(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glNormalPointer(GLenum type, GLsizei
    stride, const GLvoid *pointer)': names 'GLvoid', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glNormalPointer' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_2_1::glNormalPointer(GLenum type, "
        "GLsizei stride, const GLvoid *pointer)': names 'GLvoid', which has "
        "no cute class yet.")

  @staticmethod
  def glReadPixels(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glReadPixels(GLint x, GLint y, GLsizei
    width, GLsizei height, GLenum format, GLenum type, GLvoid *pixels)':
    names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glReadPixels' has no cute function yet. Qt's "
        "'void QOpenGLFunctions_2_1::glReadPixels(GLint x, GLint y, GLsizei "
        "width, GLsizei height, GLenum format, GLenum type, GLvoid "
        "*pixels)': names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glSecondaryColorPointer(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glSecondaryColorPointer(GLint size,
    GLenum type, GLsizei stride, const GLvoid *pointer)': names 'GLvoid',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glSecondaryColorPointer' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFunctions_2_1::glSecondaryColorPointer(GLint size, GLenum "
        "type, GLsizei stride, const GLvoid *pointer)': names 'GLvoid', "
        "which has no cute class yet.")

  @staticmethod
  def glSeparableFilter2D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glSeparableFilter2D(GLenum target,
    GLenum internalformat, GLsizei width, GLsizei height, GLenum format,
    GLenum type, const GLvoid *row, const GLvoid *column)': names 'GLvoid',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glSeparableFilter2D' has no cute function "
        "yet. Qt's 'void QOpenGLFunctions_2_1::glSeparableFilter2D(GLenum "
        "target, GLenum internalformat, GLsizei width, GLsizei height, "
        "GLenum format, GLenum type, const GLvoid *row, const GLvoid "
        "*column)': names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glShaderSource(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glShaderSource(GLuint shader, GLsizei
    count, const GLchar *const *string, const GLint *length)': names 'GLchar
    *const', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glShaderSource' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_2_1::glShaderSource(GLuint shader, "
        "GLsizei count, const GLchar *const *string, const GLint *length)': "
        "names 'GLchar *const', which has no cute class yet.")

  @staticmethod
  def glTexCoordPointer(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glTexCoordPointer(GLint size, GLenum
    type, GLsizei stride, const GLvoid *pointer)': names 'GLvoid', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glTexCoordPointer' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_2_1::glTexCoordPointer(GLint size, "
        "GLenum type, GLsizei stride, const GLvoid *pointer)': names "
        "'GLvoid', which has no cute class yet.")

  @staticmethod
  def glTexImage1D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glTexImage1D(GLenum target, GLint level,
    GLint internalformat, GLsizei width, GLint border, GLenum format, GLenum
    type, const GLvoid *pixels)': names 'GLvoid', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glTexImage1D' has no cute function yet. Qt's "
        "'void QOpenGLFunctions_2_1::glTexImage1D(GLenum target, GLint "
        "level, GLint internalformat, GLsizei width, GLint border, GLenum "
        "format, GLenum type, const GLvoid *pixels)': names 'GLvoid', which "
        "has no cute class yet.")

  @staticmethod
  def glTexImage2D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glTexImage2D(GLenum target, GLint level,
    GLint internalformat, GLsizei width, GLsizei height, GLint border, GLenum
    format, GLenum type, const GLvoid *pixels)': names 'GLvoid', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glTexImage2D' has no cute function yet. Qt's "
        "'void QOpenGLFunctions_2_1::glTexImage2D(GLenum target, GLint "
        "level, GLint internalformat, GLsizei width, GLsizei height, GLint "
        "border, GLenum format, GLenum type, const GLvoid *pixels)': names "
        "'GLvoid', which has no cute class yet.")

  @staticmethod
  def glTexImage3D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glTexImage3D(GLenum target, GLint level,
    GLint internalformat, GLsizei width, GLsizei height, GLsizei depth, GLint
    border, GLenum format, GLenum type, const GLvoid *pixels)': names
    'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glTexImage3D' has no cute function yet. Qt's "
        "'void QOpenGLFunctions_2_1::glTexImage3D(GLenum target, GLint "
        "level, GLint internalformat, GLsizei width, GLsizei height, "
        "GLsizei depth, GLint border, GLenum format, GLenum type, const "
        "GLvoid *pixels)': names 'GLvoid', which has no cute class yet.")

  @staticmethod
  def glTexSubImage1D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glTexSubImage1D(GLenum target, GLint
    level, GLint xoffset, GLsizei width, GLenum format, GLenum type, const
    GLvoid *pixels)': names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glTexSubImage1D' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_2_1::glTexSubImage1D(GLenum target, "
        "GLint level, GLint xoffset, GLsizei width, GLenum format, GLenum "
        "type, const GLvoid *pixels)': names 'GLvoid', which has no cute "
        "class yet.")

  @staticmethod
  def glTexSubImage2D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glTexSubImage2D(GLenum target, GLint
    level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei height,
    GLenum format, GLenum type, const GLvoid *pixels)': names 'GLvoid', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glTexSubImage2D' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_2_1::glTexSubImage2D(GLenum target, "
        "GLint level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei "
        "height, GLenum format, GLenum type, const GLvoid *pixels)': names "
        "'GLvoid', which has no cute class yet.")

  @staticmethod
  def glTexSubImage3D(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glTexSubImage3D(GLenum target, GLint
    level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei width,
    GLsizei height, GLsizei depth, GLenum format, GLenum type, const GLvoid
    *pixels)': names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glTexSubImage3D' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_2_1::glTexSubImage3D(GLenum target, "
        "GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei "
        "width, GLsizei height, GLsizei depth, GLenum format, GLenum type, "
        "const GLvoid *pixels)': names 'GLvoid', which has no cute class "
        "yet.")

  @staticmethod
  def glVertexAttribPointer(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glVertexAttribPointer(GLuint index,
    GLint size, GLenum type, GLboolean normalized, GLsizei stride, const
    GLvoid *pointer)': names 'GLvoid', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glVertexAttribPointer' has no cute function "
        "yet. Qt's 'void QOpenGLFunctions_2_1::glVertexAttribPointer(GLuint "
        "index, GLint size, GLenum type, GLboolean normalized, GLsizei "
        "stride, const GLvoid *pointer)': names 'GLvoid', which has no cute "
        "class yet.")

  @staticmethod
  def glVertexPointer(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_1::glVertexPointer(GLint size, GLenum type,
    GLsizei stride, const GLvoid *pointer)': names 'GLvoid', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_1.glVertexPointer' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_2_1::glVertexPointer(GLint size, "
        "GLenum type, GLsizei stride, const GLvoid *pointer)': names "
        "'GLvoid', which has no cute class yet.")
