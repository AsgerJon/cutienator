"""
QOpenGLFunctions_3_0_CoreBackend binding of the Qt C++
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


class QOpenGLFunctions_3_0_CoreBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_3_0_CoreBackend: a plain Python
  object standing in front of one C++ QOpenGLFunctions_3_0_CoreBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_3_0_CoreBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_3_0_CoreBackend around as a copy, so every C++
  QOpenGLFunctions_3_0_CoreBackend behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_3_0_CoreBackend that has a ritual
  and that Python can call so far, 1 name in all: 'versionStatus'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QOpenGLFunctions_3_0_CoreBackend::~QOpenGLFunctions_3_0_CoreBackend()':
    the destructor: Python removes its C++ QOpenGLFunctions_3_0_CoreBackend
    by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QOpenGLFunctions_3_0_CoreBackend.

  What to expect
  --------------

  - The C++ QOpenGLFunctions_3_0_CoreBackend is created at the first use, not
    by 'QOpenGLFunctions_3_0_CoreBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_3_0_CoreBackend back gives a copy
    the ritual made for Python, in a new cute
    QOpenGLFunctions_3_0_CoreBackend.
  - Each name of Qt's QOpenGLFunctions_3_0_CoreBackend that has no cute
    function yet, 'init', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The classes Qt writes inside QOpenGLFunctions_3_0_CoreBackend, each a
  #  class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_3_0_CoreBackend::Functions: a
    plain Python object standing in front of one C++
    QOpenGLFunctions_3_0_CoreBackend::Functions.

    C++ hands a QOpenGLFunctions_3_0_CoreBackend::Functions around as a copy,
    so every C++ QOpenGLFunctions_3_0_CoreBackend::Functions behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_3_0_CoreBackend::Functions yet. It
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_3_0_CoreBackend::Functions::~Functions()': the
      destructor: Python removes its C++
      QOpenGLFunctions_3_0_CoreBackend::Functions by it, and has no other use
      for it.
    - Qt's 'reads the data member GLboolean (*)(GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::IsVertexArray': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GenVertexArrays': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::DeleteVertexArrays': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BindVertexArray': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLintptr, GLsizeiptr)
      QOpenGLFunctions_3_0_CoreBackend::Functions::FlushMappedBufferRange':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member GLvoid *(*)(GLenum, GLintptr, GLsizeiptr,
      GLbitfield)
      QOpenGLFunctions_3_0_CoreBackend::Functions::MapBufferRange': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLuint, GLint,
      GLint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::FramebufferTextureLayer':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei) QOpenGLFunctions_3_0_CoreBackend::Functions::
      RenderbufferStorageMultisample': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLint, GLint, GLint,
      GLint, GLint, GLint, GLbitfield, GLenum)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BlitFramebuffer': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GenerateMipmap': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLenum, GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::
      GetFramebufferAttachmentParameteriv': gives a type Python has no way to
      take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLenum, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::FramebufferRenderbuffer':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLenum, GLuint,
      GLint, GLint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::FramebufferTexture3D':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLenum, GLuint,
      GLint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::FramebufferTexture2D':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLenum, GLuint,
      GLint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::FramebufferTexture1D':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member GLenum (*)(GLenum)
      QOpenGLFunctions_3_0_CoreBackend::Functions::CheckFramebufferStatus':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GenFramebuffers': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::DeleteFramebuffers': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BindFramebuffer': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member GLboolean (*)(GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::IsFramebuffer': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::
      GetRenderbufferParameteriv': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLsizei, GLsizei)
      QOpenGLFunctions_3_0_CoreBackend::Functions::RenderbufferStorage':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GenRenderbuffers': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::DeleteRenderbuffers':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BindRenderbuffer': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member GLboolean (*)(GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::IsRenderbuffer': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member const GLubyte *(*)(GLenum, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetStringi': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLfloat, GLint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::ClearBufferfi': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, const GLfloat *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::ClearBufferfv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::ClearBufferuiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, const GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::ClearBufferiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetTexParameterIuiv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetTexParameterIiv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::TexParameterIuiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, const GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::TexParameterIiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform4uiv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform3uiv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform2uiv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform1uiv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLuint, GLuint, GLuint,
      GLuint) QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform4ui': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLuint, GLuint, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform3ui': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLuint, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform2ui': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform1ui': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member GLint (*)(GLuint, const GLchar *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetFragDataLocation':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, const GLchar *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BindFragDataLocation':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetUniformuiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetVertexAttribIuiv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetVertexAttribIiv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLenum, GLsizei,
      const GLvoid *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribIPointer':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)()
      QOpenGLFunctions_3_0_CoreBackend::Functions::EndConditionalRender':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BeginConditionalRender':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum)
      QOpenGLFunctions_3_0_CoreBackend::Functions::ClampColor': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLsizei, GLsizei
      *, GLsizei *, GLenum *, GLchar *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::
      GetTransformFeedbackVarying': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, const GLchar
      *const *, GLenum) QOpenGLFunctions_3_0_CoreBackend::Functions::
      TransformFeedbackVaryings': gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BindBufferBase': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint, GLuint, GLintptr,
      GLsizeiptr)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BindBufferRange': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)()
      QOpenGLFunctions_3_0_CoreBackend::Functions::EndTransformFeedback':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BeginTransformFeedback':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member GLboolean (*)(GLenum, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::IsEnabledi': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Disablei': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Enablei': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint, GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetIntegeri_v': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint, GLboolean *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetBooleani_v': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLboolean, GLboolean,
      GLboolean, GLboolean)
      QOpenGLFunctions_3_0_CoreBackend::Functions::ColorMaski': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLushort *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4usv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLubyte *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4ubv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4sv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLbyte *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4bv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4uiv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI3uiv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI2uiv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI1uiv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4iv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI3iv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI2iv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI1iv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLuint, GLuint,
      GLuint) QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4ui':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLuint, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI3ui': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI2ui': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI1ui': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint) QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4i':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint, GLint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI3i': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI2i': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI1i': gives a
      type Python has no way to take yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_3_0_CoreBackend::Functions is created at the
      first use, not by 'QOpenGLFunctions_3_0_CoreBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_3_0_CoreBackend::Functions back
      gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_3_0_CoreBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_3_0_CoreBackend::Functions'

    #  Qt's '~QOpenGLFunctions_3_0_CoreBackend::Functions()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QOpenGLFunctions_3_0_CoreBackend::Functions behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN32QOpenGLFunctions_3_0_CoreBackend9FunctionsD1Ev')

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
      Gives a new QOpenGLFunctions_3_0_CoreBackend::Functions made by Qt's
      copy constructor: a C++ QOpenGLFunctions_3_0_CoreBackend::Functions of
      its own, which Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_3_0_CoreBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_3_0_CoreBackend::Functions whole."""
      return QOpenGLFunctions_3_0_CoreBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_3_0_CoreBackend::Functions::Functions()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_3_0_corebackend-functions.html
      """
      #  QOpenGLFunctions_3_0_CoreBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_3_0_CoreBackend.Functions, lambda: Rituals.call(
              'ritual_ZN32QOpenGLFunctions_3_0_CoreBackend9FunctionsC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_3_0_CoreBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_3_0_CoreBackend::Functions::Functions(const
      QOpenGLFunctions_3_0_CoreBackend::Functions &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_3_0_corebackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_3_0_CoreBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_3_0_CoreBackend::Functions, which stays Python's
        own.
      """
      #  QOpenGLFunctions_3_0_CoreBackend::Functions::Functions(const
      #      QOpenGLFunctions_3_0_CoreBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_3_0_CoreBackend.Functions, lambda: Rituals.call(
              'ritual_ZN32QOpenGLFunctions_3_0_CoreBackend9FunctionsC1ERKS0'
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
    Calls Qt's 'Version QOpenGLFunctions_3_0_CoreBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_3_0_corebackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_3_0_CoreBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.call(
        'ritual_ZN32QOpenGLFunctions_3_0_CoreBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_3_0_CoreBackend'

  #  Qt's '~QOpenGLFunctions_3_0_CoreBackend()'. Naming it makes this a value
  #  class: Python owns every C++ QOpenGLFunctions_3_0_CoreBackend behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QOpenGLFunctions_3_0_CoreBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_3_0_CoreBackend:
    """
    Gives a new QOpenGLFunctions_3_0_CoreBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_3_0_CoreBackend of its own, which
    Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_3_0_CoreBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_3_0_CoreBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_3_0_CoreBackend whole."""
    return QOpenGLFunctions_3_0_CoreBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_3_0_CoreBackend) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLFunctions_3_0_CoreBackend::QOpenGLFunctions_3_0_CoreBackend(const
    QOpenGLFunctions_3_0_CoreBackend &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_3_0_corebackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_3_0_CoreBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_3_0_CoreBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_3_0_CoreBackend::
    #      QOpenGLFunctions_3_0_CoreBackend(const
    #      QOpenGLFunctions_3_0_CoreBackend &other)
    self._noteCreation(
        QOpenGLFunctions_3_0_CoreBackend, lambda: Rituals.call(
            'ritual_ZN32QOpenGLFunctions_3_0_CoreBackendC1ERKS_',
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
    Qt's 'void QOpenGLFunctions_3_0_CoreBackend::init()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: unexpected type name 'GLboolean': expected expression.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_3_0_CoreBackend.init' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_3_0_CoreBackend::init()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: unexpected type name 'GLboolean': expected "
        "expression.")
