"""
QOpenGLFunctions_2_0_CoreBackend binding of the Qt C++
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
  and that Python can call so far, 1 name in all: 'versionStatus'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QOpenGLFunctions_2_0_CoreBackend::~QOpenGLFunctions_2_0_CoreBackend()':
    the destructor: Python removes its C++ QOpenGLFunctions_2_0_CoreBackend
    by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QOpenGLFunctions_2_0_CoreBackend.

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
  - Each name of Qt's QOpenGLFunctions_2_0_CoreBackend that has no cute
    function yet, 'init', holds a function that raises 'NotImplementedError',
    and its docstring says why.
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
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_2_0_CoreBackend::Functions::~Functions()': the
      destructor: Python removes its C++
      QOpenGLFunctions_2_0_CoreBackend::Functions by it, and has no other use
      for it.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLenum, GLboolean,
      GLsizei, const GLvoid *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttribPointer':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::ValidateProgram': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::UniformMatrix4fv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::UniformMatrix3fv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::UniformMatrix2fv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, const GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform4iv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, const GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform3iv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, const GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform2iv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, const GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform1iv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, const GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform4fv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, const GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform3fv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, const GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform2fv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, const GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform1fv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLint, GLint, GLint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform4i': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLint, GLint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform3i': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform2i': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform1i': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLfloat, GLfloat, GLfloat,
      GLfloat) QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform4f': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform3f': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLfloat, GLfloat)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform2f': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLfloat)
      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform1f': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::UseProgram': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, const GLchar
      *const *, const GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::ShaderSource': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::LinkProgram': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member GLboolean (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::IsShader': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member GLboolean (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::IsProgram': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLvoid **)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetVertexAttribPointerv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetVertexAttribiv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetVertexAttribfv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLdouble *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetVertexAttribdv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetUniformiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetUniformfv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member GLint (*)(GLuint, const GLchar *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetUniformLocation': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLchar
      *) QOpenGLFunctions_2_0_CoreBackend::Functions::GetShaderSource': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLchar
      *) QOpenGLFunctions_2_0_CoreBackend::Functions::GetShaderInfoLog':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetShaderiv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLchar
      *) QOpenGLFunctions_2_0_CoreBackend::Functions::GetProgramInfoLog':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetProgramiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member GLint (*)(GLuint, const GLchar *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetAttribLocation': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLuint
      *) QOpenGLFunctions_2_0_CoreBackend::Functions::GetAttachedShaders':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLsizei, GLsizei
      *, GLint *, GLenum *, GLchar *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetActiveUniform': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLsizei, GLsizei
      *, GLint *, GLenum *, GLchar *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::GetActiveAttrib': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::EnableVertexAttribArray':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::DisableVertexAttribArray':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::DetachShader': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::DeleteShader': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::DeleteProgram': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member GLuint (*)(GLenum)
      QOpenGLFunctions_2_0_CoreBackend::Functions::CreateShader': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member GLuint (*)()
      QOpenGLFunctions_2_0_CoreBackend::Functions::CreateProgram': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::CompileShader': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, const GLchar *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::BindAttribLocation': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::AttachShader': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::StencilMaskSeparate':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint, GLuint)
      QOpenGLFunctions_2_0_CoreBackend::Functions::StencilFuncSeparate':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLenum, GLenum)
      QOpenGLFunctions_2_0_CoreBackend::Functions::StencilOpSeparate': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, const GLenum *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::DrawBuffers': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum)
      QOpenGLFunctions_2_0_CoreBackend::Functions::BlendEquationSeparate':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLushort *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4usv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4uiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLubyte *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4ubv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4sv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLshort, GLshort, GLshort,
      GLshort) QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4s':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4iv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4fv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat,
      GLfloat) QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4f':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4dv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLdouble, GLdouble,
      GLdouble, GLdouble)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4d': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLbyte *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4bv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLushort *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nusv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nuiv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLubyte *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nubv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLubyte, GLubyte, GLubyte,
      GLubyte)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nub': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nsv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLint *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Niv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLbyte *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nbv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3sv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLshort, GLshort, GLshort)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3s': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3fv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3f': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3dv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLdouble, GLdouble,
      GLdouble) QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3d':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2sv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLshort, GLshort)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2s': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2fv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLfloat, GLfloat)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2f': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2dv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLdouble, GLdouble)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2d': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1sv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLshort)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1s': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1fv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLfloat)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1f': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1dv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLdouble)
      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1d': gives a
      type Python has no way to take yet.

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
          QOpenGLFunctions_2_0_CoreBackend.Functions, lambda: Rituals.call(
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
          QOpenGLFunctions_2_0_CoreBackend.Functions, lambda: Rituals.call(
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
    return QOpenGLVersionFunctionsBackend.Version(Rituals.call(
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
        QOpenGLFunctions_2_0_CoreBackend, lambda: Rituals.call(
            'ritual_ZN32QOpenGLFunctions_2_0_CoreBackendC1ERKS_',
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
    Qt's 'void QOpenGLFunctions_2_0_CoreBackend::init()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: expected '(' for function-style cast or type construction.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_0_CoreBackend.init' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_2_0_CoreBackend::init()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: expected '(' for function-style cast or type "
        "construction.")
