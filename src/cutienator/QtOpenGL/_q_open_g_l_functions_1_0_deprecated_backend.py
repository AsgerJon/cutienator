"""
QOpenGLFunctions_1_0_DeprecatedBackend binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QOpenGLVersionFunctionsBackend

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QOpenGLFunctions_1_0_DeprecatedBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_1_0_DeprecatedBackend: a plain
  Python object standing in front of one C++
  QOpenGLFunctions_1_0_DeprecatedBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_1_0_DeprecatedBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_1_0_DeprecatedBackend around as a copy, so
  every C++ QOpenGLFunctions_1_0_DeprecatedBackend behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_1_0_DeprecatedBackend that has a
  ritual and that Python can call so far, 1 name in all: 'versionStatus'. It
  can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLFunctions_1_0_DeprecatedBackend::
    ~QOpenGLFunctions_1_0_DeprecatedBackend()': the destructor: Python
    removes its C++ QOpenGLFunctions_1_0_DeprecatedBackend by it, and has no
    other use for it.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QOpenGLFunctions_1_0_DeprecatedBackend.

  What to expect
  --------------

  - The C++ QOpenGLFunctions_1_0_DeprecatedBackend is created at the first
    use, not by 'QOpenGLFunctions_1_0_DeprecatedBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_1_0_DeprecatedBackend back gives a
    copy the ritual made for Python, in a new cute
    QOpenGLFunctions_1_0_DeprecatedBackend.
  - Each name of Qt's QOpenGLFunctions_1_0_DeprecatedBackend that has no cute
    function yet, 'init', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The classes Qt writes inside QOpenGLFunctions_1_0_DeprecatedBackend,
  #  each a class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_1_0_DeprecatedBackend::Functions:
    a plain Python object standing in front of one C++
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions.

    C++ hands a QOpenGLFunctions_1_0_DeprecatedBackend::Functions around as a
    copy, so every C++ QOpenGLFunctions_1_0_DeprecatedBackend::Functions
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_1_0_DeprecatedBackend::Functions
    yet. It can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_1_0_DeprecatedBackend::Functions::~Functions()':
      the destructor: Python removes its C++
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions by it, and has no
      other use for it.
    - Qt's 'reads the data member void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Translatef': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Translated': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Scalef': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Scaled': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat, GLfloat, GLfloat,
      GLfloat) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rotatef':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble, GLdouble, GLdouble,
      GLdouble) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rotated':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)()
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PushMatrix': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)()
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PopMatrix': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble, GLdouble, GLdouble,
      GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Ortho': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MultMatrixd': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MultMatrixf': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MatrixMode': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LoadMatrixd': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LoadMatrixf': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)()
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LoadIdentity': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble, GLdouble, GLdouble,
      GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Frustum': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member GLboolean (*)(GLuint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::IsList': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexGeniv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexGenfv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexGendv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexEnviv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexEnvfv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLubyte *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetPolygonStipple':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLushort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetPixelMapusv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetPixelMapuiv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetPixelMapfv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMaterialiv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMaterialfv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMapiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMapfv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMapdv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetLightiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetLightfv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetClipPlane': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, GLsizei, GLenum, GLenum,
      const GLvoid *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::DrawPixels': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLsizei, GLsizei,
      GLenum) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::CopyPixels':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, const GLushort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelMapusv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, const GLuint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelMapuiv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelMapfv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelTransferi':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelTransferf':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelZoom': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::AlphaFunc': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalPoint2': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLint, GLint,
      GLint) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalMesh2':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalPoint1': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalMesh1': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord2fv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord2f': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord2dv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord2d': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord1fv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord1f': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord1dv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord1d': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLfloat, GLfloat, GLint,
      GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MapGrid2f': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLdouble, GLdouble, GLint,
      GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MapGrid2d': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MapGrid1f': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MapGrid1d': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLfloat, GLfloat, GLint,
      GLint, GLfloat, GLfloat, GLint, GLint, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Map2f': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLdouble, GLdouble, GLint,
      GLint, GLdouble, GLdouble, GLint, GLint, const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Map2d': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLfloat, GLfloat, GLint,
      GLint, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Map1f': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLdouble, GLdouble, GLint,
      GLint, const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Map1d': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLbitfield)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PushAttrib': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)()
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PopAttrib': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Accum': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::IndexMask': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ClearIndex': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat, GLfloat, GLfloat,
      GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ClearAccum': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PushName': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)()
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PopName': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PassThrough': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LoadName': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)()
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::InitNames': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member GLint (*)(GLenum)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RenderMode': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::SelectBuffer': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, GLenum, GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::FeedbackBuffer':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGeniv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGeni': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGenfv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGenf': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGendv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGend': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexEnviv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexEnvi': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexEnvfv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexEnvf': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ShadeModel': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLubyte *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PolygonStipple':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Materialiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Materiali': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Materialfv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Materialf': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLushort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LineStipple': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LightModeliv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LightModeli': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LightModelfv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LightModelf': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Lightiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Lighti': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Lightfv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Lightf': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Fogiv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Fogi': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Fogfv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Fogf': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ColorMaterial':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ClipPlane': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4sv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLshort, GLshort, GLshort,
      GLshort) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4s':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4iv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4i': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4fv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat, GLfloat, GLfloat,
      GLfloat) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4f':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4dv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble, GLdouble, GLdouble,
      GLdouble) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4d':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3sv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3s': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3iv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3i': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3fv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3f': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3dv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3d': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2sv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2s': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2iv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2i': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2fv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2f': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2dv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2d': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4sv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLshort, GLshort, GLshort,
      GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4s': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4iv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4i': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4fv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat, GLfloat, GLfloat,
      GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4f': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4dv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble, GLdouble, GLdouble,
      GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4d': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3sv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3s': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3iv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3i': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3fv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3f': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3dv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3d': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2sv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2s': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2iv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2i': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2fv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2f': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2dv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2d': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1sv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1s': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1iv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1i': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1fv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1f': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1dv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1d': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLshort *, const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectsv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLshort, GLshort, GLshort,
      GLshort) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rects':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLint *, const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Recti': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLfloat *, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectfv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat, GLfloat, GLfloat,
      GLfloat) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectf':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLdouble *, const GLdouble
      *) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectdv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble, GLdouble, GLdouble,
      GLdouble) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectd':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4sv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLshort, GLshort, GLshort,
      GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4s': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4iv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4i': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4fv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat, GLfloat, GLfloat,
      GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4f': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4dv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble, GLdouble, GLdouble,
      GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4d': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3sv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3s': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3iv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3i': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3fv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3f': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3dv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3d': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2sv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2s': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2iv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2i': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2fv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2f': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2dv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2d': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3sv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3s': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3iv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3i': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3fv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3f': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3dv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3d': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLbyte *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3bv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLbyte, GLbyte, GLbyte)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3b': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexsv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexs': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexi': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexfv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexf': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexdv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexd': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)()
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::End': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLboolean *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EdgeFlagv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLboolean)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EdgeFlag': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLushort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4usv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLushort, GLushort, GLushort,
      GLushort) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4us':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLuint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4uiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLuint, GLuint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4ui': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLubyte *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4ubv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLubyte, GLubyte, GLubyte,
      GLubyte) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4ub':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4sv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLshort, GLshort, GLshort,
      GLshort) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4s':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4iv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4i': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4fv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat, GLfloat, GLfloat,
      GLfloat) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4f':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4dv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble, GLdouble, GLdouble,
      GLdouble) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4d':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLbyte *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4bv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLbyte, GLbyte, GLbyte, GLbyte)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4b': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLushort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3usv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLushort, GLushort, GLushort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3us': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLuint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3uiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3ui': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLubyte *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3ubv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLubyte, GLubyte, GLubyte)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3ub': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3sv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3s': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3iv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3i': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3fv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3f': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3dv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3d': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLbyte *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3bv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLbyte, GLbyte, GLbyte)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3b': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, GLsizei, GLfloat,
      GLfloat, GLfloat, GLfloat, const GLubyte *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Bitmap': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Begin': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ListBase': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member GLuint (*)(GLsizei)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GenLists': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::DeleteLists': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, GLenum, const GLvoid *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::CallLists': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::CallList': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)()
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EndList': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::NewList': gives a
      type Python has no way to take yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_1_0_DeprecatedBackend::Functions is created at
      the first use, not by
      'QOpenGLFunctions_1_0_DeprecatedBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_1_0_DeprecatedBackend::Functions
      back gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_1_0_DeprecatedBackend::Functions'

    #  Qt's '~QOpenGLFunctions_1_0_DeprecatedBackend::Functions()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QOpenGLFunctions_1_0_DeprecatedBackend::Functions behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN38QOpenGLFunctions_1_0_DeprecatedBackend9FunctionsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Functions:
      """
      Gives a new QOpenGLFunctions_1_0_DeprecatedBackend::Functions made by
      Qt's copy constructor: a C++
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions of its own, which
      Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_1_0_DeprecatedBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_1_0_DeprecatedBackend::Functions whole."""
      return QOpenGLFunctions_1_0_DeprecatedBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Functions()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_1_0_deprecatedbackend-functions.html
      """
      #  QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_1_0_DeprecatedBackend.Functions, lambda: Rituals.call(
              'ritual_ZN38QOpenGLFunctions_1_0_DeprecatedBackend9FunctionsC'
              '1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_1_0_DeprecatedBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Functions(const
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_1_0_deprecatedbackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_1_0_DeprecatedBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_1_0_DeprecatedBackend::Functions, which stays
        Python's own.
      """
      #  QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Functions(const
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_1_0_DeprecatedBackend.Functions, lambda: Rituals.call(
              'ritual_ZN38QOpenGLFunctions_1_0_DeprecatedBackend9FunctionsC'
              '1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def versionStatus() -> QOpenGLVersionFunctionsBackend.Version:
    """
    Calls Qt's 'Version
    QOpenGLFunctions_1_0_DeprecatedBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_0_deprecatedbackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_1_0_DeprecatedBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.call(
        'ritual_ZN38QOpenGLFunctions_1_0_DeprecatedBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_1_0_DeprecatedBackend'

  #  Qt's '~QOpenGLFunctions_1_0_DeprecatedBackend()'. Naming it makes this a
  #  value class: Python owns every C++
  #  QOpenGLFunctions_1_0_DeprecatedBackend behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN38QOpenGLFunctions_1_0_DeprecatedBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_1_0_DeprecatedBackend:
    """
    Gives a new QOpenGLFunctions_1_0_DeprecatedBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_1_0_DeprecatedBackend of its own,
    which Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_1_0_DeprecatedBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_1_0_DeprecatedBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_1_0_DeprecatedBackend whole."""
    return QOpenGLFunctions_1_0_DeprecatedBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_1_0_DeprecatedBackend) -> None:
    """
    Notes what was given, for Qt's 'QOpenGLFunctions_1_0_DeprecatedBackend::
    QOpenGLFunctions_1_0_DeprecatedBackend(const
    QOpenGLFunctions_1_0_DeprecatedBackend &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_0_deprecatedbackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_1_0_DeprecatedBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_1_0_DeprecatedBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_1_0_DeprecatedBackend::
    #      QOpenGLFunctions_1_0_DeprecatedBackend(const
    #      QOpenGLFunctions_1_0_DeprecatedBackend &other)
    self._noteCreation(
        QOpenGLFunctions_1_0_DeprecatedBackend, lambda: Rituals.call(
            'ritual_ZN38QOpenGLFunctions_1_0_DeprecatedBackendC1ERKS_',
            self._valueOf(other),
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

  @staticmethod
  def init(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_1_0_DeprecatedBackend::init()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: expected '(' for function-style cast or type construction.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_1_0_DeprecatedBackend.init' has no cute function "
        "yet. Qt's 'void QOpenGLFunctions_1_0_DeprecatedBackend::init()': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: expected '(' for function-style "
        "cast or type construction.")
