"""
QOpenGLFunctions_4_1_CoreBackend binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
#  lost, save 'init', written by hand on 2026-12-06 and kept by hand; see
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
  and that Python can call so far, 2 names in all: 'versionStatus', 'init'.
  It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QOpenGLFunctions_4_1_CoreBackend::~QOpenGLFunctions_4_1_CoreBackend()':
    the destructor: Python removes its C++ QOpenGLFunctions_4_1_CoreBackend
    by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on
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
  - Qt's private 'init', for which Qt's library has no name, is written by
    hand on Qt's code: 'backend.init()' asks the backend's context again for
    the address of each function of OpenGL 4.1 the class declares. A backend
    without a context is refused with 'RuntimeError'.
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
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QOpenGLFunctions_4_1_CoreBackend::Functions that Python can read are
    attributes, 88 in all: 'GetDoublei_v', 'GetFloati_v',
    'DepthRangeIndexed', 'DepthRangeArrayv', 'ScissorIndexedv',
    'ScissorIndexed', 'ScissorArrayv', 'ViewportIndexedfv',
    'ViewportIndexedf', 'ViewportArrayv', 'GetVertexAttribLdv',
    'VertexAttribLPointer', 'VertexAttribL4dv', 'VertexAttribL3dv',
    'VertexAttribL2dv', 'VertexAttribL1dv', 'VertexAttribL4d',
    'VertexAttribL3d', 'VertexAttribL2d', 'VertexAttribL1d',
    'GetProgramPipelineInfoLog', 'ValidateProgramPipeline',
    'ProgramUniformMatrix4x3dv', 'ProgramUniformMatrix3x4dv',
    'ProgramUniformMatrix4x2dv', 'ProgramUniformMatrix2x4dv',
    'ProgramUniformMatrix3x2dv', 'ProgramUniformMatrix2x3dv',
    'ProgramUniformMatrix4x3fv', 'ProgramUniformMatrix3x4fv',
    'ProgramUniformMatrix4x2fv', 'ProgramUniformMatrix2x4fv',
    'ProgramUniformMatrix3x2fv', 'ProgramUniformMatrix2x3fv',
    'ProgramUniformMatrix4dv', 'ProgramUniformMatrix3dv',
    'ProgramUniformMatrix2dv', 'ProgramUniformMatrix4fv',
    'ProgramUniformMatrix3fv', 'ProgramUniformMatrix2fv',
    'ProgramUniform4uiv', 'ProgramUniform4ui', 'ProgramUniform4dv',
    'ProgramUniform4d', 'ProgramUniform4fv', 'ProgramUniform4f',
    'ProgramUniform4iv', 'ProgramUniform4i', 'ProgramUniform3uiv',
    'ProgramUniform3ui', 'ProgramUniform3dv', 'ProgramUniform3d',
    'ProgramUniform3fv', 'ProgramUniform3f', 'ProgramUniform3iv',
    'ProgramUniform3i', 'ProgramUniform2uiv', 'ProgramUniform2ui',
    'ProgramUniform2dv', 'ProgramUniform2d', 'ProgramUniform2fv',
    'ProgramUniform2f', 'ProgramUniform2iv', 'ProgramUniform2i',
    'ProgramUniform1uiv', 'ProgramUniform1ui', 'ProgramUniform1dv',
    'ProgramUniform1d', 'ProgramUniform1fv', 'ProgramUniform1f',
    'ProgramUniform1iv', 'ProgramUniform1i', 'GetProgramPipelineiv',
    'IsProgramPipeline', 'GenProgramPipelines', 'DeleteProgramPipelines',
    'BindProgramPipeline', 'CreateShaderProgramv', 'ActiveShaderProgram',
    'UseProgramStages', 'ProgramParameteri', 'ProgramBinary',
    'GetProgramBinary', 'ClearDepthf', 'DepthRangef',
    'GetShaderPrecisionFormat', 'ShaderBinary', 'ReleaseShaderCompiler'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_4_1_CoreBackend::Functions::~Functions()': the
      destructor: Python removes its C++
      QOpenGLFunctions_4_1_CoreBackend::Functions by it, and has no other use
      for it.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::GetDoublei_v': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::GetFloati_v': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLdouble, GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::DepthRangeIndexed': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, const GLdouble
      *) QOpenGLFunctions_4_1_CoreBackend::Functions::DepthRangeArrayv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ScissorIndexedv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint, GLsizei,
      GLsizei) QOpenGLFunctions_4_1_CoreBackend::Functions::ScissorIndexed':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, const GLint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ScissorArrayv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ViewportIndexedfv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLfloat, GLfloat,
      GLfloat, GLfloat)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ViewportIndexedf': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ViewportArrayv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::GetVertexAttribLdv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLenum, GLsizei,
      const GLvoid *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribLPointer': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL4dv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL3dv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL2dv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL1dv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLdouble, GLdouble,
      GLdouble, GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL4d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLdouble, GLdouble,
      GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL3d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLdouble, GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL2d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL1d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, GLsizei *,
      GLchar *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      GetProgramPipelineInfoLog': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ValidateProgramPipeline':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::
      ProgramUniformMatrix4x3dv': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::
      ProgramUniformMatrix3x4dv': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::
      ProgramUniformMatrix4x2dv': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::
      ProgramUniformMatrix2x4dv': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::
      ProgramUniformMatrix3x2dv': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::
      ProgramUniformMatrix2x3dv': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::
      ProgramUniformMatrix4x3fv': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::
      ProgramUniformMatrix3x4fv': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::
      ProgramUniformMatrix4x2fv': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::
      ProgramUniformMatrix2x4fv': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::
      ProgramUniformMatrix3x2fv': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::
      ProgramUniformMatrix2x3fv': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix4dv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix3dv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix2dv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix4fv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix3fv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix2fv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLuint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4uiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLuint, GLuint,
      GLuint, GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4ui': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4dv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLdouble,
      GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLfloat, GLfloat,
      GLfloat, GLfloat)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4iv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint, GLint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4i': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLuint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3uiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLuint, GLuint,
      GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3ui': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3dv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLdouble,
      GLdouble, GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLfloat, GLfloat,
      GLfloat)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3iv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3i':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLuint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2uiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLuint, GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2ui': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2dv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLdouble,
      GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLfloat, GLfloat)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2iv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint, GLint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2i': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLuint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1uiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1ui': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1dv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLfloat)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1iv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1i': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::GetProgramPipelineiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::IsProgramPipeline': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::GenProgramPipelines': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, const GLuint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::DeleteProgramPipelines': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::BindProgramPipeline': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLuint (*)(GLenum, GLsizei, const GLchar
      *const *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::CreateShaderProgramv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ActiveShaderProgram': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLbitfield, GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::UseProgramStages': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramParameteri': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, const GLvoid *,
      GLsizei) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramBinary': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, GLsizei *,
      GLenum *, GLvoid *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::GetProgramBinary': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ClearDepthf': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat)
      QOpenGLFunctions_4_1_CoreBackend::Functions::DepthRangef': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint *, GLint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::GetShaderPrecisionFormat':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, const GLuint *, GLenum,
      const GLvoid *, GLsizei)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ShaderBinary': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)()
      QOpenGLFunctions_4_1_CoreBackend::Functions::ReleaseShaderCompiler': a
      data member of a type Python has no way to hand over yet.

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
    #  The data members of Qt's QOpenGLFunctions_4_1_CoreBackend::Functions,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    GetDoublei_v = Field()
    GetFloati_v = Field()
    DepthRangeIndexed = Field()
    DepthRangeArrayv = Field()
    ScissorIndexedv = Field()
    ScissorIndexed = Field()
    ScissorArrayv = Field()
    ViewportIndexedfv = Field()
    ViewportIndexedf = Field()
    ViewportArrayv = Field()
    GetVertexAttribLdv = Field()
    VertexAttribLPointer = Field()
    VertexAttribL4dv = Field()
    VertexAttribL3dv = Field()
    VertexAttribL2dv = Field()
    VertexAttribL1dv = Field()
    VertexAttribL4d = Field()
    VertexAttribL3d = Field()
    VertexAttribL2d = Field()
    VertexAttribL1d = Field()
    GetProgramPipelineInfoLog = Field()
    ValidateProgramPipeline = Field()
    ProgramUniformMatrix4x3dv = Field()
    ProgramUniformMatrix3x4dv = Field()
    ProgramUniformMatrix4x2dv = Field()
    ProgramUniformMatrix2x4dv = Field()
    ProgramUniformMatrix3x2dv = Field()
    ProgramUniformMatrix2x3dv = Field()
    ProgramUniformMatrix4x3fv = Field()
    ProgramUniformMatrix3x4fv = Field()
    ProgramUniformMatrix4x2fv = Field()
    ProgramUniformMatrix2x4fv = Field()
    ProgramUniformMatrix3x2fv = Field()
    ProgramUniformMatrix2x3fv = Field()
    ProgramUniformMatrix4dv = Field()
    ProgramUniformMatrix3dv = Field()
    ProgramUniformMatrix2dv = Field()
    ProgramUniformMatrix4fv = Field()
    ProgramUniformMatrix3fv = Field()
    ProgramUniformMatrix2fv = Field()
    ProgramUniform4uiv = Field()
    ProgramUniform4ui = Field()
    ProgramUniform4dv = Field()
    ProgramUniform4d = Field()
    ProgramUniform4fv = Field()
    ProgramUniform4f = Field()
    ProgramUniform4iv = Field()
    ProgramUniform4i = Field()
    ProgramUniform3uiv = Field()
    ProgramUniform3ui = Field()
    ProgramUniform3dv = Field()
    ProgramUniform3d = Field()
    ProgramUniform3fv = Field()
    ProgramUniform3f = Field()
    ProgramUniform3iv = Field()
    ProgramUniform3i = Field()
    ProgramUniform2uiv = Field()
    ProgramUniform2ui = Field()
    ProgramUniform2dv = Field()
    ProgramUniform2d = Field()
    ProgramUniform2fv = Field()
    ProgramUniform2f = Field()
    ProgramUniform2iv = Field()
    ProgramUniform2i = Field()
    ProgramUniform1uiv = Field()
    ProgramUniform1ui = Field()
    ProgramUniform1dv = Field()
    ProgramUniform1d = Field()
    ProgramUniform1fv = Field()
    ProgramUniform1f = Field()
    ProgramUniform1iv = Field()
    ProgramUniform1i = Field()
    GetProgramPipelineiv = Field()
    IsProgramPipeline = Field()
    GenProgramPipelines = Field()
    DeleteProgramPipelines = Field()
    BindProgramPipeline = Field()
    CreateShaderProgramv = Field()
    ActiveShaderProgram = Field()
    UseProgramStages = Field()
    ProgramParameteri = Field()
    ProgramBinary = Field()
    GetProgramBinary = Field()
    ClearDepthf = Field()
    DepthRangef = Field()
    GetShaderPrecisionFormat = Field()
    ShaderBinary = Field()
    ReleaseShaderCompiler = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @GetDoublei_v.GET
    def _getGetDoublei_v(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::GetDoublei_v'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLdouble *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::GetDoublei_v
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions12GetDoub'
          'lei_v',
      )

    @GetFloati_v.GET
    def _getGetFloati_v(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::GetFloati_v'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLfloat *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::GetFloati_v
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions11GetFloa'
          'ti_v',
      )

    @DepthRangeIndexed.GET
    def _getDepthRangeIndexed(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLdouble, GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::DepthRangeIndexed'.
      """
      #  reads the data member void (*)(GLuint, GLdouble, GLdouble)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::DepthRangeIndexed
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17DepthRa'
          'ngeIndexed',
      )

    @DepthRangeArrayv.GET
    def _getDepthRangeArrayv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::DepthRangeArrayv'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, const GLdouble *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::DepthRangeArrayv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16DepthRa'
          'ngeArrayv',
      )

    @ScissorIndexedv.GET
    def _getScissorIndexedv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ScissorIndexedv'.
      """
      #  reads the data member void (*)(GLuint, const GLint *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ScissorIndexedv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions15Scissor'
          'Indexedv',
      )

    @ScissorIndexed.GET
    def _getScissorIndexed(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint, GLsizei,
      GLsizei) QOpenGLFunctions_4_1_CoreBackend::Functions::ScissorIndexed'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint, GLsizei,
      #      GLsizei)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ScissorIndexed
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions14Scissor'
          'Indexed',
      )

    @ScissorArrayv.GET
    def _getScissorArrayv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, const GLint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ScissorArrayv'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, const GLint *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ScissorArrayv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions13Scissor'
          'Arrayv',
      )

    @ViewportIndexedfv.GET
    def _getViewportIndexedfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ViewportIndexedfv'.
      """
      #  reads the data member void (*)(GLuint, const GLfloat *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ViewportIndexedfv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17Viewpor'
          'tIndexedfv',
      )

    @ViewportIndexedf.GET
    def _getViewportIndexedf(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLfloat, GLfloat, GLfloat,
      GLfloat)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ViewportIndexedf'.
      """
      #  reads the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat,
      #      GLfloat)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ViewportIndexedf
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16Viewpor'
          'tIndexedf',
      )

    @ViewportArrayv.GET
    def _getViewportArrayv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ViewportArrayv'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, const GLfloat *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ViewportArrayv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions14Viewpor'
          'tArrayv',
      )

    @GetVertexAttribLdv.GET
    def _getGetVertexAttribLdv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::GetVertexAttribLdv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLdouble *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::GetVertexAttribLdv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions18GetVert'
          'exAttribLdv',
      )

    @VertexAttribLPointer.GET
    def _getVertexAttribLPointer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLenum, GLsizei, const
      GLvoid *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribLPointer'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLenum, GLsizei, const
      #      GLvoid *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      #      VertexAttribLPointer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions20VertexA'
          'ttribLPointer',
      )

    @VertexAttribL4dv.GET
    def _getVertexAttribL4dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL4dv'.
      """
      #  reads the data member void (*)(GLuint, const GLdouble *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL4dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16VertexA'
          'ttribL4dv',
      )

    @VertexAttribL3dv.GET
    def _getVertexAttribL3dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL3dv'.
      """
      #  reads the data member void (*)(GLuint, const GLdouble *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL3dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16VertexA'
          'ttribL3dv',
      )

    @VertexAttribL2dv.GET
    def _getVertexAttribL2dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL2dv'.
      """
      #  reads the data member void (*)(GLuint, const GLdouble *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL2dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16VertexA'
          'ttribL2dv',
      )

    @VertexAttribL1dv.GET
    def _getVertexAttribL1dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL1dv'.
      """
      #  reads the data member void (*)(GLuint, const GLdouble *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL1dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16VertexA'
          'ttribL1dv',
      )

    @VertexAttribL4d.GET
    def _getVertexAttribL4d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLdouble, GLdouble, GLdouble,
      GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL4d'.
      """
      #  reads the data member void (*)(GLuint, GLdouble, GLdouble, GLdouble,
      #      GLdouble)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL4d
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions15VertexA'
          'ttribL4d',
      )

    @VertexAttribL3d.GET
    def _getVertexAttribL3d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL3d'.
      """
      #  reads the data member void (*)(GLuint, GLdouble, GLdouble, GLdouble)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL3d
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions15VertexA'
          'ttribL3d',
      )

    @VertexAttribL2d.GET
    def _getVertexAttribL2d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLdouble, GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL2d'.
      """
      #  reads the data member void (*)(GLuint, GLdouble, GLdouble)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL2d
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions15VertexA'
          'ttribL2d',
      )

    @VertexAttribL1d.GET
    def _getVertexAttribL1d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL1d'.
      """
      #  reads the data member void (*)(GLuint, GLdouble)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL1d
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions15VertexA'
          'ttribL1d',
      )

    @GetProgramPipelineInfoLog.GET
    def _getGetProgramPipelineInfoLog(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, GLsizei *, GLchar *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::GetProgramPipelineInfoLog'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLchar *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::
      #      GetProgramPipelineInfoLog
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions25GetProg'
          'ramPipelineInfoLog',
      )

    @ValidateProgramPipeline.GET
    def _getValidateProgramPipeline(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ValidateProgramPipeline'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::
      #      ValidateProgramPipeline
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions23Validat'
          'eProgramPipeline',
      )

    @ProgramUniformMatrix4x3dv.GET
    def _getProgramUniformMatrix4x3dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix4x3dv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      #      ProgramUniformMatrix4x3dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions25Program'
          'UniformMatrix4x3dv',
      )

    @ProgramUniformMatrix3x4dv.GET
    def _getProgramUniformMatrix3x4dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix3x4dv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      #      ProgramUniformMatrix3x4dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions25Program'
          'UniformMatrix3x4dv',
      )

    @ProgramUniformMatrix4x2dv.GET
    def _getProgramUniformMatrix4x2dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix4x2dv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      #      ProgramUniformMatrix4x2dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions25Program'
          'UniformMatrix4x2dv',
      )

    @ProgramUniformMatrix2x4dv.GET
    def _getProgramUniformMatrix2x4dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix2x4dv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      #      ProgramUniformMatrix2x4dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions25Program'
          'UniformMatrix2x4dv',
      )

    @ProgramUniformMatrix3x2dv.GET
    def _getProgramUniformMatrix3x2dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix3x2dv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      #      ProgramUniformMatrix3x2dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions25Program'
          'UniformMatrix3x2dv',
      )

    @ProgramUniformMatrix2x3dv.GET
    def _getProgramUniformMatrix2x3dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix2x3dv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      #      ProgramUniformMatrix2x3dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions25Program'
          'UniformMatrix2x3dv',
      )

    @ProgramUniformMatrix4x3fv.GET
    def _getProgramUniformMatrix4x3fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix4x3fv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      #      ProgramUniformMatrix4x3fv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions25Program'
          'UniformMatrix4x3fv',
      )

    @ProgramUniformMatrix3x4fv.GET
    def _getProgramUniformMatrix3x4fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix3x4fv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      #      ProgramUniformMatrix3x4fv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions25Program'
          'UniformMatrix3x4fv',
      )

    @ProgramUniformMatrix4x2fv.GET
    def _getProgramUniformMatrix4x2fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix4x2fv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      #      ProgramUniformMatrix4x2fv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions25Program'
          'UniformMatrix4x2fv',
      )

    @ProgramUniformMatrix2x4fv.GET
    def _getProgramUniformMatrix2x4fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix2x4fv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      #      ProgramUniformMatrix2x4fv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions25Program'
          'UniformMatrix2x4fv',
      )

    @ProgramUniformMatrix3x2fv.GET
    def _getProgramUniformMatrix3x2fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix3x2fv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      #      ProgramUniformMatrix3x2fv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions25Program'
          'UniformMatrix3x2fv',
      )

    @ProgramUniformMatrix2x3fv.GET
    def _getProgramUniformMatrix2x3fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix2x3fv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      #      ProgramUniformMatrix2x3fv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions25Program'
          'UniformMatrix2x3fv',
      )

    @ProgramUniformMatrix4dv.GET
    def _getProgramUniformMatrix4dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix4dv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      #      ProgramUniformMatrix4dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions23Program'
          'UniformMatrix4dv',
      )

    @ProgramUniformMatrix3dv.GET
    def _getProgramUniformMatrix3dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix3dv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      #      ProgramUniformMatrix3dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions23Program'
          'UniformMatrix3dv',
      )

    @ProgramUniformMatrix2dv.GET
    def _getProgramUniformMatrix2dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLdouble *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix2dv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      #      ProgramUniformMatrix2dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions23Program'
          'UniformMatrix2dv',
      )

    @ProgramUniformMatrix4fv.GET
    def _getProgramUniformMatrix4fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix4fv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      #      ProgramUniformMatrix4fv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions23Program'
          'UniformMatrix4fv',
      )

    @ProgramUniformMatrix3fv.GET
    def _getProgramUniformMatrix3fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix3fv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      #      ProgramUniformMatrix3fv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions23Program'
          'UniformMatrix3fv',
      )

    @ProgramUniformMatrix2fv.GET
    def _getProgramUniformMatrix2fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix2fv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      #      ProgramUniformMatrix2fv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions23Program'
          'UniformMatrix2fv',
      )

    @ProgramUniform4uiv.GET
    def _getProgramUniform4uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLuint
      *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4uiv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const GLuint
      #      *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions18Program'
          'Uniform4uiv',
      )

    @ProgramUniform4ui.GET
    def _getProgramUniform4ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLuint, GLuint, GLuint,
      GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4ui'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLuint, GLuint,
      #      GLuint, GLuint)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17Program'
          'Uniform4ui',
      )

    @ProgramUniform4dv.GET
    def _getProgramUniform4dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLdouble
      *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4dv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const
      #      GLdouble *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17Program'
          'Uniform4dv',
      )

    @ProgramUniform4d.GET
    def _getProgramUniform4d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLdouble, GLdouble,
      GLdouble, GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4d'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLdouble, GLdouble,
      #      GLdouble, GLdouble)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4d
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16Program'
          'Uniform4d',
      )

    @ProgramUniform4fv.GET
    def _getProgramUniform4fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLfloat
      *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4fv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const GLfloat
      #      *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4fv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17Program'
          'Uniform4fv',
      )

    @ProgramUniform4f.GET
    def _getProgramUniform4f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLfloat, GLfloat,
      GLfloat, GLfloat)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4f'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLfloat, GLfloat,
      #      GLfloat, GLfloat)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4f
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16Program'
          'Uniform4f',
      )

    @ProgramUniform4iv.GET
    def _getProgramUniform4iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4iv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const GLint
      #      *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4iv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17Program'
          'Uniform4iv',
      )

    @ProgramUniform4i.GET
    def _getProgramUniform4i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint, GLint, GLint,
      GLint) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4i'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
      #      GLint)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4i
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16Program'
          'Uniform4i',
      )

    @ProgramUniform3uiv.GET
    def _getProgramUniform3uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLuint
      *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3uiv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const GLuint
      #      *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions18Program'
          'Uniform3uiv',
      )

    @ProgramUniform3ui.GET
    def _getProgramUniform3ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLuint, GLuint, GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3ui'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLuint, GLuint,
      #      GLuint)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17Program'
          'Uniform3ui',
      )

    @ProgramUniform3dv.GET
    def _getProgramUniform3dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLdouble
      *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3dv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const
      #      GLdouble *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17Program'
          'Uniform3dv',
      )

    @ProgramUniform3d.GET
    def _getProgramUniform3d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLdouble, GLdouble,
      GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3d'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLdouble, GLdouble,
      #      GLdouble)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3d
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16Program'
          'Uniform3d',
      )

    @ProgramUniform3fv.GET
    def _getProgramUniform3fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLfloat
      *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3fv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const GLfloat
      #      *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3fv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17Program'
          'Uniform3fv',
      )

    @ProgramUniform3f.GET
    def _getProgramUniform3f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLfloat, GLfloat,
      GLfloat)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3f'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLfloat, GLfloat,
      #      GLfloat)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3f
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16Program'
          'Uniform3f',
      )

    @ProgramUniform3iv.GET
    def _getProgramUniform3iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3iv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const GLint
      #      *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3iv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17Program'
          'Uniform3iv',
      )

    @ProgramUniform3i.GET
    def _getProgramUniform3i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint, GLint, GLint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3i'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3i
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16Program'
          'Uniform3i',
      )

    @ProgramUniform2uiv.GET
    def _getProgramUniform2uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLuint
      *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2uiv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const GLuint
      #      *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions18Program'
          'Uniform2uiv',
      )

    @ProgramUniform2ui.GET
    def _getProgramUniform2ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLuint, GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2ui'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLuint, GLuint)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17Program'
          'Uniform2ui',
      )

    @ProgramUniform2dv.GET
    def _getProgramUniform2dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLdouble
      *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2dv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const
      #      GLdouble *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17Program'
          'Uniform2dv',
      )

    @ProgramUniform2d.GET
    def _getProgramUniform2d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLdouble, GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2d'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLdouble, GLdouble)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2d
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16Program'
          'Uniform2d',
      )

    @ProgramUniform2fv.GET
    def _getProgramUniform2fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLfloat
      *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2fv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const GLfloat
      #      *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2fv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17Program'
          'Uniform2fv',
      )

    @ProgramUniform2f.GET
    def _getProgramUniform2f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLfloat, GLfloat)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2f'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLfloat, GLfloat)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2f
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16Program'
          'Uniform2f',
      )

    @ProgramUniform2iv.GET
    def _getProgramUniform2iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2iv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const GLint
      #      *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2iv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17Program'
          'Uniform2iv',
      )

    @ProgramUniform2i.GET
    def _getProgramUniform2i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint, GLint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2i'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint, GLint)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2i
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16Program'
          'Uniform2i',
      )

    @ProgramUniform1uiv.GET
    def _getProgramUniform1uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLuint
      *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1uiv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const GLuint
      #      *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions18Program'
          'Uniform1uiv',
      )

    @ProgramUniform1ui.GET
    def _getProgramUniform1ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1ui'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLuint)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17Program'
          'Uniform1ui',
      )

    @ProgramUniform1dv.GET
    def _getProgramUniform1dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLdouble
      *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1dv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const
      #      GLdouble *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17Program'
          'Uniform1dv',
      )

    @ProgramUniform1d.GET
    def _getProgramUniform1d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLdouble)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1d'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLdouble)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1d
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16Program'
          'Uniform1d',
      )

    @ProgramUniform1fv.GET
    def _getProgramUniform1fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLfloat
      *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1fv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const GLfloat
      #      *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1fv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17Program'
          'Uniform1fv',
      )

    @ProgramUniform1f.GET
    def _getProgramUniform1f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLfloat)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1f'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLfloat)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1f
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16Program'
          'Uniform1f',
      )

    @ProgramUniform1iv.GET
    def _getProgramUniform1iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1iv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const GLint
      #      *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1iv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17Program'
          'Uniform1iv',
      )

    @ProgramUniform1i.GET
    def _getProgramUniform1i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1i'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1i
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16Program'
          'Uniform1i',
      )

    @GetProgramPipelineiv.GET
    def _getGetProgramPipelineiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::GetProgramPipelineiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::
      #      GetProgramPipelineiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions20GetProg'
          'ramPipelineiv',
      )

    @IsProgramPipeline.GET
    def _getIsProgramPipeline(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::IsProgramPipeline'.
      """
      #  reads the data member GLboolean (*)(GLuint)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::IsProgramPipeline
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17IsProgr'
          'amPipeline',
      )

    @GenProgramPipelines.GET
    def _getGenProgramPipelines(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::GenProgramPipelines'.
      """
      #  reads the data member void (*)(GLsizei, GLuint *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::GenProgramPipelines
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions19GenProg'
          'ramPipelines',
      )

    @DeleteProgramPipelines.GET
    def _getDeleteProgramPipelines(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, const GLuint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::DeleteProgramPipelines'.
      """
      #  reads the data member void (*)(GLsizei, const GLuint *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::
      #      DeleteProgramPipelines
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions22DeleteP'
          'rogramPipelines',
      )

    @BindProgramPipeline.GET
    def _getBindProgramPipeline(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::BindProgramPipeline'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::BindProgramPipeline
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions19BindPro'
          'gramPipeline',
      )

    @CreateShaderProgramv.GET
    def _getCreateShaderProgramv(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLuint (*)(GLenum, GLsizei, const GLchar *const
      *) QOpenGLFunctions_4_1_CoreBackend::Functions::CreateShaderProgramv'.
      """
      #  reads the data member GLuint (*)(GLenum, GLsizei, const GLchar
      #      *const *) QOpenGLFunctions_4_1_CoreBackend::Functions::
      #      CreateShaderProgramv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions20CreateS'
          'haderProgramv',
      )

    @ActiveShaderProgram.GET
    def _getActiveShaderProgram(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ActiveShaderProgram'.
      """
      #  reads the data member void (*)(GLuint, GLuint)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ActiveShaderProgram
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions19ActiveS'
          'haderProgram',
      )

    @UseProgramStages.GET
    def _getUseProgramStages(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLbitfield, GLuint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::UseProgramStages'.
      """
      #  reads the data member void (*)(GLuint, GLbitfield, GLuint)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::UseProgramStages
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16UseProg'
          'ramStages',
      )

    @ProgramParameteri.GET
    def _getProgramParameteri(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramParameteri'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramParameteri
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17Program'
          'Parameteri',
      )

    @ProgramBinary.GET
    def _getProgramBinary(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, const GLvoid *,
      GLsizei) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramBinary'.
      """
      #  reads the data member void (*)(GLuint, GLenum, const GLvoid *,
      #      GLsizei)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramBinary
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions13Program'
          'Binary',
      )

    @GetProgramBinary.GET
    def _getGetProgramBinary(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, GLsizei *, GLenum *,
      GLvoid *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::GetProgramBinary'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLenum *,
      #      GLvoid *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::GetProgramBinary
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16GetProg'
          'ramBinary',
      )

    @ClearDepthf.GET
    def _getClearDepthf(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ClearDepthf'.
      """
      #  reads the data member void (*)(GLfloat)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ClearDepthf
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions11ClearDe'
          'pthf',
      )

    @DepthRangef.GET
    def _getDepthRangef(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat)
      QOpenGLFunctions_4_1_CoreBackend::Functions::DepthRangef'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::DepthRangef
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions11DepthRa'
          'ngef',
      )

    @GetShaderPrecisionFormat.GET
    def _getGetShaderPrecisionFormat(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint *, GLint *)
      QOpenGLFunctions_4_1_CoreBackend::Functions::GetShaderPrecisionFormat'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint *, GLint *)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::
      #      GetShaderPrecisionFormat
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions24GetShad'
          'erPrecisionFormat',
      )

    @ShaderBinary.GET
    def _getShaderBinary(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, const GLuint *, GLenum, const
      GLvoid *, GLsizei)
      QOpenGLFunctions_4_1_CoreBackend::Functions::ShaderBinary'.
      """
      #  reads the data member void (*)(GLsizei, const GLuint *, GLenum,
      #      const GLvoid *, GLsizei)
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::ShaderBinary
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions12ShaderB'
          'inary',
      )

    @ReleaseShaderCompiler.GET
    def _getReleaseShaderCompiler(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)()
      QOpenGLFunctions_4_1_CoreBackend::Functions::ReleaseShaderCompiler'.
      """
      #  reads the data member void (*)()
      #      QOpenGLFunctions_4_1_CoreBackend::Functions::
      #      ReleaseShaderCompiler
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions21Release'
          'ShaderCompiler',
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
          QOpenGLFunctions_4_1_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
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
          QOpenGLFunctions_4_1_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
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
    return QOpenGLVersionFunctionsBackend.Version(Rituals.callFrom(
        'QtOpenGL',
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
        QOpenGLFunctions_4_1_CoreBackend, lambda: Rituals.callFrom(
            'QtOpenGL', 'ritual_ZN32QOpenGLFunctions_4_1_CoreBackendC1ERKS_',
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
    Asks the backend's context, by name, for the address of each function
    of OpenGL 4.1 the class declares, and keeps them in the backend, as Qt's
    private 'void QOpenGLFunctions_4_1_CoreBackend::init()' does, which Qt's
    constructor calls. Written by hand on Qt's code, by the ritual
    'ritual_cute_functions_4_1_core_backend_init': Qt's library has no name
    for it. A function the context has no address for (one the driver
    lacks, or any, where the context is not created) is kept as null, as in
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_1_corebackend.html

    Raises
    ------

    RuntimeError
      The backend has no context ('context' is None): Qt would read
      through a null address. Nothing reaches the context.
    """
    #  void QOpenGLFunctions_4_1_CoreBackend::init()
    asked = self.uglySide.call(
        'ritual_cute_functions_4_1_core_backend_init')
    if not asked:
      infoSpec = """The QOpenGLFunctions_4_1_CoreBackend has no context to
      ask for the addresses of its functions: 'context' is None."""
      raise RuntimeError(' '.join(infoSpec.split()))
