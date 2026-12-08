"""
QOpenGLFunctionsPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qopenglfunctions.h, Qt 6.12.0. Changes made here are lost, save
#  'init', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QOpenGLFunctionsPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpenGLFunctionsPrivate: a plain Python object
  standing in front of one C++ QOpenGLFunctionsPrivate.

  C++ hands a QOpenGLFunctionsPrivate around as a copy, so every C++
  QOpenGLFunctionsPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctionsPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'init'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLFunctionsPrivate::~QOpenGLFunctionsPrivate()': the
    destructor: Python removes its C++ QOpenGLFunctionsPrivate by it, and has
    no other use for it.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 Qt's library has no name for it, and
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
  - Qt's 'init', which Qt's library has no name for, is written by hand on
    a copy of Qt's code: 'functions.init(context)' fills the functions of
    the C++ object from the context, as Qt's does. It takes a
    QOpenGLContext only, and refuses anything else, None among them, with
    'TypeException': Qt asks the context for every function.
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
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QOpenGLFunctionsPrivate::Functions that Python can read are attributes,
    144 in all: 'BindTexture', 'BlendFunc', 'Clear', 'ClearColor',
    'ClearDepthf', 'ClearStencil', 'ColorMask', 'CopyTexImage2D',
    'CopyTexSubImage2D', 'CullFace', 'DeleteTextures', 'DepthFunc',
    'DepthMask', 'DepthRangef', 'Disable', 'DrawArrays', 'DrawElements',
    'Enable', 'Finish', 'Flush', 'FrontFace', 'GenTextures', 'GetBooleanv',
    'GetError', 'GetFloatv', 'GetIntegerv', 'GetString', 'GetTexParameterfv',
    'GetTexParameteriv', 'Hint', 'IsEnabled', 'IsTexture', 'LineWidth',
    'PixelStorei', 'PolygonOffset', 'ReadPixels', 'Scissor', 'StencilFunc',
    'StencilMask', 'StencilOp', 'TexImage2D', 'TexParameterf',
    'TexParameterfv', 'TexParameteri', 'TexParameteriv', 'TexSubImage2D',
    'Viewport', 'ActiveTexture', 'AttachShader', 'BindAttribLocation',
    'BindBuffer', 'BindFramebuffer', 'BindRenderbuffer', 'BlendColor',
    'BlendEquation', 'BlendEquationSeparate', 'BlendFuncSeparate',
    'BufferData', 'BufferSubData', 'CheckFramebufferStatus', 'CompileShader',
    'CompressedTexImage2D', 'CompressedTexSubImage2D', 'CreateProgram',
    'CreateShader', 'DeleteBuffers', 'DeleteFramebuffers', 'DeleteProgram',
    'DeleteRenderbuffers', 'DeleteShader', 'DetachShader',
    'DisableVertexAttribArray', 'EnableVertexAttribArray',
    'FramebufferRenderbuffer', 'FramebufferTexture2D', 'GenBuffers',
    'GenerateMipmap', 'GenFramebuffers', 'GenRenderbuffers',
    'GetActiveAttrib', 'GetActiveUniform', 'GetAttachedShaders',
    'GetAttribLocation', 'GetBufferParameteriv',
    'GetFramebufferAttachmentParameteriv', 'GetProgramiv',
    'GetProgramInfoLog', 'GetRenderbufferParameteriv', 'GetShaderiv',
    'GetShaderInfoLog', 'GetShaderPrecisionFormat', 'GetShaderSource',
    'GetUniformfv', 'GetUniformiv', 'GetUniformLocation',
    'GetVertexAttribfv', 'GetVertexAttribiv', 'GetVertexAttribPointerv',
    'IsBuffer', 'IsFramebuffer', 'IsProgram', 'IsRenderbuffer', 'IsShader',
    'LinkProgram', 'ReleaseShaderCompiler', 'RenderbufferStorage',
    'SampleCoverage', 'ShaderBinary', 'ShaderSource', 'StencilFuncSeparate',
    'StencilMaskSeparate', 'StencilOpSeparate', 'Uniform1f', 'Uniform1fv',
    'Uniform1i', 'Uniform1iv', 'Uniform2f', 'Uniform2fv', 'Uniform2i',
    'Uniform2iv', 'Uniform3f', 'Uniform3fv', 'Uniform3i', 'Uniform3iv',
    'Uniform4f', 'Uniform4fv', 'Uniform4i', 'Uniform4iv', 'UniformMatrix2fv',
    'UniformMatrix3fv', 'UniformMatrix4fv', 'UseProgram', 'ValidateProgram',
    'VertexAttrib1f', 'VertexAttrib1fv', 'VertexAttrib2f', 'VertexAttrib2fv',
    'VertexAttrib3f', 'VertexAttrib3fv', 'VertexAttrib4f', 'VertexAttrib4fv',
    'VertexAttribPointer', 'ClearDepth', 'DepthRange'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctionsPrivate::Functions::~Functions()': the
      destructor: Python removes its C++ QOpenGLFunctionsPrivate::Functions
      by it, and has no other use for it.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctionsPrivate::Functions::BindTexture': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum)
      QOpenGLFunctionsPrivate::Functions::BlendFunc': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLbitfield)
      QOpenGLFunctionsPrivate::Functions::Clear': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLclampf, GLclampf, GLclampf,
      GLclampf) QOpenGLFunctionsPrivate::Functions::ClearColor': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLclampf)
      QOpenGLFunctionsPrivate::Functions::ClearDepthf': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint)
      QOpenGLFunctionsPrivate::Functions::ClearStencil': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLboolean, GLboolean, GLboolean,
      GLboolean) QOpenGLFunctionsPrivate::Functions::ColorMask': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLenum, GLint,
      GLint, GLsizei, GLsizei, GLint)
      QOpenGLFunctionsPrivate::Functions::CopyTexImage2D': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLint,
      GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctionsPrivate::Functions::CopyTexSubImage2D': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::CullFace': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, const GLuint *)
      QOpenGLFunctionsPrivate::Functions::DeleteTextures': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::DepthFunc': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLboolean)
      QOpenGLFunctionsPrivate::Functions::DepthMask': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLclampf, GLclampf)
      QOpenGLFunctionsPrivate::Functions::DepthRangef': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::Disable': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLsizei)
      QOpenGLFunctionsPrivate::Functions::DrawArrays': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, const
      GLvoid *) QOpenGLFunctionsPrivate::Functions::DrawElements': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::Enable': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)()
      QOpenGLFunctionsPrivate::Functions::Finish': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)()
      QOpenGLFunctionsPrivate::Functions::Flush': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::FrontFace': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctionsPrivate::Functions::GenTextures': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLboolean *)
      QOpenGLFunctionsPrivate::Functions::GetBooleanv': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member GLenum (*)()
      QOpenGLFunctionsPrivate::Functions::GetError': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLfloat *)
      QOpenGLFunctionsPrivate::Functions::GetFloatv': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetIntegerv': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctionsPrivate::Functions::GetTexParameterfv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetTexParameteriv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum)
      QOpenGLFunctionsPrivate::Functions::Hint': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::IsEnabled': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::IsTexture': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat)
      QOpenGLFunctionsPrivate::Functions::LineWidth': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint)
      QOpenGLFunctionsPrivate::Functions::PixelStorei': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat)
      QOpenGLFunctionsPrivate::Functions::PolygonOffset': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLsizei, GLsizei,
      GLenum, GLenum, GLvoid *)
      QOpenGLFunctionsPrivate::Functions::ReadPixels': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctionsPrivate::Functions::Scissor': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLuint)
      QOpenGLFunctionsPrivate::Functions::StencilFunc': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::StencilMask': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum)
      QOpenGLFunctionsPrivate::Functions::StencilOp': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLsizei,
      GLsizei, GLint, GLenum, GLenum, const GLvoid *)
      QOpenGLFunctionsPrivate::Functions::TexImage2D': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLfloat)
      QOpenGLFunctionsPrivate::Functions::TexParameterf': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::TexParameterfv': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint)
      QOpenGLFunctionsPrivate::Functions::TexParameteri': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLint *)
      QOpenGLFunctionsPrivate::Functions::TexParameteriv': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLint,
      GLsizei, GLsizei, GLenum, GLenum, const GLvoid *)
      QOpenGLFunctionsPrivate::Functions::TexSubImage2D': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctionsPrivate::Functions::Viewport': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::ActiveTexture': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint)
      QOpenGLFunctionsPrivate::Functions::AttachShader': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, const char *)
      QOpenGLFunctionsPrivate::Functions::BindAttribLocation': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctionsPrivate::Functions::BindBuffer': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctionsPrivate::Functions::BindFramebuffer': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctionsPrivate::Functions::BindRenderbuffer': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLclampf, GLclampf, GLclampf,
      GLclampf) QOpenGLFunctionsPrivate::Functions::BlendColor': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::BlendEquation': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum)
      QOpenGLFunctionsPrivate::Functions::BlendEquationSeparate': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum, GLenum)
      QOpenGLFunctionsPrivate::Functions::BlendFuncSeparate': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, qopengl_GLsizeiptr, const
      void *, GLenum) QOpenGLFunctionsPrivate::Functions::BufferData': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, qopengl_GLintptr,
      qopengl_GLsizeiptr, const void *)
      QOpenGLFunctionsPrivate::Functions::BufferSubData': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member GLenum (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::CheckFramebufferStatus': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::CompileShader': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLenum, GLsizei,
      GLsizei, GLint, GLsizei, const void *)
      QOpenGLFunctionsPrivate::Functions::CompressedTexImage2D': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLint,
      GLsizei, GLsizei, GLenum, GLsizei, const void *)
      QOpenGLFunctionsPrivate::Functions::CompressedTexSubImage2D': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLuint (*)()
      QOpenGLFunctionsPrivate::Functions::CreateProgram': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member GLuint (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::CreateShader': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, const GLuint *)
      QOpenGLFunctionsPrivate::Functions::DeleteBuffers': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, const GLuint *)
      QOpenGLFunctionsPrivate::Functions::DeleteFramebuffers': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::DeleteProgram': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, const GLuint *)
      QOpenGLFunctionsPrivate::Functions::DeleteRenderbuffers': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::DeleteShader': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint)
      QOpenGLFunctionsPrivate::Functions::DetachShader': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::DisableVertexAttribArray': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::EnableVertexAttribArray': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum, GLuint)
      QOpenGLFunctionsPrivate::Functions::FramebufferRenderbuffer': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum, GLuint,
      GLint) QOpenGLFunctionsPrivate::Functions::FramebufferTexture2D': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctionsPrivate::Functions::GenBuffers': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::GenerateMipmap': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctionsPrivate::Functions::GenFramebuffers': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctionsPrivate::Functions::GenRenderbuffers': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLsizei, GLsizei
      *, GLint *, GLenum *, char *)
      QOpenGLFunctionsPrivate::Functions::GetActiveAttrib': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLsizei, GLsizei
      *, GLint *, GLenum *, char *)
      QOpenGLFunctionsPrivate::Functions::GetActiveUniform': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, GLsizei *,
      GLuint *) QOpenGLFunctionsPrivate::Functions::GetAttachedShaders': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLint (*)(GLuint, const char *)
      QOpenGLFunctionsPrivate::Functions::GetAttribLocation': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetBufferParameteriv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum, GLint *)
      QOpenGLFunctionsPrivate::Functions::
      GetFramebufferAttachmentParameteriv': a data member of a type Python
      has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetProgramiv': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, GLsizei *, char
      *) QOpenGLFunctionsPrivate::Functions::GetProgramInfoLog': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetRenderbufferParameteriv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetShaderiv': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, GLsizei *, char
      *) QOpenGLFunctionsPrivate::Functions::GetShaderInfoLog': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint *, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetShaderPrecisionFormat': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, GLsizei *, char
      *) QOpenGLFunctionsPrivate::Functions::GetShaderSource': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLfloat *)
      QOpenGLFunctionsPrivate::Functions::GetUniformfv': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetUniformiv': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member GLint (*)(GLuint, const char *)
      QOpenGLFunctionsPrivate::Functions::GetUniformLocation': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLfloat *)
      QOpenGLFunctionsPrivate::Functions::GetVertexAttribfv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetVertexAttribiv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, void **)
      QOpenGLFunctionsPrivate::Functions::GetVertexAttribPointerv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::IsBuffer': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::IsFramebuffer': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::IsProgram': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::IsRenderbuffer': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::IsShader': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::LinkProgram': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)()
      QOpenGLFunctionsPrivate::Functions::ReleaseShaderCompiler': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLsizei, GLsizei)
      QOpenGLFunctionsPrivate::Functions::RenderbufferStorage': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLclampf, GLboolean)
      QOpenGLFunctionsPrivate::Functions::SampleCoverage': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, const GLuint *, GLenum,
      const void *, GLint) QOpenGLFunctionsPrivate::Functions::ShaderBinary':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, const char **,
      const GLint *) QOpenGLFunctionsPrivate::Functions::ShaderSource': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint, GLuint)
      QOpenGLFunctionsPrivate::Functions::StencilFuncSeparate': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctionsPrivate::Functions::StencilMaskSeparate': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum, GLenum)
      QOpenGLFunctionsPrivate::Functions::StencilOpSeparate': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLfloat)
      QOpenGLFunctionsPrivate::Functions::Uniform1f': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::Uniform1fv': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint)
      QOpenGLFunctionsPrivate::Functions::Uniform1i': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLint *)
      QOpenGLFunctionsPrivate::Functions::Uniform1iv': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLfloat, GLfloat)
      QOpenGLFunctionsPrivate::Functions::Uniform2f': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::Uniform2fv': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLint)
      QOpenGLFunctionsPrivate::Functions::Uniform2i': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLint *)
      QOpenGLFunctionsPrivate::Functions::Uniform2iv': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLfloat, GLfloat, GLfloat)
      QOpenGLFunctionsPrivate::Functions::Uniform3f': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::Uniform3fv': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLint, GLint)
      QOpenGLFunctionsPrivate::Functions::Uniform3i': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLint *)
      QOpenGLFunctionsPrivate::Functions::Uniform3iv': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLfloat, GLfloat, GLfloat,
      GLfloat) QOpenGLFunctionsPrivate::Functions::Uniform4f': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::Uniform4fv': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLint, GLint,
      GLint) QOpenGLFunctionsPrivate::Functions::Uniform4i': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLint *)
      QOpenGLFunctionsPrivate::Functions::Uniform4iv': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *) QOpenGLFunctionsPrivate::Functions::UniformMatrix2fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *) QOpenGLFunctionsPrivate::Functions::UniformMatrix3fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *) QOpenGLFunctionsPrivate::Functions::UniformMatrix4fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::UseProgram': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::ValidateProgram': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLfloat)
      QOpenGLFunctionsPrivate::Functions::VertexAttrib1f': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::VertexAttrib1fv': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLfloat, GLfloat)
      QOpenGLFunctionsPrivate::Functions::VertexAttrib2f': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::VertexAttrib2fv': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLfloat, GLfloat,
      GLfloat) QOpenGLFunctionsPrivate::Functions::VertexAttrib3f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::VertexAttrib3fv': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLfloat, GLfloat,
      GLfloat, GLfloat) QOpenGLFunctionsPrivate::Functions::VertexAttrib4f':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::VertexAttrib4fv': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLenum, GLboolean,
      GLsizei, const void *)
      QOpenGLFunctionsPrivate::Functions::VertexAttribPointer': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble)
      QOpenGLFunctionsPrivate::Functions::ClearDepth': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble, GLdouble)
      QOpenGLFunctionsPrivate::Functions::DepthRange': a data member of a
      type Python has no way to hand over yet.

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
    #  The data members of Qt's QOpenGLFunctionsPrivate::Functions, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    BindTexture = Field()
    BlendFunc = Field()
    Clear = Field()
    ClearColor = Field()
    ClearDepthf = Field()
    ClearStencil = Field()
    ColorMask = Field()
    CopyTexImage2D = Field()
    CopyTexSubImage2D = Field()
    CullFace = Field()
    DeleteTextures = Field()
    DepthFunc = Field()
    DepthMask = Field()
    DepthRangef = Field()
    Disable = Field()
    DrawArrays = Field()
    DrawElements = Field()
    Enable = Field()
    Finish = Field()
    Flush = Field()
    FrontFace = Field()
    GenTextures = Field()
    GetBooleanv = Field()
    GetError = Field()
    GetFloatv = Field()
    GetIntegerv = Field()
    GetString = Field()
    GetTexParameterfv = Field()
    GetTexParameteriv = Field()
    Hint = Field()
    IsEnabled = Field()
    IsTexture = Field()
    LineWidth = Field()
    PixelStorei = Field()
    PolygonOffset = Field()
    ReadPixels = Field()
    Scissor = Field()
    StencilFunc = Field()
    StencilMask = Field()
    StencilOp = Field()
    TexImage2D = Field()
    TexParameterf = Field()
    TexParameterfv = Field()
    TexParameteri = Field()
    TexParameteriv = Field()
    TexSubImage2D = Field()
    Viewport = Field()
    ActiveTexture = Field()
    AttachShader = Field()
    BindAttribLocation = Field()
    BindBuffer = Field()
    BindFramebuffer = Field()
    BindRenderbuffer = Field()
    BlendColor = Field()
    BlendEquation = Field()
    BlendEquationSeparate = Field()
    BlendFuncSeparate = Field()
    BufferData = Field()
    BufferSubData = Field()
    CheckFramebufferStatus = Field()
    CompileShader = Field()
    CompressedTexImage2D = Field()
    CompressedTexSubImage2D = Field()
    CreateProgram = Field()
    CreateShader = Field()
    DeleteBuffers = Field()
    DeleteFramebuffers = Field()
    DeleteProgram = Field()
    DeleteRenderbuffers = Field()
    DeleteShader = Field()
    DetachShader = Field()
    DisableVertexAttribArray = Field()
    EnableVertexAttribArray = Field()
    FramebufferRenderbuffer = Field()
    FramebufferTexture2D = Field()
    GenBuffers = Field()
    GenerateMipmap = Field()
    GenFramebuffers = Field()
    GenRenderbuffers = Field()
    GetActiveAttrib = Field()
    GetActiveUniform = Field()
    GetAttachedShaders = Field()
    GetAttribLocation = Field()
    GetBufferParameteriv = Field()
    GetFramebufferAttachmentParameteriv = Field()
    GetProgramiv = Field()
    GetProgramInfoLog = Field()
    GetRenderbufferParameteriv = Field()
    GetShaderiv = Field()
    GetShaderInfoLog = Field()
    GetShaderPrecisionFormat = Field()
    GetShaderSource = Field()
    GetUniformfv = Field()
    GetUniformiv = Field()
    GetUniformLocation = Field()
    GetVertexAttribfv = Field()
    GetVertexAttribiv = Field()
    GetVertexAttribPointerv = Field()
    IsBuffer = Field()
    IsFramebuffer = Field()
    IsProgram = Field()
    IsRenderbuffer = Field()
    IsShader = Field()
    LinkProgram = Field()
    ReleaseShaderCompiler = Field()
    RenderbufferStorage = Field()
    SampleCoverage = Field()
    ShaderBinary = Field()
    ShaderSource = Field()
    StencilFuncSeparate = Field()
    StencilMaskSeparate = Field()
    StencilOpSeparate = Field()
    Uniform1f = Field()
    Uniform1fv = Field()
    Uniform1i = Field()
    Uniform1iv = Field()
    Uniform2f = Field()
    Uniform2fv = Field()
    Uniform2i = Field()
    Uniform2iv = Field()
    Uniform3f = Field()
    Uniform3fv = Field()
    Uniform3i = Field()
    Uniform3iv = Field()
    Uniform4f = Field()
    Uniform4fv = Field()
    Uniform4i = Field()
    Uniform4iv = Field()
    UniformMatrix2fv = Field()
    UniformMatrix3fv = Field()
    UniformMatrix4fv = Field()
    UseProgram = Field()
    ValidateProgram = Field()
    VertexAttrib1f = Field()
    VertexAttrib1fv = Field()
    VertexAttrib2f = Field()
    VertexAttrib2fv = Field()
    VertexAttrib3f = Field()
    VertexAttrib3fv = Field()
    VertexAttrib4f = Field()
    VertexAttrib4fv = Field()
    VertexAttribPointer = Field()
    ClearDepth = Field()
    DepthRange = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @BindTexture.GET
    def _getBindTexture(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctionsPrivate::Functions::BindTexture'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctionsPrivate::Functions::BindTexture
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions11BindTexture',
      )

    @BlendFunc.GET
    def _getBlendFunc(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum)
      QOpenGLFunctionsPrivate::Functions::BlendFunc'.
      """
      #  reads the data member void (*)(GLenum, GLenum)
      #      QOpenGLFunctionsPrivate::Functions::BlendFunc
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions9BlendFunc',
      )

    @Clear.GET
    def _getClear(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLbitfield)
      QOpenGLFunctionsPrivate::Functions::Clear'.
      """
      #  reads the data member void (*)(GLbitfield)
      #      QOpenGLFunctionsPrivate::Functions::Clear
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions5Clear',
      )

    @ClearColor.GET
    def _getClearColor(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLclampf, GLclampf, GLclampf,
      GLclampf) QOpenGLFunctionsPrivate::Functions::ClearColor'.
      """
      #  reads the data member void (*)(GLclampf, GLclampf, GLclampf,
      #      GLclampf) QOpenGLFunctionsPrivate::Functions::ClearColor
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions10ClearColor',
      )

    @ClearDepthf.GET
    def _getClearDepthf(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLclampf)
      QOpenGLFunctionsPrivate::Functions::ClearDepthf'.
      """
      #  reads the data member void (*)(GLclampf)
      #      QOpenGLFunctionsPrivate::Functions::ClearDepthf
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions11ClearDepthf',
      )

    @ClearStencil.GET
    def _getClearStencil(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint)
      QOpenGLFunctionsPrivate::Functions::ClearStencil'.
      """
      #  reads the data member void (*)(GLint)
      #      QOpenGLFunctionsPrivate::Functions::ClearStencil
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions12ClearStencil',
      )

    @ColorMask.GET
    def _getColorMask(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLboolean, GLboolean, GLboolean,
      GLboolean) QOpenGLFunctionsPrivate::Functions::ColorMask'.
      """
      #  reads the data member void (*)(GLboolean, GLboolean, GLboolean,
      #      GLboolean) QOpenGLFunctionsPrivate::Functions::ColorMask
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions9ColorMask',
      )

    @CopyTexImage2D.GET
    def _getCopyTexImage2D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLenum, GLint, GLint,
      GLsizei, GLsizei, GLint)
      QOpenGLFunctionsPrivate::Functions::CopyTexImage2D'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLenum, GLint, GLint,
      #      GLsizei, GLsizei, GLint)
      #      QOpenGLFunctionsPrivate::Functions::CopyTexImage2D
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions14CopyTexImage2D',
      )

    @CopyTexSubImage2D.GET
    def _getCopyTexSubImage2D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLint, GLint,
      GLint, GLsizei, GLsizei)
      QOpenGLFunctionsPrivate::Functions::CopyTexSubImage2D'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
      #      GLint, GLsizei, GLsizei)
      #      QOpenGLFunctionsPrivate::Functions::CopyTexSubImage2D
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions17CopyTexSubImage2'
          'D',
      )

    @CullFace.GET
    def _getCullFace(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::CullFace'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctionsPrivate::Functions::CullFace
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions8CullFace',
      )

    @DeleteTextures.GET
    def _getDeleteTextures(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, const GLuint *)
      QOpenGLFunctionsPrivate::Functions::DeleteTextures'.
      """
      #  reads the data member void (*)(GLsizei, const GLuint *)
      #      QOpenGLFunctionsPrivate::Functions::DeleteTextures
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions14DeleteTextures',
      )

    @DepthFunc.GET
    def _getDepthFunc(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::DepthFunc'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctionsPrivate::Functions::DepthFunc
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions9DepthFunc',
      )

    @DepthMask.GET
    def _getDepthMask(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLboolean)
      QOpenGLFunctionsPrivate::Functions::DepthMask'.
      """
      #  reads the data member void (*)(GLboolean)
      #      QOpenGLFunctionsPrivate::Functions::DepthMask
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions9DepthMask',
      )

    @DepthRangef.GET
    def _getDepthRangef(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLclampf, GLclampf)
      QOpenGLFunctionsPrivate::Functions::DepthRangef'.
      """
      #  reads the data member void (*)(GLclampf, GLclampf)
      #      QOpenGLFunctionsPrivate::Functions::DepthRangef
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions11DepthRangef',
      )

    @Disable.GET
    def _getDisable(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::Disable'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctionsPrivate::Functions::Disable
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions7Disable',
      )

    @DrawArrays.GET
    def _getDrawArrays(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLsizei)
      QOpenGLFunctionsPrivate::Functions::DrawArrays'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLsizei)
      #      QOpenGLFunctionsPrivate::Functions::DrawArrays
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions10DrawArrays',
      )

    @DrawElements.GET
    def _getDrawElements(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, const GLvoid
      *) QOpenGLFunctionsPrivate::Functions::DrawElements'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLenum, const GLvoid
      #      *) QOpenGLFunctionsPrivate::Functions::DrawElements
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions12DrawElements',
      )

    @Enable.GET
    def _getEnable(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::Enable'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctionsPrivate::Functions::Enable
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions6Enable',
      )

    @Finish.GET
    def _getFinish(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)()
      QOpenGLFunctionsPrivate::Functions::Finish'.
      """
      #  reads the data member void (*)()
      #      QOpenGLFunctionsPrivate::Functions::Finish
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions6Finish',
      )

    @Flush.GET
    def _getFlush(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)()
      QOpenGLFunctionsPrivate::Functions::Flush'.
      """
      #  reads the data member void (*)()
      #      QOpenGLFunctionsPrivate::Functions::Flush
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions5Flush',
      )

    @FrontFace.GET
    def _getFrontFace(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::FrontFace'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctionsPrivate::Functions::FrontFace
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions9FrontFace',
      )

    @GenTextures.GET
    def _getGenTextures(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLuint *)
      QOpenGLFunctionsPrivate::Functions::GenTextures'.
      """
      #  reads the data member void (*)(GLsizei, GLuint *)
      #      QOpenGLFunctionsPrivate::Functions::GenTextures
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions11GenTextures',
      )

    @GetBooleanv.GET
    def _getGetBooleanv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLboolean *)
      QOpenGLFunctionsPrivate::Functions::GetBooleanv'.
      """
      #  reads the data member void (*)(GLenum, GLboolean *)
      #      QOpenGLFunctionsPrivate::Functions::GetBooleanv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions11GetBooleanv',
      )

    @GetError.GET
    def _getGetError(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLenum (*)()
      QOpenGLFunctionsPrivate::Functions::GetError'.
      """
      #  reads the data member GLenum (*)()
      #      QOpenGLFunctionsPrivate::Functions::GetError
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions8GetError',
      )

    @GetFloatv.GET
    def _getGetFloatv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLfloat *)
      QOpenGLFunctionsPrivate::Functions::GetFloatv'.
      """
      #  reads the data member void (*)(GLenum, GLfloat *)
      #      QOpenGLFunctionsPrivate::Functions::GetFloatv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions9GetFloatv',
      )

    @GetIntegerv.GET
    def _getGetIntegerv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetIntegerv'.
      """
      #  reads the data member void (*)(GLenum, GLint *)
      #      QOpenGLFunctionsPrivate::Functions::GetIntegerv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions11GetIntegerv',
      )

    @GetString.GET
    def _getGetString(self) -> Optional[int]:
      """
      Reads Qt's data member 'const GLubyte *(*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::GetString'.
      """
      #  reads the data member const GLubyte *(*)(GLenum)
      #      QOpenGLFunctionsPrivate::Functions::GetString
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions9GetString',
      )

    @GetTexParameterfv.GET
    def _getGetTexParameterfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctionsPrivate::Functions::GetTexParameterfv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLfloat *)
      #      QOpenGLFunctionsPrivate::Functions::GetTexParameterfv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions17GetTexParameterf'
          'v',
      )

    @GetTexParameteriv.GET
    def _getGetTexParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetTexParameteriv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint *)
      #      QOpenGLFunctionsPrivate::Functions::GetTexParameteriv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions17GetTexParameteri'
          'v',
      )

    @Hint.GET
    def _getHint(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum)
      QOpenGLFunctionsPrivate::Functions::Hint'.
      """
      #  reads the data member void (*)(GLenum, GLenum)
      #      QOpenGLFunctionsPrivate::Functions::Hint
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions4Hint',
      )

    @IsEnabled.GET
    def _getIsEnabled(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::IsEnabled'.
      """
      #  reads the data member GLboolean (*)(GLenum)
      #      QOpenGLFunctionsPrivate::Functions::IsEnabled
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions9IsEnabled',
      )

    @IsTexture.GET
    def _getIsTexture(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::IsTexture'.
      """
      #  reads the data member GLboolean (*)(GLuint)
      #      QOpenGLFunctionsPrivate::Functions::IsTexture
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions9IsTexture',
      )

    @LineWidth.GET
    def _getLineWidth(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat)
      QOpenGLFunctionsPrivate::Functions::LineWidth'.
      """
      #  reads the data member void (*)(GLfloat)
      #      QOpenGLFunctionsPrivate::Functions::LineWidth
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions9LineWidth',
      )

    @PixelStorei.GET
    def _getPixelStorei(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint)
      QOpenGLFunctionsPrivate::Functions::PixelStorei'.
      """
      #  reads the data member void (*)(GLenum, GLint)
      #      QOpenGLFunctionsPrivate::Functions::PixelStorei
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions11PixelStorei',
      )

    @PolygonOffset.GET
    def _getPolygonOffset(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat)
      QOpenGLFunctionsPrivate::Functions::PolygonOffset'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat)
      #      QOpenGLFunctionsPrivate::Functions::PolygonOffset
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions13PolygonOffset',
      )

    @ReadPixels.GET
    def _getReadPixels(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLsizei, GLsizei,
      GLenum, GLenum, GLvoid *)
      QOpenGLFunctionsPrivate::Functions::ReadPixels'.
      """
      #  reads the data member void (*)(GLint, GLint, GLsizei, GLsizei,
      #      GLenum, GLenum, GLvoid *)
      #      QOpenGLFunctionsPrivate::Functions::ReadPixels
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions10ReadPixels',
      )

    @Scissor.GET
    def _getScissor(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctionsPrivate::Functions::Scissor'.
      """
      #  reads the data member void (*)(GLint, GLint, GLsizei, GLsizei)
      #      QOpenGLFunctionsPrivate::Functions::Scissor
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions7Scissor',
      )

    @StencilFunc.GET
    def _getStencilFunc(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLuint)
      QOpenGLFunctionsPrivate::Functions::StencilFunc'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLuint)
      #      QOpenGLFunctionsPrivate::Functions::StencilFunc
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions11StencilFunc',
      )

    @StencilMask.GET
    def _getStencilMask(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::StencilMask'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctionsPrivate::Functions::StencilMask
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions11StencilMask',
      )

    @StencilOp.GET
    def _getStencilOp(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum)
      QOpenGLFunctionsPrivate::Functions::StencilOp'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLenum)
      #      QOpenGLFunctionsPrivate::Functions::StencilOp
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions9StencilOp',
      )

    @TexImage2D.GET
    def _getTexImage2D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLsizei,
      GLsizei, GLint, GLenum, GLenum, const GLvoid *)
      QOpenGLFunctionsPrivate::Functions::TexImage2D'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLint, GLsizei,
      #      GLsizei, GLint, GLenum, GLenum, const GLvoid *)
      #      QOpenGLFunctionsPrivate::Functions::TexImage2D
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions10TexImage2D',
      )

    @TexParameterf.GET
    def _getTexParameterf(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLfloat)
      QOpenGLFunctionsPrivate::Functions::TexParameterf'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLfloat)
      #      QOpenGLFunctionsPrivate::Functions::TexParameterf
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions13TexParameterf',
      )

    @TexParameterfv.GET
    def _getTexParameterfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::TexParameterfv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLfloat *)
      #      QOpenGLFunctionsPrivate::Functions::TexParameterfv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions14TexParameterfv',
      )

    @TexParameteri.GET
    def _getTexParameteri(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint)
      QOpenGLFunctionsPrivate::Functions::TexParameteri'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint)
      #      QOpenGLFunctionsPrivate::Functions::TexParameteri
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions13TexParameteri',
      )

    @TexParameteriv.GET
    def _getTexParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLint *)
      QOpenGLFunctionsPrivate::Functions::TexParameteriv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLint *)
      #      QOpenGLFunctionsPrivate::Functions::TexParameteriv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions14TexParameteriv',
      )

    @TexSubImage2D.GET
    def _getTexSubImage2D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLint, GLsizei,
      GLsizei, GLenum, GLenum, const GLvoid *)
      QOpenGLFunctionsPrivate::Functions::TexSubImage2D'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLsizei,
      #      GLsizei, GLenum, GLenum, const GLvoid *)
      #      QOpenGLFunctionsPrivate::Functions::TexSubImage2D
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions13TexSubImage2D',
      )

    @Viewport.GET
    def _getViewport(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctionsPrivate::Functions::Viewport'.
      """
      #  reads the data member void (*)(GLint, GLint, GLsizei, GLsizei)
      #      QOpenGLFunctionsPrivate::Functions::Viewport
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions8Viewport',
      )

    @ActiveTexture.GET
    def _getActiveTexture(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::ActiveTexture'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctionsPrivate::Functions::ActiveTexture
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions13ActiveTexture',
      )

    @AttachShader.GET
    def _getAttachShader(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint)
      QOpenGLFunctionsPrivate::Functions::AttachShader'.
      """
      #  reads the data member void (*)(GLuint, GLuint)
      #      QOpenGLFunctionsPrivate::Functions::AttachShader
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions12AttachShader',
      )

    @BindAttribLocation.GET
    def _getBindAttribLocation(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, const char *)
      QOpenGLFunctionsPrivate::Functions::BindAttribLocation'.
      """
      #  reads the data member void (*)(GLuint, GLuint, const char *)
      #      QOpenGLFunctionsPrivate::Functions::BindAttribLocation
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions18BindAttribLocati'
          'on',
      )

    @BindBuffer.GET
    def _getBindBuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctionsPrivate::Functions::BindBuffer'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctionsPrivate::Functions::BindBuffer
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions10BindBuffer',
      )

    @BindFramebuffer.GET
    def _getBindFramebuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctionsPrivate::Functions::BindFramebuffer'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctionsPrivate::Functions::BindFramebuffer
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions15BindFramebuffer',
      )

    @BindRenderbuffer.GET
    def _getBindRenderbuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctionsPrivate::Functions::BindRenderbuffer'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctionsPrivate::Functions::BindRenderbuffer
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions16BindRenderbuffer',
      )

    @BlendColor.GET
    def _getBlendColor(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLclampf, GLclampf, GLclampf,
      GLclampf) QOpenGLFunctionsPrivate::Functions::BlendColor'.
      """
      #  reads the data member void (*)(GLclampf, GLclampf, GLclampf,
      #      GLclampf) QOpenGLFunctionsPrivate::Functions::BlendColor
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions10BlendColor',
      )

    @BlendEquation.GET
    def _getBlendEquation(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::BlendEquation'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctionsPrivate::Functions::BlendEquation
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions13BlendEquation',
      )

    @BlendEquationSeparate.GET
    def _getBlendEquationSeparate(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum)
      QOpenGLFunctionsPrivate::Functions::BlendEquationSeparate'.
      """
      #  reads the data member void (*)(GLenum, GLenum)
      #      QOpenGLFunctionsPrivate::Functions::BlendEquationSeparate
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions21BlendEquationSep'
          'arate',
      )

    @BlendFuncSeparate.GET
    def _getBlendFuncSeparate(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum, GLenum)
      QOpenGLFunctionsPrivate::Functions::BlendFuncSeparate'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLenum, GLenum)
      #      QOpenGLFunctionsPrivate::Functions::BlendFuncSeparate
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions17BlendFuncSeparat'
          'e',
      )

    @BufferData.GET
    def _getBufferData(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, qopengl_GLsizeiptr, const void
      *, GLenum) QOpenGLFunctionsPrivate::Functions::BufferData'.
      """
      #  reads the data member void (*)(GLenum, qopengl_GLsizeiptr, const
      #      void *, GLenum) QOpenGLFunctionsPrivate::Functions::BufferData
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions10BufferData',
      )

    @BufferSubData.GET
    def _getBufferSubData(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, qopengl_GLintptr,
      qopengl_GLsizeiptr, const void *)
      QOpenGLFunctionsPrivate::Functions::BufferSubData'.
      """
      #  reads the data member void (*)(GLenum, qopengl_GLintptr,
      #      qopengl_GLsizeiptr, const void *)
      #      QOpenGLFunctionsPrivate::Functions::BufferSubData
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions13BufferSubData',
      )

    @CheckFramebufferStatus.GET
    def _getCheckFramebufferStatus(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLenum (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::CheckFramebufferStatus'.
      """
      #  reads the data member GLenum (*)(GLenum)
      #      QOpenGLFunctionsPrivate::Functions::CheckFramebufferStatus
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions22CheckFramebuffer'
          'Status',
      )

    @CompileShader.GET
    def _getCompileShader(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::CompileShader'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctionsPrivate::Functions::CompileShader
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions13CompileShader',
      )

    @CompressedTexImage2D.GET
    def _getCompressedTexImage2D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLenum, GLsizei,
      GLsizei, GLint, GLsizei, const void *)
      QOpenGLFunctionsPrivate::Functions::CompressedTexImage2D'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLenum, GLsizei,
      #      GLsizei, GLint, GLsizei, const void *)
      #      QOpenGLFunctionsPrivate::Functions::CompressedTexImage2D
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions20CompressedTexIma'
          'ge2D',
      )

    @CompressedTexSubImage2D.GET
    def _getCompressedTexSubImage2D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLint, GLsizei,
      GLsizei, GLenum, GLsizei, const void *)
      QOpenGLFunctionsPrivate::Functions::CompressedTexSubImage2D'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLsizei,
      #      GLsizei, GLenum, GLsizei, const void *)
      #      QOpenGLFunctionsPrivate::Functions::CompressedTexSubImage2D
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions23CompressedTexSub'
          'Image2D',
      )

    @CreateProgram.GET
    def _getCreateProgram(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLuint (*)()
      QOpenGLFunctionsPrivate::Functions::CreateProgram'.
      """
      #  reads the data member GLuint (*)()
      #      QOpenGLFunctionsPrivate::Functions::CreateProgram
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions13CreateProgram',
      )

    @CreateShader.GET
    def _getCreateShader(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLuint (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::CreateShader'.
      """
      #  reads the data member GLuint (*)(GLenum)
      #      QOpenGLFunctionsPrivate::Functions::CreateShader
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions12CreateShader',
      )

    @DeleteBuffers.GET
    def _getDeleteBuffers(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, const GLuint *)
      QOpenGLFunctionsPrivate::Functions::DeleteBuffers'.
      """
      #  reads the data member void (*)(GLsizei, const GLuint *)
      #      QOpenGLFunctionsPrivate::Functions::DeleteBuffers
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions13DeleteBuffers',
      )

    @DeleteFramebuffers.GET
    def _getDeleteFramebuffers(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, const GLuint *)
      QOpenGLFunctionsPrivate::Functions::DeleteFramebuffers'.
      """
      #  reads the data member void (*)(GLsizei, const GLuint *)
      #      QOpenGLFunctionsPrivate::Functions::DeleteFramebuffers
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions18DeleteFramebuffe'
          'rs',
      )

    @DeleteProgram.GET
    def _getDeleteProgram(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::DeleteProgram'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctionsPrivate::Functions::DeleteProgram
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions13DeleteProgram',
      )

    @DeleteRenderbuffers.GET
    def _getDeleteRenderbuffers(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, const GLuint *)
      QOpenGLFunctionsPrivate::Functions::DeleteRenderbuffers'.
      """
      #  reads the data member void (*)(GLsizei, const GLuint *)
      #      QOpenGLFunctionsPrivate::Functions::DeleteRenderbuffers
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions19DeleteRenderbuff'
          'ers',
      )

    @DeleteShader.GET
    def _getDeleteShader(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::DeleteShader'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctionsPrivate::Functions::DeleteShader
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions12DeleteShader',
      )

    @DetachShader.GET
    def _getDetachShader(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint)
      QOpenGLFunctionsPrivate::Functions::DetachShader'.
      """
      #  reads the data member void (*)(GLuint, GLuint)
      #      QOpenGLFunctionsPrivate::Functions::DetachShader
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions12DetachShader',
      )

    @DisableVertexAttribArray.GET
    def _getDisableVertexAttribArray(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::DisableVertexAttribArray'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctionsPrivate::Functions::DisableVertexAttribArray
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions24DisableVertexAtt'
          'ribArray',
      )

    @EnableVertexAttribArray.GET
    def _getEnableVertexAttribArray(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::EnableVertexAttribArray'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctionsPrivate::Functions::EnableVertexAttribArray
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions23EnableVertexAttr'
          'ibArray',
      )

    @FramebufferRenderbuffer.GET
    def _getFramebufferRenderbuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum, GLuint)
      QOpenGLFunctionsPrivate::Functions::FramebufferRenderbuffer'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLenum, GLuint)
      #      QOpenGLFunctionsPrivate::Functions::FramebufferRenderbuffer
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions23FramebufferRende'
          'rbuffer',
      )

    @FramebufferTexture2D.GET
    def _getFramebufferTexture2D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum, GLuint, GLint)
      QOpenGLFunctionsPrivate::Functions::FramebufferTexture2D'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLenum, GLuint,
      #      GLint) QOpenGLFunctionsPrivate::Functions::FramebufferTexture2D
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions20FramebufferTextu'
          're2D',
      )

    @GenBuffers.GET
    def _getGenBuffers(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLuint *)
      QOpenGLFunctionsPrivate::Functions::GenBuffers'.
      """
      #  reads the data member void (*)(GLsizei, GLuint *)
      #      QOpenGLFunctionsPrivate::Functions::GenBuffers
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions10GenBuffers',
      )

    @GenerateMipmap.GET
    def _getGenerateMipmap(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctionsPrivate::Functions::GenerateMipmap'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctionsPrivate::Functions::GenerateMipmap
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions14GenerateMipmap',
      )

    @GenFramebuffers.GET
    def _getGenFramebuffers(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLuint *)
      QOpenGLFunctionsPrivate::Functions::GenFramebuffers'.
      """
      #  reads the data member void (*)(GLsizei, GLuint *)
      #      QOpenGLFunctionsPrivate::Functions::GenFramebuffers
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions15GenFramebuffers',
      )

    @GenRenderbuffers.GET
    def _getGenRenderbuffers(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLuint *)
      QOpenGLFunctionsPrivate::Functions::GenRenderbuffers'.
      """
      #  reads the data member void (*)(GLsizei, GLuint *)
      #      QOpenGLFunctionsPrivate::Functions::GenRenderbuffers
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions16GenRenderbuffers',
      )

    @GetActiveAttrib.GET
    def _getGetActiveAttrib(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLsizei, GLsizei *,
      GLint *, GLenum *, char *)
      QOpenGLFunctionsPrivate::Functions::GetActiveAttrib'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *,
      #      GLint *, GLenum *, char *)
      #      QOpenGLFunctionsPrivate::Functions::GetActiveAttrib
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions15GetActiveAttrib',
      )

    @GetActiveUniform.GET
    def _getGetActiveUniform(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLsizei, GLsizei *,
      GLint *, GLenum *, char *)
      QOpenGLFunctionsPrivate::Functions::GetActiveUniform'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *,
      #      GLint *, GLenum *, char *)
      #      QOpenGLFunctionsPrivate::Functions::GetActiveUniform
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions16GetActiveUniform',
      )

    @GetAttachedShaders.GET
    def _getGetAttachedShaders(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, GLsizei *, GLuint *)
      QOpenGLFunctionsPrivate::Functions::GetAttachedShaders'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLuint *)
      #      QOpenGLFunctionsPrivate::Functions::GetAttachedShaders
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions18GetAttachedShade'
          'rs',
      )

    @GetAttribLocation.GET
    def _getGetAttribLocation(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLint (*)(GLuint, const char *)
      QOpenGLFunctionsPrivate::Functions::GetAttribLocation'.
      """
      #  reads the data member GLint (*)(GLuint, const char *)
      #      QOpenGLFunctionsPrivate::Functions::GetAttribLocation
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions17GetAttribLocatio'
          'n',
      )

    @GetBufferParameteriv.GET
    def _getGetBufferParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetBufferParameteriv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint *)
      #      QOpenGLFunctionsPrivate::Functions::GetBufferParameteriv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions20GetBufferParamet'
          'eriv',
      )

    @GetFramebufferAttachmentParameteriv.GET
    def _getGetFramebufferAttachmentParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetFramebufferAttachmentParameteriv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLenum, GLint *)
      #      QOpenGLFunctionsPrivate::Functions::
      #      GetFramebufferAttachmentParameteriv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions35GetFramebufferAt'
          'tachmentParameteriv',
      )

    @GetProgramiv.GET
    def _getGetProgramiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetProgramiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint *)
      #      QOpenGLFunctionsPrivate::Functions::GetProgramiv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions12GetProgramiv',
      )

    @GetProgramInfoLog.GET
    def _getGetProgramInfoLog(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, GLsizei *, char *)
      QOpenGLFunctionsPrivate::Functions::GetProgramInfoLog'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, GLsizei *, char *)
      #      QOpenGLFunctionsPrivate::Functions::GetProgramInfoLog
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions17GetProgramInfoLo'
          'g',
      )

    @GetRenderbufferParameteriv.GET
    def _getGetRenderbufferParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetRenderbufferParameteriv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint *)
      #      QOpenGLFunctionsPrivate::Functions::GetRenderbufferParameteriv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions26GetRenderbufferP'
          'arameteriv',
      )

    @GetShaderiv.GET
    def _getGetShaderiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetShaderiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint *)
      #      QOpenGLFunctionsPrivate::Functions::GetShaderiv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions11GetShaderiv',
      )

    @GetShaderInfoLog.GET
    def _getGetShaderInfoLog(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, GLsizei *, char *)
      QOpenGLFunctionsPrivate::Functions::GetShaderInfoLog'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, GLsizei *, char *)
      #      QOpenGLFunctionsPrivate::Functions::GetShaderInfoLog
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions16GetShaderInfoLog',
      )

    @GetShaderPrecisionFormat.GET
    def _getGetShaderPrecisionFormat(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint *, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetShaderPrecisionFormat'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint *, GLint *)
      #      QOpenGLFunctionsPrivate::Functions::GetShaderPrecisionFormat
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions24GetShaderPrecisi'
          'onFormat',
      )

    @GetShaderSource.GET
    def _getGetShaderSource(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, GLsizei *, char *)
      QOpenGLFunctionsPrivate::Functions::GetShaderSource'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, GLsizei *, char *)
      #      QOpenGLFunctionsPrivate::Functions::GetShaderSource
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions15GetShaderSource',
      )

    @GetUniformfv.GET
    def _getGetUniformfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLfloat *)
      QOpenGLFunctionsPrivate::Functions::GetUniformfv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLfloat *)
      #      QOpenGLFunctionsPrivate::Functions::GetUniformfv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions12GetUniformfv',
      )

    @GetUniformiv.GET
    def _getGetUniformiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetUniformiv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint *)
      #      QOpenGLFunctionsPrivate::Functions::GetUniformiv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions12GetUniformiv',
      )

    @GetUniformLocation.GET
    def _getGetUniformLocation(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLint (*)(GLuint, const char *)
      QOpenGLFunctionsPrivate::Functions::GetUniformLocation'.
      """
      #  reads the data member GLint (*)(GLuint, const char *)
      #      QOpenGLFunctionsPrivate::Functions::GetUniformLocation
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions18GetUniformLocati'
          'on',
      )

    @GetVertexAttribfv.GET
    def _getGetVertexAttribfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLfloat *)
      QOpenGLFunctionsPrivate::Functions::GetVertexAttribfv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLfloat *)
      #      QOpenGLFunctionsPrivate::Functions::GetVertexAttribfv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions17GetVertexAttribf'
          'v',
      )

    @GetVertexAttribiv.GET
    def _getGetVertexAttribiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctionsPrivate::Functions::GetVertexAttribiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint *)
      #      QOpenGLFunctionsPrivate::Functions::GetVertexAttribiv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions17GetVertexAttribi'
          'v',
      )

    @GetVertexAttribPointerv.GET
    def _getGetVertexAttribPointerv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, void **)
      QOpenGLFunctionsPrivate::Functions::GetVertexAttribPointerv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, void **)
      #      QOpenGLFunctionsPrivate::Functions::GetVertexAttribPointerv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions23GetVertexAttribP'
          'ointerv',
      )

    @IsBuffer.GET
    def _getIsBuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::IsBuffer'.
      """
      #  reads the data member GLboolean (*)(GLuint)
      #      QOpenGLFunctionsPrivate::Functions::IsBuffer
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions8IsBuffer',
      )

    @IsFramebuffer.GET
    def _getIsFramebuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::IsFramebuffer'.
      """
      #  reads the data member GLboolean (*)(GLuint)
      #      QOpenGLFunctionsPrivate::Functions::IsFramebuffer
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions13IsFramebuffer',
      )

    @IsProgram.GET
    def _getIsProgram(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::IsProgram'.
      """
      #  reads the data member GLboolean (*)(GLuint)
      #      QOpenGLFunctionsPrivate::Functions::IsProgram
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions9IsProgram',
      )

    @IsRenderbuffer.GET
    def _getIsRenderbuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::IsRenderbuffer'.
      """
      #  reads the data member GLboolean (*)(GLuint)
      #      QOpenGLFunctionsPrivate::Functions::IsRenderbuffer
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions14IsRenderbuffer',
      )

    @IsShader.GET
    def _getIsShader(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::IsShader'.
      """
      #  reads the data member GLboolean (*)(GLuint)
      #      QOpenGLFunctionsPrivate::Functions::IsShader
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions8IsShader',
      )

    @LinkProgram.GET
    def _getLinkProgram(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::LinkProgram'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctionsPrivate::Functions::LinkProgram
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions11LinkProgram',
      )

    @ReleaseShaderCompiler.GET
    def _getReleaseShaderCompiler(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)()
      QOpenGLFunctionsPrivate::Functions::ReleaseShaderCompiler'.
      """
      #  reads the data member void (*)()
      #      QOpenGLFunctionsPrivate::Functions::ReleaseShaderCompiler
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions21ReleaseShaderCom'
          'piler',
      )

    @RenderbufferStorage.GET
    def _getRenderbufferStorage(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLsizei, GLsizei)
      QOpenGLFunctionsPrivate::Functions::RenderbufferStorage'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLsizei, GLsizei)
      #      QOpenGLFunctionsPrivate::Functions::RenderbufferStorage
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions19RenderbufferStor'
          'age',
      )

    @SampleCoverage.GET
    def _getSampleCoverage(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLclampf, GLboolean)
      QOpenGLFunctionsPrivate::Functions::SampleCoverage'.
      """
      #  reads the data member void (*)(GLclampf, GLboolean)
      #      QOpenGLFunctionsPrivate::Functions::SampleCoverage
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions14SampleCoverage',
      )

    @ShaderBinary.GET
    def _getShaderBinary(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, const GLuint *, GLenum, const
      void *, GLint) QOpenGLFunctionsPrivate::Functions::ShaderBinary'.
      """
      #  reads the data member void (*)(GLint, const GLuint *, GLenum, const
      #      void *, GLint) QOpenGLFunctionsPrivate::Functions::ShaderBinary
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions12ShaderBinary',
      )

    @ShaderSource.GET
    def _getShaderSource(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, const char **, const
      GLint *) QOpenGLFunctionsPrivate::Functions::ShaderSource'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, const char **, const
      #      GLint *) QOpenGLFunctionsPrivate::Functions::ShaderSource
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions12ShaderSource',
      )

    @StencilFuncSeparate.GET
    def _getStencilFuncSeparate(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint, GLuint)
      QOpenGLFunctionsPrivate::Functions::StencilFuncSeparate'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint, GLuint)
      #      QOpenGLFunctionsPrivate::Functions::StencilFuncSeparate
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions19StencilFuncSepar'
          'ate',
      )

    @StencilMaskSeparate.GET
    def _getStencilMaskSeparate(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctionsPrivate::Functions::StencilMaskSeparate'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctionsPrivate::Functions::StencilMaskSeparate
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions19StencilMaskSepar'
          'ate',
      )

    @StencilOpSeparate.GET
    def _getStencilOpSeparate(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum, GLenum)
      QOpenGLFunctionsPrivate::Functions::StencilOpSeparate'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLenum, GLenum)
      #      QOpenGLFunctionsPrivate::Functions::StencilOpSeparate
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions17StencilOpSeparat'
          'e',
      )

    @Uniform1f.GET
    def _getUniform1f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLfloat)
      QOpenGLFunctionsPrivate::Functions::Uniform1f'.
      """
      #  reads the data member void (*)(GLint, GLfloat)
      #      QOpenGLFunctionsPrivate::Functions::Uniform1f
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions9Uniform1f',
      )

    @Uniform1fv.GET
    def _getUniform1fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::Uniform1fv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLfloat *)
      #      QOpenGLFunctionsPrivate::Functions::Uniform1fv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions10Uniform1fv',
      )

    @Uniform1i.GET
    def _getUniform1i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint)
      QOpenGLFunctionsPrivate::Functions::Uniform1i'.
      """
      #  reads the data member void (*)(GLint, GLint)
      #      QOpenGLFunctionsPrivate::Functions::Uniform1i
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions9Uniform1i',
      )

    @Uniform1iv.GET
    def _getUniform1iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLint *)
      QOpenGLFunctionsPrivate::Functions::Uniform1iv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLint *)
      #      QOpenGLFunctionsPrivate::Functions::Uniform1iv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions10Uniform1iv',
      )

    @Uniform2f.GET
    def _getUniform2f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLfloat, GLfloat)
      QOpenGLFunctionsPrivate::Functions::Uniform2f'.
      """
      #  reads the data member void (*)(GLint, GLfloat, GLfloat)
      #      QOpenGLFunctionsPrivate::Functions::Uniform2f
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions9Uniform2f',
      )

    @Uniform2fv.GET
    def _getUniform2fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::Uniform2fv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLfloat *)
      #      QOpenGLFunctionsPrivate::Functions::Uniform2fv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions10Uniform2fv',
      )

    @Uniform2i.GET
    def _getUniform2i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLint)
      QOpenGLFunctionsPrivate::Functions::Uniform2i'.
      """
      #  reads the data member void (*)(GLint, GLint, GLint)
      #      QOpenGLFunctionsPrivate::Functions::Uniform2i
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions9Uniform2i',
      )

    @Uniform2iv.GET
    def _getUniform2iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLint *)
      QOpenGLFunctionsPrivate::Functions::Uniform2iv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLint *)
      #      QOpenGLFunctionsPrivate::Functions::Uniform2iv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions10Uniform2iv',
      )

    @Uniform3f.GET
    def _getUniform3f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLfloat, GLfloat, GLfloat)
      QOpenGLFunctionsPrivate::Functions::Uniform3f'.
      """
      #  reads the data member void (*)(GLint, GLfloat, GLfloat, GLfloat)
      #      QOpenGLFunctionsPrivate::Functions::Uniform3f
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions9Uniform3f',
      )

    @Uniform3fv.GET
    def _getUniform3fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::Uniform3fv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLfloat *)
      #      QOpenGLFunctionsPrivate::Functions::Uniform3fv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions10Uniform3fv',
      )

    @Uniform3i.GET
    def _getUniform3i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLint, GLint)
      QOpenGLFunctionsPrivate::Functions::Uniform3i'.
      """
      #  reads the data member void (*)(GLint, GLint, GLint, GLint)
      #      QOpenGLFunctionsPrivate::Functions::Uniform3i
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions9Uniform3i',
      )

    @Uniform3iv.GET
    def _getUniform3iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLint *)
      QOpenGLFunctionsPrivate::Functions::Uniform3iv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLint *)
      #      QOpenGLFunctionsPrivate::Functions::Uniform3iv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions10Uniform3iv',
      )

    @Uniform4f.GET
    def _getUniform4f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLfloat, GLfloat, GLfloat,
      GLfloat) QOpenGLFunctionsPrivate::Functions::Uniform4f'.
      """
      #  reads the data member void (*)(GLint, GLfloat, GLfloat, GLfloat,
      #      GLfloat) QOpenGLFunctionsPrivate::Functions::Uniform4f
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions9Uniform4f',
      )

    @Uniform4fv.GET
    def _getUniform4fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::Uniform4fv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLfloat *)
      #      QOpenGLFunctionsPrivate::Functions::Uniform4fv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions10Uniform4fv',
      )

    @Uniform4i.GET
    def _getUniform4i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLint, GLint, GLint)
      QOpenGLFunctionsPrivate::Functions::Uniform4i'.
      """
      #  reads the data member void (*)(GLint, GLint, GLint, GLint, GLint)
      #      QOpenGLFunctionsPrivate::Functions::Uniform4i
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions9Uniform4i',
      )

    @Uniform4iv.GET
    def _getUniform4iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLint *)
      QOpenGLFunctionsPrivate::Functions::Uniform4iv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLint *)
      #      QOpenGLFunctionsPrivate::Functions::Uniform4iv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions10Uniform4iv',
      )

    @UniformMatrix2fv.GET
    def _getUniformMatrix2fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *) QOpenGLFunctionsPrivate::Functions::UniformMatrix2fv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, GLboolean, const
      #      GLfloat *) QOpenGLFunctionsPrivate::Functions::UniformMatrix2fv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions16UniformMatrix2fv',
      )

    @UniformMatrix3fv.GET
    def _getUniformMatrix3fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *) QOpenGLFunctionsPrivate::Functions::UniformMatrix3fv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, GLboolean, const
      #      GLfloat *) QOpenGLFunctionsPrivate::Functions::UniformMatrix3fv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions16UniformMatrix3fv',
      )

    @UniformMatrix4fv.GET
    def _getUniformMatrix4fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *) QOpenGLFunctionsPrivate::Functions::UniformMatrix4fv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, GLboolean, const
      #      GLfloat *) QOpenGLFunctionsPrivate::Functions::UniformMatrix4fv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions16UniformMatrix4fv',
      )

    @UseProgram.GET
    def _getUseProgram(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::UseProgram'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctionsPrivate::Functions::UseProgram
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions10UseProgram',
      )

    @ValidateProgram.GET
    def _getValidateProgram(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctionsPrivate::Functions::ValidateProgram'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctionsPrivate::Functions::ValidateProgram
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions15ValidateProgram',
      )

    @VertexAttrib1f.GET
    def _getVertexAttrib1f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLfloat)
      QOpenGLFunctionsPrivate::Functions::VertexAttrib1f'.
      """
      #  reads the data member void (*)(GLuint, GLfloat)
      #      QOpenGLFunctionsPrivate::Functions::VertexAttrib1f
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions14VertexAttrib1f',
      )

    @VertexAttrib1fv.GET
    def _getVertexAttrib1fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::VertexAttrib1fv'.
      """
      #  reads the data member void (*)(GLuint, const GLfloat *)
      #      QOpenGLFunctionsPrivate::Functions::VertexAttrib1fv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions15VertexAttrib1fv',
      )

    @VertexAttrib2f.GET
    def _getVertexAttrib2f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLfloat, GLfloat)
      QOpenGLFunctionsPrivate::Functions::VertexAttrib2f'.
      """
      #  reads the data member void (*)(GLuint, GLfloat, GLfloat)
      #      QOpenGLFunctionsPrivate::Functions::VertexAttrib2f
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions14VertexAttrib2f',
      )

    @VertexAttrib2fv.GET
    def _getVertexAttrib2fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::VertexAttrib2fv'.
      """
      #  reads the data member void (*)(GLuint, const GLfloat *)
      #      QOpenGLFunctionsPrivate::Functions::VertexAttrib2fv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions15VertexAttrib2fv',
      )

    @VertexAttrib3f.GET
    def _getVertexAttrib3f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLfloat, GLfloat, GLfloat)
      QOpenGLFunctionsPrivate::Functions::VertexAttrib3f'.
      """
      #  reads the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat)
      #      QOpenGLFunctionsPrivate::Functions::VertexAttrib3f
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions14VertexAttrib3f',
      )

    @VertexAttrib3fv.GET
    def _getVertexAttrib3fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::VertexAttrib3fv'.
      """
      #  reads the data member void (*)(GLuint, const GLfloat *)
      #      QOpenGLFunctionsPrivate::Functions::VertexAttrib3fv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions15VertexAttrib3fv',
      )

    @VertexAttrib4f.GET
    def _getVertexAttrib4f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLfloat, GLfloat, GLfloat,
      GLfloat) QOpenGLFunctionsPrivate::Functions::VertexAttrib4f'.
      """
      #  reads the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat,
      #      GLfloat) QOpenGLFunctionsPrivate::Functions::VertexAttrib4f
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions14VertexAttrib4f',
      )

    @VertexAttrib4fv.GET
    def _getVertexAttrib4fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLfloat *)
      QOpenGLFunctionsPrivate::Functions::VertexAttrib4fv'.
      """
      #  reads the data member void (*)(GLuint, const GLfloat *)
      #      QOpenGLFunctionsPrivate::Functions::VertexAttrib4fv
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions15VertexAttrib4fv',
      )

    @VertexAttribPointer.GET
    def _getVertexAttribPointer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLenum, GLboolean,
      GLsizei, const void *)
      QOpenGLFunctionsPrivate::Functions::VertexAttribPointer'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLenum, GLboolean,
      #      GLsizei, const void *)
      #      QOpenGLFunctionsPrivate::Functions::VertexAttribPointer
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions19VertexAttribPoin'
          'ter',
      )

    @ClearDepth.GET
    def _getClearDepth(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble)
      QOpenGLFunctionsPrivate::Functions::ClearDepth'.
      """
      #  reads the data member void (*)(GLdouble)
      #      QOpenGLFunctionsPrivate::Functions::ClearDepth
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions10ClearDepth',
      )

    @DepthRange.GET
    def _getDepthRange(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble, GLdouble)
      QOpenGLFunctionsPrivate::Functions::DepthRange'.
      """
      #  reads the data member void (*)(GLdouble, GLdouble)
      #      QOpenGLFunctionsPrivate::Functions::DepthRange
      return self.uglySide.call(
          'ritual_get_23QOpenGLFunctionsPrivate9Functions10DepthRange',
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
          QOpenGLFunctionsPrivate.Functions, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN23QOpenGLFunctionsPrivate9FunctionsC1Ev',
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
          QOpenGLFunctionsPrivate.Functions, lambda: Rituals.callFrom(
              'QtGui',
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
    self._noteCreation(QOpenGLFunctionsPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN23QOpenGLFunctionsPrivateC1ERKS_',
        self._valueOf(other),
    ))

  def init(self, context: QOpenGLContext) -> None:
    """
    Fills the functions of OpenGL this object holds from a context, each
    found by its name, or by its name with one of the common extensions
    after it, and nothing where the context has none, as Qt's 'void
    QOpenGLFunctionsPrivate::init(QOpenGLContext *context)'. Written by
    hand, on the hand ritual 'ritual_cute_open_gl_functions_private_init':
    Qt's library has no name for the function, and its code, a macro of
    qopenglfunctions.cpp on a static helper of that file, does not compile
    apart from it, so the ritual holds a copy of both.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctionsprivate.html

    Parameters
    ----------

    context : QOpenGLContext
      Passed on as the address of its C++ object. Qt asks it for each
      function while the call runs and keeps nothing of it, so a context
      Python owns stays Python's. A context that is not created yet gives
      no function at all.

    Raises
    ------

    TypeException
      'context' is no QOpenGLContext, None among them: Qt asks the context
      for every function, and C++ would end the program on no context.
    """
    from worktoy.waitaminute import TypeException
    from . import QOpenGLContext
    if not isinstance(context, QOpenGLContext):
      raise TypeException('context', context, QOpenGLContext)
    #  void QOpenGLFunctionsPrivate::init(QOpenGLContext *context)
    self.uglySide.call(
        'ritual_cute_open_gl_functions_private_init',
        CuteMixin._valueOf(context))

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
