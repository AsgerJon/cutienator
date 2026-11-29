"""
QOpenGLFunctionsPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qopenglfunctions.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QOpenGLFunctionsPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpenGLFunctionsPrivate: a plain Python object
  standing in front of one C++ QOpenGLFunctionsPrivate.

  C++ hands a QOpenGLFunctionsPrivate around as a copy, so every C++
  QOpenGLFunctionsPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QOpenGLFunctionsPrivate yet. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLFunctionsPrivate::~QOpenGLFunctionsPrivate()': the
    destructor: Python removes its C++ QOpenGLFunctionsPrivate by it, and has
    no other use for it.

  What has no ritual
  ------------------

  2 of the 4 functions Qt declares: 2 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QOpenGLFunctionsPrivate is created at the first use, not by
    'QOpenGLFunctionsPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctionsPrivate back gives a copy the ritual
    made for Python, in a new cute QOpenGLFunctionsPrivate.
  - Each name of Qt's QOpenGLFunctionsPrivate that has no cute function yet,
    'init', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The classes Qt writes inside QOpenGLFunctionsPrivate, each a class in
  #  here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctionsPrivate::Functions: a plain Python
    object standing in front of one C++ QOpenGLFunctionsPrivate::Functions.

    C++ hands a QOpenGLFunctionsPrivate::Functions around as a copy, so every
    C++ QOpenGLFunctionsPrivate::Functions behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctionsPrivate::Functions yet. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctionsPrivate::Functions::~Functions()': the
      destructor: Python removes its C++ QOpenGLFunctionsPrivate::Functions
      by it, and has no other use for it.
    - Qt's 'reads the data member void (*)(GLenum, GLuint)
      QOpenGLFunctionsPrivate::Functions::BindTexture': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum)
      QOpenGLFunctionsPrivate::Functions::BlendFunc': gives a type Python has
      no way to take yet.
    - Qt's 'reads the data member void (*)(GLbitfield)
      QOpenGLFunctionsPrivate::Functions::Clear': gives a type Python has no
      way to take yet.
    - Qt's 'reads the data member void (*)(GLclampf, GLclampf, GLclampf,
      GLclampf) QOpenGLFunctionsPrivate::Functions::ClearColor': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLclampf)
      QOpenGLFunctionsPrivate::Functions::ClearDepthf': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint)
      QOpenGLFunctionsPrivate::Functions::ClearStencil': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLboolean, GLboolean, GLboolean,
      GLboolean) QOpenGLFunctionsPrivate::Functions::ColorMask': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLenum, GLint,
      GLint, GLsizei, GLsizei, GLint)
      QOpenGLFunctionsPrivate::Functions::CopyTexImage2D': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLint, GLint,
      GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctionsPrivate::Functions::CopyTexSubImage2D': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::CullFace': gives a type Python has
      no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, const GLuint *)
      QOpenGLFunctionsPrivate::Functions::DeleteTextures': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::DepthFunc': gives a type Python has
      no way to take yet.
    - Qt's 'reads the data member void (*)(GLboolean)
      QOpenGLFunctionsPrivate::Functions::DepthMask': gives a type Python has
      no way to take yet.
    - Qt's 'reads the data member void (*)(GLclampf, GLclampf)
      QOpenGLFunctionsPrivate::Functions::DepthRangef': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::Disable': gives a type Python has
      no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLsizei)
      QOpenGLFunctionsPrivate::Functions::DrawArrays': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, GLenum, const
      GLvoid *) QOpenGLFunctionsPrivate::Functions::DrawElements': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::Enable': gives a type Python has no
      way to take yet.
    - Qt's 'reads the data member void (*)()
      QOpenGLFunctionsPrivate::Functions::Finish': gives a type Python has no
      way to take yet.
    - Qt's 'reads the data member void (*)()
      QOpenGLFunctionsPrivate::Functions::Flush': gives a type Python has no
      way to take yet.
    - Qt's 'reads the data member void (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::FrontFace': gives a type Python has
      no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctionsPrivate::Functions::GenTextures': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLboolean *)
      QOpenGLFunctionsPrivate::Functions::GetBooleanv': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member GLenum (*)()
      QOpenGLFunctionsPrivate::Functions::GetError': gives a type Python has
      no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLfloat *)
      QOpenGLFunctionsPrivate::Functions::GetFloatv': gives a type Python has
      no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetIntegerv': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member const GLubyte *(*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::GetString': gives a type Python has
      no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctionsPrivate::Functions::GetTexParameterfv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetTexParameteriv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum)
      QOpenGLFunctionsPrivate::Functions::Hint': gives a type Python has no
      way to take yet.
    - Qt's 'reads the data member GLboolean (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::IsEnabled': gives a type Python has
      no way to take yet.
    - Qt's 'reads the data member GLboolean (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::IsTexture': gives a type Python has
      no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat)
      QOpenGLFunctionsPrivate::Functions::LineWidth': gives a type Python has
      no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint)
      QOpenGLFunctionsPrivate::Functions::PixelStorei': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat, GLfloat)
      QOpenGLFunctionsPrivate::Functions::PolygonOffset': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLsizei, GLsizei,
      GLenum, GLenum, GLvoid *)
      QOpenGLFunctionsPrivate::Functions::ReadPixels': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctionsPrivate::Functions::Scissor': gives a type Python has
      no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLuint)
      QOpenGLFunctionsPrivate::Functions::StencilFunc': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::StencilMask': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLenum)
      QOpenGLFunctionsPrivate::Functions::StencilOp': gives a type Python has
      no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLint, GLsizei,
      GLsizei, GLint, GLenum, GLenum, const GLvoid *)
      QOpenGLFunctionsPrivate::Functions::TexImage2D': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLfloat)
      QOpenGLFunctionsPrivate::Functions::TexParameterf': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::TexParameterfv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint)
      QOpenGLFunctionsPrivate::Functions::TexParameteri': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, const GLint *)
      QOpenGLFunctionsPrivate::Functions::TexParameteriv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLint, GLint,
      GLsizei, GLsizei, GLenum, GLenum, const GLvoid *)
      QOpenGLFunctionsPrivate::Functions::TexSubImage2D': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctionsPrivate::Functions::Viewport': gives a type Python has
      no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::ActiveTexture': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint)
      QOpenGLFunctionsPrivate::Functions::AttachShader': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, const char *)
      QOpenGLFunctionsPrivate::Functions::BindAttribLocation': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint)
      QOpenGLFunctionsPrivate::Functions::BindBuffer': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint)
      QOpenGLFunctionsPrivate::Functions::BindFramebuffer': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint)
      QOpenGLFunctionsPrivate::Functions::BindRenderbuffer': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLclampf, GLclampf, GLclampf,
      GLclampf) QOpenGLFunctionsPrivate::Functions::BlendColor': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::BlendEquation': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum)
      QOpenGLFunctionsPrivate::Functions::BlendEquationSeparate': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLenum, GLenum)
      QOpenGLFunctionsPrivate::Functions::BlendFuncSeparate': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, qopengl_GLsizeiptr, const
      void *, GLenum) QOpenGLFunctionsPrivate::Functions::BufferData': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, qopengl_GLintptr,
      qopengl_GLsizeiptr, const void *)
      QOpenGLFunctionsPrivate::Functions::BufferSubData': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member GLenum (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::CheckFramebufferStatus': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::CompileShader': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLenum, GLsizei,
      GLsizei, GLint, GLsizei, const void *)
      QOpenGLFunctionsPrivate::Functions::CompressedTexImage2D': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLint, GLint,
      GLsizei, GLsizei, GLenum, GLsizei, const void *)
      QOpenGLFunctionsPrivate::Functions::CompressedTexSubImage2D': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member GLuint (*)()
      QOpenGLFunctionsPrivate::Functions::CreateProgram': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member GLuint (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::CreateShader': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, const GLuint *)
      QOpenGLFunctionsPrivate::Functions::DeleteBuffers': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, const GLuint *)
      QOpenGLFunctionsPrivate::Functions::DeleteFramebuffers': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::DeleteProgram': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, const GLuint *)
      QOpenGLFunctionsPrivate::Functions::DeleteRenderbuffers': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::DeleteShader': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint)
      QOpenGLFunctionsPrivate::Functions::DetachShader': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::DisableVertexAttribArray': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::EnableVertexAttribArray': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLenum, GLuint)
      QOpenGLFunctionsPrivate::Functions::FramebufferRenderbuffer': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLenum, GLuint,
      GLint) QOpenGLFunctionsPrivate::Functions::FramebufferTexture2D': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctionsPrivate::Functions::GenBuffers': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::GenerateMipmap': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctionsPrivate::Functions::GenFramebuffers': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctionsPrivate::Functions::GenRenderbuffers': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLsizei, GLsizei
      *, GLint *, GLenum *, char *)
      QOpenGLFunctionsPrivate::Functions::GetActiveAttrib': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLsizei, GLsizei
      *, GLint *, GLenum *, char *)
      QOpenGLFunctionsPrivate::Functions::GetActiveUniform': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLuint
      *) QOpenGLFunctionsPrivate::Functions::GetAttachedShaders': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member GLint (*)(GLuint, const char *)
      QOpenGLFunctionsPrivate::Functions::GetAttribLocation': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetBufferParameteriv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLenum, GLint *)
      QOpenGLFunctionsPrivate::Functions::
      GetFramebufferAttachmentParameteriv': gives a type Python has no way to
      take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetProgramiv': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, GLsizei *, char
      *) QOpenGLFunctionsPrivate::Functions::GetProgramInfoLog': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetRenderbufferParameteriv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetShaderiv': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, GLsizei *, char
      *) QOpenGLFunctionsPrivate::Functions::GetShaderInfoLog': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint *, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetShaderPrecisionFormat': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, GLsizei *, char
      *) QOpenGLFunctionsPrivate::Functions::GetShaderSource': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLfloat *)
      QOpenGLFunctionsPrivate::Functions::GetUniformfv': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetUniformiv': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member GLint (*)(GLuint, const char *)
      QOpenGLFunctionsPrivate::Functions::GetUniformLocation': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLfloat *)
      QOpenGLFunctionsPrivate::Functions::GetVertexAttribfv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetVertexAttribiv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, void **)
      QOpenGLFunctionsPrivate::Functions::GetVertexAttribPointerv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member GLboolean (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::IsBuffer': gives a type Python has
      no way to take yet.
    - Qt's 'reads the data member GLboolean (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::IsFramebuffer': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member GLboolean (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::IsProgram': gives a type Python has
      no way to take yet.
    - Qt's 'reads the data member GLboolean (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::IsRenderbuffer': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member GLboolean (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::IsShader': gives a type Python has
      no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::LinkProgram': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)()
      QOpenGLFunctionsPrivate::Functions::ReleaseShaderCompiler': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLsizei, GLsizei)
      QOpenGLFunctionsPrivate::Functions::RenderbufferStorage': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLclampf, GLboolean)
      QOpenGLFunctionsPrivate::Functions::SampleCoverage': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, const GLuint *, GLenum,
      const void *, GLint) QOpenGLFunctionsPrivate::Functions::ShaderBinary':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, const char **,
      const GLint *) QOpenGLFunctionsPrivate::Functions::ShaderSource': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint, GLuint)
      QOpenGLFunctionsPrivate::Functions::StencilFuncSeparate': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint)
      QOpenGLFunctionsPrivate::Functions::StencilMaskSeparate': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLenum, GLenum)
      QOpenGLFunctionsPrivate::Functions::StencilOpSeparate': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLfloat)
      QOpenGLFunctionsPrivate::Functions::Uniform1f': gives a type Python has
      no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::Uniform1fv': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint)
      QOpenGLFunctionsPrivate::Functions::Uniform1i': gives a type Python has
      no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, const GLint *)
      QOpenGLFunctionsPrivate::Functions::Uniform1iv': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLfloat, GLfloat)
      QOpenGLFunctionsPrivate::Functions::Uniform2f': gives a type Python has
      no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::Uniform2fv': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLint)
      QOpenGLFunctionsPrivate::Functions::Uniform2i': gives a type Python has
      no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, const GLint *)
      QOpenGLFunctionsPrivate::Functions::Uniform2iv': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLfloat, GLfloat, GLfloat)
      QOpenGLFunctionsPrivate::Functions::Uniform3f': gives a type Python has
      no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::Uniform3fv': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLint, GLint)
      QOpenGLFunctionsPrivate::Functions::Uniform3i': gives a type Python has
      no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, const GLint *)
      QOpenGLFunctionsPrivate::Functions::Uniform3iv': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLfloat, GLfloat, GLfloat,
      GLfloat) QOpenGLFunctionsPrivate::Functions::Uniform4f': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::Uniform4fv': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLint, GLint, GLint)
      QOpenGLFunctionsPrivate::Functions::Uniform4i': gives a type Python has
      no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, const GLint *)
      QOpenGLFunctionsPrivate::Functions::Uniform4iv': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *) QOpenGLFunctionsPrivate::Functions::UniformMatrix2fv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *) QOpenGLFunctionsPrivate::Functions::UniformMatrix3fv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *) QOpenGLFunctionsPrivate::Functions::UniformMatrix4fv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::UseProgram': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::ValidateProgram': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLfloat)
      QOpenGLFunctionsPrivate::Functions::VertexAttrib1f': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::VertexAttrib1fv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLfloat, GLfloat)
      QOpenGLFunctionsPrivate::Functions::VertexAttrib2f': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::VertexAttrib2fv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat)
      QOpenGLFunctionsPrivate::Functions::VertexAttrib3f': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::VertexAttrib3fv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat,
      GLfloat) QOpenGLFunctionsPrivate::Functions::VertexAttrib4f': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::VertexAttrib4fv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLenum, GLboolean,
      GLsizei, const void *)
      QOpenGLFunctionsPrivate::Functions::VertexAttribPointer': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble)
      QOpenGLFunctionsPrivate::Functions::ClearDepth': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble, GLdouble)
      QOpenGLFunctionsPrivate::Functions::DepthRange': gives a type Python
      has no way to take yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctionsPrivate::Functions is created at the first use,
      not by 'QOpenGLFunctionsPrivate::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctionsPrivate::Functions back gives a
      copy the ritual made for Python, in a new cute
      QOpenGLFunctionsPrivate::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctionsPrivate::Functions'

    #  Qt's '~QOpenGLFunctionsPrivate::Functions()'. Naming it makes this a
    #  value class: Python owns every C++ QOpenGLFunctionsPrivate::Functions
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN23QOpenGLFunctionsPrivate9FunctionsD1Ev'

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
      Gives a new QOpenGLFunctionsPrivate::Functions made by Qt's copy
      constructor: a C++ QOpenGLFunctionsPrivate::Functions of its own, which
      Python owns, holding what this one holds.
      """
      return QOpenGLFunctionsPrivate.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctionsPrivate::Functions whole."""
      return QOpenGLFunctionsPrivate.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctionsPrivate::Functions::Functions()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctionsprivate-functions.html#Functions
      """
      #  QOpenGLFunctionsPrivate::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctionsPrivate.Functions, lambda: Rituals.call(
              'ritual_ZN23QOpenGLFunctionsPrivate9FunctionsC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QOpenGLFunctionsPrivate.Functions) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctionsPrivate::Functions::Functions(const
      QOpenGLFunctionsPrivate::Functions &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctionsprivate-functions.html#Functions

      Parameters
      ----------

      other : QOpenGLFunctionsPrivate.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctionsPrivate::Functions, which stays Python's own.
      """
      #  QOpenGLFunctionsPrivate::Functions::Functions(const
      #      QOpenGLFunctionsPrivate::Functions &other)
      self._noteCreation(
          QOpenGLFunctionsPrivate.Functions, lambda: Rituals.call(
              'ritual_ZN23QOpenGLFunctionsPrivate9FunctionsC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctionsPrivate'

  #  Qt's '~QOpenGLFunctionsPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QOpenGLFunctionsPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QOpenGLFunctionsPrivateD1Ev'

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

  def __copy__(self) -> QOpenGLFunctionsPrivate:
    """
    Gives a new QOpenGLFunctionsPrivate made by Qt's copy constructor: a C++
    QOpenGLFunctionsPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QOpenGLFunctionsPrivate(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctionsPrivate:
    """As '__copy__': C++ copies a QOpenGLFunctionsPrivate whole."""
    return QOpenGLFunctionsPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctionsPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLFunctionsPrivate::QOpenGLFunctionsPrivate(const
    QOpenGLFunctionsPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctionsprivate.html

    Parameters
    ----------

    other : QOpenGLFunctionsPrivate
      Passed on as a value: Qt reads the C++ QOpenGLFunctionsPrivate, which
      stays Python's own.
    """
    #  QOpenGLFunctionsPrivate::QOpenGLFunctionsPrivate(const
    #      QOpenGLFunctionsPrivate &other)
    self._noteCreation(QOpenGLFunctionsPrivate, lambda: Rituals.call(
        'ritual_ZN23QOpenGLFunctionsPrivateC1ERKS_', self._valueOf(other),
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
    Qt's 'void QOpenGLFunctionsPrivate::init(QOpenGLContext *context)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: expected '(' for function-style cast or type
    construction.
    """
    raise NotImplementedError(
        "'QOpenGLFunctionsPrivate.init' has no cute function yet. Qt's "
        "'void QOpenGLFunctionsPrivate::init(QOpenGLContext *context)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: expected '(' for function-style "
        "cast or type construction.")
