"""
QOpenGLFunctions_3_0_CoreBackend binding of the Qt C++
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
  and that Python can call so far, 2 names in all: 'versionStatus', 'init'.
  It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QOpenGLFunctions_3_0_CoreBackend::~QOpenGLFunctions_3_0_CoreBackend()':
    the destructor: Python removes its C++ QOpenGLFunctions_3_0_CoreBackend
    by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on
  'QOpenGLFunctions_3_0_CoreBackend::init()', which Qt's library has no name
  for (the constructor from a QOpenGLContext, whose lines in Qt's header call
  it).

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
  - Qt's 'init', which Qt's library has no name for, is written by hand, on a
    hand ritual copying Qt's lines: 'backend.init()' asks the context of the
    backend for its functions of OpenGL again, and raises 'RuntimeError'
    where the backend has no context.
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
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QOpenGLFunctions_3_0_CoreBackend::Functions that Python can read are
    attributes, 84 in all: 'IsVertexArray', 'GenVertexArrays',
    'DeleteVertexArrays', 'BindVertexArray', 'FlushMappedBufferRange',
    'MapBufferRange', 'FramebufferTextureLayer',
    'RenderbufferStorageMultisample', 'BlitFramebuffer', 'GenerateMipmap',
    'GetFramebufferAttachmentParameteriv', 'FramebufferRenderbuffer',
    'FramebufferTexture3D', 'FramebufferTexture2D', 'FramebufferTexture1D',
    'CheckFramebufferStatus', 'GenFramebuffers', 'DeleteFramebuffers',
    'BindFramebuffer', 'IsFramebuffer', 'GetRenderbufferParameteriv',
    'RenderbufferStorage', 'GenRenderbuffers', 'DeleteRenderbuffers',
    'BindRenderbuffer', 'IsRenderbuffer', 'GetStringi', 'ClearBufferfi',
    'ClearBufferfv', 'ClearBufferuiv', 'ClearBufferiv',
    'GetTexParameterIuiv', 'GetTexParameterIiv', 'TexParameterIuiv',
    'TexParameterIiv', 'Uniform4uiv', 'Uniform3uiv', 'Uniform2uiv',
    'Uniform1uiv', 'Uniform4ui', 'Uniform3ui', 'Uniform2ui', 'Uniform1ui',
    'GetFragDataLocation', 'BindFragDataLocation', 'GetUniformuiv',
    'GetVertexAttribIuiv', 'GetVertexAttribIiv', 'VertexAttribIPointer',
    'EndConditionalRender', 'BeginConditionalRender', 'ClampColor',
    'GetTransformFeedbackVarying', 'TransformFeedbackVaryings',
    'BindBufferBase', 'BindBufferRange', 'EndTransformFeedback',
    'BeginTransformFeedback', 'IsEnabledi', 'Disablei', 'Enablei',
    'GetIntegeri_v', 'GetBooleani_v', 'ColorMaski', 'VertexAttribI4usv',
    'VertexAttribI4ubv', 'VertexAttribI4sv', 'VertexAttribI4bv',
    'VertexAttribI4uiv', 'VertexAttribI3uiv', 'VertexAttribI2uiv',
    'VertexAttribI1uiv', 'VertexAttribI4iv', 'VertexAttribI3iv',
    'VertexAttribI2iv', 'VertexAttribI1iv', 'VertexAttribI4ui',
    'VertexAttribI3ui', 'VertexAttribI2ui', 'VertexAttribI1ui',
    'VertexAttribI4i', 'VertexAttribI3i', 'VertexAttribI2i',
    'VertexAttribI1i'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_3_0_CoreBackend::Functions::~Functions()': the
      destructor: Python removes its C++
      QOpenGLFunctions_3_0_CoreBackend::Functions by it, and has no other use
      for it.
    - Qt's 'writes the data member GLboolean (*)(GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::IsVertexArray': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GenVertexArrays': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::DeleteVertexArrays': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BindVertexArray': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLintptr, GLsizeiptr)
      QOpenGLFunctions_3_0_CoreBackend::Functions::FlushMappedBufferRange': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLvoid *(*)(GLenum, GLintptr, GLsizeiptr,
      GLbitfield)
      QOpenGLFunctions_3_0_CoreBackend::Functions::MapBufferRange': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLuint, GLint,
      GLint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::FramebufferTextureLayer':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei) QOpenGLFunctions_3_0_CoreBackend::Functions::
      RenderbufferStorageMultisample': a data member of a type Python has no
      way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLint, GLint,
      GLint, GLint, GLint, GLint, GLbitfield, GLenum)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BlitFramebuffer': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GenerateMipmap': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum, GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::
      GetFramebufferAttachmentParameteriv': a data member of a type Python
      has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::FramebufferRenderbuffer':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum, GLuint,
      GLint, GLint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::FramebufferTexture3D': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum, GLuint,
      GLint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::FramebufferTexture2D': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum, GLuint,
      GLint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::FramebufferTexture1D': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLenum (*)(GLenum)
      QOpenGLFunctions_3_0_CoreBackend::Functions::CheckFramebufferStatus': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GenFramebuffers': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::DeleteFramebuffers': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BindFramebuffer': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::IsFramebuffer': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::
      GetRenderbufferParameteriv': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLsizei, GLsizei)
      QOpenGLFunctions_3_0_CoreBackend::Functions::RenderbufferStorage': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GenRenderbuffers': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::DeleteRenderbuffers': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BindRenderbuffer': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::IsRenderbuffer': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLfloat, GLint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::ClearBufferfi': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, const GLfloat *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::ClearBufferfv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::ClearBufferuiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, const GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::ClearBufferiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetTexParameterIuiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetTexParameterIiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::TexParameterIuiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::TexParameterIiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform4uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform3uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform2uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform1uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLuint, GLuint, GLuint,
      GLuint) QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform4ui': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLuint, GLuint, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform3ui': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLuint, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform2ui': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform1ui': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLint (*)(GLuint, const GLchar *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetFragDataLocation': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, const GLchar *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BindFragDataLocation': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetUniformuiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetVertexAttribIuiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetVertexAttribIiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLenum, GLsizei,
      const GLvoid *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribIPointer': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)()
      QOpenGLFunctions_3_0_CoreBackend::Functions::EndConditionalRender': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BeginConditionalRender': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum)
      QOpenGLFunctions_3_0_CoreBackend::Functions::ClampColor': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLsizei, GLsizei
      *, GLsizei *, GLenum *, GLchar *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::
      GetTransformFeedbackVarying': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, const GLchar
      *const *, GLenum) QOpenGLFunctions_3_0_CoreBackend::Functions::
      TransformFeedbackVaryings': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BindBufferBase': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLuint, GLintptr,
      GLsizeiptr)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BindBufferRange': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)()
      QOpenGLFunctions_3_0_CoreBackend::Functions::EndTransformFeedback': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BeginTransformFeedback': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLenum, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::IsEnabledi': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Disablei': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Enablei': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetIntegeri_v': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLboolean *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetBooleani_v': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLboolean, GLboolean,
      GLboolean, GLboolean)
      QOpenGLFunctions_3_0_CoreBackend::Functions::ColorMaski': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLushort *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4usv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLubyte *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4ubv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4sv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLbyte *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4bv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI3uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI2uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI1uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4iv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI3iv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI2iv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI1iv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLuint, GLuint,
      GLuint) QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4ui':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLuint, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI3ui': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI2ui': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI1ui': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint) QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4i': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint, GLint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI3i': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI2i': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI1i': a data
      member of a type Python has no way to hand over yet.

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
    #  The data members of Qt's QOpenGLFunctions_3_0_CoreBackend::Functions,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    IsVertexArray = Field()
    GenVertexArrays = Field()
    DeleteVertexArrays = Field()
    BindVertexArray = Field()
    FlushMappedBufferRange = Field()
    MapBufferRange = Field()
    FramebufferTextureLayer = Field()
    RenderbufferStorageMultisample = Field()
    BlitFramebuffer = Field()
    GenerateMipmap = Field()
    GetFramebufferAttachmentParameteriv = Field()
    FramebufferRenderbuffer = Field()
    FramebufferTexture3D = Field()
    FramebufferTexture2D = Field()
    FramebufferTexture1D = Field()
    CheckFramebufferStatus = Field()
    GenFramebuffers = Field()
    DeleteFramebuffers = Field()
    BindFramebuffer = Field()
    IsFramebuffer = Field()
    GetRenderbufferParameteriv = Field()
    RenderbufferStorage = Field()
    GenRenderbuffers = Field()
    DeleteRenderbuffers = Field()
    BindRenderbuffer = Field()
    IsRenderbuffer = Field()
    GetStringi = Field()
    ClearBufferfi = Field()
    ClearBufferfv = Field()
    ClearBufferuiv = Field()
    ClearBufferiv = Field()
    GetTexParameterIuiv = Field()
    GetTexParameterIiv = Field()
    TexParameterIuiv = Field()
    TexParameterIiv = Field()
    Uniform4uiv = Field()
    Uniform3uiv = Field()
    Uniform2uiv = Field()
    Uniform1uiv = Field()
    Uniform4ui = Field()
    Uniform3ui = Field()
    Uniform2ui = Field()
    Uniform1ui = Field()
    GetFragDataLocation = Field()
    BindFragDataLocation = Field()
    GetUniformuiv = Field()
    GetVertexAttribIuiv = Field()
    GetVertexAttribIiv = Field()
    VertexAttribIPointer = Field()
    EndConditionalRender = Field()
    BeginConditionalRender = Field()
    ClampColor = Field()
    GetTransformFeedbackVarying = Field()
    TransformFeedbackVaryings = Field()
    BindBufferBase = Field()
    BindBufferRange = Field()
    EndTransformFeedback = Field()
    BeginTransformFeedback = Field()
    IsEnabledi = Field()
    Disablei = Field()
    Enablei = Field()
    GetIntegeri_v = Field()
    GetBooleani_v = Field()
    ColorMaski = Field()
    VertexAttribI4usv = Field()
    VertexAttribI4ubv = Field()
    VertexAttribI4sv = Field()
    VertexAttribI4bv = Field()
    VertexAttribI4uiv = Field()
    VertexAttribI3uiv = Field()
    VertexAttribI2uiv = Field()
    VertexAttribI1uiv = Field()
    VertexAttribI4iv = Field()
    VertexAttribI3iv = Field()
    VertexAttribI2iv = Field()
    VertexAttribI1iv = Field()
    VertexAttribI4ui = Field()
    VertexAttribI3ui = Field()
    VertexAttribI2ui = Field()
    VertexAttribI1ui = Field()
    VertexAttribI4i = Field()
    VertexAttribI3i = Field()
    VertexAttribI2i = Field()
    VertexAttribI1i = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @IsVertexArray.GET
    def _getIsVertexArray(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::IsVertexArray'.
      """
      #  reads the data member GLboolean (*)(GLuint)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::IsVertexArray
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions13IsVerte'
          'xArray',
      )

    @GenVertexArrays.GET
    def _getGenVertexArrays(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GenVertexArrays'.
      """
      #  reads the data member void (*)(GLsizei, GLuint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::GenVertexArrays
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions15GenVert'
          'exArrays',
      )

    @DeleteVertexArrays.GET
    def _getDeleteVertexArrays(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::DeleteVertexArrays'.
      """
      #  reads the data member void (*)(GLsizei, const GLuint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::DeleteVertexArrays
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions18DeleteV'
          'ertexArrays',
      )

    @BindVertexArray.GET
    def _getBindVertexArray(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BindVertexArray'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::BindVertexArray
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions15BindVer'
          'texArray',
      )

    @FlushMappedBufferRange.GET
    def _getFlushMappedBufferRange(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLintptr, GLsizeiptr)
      QOpenGLFunctions_3_0_CoreBackend::Functions::FlushMappedBufferRange'.
      """
      #  reads the data member void (*)(GLenum, GLintptr, GLsizeiptr)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::
      #      FlushMappedBufferRange
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions22FlushMa'
          'ppedBufferRange',
      )

    @MapBufferRange.GET
    def _getMapBufferRange(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLvoid *(*)(GLenum, GLintptr, GLsizeiptr,
      GLbitfield)
      QOpenGLFunctions_3_0_CoreBackend::Functions::MapBufferRange'.
      """
      #  reads the data member GLvoid *(*)(GLenum, GLintptr, GLsizeiptr,
      #      GLbitfield)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::MapBufferRange
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions14MapBuff'
          'erRange',
      )

    @FramebufferTextureLayer.GET
    def _getFramebufferTextureLayer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLuint, GLint, GLint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::FramebufferTextureLayer'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLuint, GLint, GLint)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::
      #      FramebufferTextureLayer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions23Framebu'
          'fferTextureLayer',
      )

    @RenderbufferStorageMultisample.GET
    def _getRenderbufferStorageMultisample(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei)
      QOpenGLFunctions_3_0_CoreBackend::Functions::RenderbufferStorageMultisample'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      #      GLsizei) QOpenGLFunctions_3_0_CoreBackend::Functions::
      #      RenderbufferStorageMultisample
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions30Renderb'
          'ufferStorageMultisample',
      )

    @BlitFramebuffer.GET
    def _getBlitFramebuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLint, GLint, GLint,
      GLint, GLint, GLint, GLbitfield, GLenum)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BlitFramebuffer'.
      """
      #  reads the data member void (*)(GLint, GLint, GLint, GLint, GLint,
      #      GLint, GLint, GLint, GLbitfield, GLenum)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::BlitFramebuffer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions15BlitFra'
          'mebuffer',
      )

    @GenerateMipmap.GET
    def _getGenerateMipmap(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GenerateMipmap'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::GenerateMipmap
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions14Generat'
          'eMipmap',
      )

    @GetFramebufferAttachmentParameteriv.GET
    def _getGetFramebufferAttachmentParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum, GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetFramebufferAttachmentParameteriv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLenum, GLint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::
      #      GetFramebufferAttachmentParameteriv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions35GetFram'
          'ebufferAttachmentParameteriv',
      )

    @FramebufferRenderbuffer.GET
    def _getFramebufferRenderbuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::FramebufferRenderbuffer'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLenum, GLuint)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::
      #      FramebufferRenderbuffer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions23Framebu'
          'fferRenderbuffer',
      )

    @FramebufferTexture3D.GET
    def _getFramebufferTexture3D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum, GLuint, GLint,
      GLint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::FramebufferTexture3D'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLenum, GLuint,
      #      GLint, GLint) QOpenGLFunctions_3_0_CoreBackend::Functions::
      #      FramebufferTexture3D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions20Framebu'
          'fferTexture3D',
      )

    @FramebufferTexture2D.GET
    def _getFramebufferTexture2D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum, GLuint, GLint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::FramebufferTexture2D'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLenum, GLuint,
      #      GLint) QOpenGLFunctions_3_0_CoreBackend::Functions::
      #      FramebufferTexture2D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions20Framebu'
          'fferTexture2D',
      )

    @FramebufferTexture1D.GET
    def _getFramebufferTexture1D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum, GLuint, GLint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::FramebufferTexture1D'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLenum, GLuint,
      #      GLint) QOpenGLFunctions_3_0_CoreBackend::Functions::
      #      FramebufferTexture1D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions20Framebu'
          'fferTexture1D',
      )

    @CheckFramebufferStatus.GET
    def _getCheckFramebufferStatus(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLenum (*)(GLenum)
      QOpenGLFunctions_3_0_CoreBackend::Functions::CheckFramebufferStatus'.
      """
      #  reads the data member GLenum (*)(GLenum)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::
      #      CheckFramebufferStatus
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions22CheckFr'
          'amebufferStatus',
      )

    @GenFramebuffers.GET
    def _getGenFramebuffers(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GenFramebuffers'.
      """
      #  reads the data member void (*)(GLsizei, GLuint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::GenFramebuffers
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions15GenFram'
          'ebuffers',
      )

    @DeleteFramebuffers.GET
    def _getDeleteFramebuffers(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::DeleteFramebuffers'.
      """
      #  reads the data member void (*)(GLsizei, const GLuint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::DeleteFramebuffers
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions18DeleteF'
          'ramebuffers',
      )

    @BindFramebuffer.GET
    def _getBindFramebuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BindFramebuffer'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::BindFramebuffer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions15BindFra'
          'mebuffer',
      )

    @IsFramebuffer.GET
    def _getIsFramebuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::IsFramebuffer'.
      """
      #  reads the data member GLboolean (*)(GLuint)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::IsFramebuffer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions13IsFrame'
          'buffer',
      )

    @GetRenderbufferParameteriv.GET
    def _getGetRenderbufferParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetRenderbufferParameteriv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::
      #      GetRenderbufferParameteriv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions26GetRend'
          'erbufferParameteriv',
      )

    @RenderbufferStorage.GET
    def _getRenderbufferStorage(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLsizei, GLsizei)
      QOpenGLFunctions_3_0_CoreBackend::Functions::RenderbufferStorage'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLsizei, GLsizei)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::RenderbufferStorage
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions19Renderb'
          'ufferStorage',
      )

    @GenRenderbuffers.GET
    def _getGenRenderbuffers(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GenRenderbuffers'.
      """
      #  reads the data member void (*)(GLsizei, GLuint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::GenRenderbuffers
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions16GenRend'
          'erbuffers',
      )

    @DeleteRenderbuffers.GET
    def _getDeleteRenderbuffers(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::DeleteRenderbuffers'.
      """
      #  reads the data member void (*)(GLsizei, const GLuint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::DeleteRenderbuffers
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions19DeleteR'
          'enderbuffers',
      )

    @BindRenderbuffer.GET
    def _getBindRenderbuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BindRenderbuffer'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::BindRenderbuffer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions16BindRen'
          'derbuffer',
      )

    @IsRenderbuffer.GET
    def _getIsRenderbuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::IsRenderbuffer'.
      """
      #  reads the data member GLboolean (*)(GLuint)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::IsRenderbuffer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions14IsRende'
          'rbuffer',
      )

    @GetStringi.GET
    def _getGetStringi(self) -> Optional[int]:
      """
      Reads Qt's data member 'const GLubyte *(*)(GLenum, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetStringi'.
      """
      #  reads the data member const GLubyte *(*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::GetStringi
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions10GetStri'
          'ngi',
      )

    @ClearBufferfi.GET
    def _getClearBufferfi(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLfloat, GLint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::ClearBufferfi'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLfloat, GLint)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::ClearBufferfi
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions13ClearBu'
          'fferfi',
      )

    @ClearBufferfv.GET
    def _getClearBufferfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, const GLfloat *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::ClearBufferfv'.
      """
      #  reads the data member void (*)(GLenum, GLint, const GLfloat *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::ClearBufferfv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions13ClearBu'
          'fferfv',
      )

    @ClearBufferuiv.GET
    def _getClearBufferuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::ClearBufferuiv'.
      """
      #  reads the data member void (*)(GLenum, GLint, const GLuint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::ClearBufferuiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions14ClearBu'
          'fferuiv',
      )

    @ClearBufferiv.GET
    def _getClearBufferiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, const GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::ClearBufferiv'.
      """
      #  reads the data member void (*)(GLenum, GLint, const GLint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::ClearBufferiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions13ClearBu'
          'fferiv',
      )

    @GetTexParameterIuiv.GET
    def _getGetTexParameterIuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetTexParameterIuiv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLuint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::GetTexParameterIuiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions19GetTexP'
          'arameterIuiv',
      )

    @GetTexParameterIiv.GET
    def _getGetTexParameterIiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetTexParameterIiv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::GetTexParameterIiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions18GetTexP'
          'arameterIiv',
      )

    @TexParameterIuiv.GET
    def _getTexParameterIuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::TexParameterIuiv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLuint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::TexParameterIuiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions16TexPara'
          'meterIuiv',
      )

    @TexParameterIiv.GET
    def _getTexParameterIiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::TexParameterIiv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::TexParameterIiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions15TexPara'
          'meterIiv',
      )

    @Uniform4uiv.GET
    def _getUniform4uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform4uiv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLuint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform4uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions11Uniform'
          '4uiv',
      )

    @Uniform3uiv.GET
    def _getUniform3uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform3uiv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLuint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform3uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions11Uniform'
          '3uiv',
      )

    @Uniform2uiv.GET
    def _getUniform2uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform2uiv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLuint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform2uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions11Uniform'
          '2uiv',
      )

    @Uniform1uiv.GET
    def _getUniform1uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform1uiv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLuint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform1uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions11Uniform'
          '1uiv',
      )

    @Uniform4ui.GET
    def _getUniform4ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLuint, GLuint, GLuint, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform4ui'.
      """
      #  reads the data member void (*)(GLint, GLuint, GLuint, GLuint,
      #      GLuint) QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform4ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions10Uniform'
          '4ui',
      )

    @Uniform3ui.GET
    def _getUniform3ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLuint, GLuint, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform3ui'.
      """
      #  reads the data member void (*)(GLint, GLuint, GLuint, GLuint)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform3ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions10Uniform'
          '3ui',
      )

    @Uniform2ui.GET
    def _getUniform2ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLuint, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform2ui'.
      """
      #  reads the data member void (*)(GLint, GLuint, GLuint)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform2ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions10Uniform'
          '2ui',
      )

    @Uniform1ui.GET
    def _getUniform1ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform1ui'.
      """
      #  reads the data member void (*)(GLint, GLuint)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform1ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions10Uniform'
          '1ui',
      )

    @GetFragDataLocation.GET
    def _getGetFragDataLocation(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLint (*)(GLuint, const GLchar *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetFragDataLocation'.
      """
      #  reads the data member GLint (*)(GLuint, const GLchar *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::GetFragDataLocation
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions19GetFrag'
          'DataLocation',
      )

    @BindFragDataLocation.GET
    def _getBindFragDataLocation(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, const GLchar *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BindFragDataLocation'.
      """
      #  reads the data member void (*)(GLuint, GLuint, const GLchar *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::
      #      BindFragDataLocation
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions20BindFra'
          'gDataLocation',
      )

    @GetUniformuiv.GET
    def _getGetUniformuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetUniformuiv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLuint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::GetUniformuiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions13GetUnif'
          'ormuiv',
      )

    @GetVertexAttribIuiv.GET
    def _getGetVertexAttribIuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetVertexAttribIuiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLuint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::GetVertexAttribIuiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions19GetVert'
          'exAttribIuiv',
      )

    @GetVertexAttribIiv.GET
    def _getGetVertexAttribIiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetVertexAttribIiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::GetVertexAttribIiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions18GetVert'
          'exAttribIiv',
      )

    @VertexAttribIPointer.GET
    def _getVertexAttribIPointer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLenum, GLsizei, const
      GLvoid *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribIPointer'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLenum, GLsizei, const
      #      GLvoid *) QOpenGLFunctions_3_0_CoreBackend::Functions::
      #      VertexAttribIPointer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions20VertexA'
          'ttribIPointer',
      )

    @EndConditionalRender.GET
    def _getEndConditionalRender(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)()
      QOpenGLFunctions_3_0_CoreBackend::Functions::EndConditionalRender'.
      """
      #  reads the data member void (*)()
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::
      #      EndConditionalRender
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions20EndCond'
          'itionalRender',
      )

    @BeginConditionalRender.GET
    def _getBeginConditionalRender(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BeginConditionalRender'.
      """
      #  reads the data member void (*)(GLuint, GLenum)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::
      #      BeginConditionalRender
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions22BeginCo'
          'nditionalRender',
      )

    @ClampColor.GET
    def _getClampColor(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum)
      QOpenGLFunctions_3_0_CoreBackend::Functions::ClampColor'.
      """
      #  reads the data member void (*)(GLenum, GLenum)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::ClampColor
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions10ClampCo'
          'lor',
      )

    @GetTransformFeedbackVarying.GET
    def _getGetTransformFeedbackVarying(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLsizei, GLsizei *,
      GLsizei *, GLenum *, GLchar *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetTransformFeedbackVarying'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *,
      #      GLsizei *, GLenum *, GLchar *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::
      #      GetTransformFeedbackVarying
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions27GetTran'
          'sformFeedbackVarying',
      )

    @TransformFeedbackVaryings.GET
    def _getTransformFeedbackVaryings(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, const GLchar *const
      *, GLenum)
      QOpenGLFunctions_3_0_CoreBackend::Functions::TransformFeedbackVaryings'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, const GLchar *const
      #      *, GLenum) QOpenGLFunctions_3_0_CoreBackend::Functions::
      #      TransformFeedbackVaryings
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions25Transfo'
          'rmFeedbackVaryings',
      )

    @BindBufferBase.GET
    def _getBindBufferBase(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BindBufferBase'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLuint)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::BindBufferBase
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions14BindBuf'
          'ferBase',
      )

    @BindBufferRange.GET
    def _getBindBufferRange(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLuint, GLintptr,
      GLsizeiptr)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BindBufferRange'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLuint, GLintptr,
      #      GLsizeiptr)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::BindBufferRange
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions15BindBuf'
          'ferRange',
      )

    @EndTransformFeedback.GET
    def _getEndTransformFeedback(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)()
      QOpenGLFunctions_3_0_CoreBackend::Functions::EndTransformFeedback'.
      """
      #  reads the data member void (*)()
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::
      #      EndTransformFeedback
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions20EndTran'
          'sformFeedback',
      )

    @BeginTransformFeedback.GET
    def _getBeginTransformFeedback(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctions_3_0_CoreBackend::Functions::BeginTransformFeedback'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::
      #      BeginTransformFeedback
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions22BeginTr'
          'ansformFeedback',
      )

    @IsEnabledi.GET
    def _getIsEnabledi(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLenum, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::IsEnabledi'.
      """
      #  reads the data member GLboolean (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::IsEnabledi
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions10IsEnabl'
          'edi',
      )

    @Disablei.GET
    def _getDisablei(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Disablei'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::Disablei
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions8Disablei',
      )

    @Enablei.GET
    def _getEnablei(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::Enablei'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::Enablei
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions7Enablei',
      )

    @GetIntegeri_v.GET
    def _getGetIntegeri_v(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetIntegeri_v'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::GetIntegeri_v
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions13GetInte'
          'geri_v',
      )

    @GetBooleani_v.GET
    def _getGetBooleani_v(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLboolean *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::GetBooleani_v'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLboolean *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::GetBooleani_v
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions13GetBool'
          'eani_v',
      )

    @ColorMaski.GET
    def _getColorMaski(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLboolean, GLboolean,
      GLboolean, GLboolean)
      QOpenGLFunctions_3_0_CoreBackend::Functions::ColorMaski'.
      """
      #  reads the data member void (*)(GLuint, GLboolean, GLboolean,
      #      GLboolean, GLboolean)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::ColorMaski
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions10ColorMa'
          'ski',
      )

    @VertexAttribI4usv.GET
    def _getVertexAttribI4usv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLushort *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4usv'.
      """
      #  reads the data member void (*)(GLuint, const GLushort *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4usv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions17VertexA'
          'ttribI4usv',
      )

    @VertexAttribI4ubv.GET
    def _getVertexAttribI4ubv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLubyte *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4ubv'.
      """
      #  reads the data member void (*)(GLuint, const GLubyte *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4ubv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions17VertexA'
          'ttribI4ubv',
      )

    @VertexAttribI4sv.GET
    def _getVertexAttribI4sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4sv'.
      """
      #  reads the data member void (*)(GLuint, const GLshort *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4sv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexA'
          'ttribI4sv',
      )

    @VertexAttribI4bv.GET
    def _getVertexAttribI4bv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLbyte *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4bv'.
      """
      #  reads the data member void (*)(GLuint, const GLbyte *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4bv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexA'
          'ttribI4bv',
      )

    @VertexAttribI4uiv.GET
    def _getVertexAttribI4uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4uiv'.
      """
      #  reads the data member void (*)(GLuint, const GLuint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions17VertexA'
          'ttribI4uiv',
      )

    @VertexAttribI3uiv.GET
    def _getVertexAttribI3uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI3uiv'.
      """
      #  reads the data member void (*)(GLuint, const GLuint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI3uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions17VertexA'
          'ttribI3uiv',
      )

    @VertexAttribI2uiv.GET
    def _getVertexAttribI2uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI2uiv'.
      """
      #  reads the data member void (*)(GLuint, const GLuint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI2uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions17VertexA'
          'ttribI2uiv',
      )

    @VertexAttribI1uiv.GET
    def _getVertexAttribI1uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI1uiv'.
      """
      #  reads the data member void (*)(GLuint, const GLuint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI1uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions17VertexA'
          'ttribI1uiv',
      )

    @VertexAttribI4iv.GET
    def _getVertexAttribI4iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4iv'.
      """
      #  reads the data member void (*)(GLuint, const GLint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4iv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexA'
          'ttribI4iv',
      )

    @VertexAttribI3iv.GET
    def _getVertexAttribI3iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI3iv'.
      """
      #  reads the data member void (*)(GLuint, const GLint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI3iv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexA'
          'ttribI3iv',
      )

    @VertexAttribI2iv.GET
    def _getVertexAttribI2iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI2iv'.
      """
      #  reads the data member void (*)(GLuint, const GLint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI2iv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexA'
          'ttribI2iv',
      )

    @VertexAttribI1iv.GET
    def _getVertexAttribI1iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLint *)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI1iv'.
      """
      #  reads the data member void (*)(GLuint, const GLint *)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI1iv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexA'
          'ttribI1iv',
      )

    @VertexAttribI4ui.GET
    def _getVertexAttribI4ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLuint, GLuint,
      GLuint) QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4ui'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLuint, GLuint,
      #      GLuint)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexA'
          'ttribI4ui',
      )

    @VertexAttribI3ui.GET
    def _getVertexAttribI3ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLuint, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI3ui'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLuint, GLuint)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI3ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexA'
          'ttribI3ui',
      )

    @VertexAttribI2ui.GET
    def _getVertexAttribI2ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI2ui'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLuint)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI2ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexA'
          'ttribI2ui',
      )

    @VertexAttribI1ui.GET
    def _getVertexAttribI1ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI1ui'.
      """
      #  reads the data member void (*)(GLuint, GLuint)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI1ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexA'
          'ttribI1ui',
      )

    @VertexAttribI4i.GET
    def _getVertexAttribI4i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint, GLint, GLint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4i'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4i
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions15VertexA'
          'ttribI4i',
      )

    @VertexAttribI3i.GET
    def _getVertexAttribI3i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint, GLint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI3i'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint, GLint)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI3i
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions15VertexA'
          'ttribI3i',
      )

    @VertexAttribI2i.GET
    def _getVertexAttribI2i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI2i'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI2i
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions15VertexA'
          'ttribI2i',
      )

    @VertexAttribI1i.GET
    def _getVertexAttribI1i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint)
      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI1i'.
      """
      #  reads the data member void (*)(GLuint, GLint)
      #      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI1i
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions15VertexA'
          'ttribI1i',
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
          QOpenGLFunctions_3_0_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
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
          QOpenGLFunctions_3_0_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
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
    return QOpenGLVersionFunctionsBackend.Version(Rituals.callFrom(
        'QtOpenGL',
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
        QOpenGLFunctions_3_0_CoreBackend, lambda: Rituals.callFrom(
            'QtOpenGL', 'ritual_ZN32QOpenGLFunctions_3_0_CoreBackendC1ERKS_',
            self._valueOf(other),
        ))

  def init(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_3_0_CoreBackend::init()': asks the
    context of the backend for the address of each function of OpenGL 3.0 the
    backend holds by its name, and keeps it in the backend, as Qt's
    constructor does. Written by hand, on the hand ritual
    'ritual_cute_functions_3_0_core_backend_init', a copy of Qt's lines: Qt's
    library has no name for the function.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_3_0_corebackend.html

    A context Qt has not created ('QOpenGLContext.create') gives no address
    for any function, and each is then nothing, as in C++.

    Raises
    ------

    RuntimeError
      The backend has no context: Qt would read through a null address.
    """
    #  void QOpenGLFunctions_3_0_CoreBackend::init()
    ritual = 'ritual_cute_functions_3_0_core_backend_init'
    if not self.uglySide.call(ritual):
      infoSpec = """The backend has no context, which
      QOpenGLFunctions_3_0_CoreBackend.init asks for the functions of
      OpenGL."""
      raise RuntimeError(' '.join(infoSpec.split()))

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
