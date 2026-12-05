"""
QOpenGLFunctions_1_5 binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/qopenglfunctions_1_5.h, Qt 6.12.0. Changes made here are lost.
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


class QOpenGLFunctions_1_5(QAbstractOpenGLFunctions):
  """
  The cute side of Qt's QOpenGLFunctions_1_5: a plain Python object standing
  in front of one C++ QOpenGLFunctions_1_5.

  It is built on the cute 'QAbstractOpenGLFunctions', as Qt's
  QOpenGLFunctions_1_5 is built on Qt's QAbstractOpenGLFunctions, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_1_5 that has a ritual and that
  Python can call so far, 487 names in all: 'initializeOpenGLFunctions',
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
  'glLineWidth', 'glHint', 'glFrontFace', 'glCullFace', 'glIndexubv',
  'glIndexub', 'glIsTexture', 'glGenTextures', 'glDeleteTextures',
  'glBindTexture', 'glTexSubImage2D', 'glTexSubImage1D',
  'glCopyTexSubImage2D', 'glCopyTexSubImage1D', 'glCopyTexImage2D',
  'glCopyTexImage1D', 'glPolygonOffset', 'glGetPointerv', 'glDrawElements',
  'glDrawArrays', 'glCopyTexSubImage3D', 'glTexSubImage3D', 'glTexImage3D',
  'glDrawRangeElements', 'glBlendEquation', 'glBlendColor',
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
  'glDeleteQueries', 'glGenQueries', 'glTranslatef', 'glTranslated',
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
  'glPrioritizeTextures', 'glAreTexturesResident', 'glVertexPointer',
  'glTexCoordPointer', 'glNormalPointer', 'glInterleavedArrays',
  'glIndexPointer', 'glEnableClientState', 'glEdgeFlagPointer',
  'glDisableClientState', 'glColorPointer', 'glArrayElement',
  'glResetMinmax', 'glResetHistogram', 'glMinmax', 'glHistogram',
  'glGetMinmaxParameteriv', 'glGetMinmaxParameterfv', 'glGetMinmax',
  'glGetHistogramParameteriv', 'glGetHistogramParameterfv', 'glGetHistogram',
  'glSeparableFilter2D', 'glGetSeparableFilter',
  'glGetConvolutionParameteriv', 'glGetConvolutionParameterfv',
  'glGetConvolutionFilter', 'glCopyConvolutionFilter2D',
  'glCopyConvolutionFilter1D', 'glConvolutionParameteriv',
  'glConvolutionParameteri', 'glConvolutionParameterfv',
  'glConvolutionParameterf', 'glConvolutionFilter2D',
  'glConvolutionFilter1D', 'glCopyColorSubTable', 'glColorSubTable',
  'glGetColorTableParameteriv', 'glGetColorTableParameterfv',
  'glGetColorTable', 'glCopyColorTable', 'glColorTableParameteriv',
  'glColorTableParameterfv', 'glColorTable', 'glMultTransposeMatrixd',
  'glMultTransposeMatrixf', 'glLoadTransposeMatrixd',
  'glLoadTransposeMatrixf', 'glMultiTexCoord4sv', 'glMultiTexCoord4s',
  'glMultiTexCoord4iv', 'glMultiTexCoord4i', 'glMultiTexCoord4fv',
  'glMultiTexCoord4f', 'glMultiTexCoord4dv', 'glMultiTexCoord4d',
  'glMultiTexCoord3sv', 'glMultiTexCoord3s', 'glMultiTexCoord3iv',
  'glMultiTexCoord3i', 'glMultiTexCoord3fv', 'glMultiTexCoord3f',
  'glMultiTexCoord3dv', 'glMultiTexCoord3d', 'glMultiTexCoord2sv',
  'glMultiTexCoord2s', 'glMultiTexCoord2iv', 'glMultiTexCoord2i',
  'glMultiTexCoord2fv', 'glMultiTexCoord2f', 'glMultiTexCoord2dv',
  'glMultiTexCoord2d', 'glMultiTexCoord1sv', 'glMultiTexCoord1s',
  'glMultiTexCoord1iv', 'glMultiTexCoord1i', 'glMultiTexCoord1fv',
  'glMultiTexCoord1f', 'glMultiTexCoord1dv', 'glMultiTexCoord1d',
  'glClientActiveTexture', 'glWindowPos3sv', 'glWindowPos3s',
  'glWindowPos3iv', 'glWindowPos3i', 'glWindowPos3fv', 'glWindowPos3f',
  'glWindowPos3dv', 'glWindowPos3d', 'glWindowPos2sv', 'glWindowPos2s',
  'glWindowPos2iv', 'glWindowPos2i', 'glWindowPos2fv', 'glWindowPos2f',
  'glWindowPos2dv', 'glWindowPos2d', 'glSecondaryColorPointer',
  'glSecondaryColor3usv', 'glSecondaryColor3us', 'glSecondaryColor3uiv',
  'glSecondaryColor3ui', 'glSecondaryColor3ubv', 'glSecondaryColor3ub',
  'glSecondaryColor3sv', 'glSecondaryColor3s', 'glSecondaryColor3iv',
  'glSecondaryColor3i', 'glSecondaryColor3fv', 'glSecondaryColor3f',
  'glSecondaryColor3dv', 'glSecondaryColor3d', 'glSecondaryColor3bv',
  'glSecondaryColor3b', 'glFogCoordPointer', 'glFogCoorddv', 'glFogCoordd',
  'glFogCoordfv', 'glFogCoordf', 'isContextCompatible', 'versionProfile'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QOpenGLFunctions_1_5 that Python can read are attributes, 11 in all:
  'd_1_0_Core', 'd_1_1_Core', 'd_1_2_Core', 'd_1_3_Core', 'd_1_4_Core',
  'd_1_5_Core', 'd_1_0_Deprecated', 'd_1_1_Deprecated', 'd_1_2_Deprecated',
  'd_1_3_Deprecated', 'd_1_4_Deprecated'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLFunctions_1_5::~QOpenGLFunctions_1_5()': the destructor:
    Python never removes a C++ QOpenGLFunctions_1_5.

  What to expect
  --------------

  - The C++ QOpenGLFunctions_1_5 is created at the first use, not by
    'QOpenGLFunctions_1_5(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOpenGLFunctions_1_5.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QOpenGLContext)
  @overload(NoneType)
  def isContextCompatible(context: Optional[QOpenGLContext]) -> bool:
    """
    Calls Qt's 'bool QOpenGLFunctions_1_5::isContextCompatible(QOpenGLContext
    *context)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#isContextCompatible

    Parameters
    ----------

    context : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QOpenGLFunctions_1_5::isContextCompatible(QOpenGLContext
    #      *context)
    return Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN20QOpenGLFunctions_1_519isContextCompatibleEP14QOpenGLCon'
        'text',
        CuteMixin._addressOf(context),
    )

  @staticmethod
  def versionProfile() -> QOpenGLVersionProfile:
    """
    Calls Qt's 'QOpenGLVersionProfile
    QOpenGLFunctions_1_5::versionProfile()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#versionProfile

    Returns
    -------

    QOpenGLVersionProfile
      A new cute QOpenGLVersionProfile around the copy Qt gave back. Python
      owns it.
    """
    #  QOpenGLVersionProfile QOpenGLFunctions_1_5::versionProfile()
    address = Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN20QOpenGLFunctions_1_514versionProfileEv',
    )
    from . import QOpenGLVersionProfile
    return QOpenGLVersionProfile._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_1_5'

  #  A C++ QOpenGLFunctions_1_5 Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QOpenGLFunctions_1_5'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLFunctions_1_5, each read and written by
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
    QOpenGLFunctions_1_5::d_1_0_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_0_CoreBackend *
    #      QOpenGLFunctions_1_5::d_1_0_Core
    address = self.uglySide.call(
        'ritual_get_20QOpenGLFunctions_1_510d_1_0_Core',
    )
    from . import QOpenGLFunctions_1_0_CoreBackend
    return QOpenGLFunctions_1_0_CoreBackend._cuteAt(address)

  @d_1_1_Core.GET
  def _getD_1_1_Core(self) -> Optional[QOpenGLFunctions_1_1_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_1_CoreBackend *
    QOpenGLFunctions_1_5::d_1_1_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_1_CoreBackend *
    #      QOpenGLFunctions_1_5::d_1_1_Core
    address = self.uglySide.call(
        'ritual_get_20QOpenGLFunctions_1_510d_1_1_Core',
    )
    from . import QOpenGLFunctions_1_1_CoreBackend
    return QOpenGLFunctions_1_1_CoreBackend._cuteAt(address)

  @d_1_2_Core.GET
  def _getD_1_2_Core(self) -> Optional[QOpenGLFunctions_1_2_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_2_CoreBackend *
    QOpenGLFunctions_1_5::d_1_2_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_2_CoreBackend *
    #      QOpenGLFunctions_1_5::d_1_2_Core
    address = self.uglySide.call(
        'ritual_get_20QOpenGLFunctions_1_510d_1_2_Core',
    )
    from . import QOpenGLFunctions_1_2_CoreBackend
    return QOpenGLFunctions_1_2_CoreBackend._cuteAt(address)

  @d_1_3_Core.GET
  def _getD_1_3_Core(self) -> Optional[QOpenGLFunctions_1_3_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_3_CoreBackend *
    QOpenGLFunctions_1_5::d_1_3_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_3_CoreBackend *
    #      QOpenGLFunctions_1_5::d_1_3_Core
    address = self.uglySide.call(
        'ritual_get_20QOpenGLFunctions_1_510d_1_3_Core',
    )
    from . import QOpenGLFunctions_1_3_CoreBackend
    return QOpenGLFunctions_1_3_CoreBackend._cuteAt(address)

  @d_1_4_Core.GET
  def _getD_1_4_Core(self) -> Optional[QOpenGLFunctions_1_4_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_4_CoreBackend *
    QOpenGLFunctions_1_5::d_1_4_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_4_CoreBackend *
    #      QOpenGLFunctions_1_5::d_1_4_Core
    address = self.uglySide.call(
        'ritual_get_20QOpenGLFunctions_1_510d_1_4_Core',
    )
    from . import QOpenGLFunctions_1_4_CoreBackend
    return QOpenGLFunctions_1_4_CoreBackend._cuteAt(address)

  @d_1_5_Core.GET
  def _getD_1_5_Core(self) -> Optional[QOpenGLFunctions_1_5_CoreBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_5_CoreBackend *
    QOpenGLFunctions_1_5::d_1_5_Core'.
    """
    #  reads the data member QOpenGLFunctions_1_5_CoreBackend *
    #      QOpenGLFunctions_1_5::d_1_5_Core
    address = self.uglySide.call(
        'ritual_get_20QOpenGLFunctions_1_510d_1_5_Core',
    )
    from . import QOpenGLFunctions_1_5_CoreBackend
    return QOpenGLFunctions_1_5_CoreBackend._cuteAt(address)

  @d_1_0_Deprecated.GET
  def _getD_1_0_Deprecated(
      self,
  ) -> Optional[QOpenGLFunctions_1_0_DeprecatedBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_0_DeprecatedBackend *
    QOpenGLFunctions_1_5::d_1_0_Deprecated'.
    """
    #  reads the data member QOpenGLFunctions_1_0_DeprecatedBackend *
    #      QOpenGLFunctions_1_5::d_1_0_Deprecated
    address = self.uglySide.call(
        'ritual_get_20QOpenGLFunctions_1_516d_1_0_Deprecated',
    )
    from . import QOpenGLFunctions_1_0_DeprecatedBackend
    return QOpenGLFunctions_1_0_DeprecatedBackend._cuteAt(address)

  @d_1_1_Deprecated.GET
  def _getD_1_1_Deprecated(
      self,
  ) -> Optional[QOpenGLFunctions_1_1_DeprecatedBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_1_DeprecatedBackend *
    QOpenGLFunctions_1_5::d_1_1_Deprecated'.
    """
    #  reads the data member QOpenGLFunctions_1_1_DeprecatedBackend *
    #      QOpenGLFunctions_1_5::d_1_1_Deprecated
    address = self.uglySide.call(
        'ritual_get_20QOpenGLFunctions_1_516d_1_1_Deprecated',
    )
    from . import QOpenGLFunctions_1_1_DeprecatedBackend
    return QOpenGLFunctions_1_1_DeprecatedBackend._cuteAt(address)

  @d_1_2_Deprecated.GET
  def _getD_1_2_Deprecated(
      self,
  ) -> Optional[QOpenGLFunctions_1_2_DeprecatedBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_2_DeprecatedBackend *
    QOpenGLFunctions_1_5::d_1_2_Deprecated'.
    """
    #  reads the data member QOpenGLFunctions_1_2_DeprecatedBackend *
    #      QOpenGLFunctions_1_5::d_1_2_Deprecated
    address = self.uglySide.call(
        'ritual_get_20QOpenGLFunctions_1_516d_1_2_Deprecated',
    )
    from . import QOpenGLFunctions_1_2_DeprecatedBackend
    return QOpenGLFunctions_1_2_DeprecatedBackend._cuteAt(address)

  @d_1_3_Deprecated.GET
  def _getD_1_3_Deprecated(
      self,
  ) -> Optional[QOpenGLFunctions_1_3_DeprecatedBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_3_DeprecatedBackend *
    QOpenGLFunctions_1_5::d_1_3_Deprecated'.
    """
    #  reads the data member QOpenGLFunctions_1_3_DeprecatedBackend *
    #      QOpenGLFunctions_1_5::d_1_3_Deprecated
    address = self.uglySide.call(
        'ritual_get_20QOpenGLFunctions_1_516d_1_3_Deprecated',
    )
    from . import QOpenGLFunctions_1_3_DeprecatedBackend
    return QOpenGLFunctions_1_3_DeprecatedBackend._cuteAt(address)

  @d_1_4_Deprecated.GET
  def _getD_1_4_Deprecated(
      self,
  ) -> Optional[QOpenGLFunctions_1_4_DeprecatedBackend]:
    """
    Reads Qt's data member 'QOpenGLFunctions_1_4_DeprecatedBackend *
    QOpenGLFunctions_1_5::d_1_4_Deprecated'.
    """
    #  reads the data member QOpenGLFunctions_1_4_DeprecatedBackend *
    #      QOpenGLFunctions_1_5::d_1_4_Deprecated
    address = self.uglySide.call(
        'ritual_get_20QOpenGLFunctions_1_516d_1_4_Deprecated',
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
    QOpenGLFunctions_1_5::d_1_0_Core'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_0_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_0_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_0_Core', value, QOpenGLFunctions_1_0_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_0_CoreBackend *
    #      QOpenGLFunctions_1_5::d_1_0_Core
    self.uglySide.call(
        'ritual_set_20QOpenGLFunctions_1_510d_1_0_Core',
        self._addressOf(value),
    )

  @d_1_1_Core.SET
  def _setD_1_1_Core(self, value: QOpenGLFunctions_1_1_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_1_CoreBackend *
    QOpenGLFunctions_1_5::d_1_1_Core'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_1_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_1_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_1_Core', value, QOpenGLFunctions_1_1_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_1_CoreBackend *
    #      QOpenGLFunctions_1_5::d_1_1_Core
    self.uglySide.call(
        'ritual_set_20QOpenGLFunctions_1_510d_1_1_Core',
        self._addressOf(value),
    )

  @d_1_2_Core.SET
  def _setD_1_2_Core(self, value: QOpenGLFunctions_1_2_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_2_CoreBackend *
    QOpenGLFunctions_1_5::d_1_2_Core'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_2_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_2_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_2_Core', value, QOpenGLFunctions_1_2_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_2_CoreBackend *
    #      QOpenGLFunctions_1_5::d_1_2_Core
    self.uglySide.call(
        'ritual_set_20QOpenGLFunctions_1_510d_1_2_Core',
        self._addressOf(value),
    )

  @d_1_3_Core.SET
  def _setD_1_3_Core(self, value: QOpenGLFunctions_1_3_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_3_CoreBackend *
    QOpenGLFunctions_1_5::d_1_3_Core'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_3_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_3_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_3_Core', value, QOpenGLFunctions_1_3_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_3_CoreBackend *
    #      QOpenGLFunctions_1_5::d_1_3_Core
    self.uglySide.call(
        'ritual_set_20QOpenGLFunctions_1_510d_1_3_Core',
        self._addressOf(value),
    )

  @d_1_4_Core.SET
  def _setD_1_4_Core(self, value: QOpenGLFunctions_1_4_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_4_CoreBackend *
    QOpenGLFunctions_1_5::d_1_4_Core'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_4_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_4_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_4_Core', value, QOpenGLFunctions_1_4_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_4_CoreBackend *
    #      QOpenGLFunctions_1_5::d_1_4_Core
    self.uglySide.call(
        'ritual_set_20QOpenGLFunctions_1_510d_1_4_Core',
        self._addressOf(value),
    )

  @d_1_5_Core.SET
  def _setD_1_5_Core(self, value: QOpenGLFunctions_1_5_CoreBackend) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_5_CoreBackend *
    QOpenGLFunctions_1_5::d_1_5_Core'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_5_CoreBackend
    if not isinstance(value, (QOpenGLFunctions_1_5_CoreBackend, NoneType)):
      raise TypeException(
          'd_1_5_Core', value, QOpenGLFunctions_1_5_CoreBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_5_CoreBackend *
    #      QOpenGLFunctions_1_5::d_1_5_Core
    self.uglySide.call(
        'ritual_set_20QOpenGLFunctions_1_510d_1_5_Core',
        self._addressOf(value),
    )

  @d_1_0_Deprecated.SET
  def _setD_1_0_Deprecated(
      self,
      value: QOpenGLFunctions_1_0_DeprecatedBackend,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_0_DeprecatedBackend *
    QOpenGLFunctions_1_5::d_1_0_Deprecated'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_0_DeprecatedBackend
    if not isinstance(value, (QOpenGLFunctions_1_0_DeprecatedBackend, NoneType)):
      raise TypeException(
          'd_1_0_Deprecated', value, QOpenGLFunctions_1_0_DeprecatedBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_0_DeprecatedBackend *
    #      QOpenGLFunctions_1_5::d_1_0_Deprecated
    self.uglySide.call(
        'ritual_set_20QOpenGLFunctions_1_516d_1_0_Deprecated',
        self._addressOf(value),
    )

  @d_1_1_Deprecated.SET
  def _setD_1_1_Deprecated(
      self,
      value: QOpenGLFunctions_1_1_DeprecatedBackend,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_1_DeprecatedBackend *
    QOpenGLFunctions_1_5::d_1_1_Deprecated'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_1_DeprecatedBackend
    if not isinstance(value, (QOpenGLFunctions_1_1_DeprecatedBackend, NoneType)):
      raise TypeException(
          'd_1_1_Deprecated', value, QOpenGLFunctions_1_1_DeprecatedBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_1_DeprecatedBackend *
    #      QOpenGLFunctions_1_5::d_1_1_Deprecated
    self.uglySide.call(
        'ritual_set_20QOpenGLFunctions_1_516d_1_1_Deprecated',
        self._addressOf(value),
    )

  @d_1_2_Deprecated.SET
  def _setD_1_2_Deprecated(
      self,
      value: QOpenGLFunctions_1_2_DeprecatedBackend,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_2_DeprecatedBackend *
    QOpenGLFunctions_1_5::d_1_2_Deprecated'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_2_DeprecatedBackend
    if not isinstance(value, (QOpenGLFunctions_1_2_DeprecatedBackend, NoneType)):
      raise TypeException(
          'd_1_2_Deprecated', value, QOpenGLFunctions_1_2_DeprecatedBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_2_DeprecatedBackend *
    #      QOpenGLFunctions_1_5::d_1_2_Deprecated
    self.uglySide.call(
        'ritual_set_20QOpenGLFunctions_1_516d_1_2_Deprecated',
        self._addressOf(value),
    )

  @d_1_3_Deprecated.SET
  def _setD_1_3_Deprecated(
      self,
      value: QOpenGLFunctions_1_3_DeprecatedBackend,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_3_DeprecatedBackend *
    QOpenGLFunctions_1_5::d_1_3_Deprecated'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_3_DeprecatedBackend
    if not isinstance(value, (QOpenGLFunctions_1_3_DeprecatedBackend, NoneType)):
      raise TypeException(
          'd_1_3_Deprecated', value, QOpenGLFunctions_1_3_DeprecatedBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_3_DeprecatedBackend *
    #      QOpenGLFunctions_1_5::d_1_3_Deprecated
    self.uglySide.call(
        'ritual_set_20QOpenGLFunctions_1_516d_1_3_Deprecated',
        self._addressOf(value),
    )

  @d_1_4_Deprecated.SET
  def _setD_1_4_Deprecated(
      self,
      value: QOpenGLFunctions_1_4_DeprecatedBackend,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_1_4_DeprecatedBackend *
    QOpenGLFunctions_1_5::d_1_4_Deprecated'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFunctions_1_4_DeprecatedBackend
    if not isinstance(value, (QOpenGLFunctions_1_4_DeprecatedBackend, NoneType)):
      raise TypeException(
          'd_1_4_Deprecated', value, QOpenGLFunctions_1_4_DeprecatedBackend, NoneType)
    #  writes the data member QOpenGLFunctions_1_4_DeprecatedBackend *
    #      QOpenGLFunctions_1_5::d_1_4_Deprecated
    self.uglySide.call(
        'ritual_set_20QOpenGLFunctions_1_516d_1_4_Deprecated',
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
    'QOpenGLFunctions_1_5::QOpenGLFunctions_1_5()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#QOpenGLFunctions_1_5
    """
    #  QOpenGLFunctions_1_5::QOpenGLFunctions_1_5()
    self._noteCreation(QOpenGLFunctions_1_5, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN20QOpenGLFunctions_1_5C1Ev',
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
    Calls Qt's 'bool QOpenGLFunctions_1_5::initializeOpenGLFunctions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html
    """
    #  bool QOpenGLFunctions_1_5::initializeOpenGLFunctions()
    ritual = 'ritual_ZN20QOpenGLFunctions_1_525initializeOpenGLFunctionsEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QOpenGLFunctions_1_525initializeOpenGLFunctionsEv')
    return self.uglySide.call(ritual)

  @overload(int, int, int, int)
  def glViewport(self, x: int, y: int, width: int, height: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glViewport(GLint x, GLint y,
    GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glViewport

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
    #  void QOpenGLFunctions_1_5::glViewport(GLint x, GLint y, GLsizei width,
    #      GLsizei height)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glViewportEiiii',
        x, y, width, height,
    )

  @overload(float, float)
  def glDepthRange(self, nearVal: float, farVal: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glDepthRange(GLdouble nearVal,
    GLdouble farVal)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glDepthRange

    Parameters
    ----------

    nearVal : float
      Passed on as it is.

    farVal : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glDepthRange(GLdouble nearVal, GLdouble
    #      farVal)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glDepthRangeEdd', nearVal, farVal,
    )

  @overload(int)
  def glIsEnabled(self, cap: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_1_5::glIsEnabled(GLenum cap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glIsEnabled

    Parameters
    ----------

    cap : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_1_5::glIsEnabled(GLenum cap)
    return self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glIsEnabledEj', cap,
    )

  @overload(int, int, int)
  def glGetTexLevelParameteriv(
      self,
      target: int,
      level: int,
      pname: int,
  ) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetTexLevelParameteriv(GLenum
    target, GLint level, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetTexLevelParameteriv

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
    #  void QOpenGLFunctions_1_5::glGetTexLevelParameteriv(GLenum target,
    #      GLint level, GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_524glGetTexLevelParameterivEjijPi',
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetTexLevelParameterfv(GLenum
    target, GLint level, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetTexLevelParameterfv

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
    #  void QOpenGLFunctions_1_5::glGetTexLevelParameterfv(GLenum target,
    #      GLint level, GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_524glGetTexLevelParameterfvEjijPf',
        target, level, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetTexParameteriv(GLenum target,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetTexParameteriv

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
    #  void QOpenGLFunctions_1_5::glGetTexParameteriv(GLenum target, GLenum
    #      pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_519glGetTexParameterivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexParameterfv(self, target: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetTexParameterfv(GLenum target,
    GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetTexParameterfv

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
    #  void QOpenGLFunctions_1_5::glGetTexParameterfv(GLenum target, GLenum
    #      pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_519glGetTexParameterfvEjjPf',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int, int, int)
  @overload(int, int, int, int, NoneType)
  def glGetTexImage(
      self,
      target: int,
      level: int,
      format: int,
      type: int,
      pixels: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetTexImage(GLenum target, GLint
    level, GLenum format, GLenum type, GLvoid *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetTexImage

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

    pixels : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glGetTexImage(GLenum target, GLint level,
    #      GLenum format, GLenum type, GLvoid *pixels)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glGetTexImageEjijjPv',
        target, level, format, type, pixels,
    )

  @overload(int)
  def glGetString(self, name: int) -> Optional[int]:
    """
    Calls Qt's 'const GLubyte *QOpenGLFunctions_1_5::glGetString(GLenum
    name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetString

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
    #  const GLubyte *QOpenGLFunctions_1_5::glGetString(GLenum name)
    return self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glGetStringEj', name,
    )

  @overload(int)
  def glGetIntegerv(self, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetIntegerv(GLenum pname, GLint
    *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetIntegerv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_1_5::glGetIntegerv(GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glGetIntegervEjPi',
        pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glGetFloatv(self, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetFloatv(GLenum pname, GLfloat
    *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetFloatv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_1_5::glGetFloatv(GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glGetFloatvEjPf',
        pname, ctypes.addressof(params),
    )
    return params.value

  def glGetError(self) -> int:
    """
    Calls Qt's 'GLenum QOpenGLFunctions_1_5::glGetError()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetError
    """
    #  GLenum QOpenGLFunctions_1_5::glGetError()
    return self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glGetErrorEv',
    )

  @overload(int)
  def glGetDoublev(self, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetDoublev(GLenum pname,
    GLdouble *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetDoublev

    Parameters
    ----------

    pname : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_1_5::glGetDoublev(GLenum pname, GLdouble
    #      *params)
    params = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glGetDoublevEjPd',
        pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glGetBooleanv(self, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetBooleanv(GLenum pname,
    GLboolean *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetBooleanv

    Parameters
    ----------

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLFunctions_1_5::glGetBooleanv(GLenum pname, GLboolean
    #      *params)
    params = ctypes.c_ubyte()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glGetBooleanvEjPh',
        pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, NoneType)
  def glReadPixels(
      self,
      x: int,
      y: int,
      width: int,
      height: int,
      format: int,
      type: int,
      pixels: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glReadPixels(GLint x, GLint y,
    GLsizei width, GLsizei height, GLenum format, GLenum type, GLvoid
    *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glReadPixels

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

    pixels : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glReadPixels(GLint x, GLint y, GLsizei
    #      width, GLsizei height, GLenum format, GLenum type, GLvoid *pixels)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glReadPixelsEiiiijjPv',
        x, y, width, height, format, type, pixels,
    )

  @overload(int)
  def glReadBuffer(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glReadBuffer(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glReadBuffer

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glReadBuffer(GLenum mode)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glReadBufferEj', mode,
    )

  @overload(int, int)
  def glPixelStorei(self, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glPixelStorei(GLenum pname, GLint
    param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glPixelStorei

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glPixelStorei(GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glPixelStoreiEji', pname, param,
    )

  @overload(int, float)
  def glPixelStoref(self, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glPixelStoref(GLenum pname,
    GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glPixelStoref

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glPixelStoref(GLenum pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glPixelStorefEjf', pname, param,
    )

  @overload(int)
  def glDepthFunc(self, func: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glDepthFunc(GLenum func)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glDepthFunc

    Parameters
    ----------

    func : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glDepthFunc(GLenum func)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glDepthFuncEj', func,
    )

  @overload(int, int, int)
  def glStencilOp(self, fail: int, zfail: int, zpass: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glStencilOp(GLenum fail, GLenum
    zfail, GLenum zpass)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glStencilOp

    Parameters
    ----------

    fail : int
      Passed on as it is.

    zfail : int
      Passed on as it is.

    zpass : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glStencilOp(GLenum fail, GLenum zfail,
    #      GLenum zpass)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glStencilOpEjjj',
        fail, zfail, zpass,
    )

  @overload(int, int, int)
  def glStencilFunc(self, func: int, ref: int, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glStencilFunc(GLenum func, GLint
    ref, GLuint mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glStencilFunc

    Parameters
    ----------

    func : int
      Passed on as it is.

    ref : int
      Passed on as it is.

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glStencilFunc(GLenum func, GLint ref,
    #      GLuint mask)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glStencilFuncEjij',
        func, ref, mask,
    )

  @overload(int)
  def glLogicOp(self, opcode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glLogicOp(GLenum opcode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glLogicOp

    Parameters
    ----------

    opcode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glLogicOp(GLenum opcode)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_59glLogicOpEj', opcode)

  @overload(int, int)
  def glBlendFunc(self, sfactor: int, dfactor: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glBlendFunc(GLenum sfactor, GLenum
    dfactor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glBlendFunc

    Parameters
    ----------

    sfactor : int
      Passed on as it is.

    dfactor : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glBlendFunc(GLenum sfactor, GLenum dfactor)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glBlendFuncEjj', sfactor, dfactor,
    )

  def glFlush(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glFlush()'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glFlush
    """
    #  void QOpenGLFunctions_1_5::glFlush()
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_57glFlushEv')

  def glFinish(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glFinish()'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glFinish
    """
    #  void QOpenGLFunctions_1_5::glFinish()
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_58glFinishEv')

  @overload(int)
  def glEnable(self, cap: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glEnable(GLenum cap)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glEnable

    Parameters
    ----------

    cap : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glEnable(GLenum cap)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_58glEnableEj', cap)

  @overload(int)
  def glDisable(self, cap: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glDisable(GLenum cap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glDisable

    Parameters
    ----------

    cap : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glDisable(GLenum cap)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_59glDisableEj', cap)

  @overload(int)
  def glDepthMask(self, flag: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glDepthMask(GLboolean flag)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glDepthMask

    Parameters
    ----------

    flag : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glDepthMask(GLboolean flag)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glDepthMaskEh', flag,
    )

  @overload(int, int, int, int)
  def glColorMask(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColorMask(GLboolean red,
    GLboolean green, GLboolean blue, GLboolean alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColorMask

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
    #  void QOpenGLFunctions_1_5::glColorMask(GLboolean red, GLboolean green,
    #      GLboolean blue, GLboolean alpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glColorMaskEhhhh',
        red, green, blue, alpha,
    )

  @overload(int)
  def glStencilMask(self, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glStencilMask(GLuint mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glStencilMask

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glStencilMask(GLuint mask)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glStencilMaskEj', mask,
    )

  @overload(float)
  def glClearDepth(self, depth: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glClearDepth(GLdouble depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glClearDepth

    Parameters
    ----------

    depth : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glClearDepth(GLdouble depth)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glClearDepthEd', depth,
    )

  @overload(int)
  def glClearStencil(self, s: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glClearStencil(GLint s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glClearStencil

    Parameters
    ----------

    s : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glClearStencil(GLint s)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glClearStencilEi', s,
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glClearColor(GLfloat red, GLfloat
    green, GLfloat blue, GLfloat alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glClearColor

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
    #  void QOpenGLFunctions_1_5::glClearColor(GLfloat red, GLfloat green,
    #      GLfloat blue, GLfloat alpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glClearColorEffff',
        red, green, blue, alpha,
    )

  @overload(int)
  def glClear(self, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glClear(GLbitfield mask)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glClear

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glClear(GLbitfield mask)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_57glClearEj', mask)

  @overload(int)
  def glDrawBuffer(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glDrawBuffer(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glDrawBuffer

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glDrawBuffer(GLenum mode)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glDrawBufferEj', mode,
    )

  @overload(int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, NoneType)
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
      pixels: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexImage2D(GLenum target, GLint
    level, GLint internalformat, GLsizei width, GLsizei height, GLint border,
    GLenum format, GLenum type, const GLvoid *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexImage2D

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

    pixels : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glTexImage2D(GLenum target, GLint level,
    #      GLint internalformat, GLsizei width, GLsizei height, GLint border,
    #      GLenum format, GLenum type, const GLvoid *pixels)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glTexImage2DEjiiiiijjPKv',
        target, level, internalformat, width, height, border, format, type,
        pixels,
    )

  @overload(int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, NoneType)
  def glTexImage1D(
      self,
      target: int,
      level: int,
      internalformat: int,
      width: int,
      border: int,
      format: int,
      type: int,
      pixels: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexImage1D(GLenum target, GLint
    level, GLint internalformat, GLsizei width, GLint border, GLenum format,
    GLenum type, const GLvoid *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexImage1D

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

    pixels : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glTexImage1D(GLenum target, GLint level,
    #      GLint internalformat, GLsizei width, GLint border, GLenum format,
    #      GLenum type, const GLvoid *pixels)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glTexImage1DEjiiiijjPKv',
        target, level, internalformat, width, border, format, type, pixels,
    )

  @overload(int, int, object)
  def glTexParameteriv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexParameteriv(GLenum target,
    GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexParameteriv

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
    #  void QOpenGLFunctions_1_5::glTexParameteriv(GLenum target, GLenum
    #      pname, const GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_516glTexParameterivEjjPKi',
        target, pname, params[0],
    )

  @overload(int, int, int)
  def glTexParameteri(self, target: int, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexParameteri(GLenum target,
    GLenum pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexParameteri

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glTexParameteri(GLenum target, GLenum
    #      pname, GLint param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_515glTexParameteriEjji',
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexParameterfv(GLenum target,
    GLenum pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexParameterfv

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
    #  void QOpenGLFunctions_1_5::glTexParameterfv(GLenum target, GLenum
    #      pname, const GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_516glTexParameterfvEjjPKf',
        target, pname, params[0],
    )

  @overload(int, int, float)
  def glTexParameterf(self, target: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexParameterf(GLenum target,
    GLenum pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexParameterf

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glTexParameterf(GLenum target, GLenum
    #      pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_515glTexParameterfEjjf',
        target, pname, param,
    )

  @overload(int, int, int, int)
  def glScissor(self, x: int, y: int, width: int, height: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glScissor(GLint x, GLint y,
    GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glScissor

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
    #  void QOpenGLFunctions_1_5::glScissor(GLint x, GLint y, GLsizei width,
    #      GLsizei height)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_59glScissorEiiii',
        x, y, width, height,
    )

  @overload(int, int)
  def glPolygonMode(self, face: int, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glPolygonMode(GLenum face, GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glPolygonMode

    Parameters
    ----------

    face : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glPolygonMode(GLenum face, GLenum mode)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glPolygonModeEjj', face, mode,
    )

  @overload(float)
  def glPointSize(self, size: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glPointSize(GLfloat size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glPointSize

    Parameters
    ----------

    size : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glPointSize(GLfloat size)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glPointSizeEf', size,
    )

  @overload(float)
  def glLineWidth(self, width: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glLineWidth(GLfloat width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glLineWidth

    Parameters
    ----------

    width : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glLineWidth(GLfloat width)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glLineWidthEf', width,
    )

  @overload(int, int)
  def glHint(self, target: int, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glHint(GLenum target, GLenum
    mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glHint

    Parameters
    ----------

    target : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glHint(GLenum target, GLenum mode)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_56glHintEjj', target, mode,
    )

  @overload(int)
  def glFrontFace(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glFrontFace(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glFrontFace

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glFrontFace(GLenum mode)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glFrontFaceEj', mode,
    )

  @overload(int)
  def glCullFace(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glCullFace(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glCullFace

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glCullFace(GLenum mode)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_510glCullFaceEj', mode)

  @overload(object)
  def glIndexubv(self, c: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glIndexubv(const GLubyte *c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glIndexubv

    Parameters
    ----------

    c : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glIndexubv(const GLubyte *c)
    c = self._memoryOf(c, ctypes.c_ubyte, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glIndexubvEPKh', c[0],
    )

  @overload(int)
  def glIndexub(self, c: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glIndexub(GLubyte c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glIndexub

    Parameters
    ----------

    c : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glIndexub(GLubyte c)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_59glIndexubEh', c)

  @overload(int)
  def glIsTexture(self, texture: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_1_5::glIsTexture(GLuint texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glIsTexture

    Parameters
    ----------

    texture : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_1_5::glIsTexture(GLuint texture)
    return self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glIsTextureEj', texture,
    )

  @overload(int)
  def glGenTextures(self, n: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGenTextures(GLsizei n, GLuint
    *textures)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGenTextures

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'textures', in that order.
    """
    #  void QOpenGLFunctions_1_5::glGenTextures(GLsizei n, GLuint *textures)
    textures = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glGenTexturesEiPj',
        n, ctypes.addressof(textures),
    )
    return textures.value

  @overload(int, object)
  def glDeleteTextures(self, n: int, textures: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glDeleteTextures(GLsizei n, const
    GLuint *textures)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glDeleteTextures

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
    #  void QOpenGLFunctions_1_5::glDeleteTextures(GLsizei n, const GLuint
    #      *textures)
    textures = self._memoryOf(textures, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_516glDeleteTexturesEiPKj',
        n, textures[0],
    )

  @overload(int, int)
  def glBindTexture(self, target: int, texture: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glBindTexture(GLenum target,
    GLuint texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glBindTexture

    Parameters
    ----------

    target : int
      Passed on as it is.

    texture : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glBindTexture(GLenum target, GLuint
    #      texture)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glBindTextureEjj', target, texture,
    )

  @overload(int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, NoneType)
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
      pixels: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexSubImage2D(GLenum target,
    GLint level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei height,
    GLenum format, GLenum type, const GLvoid *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexSubImage2D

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

    pixels : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glTexSubImage2D(GLenum target, GLint level,
    #      GLint xoffset, GLint yoffset, GLsizei width, GLsizei height,
    #      GLenum format, GLenum type, const GLvoid *pixels)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_515glTexSubImage2DEjiiiiijjPKv',
        target, level, xoffset, yoffset, width, height, format, type, pixels,
    )

  @overload(int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, NoneType)
  def glTexSubImage1D(
      self,
      target: int,
      level: int,
      xoffset: int,
      width: int,
      format: int,
      type: int,
      pixels: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexSubImage1D(GLenum target,
    GLint level, GLint xoffset, GLsizei width, GLenum format, GLenum type,
    const GLvoid *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexSubImage1D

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

    pixels : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glTexSubImage1D(GLenum target, GLint level,
    #      GLint xoffset, GLsizei width, GLenum format, GLenum type, const
    #      GLvoid *pixels)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_515glTexSubImage1DEjiiijjPKv',
        target, level, xoffset, width, format, type, pixels,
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glCopyTexSubImage2D(GLenum target,
    GLint level, GLint xoffset, GLint yoffset, GLint x, GLint y, GLsizei
    width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glCopyTexSubImage2D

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
    #  void QOpenGLFunctions_1_5::glCopyTexSubImage2D(GLenum target, GLint
    #      level, GLint xoffset, GLint yoffset, GLint x, GLint y, GLsizei
    #      width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_519glCopyTexSubImage2DEjiiiiiii',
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glCopyTexSubImage1D(GLenum target,
    GLint level, GLint xoffset, GLint x, GLint y, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glCopyTexSubImage1D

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
    #  void QOpenGLFunctions_1_5::glCopyTexSubImage1D(GLenum target, GLint
    #      level, GLint xoffset, GLint x, GLint y, GLsizei width)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_519glCopyTexSubImage1DEjiiiii',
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glCopyTexImage2D(GLenum target,
    GLint level, GLenum internalformat, GLint x, GLint y, GLsizei width,
    GLsizei height, GLint border)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glCopyTexImage2D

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
    #  void QOpenGLFunctions_1_5::glCopyTexImage2D(GLenum target, GLint
    #      level, GLenum internalformat, GLint x, GLint y, GLsizei width,
    #      GLsizei height, GLint border)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_516glCopyTexImage2DEjijiiiii',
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glCopyTexImage1D(GLenum target,
    GLint level, GLenum internalformat, GLint x, GLint y, GLsizei width,
    GLint border)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glCopyTexImage1D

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
    #  void QOpenGLFunctions_1_5::glCopyTexImage1D(GLenum target, GLint
    #      level, GLenum internalformat, GLint x, GLint y, GLsizei width,
    #      GLint border)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_516glCopyTexImage1DEjijiiii',
        target, level, internalformat, x, y, width, border,
    )

  @overload(float, float)
  def glPolygonOffset(self, factor: float, units: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glPolygonOffset(GLfloat factor,
    GLfloat units)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glPolygonOffset

    Parameters
    ----------

    factor : float
      Passed on as it is.

    units : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glPolygonOffset(GLfloat factor, GLfloat
    #      units)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_515glPolygonOffsetEff', factor, units,
    )

  @overload(int, object)
  def glGetPointerv(self, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetPointerv(GLenum pname, GLvoid
    **params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetPointerv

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
    #  void QOpenGLFunctions_1_5::glGetPointerv(GLenum pname, GLvoid
    #      **params)
    params = self._memoryOf(params, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glGetPointervEjPPv',
        pname, params[0],
    )

  @overload(int, int, int, int)
  @overload(int, int, int, NoneType)
  def glDrawElements(
      self,
      mode: int,
      count: int,
      type: int,
      indices: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glDrawElements(GLenum mode,
    GLsizei count, GLenum type, const GLvoid *indices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glDrawElements

    Parameters
    ----------

    mode : int
      Passed on as it is.

    count : int
      Passed on as it is.

    type : int
      Passed on as it is.

    indices : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glDrawElements(GLenum mode, GLsizei count,
    #      GLenum type, const GLvoid *indices)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glDrawElementsEjijPKv',
        mode, count, type, indices,
    )

  @overload(int, int, int)
  def glDrawArrays(self, mode: int, first: int, count: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glDrawArrays(GLenum mode, GLint
    first, GLsizei count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glDrawArrays

    Parameters
    ----------

    mode : int
      Passed on as it is.

    first : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glDrawArrays(GLenum mode, GLint first,
    #      GLsizei count)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glDrawArraysEjii',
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glCopyTexSubImage3D(GLenum target,
    GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLint x, GLint
    y, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glCopyTexSubImage3D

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
    #  void QOpenGLFunctions_1_5::glCopyTexSubImage3D(GLenum target, GLint
    #      level, GLint xoffset, GLint yoffset, GLint zoffset, GLint x, GLint
    #      y, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_519glCopyTexSubImage3DEjiiiiiiii',
        target, level, xoffset, yoffset, zoffset, x, y, width, height,
    )

  @overload(int, int, int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, int, int, NoneType)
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
      pixels: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexSubImage3D(GLenum target,
    GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei width,
    GLsizei height, GLsizei depth, GLenum format, GLenum type, const GLvoid
    *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexSubImage3D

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

    pixels : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glTexSubImage3D(GLenum target, GLint level,
    #      GLint xoffset, GLint yoffset, GLint zoffset, GLsizei width,
    #      GLsizei height, GLsizei depth, GLenum format, GLenum type, const
    #      GLvoid *pixels)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_515glTexSubImage3DEjiiiiiiijjPKv',
        target, level, xoffset, yoffset, zoffset, width, height, depth,
        format, type, pixels,
    )

  @overload(int, int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, int, NoneType)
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
      pixels: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexImage3D(GLenum target, GLint
    level, GLint internalformat, GLsizei width, GLsizei height, GLsizei
    depth, GLint border, GLenum format, GLenum type, const GLvoid *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexImage3D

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

    pixels : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glTexImage3D(GLenum target, GLint level,
    #      GLint internalformat, GLsizei width, GLsizei height, GLsizei
    #      depth, GLint border, GLenum format, GLenum type, const GLvoid
    #      *pixels)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glTexImage3DEjiiiiiijjPKv',
        target, level, internalformat, width, height, depth, border, format,
        type, pixels,
    )

  @overload(int, int, int, int, int, int)
  @overload(int, int, int, int, int, NoneType)
  def glDrawRangeElements(
      self,
      mode: int,
      start: int,
      end: int,
      count: int,
      type: int,
      indices: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glDrawRangeElements(GLenum mode,
    GLuint start, GLuint end, GLsizei count, GLenum type, const GLvoid
    *indices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glDrawRangeElements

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

    indices : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glDrawRangeElements(GLenum mode, GLuint
    #      start, GLuint end, GLsizei count, GLenum type, const GLvoid
    #      *indices)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_519glDrawRangeElementsEjjjijPKv',
        mode, start, end, count, type, indices,
    )

  @overload(int)
  def glBlendEquation(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glBlendEquation(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glBlendEquation

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glBlendEquation(GLenum mode)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_515glBlendEquationEj', mode,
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glBlendColor(GLfloat red, GLfloat
    green, GLfloat blue, GLfloat alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glBlendColor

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
    #  void QOpenGLFunctions_1_5::glBlendColor(GLfloat red, GLfloat green,
    #      GLfloat blue, GLfloat alpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glBlendColorEffff',
        red, green, blue, alpha,
    )

  @overload(int, int, int)
  @overload(int, int, NoneType)
  def glGetCompressedTexImage(
      self,
      target: int,
      level: int,
      img: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetCompressedTexImage(GLenum
    target, GLint level, GLvoid *img)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetCompressedTexImage

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
      Passed on as it is.

    img : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glGetCompressedTexImage(GLenum target,
    #      GLint level, GLvoid *img)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_523glGetCompressedTexImageEjiPv',
        target, level, img,
    )

  @overload(int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, NoneType)
  def glCompressedTexSubImage1D(
      self,
      target: int,
      level: int,
      xoffset: int,
      width: int,
      format: int,
      imageSize: int,
      data: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glCompressedTexSubImage1D(GLenum
    target, GLint level, GLint xoffset, GLsizei width, GLenum format, GLsizei
    imageSize, const GLvoid *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html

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

    data : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glCompressedTexSubImage1D(GLenum target,
    #      GLint level, GLint xoffset, GLsizei width, GLenum format, GLsizei
    #      imageSize, const GLvoid *data)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_525glCompressedTexSubImage1DEjiiijiP'
        'Kv',
        target, level, xoffset, width, format, imageSize, data,
    )

  @overload(int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, NoneType)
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
      data: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glCompressedTexSubImage2D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei
    height, GLenum format, GLsizei imageSize, const GLvoid *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html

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

    data : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glCompressedTexSubImage2D(GLenum target,
    #      GLint level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei
    #      height, GLenum format, GLsizei imageSize, const GLvoid *data)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_525glCompressedTexSubImage2DEjiiiiij'
        'iPKv',
        target, level, xoffset, yoffset, width, height, format, imageSize,
        data,
    )

  @overload(int, int, int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, int, int, NoneType)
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
      data: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glCompressedTexSubImage3D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei
    width, GLsizei height, GLsizei depth, GLenum format, GLsizei imageSize,
    const GLvoid *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html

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

    data : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glCompressedTexSubImage3D(GLenum target,
    #      GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei
    #      width, GLsizei height, GLsizei depth, GLenum format, GLsizei
    #      imageSize, const GLvoid *data)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_525glCompressedTexSubImage3DEjiiiiii'
        'ijiPKv',
        target, level, xoffset, yoffset, zoffset, width, height, depth,
        format, imageSize, data,
    )

  @overload(int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, NoneType)
  def glCompressedTexImage1D(
      self,
      target: int,
      level: int,
      internalformat: int,
      width: int,
      border: int,
      imageSize: int,
      data: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glCompressedTexImage1D(GLenum
    target, GLint level, GLenum internalformat, GLsizei width, GLint border,
    GLsizei imageSize, const GLvoid *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glCompressedTexImage1D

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

    data : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glCompressedTexImage1D(GLenum target, GLint
    #      level, GLenum internalformat, GLsizei width, GLint border, GLsizei
    #      imageSize, const GLvoid *data)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_522glCompressedTexImage1DEjijiiiPKv',
        target, level, internalformat, width, border, imageSize, data,
    )

  @overload(int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, NoneType)
  def glCompressedTexImage2D(
      self,
      target: int,
      level: int,
      internalformat: int,
      width: int,
      height: int,
      border: int,
      imageSize: int,
      data: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glCompressedTexImage2D(GLenum
    target, GLint level, GLenum internalformat, GLsizei width, GLsizei
    height, GLint border, GLsizei imageSize, const GLvoid *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glCompressedTexImage2D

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

    data : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glCompressedTexImage2D(GLenum target, GLint
    #      level, GLenum internalformat, GLsizei width, GLsizei height, GLint
    #      border, GLsizei imageSize, const GLvoid *data)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_522glCompressedTexImage2DEjijiiiiPKv',
        target, level, internalformat, width, height, border, imageSize,
        data,
    )

  @overload(int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, NoneType)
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
      data: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glCompressedTexImage3D(GLenum
    target, GLint level, GLenum internalformat, GLsizei width, GLsizei
    height, GLsizei depth, GLint border, GLsizei imageSize, const GLvoid
    *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glCompressedTexImage3D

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

    data : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glCompressedTexImage3D(GLenum target, GLint
    #      level, GLenum internalformat, GLsizei width, GLsizei height,
    #      GLsizei depth, GLint border, GLsizei imageSize, const GLvoid
    #      *data)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_522glCompressedTexImage3DEjijiiiiiPK'
        'v',
        target, level, internalformat, width, height, depth, border,
        imageSize, data,
    )

  @overload(float, int)
  def glSampleCoverage(self, value: float, invert: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glSampleCoverage(GLfloat value,
    GLboolean invert)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glSampleCoverage

    Parameters
    ----------

    value : float
      Passed on as it is.

    invert : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glSampleCoverage(GLfloat value, GLboolean
    #      invert)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_516glSampleCoverageEfh',
        value, invert,
    )

  @overload(int)
  def glActiveTexture(self, texture: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glActiveTexture(GLenum texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glActiveTexture

    Parameters
    ----------

    texture : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glActiveTexture(GLenum texture)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_515glActiveTextureEj', texture,
    )

  @overload(int, object)
  def glPointParameteriv(self, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glPointParameteriv(GLenum pname,
    const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glPointParameteriv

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
    #  void QOpenGLFunctions_1_5::glPointParameteriv(GLenum pname, const
    #      GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_518glPointParameterivEjPKi',
        pname, params[0],
    )

  @overload(int, int)
  def glPointParameteri(self, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glPointParameteri(GLenum pname,
    GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glPointParameteri

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glPointParameteri(GLenum pname, GLint
    #      param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_517glPointParameteriEji',
        pname, param,
    )

  @overload(int, object)
  def glPointParameterfv(self, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glPointParameterfv(GLenum pname,
    const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glPointParameterfv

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
    #  void QOpenGLFunctions_1_5::glPointParameterfv(GLenum pname, const
    #      GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_518glPointParameterfvEjPKf',
        pname, params[0],
    )

  @overload(int, float)
  def glPointParameterf(self, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glPointParameterf(GLenum pname,
    GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glPointParameterf

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glPointParameterf(GLenum pname, GLfloat
    #      param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_517glPointParameterfEjf',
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiDrawElements(GLenum mode,
    const GLsizei *count, GLenum type, const GLvoid *const *indices, GLsizei
    drawcount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiDrawElements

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
    #  void QOpenGLFunctions_1_5::glMultiDrawElements(GLenum mode, const
    #      GLsizei *count, GLenum type, const GLvoid *const *indices, GLsizei
    #      drawcount)
    count = self._memoryOf(count, ctypes.c_int, False)
    indices = self._memoryOf(indices, ctypes.c_void_p, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_519glMultiDrawElementsEjPKijPKPKvi',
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiDrawArrays(GLenum mode,
    const GLint *first, const GLsizei *count, GLsizei drawcount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiDrawArrays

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
    #  void QOpenGLFunctions_1_5::glMultiDrawArrays(GLenum mode, const GLint
    #      *first, const GLsizei *count, GLsizei drawcount)
    first = self._memoryOf(first, ctypes.c_int, False)
    count = self._memoryOf(count, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_517glMultiDrawArraysEjPKiS1_i',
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glBlendFuncSeparate(GLenum
    sfactorRGB, GLenum dfactorRGB, GLenum sfactorAlpha, GLenum
    dfactorAlpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glBlendFuncSeparate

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
    #  void QOpenGLFunctions_1_5::glBlendFuncSeparate(GLenum sfactorRGB,
    #      GLenum dfactorRGB, GLenum sfactorAlpha, GLenum dfactorAlpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_519glBlendFuncSeparateEjjjj',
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetBufferPointerv(GLenum target,
    GLenum pname, GLvoid **params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetBufferPointerv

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
    #  void QOpenGLFunctions_1_5::glGetBufferPointerv(GLenum target, GLenum
    #      pname, GLvoid **params)
    params = self._memoryOf(params, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_519glGetBufferPointervEjjPPv',
        target, pname, params[0],
    )

  @overload(int, int)
  def glGetBufferParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetBufferParameteriv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetBufferParameteriv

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
    #  void QOpenGLFunctions_1_5::glGetBufferParameteriv(GLenum target,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_522glGetBufferParameterivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glUnmapBuffer(self, target: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_1_5::glUnmapBuffer(GLenum
    target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glUnmapBuffer

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_1_5::glUnmapBuffer(GLenum target)
    return self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glUnmapBufferEj', target,
    )

  @overload(int, int)
  def glMapBuffer(self, target: int, access: int) -> Optional[int]:
    """
    Calls Qt's 'GLvoid *QOpenGLFunctions_1_5::glMapBuffer(GLenum target,
    GLenum access)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMapBuffer

    Parameters
    ----------

    target : int
      Passed on as it is.

    access : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'GLvoid *', as a number; None when Qt gave
      back no address.
    """
    #  GLvoid *QOpenGLFunctions_1_5::glMapBuffer(GLenum target, GLenum
    #      access)
    return self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glMapBufferEjj', target, access,
    )

  @overload(int, int, int, int)
  @overload(int, int, int, NoneType)
  def glGetBufferSubData(
      self,
      target: int,
      offset: int,
      size: int,
      data: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetBufferSubData(GLenum target,
    GLintptr offset, GLsizeiptr size, GLvoid *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetBufferSubData

    Parameters
    ----------

    target : int
      Passed on as it is.

    offset : int
      Passed on as it is.

    size : int
      Passed on as it is.

    data : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glGetBufferSubData(GLenum target, GLintptr
    #      offset, GLsizeiptr size, GLvoid *data)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_518glGetBufferSubDataEjllPv',
        target, offset, size, data,
    )

  @overload(int, int, int, int)
  @overload(int, int, int, NoneType)
  def glBufferSubData(
      self,
      target: int,
      offset: int,
      size: int,
      data: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glBufferSubData(GLenum target,
    GLintptr offset, GLsizeiptr size, const GLvoid *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glBufferSubData

    Parameters
    ----------

    target : int
      Passed on as it is.

    offset : int
      Passed on as it is.

    size : int
      Passed on as it is.

    data : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glBufferSubData(GLenum target, GLintptr
    #      offset, GLsizeiptr size, const GLvoid *data)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_515glBufferSubDataEjllPKv',
        target, offset, size, data,
    )

  @overload(int, int, int, int)
  @overload(int, int, NoneType, int)
  def glBufferData(
      self,
      target: int,
      size: int,
      data: Optional[int],
      usage: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glBufferData(GLenum target,
    GLsizeiptr size, const GLvoid *data, GLenum usage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glBufferData

    Parameters
    ----------

    target : int
      Passed on as it is.

    size : int
      Passed on as it is.

    data : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.

    usage : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glBufferData(GLenum target, GLsizeiptr
    #      size, const GLvoid *data, GLenum usage)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glBufferDataEjlPKvj',
        target, size, data, usage,
    )

  @overload(int)
  def glIsBuffer(self, buffer: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_1_5::glIsBuffer(GLuint buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glIsBuffer

    Parameters
    ----------

    buffer : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_1_5::glIsBuffer(GLuint buffer)
    return self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glIsBufferEj', buffer,
    )

  @overload(int)
  def glGenBuffers(self, n: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGenBuffers(GLsizei n, GLuint
    *buffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGenBuffers

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'buffers', in that order.
    """
    #  void QOpenGLFunctions_1_5::glGenBuffers(GLsizei n, GLuint *buffers)
    buffers = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glGenBuffersEiPj',
        n, ctypes.addressof(buffers),
    )
    return buffers.value

  @overload(int, object)
  def glDeleteBuffers(self, n: int, buffers: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glDeleteBuffers(GLsizei n, const
    GLuint *buffers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glDeleteBuffers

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
    #  void QOpenGLFunctions_1_5::glDeleteBuffers(GLsizei n, const GLuint
    #      *buffers)
    buffers = self._memoryOf(buffers, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_515glDeleteBuffersEiPKj',
        n, buffers[0],
    )

  @overload(int, int)
  def glBindBuffer(self, target: int, buffer: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glBindBuffer(GLenum target, GLuint
    buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glBindBuffer

    Parameters
    ----------

    target : int
      Passed on as it is.

    buffer : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glBindBuffer(GLenum target, GLuint buffer)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glBindBufferEjj', target, buffer,
    )

  @overload(int, int)
  def glGetQueryObjectuiv(self, id: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetQueryObjectuiv(GLuint id,
    GLenum pname, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetQueryObjectuiv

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
    #  void QOpenGLFunctions_1_5::glGetQueryObjectuiv(GLuint id, GLenum
    #      pname, GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_519glGetQueryObjectuivEjjPj',
        id, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetQueryObjectiv(self, id: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetQueryObjectiv(GLuint id,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetQueryObjectiv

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
    #  void QOpenGLFunctions_1_5::glGetQueryObjectiv(GLuint id, GLenum pname,
    #      GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_518glGetQueryObjectivEjjPi',
        id, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetQueryiv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetQueryiv(GLenum target, GLenum
    pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetQueryiv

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
    #  void QOpenGLFunctions_1_5::glGetQueryiv(GLenum target, GLenum pname,
    #      GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glGetQueryivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glEndQuery(self, target: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glEndQuery(GLenum target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glEndQuery

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glEndQuery(GLenum target)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glEndQueryEj', target,
    )

  @overload(int, int)
  def glBeginQuery(self, target: int, id: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glBeginQuery(GLenum target, GLuint
    id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glBeginQuery

    Parameters
    ----------

    target : int
      Passed on as it is.

    id : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glBeginQuery(GLenum target, GLuint id)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glBeginQueryEjj', target, id,
    )

  @overload(int)
  def glIsQuery(self, id: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_1_5::glIsQuery(GLuint id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glIsQuery

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_1_5::glIsQuery(GLuint id)
    return self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_59glIsQueryEj', id,
    )

  @overload(int, object)
  def glDeleteQueries(self, n: int, ids: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glDeleteQueries(GLsizei n, const
    GLuint *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glDeleteQueries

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
    #  void QOpenGLFunctions_1_5::glDeleteQueries(GLsizei n, const GLuint
    #      *ids)
    ids = self._memoryOf(ids, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_515glDeleteQueriesEiPKj', n, ids[0],
    )

  @overload(int)
  def glGenQueries(self, n: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGenQueries(GLsizei n, GLuint
    *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGenQueries

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'ids', in that order.
    """
    #  void QOpenGLFunctions_1_5::glGenQueries(GLsizei n, GLuint *ids)
    ids = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glGenQueriesEiPj',
        n, ctypes.addressof(ids),
    )
    return ids.value

  @overload(float, float, float)
  def glTranslatef(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTranslatef(GLfloat x, GLfloat y,
    GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTranslatef

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glTranslatef(GLfloat x, GLfloat y, GLfloat
    #      z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glTranslatefEfff', x, y, z,
    )

  @overload(float, float, float)
  def glTranslated(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTranslated(GLdouble x, GLdouble
    y, GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTranslated

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glTranslated(GLdouble x, GLdouble y,
    #      GLdouble z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glTranslatedEddd', x, y, z,
    )

  @overload(float, float, float)
  def glScalef(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glScalef(GLfloat x, GLfloat y,
    GLfloat z)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glScalef

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glScalef(GLfloat x, GLfloat y, GLfloat z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_58glScalefEfff', x, y, z,
    )

  @overload(float, float, float)
  def glScaled(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glScaled(GLdouble x, GLdouble y,
    GLdouble z)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glScaled

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glScaled(GLdouble x, GLdouble y, GLdouble
    #      z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_58glScaledEddd', x, y, z,
    )

  @overload(float, float, float, float)
  def glRotatef(self, angle: float, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRotatef(GLfloat angle, GLfloat
    x, GLfloat y, GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRotatef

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
    #  void QOpenGLFunctions_1_5::glRotatef(GLfloat angle, GLfloat x, GLfloat
    #      y, GLfloat z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_59glRotatefEffff', angle, x, y, z,
    )

  @overload(float, float, float, float)
  def glRotated(self, angle: float, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRotated(GLdouble angle, GLdouble
    x, GLdouble y, GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRotated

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
    #  void QOpenGLFunctions_1_5::glRotated(GLdouble angle, GLdouble x,
    #      GLdouble y, GLdouble z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_59glRotatedEdddd', angle, x, y, z,
    )

  def glPushMatrix(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glPushMatrix()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glPushMatrix
    """
    #  void QOpenGLFunctions_1_5::glPushMatrix()
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_512glPushMatrixEv')

  def glPopMatrix(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glPopMatrix()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glPopMatrix
    """
    #  void QOpenGLFunctions_1_5::glPopMatrix()
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_511glPopMatrixEv')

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
    Calls Qt's 'void QOpenGLFunctions_1_5::glOrtho(GLdouble left, GLdouble
    right, GLdouble bottom, GLdouble top, GLdouble zNear, GLdouble zFar)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glOrtho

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
    #  void QOpenGLFunctions_1_5::glOrtho(GLdouble left, GLdouble right,
    #      GLdouble bottom, GLdouble top, GLdouble zNear, GLdouble zFar)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_57glOrthoEdddddd',
        left, right, bottom, top, zNear, zFar,
    )

  @overload(object)
  def glMultMatrixd(self, m: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultMatrixd(const GLdouble *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultMatrixd

    Parameters
    ----------

    m : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glMultMatrixd(const GLdouble *m)
    m = self._memoryOf(m, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glMultMatrixdEPKd', m[0],
    )

  @overload(object)
  def glMultMatrixf(self, m: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultMatrixf(const GLfloat *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultMatrixf

    Parameters
    ----------

    m : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glMultMatrixf(const GLfloat *m)
    m = self._memoryOf(m, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glMultMatrixfEPKf', m[0],
    )

  @overload(int)
  def glMatrixMode(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMatrixMode(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMatrixMode

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glMatrixMode(GLenum mode)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glMatrixModeEj', mode,
    )

  @overload(object)
  def glLoadMatrixd(self, m: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glLoadMatrixd(const GLdouble *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glLoadMatrixd

    Parameters
    ----------

    m : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glLoadMatrixd(const GLdouble *m)
    m = self._memoryOf(m, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glLoadMatrixdEPKd', m[0],
    )

  @overload(object)
  def glLoadMatrixf(self, m: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glLoadMatrixf(const GLfloat *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glLoadMatrixf

    Parameters
    ----------

    m : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glLoadMatrixf(const GLfloat *m)
    m = self._memoryOf(m, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glLoadMatrixfEPKf', m[0],
    )

  def glLoadIdentity(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glLoadIdentity()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glLoadIdentity
    """
    #  void QOpenGLFunctions_1_5::glLoadIdentity()
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_514glLoadIdentityEv')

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
    Calls Qt's 'void QOpenGLFunctions_1_5::glFrustum(GLdouble left, GLdouble
    right, GLdouble bottom, GLdouble top, GLdouble zNear, GLdouble zFar)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glFrustum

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
    #  void QOpenGLFunctions_1_5::glFrustum(GLdouble left, GLdouble right,
    #      GLdouble bottom, GLdouble top, GLdouble zNear, GLdouble zFar)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_59glFrustumEdddddd',
        left, right, bottom, top, zNear, zFar,
    )

  @overload(int)
  def glIsList(self, list: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_1_5::glIsList(GLuint list)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glIsList

    Parameters
    ----------

    list : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLFunctions_1_5::glIsList(GLuint list)
    return self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_58glIsListEj', list,
    )

  @overload(int, int)
  def glGetTexGeniv(self, coord: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetTexGeniv(GLenum coord, GLenum
    pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetTexGeniv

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
    #  void QOpenGLFunctions_1_5::glGetTexGeniv(GLenum coord, GLenum pname,
    #      GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glGetTexGenivEjjPi',
        coord, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexGenfv(self, coord: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetTexGenfv(GLenum coord, GLenum
    pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetTexGenfv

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
    #  void QOpenGLFunctions_1_5::glGetTexGenfv(GLenum coord, GLenum pname,
    #      GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glGetTexGenfvEjjPf',
        coord, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexGendv(self, coord: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetTexGendv(GLenum coord, GLenum
    pname, GLdouble *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetTexGendv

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
    #  void QOpenGLFunctions_1_5::glGetTexGendv(GLenum coord, GLenum pname,
    #      GLdouble *params)
    params = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glGetTexGendvEjjPd',
        coord, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexEnviv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetTexEnviv(GLenum target,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetTexEnviv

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
    #  void QOpenGLFunctions_1_5::glGetTexEnviv(GLenum target, GLenum pname,
    #      GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glGetTexEnvivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetTexEnvfv(self, target: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetTexEnvfv(GLenum target,
    GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetTexEnvfv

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
    #  void QOpenGLFunctions_1_5::glGetTexEnvfv(GLenum target, GLenum pname,
    #      GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glGetTexEnvfvEjjPf',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  def glGetPolygonStipple(self) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetPolygonStipple(GLubyte
    *mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetPolygonStipple

    Returns
    -------

    int
      What Qt left in 'mask', in that order.
    """
    #  void QOpenGLFunctions_1_5::glGetPolygonStipple(GLubyte *mask)
    mask = ctypes.c_ubyte()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_519glGetPolygonStippleEPh',
        ctypes.addressof(mask),
    )
    return mask.value

  @overload(int)
  def glGetPixelMapusv(self, map: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetPixelMapusv(GLenum map,
    GLushort *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetPixelMapusv

    Parameters
    ----------

    map : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'values', in that order.
    """
    #  void QOpenGLFunctions_1_5::glGetPixelMapusv(GLenum map, GLushort
    #      *values)
    values = ctypes.c_ushort()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_516glGetPixelMapusvEjPt',
        map, ctypes.addressof(values),
    )
    return values.value

  @overload(int)
  def glGetPixelMapuiv(self, map: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetPixelMapuiv(GLenum map,
    GLuint *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetPixelMapuiv

    Parameters
    ----------

    map : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'values', in that order.
    """
    #  void QOpenGLFunctions_1_5::glGetPixelMapuiv(GLenum map, GLuint
    #      *values)
    values = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_516glGetPixelMapuivEjPj',
        map, ctypes.addressof(values),
    )
    return values.value

  @overload(int)
  def glGetPixelMapfv(self, map: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetPixelMapfv(GLenum map,
    GLfloat *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetPixelMapfv

    Parameters
    ----------

    map : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'values', in that order.
    """
    #  void QOpenGLFunctions_1_5::glGetPixelMapfv(GLenum map, GLfloat
    #      *values)
    values = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_515glGetPixelMapfvEjPf',
        map, ctypes.addressof(values),
    )
    return values.value

  @overload(int, int)
  def glGetMaterialiv(self, face: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetMaterialiv(GLenum face,
    GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetMaterialiv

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
    #  void QOpenGLFunctions_1_5::glGetMaterialiv(GLenum face, GLenum pname,
    #      GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_515glGetMaterialivEjjPi',
        face, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetMaterialfv(self, face: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetMaterialfv(GLenum face,
    GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetMaterialfv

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
    #  void QOpenGLFunctions_1_5::glGetMaterialfv(GLenum face, GLenum pname,
    #      GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_515glGetMaterialfvEjjPf',
        face, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetMapiv(self, target: int, query: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetMapiv(GLenum target, GLenum
    query, GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetMapiv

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
    #  void QOpenGLFunctions_1_5::glGetMapiv(GLenum target, GLenum query,
    #      GLint *v)
    v = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glGetMapivEjjPi',
        target, query, ctypes.addressof(v),
    )
    return v.value

  @overload(int, int)
  def glGetMapfv(self, target: int, query: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetMapfv(GLenum target, GLenum
    query, GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetMapfv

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
    #  void QOpenGLFunctions_1_5::glGetMapfv(GLenum target, GLenum query,
    #      GLfloat *v)
    v = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glGetMapfvEjjPf',
        target, query, ctypes.addressof(v),
    )
    return v.value

  @overload(int, int)
  def glGetMapdv(self, target: int, query: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetMapdv(GLenum target, GLenum
    query, GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetMapdv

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
    #  void QOpenGLFunctions_1_5::glGetMapdv(GLenum target, GLenum query,
    #      GLdouble *v)
    v = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glGetMapdvEjjPd',
        target, query, ctypes.addressof(v),
    )
    return v.value

  @overload(int, int)
  def glGetLightiv(self, light: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetLightiv(GLenum light, GLenum
    pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetLightiv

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
    #  void QOpenGLFunctions_1_5::glGetLightiv(GLenum light, GLenum pname,
    #      GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glGetLightivEjjPi',
        light, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetLightfv(self, light: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetLightfv(GLenum light, GLenum
    pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetLightfv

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
    #  void QOpenGLFunctions_1_5::glGetLightfv(GLenum light, GLenum pname,
    #      GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glGetLightfvEjjPf',
        light, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glGetClipPlane(self, plane: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetClipPlane(GLenum plane,
    GLdouble *equation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetClipPlane

    Parameters
    ----------

    plane : int
      Passed on as it is.

    Returns
    -------

    float
      What Qt left in 'equation', in that order.
    """
    #  void QOpenGLFunctions_1_5::glGetClipPlane(GLenum plane, GLdouble
    #      *equation)
    equation = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glGetClipPlaneEjPd',
        plane, ctypes.addressof(equation),
    )
    return equation.value

  @overload(int, int, int, int, int)
  @overload(int, int, int, int, NoneType)
  def glDrawPixels(
      self,
      width: int,
      height: int,
      format: int,
      type: int,
      pixels: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glDrawPixels(GLsizei width,
    GLsizei height, GLenum format, GLenum type, const GLvoid *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glDrawPixels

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

    pixels : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glDrawPixels(GLsizei width, GLsizei height,
    #      GLenum format, GLenum type, const GLvoid *pixels)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glDrawPixelsEiijjPKv',
        width, height, format, type, pixels,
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glCopyPixels(GLint x, GLint y,
    GLsizei width, GLsizei height, GLenum type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glCopyPixels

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
    #  void QOpenGLFunctions_1_5::glCopyPixels(GLint x, GLint y, GLsizei
    #      width, GLsizei height, GLenum type)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glCopyPixelsEiiiij',
        x, y, width, height, type,
    )

  @overload(int, int, object)
  def glPixelMapusv(self, map: int, mapsize: int, values: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glPixelMapusv(GLenum map, GLint
    mapsize, const GLushort *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glPixelMapusv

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
    #  void QOpenGLFunctions_1_5::glPixelMapusv(GLenum map, GLint mapsize,
    #      const GLushort *values)
    values = self._memoryOf(values, ctypes.c_ushort, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glPixelMapusvEjiPKt',
        map, mapsize, values[0],
    )

  @overload(int, int, object)
  def glPixelMapuiv(self, map: int, mapsize: int, values: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glPixelMapuiv(GLenum map, GLint
    mapsize, const GLuint *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glPixelMapuiv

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
    #  void QOpenGLFunctions_1_5::glPixelMapuiv(GLenum map, GLint mapsize,
    #      const GLuint *values)
    values = self._memoryOf(values, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glPixelMapuivEjiPKj',
        map, mapsize, values[0],
    )

  @overload(int, int, object)
  def glPixelMapfv(self, map: int, mapsize: int, values: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glPixelMapfv(GLenum map, GLint
    mapsize, const GLfloat *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glPixelMapfv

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
    #  void QOpenGLFunctions_1_5::glPixelMapfv(GLenum map, GLint mapsize,
    #      const GLfloat *values)
    values = self._memoryOf(values, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glPixelMapfvEjiPKf',
        map, mapsize, values[0],
    )

  @overload(int, int)
  def glPixelTransferi(self, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glPixelTransferi(GLenum pname,
    GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glPixelTransferi

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glPixelTransferi(GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_516glPixelTransferiEji', pname, param,
    )

  @overload(int, float)
  def glPixelTransferf(self, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glPixelTransferf(GLenum pname,
    GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glPixelTransferf

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glPixelTransferf(GLenum pname, GLfloat
    #      param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_516glPixelTransferfEjf', pname, param,
    )

  @overload(float, float)
  def glPixelZoom(self, xfactor: float, yfactor: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glPixelZoom(GLfloat xfactor,
    GLfloat yfactor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glPixelZoom

    Parameters
    ----------

    xfactor : float
      Passed on as it is.

    yfactor : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glPixelZoom(GLfloat xfactor, GLfloat
    #      yfactor)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glPixelZoomEff', xfactor, yfactor,
    )

  @overload(int, float)
  def glAlphaFunc(self, func: int, ref: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glAlphaFunc(GLenum func, GLfloat
    ref)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glAlphaFunc

    Parameters
    ----------

    func : int
      Passed on as it is.

    ref : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glAlphaFunc(GLenum func, GLfloat ref)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glAlphaFuncEjf', func, ref,
    )

  @overload(int, int)
  def glEvalPoint2(self, i: int, j: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glEvalPoint2(GLint i, GLint j)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glEvalPoint2

    Parameters
    ----------

    i : int
      Passed on as it is.

    j : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glEvalPoint2(GLint i, GLint j)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glEvalPoint2Eii', i, j,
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glEvalMesh2(GLenum mode, GLint i1,
    GLint i2, GLint j1, GLint j2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glEvalMesh2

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
    #  void QOpenGLFunctions_1_5::glEvalMesh2(GLenum mode, GLint i1, GLint
    #      i2, GLint j1, GLint j2)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glEvalMesh2Ejiiii',
        mode, i1, i2, j1, j2,
    )

  @overload(int)
  def glEvalPoint1(self, i: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glEvalPoint1(GLint i)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glEvalPoint1

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glEvalPoint1(GLint i)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_512glEvalPoint1Ei', i)

  @overload(int, int, int)
  def glEvalMesh1(self, mode: int, i1: int, i2: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glEvalMesh1(GLenum mode, GLint i1,
    GLint i2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glEvalMesh1

    Parameters
    ----------

    mode : int
      Passed on as it is.

    i1 : int
      Passed on as it is.

    i2 : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glEvalMesh1(GLenum mode, GLint i1, GLint
    #      i2)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glEvalMesh1Ejii', mode, i1, i2,
    )

  @overload(object)
  def glEvalCoord2fv(self, u: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glEvalCoord2fv(const GLfloat *u)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glEvalCoord2fv

    Parameters
    ----------

    u : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glEvalCoord2fv(const GLfloat *u)
    u = self._memoryOf(u, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glEvalCoord2fvEPKf', u[0],
    )

  @overload(float, float)
  def glEvalCoord2f(self, u: float, v: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glEvalCoord2f(GLfloat u, GLfloat
    v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glEvalCoord2f

    Parameters
    ----------

    u : float
      Passed on as it is.

    v : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glEvalCoord2f(GLfloat u, GLfloat v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glEvalCoord2fEff', u, v,
    )

  @overload(object)
  def glEvalCoord2dv(self, u: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glEvalCoord2dv(const GLdouble
    *u)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glEvalCoord2dv

    Parameters
    ----------

    u : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glEvalCoord2dv(const GLdouble *u)
    u = self._memoryOf(u, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glEvalCoord2dvEPKd', u[0],
    )

  @overload(float, float)
  def glEvalCoord2d(self, u: float, v: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glEvalCoord2d(GLdouble u, GLdouble
    v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glEvalCoord2d

    Parameters
    ----------

    u : float
      Passed on as it is.

    v : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glEvalCoord2d(GLdouble u, GLdouble v)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glEvalCoord2dEdd', u, v,
    )

  @overload(object)
  def glEvalCoord1fv(self, u: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glEvalCoord1fv(const GLfloat *u)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glEvalCoord1fv

    Parameters
    ----------

    u : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glEvalCoord1fv(const GLfloat *u)
    u = self._memoryOf(u, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glEvalCoord1fvEPKf', u[0],
    )

  @overload(float)
  def glEvalCoord1f(self, u: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glEvalCoord1f(GLfloat u)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glEvalCoord1f

    Parameters
    ----------

    u : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glEvalCoord1f(GLfloat u)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_513glEvalCoord1fEf', u)

  @overload(object)
  def glEvalCoord1dv(self, u: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glEvalCoord1dv(const GLdouble
    *u)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glEvalCoord1dv

    Parameters
    ----------

    u : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glEvalCoord1dv(const GLdouble *u)
    u = self._memoryOf(u, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glEvalCoord1dvEPKd', u[0],
    )

  @overload(float)
  def glEvalCoord1d(self, u: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glEvalCoord1d(GLdouble u)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glEvalCoord1d

    Parameters
    ----------

    u : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glEvalCoord1d(GLdouble u)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_513glEvalCoord1dEd', u)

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
    Calls Qt's 'void QOpenGLFunctions_1_5::glMapGrid2f(GLint un, GLfloat u1,
    GLfloat u2, GLint vn, GLfloat v1, GLfloat v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMapGrid2f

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
    #  void QOpenGLFunctions_1_5::glMapGrid2f(GLint un, GLfloat u1, GLfloat
    #      u2, GLint vn, GLfloat v1, GLfloat v2)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glMapGrid2fEiffiff',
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glMapGrid2d(GLint un, GLdouble u1,
    GLdouble u2, GLint vn, GLdouble v1, GLdouble v2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMapGrid2d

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
    #  void QOpenGLFunctions_1_5::glMapGrid2d(GLint un, GLdouble u1, GLdouble
    #      u2, GLint vn, GLdouble v1, GLdouble v2)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glMapGrid2dEiddidd',
        un, u1, u2, vn, v1, v2,
    )

  @overload(int, float, float)
  def glMapGrid1f(self, un: int, u1: float, u2: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMapGrid1f(GLint un, GLfloat u1,
    GLfloat u2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMapGrid1f

    Parameters
    ----------

    un : int
      Passed on as it is.

    u1 : float
      Passed on as it is.

    u2 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glMapGrid1f(GLint un, GLfloat u1, GLfloat
    #      u2)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glMapGrid1fEiff', un, u1, u2,
    )

  @overload(int, float, float)
  def glMapGrid1d(self, un: int, u1: float, u2: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMapGrid1d(GLint un, GLdouble u1,
    GLdouble u2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMapGrid1d

    Parameters
    ----------

    un : int
      Passed on as it is.

    u1 : float
      Passed on as it is.

    u2 : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glMapGrid1d(GLint un, GLdouble u1, GLdouble
    #      u2)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glMapGrid1dEidd', un, u1, u2,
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glMap2f(GLenum target, GLfloat u1,
    GLfloat u2, GLint ustride, GLint uorder, GLfloat v1, GLfloat v2, GLint
    vstride, GLint vorder, const GLfloat *points)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMap2f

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
    #  void QOpenGLFunctions_1_5::glMap2f(GLenum target, GLfloat u1, GLfloat
    #      u2, GLint ustride, GLint uorder, GLfloat v1, GLfloat v2, GLint
    #      vstride, GLint vorder, const GLfloat *points)
    points = self._memoryOf(points, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_57glMap2fEjffiiffiiPKf',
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glMap2d(GLenum target, GLdouble
    u1, GLdouble u2, GLint ustride, GLint uorder, GLdouble v1, GLdouble v2,
    GLint vstride, GLint vorder, const GLdouble *points)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMap2d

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
    #  void QOpenGLFunctions_1_5::glMap2d(GLenum target, GLdouble u1,
    #      GLdouble u2, GLint ustride, GLint uorder, GLdouble v1, GLdouble
    #      v2, GLint vstride, GLint vorder, const GLdouble *points)
    points = self._memoryOf(points, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_57glMap2dEjddiiddiiPKd',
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glMap1f(GLenum target, GLfloat u1,
    GLfloat u2, GLint stride, GLint order, const GLfloat *points)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMap1f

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
    #  void QOpenGLFunctions_1_5::glMap1f(GLenum target, GLfloat u1, GLfloat
    #      u2, GLint stride, GLint order, const GLfloat *points)
    points = self._memoryOf(points, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_57glMap1fEjffiiPKf',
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glMap1d(GLenum target, GLdouble
    u1, GLdouble u2, GLint stride, GLint order, const GLdouble *points)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMap1d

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
    #  void QOpenGLFunctions_1_5::glMap1d(GLenum target, GLdouble u1,
    #      GLdouble u2, GLint stride, GLint order, const GLdouble *points)
    points = self._memoryOf(points, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_57glMap1dEjddiiPKd',
        target, u1, u2, stride, order, points[0],
    )

  @overload(int)
  def glPushAttrib(self, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glPushAttrib(GLbitfield mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glPushAttrib

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glPushAttrib(GLbitfield mask)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glPushAttribEj', mask,
    )

  def glPopAttrib(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glPopAttrib()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glPopAttrib
    """
    #  void QOpenGLFunctions_1_5::glPopAttrib()
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_511glPopAttribEv')

  @overload(int, float)
  def glAccum(self, op: int, value: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glAccum(GLenum op, GLfloat
    value)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glAccum

    Parameters
    ----------

    op : int
      Passed on as it is.

    value : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glAccum(GLenum op, GLfloat value)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_57glAccumEjf', op, value,
    )

  @overload(int)
  def glIndexMask(self, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glIndexMask(GLuint mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glIndexMask

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glIndexMask(GLuint mask)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glIndexMaskEj', mask,
    )

  @overload(float)
  def glClearIndex(self, c: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glClearIndex(GLfloat c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glClearIndex

    Parameters
    ----------

    c : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glClearIndex(GLfloat c)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_512glClearIndexEf', c)

  @overload(float, float, float, float)
  def glClearAccum(
      self,
      red: float,
      green: float,
      blue: float,
      alpha: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glClearAccum(GLfloat red, GLfloat
    green, GLfloat blue, GLfloat alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glClearAccum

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
    #  void QOpenGLFunctions_1_5::glClearAccum(GLfloat red, GLfloat green,
    #      GLfloat blue, GLfloat alpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glClearAccumEffff',
        red, green, blue, alpha,
    )

  @overload(int)
  def glPushName(self, name: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glPushName(GLuint name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glPushName

    Parameters
    ----------

    name : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glPushName(GLuint name)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_510glPushNameEj', name)

  def glPopName(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glPopName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glPopName
    """
    #  void QOpenGLFunctions_1_5::glPopName()
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_59glPopNameEv')

  @overload(float)
  def glPassThrough(self, token: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glPassThrough(GLfloat token)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glPassThrough

    Parameters
    ----------

    token : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glPassThrough(GLfloat token)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glPassThroughEf', token,
    )

  @overload(int)
  def glLoadName(self, name: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glLoadName(GLuint name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glLoadName

    Parameters
    ----------

    name : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glLoadName(GLuint name)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_510glLoadNameEj', name)

  def glInitNames(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glInitNames()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glInitNames
    """
    #  void QOpenGLFunctions_1_5::glInitNames()
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_511glInitNamesEv')

  @overload(int)
  def glRenderMode(self, mode: int) -> int:
    """
    Calls Qt's 'GLint QOpenGLFunctions_1_5::glRenderMode(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRenderMode

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  GLint QOpenGLFunctions_1_5::glRenderMode(GLenum mode)
    return self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glRenderModeEj', mode,
    )

  @overload(int)
  def glSelectBuffer(self, size: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glSelectBuffer(GLsizei size,
    GLuint *buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glSelectBuffer

    Parameters
    ----------

    size : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'buffer', in that order.
    """
    #  void QOpenGLFunctions_1_5::glSelectBuffer(GLsizei size, GLuint
    #      *buffer)
    buffer = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glSelectBufferEiPj',
        size, ctypes.addressof(buffer),
    )
    return buffer.value

  @overload(int, int)
  def glFeedbackBuffer(self, size: int, type: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glFeedbackBuffer(GLsizei size,
    GLenum type, GLfloat *buffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glFeedbackBuffer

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
    #  void QOpenGLFunctions_1_5::glFeedbackBuffer(GLsizei size, GLenum type,
    #      GLfloat *buffer)
    buffer = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_516glFeedbackBufferEijPf',
        size, type, ctypes.addressof(buffer),
    )
    return buffer.value

  @overload(int, int, object)
  def glTexGeniv(self, coord: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexGeniv(GLenum coord, GLenum
    pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexGeniv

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
    #  void QOpenGLFunctions_1_5::glTexGeniv(GLenum coord, GLenum pname,
    #      const GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glTexGenivEjjPKi',
        coord, pname, params[0],
    )

  @overload(int, int, int)
  def glTexGeni(self, coord: int, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexGeni(GLenum coord, GLenum
    pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexGeni

    Parameters
    ----------

    coord : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glTexGeni(GLenum coord, GLenum pname, GLint
    #      param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_59glTexGeniEjji', coord, pname, param,
    )

  @overload(int, int, object)
  def glTexGenfv(self, coord: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexGenfv(GLenum coord, GLenum
    pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexGenfv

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
    #  void QOpenGLFunctions_1_5::glTexGenfv(GLenum coord, GLenum pname,
    #      const GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glTexGenfvEjjPKf',
        coord, pname, params[0],
    )

  @overload(int, int, float)
  def glTexGenf(self, coord: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexGenf(GLenum coord, GLenum
    pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexGenf

    Parameters
    ----------

    coord : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glTexGenf(GLenum coord, GLenum pname,
    #      GLfloat param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_59glTexGenfEjjf', coord, pname, param,
    )

  @overload(int, int, object)
  def glTexGendv(self, coord: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexGendv(GLenum coord, GLenum
    pname, const GLdouble *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexGendv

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
    #  void QOpenGLFunctions_1_5::glTexGendv(GLenum coord, GLenum pname,
    #      const GLdouble *params)
    params = self._memoryOf(params, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glTexGendvEjjPKd',
        coord, pname, params[0],
    )

  @overload(int, int, float)
  def glTexGend(self, coord: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexGend(GLenum coord, GLenum
    pname, GLdouble param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexGend

    Parameters
    ----------

    coord : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glTexGend(GLenum coord, GLenum pname,
    #      GLdouble param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_59glTexGendEjjd', coord, pname, param,
    )

  @overload(int, int, object)
  def glTexEnviv(self, target: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexEnviv(GLenum target, GLenum
    pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexEnviv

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
    #  void QOpenGLFunctions_1_5::glTexEnviv(GLenum target, GLenum pname,
    #      const GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glTexEnvivEjjPKi',
        target, pname, params[0],
    )

  @overload(int, int, int)
  def glTexEnvi(self, target: int, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexEnvi(GLenum target, GLenum
    pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexEnvi

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glTexEnvi(GLenum target, GLenum pname,
    #      GLint param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_59glTexEnviEjji',
        target, pname, param,
    )

  @overload(int, int, object)
  def glTexEnvfv(self, target: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexEnvfv(GLenum target, GLenum
    pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexEnvfv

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
    #  void QOpenGLFunctions_1_5::glTexEnvfv(GLenum target, GLenum pname,
    #      const GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glTexEnvfvEjjPKf',
        target, pname, params[0],
    )

  @overload(int, int, float)
  def glTexEnvf(self, target: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexEnvf(GLenum target, GLenum
    pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexEnvf

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glTexEnvf(GLenum target, GLenum pname,
    #      GLfloat param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_59glTexEnvfEjjf',
        target, pname, param,
    )

  @overload(int)
  def glShadeModel(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glShadeModel(GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glShadeModel

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glShadeModel(GLenum mode)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glShadeModelEj', mode,
    )

  @overload(object)
  def glPolygonStipple(self, mask: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glPolygonStipple(const GLubyte
    *mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glPolygonStipple

    Parameters
    ----------

    mask : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glPolygonStipple(const GLubyte *mask)
    mask = self._memoryOf(mask, ctypes.c_ubyte, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_516glPolygonStippleEPKh', mask[0],
    )

  @overload(int, int, object)
  def glMaterialiv(self, face: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMaterialiv(GLenum face, GLenum
    pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMaterialiv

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
    #  void QOpenGLFunctions_1_5::glMaterialiv(GLenum face, GLenum pname,
    #      const GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glMaterialivEjjPKi',
        face, pname, params[0],
    )

  @overload(int, int, int)
  def glMateriali(self, face: int, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMateriali(GLenum face, GLenum
    pname, GLint param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMateriali

    Parameters
    ----------

    face : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glMateriali(GLenum face, GLenum pname,
    #      GLint param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glMaterialiEjji',
        face, pname, param,
    )

  @overload(int, int, object)
  def glMaterialfv(self, face: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMaterialfv(GLenum face, GLenum
    pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMaterialfv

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
    #  void QOpenGLFunctions_1_5::glMaterialfv(GLenum face, GLenum pname,
    #      const GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glMaterialfvEjjPKf',
        face, pname, params[0],
    )

  @overload(int, int, float)
  def glMaterialf(self, face: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMaterialf(GLenum face, GLenum
    pname, GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMaterialf

    Parameters
    ----------

    face : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glMaterialf(GLenum face, GLenum pname,
    #      GLfloat param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glMaterialfEjjf',
        face, pname, param,
    )

  @overload(int, int)
  def glLineStipple(self, factor: int, pattern: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glLineStipple(GLint factor,
    GLushort pattern)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glLineStipple

    Parameters
    ----------

    factor : int
      Passed on as it is.

    pattern : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glLineStipple(GLint factor, GLushort
    #      pattern)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glLineStippleEit', factor, pattern,
    )

  @overload(int, object)
  def glLightModeliv(self, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glLightModeliv(GLenum pname, const
    GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glLightModeliv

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
    #  void QOpenGLFunctions_1_5::glLightModeliv(GLenum pname, const GLint
    #      *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glLightModelivEjPKi',
        pname, params[0],
    )

  @overload(int, int)
  def glLightModeli(self, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glLightModeli(GLenum pname, GLint
    param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glLightModeli

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glLightModeli(GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glLightModeliEji', pname, param,
    )

  @overload(int, object)
  def glLightModelfv(self, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glLightModelfv(GLenum pname, const
    GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glLightModelfv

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
    #  void QOpenGLFunctions_1_5::glLightModelfv(GLenum pname, const GLfloat
    #      *params)
    params = self._memoryOf(params, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glLightModelfvEjPKf',
        pname, params[0],
    )

  @overload(int, float)
  def glLightModelf(self, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glLightModelf(GLenum pname,
    GLfloat param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glLightModelf

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glLightModelf(GLenum pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glLightModelfEjf', pname, param,
    )

  @overload(int, int, object)
  def glLightiv(self, light: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glLightiv(GLenum light, GLenum
    pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glLightiv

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
    #  void QOpenGLFunctions_1_5::glLightiv(GLenum light, GLenum pname, const
    #      GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_59glLightivEjjPKi',
        light, pname, params[0],
    )

  @overload(int, int, int)
  def glLighti(self, light: int, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glLighti(GLenum light, GLenum
    pname, GLint param)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glLighti

    Parameters
    ----------

    light : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glLighti(GLenum light, GLenum pname, GLint
    #      param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_58glLightiEjji', light, pname, param,
    )

  @overload(int, int, object)
  def glLightfv(self, light: int, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glLightfv(GLenum light, GLenum
    pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glLightfv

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
    #  void QOpenGLFunctions_1_5::glLightfv(GLenum light, GLenum pname, const
    #      GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_59glLightfvEjjPKf',
        light, pname, params[0],
    )

  @overload(int, int, float)
  def glLightf(self, light: int, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glLightf(GLenum light, GLenum
    pname, GLfloat param)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glLightf

    Parameters
    ----------

    light : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glLightf(GLenum light, GLenum pname,
    #      GLfloat param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_58glLightfEjjf', light, pname, param,
    )

  @overload(int, object)
  def glFogiv(self, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glFogiv(GLenum pname, const GLint
    *params)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glFogiv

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
    #  void QOpenGLFunctions_1_5::glFogiv(GLenum pname, const GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_57glFogivEjPKi', pname, params[0],
    )

  @overload(int, int)
  def glFogi(self, pname: int, param: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glFogi(GLenum pname, GLint
    param)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glFogi

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glFogi(GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_56glFogiEji', pname, param,
    )

  @overload(int, object)
  def glFogfv(self, pname: int, params: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glFogfv(GLenum pname, const
    GLfloat *params)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glFogfv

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
    #  void QOpenGLFunctions_1_5::glFogfv(GLenum pname, const GLfloat
    #      *params)
    params = self._memoryOf(params, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_57glFogfvEjPKf', pname, params[0],
    )

  @overload(int, float)
  def glFogf(self, pname: int, param: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glFogf(GLenum pname, GLfloat
    param)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glFogf

    Parameters
    ----------

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glFogf(GLenum pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_56glFogfEjf', pname, param,
    )

  @overload(int, int)
  def glColorMaterial(self, face: int, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColorMaterial(GLenum face,
    GLenum mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColorMaterial

    Parameters
    ----------

    face : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glColorMaterial(GLenum face, GLenum mode)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_515glColorMaterialEjj', face, mode,
    )

  @overload(int, object)
  def glClipPlane(self, plane: int, equation: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glClipPlane(GLenum plane, const
    GLdouble *equation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glClipPlane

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
    #  void QOpenGLFunctions_1_5::glClipPlane(GLenum plane, const GLdouble
    #      *equation)
    equation = self._memoryOf(equation, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glClipPlaneEjPKd',
        plane, equation[0],
    )

  @overload(object)
  def glVertex4sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glVertex4sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glVertex4sv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glVertex4sv(const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glVertex4svEPKs', v[0],
    )

  @overload(int, int, int, int)
  def glVertex4s(self, x: int, y: int, z: int, w: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glVertex4s(GLshort x, GLshort y,
    GLshort z, GLshort w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glVertex4s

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
    #  void QOpenGLFunctions_1_5::glVertex4s(GLshort x, GLshort y, GLshort z,
    #      GLshort w)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glVertex4sEssss', x, y, z, w,
    )

  @overload(object)
  def glVertex4iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glVertex4iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glVertex4iv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glVertex4iv(const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glVertex4ivEPKi', v[0],
    )

  @overload(int, int, int, int)
  def glVertex4i(self, x: int, y: int, z: int, w: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glVertex4i(GLint x, GLint y, GLint
    z, GLint w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glVertex4i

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
    #  void QOpenGLFunctions_1_5::glVertex4i(GLint x, GLint y, GLint z, GLint
    #      w)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glVertex4iEiiii', x, y, z, w,
    )

  @overload(object)
  def glVertex4fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glVertex4fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glVertex4fv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glVertex4fv(const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glVertex4fvEPKf', v[0],
    )

  @overload(float, float, float, float)
  def glVertex4f(self, x: float, y: float, z: float, w: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glVertex4f(GLfloat x, GLfloat y,
    GLfloat z, GLfloat w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glVertex4f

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
    #  void QOpenGLFunctions_1_5::glVertex4f(GLfloat x, GLfloat y, GLfloat z,
    #      GLfloat w)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glVertex4fEffff', x, y, z, w,
    )

  @overload(object)
  def glVertex4dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glVertex4dv(const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glVertex4dv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glVertex4dv(const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glVertex4dvEPKd', v[0],
    )

  @overload(float, float, float, float)
  def glVertex4d(self, x: float, y: float, z: float, w: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glVertex4d(GLdouble x, GLdouble y,
    GLdouble z, GLdouble w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glVertex4d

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
    #  void QOpenGLFunctions_1_5::glVertex4d(GLdouble x, GLdouble y, GLdouble
    #      z, GLdouble w)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glVertex4dEdddd', x, y, z, w,
    )

  @overload(object)
  def glVertex3sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glVertex3sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glVertex3sv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glVertex3sv(const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glVertex3svEPKs', v[0],
    )

  @overload(int, int, int)
  def glVertex3s(self, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glVertex3s(GLshort x, GLshort y,
    GLshort z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glVertex3s

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glVertex3s(GLshort x, GLshort y, GLshort z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glVertex3sEsss', x, y, z,
    )

  @overload(object)
  def glVertex3iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glVertex3iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glVertex3iv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glVertex3iv(const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glVertex3ivEPKi', v[0],
    )

  @overload(int, int, int)
  def glVertex3i(self, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glVertex3i(GLint x, GLint y, GLint
    z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glVertex3i

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glVertex3i(GLint x, GLint y, GLint z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glVertex3iEiii', x, y, z,
    )

  @overload(object)
  def glVertex3fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glVertex3fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glVertex3fv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glVertex3fv(const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glVertex3fvEPKf', v[0],
    )

  @overload(float, float, float)
  def glVertex3f(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glVertex3f(GLfloat x, GLfloat y,
    GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glVertex3f

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glVertex3f(GLfloat x, GLfloat y, GLfloat z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glVertex3fEfff', x, y, z,
    )

  @overload(object)
  def glVertex3dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glVertex3dv(const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glVertex3dv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glVertex3dv(const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glVertex3dvEPKd', v[0],
    )

  @overload(float, float, float)
  def glVertex3d(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glVertex3d(GLdouble x, GLdouble y,
    GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glVertex3d

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glVertex3d(GLdouble x, GLdouble y, GLdouble
    #      z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glVertex3dEddd', x, y, z,
    )

  @overload(object)
  def glVertex2sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glVertex2sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glVertex2sv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glVertex2sv(const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glVertex2svEPKs', v[0],
    )

  @overload(int, int)
  def glVertex2s(self, x: int, y: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glVertex2s(GLshort x, GLshort y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glVertex2s

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glVertex2s(GLshort x, GLshort y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glVertex2sEss', x, y,
    )

  @overload(object)
  def glVertex2iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glVertex2iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glVertex2iv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glVertex2iv(const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glVertex2ivEPKi', v[0],
    )

  @overload(int, int)
  def glVertex2i(self, x: int, y: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glVertex2i(GLint x, GLint y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glVertex2i

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glVertex2i(GLint x, GLint y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glVertex2iEii', x, y,
    )

  @overload(object)
  def glVertex2fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glVertex2fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glVertex2fv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glVertex2fv(const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glVertex2fvEPKf', v[0],
    )

  @overload(float, float)
  def glVertex2f(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glVertex2f(GLfloat x, GLfloat y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glVertex2f

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glVertex2f(GLfloat x, GLfloat y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glVertex2fEff', x, y,
    )

  @overload(object)
  def glVertex2dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glVertex2dv(const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glVertex2dv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glVertex2dv(const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glVertex2dvEPKd', v[0],
    )

  @overload(float, float)
  def glVertex2d(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glVertex2d(GLdouble x, GLdouble
    y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glVertex2d

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glVertex2d(GLdouble x, GLdouble y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glVertex2dEdd', x, y,
    )

  @overload(object)
  def glTexCoord4sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord4sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord4sv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord4sv(const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glTexCoord4svEPKs', v[0],
    )

  @overload(int, int, int, int)
  def glTexCoord4s(self, s: int, t: int, r: int, q: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord4s(GLshort s, GLshort t,
    GLshort r, GLshort q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord4s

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
    #  void QOpenGLFunctions_1_5::glTexCoord4s(GLshort s, GLshort t, GLshort
    #      r, GLshort q)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glTexCoord4sEssss', s, t, r, q,
    )

  @overload(object)
  def glTexCoord4iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord4iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord4iv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord4iv(const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glTexCoord4ivEPKi', v[0],
    )

  @overload(int, int, int, int)
  def glTexCoord4i(self, s: int, t: int, r: int, q: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord4i(GLint s, GLint t,
    GLint r, GLint q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord4i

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
    #  void QOpenGLFunctions_1_5::glTexCoord4i(GLint s, GLint t, GLint r,
    #      GLint q)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glTexCoord4iEiiii', s, t, r, q,
    )

  @overload(object)
  def glTexCoord4fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord4fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord4fv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord4fv(const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glTexCoord4fvEPKf', v[0],
    )

  @overload(float, float, float, float)
  def glTexCoord4f(self, s: float, t: float, r: float, q: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord4f(GLfloat s, GLfloat t,
    GLfloat r, GLfloat q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord4f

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
    #  void QOpenGLFunctions_1_5::glTexCoord4f(GLfloat s, GLfloat t, GLfloat
    #      r, GLfloat q)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glTexCoord4fEffff', s, t, r, q,
    )

  @overload(object)
  def glTexCoord4dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord4dv(const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord4dv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord4dv(const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glTexCoord4dvEPKd', v[0],
    )

  @overload(float, float, float, float)
  def glTexCoord4d(self, s: float, t: float, r: float, q: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord4d(GLdouble s, GLdouble
    t, GLdouble r, GLdouble q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord4d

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
    #  void QOpenGLFunctions_1_5::glTexCoord4d(GLdouble s, GLdouble t,
    #      GLdouble r, GLdouble q)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glTexCoord4dEdddd', s, t, r, q,
    )

  @overload(object)
  def glTexCoord3sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord3sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord3sv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord3sv(const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glTexCoord3svEPKs', v[0],
    )

  @overload(int, int, int)
  def glTexCoord3s(self, s: int, t: int, r: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord3s(GLshort s, GLshort t,
    GLshort r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord3s

    Parameters
    ----------

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.

    r : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord3s(GLshort s, GLshort t, GLshort
    #      r)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glTexCoord3sEsss', s, t, r,
    )

  @overload(object)
  def glTexCoord3iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord3iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord3iv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord3iv(const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glTexCoord3ivEPKi', v[0],
    )

  @overload(int, int, int)
  def glTexCoord3i(self, s: int, t: int, r: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord3i(GLint s, GLint t,
    GLint r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord3i

    Parameters
    ----------

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.

    r : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord3i(GLint s, GLint t, GLint r)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glTexCoord3iEiii', s, t, r,
    )

  @overload(object)
  def glTexCoord3fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord3fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord3fv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord3fv(const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glTexCoord3fvEPKf', v[0],
    )

  @overload(float, float, float)
  def glTexCoord3f(self, s: float, t: float, r: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord3f(GLfloat s, GLfloat t,
    GLfloat r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord3f

    Parameters
    ----------

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.

    r : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord3f(GLfloat s, GLfloat t, GLfloat
    #      r)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glTexCoord3fEfff', s, t, r,
    )

  @overload(object)
  def glTexCoord3dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord3dv(const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord3dv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord3dv(const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glTexCoord3dvEPKd', v[0],
    )

  @overload(float, float, float)
  def glTexCoord3d(self, s: float, t: float, r: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord3d(GLdouble s, GLdouble
    t, GLdouble r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord3d

    Parameters
    ----------

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.

    r : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord3d(GLdouble s, GLdouble t,
    #      GLdouble r)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glTexCoord3dEddd', s, t, r,
    )

  @overload(object)
  def glTexCoord2sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord2sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord2sv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord2sv(const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glTexCoord2svEPKs', v[0],
    )

  @overload(int, int)
  def glTexCoord2s(self, s: int, t: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord2s(GLshort s, GLshort
    t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord2s

    Parameters
    ----------

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord2s(GLshort s, GLshort t)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glTexCoord2sEss', s, t,
    )

  @overload(object)
  def glTexCoord2iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord2iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord2iv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord2iv(const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glTexCoord2ivEPKi', v[0],
    )

  @overload(int, int)
  def glTexCoord2i(self, s: int, t: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord2i(GLint s, GLint t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord2i

    Parameters
    ----------

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord2i(GLint s, GLint t)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glTexCoord2iEii', s, t,
    )

  @overload(object)
  def glTexCoord2fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord2fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord2fv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord2fv(const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glTexCoord2fvEPKf', v[0],
    )

  @overload(float, float)
  def glTexCoord2f(self, s: float, t: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord2f(GLfloat s, GLfloat
    t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord2f

    Parameters
    ----------

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord2f(GLfloat s, GLfloat t)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glTexCoord2fEff', s, t,
    )

  @overload(object)
  def glTexCoord2dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord2dv(const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord2dv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord2dv(const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glTexCoord2dvEPKd', v[0],
    )

  @overload(float, float)
  def glTexCoord2d(self, s: float, t: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord2d(GLdouble s, GLdouble
    t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord2d

    Parameters
    ----------

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord2d(GLdouble s, GLdouble t)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glTexCoord2dEdd', s, t,
    )

  @overload(object)
  def glTexCoord1sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord1sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord1sv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord1sv(const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glTexCoord1svEPKs', v[0],
    )

  @overload(int)
  def glTexCoord1s(self, s: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord1s(GLshort s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord1s

    Parameters
    ----------

    s : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord1s(GLshort s)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_512glTexCoord1sEs', s)

  @overload(object)
  def glTexCoord1iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord1iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord1iv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord1iv(const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glTexCoord1ivEPKi', v[0],
    )

  @overload(int)
  def glTexCoord1i(self, s: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord1i(GLint s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord1i

    Parameters
    ----------

    s : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord1i(GLint s)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_512glTexCoord1iEi', s)

  @overload(object)
  def glTexCoord1fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord1fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord1fv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord1fv(const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glTexCoord1fvEPKf', v[0],
    )

  @overload(float)
  def glTexCoord1f(self, s: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord1f(GLfloat s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord1f

    Parameters
    ----------

    s : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord1f(GLfloat s)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_512glTexCoord1fEf', s)

  @overload(object)
  def glTexCoord1dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord1dv(const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord1dv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord1dv(const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glTexCoord1dvEPKd', v[0],
    )

  @overload(float)
  def glTexCoord1d(self, s: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoord1d(GLdouble s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoord1d

    Parameters
    ----------

    s : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glTexCoord1d(GLdouble s)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_512glTexCoord1dEd', s)

  @overload(object, object)
  def glRectsv(self, v1: object, v2: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRectsv(const GLshort *v1, const
    GLshort *v2)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRectsv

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
    #  void QOpenGLFunctions_1_5::glRectsv(const GLshort *v1, const GLshort
    #      *v2)
    v1 = self._memoryOf(v1, ctypes.c_short, False)
    v2 = self._memoryOf(v2, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_58glRectsvEPKsS1_', v1[0], v2[0],
    )

  @overload(int, int, int, int)
  def glRects(self, x1: int, y1: int, x2: int, y2: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRects(GLshort x1, GLshort y1,
    GLshort x2, GLshort y2)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRects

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
    #  void QOpenGLFunctions_1_5::glRects(GLshort x1, GLshort y1, GLshort x2,
    #      GLshort y2)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_57glRectsEssss', x1, y1, x2, y2,
    )

  @overload(object, object)
  def glRectiv(self, v1: object, v2: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRectiv(const GLint *v1, const
    GLint *v2)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRectiv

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
    #  void QOpenGLFunctions_1_5::glRectiv(const GLint *v1, const GLint *v2)
    v1 = self._memoryOf(v1, ctypes.c_int, False)
    v2 = self._memoryOf(v2, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_58glRectivEPKiS1_', v1[0], v2[0],
    )

  @overload(int, int, int, int)
  def glRecti(self, x1: int, y1: int, x2: int, y2: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRecti(GLint x1, GLint y1, GLint
    x2, GLint y2)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRecti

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
    #  void QOpenGLFunctions_1_5::glRecti(GLint x1, GLint y1, GLint x2, GLint
    #      y2)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_57glRectiEiiii', x1, y1, x2, y2,
    )

  @overload(object, object)
  def glRectfv(self, v1: object, v2: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRectfv(const GLfloat *v1, const
    GLfloat *v2)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRectfv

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
    #  void QOpenGLFunctions_1_5::glRectfv(const GLfloat *v1, const GLfloat
    #      *v2)
    v1 = self._memoryOf(v1, ctypes.c_float, False)
    v2 = self._memoryOf(v2, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_58glRectfvEPKfS1_', v1[0], v2[0],
    )

  @overload(float, float, float, float)
  def glRectf(self, x1: float, y1: float, x2: float, y2: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRectf(GLfloat x1, GLfloat y1,
    GLfloat x2, GLfloat y2)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRectf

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
    #  void QOpenGLFunctions_1_5::glRectf(GLfloat x1, GLfloat y1, GLfloat x2,
    #      GLfloat y2)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_57glRectfEffff', x1, y1, x2, y2,
    )

  @overload(object, object)
  def glRectdv(self, v1: object, v2: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRectdv(const GLdouble *v1, const
    GLdouble *v2)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRectdv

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
    #  void QOpenGLFunctions_1_5::glRectdv(const GLdouble *v1, const GLdouble
    #      *v2)
    v1 = self._memoryOf(v1, ctypes.c_double, False)
    v2 = self._memoryOf(v2, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_58glRectdvEPKdS1_', v1[0], v2[0],
    )

  @overload(float, float, float, float)
  def glRectd(self, x1: float, y1: float, x2: float, y2: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRectd(GLdouble x1, GLdouble y1,
    GLdouble x2, GLdouble y2)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRectd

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
    #  void QOpenGLFunctions_1_5::glRectd(GLdouble x1, GLdouble y1, GLdouble
    #      x2, GLdouble y2)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_57glRectdEdddd', x1, y1, x2, y2,
    )

  @overload(object)
  def glRasterPos4sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRasterPos4sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRasterPos4sv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glRasterPos4sv(const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glRasterPos4svEPKs', v[0],
    )

  @overload(int, int, int, int)
  def glRasterPos4s(self, x: int, y: int, z: int, w: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRasterPos4s(GLshort x, GLshort
    y, GLshort z, GLshort w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRasterPos4s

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
    #  void QOpenGLFunctions_1_5::glRasterPos4s(GLshort x, GLshort y, GLshort
    #      z, GLshort w)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glRasterPos4sEssss', x, y, z, w,
    )

  @overload(object)
  def glRasterPos4iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRasterPos4iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRasterPos4iv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glRasterPos4iv(const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glRasterPos4ivEPKi', v[0],
    )

  @overload(int, int, int, int)
  def glRasterPos4i(self, x: int, y: int, z: int, w: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRasterPos4i(GLint x, GLint y,
    GLint z, GLint w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRasterPos4i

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
    #  void QOpenGLFunctions_1_5::glRasterPos4i(GLint x, GLint y, GLint z,
    #      GLint w)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glRasterPos4iEiiii', x, y, z, w,
    )

  @overload(object)
  def glRasterPos4fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRasterPos4fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRasterPos4fv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glRasterPos4fv(const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glRasterPos4fvEPKf', v[0],
    )

  @overload(float, float, float, float)
  def glRasterPos4f(self, x: float, y: float, z: float, w: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRasterPos4f(GLfloat x, GLfloat
    y, GLfloat z, GLfloat w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRasterPos4f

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
    #  void QOpenGLFunctions_1_5::glRasterPos4f(GLfloat x, GLfloat y, GLfloat
    #      z, GLfloat w)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glRasterPos4fEffff', x, y, z, w,
    )

  @overload(object)
  def glRasterPos4dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRasterPos4dv(const GLdouble
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRasterPos4dv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glRasterPos4dv(const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glRasterPos4dvEPKd', v[0],
    )

  @overload(float, float, float, float)
  def glRasterPos4d(self, x: float, y: float, z: float, w: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRasterPos4d(GLdouble x, GLdouble
    y, GLdouble z, GLdouble w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRasterPos4d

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
    #  void QOpenGLFunctions_1_5::glRasterPos4d(GLdouble x, GLdouble y,
    #      GLdouble z, GLdouble w)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glRasterPos4dEdddd', x, y, z, w,
    )

  @overload(object)
  def glRasterPos3sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRasterPos3sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRasterPos3sv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glRasterPos3sv(const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glRasterPos3svEPKs', v[0],
    )

  @overload(int, int, int)
  def glRasterPos3s(self, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRasterPos3s(GLshort x, GLshort
    y, GLshort z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRasterPos3s

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glRasterPos3s(GLshort x, GLshort y, GLshort
    #      z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glRasterPos3sEsss', x, y, z,
    )

  @overload(object)
  def glRasterPos3iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRasterPos3iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRasterPos3iv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glRasterPos3iv(const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glRasterPos3ivEPKi', v[0],
    )

  @overload(int, int, int)
  def glRasterPos3i(self, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRasterPos3i(GLint x, GLint y,
    GLint z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRasterPos3i

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glRasterPos3i(GLint x, GLint y, GLint z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glRasterPos3iEiii', x, y, z,
    )

  @overload(object)
  def glRasterPos3fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRasterPos3fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRasterPos3fv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glRasterPos3fv(const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glRasterPos3fvEPKf', v[0],
    )

  @overload(float, float, float)
  def glRasterPos3f(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRasterPos3f(GLfloat x, GLfloat
    y, GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRasterPos3f

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glRasterPos3f(GLfloat x, GLfloat y, GLfloat
    #      z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glRasterPos3fEfff', x, y, z,
    )

  @overload(object)
  def glRasterPos3dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRasterPos3dv(const GLdouble
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRasterPos3dv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glRasterPos3dv(const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glRasterPos3dvEPKd', v[0],
    )

  @overload(float, float, float)
  def glRasterPos3d(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRasterPos3d(GLdouble x, GLdouble
    y, GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRasterPos3d

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glRasterPos3d(GLdouble x, GLdouble y,
    #      GLdouble z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glRasterPos3dEddd', x, y, z,
    )

  @overload(object)
  def glRasterPos2sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRasterPos2sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRasterPos2sv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glRasterPos2sv(const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glRasterPos2svEPKs', v[0],
    )

  @overload(int, int)
  def glRasterPos2s(self, x: int, y: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRasterPos2s(GLshort x, GLshort
    y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRasterPos2s

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glRasterPos2s(GLshort x, GLshort y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glRasterPos2sEss', x, y,
    )

  @overload(object)
  def glRasterPos2iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRasterPos2iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRasterPos2iv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glRasterPos2iv(const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glRasterPos2ivEPKi', v[0],
    )

  @overload(int, int)
  def glRasterPos2i(self, x: int, y: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRasterPos2i(GLint x, GLint y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRasterPos2i

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glRasterPos2i(GLint x, GLint y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glRasterPos2iEii', x, y,
    )

  @overload(object)
  def glRasterPos2fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRasterPos2fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRasterPos2fv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glRasterPos2fv(const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glRasterPos2fvEPKf', v[0],
    )

  @overload(float, float)
  def glRasterPos2f(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRasterPos2f(GLfloat x, GLfloat
    y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRasterPos2f

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glRasterPos2f(GLfloat x, GLfloat y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glRasterPos2fEff', x, y,
    )

  @overload(object)
  def glRasterPos2dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRasterPos2dv(const GLdouble
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRasterPos2dv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glRasterPos2dv(const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glRasterPos2dvEPKd', v[0],
    )

  @overload(float, float)
  def glRasterPos2d(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glRasterPos2d(GLdouble x, GLdouble
    y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glRasterPos2d

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glRasterPos2d(GLdouble x, GLdouble y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glRasterPos2dEdd', x, y,
    )

  @overload(object)
  def glNormal3sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glNormal3sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glNormal3sv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glNormal3sv(const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glNormal3svEPKs', v[0],
    )

  @overload(int, int, int)
  def glNormal3s(self, nx: int, ny: int, nz: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glNormal3s(GLshort nx, GLshort ny,
    GLshort nz)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glNormal3s

    Parameters
    ----------

    nx : int
      Passed on as it is.

    ny : int
      Passed on as it is.

    nz : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glNormal3s(GLshort nx, GLshort ny, GLshort
    #      nz)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glNormal3sEsss', nx, ny, nz,
    )

  @overload(object)
  def glNormal3iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glNormal3iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glNormal3iv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glNormal3iv(const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glNormal3ivEPKi', v[0],
    )

  @overload(int, int, int)
  def glNormal3i(self, nx: int, ny: int, nz: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glNormal3i(GLint nx, GLint ny,
    GLint nz)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glNormal3i

    Parameters
    ----------

    nx : int
      Passed on as it is.

    ny : int
      Passed on as it is.

    nz : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glNormal3i(GLint nx, GLint ny, GLint nz)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glNormal3iEiii', nx, ny, nz,
    )

  @overload(object)
  def glNormal3fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glNormal3fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glNormal3fv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glNormal3fv(const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glNormal3fvEPKf', v[0],
    )

  @overload(float, float, float)
  def glNormal3f(self, nx: float, ny: float, nz: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glNormal3f(GLfloat nx, GLfloat ny,
    GLfloat nz)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glNormal3f

    Parameters
    ----------

    nx : float
      Passed on as it is.

    ny : float
      Passed on as it is.

    nz : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glNormal3f(GLfloat nx, GLfloat ny, GLfloat
    #      nz)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glNormal3fEfff', nx, ny, nz,
    )

  @overload(object)
  def glNormal3dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glNormal3dv(const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glNormal3dv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glNormal3dv(const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glNormal3dvEPKd', v[0],
    )

  @overload(float, float, float)
  def glNormal3d(self, nx: float, ny: float, nz: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glNormal3d(GLdouble nx, GLdouble
    ny, GLdouble nz)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glNormal3d

    Parameters
    ----------

    nx : float
      Passed on as it is.

    ny : float
      Passed on as it is.

    nz : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glNormal3d(GLdouble nx, GLdouble ny,
    #      GLdouble nz)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glNormal3dEddd', nx, ny, nz,
    )

  @overload(object)
  def glNormal3bv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glNormal3bv(const GLbyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glNormal3bv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glNormal3bv(const GLbyte *v)
    v = self._memoryOf(v, ctypes.c_byte, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glNormal3bvEPKa', v[0],
    )

  @overload(int, int, int)
  def glNormal3b(self, nx: int, ny: int, nz: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glNormal3b(GLbyte nx, GLbyte ny,
    GLbyte nz)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glNormal3b

    Parameters
    ----------

    nx : int
      Passed on as it is.

    ny : int
      Passed on as it is.

    nz : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glNormal3b(GLbyte nx, GLbyte ny, GLbyte nz)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glNormal3bEaaa', nx, ny, nz,
    )

  @overload(object)
  def glIndexsv(self, c: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glIndexsv(const GLshort *c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glIndexsv

    Parameters
    ----------

    c : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glIndexsv(const GLshort *c)
    c = self._memoryOf(c, ctypes.c_short, False)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_59glIndexsvEPKs', c[0])

  @overload(int)
  def glIndexs(self, c: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glIndexs(GLshort c)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glIndexs

    Parameters
    ----------

    c : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glIndexs(GLshort c)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_58glIndexsEs', c)

  @overload(object)
  def glIndexiv(self, c: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glIndexiv(const GLint *c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glIndexiv

    Parameters
    ----------

    c : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glIndexiv(const GLint *c)
    c = self._memoryOf(c, ctypes.c_int, False)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_59glIndexivEPKi', c[0])

  @overload(int)
  def glIndexi(self, c: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glIndexi(GLint c)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glIndexi

    Parameters
    ----------

    c : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glIndexi(GLint c)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_58glIndexiEi', c)

  @overload(object)
  def glIndexfv(self, c: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glIndexfv(const GLfloat *c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glIndexfv

    Parameters
    ----------

    c : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glIndexfv(const GLfloat *c)
    c = self._memoryOf(c, ctypes.c_float, False)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_59glIndexfvEPKf', c[0])

  @overload(float)
  def glIndexf(self, c: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glIndexf(GLfloat c)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glIndexf

    Parameters
    ----------

    c : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glIndexf(GLfloat c)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_58glIndexfEf', c)

  @overload(object)
  def glIndexdv(self, c: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glIndexdv(const GLdouble *c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glIndexdv

    Parameters
    ----------

    c : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glIndexdv(const GLdouble *c)
    c = self._memoryOf(c, ctypes.c_double, False)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_59glIndexdvEPKd', c[0])

  @overload(float)
  def glIndexd(self, c: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glIndexd(GLdouble c)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glIndexd

    Parameters
    ----------

    c : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glIndexd(GLdouble c)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_58glIndexdEd', c)

  def glEnd(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glEnd()'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glEnd
    """
    #  void QOpenGLFunctions_1_5::glEnd()
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_55glEndEv')

  @overload(object)
  def glEdgeFlagv(self, flag: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glEdgeFlagv(const GLboolean
    *flag)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glEdgeFlagv

    Parameters
    ----------

    flag : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glEdgeFlagv(const GLboolean *flag)
    flag = self._memoryOf(flag, ctypes.c_ubyte, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glEdgeFlagvEPKh', flag[0],
    )

  @overload(int)
  def glEdgeFlag(self, flag: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glEdgeFlag(GLboolean flag)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glEdgeFlag

    Parameters
    ----------

    flag : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glEdgeFlag(GLboolean flag)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_510glEdgeFlagEh', flag)

  @overload(object)
  def glColor4usv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor4usv(const GLushort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor4usv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glColor4usv(const GLushort *v)
    v = self._memoryOf(v, ctypes.c_ushort, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glColor4usvEPKt', v[0],
    )

  @overload(int, int, int, int)
  def glColor4us(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor4us(GLushort red, GLushort
    green, GLushort blue, GLushort alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor4us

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
    #  void QOpenGLFunctions_1_5::glColor4us(GLushort red, GLushort green,
    #      GLushort blue, GLushort alpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glColor4usEtttt',
        red, green, blue, alpha,
    )

  @overload(object)
  def glColor4uiv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor4uiv(const GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor4uiv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glColor4uiv(const GLuint *v)
    v = self._memoryOf(v, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glColor4uivEPKj', v[0],
    )

  @overload(int, int, int, int)
  def glColor4ui(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor4ui(GLuint red, GLuint
    green, GLuint blue, GLuint alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor4ui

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
    #  void QOpenGLFunctions_1_5::glColor4ui(GLuint red, GLuint green, GLuint
    #      blue, GLuint alpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glColor4uiEjjjj',
        red, green, blue, alpha,
    )

  @overload(object)
  def glColor4ubv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor4ubv(const GLubyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor4ubv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glColor4ubv(const GLubyte *v)
    v = self._memoryOf(v, ctypes.c_ubyte, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glColor4ubvEPKh', v[0],
    )

  @overload(int, int, int, int)
  def glColor4ub(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor4ub(GLubyte red, GLubyte
    green, GLubyte blue, GLubyte alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor4ub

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
    #  void QOpenGLFunctions_1_5::glColor4ub(GLubyte red, GLubyte green,
    #      GLubyte blue, GLubyte alpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glColor4ubEhhhh',
        red, green, blue, alpha,
    )

  @overload(object)
  def glColor4sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor4sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor4sv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glColor4sv(const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glColor4svEPKs', v[0],
    )

  @overload(int, int, int, int)
  def glColor4s(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor4s(GLshort red, GLshort
    green, GLshort blue, GLshort alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor4s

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
    #  void QOpenGLFunctions_1_5::glColor4s(GLshort red, GLshort green,
    #      GLshort blue, GLshort alpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_59glColor4sEssss',
        red, green, blue, alpha,
    )

  @overload(object)
  def glColor4iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor4iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor4iv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glColor4iv(const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glColor4ivEPKi', v[0],
    )

  @overload(int, int, int, int)
  def glColor4i(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor4i(GLint red, GLint green,
    GLint blue, GLint alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor4i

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
    #  void QOpenGLFunctions_1_5::glColor4i(GLint red, GLint green, GLint
    #      blue, GLint alpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_59glColor4iEiiii',
        red, green, blue, alpha,
    )

  @overload(object)
  def glColor4fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor4fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor4fv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glColor4fv(const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glColor4fvEPKf', v[0],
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor4f(GLfloat red, GLfloat
    green, GLfloat blue, GLfloat alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor4f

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
    #  void QOpenGLFunctions_1_5::glColor4f(GLfloat red, GLfloat green,
    #      GLfloat blue, GLfloat alpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_59glColor4fEffff',
        red, green, blue, alpha,
    )

  @overload(object)
  def glColor4dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor4dv(const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor4dv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glColor4dv(const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glColor4dvEPKd', v[0],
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor4d(GLdouble red, GLdouble
    green, GLdouble blue, GLdouble alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor4d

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
    #  void QOpenGLFunctions_1_5::glColor4d(GLdouble red, GLdouble green,
    #      GLdouble blue, GLdouble alpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_59glColor4dEdddd',
        red, green, blue, alpha,
    )

  @overload(object)
  def glColor4bv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor4bv(const GLbyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor4bv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glColor4bv(const GLbyte *v)
    v = self._memoryOf(v, ctypes.c_byte, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glColor4bvEPKa', v[0],
    )

  @overload(int, int, int, int)
  def glColor4b(self, red: int, green: int, blue: int, alpha: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor4b(GLbyte red, GLbyte
    green, GLbyte blue, GLbyte alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor4b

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
    #  void QOpenGLFunctions_1_5::glColor4b(GLbyte red, GLbyte green, GLbyte
    #      blue, GLbyte alpha)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_59glColor4bEaaaa',
        red, green, blue, alpha,
    )

  @overload(object)
  def glColor3usv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor3usv(const GLushort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor3usv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glColor3usv(const GLushort *v)
    v = self._memoryOf(v, ctypes.c_ushort, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glColor3usvEPKt', v[0],
    )

  @overload(int, int, int)
  def glColor3us(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor3us(GLushort red, GLushort
    green, GLushort blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor3us

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glColor3us(GLushort red, GLushort green,
    #      GLushort blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glColor3usEttt', red, green, blue,
    )

  @overload(object)
  def glColor3uiv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor3uiv(const GLuint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor3uiv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glColor3uiv(const GLuint *v)
    v = self._memoryOf(v, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glColor3uivEPKj', v[0],
    )

  @overload(int, int, int)
  def glColor3ui(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor3ui(GLuint red, GLuint
    green, GLuint blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor3ui

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glColor3ui(GLuint red, GLuint green, GLuint
    #      blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glColor3uiEjjj', red, green, blue,
    )

  @overload(object)
  def glColor3ubv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor3ubv(const GLubyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor3ubv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glColor3ubv(const GLubyte *v)
    v = self._memoryOf(v, ctypes.c_ubyte, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glColor3ubvEPKh', v[0],
    )

  @overload(int, int, int)
  def glColor3ub(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor3ub(GLubyte red, GLubyte
    green, GLubyte blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor3ub

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glColor3ub(GLubyte red, GLubyte green,
    #      GLubyte blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glColor3ubEhhh', red, green, blue,
    )

  @overload(object)
  def glColor3sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor3sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor3sv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glColor3sv(const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glColor3svEPKs', v[0],
    )

  @overload(int, int, int)
  def glColor3s(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor3s(GLshort red, GLshort
    green, GLshort blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor3s

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glColor3s(GLshort red, GLshort green,
    #      GLshort blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_59glColor3sEsss', red, green, blue,
    )

  @overload(object)
  def glColor3iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor3iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor3iv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glColor3iv(const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glColor3ivEPKi', v[0],
    )

  @overload(int, int, int)
  def glColor3i(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor3i(GLint red, GLint green,
    GLint blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor3i

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glColor3i(GLint red, GLint green, GLint
    #      blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_59glColor3iEiii', red, green, blue,
    )

  @overload(object)
  def glColor3fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor3fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor3fv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glColor3fv(const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glColor3fvEPKf', v[0],
    )

  @overload(float, float, float)
  def glColor3f(self, red: float, green: float, blue: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor3f(GLfloat red, GLfloat
    green, GLfloat blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor3f

    Parameters
    ----------

    red : float
      Passed on as it is.

    green : float
      Passed on as it is.

    blue : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glColor3f(GLfloat red, GLfloat green,
    #      GLfloat blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_59glColor3fEfff', red, green, blue,
    )

  @overload(object)
  def glColor3dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor3dv(const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor3dv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glColor3dv(const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glColor3dvEPKd', v[0],
    )

  @overload(float, float, float)
  def glColor3d(self, red: float, green: float, blue: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor3d(GLdouble red, GLdouble
    green, GLdouble blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor3d

    Parameters
    ----------

    red : float
      Passed on as it is.

    green : float
      Passed on as it is.

    blue : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glColor3d(GLdouble red, GLdouble green,
    #      GLdouble blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_59glColor3dEddd', red, green, blue,
    )

  @overload(object)
  def glColor3bv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor3bv(const GLbyte *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor3bv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glColor3bv(const GLbyte *v)
    v = self._memoryOf(v, ctypes.c_byte, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glColor3bvEPKa', v[0],
    )

  @overload(int, int, int)
  def glColor3b(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColor3b(GLbyte red, GLbyte
    green, GLbyte blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColor3b

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glColor3b(GLbyte red, GLbyte green, GLbyte
    #      blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_59glColor3bEaaa', red, green, blue,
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glBitmap(GLsizei width, GLsizei
    height, GLfloat xorig, GLfloat yorig, GLfloat xmove, GLfloat ymove, const
    GLubyte *bitmap)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glBitmap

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
    #  void QOpenGLFunctions_1_5::glBitmap(GLsizei width, GLsizei height,
    #      GLfloat xorig, GLfloat yorig, GLfloat xmove, GLfloat ymove, const
    #      GLubyte *bitmap)
    bitmap = self._memoryOf(bitmap, ctypes.c_ubyte, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_58glBitmapEiiffffPKh',
        width, height, xorig, yorig, xmove, ymove, bitmap[0],
    )

  @overload(int)
  def glBegin(self, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glBegin(GLenum mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glBegin

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glBegin(GLenum mode)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_57glBeginEj', mode)

  @overload(int)
  def glListBase(self, base: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glListBase(GLuint base)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glListBase

    Parameters
    ----------

    base : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glListBase(GLuint base)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_510glListBaseEj', base)

  @overload(int)
  def glGenLists(self, range: int) -> int:
    """
    Calls Qt's 'GLuint QOpenGLFunctions_1_5::glGenLists(GLsizei range)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGenLists

    Parameters
    ----------

    range : int
      Passed on as it is.
    """
    #  GLuint QOpenGLFunctions_1_5::glGenLists(GLsizei range)
    return self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_510glGenListsEi', range,
    )

  @overload(int, int)
  def glDeleteLists(self, list: int, range: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glDeleteLists(GLuint list, GLsizei
    range)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glDeleteLists

    Parameters
    ----------

    list : int
      Passed on as it is.

    range : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glDeleteLists(GLuint list, GLsizei range)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glDeleteListsEji', list, range,
    )

  @overload(int, int, int)
  @overload(int, int, NoneType)
  def glCallLists(self, n: int, type: int, lists: Optional[int]) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glCallLists(GLsizei n, GLenum
    type, const GLvoid *lists)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glCallLists

    Parameters
    ----------

    n : int
      Passed on as it is.

    type : int
      Passed on as it is.

    lists : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glCallLists(GLsizei n, GLenum type, const
    #      GLvoid *lists)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glCallListsEijPKv', n, type, lists,
    )

  @overload(int)
  def glCallList(self, list: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glCallList(GLuint list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glCallList

    Parameters
    ----------

    list : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glCallList(GLuint list)
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_510glCallListEj', list)

  def glEndList(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glEndList()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glEndList
    """
    #  void QOpenGLFunctions_1_5::glEndList()
    self.uglySide.call('ritual_ZN20QOpenGLFunctions_1_59glEndListEv')

  @overload(int, int)
  def glNewList(self, list: int, mode: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glNewList(GLuint list, GLenum
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glNewList

    Parameters
    ----------

    list : int
      Passed on as it is.

    mode : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glNewList(GLuint list, GLenum mode)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_59glNewListEjj', list, mode,
    )

  @overload(int)
  def glPushClientAttrib(self, mask: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glPushClientAttrib(GLbitfield
    mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glPushClientAttrib

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glPushClientAttrib(GLbitfield mask)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_518glPushClientAttribEj', mask,
    )

  def glPopClientAttrib(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glPopClientAttrib()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glPopClientAttrib
    """
    #  void QOpenGLFunctions_1_5::glPopClientAttrib()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_517glPopClientAttribEv',
    )

  @overload(int, object, object)
  def glPrioritizeTextures(
      self,
      n: int,
      textures: object,
      priorities: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glPrioritizeTextures(GLsizei n,
    const GLuint *textures, const GLfloat *priorities)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glPrioritizeTextures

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
    #  void QOpenGLFunctions_1_5::glPrioritizeTextures(GLsizei n, const
    #      GLuint *textures, const GLfloat *priorities)
    textures = self._memoryOf(textures, ctypes.c_uint, False)
    priorities = self._memoryOf(priorities, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_520glPrioritizeTexturesEiPKjPKf',
        n, textures[0], priorities[0],
    )

  @overload(int, object)
  def glAreTexturesResident(
      self,
      n: int,
      textures: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'GLboolean QOpenGLFunctions_1_5::glAreTexturesResident(GLsizei
    n, const GLuint *textures, GLboolean *residences)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glAreTexturesResident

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
    #  GLboolean QOpenGLFunctions_1_5::glAreTexturesResident(GLsizei n, const
    #      GLuint *textures, GLboolean *residences)
    textures = self._memoryOf(textures, ctypes.c_uint, False)
    residences = ctypes.c_ubyte()
    given = self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_521glAreTexturesResidentEiPKjPh',
        n, textures[0], ctypes.addressof(residences),
    )
    return given, residences.value

  @overload(int, int, int, int)
  @overload(int, int, int, NoneType)
  def glVertexPointer(
      self,
      size: int,
      type: int,
      stride: int,
      pointer: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glVertexPointer(GLint size, GLenum
    type, GLsizei stride, const GLvoid *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glVertexPointer

    Parameters
    ----------

    size : int
      Passed on as it is.

    type : int
      Passed on as it is.

    stride : int
      Passed on as it is.

    pointer : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glVertexPointer(GLint size, GLenum type,
    #      GLsizei stride, const GLvoid *pointer)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_515glVertexPointerEijiPKv',
        size, type, stride, pointer,
    )

  @overload(int, int, int, int)
  @overload(int, int, int, NoneType)
  def glTexCoordPointer(
      self,
      size: int,
      type: int,
      stride: int,
      pointer: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glTexCoordPointer(GLint size,
    GLenum type, GLsizei stride, const GLvoid *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glTexCoordPointer

    Parameters
    ----------

    size : int
      Passed on as it is.

    type : int
      Passed on as it is.

    stride : int
      Passed on as it is.

    pointer : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glTexCoordPointer(GLint size, GLenum type,
    #      GLsizei stride, const GLvoid *pointer)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_517glTexCoordPointerEijiPKv',
        size, type, stride, pointer,
    )

  @overload(int, int, int)
  @overload(int, int, NoneType)
  def glNormalPointer(
      self,
      type: int,
      stride: int,
      pointer: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glNormalPointer(GLenum type,
    GLsizei stride, const GLvoid *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glNormalPointer

    Parameters
    ----------

    type : int
      Passed on as it is.

    stride : int
      Passed on as it is.

    pointer : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glNormalPointer(GLenum type, GLsizei
    #      stride, const GLvoid *pointer)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_515glNormalPointerEjiPKv',
        type, stride, pointer,
    )

  @overload(int, int, int)
  @overload(int, int, NoneType)
  def glInterleavedArrays(
      self,
      format: int,
      stride: int,
      pointer: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glInterleavedArrays(GLenum format,
    GLsizei stride, const GLvoid *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glInterleavedArrays

    Parameters
    ----------

    format : int
      Passed on as it is.

    stride : int
      Passed on as it is.

    pointer : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glInterleavedArrays(GLenum format, GLsizei
    #      stride, const GLvoid *pointer)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_519glInterleavedArraysEjiPKv',
        format, stride, pointer,
    )

  @overload(int, int, int)
  @overload(int, int, NoneType)
  def glIndexPointer(
      self,
      type: int,
      stride: int,
      pointer: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glIndexPointer(GLenum type,
    GLsizei stride, const GLvoid *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glIndexPointer

    Parameters
    ----------

    type : int
      Passed on as it is.

    stride : int
      Passed on as it is.

    pointer : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glIndexPointer(GLenum type, GLsizei stride,
    #      const GLvoid *pointer)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glIndexPointerEjiPKv',
        type, stride, pointer,
    )

  @overload(int)
  def glEnableClientState(self, array: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glEnableClientState(GLenum
    array)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glEnableClientState

    Parameters
    ----------

    array : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glEnableClientState(GLenum array)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_519glEnableClientStateEj', array,
    )

  @overload(int, int)
  @overload(int, NoneType)
  def glEdgeFlagPointer(self, stride: int, pointer: Optional[int]) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glEdgeFlagPointer(GLsizei stride,
    const GLvoid *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glEdgeFlagPointer

    Parameters
    ----------

    stride : int
      Passed on as it is.

    pointer : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glEdgeFlagPointer(GLsizei stride, const
    #      GLvoid *pointer)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_517glEdgeFlagPointerEiPKv',
        stride, pointer,
    )

  @overload(int)
  def glDisableClientState(self, array: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glDisableClientState(GLenum
    array)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glDisableClientState

    Parameters
    ----------

    array : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glDisableClientState(GLenum array)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_520glDisableClientStateEj', array,
    )

  @overload(int, int, int, int)
  @overload(int, int, int, NoneType)
  def glColorPointer(
      self,
      size: int,
      type: int,
      stride: int,
      pointer: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColorPointer(GLint size, GLenum
    type, GLsizei stride, const GLvoid *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColorPointer

    Parameters
    ----------

    size : int
      Passed on as it is.

    type : int
      Passed on as it is.

    stride : int
      Passed on as it is.

    pointer : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glColorPointer(GLint size, GLenum type,
    #      GLsizei stride, const GLvoid *pointer)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glColorPointerEijiPKv',
        size, type, stride, pointer,
    )

  @overload(int)
  def glArrayElement(self, i: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glArrayElement(GLint i)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glArrayElement

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glArrayElement(GLint i)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glArrayElementEi', i,
    )

  @overload(int)
  def glResetMinmax(self, target: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glResetMinmax(GLenum target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glResetMinmax

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glResetMinmax(GLenum target)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glResetMinmaxEj', target,
    )

  @overload(int)
  def glResetHistogram(self, target: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glResetHistogram(GLenum target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glResetHistogram

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glResetHistogram(GLenum target)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_516glResetHistogramEj', target,
    )

  @overload(int, int, int)
  def glMinmax(self, target: int, internalformat: int, sink: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMinmax(GLenum target, GLenum
    internalformat, GLboolean sink)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMinmax

    Parameters
    ----------

    target : int
      Passed on as it is.

    internalformat : int
      Passed on as it is.

    sink : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glMinmax(GLenum target, GLenum
    #      internalformat, GLboolean sink)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_58glMinmaxEjjh',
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glHistogram(GLenum target, GLsizei
    width, GLenum internalformat, GLboolean sink)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glHistogram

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
    #  void QOpenGLFunctions_1_5::glHistogram(GLenum target, GLsizei width,
    #      GLenum internalformat, GLboolean sink)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glHistogramEjijh',
        target, width, internalformat, sink,
    )

  @overload(int, int)
  def glGetMinmaxParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetMinmaxParameteriv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetMinmaxParameteriv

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
    #  void QOpenGLFunctions_1_5::glGetMinmaxParameteriv(GLenum target,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_522glGetMinmaxParameterivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetMinmaxParameterfv(self, target: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetMinmaxParameterfv(GLenum
    target, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetMinmaxParameterfv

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
    #  void QOpenGLFunctions_1_5::glGetMinmaxParameterfv(GLenum target,
    #      GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_522glGetMinmaxParameterfvEjjPf',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int, int, int)
  @overload(int, int, int, int, NoneType)
  def glGetMinmax(
      self,
      target: int,
      reset: int,
      format: int,
      type: int,
      values: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetMinmax(GLenum target,
    GLboolean reset, GLenum format, GLenum type, GLvoid *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetMinmax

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

    values : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glGetMinmax(GLenum target, GLboolean reset,
    #      GLenum format, GLenum type, GLvoid *values)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glGetMinmaxEjhjjPv',
        target, reset, format, type, values,
    )

  @overload(int, int)
  def glGetHistogramParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetHistogramParameteriv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html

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
    #  void QOpenGLFunctions_1_5::glGetHistogramParameteriv(GLenum target,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_525glGetHistogramParameterivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetHistogramParameterfv(self, target: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetHistogramParameterfv(GLenum
    target, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html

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
    #  void QOpenGLFunctions_1_5::glGetHistogramParameterfv(GLenum target,
    #      GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_525glGetHistogramParameterfvEjjPf',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int, int, int)
  @overload(int, int, int, int, NoneType)
  def glGetHistogram(
      self,
      target: int,
      reset: int,
      format: int,
      type: int,
      values: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetHistogram(GLenum target,
    GLboolean reset, GLenum format, GLenum type, GLvoid *values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetHistogram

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

    values : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glGetHistogram(GLenum target, GLboolean
    #      reset, GLenum format, GLenum type, GLvoid *values)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glGetHistogramEjhjjPv',
        target, reset, format, type, values,
    )

  @overload(int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, NoneType)
  @overload(int, int, int, int, int, int, NoneType, int)
  @overload(int, int, int, int, int, int, NoneType, NoneType)
  def glSeparableFilter2D(
      self,
      target: int,
      internalformat: int,
      width: int,
      height: int,
      format: int,
      type: int,
      row: Optional[int],
      column: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glSeparableFilter2D(GLenum target,
    GLenum internalformat, GLsizei width, GLsizei height, GLenum format,
    GLenum type, const GLvoid *row, const GLvoid *column)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glSeparableFilter2D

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

    row : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.

    column : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glSeparableFilter2D(GLenum target, GLenum
    #      internalformat, GLsizei width, GLsizei height, GLenum format,
    #      GLenum type, const GLvoid *row, const GLvoid *column)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_519glSeparableFilter2DEjjiijjPKvS1_',
        target, internalformat, width, height, format, type, row, column,
    )

  @overload(int, int, int, int, int, int)
  @overload(int, int, int, int, int, NoneType)
  @overload(int, int, int, int, NoneType, int)
  @overload(int, int, int, int, NoneType, NoneType)
  @overload(int, int, int, NoneType, int, int)
  @overload(int, int, int, NoneType, int, NoneType)
  @overload(int, int, int, NoneType, NoneType, int)
  @overload(int, int, int, NoneType, NoneType, NoneType)
  def glGetSeparableFilter(
      self,
      target: int,
      format: int,
      type: int,
      row: Optional[int],
      column: Optional[int],
      span: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetSeparableFilter(GLenum
    target, GLenum format, GLenum type, GLvoid *row, GLvoid *column, GLvoid
    *span)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetSeparableFilter

    Parameters
    ----------

    target : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    row : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.

    column : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.

    span : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glGetSeparableFilter(GLenum target, GLenum
    #      format, GLenum type, GLvoid *row, GLvoid *column, GLvoid *span)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_520glGetSeparableFilterEjjjPvS0_S0_',
        target, format, type, row, column, span,
    )

  @overload(int, int)
  def glGetConvolutionParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetConvolutionParameteriv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html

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
    #  void QOpenGLFunctions_1_5::glGetConvolutionParameteriv(GLenum target,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_527glGetConvolutionParameterivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetConvolutionParameterfv(self, target: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetConvolutionParameterfv(GLenum
    target, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html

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
    #  void QOpenGLFunctions_1_5::glGetConvolutionParameterfv(GLenum target,
    #      GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_527glGetConvolutionParameterfvEjjPf',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int, int)
  @overload(int, int, int, NoneType)
  def glGetConvolutionFilter(
      self,
      target: int,
      format: int,
      type: int,
      image: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetConvolutionFilter(GLenum
    target, GLenum format, GLenum type, GLvoid *image)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetConvolutionFilter

    Parameters
    ----------

    target : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    image : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glGetConvolutionFilter(GLenum target,
    #      GLenum format, GLenum type, GLvoid *image)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_522glGetConvolutionFilterEjjjPv',
        target, format, type, image,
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glCopyConvolutionFilter2D(GLenum
    target, GLenum internalformat, GLint x, GLint y, GLsizei width, GLsizei
    height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html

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
    #  void QOpenGLFunctions_1_5::glCopyConvolutionFilter2D(GLenum target,
    #      GLenum internalformat, GLint x, GLint y, GLsizei width, GLsizei
    #      height)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_525glCopyConvolutionFilter2DEjjiiii',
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glCopyConvolutionFilter1D(GLenum
    target, GLenum internalformat, GLint x, GLint y, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html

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
    #  void QOpenGLFunctions_1_5::glCopyConvolutionFilter1D(GLenum target,
    #      GLenum internalformat, GLint x, GLint y, GLsizei width)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_525glCopyConvolutionFilter1DEjjiii',
        target, internalformat, x, y, width,
    )

  @overload(int, int, object)
  def glConvolutionParameteriv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glConvolutionParameteriv(GLenum
    target, GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glConvolutionParameteriv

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
    #  void QOpenGLFunctions_1_5::glConvolutionParameteriv(GLenum target,
    #      GLenum pname, const GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_524glConvolutionParameterivEjjPKi',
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glConvolutionParameteri(GLenum
    target, GLenum pname, GLint params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glConvolutionParameteri

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glConvolutionParameteri(GLenum target,
    #      GLenum pname, GLint params)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_523glConvolutionParameteriEjji',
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glConvolutionParameterfv(GLenum
    target, GLenum pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glConvolutionParameterfv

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
    #  void QOpenGLFunctions_1_5::glConvolutionParameterfv(GLenum target,
    #      GLenum pname, const GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_524glConvolutionParameterfvEjjPKf',
        target, pname, params[0],
    )

  @overload(int, int, float)
  def glConvolutionParameterf(
      self,
      target: int,
      pname: int,
      params: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glConvolutionParameterf(GLenum
    target, GLenum pname, GLfloat params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glConvolutionParameterf

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glConvolutionParameterf(GLenum target,
    #      GLenum pname, GLfloat params)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_523glConvolutionParameterfEjjf',
        target, pname, params,
    )

  @overload(int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, NoneType)
  def glConvolutionFilter2D(
      self,
      target: int,
      internalformat: int,
      width: int,
      height: int,
      format: int,
      type: int,
      image: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glConvolutionFilter2D(GLenum
    target, GLenum internalformat, GLsizei width, GLsizei height, GLenum
    format, GLenum type, const GLvoid *image)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glConvolutionFilter2D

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

    image : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glConvolutionFilter2D(GLenum target, GLenum
    #      internalformat, GLsizei width, GLsizei height, GLenum format,
    #      GLenum type, const GLvoid *image)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_521glConvolutionFilter2DEjjiijjPKv',
        target, internalformat, width, height, format, type, image,
    )

  @overload(int, int, int, int, int, int)
  @overload(int, int, int, int, int, NoneType)
  def glConvolutionFilter1D(
      self,
      target: int,
      internalformat: int,
      width: int,
      format: int,
      type: int,
      image: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glConvolutionFilter1D(GLenum
    target, GLenum internalformat, GLsizei width, GLenum format, GLenum type,
    const GLvoid *image)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glConvolutionFilter1D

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

    image : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glConvolutionFilter1D(GLenum target, GLenum
    #      internalformat, GLsizei width, GLenum format, GLenum type, const
    #      GLvoid *image)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_521glConvolutionFilter1DEjjijjPKv',
        target, internalformat, width, format, type, image,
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glCopyColorSubTable(GLenum target,
    GLsizei start, GLint x, GLint y, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glCopyColorSubTable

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
    #  void QOpenGLFunctions_1_5::glCopyColorSubTable(GLenum target, GLsizei
    #      start, GLint x, GLint y, GLsizei width)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_519glCopyColorSubTableEjiiii',
        target, start, x, y, width,
    )

  @overload(int, int, int, int, int, int)
  @overload(int, int, int, int, int, NoneType)
  def glColorSubTable(
      self,
      target: int,
      start: int,
      count: int,
      format: int,
      type: int,
      data: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColorSubTable(GLenum target,
    GLsizei start, GLsizei count, GLenum format, GLenum type, const GLvoid
    *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColorSubTable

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

    data : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glColorSubTable(GLenum target, GLsizei
    #      start, GLsizei count, GLenum format, GLenum type, const GLvoid
    #      *data)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_515glColorSubTableEjiijjPKv',
        target, start, count, format, type, data,
    )

  @overload(int, int)
  def glGetColorTableParameteriv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetColorTableParameteriv(GLenum
    target, GLenum pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html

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
    #  void QOpenGLFunctions_1_5::glGetColorTableParameteriv(GLenum target,
    #      GLenum pname, GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_526glGetColorTableParameterivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetColorTableParameterfv(self, target: int, pname: int) -> float:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetColorTableParameterfv(GLenum
    target, GLenum pname, GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html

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
    #  void QOpenGLFunctions_1_5::glGetColorTableParameterfv(GLenum target,
    #      GLenum pname, GLfloat *params)
    params = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_526glGetColorTableParameterfvEjjPf',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int, int, int)
  @overload(int, int, int, NoneType)
  def glGetColorTable(
      self,
      target: int,
      format: int,
      type: int,
      table: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glGetColorTable(GLenum target,
    GLenum format, GLenum type, GLvoid *table)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glGetColorTable

    Parameters
    ----------

    target : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    table : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glGetColorTable(GLenum target, GLenum
    #      format, GLenum type, GLvoid *table)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_515glGetColorTableEjjjPv',
        target, format, type, table,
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glCopyColorTable(GLenum target,
    GLenum internalformat, GLint x, GLint y, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glCopyColorTable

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
    #  void QOpenGLFunctions_1_5::glCopyColorTable(GLenum target, GLenum
    #      internalformat, GLint x, GLint y, GLsizei width)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_516glCopyColorTableEjjiii',
        target, internalformat, x, y, width,
    )

  @overload(int, int, object)
  def glColorTableParameteriv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColorTableParameteriv(GLenum
    target, GLenum pname, const GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColorTableParameteriv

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
    #  void QOpenGLFunctions_1_5::glColorTableParameteriv(GLenum target,
    #      GLenum pname, const GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_523glColorTableParameterivEjjPKi',
        target, pname, params[0],
    )

  @overload(int, int, object)
  def glColorTableParameterfv(
      self,
      target: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColorTableParameterfv(GLenum
    target, GLenum pname, const GLfloat *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColorTableParameterfv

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
    #  void QOpenGLFunctions_1_5::glColorTableParameterfv(GLenum target,
    #      GLenum pname, const GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_523glColorTableParameterfvEjjPKf',
        target, pname, params[0],
    )

  @overload(int, int, int, int, int, int)
  @overload(int, int, int, int, int, NoneType)
  def glColorTable(
      self,
      target: int,
      internalformat: int,
      width: int,
      format: int,
      type: int,
      table: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glColorTable(GLenum target, GLenum
    internalformat, GLsizei width, GLenum format, GLenum type, const GLvoid
    *table)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glColorTable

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

    table : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glColorTable(GLenum target, GLenum
    #      internalformat, GLsizei width, GLenum format, GLenum type, const
    #      GLvoid *table)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glColorTableEjjijjPKv',
        target, internalformat, width, format, type, table,
    )

  @overload(object)
  def glMultTransposeMatrixd(self, m: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultTransposeMatrixd(const
    GLdouble *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultTransposeMatrixd

    Parameters
    ----------

    m : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glMultTransposeMatrixd(const GLdouble *m)
    m = self._memoryOf(m, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_522glMultTransposeMatrixdEPKd', m[0],
    )

  @overload(object)
  def glMultTransposeMatrixf(self, m: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultTransposeMatrixf(const
    GLfloat *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultTransposeMatrixf

    Parameters
    ----------

    m : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glMultTransposeMatrixf(const GLfloat *m)
    m = self._memoryOf(m, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_522glMultTransposeMatrixfEPKf', m[0],
    )

  @overload(object)
  def glLoadTransposeMatrixd(self, m: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glLoadTransposeMatrixd(const
    GLdouble *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glLoadTransposeMatrixd

    Parameters
    ----------

    m : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glLoadTransposeMatrixd(const GLdouble *m)
    m = self._memoryOf(m, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_522glLoadTransposeMatrixdEPKd', m[0],
    )

  @overload(object)
  def glLoadTransposeMatrixf(self, m: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glLoadTransposeMatrixf(const
    GLfloat *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glLoadTransposeMatrixf

    Parameters
    ----------

    m : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glLoadTransposeMatrixf(const GLfloat *m)
    m = self._memoryOf(m, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_522glLoadTransposeMatrixfEPKf', m[0],
    )

  @overload(int, object)
  def glMultiTexCoord4sv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord4sv(GLenum target,
    const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord4sv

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
    #  void QOpenGLFunctions_1_5::glMultiTexCoord4sv(GLenum target, const
    #      GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_518glMultiTexCoord4svEjPKs',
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord4s(GLenum target,
    GLshort s, GLshort t, GLshort r, GLshort q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord4s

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
    #  void QOpenGLFunctions_1_5::glMultiTexCoord4s(GLenum target, GLshort s,
    #      GLshort t, GLshort r, GLshort q)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_517glMultiTexCoord4sEjssss',
        target, s, t, r, q,
    )

  @overload(int, object)
  def glMultiTexCoord4iv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord4iv(GLenum target,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord4iv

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
    #  void QOpenGLFunctions_1_5::glMultiTexCoord4iv(GLenum target, const
    #      GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_518glMultiTexCoord4ivEjPKi',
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord4i(GLenum target,
    GLint s, GLint t, GLint r, GLint q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord4i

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
    #  void QOpenGLFunctions_1_5::glMultiTexCoord4i(GLenum target, GLint s,
    #      GLint t, GLint r, GLint q)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_517glMultiTexCoord4iEjiiii',
        target, s, t, r, q,
    )

  @overload(int, object)
  def glMultiTexCoord4fv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord4fv(GLenum target,
    const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord4fv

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
    #  void QOpenGLFunctions_1_5::glMultiTexCoord4fv(GLenum target, const
    #      GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_518glMultiTexCoord4fvEjPKf',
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord4f(GLenum target,
    GLfloat s, GLfloat t, GLfloat r, GLfloat q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord4f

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
    #  void QOpenGLFunctions_1_5::glMultiTexCoord4f(GLenum target, GLfloat s,
    #      GLfloat t, GLfloat r, GLfloat q)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_517glMultiTexCoord4fEjffff',
        target, s, t, r, q,
    )

  @overload(int, object)
  def glMultiTexCoord4dv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord4dv(GLenum target,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord4dv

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
    #  void QOpenGLFunctions_1_5::glMultiTexCoord4dv(GLenum target, const
    #      GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_518glMultiTexCoord4dvEjPKd',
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord4d(GLenum target,
    GLdouble s, GLdouble t, GLdouble r, GLdouble q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord4d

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
    #  void QOpenGLFunctions_1_5::glMultiTexCoord4d(GLenum target, GLdouble
    #      s, GLdouble t, GLdouble r, GLdouble q)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_517glMultiTexCoord4dEjdddd',
        target, s, t, r, q,
    )

  @overload(int, object)
  def glMultiTexCoord3sv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord3sv(GLenum target,
    const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord3sv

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
    #  void QOpenGLFunctions_1_5::glMultiTexCoord3sv(GLenum target, const
    #      GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_518glMultiTexCoord3svEjPKs',
        target, v[0],
    )

  @overload(int, int, int, int)
  def glMultiTexCoord3s(self, target: int, s: int, t: int, r: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord3s(GLenum target,
    GLshort s, GLshort t, GLshort r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord3s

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
    #  void QOpenGLFunctions_1_5::glMultiTexCoord3s(GLenum target, GLshort s,
    #      GLshort t, GLshort r)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_517glMultiTexCoord3sEjsss',
        target, s, t, r,
    )

  @overload(int, object)
  def glMultiTexCoord3iv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord3iv(GLenum target,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord3iv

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
    #  void QOpenGLFunctions_1_5::glMultiTexCoord3iv(GLenum target, const
    #      GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_518glMultiTexCoord3ivEjPKi',
        target, v[0],
    )

  @overload(int, int, int, int)
  def glMultiTexCoord3i(self, target: int, s: int, t: int, r: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord3i(GLenum target,
    GLint s, GLint t, GLint r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord3i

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
    #  void QOpenGLFunctions_1_5::glMultiTexCoord3i(GLenum target, GLint s,
    #      GLint t, GLint r)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_517glMultiTexCoord3iEjiii',
        target, s, t, r,
    )

  @overload(int, object)
  def glMultiTexCoord3fv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord3fv(GLenum target,
    const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord3fv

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
    #  void QOpenGLFunctions_1_5::glMultiTexCoord3fv(GLenum target, const
    #      GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_518glMultiTexCoord3fvEjPKf',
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord3f(GLenum target,
    GLfloat s, GLfloat t, GLfloat r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord3f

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
    #  void QOpenGLFunctions_1_5::glMultiTexCoord3f(GLenum target, GLfloat s,
    #      GLfloat t, GLfloat r)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_517glMultiTexCoord3fEjfff',
        target, s, t, r,
    )

  @overload(int, object)
  def glMultiTexCoord3dv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord3dv(GLenum target,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord3dv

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
    #  void QOpenGLFunctions_1_5::glMultiTexCoord3dv(GLenum target, const
    #      GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_518glMultiTexCoord3dvEjPKd',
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
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord3d(GLenum target,
    GLdouble s, GLdouble t, GLdouble r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord3d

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
    #  void QOpenGLFunctions_1_5::glMultiTexCoord3d(GLenum target, GLdouble
    #      s, GLdouble t, GLdouble r)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_517glMultiTexCoord3dEjddd',
        target, s, t, r,
    )

  @overload(int, object)
  def glMultiTexCoord2sv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord2sv(GLenum target,
    const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord2sv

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
    #  void QOpenGLFunctions_1_5::glMultiTexCoord2sv(GLenum target, const
    #      GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_518glMultiTexCoord2svEjPKs',
        target, v[0],
    )

  @overload(int, int, int)
  def glMultiTexCoord2s(self, target: int, s: int, t: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord2s(GLenum target,
    GLshort s, GLshort t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord2s

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glMultiTexCoord2s(GLenum target, GLshort s,
    #      GLshort t)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_517glMultiTexCoord2sEjss',
        target, s, t,
    )

  @overload(int, object)
  def glMultiTexCoord2iv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord2iv(GLenum target,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord2iv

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
    #  void QOpenGLFunctions_1_5::glMultiTexCoord2iv(GLenum target, const
    #      GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_518glMultiTexCoord2ivEjPKi',
        target, v[0],
    )

  @overload(int, int, int)
  def glMultiTexCoord2i(self, target: int, s: int, t: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord2i(GLenum target,
    GLint s, GLint t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord2i

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : int
      Passed on as it is.

    t : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glMultiTexCoord2i(GLenum target, GLint s,
    #      GLint t)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_517glMultiTexCoord2iEjii',
        target, s, t,
    )

  @overload(int, object)
  def glMultiTexCoord2fv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord2fv(GLenum target,
    const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord2fv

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
    #  void QOpenGLFunctions_1_5::glMultiTexCoord2fv(GLenum target, const
    #      GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_518glMultiTexCoord2fvEjPKf',
        target, v[0],
    )

  @overload(int, float, float)
  def glMultiTexCoord2f(self, target: int, s: float, t: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord2f(GLenum target,
    GLfloat s, GLfloat t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord2f

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glMultiTexCoord2f(GLenum target, GLfloat s,
    #      GLfloat t)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_517glMultiTexCoord2fEjff',
        target, s, t,
    )

  @overload(int, object)
  def glMultiTexCoord2dv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord2dv(GLenum target,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord2dv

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
    #  void QOpenGLFunctions_1_5::glMultiTexCoord2dv(GLenum target, const
    #      GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_518glMultiTexCoord2dvEjPKd',
        target, v[0],
    )

  @overload(int, float, float)
  def glMultiTexCoord2d(self, target: int, s: float, t: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord2d(GLenum target,
    GLdouble s, GLdouble t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord2d

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : float
      Passed on as it is.

    t : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glMultiTexCoord2d(GLenum target, GLdouble
    #      s, GLdouble t)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_517glMultiTexCoord2dEjdd',
        target, s, t,
    )

  @overload(int, object)
  def glMultiTexCoord1sv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord1sv(GLenum target,
    const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord1sv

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
    #  void QOpenGLFunctions_1_5::glMultiTexCoord1sv(GLenum target, const
    #      GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_518glMultiTexCoord1svEjPKs',
        target, v[0],
    )

  @overload(int, int)
  def glMultiTexCoord1s(self, target: int, s: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord1s(GLenum target,
    GLshort s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord1s

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glMultiTexCoord1s(GLenum target, GLshort s)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_517glMultiTexCoord1sEjs', target, s,
    )

  @overload(int, object)
  def glMultiTexCoord1iv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord1iv(GLenum target,
    const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord1iv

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
    #  void QOpenGLFunctions_1_5::glMultiTexCoord1iv(GLenum target, const
    #      GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_518glMultiTexCoord1ivEjPKi',
        target, v[0],
    )

  @overload(int, int)
  def glMultiTexCoord1i(self, target: int, s: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord1i(GLenum target,
    GLint s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord1i

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glMultiTexCoord1i(GLenum target, GLint s)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_517glMultiTexCoord1iEji', target, s,
    )

  @overload(int, object)
  def glMultiTexCoord1fv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord1fv(GLenum target,
    const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord1fv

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
    #  void QOpenGLFunctions_1_5::glMultiTexCoord1fv(GLenum target, const
    #      GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_518glMultiTexCoord1fvEjPKf',
        target, v[0],
    )

  @overload(int, float)
  def glMultiTexCoord1f(self, target: int, s: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord1f(GLenum target,
    GLfloat s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord1f

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glMultiTexCoord1f(GLenum target, GLfloat s)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_517glMultiTexCoord1fEjf', target, s,
    )

  @overload(int, object)
  def glMultiTexCoord1dv(self, target: int, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord1dv(GLenum target,
    const GLdouble *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord1dv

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
    #  void QOpenGLFunctions_1_5::glMultiTexCoord1dv(GLenum target, const
    #      GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_518glMultiTexCoord1dvEjPKd',
        target, v[0],
    )

  @overload(int, float)
  def glMultiTexCoord1d(self, target: int, s: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glMultiTexCoord1d(GLenum target,
    GLdouble s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glMultiTexCoord1d

    Parameters
    ----------

    target : int
      Passed on as it is.

    s : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glMultiTexCoord1d(GLenum target, GLdouble
    #      s)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_517glMultiTexCoord1dEjd', target, s,
    )

  @overload(int)
  def glClientActiveTexture(self, texture: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glClientActiveTexture(GLenum
    texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glClientActiveTexture

    Parameters
    ----------

    texture : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glClientActiveTexture(GLenum texture)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_521glClientActiveTextureEj', texture,
    )

  @overload(object)
  def glWindowPos3sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glWindowPos3sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glWindowPos3sv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glWindowPos3sv(const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glWindowPos3svEPKs', v[0],
    )

  @overload(int, int, int)
  def glWindowPos3s(self, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glWindowPos3s(GLshort x, GLshort
    y, GLshort z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glWindowPos3s

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glWindowPos3s(GLshort x, GLshort y, GLshort
    #      z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glWindowPos3sEsss', x, y, z,
    )

  @overload(object)
  def glWindowPos3iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glWindowPos3iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glWindowPos3iv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glWindowPos3iv(const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glWindowPos3ivEPKi', v[0],
    )

  @overload(int, int, int)
  def glWindowPos3i(self, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glWindowPos3i(GLint x, GLint y,
    GLint z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glWindowPos3i

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glWindowPos3i(GLint x, GLint y, GLint z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glWindowPos3iEiii', x, y, z,
    )

  @overload(object)
  def glWindowPos3fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glWindowPos3fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glWindowPos3fv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glWindowPos3fv(const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glWindowPos3fvEPKf', v[0],
    )

  @overload(float, float, float)
  def glWindowPos3f(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glWindowPos3f(GLfloat x, GLfloat
    y, GLfloat z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glWindowPos3f

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glWindowPos3f(GLfloat x, GLfloat y, GLfloat
    #      z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glWindowPos3fEfff', x, y, z,
    )

  @overload(object)
  def glWindowPos3dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glWindowPos3dv(const GLdouble
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glWindowPos3dv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glWindowPos3dv(const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glWindowPos3dvEPKd', v[0],
    )

  @overload(float, float, float)
  def glWindowPos3d(self, x: float, y: float, z: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glWindowPos3d(GLdouble x, GLdouble
    y, GLdouble z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glWindowPos3d

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    z : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glWindowPos3d(GLdouble x, GLdouble y,
    #      GLdouble z)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glWindowPos3dEddd', x, y, z,
    )

  @overload(object)
  def glWindowPos2sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glWindowPos2sv(const GLshort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glWindowPos2sv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glWindowPos2sv(const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glWindowPos2svEPKs', v[0],
    )

  @overload(int, int)
  def glWindowPos2s(self, x: int, y: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glWindowPos2s(GLshort x, GLshort
    y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glWindowPos2s

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glWindowPos2s(GLshort x, GLshort y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glWindowPos2sEss', x, y,
    )

  @overload(object)
  def glWindowPos2iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glWindowPos2iv(const GLint *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glWindowPos2iv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glWindowPos2iv(const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glWindowPos2ivEPKi', v[0],
    )

  @overload(int, int)
  def glWindowPos2i(self, x: int, y: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glWindowPos2i(GLint x, GLint y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glWindowPos2i

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glWindowPos2i(GLint x, GLint y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glWindowPos2iEii', x, y,
    )

  @overload(object)
  def glWindowPos2fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glWindowPos2fv(const GLfloat *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glWindowPos2fv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glWindowPos2fv(const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glWindowPos2fvEPKf', v[0],
    )

  @overload(float, float)
  def glWindowPos2f(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glWindowPos2f(GLfloat x, GLfloat
    y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glWindowPos2f

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glWindowPos2f(GLfloat x, GLfloat y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glWindowPos2fEff', x, y,
    )

  @overload(object)
  def glWindowPos2dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glWindowPos2dv(const GLdouble
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glWindowPos2dv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glWindowPos2dv(const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_514glWindowPos2dvEPKd', v[0],
    )

  @overload(float, float)
  def glWindowPos2d(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glWindowPos2d(GLdouble x, GLdouble
    y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glWindowPos2d

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glWindowPos2d(GLdouble x, GLdouble y)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_513glWindowPos2dEdd', x, y,
    )

  @overload(int, int, int, int)
  @overload(int, int, int, NoneType)
  def glSecondaryColorPointer(
      self,
      size: int,
      type: int,
      stride: int,
      pointer: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glSecondaryColorPointer(GLint
    size, GLenum type, GLsizei stride, const GLvoid *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glSecondaryColorPointer

    Parameters
    ----------

    size : int
      Passed on as it is.

    type : int
      Passed on as it is.

    stride : int
      Passed on as it is.

    pointer : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glSecondaryColorPointer(GLint size, GLenum
    #      type, GLsizei stride, const GLvoid *pointer)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_523glSecondaryColorPointerEijiPKv',
        size, type, stride, pointer,
    )

  @overload(object)
  def glSecondaryColor3usv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glSecondaryColor3usv(const
    GLushort *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glSecondaryColor3usv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glSecondaryColor3usv(const GLushort *v)
    v = self._memoryOf(v, ctypes.c_ushort, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_520glSecondaryColor3usvEPKt', v[0],
    )

  @overload(int, int, int)
  def glSecondaryColor3us(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glSecondaryColor3us(GLushort red,
    GLushort green, GLushort blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glSecondaryColor3us

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glSecondaryColor3us(GLushort red, GLushort
    #      green, GLushort blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_519glSecondaryColor3usEttt',
        red, green, blue,
    )

  @overload(object)
  def glSecondaryColor3uiv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glSecondaryColor3uiv(const GLuint
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glSecondaryColor3uiv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glSecondaryColor3uiv(const GLuint *v)
    v = self._memoryOf(v, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_520glSecondaryColor3uivEPKj', v[0],
    )

  @overload(int, int, int)
  def glSecondaryColor3ui(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glSecondaryColor3ui(GLuint red,
    GLuint green, GLuint blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glSecondaryColor3ui

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glSecondaryColor3ui(GLuint red, GLuint
    #      green, GLuint blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_519glSecondaryColor3uiEjjj',
        red, green, blue,
    )

  @overload(object)
  def glSecondaryColor3ubv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glSecondaryColor3ubv(const GLubyte
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glSecondaryColor3ubv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glSecondaryColor3ubv(const GLubyte *v)
    v = self._memoryOf(v, ctypes.c_ubyte, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_520glSecondaryColor3ubvEPKh', v[0],
    )

  @overload(int, int, int)
  def glSecondaryColor3ub(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glSecondaryColor3ub(GLubyte red,
    GLubyte green, GLubyte blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glSecondaryColor3ub

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glSecondaryColor3ub(GLubyte red, GLubyte
    #      green, GLubyte blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_519glSecondaryColor3ubEhhh',
        red, green, blue,
    )

  @overload(object)
  def glSecondaryColor3sv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glSecondaryColor3sv(const GLshort
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glSecondaryColor3sv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glSecondaryColor3sv(const GLshort *v)
    v = self._memoryOf(v, ctypes.c_short, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_519glSecondaryColor3svEPKs', v[0],
    )

  @overload(int, int, int)
  def glSecondaryColor3s(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glSecondaryColor3s(GLshort red,
    GLshort green, GLshort blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glSecondaryColor3s

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glSecondaryColor3s(GLshort red, GLshort
    #      green, GLshort blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_518glSecondaryColor3sEsss',
        red, green, blue,
    )

  @overload(object)
  def glSecondaryColor3iv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glSecondaryColor3iv(const GLint
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glSecondaryColor3iv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glSecondaryColor3iv(const GLint *v)
    v = self._memoryOf(v, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_519glSecondaryColor3ivEPKi', v[0],
    )

  @overload(int, int, int)
  def glSecondaryColor3i(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glSecondaryColor3i(GLint red,
    GLint green, GLint blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glSecondaryColor3i

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glSecondaryColor3i(GLint red, GLint green,
    #      GLint blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_518glSecondaryColor3iEiii',
        red, green, blue,
    )

  @overload(object)
  def glSecondaryColor3fv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glSecondaryColor3fv(const GLfloat
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glSecondaryColor3fv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glSecondaryColor3fv(const GLfloat *v)
    v = self._memoryOf(v, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_519glSecondaryColor3fvEPKf', v[0],
    )

  @overload(float, float, float)
  def glSecondaryColor3f(
      self,
      red: float,
      green: float,
      blue: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glSecondaryColor3f(GLfloat red,
    GLfloat green, GLfloat blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glSecondaryColor3f

    Parameters
    ----------

    red : float
      Passed on as it is.

    green : float
      Passed on as it is.

    blue : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glSecondaryColor3f(GLfloat red, GLfloat
    #      green, GLfloat blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_518glSecondaryColor3fEfff',
        red, green, blue,
    )

  @overload(object)
  def glSecondaryColor3dv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glSecondaryColor3dv(const GLdouble
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glSecondaryColor3dv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glSecondaryColor3dv(const GLdouble *v)
    v = self._memoryOf(v, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_519glSecondaryColor3dvEPKd', v[0],
    )

  @overload(float, float, float)
  def glSecondaryColor3d(
      self,
      red: float,
      green: float,
      blue: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glSecondaryColor3d(GLdouble red,
    GLdouble green, GLdouble blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glSecondaryColor3d

    Parameters
    ----------

    red : float
      Passed on as it is.

    green : float
      Passed on as it is.

    blue : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glSecondaryColor3d(GLdouble red, GLdouble
    #      green, GLdouble blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_518glSecondaryColor3dEddd',
        red, green, blue,
    )

  @overload(object)
  def glSecondaryColor3bv(self, v: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glSecondaryColor3bv(const GLbyte
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glSecondaryColor3bv

    Parameters
    ----------

    v : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glSecondaryColor3bv(const GLbyte *v)
    v = self._memoryOf(v, ctypes.c_byte, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_519glSecondaryColor3bvEPKa', v[0],
    )

  @overload(int, int, int)
  def glSecondaryColor3b(self, red: int, green: int, blue: int) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glSecondaryColor3b(GLbyte red,
    GLbyte green, GLbyte blue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glSecondaryColor3b

    Parameters
    ----------

    red : int
      Passed on as it is.

    green : int
      Passed on as it is.

    blue : int
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glSecondaryColor3b(GLbyte red, GLbyte
    #      green, GLbyte blue)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_518glSecondaryColor3bEaaa',
        red, green, blue,
    )

  @overload(int, int, int)
  @overload(int, int, NoneType)
  def glFogCoordPointer(
      self,
      type: int,
      stride: int,
      pointer: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glFogCoordPointer(GLenum type,
    GLsizei stride, const GLvoid *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glFogCoordPointer

    Parameters
    ----------

    type : int
      Passed on as it is.

    stride : int
      Passed on as it is.

    pointer : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLFunctions_1_5::glFogCoordPointer(GLenum type, GLsizei
    #      stride, const GLvoid *pointer)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_517glFogCoordPointerEjiPKv',
        type, stride, pointer,
    )

  @overload(object)
  def glFogCoorddv(self, coord: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glFogCoorddv(const GLdouble
    *coord)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glFogCoorddv

    Parameters
    ----------

    coord : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glFogCoorddv(const GLdouble *coord)
    coord = self._memoryOf(coord, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glFogCoorddvEPKd', coord[0],
    )

  @overload(float)
  def glFogCoordd(self, coord: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glFogCoordd(GLdouble coord)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glFogCoordd

    Parameters
    ----------

    coord : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glFogCoordd(GLdouble coord)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glFogCoorddEd', coord,
    )

  @overload(object)
  def glFogCoordfv(self, coord: object) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glFogCoordfv(const GLfloat
    *coord)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glFogCoordfv

    Parameters
    ----------

    coord : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLFunctions_1_5::glFogCoordfv(const GLfloat *coord)
    coord = self._memoryOf(coord, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_512glFogCoordfvEPKf', coord[0],
    )

  @overload(float)
  def glFogCoordf(self, coord: float) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_5::glFogCoordf(GLfloat coord)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5.html#glFogCoordf

    Parameters
    ----------

    coord : float
      Passed on as it is.
    """
    #  void QOpenGLFunctions_1_5::glFogCoordf(GLfloat coord)
    self.uglySide.call(
        'ritual_ZN20QOpenGLFunctions_1_511glFogCoordfEf', coord,
    )
