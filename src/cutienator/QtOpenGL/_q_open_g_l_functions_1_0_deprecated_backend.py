"""
QOpenGLFunctions_1_0_DeprecatedBackend binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are lost,
#  save 'init', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QOpenGLVersionFunctionsBackend

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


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
  ritual and that Python can call so far, 2 names in all: 'versionStatus',
  'init'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLFunctions_1_0_DeprecatedBackend::
    ~QOpenGLFunctions_1_0_DeprecatedBackend()': the destructor: Python
    removes its C++ QOpenGLFunctions_1_0_DeprecatedBackend by it, and has no
    other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on
  'QOpenGLFunctions_1_0_DeprecatedBackend::init()', which Qt's library has
  no name for (the constructor from a QOpenGLContext, whose lines in Qt's
  header call it).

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
  - Qt's 'init', which Qt's library has no name for, is written by hand, on
    a hand ritual copying Qt's lines: 'backend.init()' asks the context of
    the backend for its functions of OpenGL again, and raises 'RuntimeError'
    where the backend has no context.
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
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QOpenGLFunctions_1_0_DeprecatedBackend::Functions that
    Python can read are attributes, 258 in all: 'Translatef', 'Translated',
    'Scalef', 'Scaled', 'Rotatef', 'Rotated', 'PushMatrix', 'PopMatrix',
    'Ortho', 'MultMatrixd', 'MultMatrixf', 'MatrixMode', 'LoadMatrixd',
    'LoadMatrixf', 'LoadIdentity', 'Frustum', 'IsList', 'GetTexGeniv',
    'GetTexGenfv', 'GetTexGendv', 'GetTexEnviv', 'GetTexEnvfv',
    'GetPolygonStipple', 'GetPixelMapusv', 'GetPixelMapuiv', 'GetPixelMapfv',
    'GetMaterialiv', 'GetMaterialfv', 'GetMapiv', 'GetMapfv', 'GetMapdv',
    'GetLightiv', 'GetLightfv', 'GetClipPlane', 'DrawPixels', 'CopyPixels',
    'PixelMapusv', 'PixelMapuiv', 'PixelMapfv', 'PixelTransferi',
    'PixelTransferf', 'PixelZoom', 'AlphaFunc', 'EvalPoint2', 'EvalMesh2',
    'EvalPoint1', 'EvalMesh1', 'EvalCoord2fv', 'EvalCoord2f', 'EvalCoord2dv',
    'EvalCoord2d', 'EvalCoord1fv', 'EvalCoord1f', 'EvalCoord1dv',
    'EvalCoord1d', 'MapGrid2f', 'MapGrid2d', 'MapGrid1f', 'MapGrid1d',
    'Map2f', 'Map2d', 'Map1f', 'Map1d', 'PushAttrib', 'PopAttrib', 'Accum',
    'IndexMask', 'ClearIndex', 'ClearAccum', 'PushName', 'PopName',
    'PassThrough', 'LoadName', 'InitNames', 'RenderMode', 'SelectBuffer',
    'FeedbackBuffer', 'TexGeniv', 'TexGeni', 'TexGenfv', 'TexGenf',
    'TexGendv', 'TexGend', 'TexEnviv', 'TexEnvi', 'TexEnvfv', 'TexEnvf',
    'ShadeModel', 'PolygonStipple', 'Materialiv', 'Materiali', 'Materialfv',
    'Materialf', 'LineStipple', 'LightModeliv', 'LightModeli',
    'LightModelfv', 'LightModelf', 'Lightiv', 'Lighti', 'Lightfv', 'Lightf',
    'Fogiv', 'Fogi', 'Fogfv', 'Fogf', 'ColorMaterial', 'ClipPlane',
    'Vertex4sv', 'Vertex4s', 'Vertex4iv', 'Vertex4i', 'Vertex4fv',
    'Vertex4f', 'Vertex4dv', 'Vertex4d', 'Vertex3sv', 'Vertex3s',
    'Vertex3iv', 'Vertex3i', 'Vertex3fv', 'Vertex3f', 'Vertex3dv',
    'Vertex3d', 'Vertex2sv', 'Vertex2s', 'Vertex2iv', 'Vertex2i',
    'Vertex2fv', 'Vertex2f', 'Vertex2dv', 'Vertex2d', 'TexCoord4sv',
    'TexCoord4s', 'TexCoord4iv', 'TexCoord4i', 'TexCoord4fv', 'TexCoord4f',
    'TexCoord4dv', 'TexCoord4d', 'TexCoord3sv', 'TexCoord3s', 'TexCoord3iv',
    'TexCoord3i', 'TexCoord3fv', 'TexCoord3f', 'TexCoord3dv', 'TexCoord3d',
    'TexCoord2sv', 'TexCoord2s', 'TexCoord2iv', 'TexCoord2i', 'TexCoord2fv',
    'TexCoord2f', 'TexCoord2dv', 'TexCoord2d', 'TexCoord1sv', 'TexCoord1s',
    'TexCoord1iv', 'TexCoord1i', 'TexCoord1fv', 'TexCoord1f', 'TexCoord1dv',
    'TexCoord1d', 'Rectsv', 'Rects', 'Rectiv', 'Recti', 'Rectfv', 'Rectf',
    'Rectdv', 'Rectd', 'RasterPos4sv', 'RasterPos4s', 'RasterPos4iv',
    'RasterPos4i', 'RasterPos4fv', 'RasterPos4f', 'RasterPos4dv',
    'RasterPos4d', 'RasterPos3sv', 'RasterPos3s', 'RasterPos3iv',
    'RasterPos3i', 'RasterPos3fv', 'RasterPos3f', 'RasterPos3dv',
    'RasterPos3d', 'RasterPos2sv', 'RasterPos2s', 'RasterPos2iv',
    'RasterPos2i', 'RasterPos2fv', 'RasterPos2f', 'RasterPos2dv',
    'RasterPos2d', 'Normal3sv', 'Normal3s', 'Normal3iv', 'Normal3i',
    'Normal3fv', 'Normal3f', 'Normal3dv', 'Normal3d', 'Normal3bv',
    'Normal3b', 'Indexsv', 'Indexs', 'Indexiv', 'Indexi', 'Indexfv',
    'Indexf', 'Indexdv', 'Indexd', 'End', 'EdgeFlagv', 'EdgeFlag',
    'Color4usv', 'Color4us', 'Color4uiv', 'Color4ui', 'Color4ubv',
    'Color4ub', 'Color4sv', 'Color4s', 'Color4iv', 'Color4i', 'Color4fv',
    'Color4f', 'Color4dv', 'Color4d', 'Color4bv', 'Color4b', 'Color3usv',
    'Color3us', 'Color3uiv', 'Color3ui', 'Color3ubv', 'Color3ub', 'Color3sv',
    'Color3s', 'Color3iv', 'Color3i', 'Color3fv', 'Color3f', 'Color3dv',
    'Color3d', 'Color3bv', 'Color3b', 'Bitmap', 'Begin', 'ListBase',
    'GenLists', 'DeleteLists', 'CallLists', 'CallList', 'EndList', 'NewList';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_1_0_DeprecatedBackend::Functions::~Functions()':
      the destructor: Python removes its C++
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions by it, and has no
      other use for it.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Translatef': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Translated': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Scalef': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Scaled': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat, GLfloat,
      GLfloat) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rotatef': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble, GLdouble, GLdouble,
      GLdouble) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rotated':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)()
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PushMatrix': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)()
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PopMatrix': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble, GLdouble, GLdouble,
      GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Ortho': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MultMatrixd': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MultMatrixf': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MatrixMode': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LoadMatrixd': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LoadMatrixf': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)()
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LoadIdentity': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble, GLdouble, GLdouble,
      GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Frustum': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLuint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::IsList': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexGeniv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexGenfv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexGendv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexEnviv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexEnvfv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLubyte *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetPolygonStipple':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLushort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetPixelMapusv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetPixelMapuiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetPixelMapfv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMaterialiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMaterialfv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMapiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMapfv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMapdv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetLightiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetLightfv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetClipPlane': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLsizei, GLenum, GLenum,
      const GLvoid *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::DrawPixels': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLsizei, GLsizei,
      GLenum) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::CopyPixels':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, const GLushort
      *) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelMapusv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, const GLuint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelMapuiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelMapfv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelTransferi': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelTransferf': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelZoom': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::AlphaFunc': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalPoint2': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLint,
      GLint) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalMesh2': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalPoint1': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalMesh1': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord2fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord2f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord2dv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord2d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord1fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord1f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord1dv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord1d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLfloat, GLfloat, GLint,
      GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MapGrid2f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLdouble, GLdouble, GLint,
      GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MapGrid2d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MapGrid1f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MapGrid1d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLfloat, GLfloat, GLint,
      GLint, GLfloat, GLfloat, GLint, GLint, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Map2f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLdouble, GLdouble,
      GLint, GLint, GLdouble, GLdouble, GLint, GLint, const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Map2d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLfloat, GLfloat, GLint,
      GLint, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Map1f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLdouble, GLdouble,
      GLint, GLint, const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Map1d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLbitfield)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PushAttrib': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)()
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PopAttrib': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Accum': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::IndexMask': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ClearIndex': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat, GLfloat,
      GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ClearAccum': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PushName': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)()
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PopName': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PassThrough': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LoadName': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)()
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::InitNames': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLint (*)(GLenum)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RenderMode': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::SelectBuffer': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLenum, GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::FeedbackBuffer': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGeniv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGeni': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGenfv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGenf': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGendv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGend': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexEnviv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexEnvi': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexEnvfv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexEnvf': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ShadeModel': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLubyte *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PolygonStipple': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Materialiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Materiali': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Materialfv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Materialf': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLushort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LineStipple': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LightModeliv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LightModeli': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LightModelfv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LightModelf': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Lightiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Lighti': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Lightfv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Lightf': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Fogiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Fogi': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Fogfv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Fogf': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ColorMaterial': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ClipPlane': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4sv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLshort, GLshort, GLshort,
      GLshort) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4s':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4iv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4i': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat, GLfloat,
      GLfloat) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4f':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4dv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble, GLdouble, GLdouble,
      GLdouble) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4d':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3sv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3s': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3iv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3i': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3dv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2sv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2s': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2iv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2i': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2dv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4sv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLshort, GLshort, GLshort,
      GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4s': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4iv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4i': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat, GLfloat,
      GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4dv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble, GLdouble, GLdouble,
      GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3sv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3s': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3iv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3i': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3dv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2sv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2s': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2iv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2i': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2dv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1sv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1s': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1iv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1i': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1dv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLshort *, const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectsv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLshort, GLshort, GLshort,
      GLshort) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rects': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLint *, const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Recti': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLfloat *, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectfv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat, GLfloat,
      GLfloat) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectf': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLdouble *, const GLdouble
      *) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectdv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble, GLdouble, GLdouble,
      GLdouble) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectd': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4sv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLshort, GLshort, GLshort,
      GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4s': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4iv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4i': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat, GLfloat,
      GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4dv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble, GLdouble, GLdouble,
      GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3sv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3s': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3iv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3i': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3dv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2sv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2s': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2iv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2i': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2dv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3sv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3s': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3iv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3i': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3dv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLbyte *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3bv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLbyte, GLbyte, GLbyte)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3b': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexsv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexs': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexi': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexfv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexf': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexdv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexd': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)()
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::End': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLboolean *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EdgeFlagv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLboolean)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EdgeFlag': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLushort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4usv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLushort, GLushort, GLushort,
      GLushort) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4us':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLuint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLuint, GLuint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4ui': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLubyte *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4ubv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLubyte, GLubyte, GLubyte,
      GLubyte) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4ub':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4sv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLshort, GLshort, GLshort,
      GLshort) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4s': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4iv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4i': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat, GLfloat,
      GLfloat) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4f': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4dv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble, GLdouble, GLdouble,
      GLdouble) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4d':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLbyte *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4bv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLbyte, GLbyte, GLbyte, GLbyte)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4b': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLushort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3usv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLushort, GLushort, GLushort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3us': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLuint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3ui': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLubyte *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3ubv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLubyte, GLubyte, GLubyte)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3ub': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3sv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3s': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3iv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3i': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3dv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLbyte *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3bv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLbyte, GLbyte, GLbyte)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3b': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLsizei, GLfloat,
      GLfloat, GLfloat, GLfloat, const GLubyte *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Bitmap': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Begin': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ListBase': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLuint (*)(GLsizei)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GenLists': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::DeleteLists': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLenum, const GLvoid *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::CallLists': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::CallList': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)()
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EndList': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::NewList': a data
      member of a type Python has no way to hand over yet.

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
    #  The data members of Qt's
    #  QOpenGLFunctions_1_0_DeprecatedBackend::Functions, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    Translatef = Field()
    Translated = Field()
    Scalef = Field()
    Scaled = Field()
    Rotatef = Field()
    Rotated = Field()
    PushMatrix = Field()
    PopMatrix = Field()
    Ortho = Field()
    MultMatrixd = Field()
    MultMatrixf = Field()
    MatrixMode = Field()
    LoadMatrixd = Field()
    LoadMatrixf = Field()
    LoadIdentity = Field()
    Frustum = Field()
    IsList = Field()
    GetTexGeniv = Field()
    GetTexGenfv = Field()
    GetTexGendv = Field()
    GetTexEnviv = Field()
    GetTexEnvfv = Field()
    GetPolygonStipple = Field()
    GetPixelMapusv = Field()
    GetPixelMapuiv = Field()
    GetPixelMapfv = Field()
    GetMaterialiv = Field()
    GetMaterialfv = Field()
    GetMapiv = Field()
    GetMapfv = Field()
    GetMapdv = Field()
    GetLightiv = Field()
    GetLightfv = Field()
    GetClipPlane = Field()
    DrawPixels = Field()
    CopyPixels = Field()
    PixelMapusv = Field()
    PixelMapuiv = Field()
    PixelMapfv = Field()
    PixelTransferi = Field()
    PixelTransferf = Field()
    PixelZoom = Field()
    AlphaFunc = Field()
    EvalPoint2 = Field()
    EvalMesh2 = Field()
    EvalPoint1 = Field()
    EvalMesh1 = Field()
    EvalCoord2fv = Field()
    EvalCoord2f = Field()
    EvalCoord2dv = Field()
    EvalCoord2d = Field()
    EvalCoord1fv = Field()
    EvalCoord1f = Field()
    EvalCoord1dv = Field()
    EvalCoord1d = Field()
    MapGrid2f = Field()
    MapGrid2d = Field()
    MapGrid1f = Field()
    MapGrid1d = Field()
    Map2f = Field()
    Map2d = Field()
    Map1f = Field()
    Map1d = Field()
    PushAttrib = Field()
    PopAttrib = Field()
    Accum = Field()
    IndexMask = Field()
    ClearIndex = Field()
    ClearAccum = Field()
    PushName = Field()
    PopName = Field()
    PassThrough = Field()
    LoadName = Field()
    InitNames = Field()
    RenderMode = Field()
    SelectBuffer = Field()
    FeedbackBuffer = Field()
    TexGeniv = Field()
    TexGeni = Field()
    TexGenfv = Field()
    TexGenf = Field()
    TexGendv = Field()
    TexGend = Field()
    TexEnviv = Field()
    TexEnvi = Field()
    TexEnvfv = Field()
    TexEnvf = Field()
    ShadeModel = Field()
    PolygonStipple = Field()
    Materialiv = Field()
    Materiali = Field()
    Materialfv = Field()
    Materialf = Field()
    LineStipple = Field()
    LightModeliv = Field()
    LightModeli = Field()
    LightModelfv = Field()
    LightModelf = Field()
    Lightiv = Field()
    Lighti = Field()
    Lightfv = Field()
    Lightf = Field()
    Fogiv = Field()
    Fogi = Field()
    Fogfv = Field()
    Fogf = Field()
    ColorMaterial = Field()
    ClipPlane = Field()
    Vertex4sv = Field()
    Vertex4s = Field()
    Vertex4iv = Field()
    Vertex4i = Field()
    Vertex4fv = Field()
    Vertex4f = Field()
    Vertex4dv = Field()
    Vertex4d = Field()
    Vertex3sv = Field()
    Vertex3s = Field()
    Vertex3iv = Field()
    Vertex3i = Field()
    Vertex3fv = Field()
    Vertex3f = Field()
    Vertex3dv = Field()
    Vertex3d = Field()
    Vertex2sv = Field()
    Vertex2s = Field()
    Vertex2iv = Field()
    Vertex2i = Field()
    Vertex2fv = Field()
    Vertex2f = Field()
    Vertex2dv = Field()
    Vertex2d = Field()
    TexCoord4sv = Field()
    TexCoord4s = Field()
    TexCoord4iv = Field()
    TexCoord4i = Field()
    TexCoord4fv = Field()
    TexCoord4f = Field()
    TexCoord4dv = Field()
    TexCoord4d = Field()
    TexCoord3sv = Field()
    TexCoord3s = Field()
    TexCoord3iv = Field()
    TexCoord3i = Field()
    TexCoord3fv = Field()
    TexCoord3f = Field()
    TexCoord3dv = Field()
    TexCoord3d = Field()
    TexCoord2sv = Field()
    TexCoord2s = Field()
    TexCoord2iv = Field()
    TexCoord2i = Field()
    TexCoord2fv = Field()
    TexCoord2f = Field()
    TexCoord2dv = Field()
    TexCoord2d = Field()
    TexCoord1sv = Field()
    TexCoord1s = Field()
    TexCoord1iv = Field()
    TexCoord1i = Field()
    TexCoord1fv = Field()
    TexCoord1f = Field()
    TexCoord1dv = Field()
    TexCoord1d = Field()
    Rectsv = Field()
    Rects = Field()
    Rectiv = Field()
    Recti = Field()
    Rectfv = Field()
    Rectf = Field()
    Rectdv = Field()
    Rectd = Field()
    RasterPos4sv = Field()
    RasterPos4s = Field()
    RasterPos4iv = Field()
    RasterPos4i = Field()
    RasterPos4fv = Field()
    RasterPos4f = Field()
    RasterPos4dv = Field()
    RasterPos4d = Field()
    RasterPos3sv = Field()
    RasterPos3s = Field()
    RasterPos3iv = Field()
    RasterPos3i = Field()
    RasterPos3fv = Field()
    RasterPos3f = Field()
    RasterPos3dv = Field()
    RasterPos3d = Field()
    RasterPos2sv = Field()
    RasterPos2s = Field()
    RasterPos2iv = Field()
    RasterPos2i = Field()
    RasterPos2fv = Field()
    RasterPos2f = Field()
    RasterPos2dv = Field()
    RasterPos2d = Field()
    Normal3sv = Field()
    Normal3s = Field()
    Normal3iv = Field()
    Normal3i = Field()
    Normal3fv = Field()
    Normal3f = Field()
    Normal3dv = Field()
    Normal3d = Field()
    Normal3bv = Field()
    Normal3b = Field()
    Indexsv = Field()
    Indexs = Field()
    Indexiv = Field()
    Indexi = Field()
    Indexfv = Field()
    Indexf = Field()
    Indexdv = Field()
    Indexd = Field()
    End = Field()
    EdgeFlagv = Field()
    EdgeFlag = Field()
    Color4usv = Field()
    Color4us = Field()
    Color4uiv = Field()
    Color4ui = Field()
    Color4ubv = Field()
    Color4ub = Field()
    Color4sv = Field()
    Color4s = Field()
    Color4iv = Field()
    Color4i = Field()
    Color4fv = Field()
    Color4f = Field()
    Color4dv = Field()
    Color4d = Field()
    Color4bv = Field()
    Color4b = Field()
    Color3usv = Field()
    Color3us = Field()
    Color3uiv = Field()
    Color3ui = Field()
    Color3ubv = Field()
    Color3ub = Field()
    Color3sv = Field()
    Color3s = Field()
    Color3iv = Field()
    Color3i = Field()
    Color3fv = Field()
    Color3f = Field()
    Color3dv = Field()
    Color3d = Field()
    Color3bv = Field()
    Color3b = Field()
    Bitmap = Field()
    Begin = Field()
    ListBase = Field()
    GenLists = Field()
    DeleteLists = Field()
    CallLists = Field()
    CallList = Field()
    EndList = Field()
    NewList = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @Translatef.GET
    def _getTranslatef(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Translatef'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Translatef
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10T'
          'ranslatef',
      )

    @Translated.GET
    def _getTranslated(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Translated'.
      """
      #  reads the data member void (*)(GLdouble, GLdouble, GLdouble)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Translated
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10T'
          'ranslated',
      )

    @Scalef.GET
    def _getScalef(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Scalef'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Scalef
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Sc'
          'alef',
      )

    @Scaled.GET
    def _getScaled(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Scaled'.
      """
      #  reads the data member void (*)(GLdouble, GLdouble, GLdouble)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Scaled
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Sc'
          'aled',
      )

    @Rotatef.GET
    def _getRotatef(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rotatef'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rotatef
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Ro'
          'tatef',
      )

    @Rotated.GET
    def _getRotated(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble, GLdouble, GLdouble,
      GLdouble) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rotated'.
      """
      #  reads the data member void (*)(GLdouble, GLdouble, GLdouble,
      #      GLdouble)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rotated
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Ro'
          'tated',
      )

    @PushMatrix.GET
    def _getPushMatrix(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)()
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PushMatrix'.
      """
      #  reads the data member void (*)()
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PushMatrix
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10P'
          'ushMatrix',
      )

    @PopMatrix.GET
    def _getPopMatrix(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)()
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PopMatrix'.
      """
      #  reads the data member void (*)()
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PopMatrix
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Po'
          'pMatrix',
      )

    @Ortho.GET
    def _getOrtho(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble, GLdouble, GLdouble,
      GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Ortho'.
      """
      #  reads the data member void (*)(GLdouble, GLdouble, GLdouble,
      #      GLdouble, GLdouble, GLdouble)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Ortho
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Or'
          'tho',
      )

    @MultMatrixd.GET
    def _getMultMatrixd(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MultMatrixd'.
      """
      #  reads the data member void (*)(const GLdouble *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MultMatrixd
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11M'
          'ultMatrixd',
      )

    @MultMatrixf.GET
    def _getMultMatrixf(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MultMatrixf'.
      """
      #  reads the data member void (*)(const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MultMatrixf
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11M'
          'ultMatrixf',
      )

    @MatrixMode.GET
    def _getMatrixMode(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MatrixMode'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MatrixMode
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10M'
          'atrixMode',
      )

    @LoadMatrixd.GET
    def _getLoadMatrixd(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LoadMatrixd'.
      """
      #  reads the data member void (*)(const GLdouble *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LoadMatrixd
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11L'
          'oadMatrixd',
      )

    @LoadMatrixf.GET
    def _getLoadMatrixf(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LoadMatrixf'.
      """
      #  reads the data member void (*)(const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LoadMatrixf
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11L'
          'oadMatrixf',
      )

    @LoadIdentity.GET
    def _getLoadIdentity(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)()
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LoadIdentity'.
      """
      #  reads the data member void (*)()
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LoadIdentity
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12L'
          'oadIdentity',
      )

    @Frustum.GET
    def _getFrustum(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble, GLdouble, GLdouble,
      GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Frustum'.
      """
      #  reads the data member void (*)(GLdouble, GLdouble, GLdouble,
      #      GLdouble, GLdouble, GLdouble)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Frustum
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Fr'
          'ustum',
      )

    @IsList.GET
    def _getIsList(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLuint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::IsList'.
      """
      #  reads the data member GLboolean (*)(GLuint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::IsList
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Is'
          'List',
      )

    @GetTexGeniv.GET
    def _getGetTexGeniv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexGeniv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexGeniv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11G'
          'etTexGeniv',
      )

    @GetTexGenfv.GET
    def _getGetTexGenfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexGenfv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexGenfv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11G'
          'etTexGenfv',
      )

    @GetTexGendv.GET
    def _getGetTexGendv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexGendv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLdouble *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexGendv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11G'
          'etTexGendv',
      )

    @GetTexEnviv.GET
    def _getGetTexEnviv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexEnviv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexEnviv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11G'
          'etTexEnviv',
      )

    @GetTexEnvfv.GET
    def _getGetTexEnvfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexEnvfv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexEnvfv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11G'
          'etTexEnvfv',
      )

    @GetPolygonStipple.GET
    def _getGetPolygonStipple(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLubyte *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetPolygonStipple'.
      """
      #  reads the data member void (*)(GLubyte *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::
      #      GetPolygonStipple
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions17G'
          'etPolygonStipple',
      )

    @GetPixelMapusv.GET
    def _getGetPixelMapusv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLushort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetPixelMapusv'.
      """
      #  reads the data member void (*)(GLenum, GLushort *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::
      #      GetPixelMapusv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions14G'
          'etPixelMapusv',
      )

    @GetPixelMapuiv.GET
    def _getGetPixelMapuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetPixelMapuiv'.
      """
      #  reads the data member void (*)(GLenum, GLuint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::
      #      GetPixelMapuiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions14G'
          'etPixelMapuiv',
      )

    @GetPixelMapfv.GET
    def _getGetPixelMapfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetPixelMapfv'.
      """
      #  reads the data member void (*)(GLenum, GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetPixelMapfv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions13G'
          'etPixelMapfv',
      )

    @GetMaterialiv.GET
    def _getGetMaterialiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMaterialiv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMaterialiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions13G'
          'etMaterialiv',
      )

    @GetMaterialfv.GET
    def _getGetMaterialfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMaterialfv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMaterialfv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions13G'
          'etMaterialfv',
      )

    @GetMapiv.GET
    def _getGetMapiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMapiv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMapiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Ge'
          'tMapiv',
      )

    @GetMapfv.GET
    def _getGetMapfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMapfv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMapfv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Ge'
          'tMapfv',
      )

    @GetMapdv.GET
    def _getGetMapdv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMapdv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLdouble *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMapdv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Ge'
          'tMapdv',
      )

    @GetLightiv.GET
    def _getGetLightiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetLightiv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetLightiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10G'
          'etLightiv',
      )

    @GetLightfv.GET
    def _getGetLightfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetLightfv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetLightfv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10G'
          'etLightfv',
      )

    @GetClipPlane.GET
    def _getGetClipPlane(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetClipPlane'.
      """
      #  reads the data member void (*)(GLenum, GLdouble *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetClipPlane
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12G'
          'etClipPlane',
      )

    @DrawPixels.GET
    def _getDrawPixels(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLsizei, GLenum, GLenum,
      const GLvoid *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::DrawPixels'.
      """
      #  reads the data member void (*)(GLsizei, GLsizei, GLenum, GLenum,
      #      const GLvoid *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::DrawPixels
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10D'
          'rawPixels',
      )

    @CopyPixels.GET
    def _getCopyPixels(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLsizei, GLsizei,
      GLenum) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::CopyPixels'.
      """
      #  reads the data member void (*)(GLint, GLint, GLsizei, GLsizei,
      #      GLenum)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::CopyPixels
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10C'
          'opyPixels',
      )

    @PixelMapusv.GET
    def _getPixelMapusv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, const GLushort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelMapusv'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, const GLushort *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelMapusv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11P'
          'ixelMapusv',
      )

    @PixelMapuiv.GET
    def _getPixelMapuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, const GLuint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelMapuiv'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, const GLuint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelMapuiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11P'
          'ixelMapuiv',
      )

    @PixelMapfv.GET
    def _getPixelMapfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelMapfv'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelMapfv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10P'
          'ixelMapfv',
      )

    @PixelTransferi.GET
    def _getPixelTransferi(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelTransferi'.
      """
      #  reads the data member void (*)(GLenum, GLint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::
      #      PixelTransferi
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions14P'
          'ixelTransferi',
      )

    @PixelTransferf.GET
    def _getPixelTransferf(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelTransferf'.
      """
      #  reads the data member void (*)(GLenum, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::
      #      PixelTransferf
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions14P'
          'ixelTransferf',
      )

    @PixelZoom.GET
    def _getPixelZoom(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelZoom'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelZoom
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Pi'
          'xelZoom',
      )

    @AlphaFunc.GET
    def _getAlphaFunc(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::AlphaFunc'.
      """
      #  reads the data member void (*)(GLenum, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::AlphaFunc
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Al'
          'phaFunc',
      )

    @EvalPoint2.GET
    def _getEvalPoint2(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalPoint2'.
      """
      #  reads the data member void (*)(GLint, GLint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalPoint2
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10E'
          'valPoint2',
      )

    @EvalMesh2.GET
    def _getEvalMesh2(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalMesh2'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalMesh2
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Ev'
          'alMesh2',
      )

    @EvalPoint1.GET
    def _getEvalPoint1(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalPoint1'.
      """
      #  reads the data member void (*)(GLint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalPoint1
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10E'
          'valPoint1',
      )

    @EvalMesh1.GET
    def _getEvalMesh1(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalMesh1'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalMesh1
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Ev'
          'alMesh1',
      )

    @EvalCoord2fv.GET
    def _getEvalCoord2fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord2fv'.
      """
      #  reads the data member void (*)(const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord2fv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12E'
          'valCoord2fv',
      )

    @EvalCoord2f.GET
    def _getEvalCoord2f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord2f'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord2f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11E'
          'valCoord2f',
      )

    @EvalCoord2dv.GET
    def _getEvalCoord2dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord2dv'.
      """
      #  reads the data member void (*)(const GLdouble *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord2dv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12E'
          'valCoord2dv',
      )

    @EvalCoord2d.GET
    def _getEvalCoord2d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord2d'.
      """
      #  reads the data member void (*)(GLdouble, GLdouble)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord2d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11E'
          'valCoord2d',
      )

    @EvalCoord1fv.GET
    def _getEvalCoord1fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord1fv'.
      """
      #  reads the data member void (*)(const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord1fv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12E'
          'valCoord1fv',
      )

    @EvalCoord1f.GET
    def _getEvalCoord1f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord1f'.
      """
      #  reads the data member void (*)(GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord1f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11E'
          'valCoord1f',
      )

    @EvalCoord1dv.GET
    def _getEvalCoord1dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord1dv'.
      """
      #  reads the data member void (*)(const GLdouble *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord1dv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12E'
          'valCoord1dv',
      )

    @EvalCoord1d.GET
    def _getEvalCoord1d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord1d'.
      """
      #  reads the data member void (*)(GLdouble)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord1d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11E'
          'valCoord1d',
      )

    @MapGrid2f.GET
    def _getMapGrid2f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLfloat, GLfloat, GLint,
      GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MapGrid2f'.
      """
      #  reads the data member void (*)(GLint, GLfloat, GLfloat, GLint,
      #      GLfloat, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MapGrid2f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Ma'
          'pGrid2f',
      )

    @MapGrid2d.GET
    def _getMapGrid2d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLdouble, GLdouble, GLint,
      GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MapGrid2d'.
      """
      #  reads the data member void (*)(GLint, GLdouble, GLdouble, GLint,
      #      GLdouble, GLdouble)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MapGrid2d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Ma'
          'pGrid2d',
      )

    @MapGrid1f.GET
    def _getMapGrid1f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MapGrid1f'.
      """
      #  reads the data member void (*)(GLint, GLfloat, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MapGrid1f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Ma'
          'pGrid1f',
      )

    @MapGrid1d.GET
    def _getMapGrid1d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MapGrid1d'.
      """
      #  reads the data member void (*)(GLint, GLdouble, GLdouble)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MapGrid1d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Ma'
          'pGrid1d',
      )

    @Map2f.GET
    def _getMap2f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLfloat, GLfloat, GLint,
      GLint, GLfloat, GLfloat, GLint, GLint, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Map2f'.
      """
      #  reads the data member void (*)(GLenum, GLfloat, GLfloat, GLint,
      #      GLint, GLfloat, GLfloat, GLint, GLint, const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Map2f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Ma'
          'p2f',
      )

    @Map2d.GET
    def _getMap2d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLdouble, GLdouble, GLint,
      GLint, GLdouble, GLdouble, GLint, GLint, const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Map2d'.
      """
      #  reads the data member void (*)(GLenum, GLdouble, GLdouble, GLint,
      #      GLint, GLdouble, GLdouble, GLint, GLint, const GLdouble *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Map2d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Ma'
          'p2d',
      )

    @Map1f.GET
    def _getMap1f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLfloat, GLfloat, GLint,
      GLint, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Map1f'.
      """
      #  reads the data member void (*)(GLenum, GLfloat, GLfloat, GLint,
      #      GLint, const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Map1f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Ma'
          'p1f',
      )

    @Map1d.GET
    def _getMap1d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLdouble, GLdouble, GLint,
      GLint, const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Map1d'.
      """
      #  reads the data member void (*)(GLenum, GLdouble, GLdouble, GLint,
      #      GLint, const GLdouble *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Map1d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Ma'
          'p1d',
      )

    @PushAttrib.GET
    def _getPushAttrib(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLbitfield)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PushAttrib'.
      """
      #  reads the data member void (*)(GLbitfield)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PushAttrib
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10P'
          'ushAttrib',
      )

    @PopAttrib.GET
    def _getPopAttrib(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)()
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PopAttrib'.
      """
      #  reads the data member void (*)()
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PopAttrib
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Po'
          'pAttrib',
      )

    @Accum.GET
    def _getAccum(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Accum'.
      """
      #  reads the data member void (*)(GLenum, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Accum
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Ac'
          'cum',
      )

    @IndexMask.GET
    def _getIndexMask(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::IndexMask'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::IndexMask
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9In'
          'dexMask',
      )

    @ClearIndex.GET
    def _getClearIndex(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ClearIndex'.
      """
      #  reads the data member void (*)(GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ClearIndex
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10C'
          'learIndex',
      )

    @ClearAccum.GET
    def _getClearAccum(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ClearAccum'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ClearAccum
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10C'
          'learAccum',
      )

    @PushName.GET
    def _getPushName(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PushName'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PushName
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Pu'
          'shName',
      )

    @PopName.GET
    def _getPopName(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)()
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PopName'.
      """
      #  reads the data member void (*)()
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PopName
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Po'
          'pName',
      )

    @PassThrough.GET
    def _getPassThrough(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PassThrough'.
      """
      #  reads the data member void (*)(GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PassThrough
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11P'
          'assThrough',
      )

    @LoadName.GET
    def _getLoadName(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LoadName'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LoadName
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Lo'
          'adName',
      )

    @InitNames.GET
    def _getInitNames(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)()
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::InitNames'.
      """
      #  reads the data member void (*)()
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::InitNames
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9In'
          'itNames',
      )

    @RenderMode.GET
    def _getRenderMode(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLint (*)(GLenum)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RenderMode'.
      """
      #  reads the data member GLint (*)(GLenum)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RenderMode
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10R'
          'enderMode',
      )

    @SelectBuffer.GET
    def _getSelectBuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::SelectBuffer'.
      """
      #  reads the data member void (*)(GLsizei, GLuint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::SelectBuffer
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12S'
          'electBuffer',
      )

    @FeedbackBuffer.GET
    def _getFeedbackBuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLenum, GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::FeedbackBuffer'.
      """
      #  reads the data member void (*)(GLsizei, GLenum, GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::
      #      FeedbackBuffer
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions14F'
          'eedbackBuffer',
      )

    @TexGeniv.GET
    def _getTexGeniv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGeniv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGeniv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Te'
          'xGeniv',
      )

    @TexGeni.GET
    def _getTexGeni(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGeni'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGeni
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Te'
          'xGeni',
      )

    @TexGenfv.GET
    def _getTexGenfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGenfv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGenfv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Te'
          'xGenfv',
      )

    @TexGenf.GET
    def _getTexGenf(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGenf'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGenf
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Te'
          'xGenf',
      )

    @TexGendv.GET
    def _getTexGendv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGendv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLdouble *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGendv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Te'
          'xGendv',
      )

    @TexGend.GET
    def _getTexGend(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGend'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLdouble)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGend
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Te'
          'xGend',
      )

    @TexEnviv.GET
    def _getTexEnviv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexEnviv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexEnviv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Te'
          'xEnviv',
      )

    @TexEnvi.GET
    def _getTexEnvi(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexEnvi'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexEnvi
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Te'
          'xEnvi',
      )

    @TexEnvfv.GET
    def _getTexEnvfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexEnvfv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexEnvfv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Te'
          'xEnvfv',
      )

    @TexEnvf.GET
    def _getTexEnvf(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexEnvf'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexEnvf
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Te'
          'xEnvf',
      )

    @ShadeModel.GET
    def _getShadeModel(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ShadeModel'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ShadeModel
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10S'
          'hadeModel',
      )

    @PolygonStipple.GET
    def _getPolygonStipple(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLubyte *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PolygonStipple'.
      """
      #  reads the data member void (*)(const GLubyte *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::
      #      PolygonStipple
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions14P'
          'olygonStipple',
      )

    @Materialiv.GET
    def _getMaterialiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Materialiv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Materialiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10M'
          'aterialiv',
      )

    @Materiali.GET
    def _getMateriali(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Materiali'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Materiali
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Ma'
          'teriali',
      )

    @Materialfv.GET
    def _getMaterialfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Materialfv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Materialfv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10M'
          'aterialfv',
      )

    @Materialf.GET
    def _getMaterialf(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Materialf'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Materialf
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Ma'
          'terialf',
      )

    @LineStipple.GET
    def _getLineStipple(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLushort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LineStipple'.
      """
      #  reads the data member void (*)(GLint, GLushort)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LineStipple
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11L'
          'ineStipple',
      )

    @LightModeliv.GET
    def _getLightModeliv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LightModeliv'.
      """
      #  reads the data member void (*)(GLenum, const GLint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LightModeliv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12L'
          'ightModeliv',
      )

    @LightModeli.GET
    def _getLightModeli(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LightModeli'.
      """
      #  reads the data member void (*)(GLenum, GLint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LightModeli
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11L'
          'ightModeli',
      )

    @LightModelfv.GET
    def _getLightModelfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LightModelfv'.
      """
      #  reads the data member void (*)(GLenum, const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LightModelfv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12L'
          'ightModelfv',
      )

    @LightModelf.GET
    def _getLightModelf(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LightModelf'.
      """
      #  reads the data member void (*)(GLenum, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LightModelf
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11L'
          'ightModelf',
      )

    @Lightiv.GET
    def _getLightiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Lightiv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Lightiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Li'
          'ghtiv',
      )

    @Lighti.GET
    def _getLighti(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Lighti'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Lighti
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Li'
          'ghti',
      )

    @Lightfv.GET
    def _getLightfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Lightfv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Lightfv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Li'
          'ghtfv',
      )

    @Lightf.GET
    def _getLightf(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Lightf'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Lightf
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Li'
          'ghtf',
      )

    @Fogiv.GET
    def _getFogiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Fogiv'.
      """
      #  reads the data member void (*)(GLenum, const GLint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Fogiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Fo'
          'giv',
      )

    @Fogi.GET
    def _getFogi(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Fogi'.
      """
      #  reads the data member void (*)(GLenum, GLint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Fogi
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions4Fo'
          'gi',
      )

    @Fogfv.GET
    def _getFogfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Fogfv'.
      """
      #  reads the data member void (*)(GLenum, const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Fogfv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Fo'
          'gfv',
      )

    @Fogf.GET
    def _getFogf(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Fogf'.
      """
      #  reads the data member void (*)(GLenum, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Fogf
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions4Fo'
          'gf',
      )

    @ColorMaterial.GET
    def _getColorMaterial(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ColorMaterial'.
      """
      #  reads the data member void (*)(GLenum, GLenum)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ColorMaterial
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions13C'
          'olorMaterial',
      )

    @ClipPlane.GET
    def _getClipPlane(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ClipPlane'.
      """
      #  reads the data member void (*)(GLenum, const GLdouble *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ClipPlane
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Cl'
          'ipPlane',
      )

    @Vertex4sv.GET
    def _getVertex4sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4sv'.
      """
      #  reads the data member void (*)(const GLshort *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4sv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Ve'
          'rtex4sv',
      )

    @Vertex4s.GET
    def _getVertex4s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLshort, GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4s'.
      """
      #  reads the data member void (*)(GLshort, GLshort, GLshort, GLshort)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4s
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Ve'
          'rtex4s',
      )

    @Vertex4iv.GET
    def _getVertex4iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4iv'.
      """
      #  reads the data member void (*)(const GLint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4iv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Ve'
          'rtex4iv',
      )

    @Vertex4i.GET
    def _getVertex4i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4i'.
      """
      #  reads the data member void (*)(GLint, GLint, GLint, GLint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4i
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Ve'
          'rtex4i',
      )

    @Vertex4fv.GET
    def _getVertex4fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4fv'.
      """
      #  reads the data member void (*)(const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4fv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Ve'
          'rtex4fv',
      )

    @Vertex4f.GET
    def _getVertex4f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4f'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Ve'
          'rtex4f',
      )

    @Vertex4dv.GET
    def _getVertex4dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4dv'.
      """
      #  reads the data member void (*)(const GLdouble *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4dv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Ve'
          'rtex4dv',
      )

    @Vertex4d.GET
    def _getVertex4d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble, GLdouble, GLdouble,
      GLdouble) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4d'.
      """
      #  reads the data member void (*)(GLdouble, GLdouble, GLdouble,
      #      GLdouble)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Ve'
          'rtex4d',
      )

    @Vertex3sv.GET
    def _getVertex3sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3sv'.
      """
      #  reads the data member void (*)(const GLshort *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3sv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Ve'
          'rtex3sv',
      )

    @Vertex3s.GET
    def _getVertex3s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3s'.
      """
      #  reads the data member void (*)(GLshort, GLshort, GLshort)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3s
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Ve'
          'rtex3s',
      )

    @Vertex3iv.GET
    def _getVertex3iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3iv'.
      """
      #  reads the data member void (*)(const GLint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3iv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Ve'
          'rtex3iv',
      )

    @Vertex3i.GET
    def _getVertex3i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3i'.
      """
      #  reads the data member void (*)(GLint, GLint, GLint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3i
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Ve'
          'rtex3i',
      )

    @Vertex3fv.GET
    def _getVertex3fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3fv'.
      """
      #  reads the data member void (*)(const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3fv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Ve'
          'rtex3fv',
      )

    @Vertex3f.GET
    def _getVertex3f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3f'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Ve'
          'rtex3f',
      )

    @Vertex3dv.GET
    def _getVertex3dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3dv'.
      """
      #  reads the data member void (*)(const GLdouble *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3dv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Ve'
          'rtex3dv',
      )

    @Vertex3d.GET
    def _getVertex3d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3d'.
      """
      #  reads the data member void (*)(GLdouble, GLdouble, GLdouble)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Ve'
          'rtex3d',
      )

    @Vertex2sv.GET
    def _getVertex2sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2sv'.
      """
      #  reads the data member void (*)(const GLshort *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2sv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Ve'
          'rtex2sv',
      )

    @Vertex2s.GET
    def _getVertex2s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2s'.
      """
      #  reads the data member void (*)(GLshort, GLshort)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2s
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Ve'
          'rtex2s',
      )

    @Vertex2iv.GET
    def _getVertex2iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2iv'.
      """
      #  reads the data member void (*)(const GLint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2iv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Ve'
          'rtex2iv',
      )

    @Vertex2i.GET
    def _getVertex2i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2i'.
      """
      #  reads the data member void (*)(GLint, GLint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2i
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Ve'
          'rtex2i',
      )

    @Vertex2fv.GET
    def _getVertex2fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2fv'.
      """
      #  reads the data member void (*)(const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2fv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Ve'
          'rtex2fv',
      )

    @Vertex2f.GET
    def _getVertex2f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2f'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Ve'
          'rtex2f',
      )

    @Vertex2dv.GET
    def _getVertex2dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2dv'.
      """
      #  reads the data member void (*)(const GLdouble *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2dv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Ve'
          'rtex2dv',
      )

    @Vertex2d.GET
    def _getVertex2d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2d'.
      """
      #  reads the data member void (*)(GLdouble, GLdouble)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Ve'
          'rtex2d',
      )

    @TexCoord4sv.GET
    def _getTexCoord4sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4sv'.
      """
      #  reads the data member void (*)(const GLshort *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4sv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11T'
          'exCoord4sv',
      )

    @TexCoord4s.GET
    def _getTexCoord4s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLshort, GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4s'.
      """
      #  reads the data member void (*)(GLshort, GLshort, GLshort, GLshort)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4s
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10T'
          'exCoord4s',
      )

    @TexCoord4iv.GET
    def _getTexCoord4iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4iv'.
      """
      #  reads the data member void (*)(const GLint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4iv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11T'
          'exCoord4iv',
      )

    @TexCoord4i.GET
    def _getTexCoord4i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4i'.
      """
      #  reads the data member void (*)(GLint, GLint, GLint, GLint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4i
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10T'
          'exCoord4i',
      )

    @TexCoord4fv.GET
    def _getTexCoord4fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4fv'.
      """
      #  reads the data member void (*)(const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4fv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11T'
          'exCoord4fv',
      )

    @TexCoord4f.GET
    def _getTexCoord4f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4f'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10T'
          'exCoord4f',
      )

    @TexCoord4dv.GET
    def _getTexCoord4dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4dv'.
      """
      #  reads the data member void (*)(const GLdouble *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4dv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11T'
          'exCoord4dv',
      )

    @TexCoord4d.GET
    def _getTexCoord4d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble, GLdouble, GLdouble,
      GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4d'.
      """
      #  reads the data member void (*)(GLdouble, GLdouble, GLdouble,
      #      GLdouble)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10T'
          'exCoord4d',
      )

    @TexCoord3sv.GET
    def _getTexCoord3sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3sv'.
      """
      #  reads the data member void (*)(const GLshort *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3sv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11T'
          'exCoord3sv',
      )

    @TexCoord3s.GET
    def _getTexCoord3s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3s'.
      """
      #  reads the data member void (*)(GLshort, GLshort, GLshort)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3s
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10T'
          'exCoord3s',
      )

    @TexCoord3iv.GET
    def _getTexCoord3iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3iv'.
      """
      #  reads the data member void (*)(const GLint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3iv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11T'
          'exCoord3iv',
      )

    @TexCoord3i.GET
    def _getTexCoord3i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3i'.
      """
      #  reads the data member void (*)(GLint, GLint, GLint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3i
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10T'
          'exCoord3i',
      )

    @TexCoord3fv.GET
    def _getTexCoord3fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3fv'.
      """
      #  reads the data member void (*)(const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3fv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11T'
          'exCoord3fv',
      )

    @TexCoord3f.GET
    def _getTexCoord3f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3f'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10T'
          'exCoord3f',
      )

    @TexCoord3dv.GET
    def _getTexCoord3dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3dv'.
      """
      #  reads the data member void (*)(const GLdouble *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3dv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11T'
          'exCoord3dv',
      )

    @TexCoord3d.GET
    def _getTexCoord3d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3d'.
      """
      #  reads the data member void (*)(GLdouble, GLdouble, GLdouble)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10T'
          'exCoord3d',
      )

    @TexCoord2sv.GET
    def _getTexCoord2sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2sv'.
      """
      #  reads the data member void (*)(const GLshort *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2sv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11T'
          'exCoord2sv',
      )

    @TexCoord2s.GET
    def _getTexCoord2s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2s'.
      """
      #  reads the data member void (*)(GLshort, GLshort)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2s
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10T'
          'exCoord2s',
      )

    @TexCoord2iv.GET
    def _getTexCoord2iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2iv'.
      """
      #  reads the data member void (*)(const GLint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2iv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11T'
          'exCoord2iv',
      )

    @TexCoord2i.GET
    def _getTexCoord2i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2i'.
      """
      #  reads the data member void (*)(GLint, GLint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2i
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10T'
          'exCoord2i',
      )

    @TexCoord2fv.GET
    def _getTexCoord2fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2fv'.
      """
      #  reads the data member void (*)(const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2fv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11T'
          'exCoord2fv',
      )

    @TexCoord2f.GET
    def _getTexCoord2f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2f'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10T'
          'exCoord2f',
      )

    @TexCoord2dv.GET
    def _getTexCoord2dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2dv'.
      """
      #  reads the data member void (*)(const GLdouble *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2dv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11T'
          'exCoord2dv',
      )

    @TexCoord2d.GET
    def _getTexCoord2d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2d'.
      """
      #  reads the data member void (*)(GLdouble, GLdouble)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10T'
          'exCoord2d',
      )

    @TexCoord1sv.GET
    def _getTexCoord1sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1sv'.
      """
      #  reads the data member void (*)(const GLshort *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1sv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11T'
          'exCoord1sv',
      )

    @TexCoord1s.GET
    def _getTexCoord1s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1s'.
      """
      #  reads the data member void (*)(GLshort)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1s
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10T'
          'exCoord1s',
      )

    @TexCoord1iv.GET
    def _getTexCoord1iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1iv'.
      """
      #  reads the data member void (*)(const GLint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1iv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11T'
          'exCoord1iv',
      )

    @TexCoord1i.GET
    def _getTexCoord1i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1i'.
      """
      #  reads the data member void (*)(GLint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1i
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10T'
          'exCoord1i',
      )

    @TexCoord1fv.GET
    def _getTexCoord1fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1fv'.
      """
      #  reads the data member void (*)(const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1fv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11T'
          'exCoord1fv',
      )

    @TexCoord1f.GET
    def _getTexCoord1f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1f'.
      """
      #  reads the data member void (*)(GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10T'
          'exCoord1f',
      )

    @TexCoord1dv.GET
    def _getTexCoord1dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1dv'.
      """
      #  reads the data member void (*)(const GLdouble *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1dv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11T'
          'exCoord1dv',
      )

    @TexCoord1d.GET
    def _getTexCoord1d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1d'.
      """
      #  reads the data member void (*)(GLdouble)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10T'
          'exCoord1d',
      )

    @Rectsv.GET
    def _getRectsv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLshort *, const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectsv'.
      """
      #  reads the data member void (*)(const GLshort *, const GLshort *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectsv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Re'
          'ctsv',
      )

    @Rects.GET
    def _getRects(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLshort, GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rects'.
      """
      #  reads the data member void (*)(GLshort, GLshort, GLshort, GLshort)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rects
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Re'
          'cts',
      )

    @Rectiv.GET
    def _getRectiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLint *, const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectiv'.
      """
      #  reads the data member void (*)(const GLint *, const GLint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Re'
          'ctiv',
      )

    @Recti.GET
    def _getRecti(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Recti'.
      """
      #  reads the data member void (*)(GLint, GLint, GLint, GLint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Recti
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Re'
          'cti',
      )

    @Rectfv.GET
    def _getRectfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLfloat *, const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectfv'.
      """
      #  reads the data member void (*)(const GLfloat *, const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectfv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Re'
          'ctfv',
      )

    @Rectf.GET
    def _getRectf(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectf'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectf
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Re'
          'ctf',
      )

    @Rectdv.GET
    def _getRectdv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLdouble *, const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectdv'.
      """
      #  reads the data member void (*)(const GLdouble *, const GLdouble *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectdv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Re'
          'ctdv',
      )

    @Rectd.GET
    def _getRectd(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble, GLdouble, GLdouble,
      GLdouble) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectd'.
      """
      #  reads the data member void (*)(GLdouble, GLdouble, GLdouble,
      #      GLdouble)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectd
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Re'
          'ctd',
      )

    @RasterPos4sv.GET
    def _getRasterPos4sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4sv'.
      """
      #  reads the data member void (*)(const GLshort *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4sv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12R'
          'asterPos4sv',
      )

    @RasterPos4s.GET
    def _getRasterPos4s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLshort, GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4s'.
      """
      #  reads the data member void (*)(GLshort, GLshort, GLshort, GLshort)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4s
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11R'
          'asterPos4s',
      )

    @RasterPos4iv.GET
    def _getRasterPos4iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4iv'.
      """
      #  reads the data member void (*)(const GLint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4iv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12R'
          'asterPos4iv',
      )

    @RasterPos4i.GET
    def _getRasterPos4i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4i'.
      """
      #  reads the data member void (*)(GLint, GLint, GLint, GLint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4i
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11R'
          'asterPos4i',
      )

    @RasterPos4fv.GET
    def _getRasterPos4fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4fv'.
      """
      #  reads the data member void (*)(const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4fv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12R'
          'asterPos4fv',
      )

    @RasterPos4f.GET
    def _getRasterPos4f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4f'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11R'
          'asterPos4f',
      )

    @RasterPos4dv.GET
    def _getRasterPos4dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4dv'.
      """
      #  reads the data member void (*)(const GLdouble *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4dv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12R'
          'asterPos4dv',
      )

    @RasterPos4d.GET
    def _getRasterPos4d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble, GLdouble, GLdouble,
      GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4d'.
      """
      #  reads the data member void (*)(GLdouble, GLdouble, GLdouble,
      #      GLdouble)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11R'
          'asterPos4d',
      )

    @RasterPos3sv.GET
    def _getRasterPos3sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3sv'.
      """
      #  reads the data member void (*)(const GLshort *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3sv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12R'
          'asterPos3sv',
      )

    @RasterPos3s.GET
    def _getRasterPos3s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3s'.
      """
      #  reads the data member void (*)(GLshort, GLshort, GLshort)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3s
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11R'
          'asterPos3s',
      )

    @RasterPos3iv.GET
    def _getRasterPos3iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3iv'.
      """
      #  reads the data member void (*)(const GLint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3iv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12R'
          'asterPos3iv',
      )

    @RasterPos3i.GET
    def _getRasterPos3i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3i'.
      """
      #  reads the data member void (*)(GLint, GLint, GLint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3i
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11R'
          'asterPos3i',
      )

    @RasterPos3fv.GET
    def _getRasterPos3fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3fv'.
      """
      #  reads the data member void (*)(const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3fv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12R'
          'asterPos3fv',
      )

    @RasterPos3f.GET
    def _getRasterPos3f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3f'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11R'
          'asterPos3f',
      )

    @RasterPos3dv.GET
    def _getRasterPos3dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3dv'.
      """
      #  reads the data member void (*)(const GLdouble *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3dv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12R'
          'asterPos3dv',
      )

    @RasterPos3d.GET
    def _getRasterPos3d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3d'.
      """
      #  reads the data member void (*)(GLdouble, GLdouble, GLdouble)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11R'
          'asterPos3d',
      )

    @RasterPos2sv.GET
    def _getRasterPos2sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2sv'.
      """
      #  reads the data member void (*)(const GLshort *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2sv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12R'
          'asterPos2sv',
      )

    @RasterPos2s.GET
    def _getRasterPos2s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2s'.
      """
      #  reads the data member void (*)(GLshort, GLshort)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2s
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11R'
          'asterPos2s',
      )

    @RasterPos2iv.GET
    def _getRasterPos2iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2iv'.
      """
      #  reads the data member void (*)(const GLint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2iv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12R'
          'asterPos2iv',
      )

    @RasterPos2i.GET
    def _getRasterPos2i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2i'.
      """
      #  reads the data member void (*)(GLint, GLint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2i
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11R'
          'asterPos2i',
      )

    @RasterPos2fv.GET
    def _getRasterPos2fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2fv'.
      """
      #  reads the data member void (*)(const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2fv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12R'
          'asterPos2fv',
      )

    @RasterPos2f.GET
    def _getRasterPos2f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2f'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11R'
          'asterPos2f',
      )

    @RasterPos2dv.GET
    def _getRasterPos2dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2dv'.
      """
      #  reads the data member void (*)(const GLdouble *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2dv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12R'
          'asterPos2dv',
      )

    @RasterPos2d.GET
    def _getRasterPos2d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2d'.
      """
      #  reads the data member void (*)(GLdouble, GLdouble)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11R'
          'asterPos2d',
      )

    @Normal3sv.GET
    def _getNormal3sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3sv'.
      """
      #  reads the data member void (*)(const GLshort *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3sv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9No'
          'rmal3sv',
      )

    @Normal3s.GET
    def _getNormal3s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3s'.
      """
      #  reads the data member void (*)(GLshort, GLshort, GLshort)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3s
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8No'
          'rmal3s',
      )

    @Normal3iv.GET
    def _getNormal3iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3iv'.
      """
      #  reads the data member void (*)(const GLint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3iv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9No'
          'rmal3iv',
      )

    @Normal3i.GET
    def _getNormal3i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3i'.
      """
      #  reads the data member void (*)(GLint, GLint, GLint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3i
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8No'
          'rmal3i',
      )

    @Normal3fv.GET
    def _getNormal3fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3fv'.
      """
      #  reads the data member void (*)(const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3fv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9No'
          'rmal3fv',
      )

    @Normal3f.GET
    def _getNormal3f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3f'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8No'
          'rmal3f',
      )

    @Normal3dv.GET
    def _getNormal3dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3dv'.
      """
      #  reads the data member void (*)(const GLdouble *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3dv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9No'
          'rmal3dv',
      )

    @Normal3d.GET
    def _getNormal3d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3d'.
      """
      #  reads the data member void (*)(GLdouble, GLdouble, GLdouble)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8No'
          'rmal3d',
      )

    @Normal3bv.GET
    def _getNormal3bv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLbyte *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3bv'.
      """
      #  reads the data member void (*)(const GLbyte *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3bv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9No'
          'rmal3bv',
      )

    @Normal3b.GET
    def _getNormal3b(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLbyte, GLbyte, GLbyte)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3b'.
      """
      #  reads the data member void (*)(GLbyte, GLbyte, GLbyte)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3b
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8No'
          'rmal3b',
      )

    @Indexsv.GET
    def _getIndexsv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexsv'.
      """
      #  reads the data member void (*)(const GLshort *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexsv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7In'
          'dexsv',
      )

    @Indexs.GET
    def _getIndexs(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexs'.
      """
      #  reads the data member void (*)(GLshort)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexs
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6In'
          'dexs',
      )

    @Indexiv.GET
    def _getIndexiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexiv'.
      """
      #  reads the data member void (*)(const GLint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7In'
          'dexiv',
      )

    @Indexi.GET
    def _getIndexi(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexi'.
      """
      #  reads the data member void (*)(GLint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexi
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6In'
          'dexi',
      )

    @Indexfv.GET
    def _getIndexfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexfv'.
      """
      #  reads the data member void (*)(const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexfv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7In'
          'dexfv',
      )

    @Indexf.GET
    def _getIndexf(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexf'.
      """
      #  reads the data member void (*)(GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexf
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6In'
          'dexf',
      )

    @Indexdv.GET
    def _getIndexdv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexdv'.
      """
      #  reads the data member void (*)(const GLdouble *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexdv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7In'
          'dexdv',
      )

    @Indexd.GET
    def _getIndexd(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexd'.
      """
      #  reads the data member void (*)(GLdouble)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexd
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6In'
          'dexd',
      )

    @End.GET
    def _getEnd(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)()
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::End'.
      """
      #  reads the data member void (*)()
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::End
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions3En'
          'd',
      )

    @EdgeFlagv.GET
    def _getEdgeFlagv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLboolean *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EdgeFlagv'.
      """
      #  reads the data member void (*)(const GLboolean *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EdgeFlagv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Ed'
          'geFlagv',
      )

    @EdgeFlag.GET
    def _getEdgeFlag(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLboolean)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EdgeFlag'.
      """
      #  reads the data member void (*)(GLboolean)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EdgeFlag
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Ed'
          'geFlag',
      )

    @Color4usv.GET
    def _getColor4usv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLushort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4usv'.
      """
      #  reads the data member void (*)(const GLushort *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4usv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Co'
          'lor4usv',
      )

    @Color4us.GET
    def _getColor4us(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLushort, GLushort, GLushort,
      GLushort) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4us'.
      """
      #  reads the data member void (*)(GLushort, GLushort, GLushort,
      #      GLushort)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4us
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Co'
          'lor4us',
      )

    @Color4uiv.GET
    def _getColor4uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLuint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4uiv'.
      """
      #  reads the data member void (*)(const GLuint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4uiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Co'
          'lor4uiv',
      )

    @Color4ui.GET
    def _getColor4ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLuint, GLuint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4ui'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLuint, GLuint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4ui
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Co'
          'lor4ui',
      )

    @Color4ubv.GET
    def _getColor4ubv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLubyte *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4ubv'.
      """
      #  reads the data member void (*)(const GLubyte *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4ubv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Co'
          'lor4ubv',
      )

    @Color4ub.GET
    def _getColor4ub(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLubyte, GLubyte, GLubyte, GLubyte)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4ub'.
      """
      #  reads the data member void (*)(GLubyte, GLubyte, GLubyte, GLubyte)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4ub
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Co'
          'lor4ub',
      )

    @Color4sv.GET
    def _getColor4sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4sv'.
      """
      #  reads the data member void (*)(const GLshort *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4sv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Co'
          'lor4sv',
      )

    @Color4s.GET
    def _getColor4s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLshort, GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4s'.
      """
      #  reads the data member void (*)(GLshort, GLshort, GLshort, GLshort)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4s
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Co'
          'lor4s',
      )

    @Color4iv.GET
    def _getColor4iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4iv'.
      """
      #  reads the data member void (*)(const GLint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4iv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Co'
          'lor4iv',
      )

    @Color4i.GET
    def _getColor4i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4i'.
      """
      #  reads the data member void (*)(GLint, GLint, GLint, GLint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4i
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Co'
          'lor4i',
      )

    @Color4fv.GET
    def _getColor4fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4fv'.
      """
      #  reads the data member void (*)(const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4fv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Co'
          'lor4fv',
      )

    @Color4f.GET
    def _getColor4f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4f'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Co'
          'lor4f',
      )

    @Color4dv.GET
    def _getColor4dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4dv'.
      """
      #  reads the data member void (*)(const GLdouble *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4dv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Co'
          'lor4dv',
      )

    @Color4d.GET
    def _getColor4d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble, GLdouble, GLdouble,
      GLdouble) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4d'.
      """
      #  reads the data member void (*)(GLdouble, GLdouble, GLdouble,
      #      GLdouble)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Co'
          'lor4d',
      )

    @Color4bv.GET
    def _getColor4bv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLbyte *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4bv'.
      """
      #  reads the data member void (*)(const GLbyte *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4bv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Co'
          'lor4bv',
      )

    @Color4b.GET
    def _getColor4b(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLbyte, GLbyte, GLbyte, GLbyte)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4b'.
      """
      #  reads the data member void (*)(GLbyte, GLbyte, GLbyte, GLbyte)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4b
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Co'
          'lor4b',
      )

    @Color3usv.GET
    def _getColor3usv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLushort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3usv'.
      """
      #  reads the data member void (*)(const GLushort *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3usv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Co'
          'lor3usv',
      )

    @Color3us.GET
    def _getColor3us(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLushort, GLushort, GLushort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3us'.
      """
      #  reads the data member void (*)(GLushort, GLushort, GLushort)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3us
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Co'
          'lor3us',
      )

    @Color3uiv.GET
    def _getColor3uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLuint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3uiv'.
      """
      #  reads the data member void (*)(const GLuint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3uiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Co'
          'lor3uiv',
      )

    @Color3ui.GET
    def _getColor3ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3ui'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLuint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3ui
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Co'
          'lor3ui',
      )

    @Color3ubv.GET
    def _getColor3ubv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLubyte *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3ubv'.
      """
      #  reads the data member void (*)(const GLubyte *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3ubv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Co'
          'lor3ubv',
      )

    @Color3ub.GET
    def _getColor3ub(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLubyte, GLubyte, GLubyte)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3ub'.
      """
      #  reads the data member void (*)(GLubyte, GLubyte, GLubyte)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3ub
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Co'
          'lor3ub',
      )

    @Color3sv.GET
    def _getColor3sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLshort *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3sv'.
      """
      #  reads the data member void (*)(const GLshort *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3sv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Co'
          'lor3sv',
      )

    @Color3s.GET
    def _getColor3s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3s'.
      """
      #  reads the data member void (*)(GLshort, GLshort, GLshort)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3s
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Co'
          'lor3s',
      )

    @Color3iv.GET
    def _getColor3iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLint *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3iv'.
      """
      #  reads the data member void (*)(const GLint *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3iv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Co'
          'lor3iv',
      )

    @Color3i.GET
    def _getColor3i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3i'.
      """
      #  reads the data member void (*)(GLint, GLint, GLint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3i
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Co'
          'lor3i',
      )

    @Color3fv.GET
    def _getColor3fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLfloat *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3fv'.
      """
      #  reads the data member void (*)(const GLfloat *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3fv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Co'
          'lor3fv',
      )

    @Color3f.GET
    def _getColor3f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3f'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat, GLfloat)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Co'
          'lor3f',
      )

    @Color3dv.GET
    def _getColor3dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLdouble *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3dv'.
      """
      #  reads the data member void (*)(const GLdouble *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3dv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Co'
          'lor3dv',
      )

    @Color3d.GET
    def _getColor3d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3d'.
      """
      #  reads the data member void (*)(GLdouble, GLdouble, GLdouble)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Co'
          'lor3d',
      )

    @Color3bv.GET
    def _getColor3bv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLbyte *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3bv'.
      """
      #  reads the data member void (*)(const GLbyte *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3bv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Co'
          'lor3bv',
      )

    @Color3b.GET
    def _getColor3b(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLbyte, GLbyte, GLbyte)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3b'.
      """
      #  reads the data member void (*)(GLbyte, GLbyte, GLbyte)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3b
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Co'
          'lor3b',
      )

    @Bitmap.GET
    def _getBitmap(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLsizei, GLfloat, GLfloat,
      GLfloat, GLfloat, const GLubyte *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Bitmap'.
      """
      #  reads the data member void (*)(GLsizei, GLsizei, GLfloat, GLfloat,
      #      GLfloat, GLfloat, const GLubyte *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Bitmap
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Bi'
          'tmap',
      )

    @Begin.GET
    def _getBegin(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Begin'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Begin
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Be'
          'gin',
      )

    @ListBase.GET
    def _getListBase(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ListBase'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ListBase
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Li'
          'stBase',
      )

    @GenLists.GET
    def _getGenLists(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLuint (*)(GLsizei)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GenLists'.
      """
      #  reads the data member GLuint (*)(GLsizei)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GenLists
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Ge'
          'nLists',
      )

    @DeleteLists.GET
    def _getDeleteLists(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::DeleteLists'.
      """
      #  reads the data member void (*)(GLuint, GLsizei)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::DeleteLists
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11D'
          'eleteLists',
      )

    @CallLists.GET
    def _getCallLists(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLenum, const GLvoid *)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::CallLists'.
      """
      #  reads the data member void (*)(GLsizei, GLenum, const GLvoid *)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::CallLists
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Ca'
          'llLists',
      )

    @CallList.GET
    def _getCallList(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::CallList'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::CallList
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Ca'
          'llList',
      )

    @EndList.GET
    def _getEndList(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)()
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EndList'.
      """
      #  reads the data member void (*)()
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EndList
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7En'
          'dList',
      )

    @NewList.GET
    def _getNewList(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum)
      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::NewList'.
      """
      #  reads the data member void (*)(GLuint, GLenum)
      #      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::NewList
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Ne'
          'wList',
      )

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
          QOpenGLFunctions_1_0_DeprecatedBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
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
          QOpenGLFunctions_1_0_DeprecatedBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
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
    return QOpenGLVersionFunctionsBackend.Version(Rituals.callFrom(
        'QtOpenGL',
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
        QOpenGLFunctions_1_0_DeprecatedBackend, lambda: Rituals.callFrom(
            'QtOpenGL',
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

  def init(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_0_DeprecatedBackend::init()': asks
    the context of the backend for the address of each function of OpenGL 1.0
    the backend holds, those only the compatibility profile has, by its name,
    and keeps it in the backend, as Qt's constructor does. Written by hand,
    on the hand ritual 'ritual_cute_functions_1_0_deprecated_backend_init', a
    copy of Qt's lines: Qt's library has no name for the function.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_0_deprecatedbackend.html

    Raises
    ------

    RuntimeError
      The backend has no context: Qt would read through a null address.
    """
    #  void QOpenGLFunctions_1_0_DeprecatedBackend::init()
    ritual = 'ritual_cute_functions_1_0_deprecated_backend_init'
    if not self.uglySide.call(ritual):
      infoSpec = """The backend has no context, which
      QOpenGLFunctions_1_0_DeprecatedBackend.init asks for the functions of
      OpenGL."""
      raise RuntimeError(' '.join(infoSpec.split()))
