"""
QOpenGLFunctions_2_0_CoreBackend binding of the Qt C++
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


class QOpenGLFunctions_2_0_CoreBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_2_0_CoreBackend: a plain Python
  object standing in front of one C++ QOpenGLFunctions_2_0_CoreBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_2_0_CoreBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_2_0_CoreBackend around as a copy, so every C++
  QOpenGLFunctions_2_0_CoreBackend behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_2_0_CoreBackend that has a ritual
  and that Python can call so far, 2 names in all: 'versionStatus', 'init'.
  It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QOpenGLFunctions_2_0_CoreBackend::~QOpenGLFunctions_2_0_CoreBackend()':
    the destructor: Python removes its C++ QOpenGLFunctions_2_0_CoreBackend
    by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on
  'QOpenGLFunctions_2_0_CoreBackend::init()', which Qt's library has no name
  for (the constructor from a QOpenGLContext, whose lines in Qt's header call
  it).

  What to expect
  --------------

  - The C++ QOpenGLFunctions_2_0_CoreBackend is created at the first use, not
    by 'QOpenGLFunctions_2_0_CoreBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_2_0_CoreBackend back gives a copy
    the ritual made for Python, in a new cute
    QOpenGLFunctions_2_0_CoreBackend.
  - Qt's 'init', which Qt's library has no name for, is written by hand, on a
    hand ritual copying Qt's lines: 'backend.init()' asks the context of the
    backend for its functions of OpenGL again, and raises 'RuntimeError'
    where the backend has no context.
  """

  #  The classes Qt writes inside QOpenGLFunctions_2_0_CoreBackend, each a
  #  class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_2_0_CoreBackend::Functions: a
    plain Python object standing in front of one C++
    QOpenGLFunctions_2_0_CoreBackend::Functions.

    C++ hands a QOpenGLFunctions_2_0_CoreBackend::Functions around as a copy,
    so every C++ QOpenGLFunctions_2_0_CoreBackend::Functions behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_2_0_CoreBackend::Functions yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QOpenGLFunctions_2_0_CoreBackend::Functions that Python can read are
    attributes, 93 in all: 'VertexAttribPointer', 'ValidateProgram',
    'UniformMatrix4fv', 'UniformMatrix3fv', 'UniformMatrix2fv', 'Uniform4iv',
    'Uniform3iv', 'Uniform2iv', 'Uniform1iv', 'Uniform4fv', 'Uniform3fv',
    'Uniform2fv', 'Uniform1fv', 'Uniform4i', 'Uniform3i', 'Uniform2i',
    'Uniform1i', 'Uniform4f', 'Uniform3f', 'Uniform2f', 'Uniform1f',
    'UseProgram', 'ShaderSource', 'LinkProgram', 'IsShader', 'IsProgram',
    'GetVertexAttribPointerv', 'GetVertexAttribiv', 'GetVertexAttribfv',
    'GetVertexAttribdv', 'GetUniformiv', 'GetUniformfv',
    'GetUniformLocation', 'GetShaderSource', 'GetShaderInfoLog',
    'GetShaderiv', 'GetProgramInfoLog', 'GetProgramiv', 'GetAttribLocation',
    'GetAttachedShaders', 'GetActiveUniform', 'GetActiveAttrib',
    'EnableVertexAttribArray', 'DisableVertexAttribArray', 'DetachShader',
    'DeleteShader', 'DeleteProgram', 'CreateShader', 'CreateProgram',
    'CompileShader', 'BindAttribLocation', 'AttachShader',
    'StencilMaskSeparate', 'StencilFuncSeparate', 'StencilOpSeparate',
    'DrawBuffers', 'BlendEquationSeparate', 'VertexAttrib4usv',
    'VertexAttrib4uiv', 'VertexAttrib4ubv', 'VertexAttrib4sv',
    'VertexAttrib4s', 'VertexAttrib4iv', 'VertexAttrib4fv', 'VertexAttrib4f',
    'VertexAttrib4dv', 'VertexAttrib4d', 'VertexAttrib4bv',
    'VertexAttrib4Nusv', 'VertexAttrib4Nuiv', 'VertexAttrib4Nubv',
    'VertexAttrib4Nub', 'VertexAttrib4Nsv', 'VertexAttrib4Niv',
    'VertexAttrib4Nbv', 'VertexAttrib3sv', 'VertexAttrib3s',
    'VertexAttrib3fv', 'VertexAttrib3f', 'VertexAttrib3dv', 'VertexAttrib3d',
    'VertexAttrib2sv', 'VertexAttrib2s', 'VertexAttrib2fv', 'VertexAttrib2f',
    'VertexAttrib2dv', 'VertexAttrib2d', 'VertexAttrib1sv', 'VertexAttrib1s',
    'VertexAttrib1fv', 'VertexAttrib1f', 'VertexAttrib1dv', 'VertexAttrib1d';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_2_0_CoreBackend::Functions::~Functions()': the
      destructor: Python removes its C++
      QOpenGLFunctions_2_0_CoreBackend::Functions by it, and has no other use
      for it.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLenum, GLboolean,
      GLsizei, const GLvoid *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttribPointer': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::ValidateProgram': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::UniformMatrix4fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::UniformMatrix3fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::UniformMatrix2fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform4iv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform3iv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform2iv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform1iv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform4fv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform3fv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform2fv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform1fv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLint, GLint,
      GLint) QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform4i': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLint, GLint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform3i': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform2i': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform1i': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLfloat, GLfloat, GLfloat,
      GLfloat) QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform4f': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform3f': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLfloat, GLfloat)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform2f': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLfloat)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform1f': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::UseProgram': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, const GLchar
      *const *, const GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::ShaderSource': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::LinkProgram': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::IsShader': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::IsProgram': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLvoid **)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetVertexAttribPointerv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetVertexAttribiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetVertexAttribfv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLdouble *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetVertexAttribdv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetUniformiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetUniformfv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLint (*)(GLuint, const GLchar *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetUniformLocation': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, GLsizei *,
      GLchar *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetShaderSource': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, GLsizei *,
      GLchar *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetShaderInfoLog': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetShaderiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, GLsizei *,
      GLchar *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetProgramInfoLog': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetProgramiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLint (*)(GLuint, const GLchar *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetAttribLocation': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, GLsizei *,
      GLuint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetAttachedShaders': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLsizei, GLsizei
      *, GLint *, GLenum *, GLchar *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetActiveUniform': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLsizei, GLsizei
      *, GLint *, GLenum *, GLchar *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetActiveAttrib': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::EnableVertexAttribArray':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::DisableVertexAttribArray':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::DetachShader': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::DeleteShader': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::DeleteProgram': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLuint (*)(GLenum)
      QOpenGLFunctions_2_0_CoreBackend::Functions::CreateShader': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLuint (*)()
      QOpenGLFunctions_2_0_CoreBackend::Functions::CreateProgram': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::CompileShader': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, const GLchar *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::BindAttribLocation': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::AttachShader': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::StencilMaskSeparate': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint, GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::StencilFuncSeparate': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum, GLenum)
      QOpenGLFunctions_2_0_CoreBackend::Functions::StencilOpSeparate': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, const GLenum *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::DrawBuffers': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum)
      QOpenGLFunctions_2_0_CoreBackend::Functions::BlendEquationSeparate': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLushort *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4usv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLubyte *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4ubv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4sv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLshort, GLshort,
      GLshort, GLshort)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4s': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4iv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLfloat, GLfloat,
      GLfloat, GLfloat)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4dv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLdouble, GLdouble,
      GLdouble, GLdouble)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLbyte *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4bv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLushort *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nusv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nuiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLubyte *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nubv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLubyte, GLubyte,
      GLubyte, GLubyte)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nub': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nsv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Niv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLbyte *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nbv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3sv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLshort, GLshort,
      GLshort) QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3s':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLfloat, GLfloat,
      GLfloat) QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3f':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3dv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLdouble, GLdouble,
      GLdouble) QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3d':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2sv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLshort, GLshort)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2s': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLfloat, GLfloat)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2dv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLdouble, GLdouble)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1sv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLshort)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1s': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLfloat)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1dv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLdouble)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1d': a data
      member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_2_0_CoreBackend::Functions is created at the
      first use, not by 'QOpenGLFunctions_2_0_CoreBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_2_0_CoreBackend::Functions back
      gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_2_0_CoreBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_2_0_CoreBackend::Functions'

    #  Qt's '~QOpenGLFunctions_2_0_CoreBackend::Functions()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QOpenGLFunctions_2_0_CoreBackend::Functions behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN32QOpenGLFunctions_2_0_CoreBackend9FunctionsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QOpenGLFunctions_2_0_CoreBackend::Functions,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    VertexAttribPointer = Field()
    ValidateProgram = Field()
    UniformMatrix4fv = Field()
    UniformMatrix3fv = Field()
    UniformMatrix2fv = Field()
    Uniform4iv = Field()
    Uniform3iv = Field()
    Uniform2iv = Field()
    Uniform1iv = Field()
    Uniform4fv = Field()
    Uniform3fv = Field()
    Uniform2fv = Field()
    Uniform1fv = Field()
    Uniform4i = Field()
    Uniform3i = Field()
    Uniform2i = Field()
    Uniform1i = Field()
    Uniform4f = Field()
    Uniform3f = Field()
    Uniform2f = Field()
    Uniform1f = Field()
    UseProgram = Field()
    ShaderSource = Field()
    LinkProgram = Field()
    IsShader = Field()
    IsProgram = Field()
    GetVertexAttribPointerv = Field()
    GetVertexAttribiv = Field()
    GetVertexAttribfv = Field()
    GetVertexAttribdv = Field()
    GetUniformiv = Field()
    GetUniformfv = Field()
    GetUniformLocation = Field()
    GetShaderSource = Field()
    GetShaderInfoLog = Field()
    GetShaderiv = Field()
    GetProgramInfoLog = Field()
    GetProgramiv = Field()
    GetAttribLocation = Field()
    GetAttachedShaders = Field()
    GetActiveUniform = Field()
    GetActiveAttrib = Field()
    EnableVertexAttribArray = Field()
    DisableVertexAttribArray = Field()
    DetachShader = Field()
    DeleteShader = Field()
    DeleteProgram = Field()
    CreateShader = Field()
    CreateProgram = Field()
    CompileShader = Field()
    BindAttribLocation = Field()
    AttachShader = Field()
    StencilMaskSeparate = Field()
    StencilFuncSeparate = Field()
    StencilOpSeparate = Field()
    DrawBuffers = Field()
    BlendEquationSeparate = Field()
    VertexAttrib4usv = Field()
    VertexAttrib4uiv = Field()
    VertexAttrib4ubv = Field()
    VertexAttrib4sv = Field()
    VertexAttrib4s = Field()
    VertexAttrib4iv = Field()
    VertexAttrib4fv = Field()
    VertexAttrib4f = Field()
    VertexAttrib4dv = Field()
    VertexAttrib4d = Field()
    VertexAttrib4bv = Field()
    VertexAttrib4Nusv = Field()
    VertexAttrib4Nuiv = Field()
    VertexAttrib4Nubv = Field()
    VertexAttrib4Nub = Field()
    VertexAttrib4Nsv = Field()
    VertexAttrib4Niv = Field()
    VertexAttrib4Nbv = Field()
    VertexAttrib3sv = Field()
    VertexAttrib3s = Field()
    VertexAttrib3fv = Field()
    VertexAttrib3f = Field()
    VertexAttrib3dv = Field()
    VertexAttrib3d = Field()
    VertexAttrib2sv = Field()
    VertexAttrib2s = Field()
    VertexAttrib2fv = Field()
    VertexAttrib2f = Field()
    VertexAttrib2dv = Field()
    VertexAttrib2d = Field()
    VertexAttrib1sv = Field()
    VertexAttrib1s = Field()
    VertexAttrib1fv = Field()
    VertexAttrib1f = Field()
    VertexAttrib1dv = Field()
    VertexAttrib1d = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @VertexAttribPointer.GET
    def _getVertexAttribPointer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLenum, GLboolean,
      GLsizei, const GLvoid *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttribPointer'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLenum, GLboolean,
      #      GLsizei, const GLvoid *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttribPointer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions19VertexA'
          'ttribPointer',
      )

    @ValidateProgram.GET
    def _getValidateProgram(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::ValidateProgram'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::ValidateProgram
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15Validat'
          'eProgram',
      )

    @UniformMatrix4fv.GET
    def _getUniformMatrix4fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::UniformMatrix4fv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, GLboolean, const
      #      GLfloat *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::UniformMatrix4fv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions16Uniform'
          'Matrix4fv',
      )

    @UniformMatrix3fv.GET
    def _getUniformMatrix3fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::UniformMatrix3fv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, GLboolean, const
      #      GLfloat *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::UniformMatrix3fv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions16Uniform'
          'Matrix3fv',
      )

    @UniformMatrix2fv.GET
    def _getUniformMatrix2fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::UniformMatrix2fv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, GLboolean, const
      #      GLfloat *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::UniformMatrix2fv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions16Uniform'
          'Matrix2fv',
      )

    @Uniform4iv.GET
    def _getUniform4iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform4iv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLint *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform4iv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions10Uniform'
          '4iv',
      )

    @Uniform3iv.GET
    def _getUniform3iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform3iv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLint *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform3iv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions10Uniform'
          '3iv',
      )

    @Uniform2iv.GET
    def _getUniform2iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform2iv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLint *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform2iv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions10Uniform'
          '2iv',
      )

    @Uniform1iv.GET
    def _getUniform1iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform1iv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLint *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform1iv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions10Uniform'
          '1iv',
      )

    @Uniform4fv.GET
    def _getUniform4fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform4fv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLfloat *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform4fv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions10Uniform'
          '4fv',
      )

    @Uniform3fv.GET
    def _getUniform3fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform3fv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLfloat *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform3fv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions10Uniform'
          '3fv',
      )

    @Uniform2fv.GET
    def _getUniform2fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform2fv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLfloat *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform2fv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions10Uniform'
          '2fv',
      )

    @Uniform1fv.GET
    def _getUniform1fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform1fv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLfloat *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform1fv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions10Uniform'
          '1fv',
      )

    @Uniform4i.GET
    def _getUniform4i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLint, GLint, GLint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform4i'.
      """
      #  reads the data member void (*)(GLint, GLint, GLint, GLint, GLint)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform4i
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions9Uniform4'
          'i',
      )

    @Uniform3i.GET
    def _getUniform3i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLint, GLint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform3i'.
      """
      #  reads the data member void (*)(GLint, GLint, GLint, GLint)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform3i
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions9Uniform3'
          'i',
      )

    @Uniform2i.GET
    def _getUniform2i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform2i'.
      """
      #  reads the data member void (*)(GLint, GLint, GLint)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform2i
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions9Uniform2'
          'i',
      )

    @Uniform1i.GET
    def _getUniform1i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform1i'.
      """
      #  reads the data member void (*)(GLint, GLint)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform1i
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions9Uniform1'
          'i',
      )

    @Uniform4f.GET
    def _getUniform4f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLfloat, GLfloat, GLfloat,
      GLfloat) QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform4f'.
      """
      #  reads the data member void (*)(GLint, GLfloat, GLfloat, GLfloat,
      #      GLfloat) QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform4f
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions9Uniform4'
          'f',
      )

    @Uniform3f.GET
    def _getUniform3f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform3f'.
      """
      #  reads the data member void (*)(GLint, GLfloat, GLfloat, GLfloat)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform3f
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions9Uniform3'
          'f',
      )

    @Uniform2f.GET
    def _getUniform2f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLfloat, GLfloat)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform2f'.
      """
      #  reads the data member void (*)(GLint, GLfloat, GLfloat)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform2f
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions9Uniform2'
          'f',
      )

    @Uniform1f.GET
    def _getUniform1f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLfloat)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform1f'.
      """
      #  reads the data member void (*)(GLint, GLfloat)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform1f
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions9Uniform1'
          'f',
      )

    @UseProgram.GET
    def _getUseProgram(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::UseProgram'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::UseProgram
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions10UseProg'
          'ram',
      )

    @ShaderSource.GET
    def _getShaderSource(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, const GLchar *const
      *, const GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::ShaderSource'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, const GLchar *const
      #      *, const GLint *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::ShaderSource
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions12ShaderS'
          'ource',
      )

    @LinkProgram.GET
    def _getLinkProgram(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::LinkProgram'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::LinkProgram
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions11LinkPro'
          'gram',
      )

    @IsShader.GET
    def _getIsShader(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::IsShader'.
      """
      #  reads the data member GLboolean (*)(GLuint)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::IsShader
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions8IsShader',
      )

    @IsProgram.GET
    def _getIsProgram(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::IsProgram'.
      """
      #  reads the data member GLboolean (*)(GLuint)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::IsProgram
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions9IsProgra'
          'm',
      )

    @GetVertexAttribPointerv.GET
    def _getGetVertexAttribPointerv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLvoid **)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetVertexAttribPointerv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLvoid **)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::
      #      GetVertexAttribPointerv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions23GetVert'
          'exAttribPointerv',
      )

    @GetVertexAttribiv.GET
    def _getGetVertexAttribiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetVertexAttribiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::GetVertexAttribiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions17GetVert'
          'exAttribiv',
      )

    @GetVertexAttribfv.GET
    def _getGetVertexAttribfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetVertexAttribfv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLfloat *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::GetVertexAttribfv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions17GetVert'
          'exAttribfv',
      )

    @GetVertexAttribdv.GET
    def _getGetVertexAttribdv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLdouble *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetVertexAttribdv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLdouble *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::GetVertexAttribdv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions17GetVert'
          'exAttribdv',
      )

    @GetUniformiv.GET
    def _getGetUniformiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetUniformiv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::GetUniformiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions12GetUnif'
          'ormiv',
      )

    @GetUniformfv.GET
    def _getGetUniformfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetUniformfv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLfloat *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::GetUniformfv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions12GetUnif'
          'ormfv',
      )

    @GetUniformLocation.GET
    def _getGetUniformLocation(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLint (*)(GLuint, const GLchar *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetUniformLocation'.
      """
      #  reads the data member GLint (*)(GLuint, const GLchar *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::GetUniformLocation
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions18GetUnif'
          'ormLocation',
      )

    @GetShaderSource.GET
    def _getGetShaderSource(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, GLsizei *, GLchar *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetShaderSource'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLchar *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::GetShaderSource
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15GetShad'
          'erSource',
      )

    @GetShaderInfoLog.GET
    def _getGetShaderInfoLog(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, GLsizei *, GLchar *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetShaderInfoLog'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLchar *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::GetShaderInfoLog
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions16GetShad'
          'erInfoLog',
      )

    @GetShaderiv.GET
    def _getGetShaderiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetShaderiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::GetShaderiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions11GetShad'
          'eriv',
      )

    @GetProgramInfoLog.GET
    def _getGetProgramInfoLog(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, GLsizei *, GLchar *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetProgramInfoLog'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLchar *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::GetProgramInfoLog
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions17GetProg'
          'ramInfoLog',
      )

    @GetProgramiv.GET
    def _getGetProgramiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetProgramiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::GetProgramiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions12GetProg'
          'ramiv',
      )

    @GetAttribLocation.GET
    def _getGetAttribLocation(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLint (*)(GLuint, const GLchar *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetAttribLocation'.
      """
      #  reads the data member GLint (*)(GLuint, const GLchar *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::GetAttribLocation
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions17GetAttr'
          'ibLocation',
      )

    @GetAttachedShaders.GET
    def _getGetAttachedShaders(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, GLsizei *, GLuint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetAttachedShaders'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLuint *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::GetAttachedShaders
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions18GetAtta'
          'chedShaders',
      )

    @GetActiveUniform.GET
    def _getGetActiveUniform(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLsizei, GLsizei *,
      GLint *, GLenum *, GLchar *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetActiveUniform'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *,
      #      GLint *, GLenum *, GLchar *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::GetActiveUniform
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions16GetActi'
          'veUniform',
      )

    @GetActiveAttrib.GET
    def _getGetActiveAttrib(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLsizei, GLsizei *,
      GLint *, GLenum *, GLchar *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetActiveAttrib'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *,
      #      GLint *, GLenum *, GLchar *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::GetActiveAttrib
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15GetActi'
          'veAttrib',
      )

    @EnableVertexAttribArray.GET
    def _getEnableVertexAttribArray(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::EnableVertexAttribArray'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::
      #      EnableVertexAttribArray
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions23EnableV'
          'ertexAttribArray',
      )

    @DisableVertexAttribArray.GET
    def _getDisableVertexAttribArray(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::DisableVertexAttribArray'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::
      #      DisableVertexAttribArray
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions24Disable'
          'VertexAttribArray',
      )

    @DetachShader.GET
    def _getDetachShader(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::DetachShader'.
      """
      #  reads the data member void (*)(GLuint, GLuint)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::DetachShader
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions12DetachS'
          'hader',
      )

    @DeleteShader.GET
    def _getDeleteShader(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::DeleteShader'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::DeleteShader
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions12DeleteS'
          'hader',
      )

    @DeleteProgram.GET
    def _getDeleteProgram(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::DeleteProgram'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::DeleteProgram
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions13DeleteP'
          'rogram',
      )

    @CreateShader.GET
    def _getCreateShader(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLuint (*)(GLenum)
      QOpenGLFunctions_2_0_CoreBackend::Functions::CreateShader'.
      """
      #  reads the data member GLuint (*)(GLenum)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::CreateShader
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions12CreateS'
          'hader',
      )

    @CreateProgram.GET
    def _getCreateProgram(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLuint (*)()
      QOpenGLFunctions_2_0_CoreBackend::Functions::CreateProgram'.
      """
      #  reads the data member GLuint (*)()
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::CreateProgram
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions13CreateP'
          'rogram',
      )

    @CompileShader.GET
    def _getCompileShader(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::CompileShader'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::CompileShader
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions13Compile'
          'Shader',
      )

    @BindAttribLocation.GET
    def _getBindAttribLocation(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, const GLchar *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::BindAttribLocation'.
      """
      #  reads the data member void (*)(GLuint, GLuint, const GLchar *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::BindAttribLocation
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions18BindAtt'
          'ribLocation',
      )

    @AttachShader.GET
    def _getAttachShader(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::AttachShader'.
      """
      #  reads the data member void (*)(GLuint, GLuint)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::AttachShader
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions12AttachS'
          'hader',
      )

    @StencilMaskSeparate.GET
    def _getStencilMaskSeparate(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::StencilMaskSeparate'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::StencilMaskSeparate
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions19Stencil'
          'MaskSeparate',
      )

    @StencilFuncSeparate.GET
    def _getStencilFuncSeparate(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint, GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::StencilFuncSeparate'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint, GLuint)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::StencilFuncSeparate
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions19Stencil'
          'FuncSeparate',
      )

    @StencilOpSeparate.GET
    def _getStencilOpSeparate(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum, GLenum)
      QOpenGLFunctions_2_0_CoreBackend::Functions::StencilOpSeparate'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLenum, GLenum)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::StencilOpSeparate
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions17Stencil'
          'OpSeparate',
      )

    @DrawBuffers.GET
    def _getDrawBuffers(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, const GLenum *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::DrawBuffers'.
      """
      #  reads the data member void (*)(GLsizei, const GLenum *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::DrawBuffers
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions11DrawBuf'
          'fers',
      )

    @BlendEquationSeparate.GET
    def _getBlendEquationSeparate(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum)
      QOpenGLFunctions_2_0_CoreBackend::Functions::BlendEquationSeparate'.
      """
      #  reads the data member void (*)(GLenum, GLenum)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::
      #      BlendEquationSeparate
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions21BlendEq'
          'uationSeparate',
      )

    @VertexAttrib4usv.GET
    def _getVertexAttrib4usv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLushort *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4usv'.
      """
      #  reads the data member void (*)(GLuint, const GLushort *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4usv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions16VertexA'
          'ttrib4usv',
      )

    @VertexAttrib4uiv.GET
    def _getVertexAttrib4uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4uiv'.
      """
      #  reads the data member void (*)(GLuint, const GLuint *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions16VertexA'
          'ttrib4uiv',
      )

    @VertexAttrib4ubv.GET
    def _getVertexAttrib4ubv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLubyte *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4ubv'.
      """
      #  reads the data member void (*)(GLuint, const GLubyte *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4ubv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions16VertexA'
          'ttrib4ubv',
      )

    @VertexAttrib4sv.GET
    def _getVertexAttrib4sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4sv'.
      """
      #  reads the data member void (*)(GLuint, const GLshort *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4sv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexA'
          'ttrib4sv',
      )

    @VertexAttrib4s.GET
    def _getVertexAttrib4s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLshort, GLshort, GLshort,
      GLshort) QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4s'.
      """
      #  reads the data member void (*)(GLuint, GLshort, GLshort, GLshort,
      #      GLshort)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4s
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexA'
          'ttrib4s',
      )

    @VertexAttrib4iv.GET
    def _getVertexAttrib4iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4iv'.
      """
      #  reads the data member void (*)(GLuint, const GLint *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4iv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexA'
          'ttrib4iv',
      )

    @VertexAttrib4fv.GET
    def _getVertexAttrib4fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4fv'.
      """
      #  reads the data member void (*)(GLuint, const GLfloat *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4fv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexA'
          'ttrib4fv',
      )

    @VertexAttrib4f.GET
    def _getVertexAttrib4f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLfloat, GLfloat, GLfloat,
      GLfloat) QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4f'.
      """
      #  reads the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat,
      #      GLfloat)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4f
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexA'
          'ttrib4f',
      )

    @VertexAttrib4dv.GET
    def _getVertexAttrib4dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4dv'.
      """
      #  reads the data member void (*)(GLuint, const GLdouble *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexA'
          'ttrib4dv',
      )

    @VertexAttrib4d.GET
    def _getVertexAttrib4d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLdouble, GLdouble, GLdouble,
      GLdouble) QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4d'.
      """
      #  reads the data member void (*)(GLuint, GLdouble, GLdouble, GLdouble,
      #      GLdouble)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4d
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexA'
          'ttrib4d',
      )

    @VertexAttrib4bv.GET
    def _getVertexAttrib4bv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLbyte *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4bv'.
      """
      #  reads the data member void (*)(GLuint, const GLbyte *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4bv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexA'
          'ttrib4bv',
      )

    @VertexAttrib4Nusv.GET
    def _getVertexAttrib4Nusv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLushort *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nusv'.
      """
      #  reads the data member void (*)(GLuint, const GLushort *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nusv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions17VertexA'
          'ttrib4Nusv',
      )

    @VertexAttrib4Nuiv.GET
    def _getVertexAttrib4Nuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nuiv'.
      """
      #  reads the data member void (*)(GLuint, const GLuint *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nuiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions17VertexA'
          'ttrib4Nuiv',
      )

    @VertexAttrib4Nubv.GET
    def _getVertexAttrib4Nubv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLubyte *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nubv'.
      """
      #  reads the data member void (*)(GLuint, const GLubyte *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nubv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions17VertexA'
          'ttrib4Nubv',
      )

    @VertexAttrib4Nub.GET
    def _getVertexAttrib4Nub(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLubyte, GLubyte, GLubyte,
      GLubyte)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nub'.
      """
      #  reads the data member void (*)(GLuint, GLubyte, GLubyte, GLubyte,
      #      GLubyte)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nub
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions16VertexA'
          'ttrib4Nub',
      )

    @VertexAttrib4Nsv.GET
    def _getVertexAttrib4Nsv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nsv'.
      """
      #  reads the data member void (*)(GLuint, const GLshort *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nsv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions16VertexA'
          'ttrib4Nsv',
      )

    @VertexAttrib4Niv.GET
    def _getVertexAttrib4Niv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Niv'.
      """
      #  reads the data member void (*)(GLuint, const GLint *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Niv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions16VertexA'
          'ttrib4Niv',
      )

    @VertexAttrib4Nbv.GET
    def _getVertexAttrib4Nbv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLbyte *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nbv'.
      """
      #  reads the data member void (*)(GLuint, const GLbyte *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nbv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions16VertexA'
          'ttrib4Nbv',
      )

    @VertexAttrib3sv.GET
    def _getVertexAttrib3sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3sv'.
      """
      #  reads the data member void (*)(GLuint, const GLshort *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3sv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexA'
          'ttrib3sv',
      )

    @VertexAttrib3s.GET
    def _getVertexAttrib3s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLshort, GLshort, GLshort)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3s'.
      """
      #  reads the data member void (*)(GLuint, GLshort, GLshort, GLshort)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3s
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexA'
          'ttrib3s',
      )

    @VertexAttrib3fv.GET
    def _getVertexAttrib3fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3fv'.
      """
      #  reads the data member void (*)(GLuint, const GLfloat *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3fv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexA'
          'ttrib3fv',
      )

    @VertexAttrib3f.GET
    def _getVertexAttrib3f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3f'.
      """
      #  reads the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3f
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexA'
          'ttrib3f',
      )

    @VertexAttrib3dv.GET
    def _getVertexAttrib3dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3dv'.
      """
      #  reads the data member void (*)(GLuint, const GLdouble *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexA'
          'ttrib3dv',
      )

    @VertexAttrib3d.GET
    def _getVertexAttrib3d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3d'.
      """
      #  reads the data member void (*)(GLuint, GLdouble, GLdouble, GLdouble)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3d
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexA'
          'ttrib3d',
      )

    @VertexAttrib2sv.GET
    def _getVertexAttrib2sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2sv'.
      """
      #  reads the data member void (*)(GLuint, const GLshort *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2sv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexA'
          'ttrib2sv',
      )

    @VertexAttrib2s.GET
    def _getVertexAttrib2s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLshort, GLshort)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2s'.
      """
      #  reads the data member void (*)(GLuint, GLshort, GLshort)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2s
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexA'
          'ttrib2s',
      )

    @VertexAttrib2fv.GET
    def _getVertexAttrib2fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2fv'.
      """
      #  reads the data member void (*)(GLuint, const GLfloat *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2fv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexA'
          'ttrib2fv',
      )

    @VertexAttrib2f.GET
    def _getVertexAttrib2f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLfloat, GLfloat)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2f'.
      """
      #  reads the data member void (*)(GLuint, GLfloat, GLfloat)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2f
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexA'
          'ttrib2f',
      )

    @VertexAttrib2dv.GET
    def _getVertexAttrib2dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2dv'.
      """
      #  reads the data member void (*)(GLuint, const GLdouble *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexA'
          'ttrib2dv',
      )

    @VertexAttrib2d.GET
    def _getVertexAttrib2d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLdouble, GLdouble)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2d'.
      """
      #  reads the data member void (*)(GLuint, GLdouble, GLdouble)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2d
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexA'
          'ttrib2d',
      )

    @VertexAttrib1sv.GET
    def _getVertexAttrib1sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1sv'.
      """
      #  reads the data member void (*)(GLuint, const GLshort *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1sv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexA'
          'ttrib1sv',
      )

    @VertexAttrib1s.GET
    def _getVertexAttrib1s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLshort)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1s'.
      """
      #  reads the data member void (*)(GLuint, GLshort)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1s
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexA'
          'ttrib1s',
      )

    @VertexAttrib1fv.GET
    def _getVertexAttrib1fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1fv'.
      """
      #  reads the data member void (*)(GLuint, const GLfloat *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1fv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexA'
          'ttrib1fv',
      )

    @VertexAttrib1f.GET
    def _getVertexAttrib1f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLfloat)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1f'.
      """
      #  reads the data member void (*)(GLuint, GLfloat)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1f
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexA'
          'ttrib1f',
      )

    @VertexAttrib1dv.GET
    def _getVertexAttrib1dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1dv'.
      """
      #  reads the data member void (*)(GLuint, const GLdouble *)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexA'
          'ttrib1dv',
      )

    @VertexAttrib1d.GET
    def _getVertexAttrib1d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLdouble)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1d'.
      """
      #  reads the data member void (*)(GLuint, GLdouble)
      #      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1d
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexA'
          'ttrib1d',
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
      Gives a new QOpenGLFunctions_2_0_CoreBackend::Functions made by Qt's
      copy constructor: a C++ QOpenGLFunctions_2_0_CoreBackend::Functions of
      its own, which Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_2_0_CoreBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_2_0_CoreBackend::Functions whole."""
      return QOpenGLFunctions_2_0_CoreBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_2_0_CoreBackend::Functions::Functions()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_2_0_corebackend-functions.html
      """
      #  QOpenGLFunctions_2_0_CoreBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_2_0_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN32QOpenGLFunctions_2_0_CoreBackend9FunctionsC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_2_0_CoreBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_2_0_CoreBackend::Functions::Functions(const
      QOpenGLFunctions_2_0_CoreBackend::Functions &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_2_0_corebackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_2_0_CoreBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_2_0_CoreBackend::Functions, which stays Python's
        own.
      """
      #  QOpenGLFunctions_2_0_CoreBackend::Functions::Functions(const
      #      QOpenGLFunctions_2_0_CoreBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_2_0_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN32QOpenGLFunctions_2_0_CoreBackend9FunctionsC1ERKS0'
              '_',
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
    Calls Qt's 'Version QOpenGLFunctions_2_0_CoreBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_0_corebackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_2_0_CoreBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN32QOpenGLFunctions_2_0_CoreBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_2_0_CoreBackend'

  #  Qt's '~QOpenGLFunctions_2_0_CoreBackend()'. Naming it makes this a value
  #  class: Python owns every C++ QOpenGLFunctions_2_0_CoreBackend behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QOpenGLFunctions_2_0_CoreBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_2_0_CoreBackend:
    """
    Gives a new QOpenGLFunctions_2_0_CoreBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_2_0_CoreBackend of its own, which
    Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_2_0_CoreBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_2_0_CoreBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_2_0_CoreBackend whole."""
    return QOpenGLFunctions_2_0_CoreBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_2_0_CoreBackend) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLFunctions_2_0_CoreBackend::QOpenGLFunctions_2_0_CoreBackend(const
    QOpenGLFunctions_2_0_CoreBackend &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_0_corebackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_2_0_CoreBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_2_0_CoreBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_2_0_CoreBackend::
    #      QOpenGLFunctions_2_0_CoreBackend(const
    #      QOpenGLFunctions_2_0_CoreBackend &other)
    self._noteCreation(
        QOpenGLFunctions_2_0_CoreBackend, lambda: Rituals.callFrom(
            'QtOpenGL', 'ritual_ZN32QOpenGLFunctions_2_0_CoreBackendC1ERKS_',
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
    Calls Qt's 'void QOpenGLFunctions_2_0_CoreBackend::init()': asks the
    context of the backend for the address of each function of OpenGL 2.0 the
    backend holds by its name, and keeps it in the backend, as Qt's
    constructor does. Written by hand, on the hand ritual
    'ritual_cute_functions_2_0_core_backend_init', a copy of Qt's lines: Qt's
    library has no name for the function.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_0_corebackend.html

    A context Qt has not created ('QOpenGLContext.create') gives no address
    for any function, and each is then nothing, as in C++.

    Raises
    ------

    RuntimeError
      The backend has no context: Qt would read through a null address.
    """
    #  void QOpenGLFunctions_2_0_CoreBackend::init()
    ritual = 'ritual_cute_functions_2_0_core_backend_init'
    if not self.uglySide.call(ritual):
      infoSpec = """The backend has no context, which
      QOpenGLFunctions_2_0_CoreBackend.init asks for the functions of
      OpenGL."""
      raise RuntimeError(' '.join(infoSpec.split()))
