"""
QOpenGLFunctions_4_1_CoreBackend binding of the Qt C++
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


class QOpenGLFunctions_4_1_CoreBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_4_1_CoreBackend: a plain Python
  object standing in front of one C++ QOpenGLFunctions_4_1_CoreBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_4_1_CoreBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_4_1_CoreBackend around as a copy, so every C++
  QOpenGLFunctions_4_1_CoreBackend behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_4_1_CoreBackend that has a ritual
  and that Python can call so far, 1 name in all: 'versionStatus'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QOpenGLFunctions_4_1_CoreBackend::~QOpenGLFunctions_4_1_CoreBackend()':
    the destructor: Python removes its C++ QOpenGLFunctions_4_1_CoreBackend
    by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QOpenGLFunctions_4_1_CoreBackend.

  What to expect
  --------------

  - The C++ QOpenGLFunctions_4_1_CoreBackend is created at the first use, not
    by 'QOpenGLFunctions_4_1_CoreBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_4_1_CoreBackend back gives a copy
    the ritual made for Python, in a new cute
    QOpenGLFunctions_4_1_CoreBackend.
  - Each name of Qt's QOpenGLFunctions_4_1_CoreBackend that has no cute
    function yet, 'init', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The classes Qt writes inside QOpenGLFunctions_4_1_CoreBackend, each a
  #  class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_4_1_CoreBackend::Functions: a
    plain Python object standing in front of one C++
    QOpenGLFunctions_4_1_CoreBackend::Functions.

    C++ hands a QOpenGLFunctions_4_1_CoreBackend::Functions around as a copy,
    so every C++ QOpenGLFunctions_4_1_CoreBackend::Functions behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_4_1_CoreBackend::Functions yet. It
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_4_1_CoreBackend::Functions::~Functions()': the
      destructor: Python removes its C++
      QOpenGLFunctions_4_1_CoreBackend::Functions by it, and has no other use
      for it.
    - Qt's 'reads the data member void (*)(GLenum, GLuint, GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::GetDoublei_v': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint, GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::GetFloati_v': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLdouble, GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::DepthRangeIndexed': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::DepthRangeArrayv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ScissorIndexedv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint, GLsizei,
      GLsizei) QOpenGLFunctions_4_1_CoreBackend::Functions::ScissorIndexed':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, const GLint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ScissorArrayv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ViewportIndexedfv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat,
      GLfloat)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ViewportIndexedf': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ViewportArrayv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::GetVertexAttribLdv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLenum, GLsizei,
      const GLvoid *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribLPointer':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL4dv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL3dv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL2dv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL1dv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLdouble, GLdouble,
      GLdouble, GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL4d': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLdouble, GLdouble,
      GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL3d': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLdouble, GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL2d': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL1d': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLchar
      *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      GetProgramPipelineInfoLog': gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ValidateProgramPipeline':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      ProgramUniformMatrix4x3dv': gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      ProgramUniformMatrix3x4dv': gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      ProgramUniformMatrix4x2dv': gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      ProgramUniformMatrix2x4dv': gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      ProgramUniformMatrix3x2dv': gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      ProgramUniformMatrix2x3dv': gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      ProgramUniformMatrix4x3fv': gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      ProgramUniformMatrix3x4fv': gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      ProgramUniformMatrix4x2fv': gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      ProgramUniformMatrix2x4fv': gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      ProgramUniformMatrix3x2fv': gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      ProgramUniformMatrix2x3fv': gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix4dv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix3dv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix2dv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix4fv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix3fv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix2fv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLuint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4uiv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLuint, GLuint,
      GLuint, GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4ui': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4dv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLdouble, GLdouble,
      GLdouble, GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4d': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4fv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLfloat, GLfloat,
      GLfloat, GLfloat)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4f': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4iv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint, GLint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4i': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLuint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3uiv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLuint, GLuint,
      GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3ui': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3dv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLdouble, GLdouble,
      GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3d': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3fv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLfloat, GLfloat,
      GLfloat)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3f': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3iv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3i':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLuint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2uiv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLuint, GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2ui': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2dv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLdouble, GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2d': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2fv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLfloat, GLfloat)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2f': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2iv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint, GLint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2i': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLuint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1uiv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1ui': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1dv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1d': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1fv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLfloat)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1f': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1iv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1i': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::GetProgramPipelineiv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member GLboolean (*)(GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::IsProgramPipeline': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::GenProgramPipelines':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, const GLuint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::DeleteProgramPipelines':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::BindProgramPipeline':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member GLuint (*)(GLenum, GLsizei, const GLchar
      *const *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::CreateShaderProgramv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ActiveShaderProgram':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLbitfield, GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::UseProgramStages': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramParameteri': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, const GLvoid *,
      GLsizei) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramBinary':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLenum
      *, GLvoid *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::GetProgramBinary': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ClearDepthf': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat, GLfloat)
      QOpenGLFunctions_4_1_CoreBackend::Functions::DepthRangef': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint *, GLint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::GetShaderPrecisionFormat':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, const GLuint *, GLenum,
      const GLvoid *, GLsizei)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ShaderBinary': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)()
      QOpenGLFunctions_4_1_CoreBackend::Functions::ReleaseShaderCompiler':
      gives a type Python has no way to take yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_4_1_CoreBackend::Functions is created at the
      first use, not by 'QOpenGLFunctions_4_1_CoreBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_4_1_CoreBackend::Functions back
      gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_4_1_CoreBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_4_1_CoreBackend::Functions'

    #  Qt's '~QOpenGLFunctions_4_1_CoreBackend::Functions()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QOpenGLFunctions_4_1_CoreBackend::Functions behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN32QOpenGLFunctions_4_1_CoreBackend9FunctionsD1Ev')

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
      Gives a new QOpenGLFunctions_4_1_CoreBackend::Functions made by Qt's
      copy constructor: a C++ QOpenGLFunctions_4_1_CoreBackend::Functions of
      its own, which Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_4_1_CoreBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_4_1_CoreBackend::Functions whole."""
      return QOpenGLFunctions_4_1_CoreBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_4_1_CoreBackend::Functions::Functions()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_4_1_corebackend-functions.html
      """
      #  QOpenGLFunctions_4_1_CoreBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_4_1_CoreBackend.Functions, lambda: Rituals.call(
              'ritual_ZN32QOpenGLFunctions_4_1_CoreBackend9FunctionsC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_4_1_CoreBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_4_1_CoreBackend::Functions::Functions(const
      QOpenGLFunctions_4_1_CoreBackend::Functions &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_4_1_corebackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_4_1_CoreBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_4_1_CoreBackend::Functions, which stays Python's
        own.
      """
      #  QOpenGLFunctions_4_1_CoreBackend::Functions::Functions(const
      #      QOpenGLFunctions_4_1_CoreBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_4_1_CoreBackend.Functions, lambda: Rituals.call(
              'ritual_ZN32QOpenGLFunctions_4_1_CoreBackend9FunctionsC1ERKS0'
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
    Calls Qt's 'Version QOpenGLFunctions_4_1_CoreBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_1_corebackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_4_1_CoreBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.call(
        'ritual_ZN32QOpenGLFunctions_4_1_CoreBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_4_1_CoreBackend'

  #  Qt's '~QOpenGLFunctions_4_1_CoreBackend()'. Naming it makes this a value
  #  class: Python owns every C++ QOpenGLFunctions_4_1_CoreBackend behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QOpenGLFunctions_4_1_CoreBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_4_1_CoreBackend:
    """
    Gives a new QOpenGLFunctions_4_1_CoreBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_4_1_CoreBackend of its own, which
    Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_4_1_CoreBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_4_1_CoreBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_4_1_CoreBackend whole."""
    return QOpenGLFunctions_4_1_CoreBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_4_1_CoreBackend) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLFunctions_4_1_CoreBackend::QOpenGLFunctions_4_1_CoreBackend(const
    QOpenGLFunctions_4_1_CoreBackend &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_1_corebackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_4_1_CoreBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_4_1_CoreBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_4_1_CoreBackend::
    #      QOpenGLFunctions_4_1_CoreBackend(const
    #      QOpenGLFunctions_4_1_CoreBackend &other)
    self._noteCreation(
        QOpenGLFunctions_4_1_CoreBackend, lambda: Rituals.call(
            'ritual_ZN32QOpenGLFunctions_4_1_CoreBackendC1ERKS_',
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
    Qt's 'void QOpenGLFunctions_4_1_CoreBackend::init()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: expected '(' for function-style cast or type construction.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_1_CoreBackend.init' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_4_1_CoreBackend::init()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: expected '(' for function-style cast or type "
        "construction.")
