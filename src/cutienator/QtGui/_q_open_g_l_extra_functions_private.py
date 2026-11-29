"""
QOpenGLExtraFunctionsPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qopenglextrafunctions.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QOpenGLFunctionsPrivate


class QOpenGLExtraFunctionsPrivate(QOpenGLFunctionsPrivate):
  """
  The cute side of Qt's QOpenGLExtraFunctionsPrivate: a plain Python object
  standing in front of one C++ QOpenGLExtraFunctionsPrivate.

  It is built on the cute 'QOpenGLFunctionsPrivate', as Qt's
  QOpenGLExtraFunctionsPrivate is built on Qt's QOpenGLFunctionsPrivate, and
  has everything that class has.

  C++ hands a QOpenGLExtraFunctionsPrivate around as a copy, so every C++
  QOpenGLExtraFunctionsPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QOpenGLExtraFunctionsPrivate yet. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLExtraFunctionsPrivate::~QOpenGLExtraFunctionsPrivate()': the
    destructor: Python removes its C++ QOpenGLExtraFunctionsPrivate by it,
    and has no other use for it.

  What has no ritual
  ------------------

  2 of the 4 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QOpenGLFunctionsPrivate.

  What to expect
  --------------

  - The C++ QOpenGLExtraFunctionsPrivate is created at the first use, not by
    'QOpenGLExtraFunctionsPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLExtraFunctionsPrivate back gives a copy the
    ritual made for Python, in a new cute QOpenGLExtraFunctionsPrivate.
  """

  #  The classes Qt writes inside QOpenGLExtraFunctionsPrivate, each a class
  #  in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLExtraFunctionsPrivate::Functions: a plain
    Python object standing in front of one C++
    QOpenGLExtraFunctionsPrivate::Functions.

    C++ hands a QOpenGLExtraFunctionsPrivate::Functions around as a copy, so
    every C++ QOpenGLExtraFunctionsPrivate::Functions behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLExtraFunctionsPrivate::Functions yet. It can
    be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLExtraFunctionsPrivate::Functions::~Functions()': the
      destructor: Python removes its C++
      QOpenGLExtraFunctionsPrivate::Functions by it, and has no other use for
      it.
    - Qt's 'reads the data member void (*)(GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::ReadBuffer': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint, GLuint, GLsizei,
      GLenum, const void *)
      QOpenGLExtraFunctionsPrivate::Functions::DrawRangeElements': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLint, GLsizei,
      GLsizei, GLsizei, GLint, GLenum, GLenum, const void *)
      QOpenGLExtraFunctionsPrivate::Functions::TexImage3D': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLint, GLint,
      GLint, GLsizei, GLsizei, GLsizei, GLenum, GLenum, const void *)
      QOpenGLExtraFunctionsPrivate::Functions::TexSubImage3D': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLint, GLint,
      GLint, GLint, GLint, GLsizei, GLsizei)
      QOpenGLExtraFunctionsPrivate::Functions::CopyTexSubImage3D': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLenum, GLsizei,
      GLsizei, GLsizei, GLint, GLsizei, const void *)
      QOpenGLExtraFunctionsPrivate::Functions::CompressedTexImage3D': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLint, GLint,
      GLint, GLsizei, GLsizei, GLsizei, GLenum, GLsizei, const void *)
      QOpenGLExtraFunctionsPrivate::Functions::CompressedTexSubImage3D':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GenQueries': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::DeleteQueries': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member GLboolean (*)(GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::IsQuery': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::BeginQuery': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::EndQuery': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetQueryiv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetQueryObjectuiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member GLboolean (*)(GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::UnmapBuffer': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, void **)
      QOpenGLExtraFunctionsPrivate::Functions::GetBufferPointerv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, const GLenum *)
      QOpenGLExtraFunctionsPrivate::Functions::DrawBuffers': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix2x3fv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix3x2fv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix2x4fv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix4x2fv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix3x4fv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix4x3fv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLint, GLint, GLint,
      GLint, GLint, GLint, GLbitfield, GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::BlitFramebuffer': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei) QOpenGLExtraFunctionsPrivate::Functions::
      RenderbufferStorageMultisample': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLuint, GLint,
      GLint)
      QOpenGLExtraFunctionsPrivate::Functions::FramebufferTextureLayer':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void *(*)(GLenum, GLintptr, GLsizeiptr,
      GLbitfield) QOpenGLExtraFunctionsPrivate::Functions::MapBufferRange':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLintptr, GLsizeiptr)
      QOpenGLExtraFunctionsPrivate::Functions::FlushMappedBufferRange': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::BindVertexArray': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::DeleteVertexArrays': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GenVertexArrays': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member GLboolean (*)(GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::IsVertexArray': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetIntegeri_v': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::BeginTransformFeedback': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)()
      QOpenGLExtraFunctionsPrivate::Functions::EndTransformFeedback': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint, GLuint, GLintptr,
      GLsizeiptr) QOpenGLExtraFunctionsPrivate::Functions::BindBufferRange':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::BindBufferBase': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, const GLchar
      *const *, GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::TransformFeedbackVaryings':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLsizei, GLsizei
      *, GLsizei *, GLenum *, GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::GetTransformFeedbackVarying':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLenum, GLsizei,
      const void *)
      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribIPointer': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetVertexAttribIiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetVertexAttribIuiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint) QOpenGLExtraFunctionsPrivate::Functions::VertexAttribI4i': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLuint, GLuint,
      GLuint) QOpenGLExtraFunctionsPrivate::Functions::VertexAttribI4ui':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribI4iv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribI4uiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetUniformuiv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member GLint (*)(GLuint, const GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::GetFragDataLocation': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::Uniform1ui': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::Uniform2ui': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLuint, GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::Uniform3ui': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLuint, GLuint, GLuint,
      GLuint) QOpenGLExtraFunctionsPrivate::Functions::Uniform4ui': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::Uniform1uiv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::Uniform2uiv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::Uniform3uiv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::Uniform4uiv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, const GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::ClearBufferiv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::ClearBufferuiv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ClearBufferfv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLfloat, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::ClearBufferfi': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member const GLubyte *(*)(GLenum, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::GetStringi': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLintptr,
      GLintptr, GLsizeiptr)
      QOpenGLExtraFunctionsPrivate::Functions::CopyBufferSubData': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, const GLchar
      *const *, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetUniformIndices': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, const GLuint *,
      GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetActiveUniformsiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member GLuint (*)(GLuint, const GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::GetUniformBlockIndex': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetActiveUniformBlockiv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLsizei, GLsizei
      *, GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::GetActiveUniformBlockName':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::UniformBlockBinding': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLsizei, GLsizei)
      QOpenGLExtraFunctionsPrivate::Functions::DrawArraysInstanced': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, GLenum, const
      void *, GLsizei)
      QOpenGLExtraFunctionsPrivate::Functions::DrawElementsInstanced': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member GLsync (*)(GLenum, GLbitfield)
      QOpenGLExtraFunctionsPrivate::Functions::FenceSync': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member GLboolean (*)(GLsync)
      QOpenGLExtraFunctionsPrivate::Functions::IsSync': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsync)
      QOpenGLExtraFunctionsPrivate::Functions::DeleteSync': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member GLenum (*)(GLsync, GLbitfield, GLuint64)
      QOpenGLExtraFunctionsPrivate::Functions::ClientWaitSync': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsync, GLbitfield, GLuint64)
      QOpenGLExtraFunctionsPrivate::Functions::WaitSync': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint64 *)
      QOpenGLExtraFunctionsPrivate::Functions::GetInteger64v': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsync, GLenum, GLsizei, GLsizei
      *, GLint *) QOpenGLExtraFunctionsPrivate::Functions::GetSynciv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint, GLint64 *)
      QOpenGLExtraFunctionsPrivate::Functions::GetInteger64i_v': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint64 *)
      QOpenGLExtraFunctionsPrivate::Functions::GetBufferParameteri64v': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GenSamplers': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::DeleteSamplers': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member GLboolean (*)(GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::IsSampler': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::BindSampler': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameteri': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, const GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameteriv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLfloat)
      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameterf': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameterfv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetSamplerParameteriv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::GetSamplerParameterfv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribDivisor': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::BindTransformFeedback': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::DeleteTransformFeedbacks':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GenTransformFeedbacks': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member GLboolean (*)(GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::IsTransformFeedback': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)()
      QOpenGLExtraFunctionsPrivate::Functions::PauseTransformFeedback': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)()
      QOpenGLExtraFunctionsPrivate::Functions::ResumeTransformFeedback':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLenum
      *, void *) QOpenGLExtraFunctionsPrivate::Functions::GetProgramBinary':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, const void *,
      GLsizei) QOpenGLExtraFunctionsPrivate::Functions::ProgramBinary': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramParameteri': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, const GLenum *)
      QOpenGLExtraFunctionsPrivate::Functions::InvalidateFramebuffer': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, const GLenum *,
      GLint, GLint, GLsizei, GLsizei)
      QOpenGLExtraFunctionsPrivate::Functions::InvalidateSubFramebuffer':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei) QOpenGLExtraFunctionsPrivate::Functions::TexStorage2D': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei, GLsizei)
      QOpenGLExtraFunctionsPrivate::Functions::TexStorage3D': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLenum, GLsizei,
      GLint *) QOpenGLExtraFunctionsPrivate::Functions::GetInternalformativ':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::DispatchCompute': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLintptr)
      QOpenGLExtraFunctionsPrivate::Functions::DispatchComputeIndirect':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, const void *)
      QOpenGLExtraFunctionsPrivate::Functions::DrawArraysIndirect': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, const void *)
      QOpenGLExtraFunctionsPrivate::Functions::DrawElementsIndirect': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::FramebufferParameteri': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetFramebufferParameteriv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetProgramInterfaceiv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member GLuint (*)(GLuint, GLenum, const GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::GetProgramResourceIndex':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLuint, GLsizei,
      GLsizei *, GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::GetProgramResourceName': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLuint, GLsizei,
      const GLenum *, GLsizei, GLsizei *, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetProgramResourceiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member GLint (*)(GLuint, GLenum, const GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::GetProgramResourceLocation':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLbitfield, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::UseProgramStages': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::ActiveShaderProgram': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member GLuint (*)(GLenum, GLsizei, const GLchar
      *const *)
      QOpenGLExtraFunctionsPrivate::Functions::CreateShaderProgramv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::BindProgramPipeline': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::DeleteProgramPipelines': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GenProgramPipelines': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member GLboolean (*)(GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::IsProgramPipeline': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetProgramPipelineiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1i': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2i': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3i':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4i': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1ui': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2ui': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLuint, GLuint,
      GLuint) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3ui':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLuint, GLuint,
      GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4ui': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLfloat)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1f': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLfloat, GLfloat)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2f': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLfloat, GLfloat,
      GLfloat) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3f':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLfloat, GLfloat,
      GLfloat, GLfloat)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4f': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLint *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1iv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLint *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2iv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLint *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3iv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLint *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4iv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLuint *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1uiv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLuint *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2uiv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLuint *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3uiv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLuint *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4uiv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLfloat *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1fv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLfloat *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2fv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLfloat *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3fv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, const
      GLfloat *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4fv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix2fv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix3fv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix4fv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix2x3fv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix3x2fv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix2x4fv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix4x2fv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix3x4fv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix4x3fv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::ValidateProgramPipeline':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLchar
      *) QOpenGLExtraFunctionsPrivate::Functions::GetProgramPipelineInfoLog':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLint, GLboolean,
      GLint, GLenum, GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::BindImageTexture': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint, GLboolean *)
      QOpenGLExtraFunctionsPrivate::Functions::GetBooleani_v': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLbitfield)
      QOpenGLExtraFunctionsPrivate::Functions::MemoryBarrier': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLbitfield)
      QOpenGLExtraFunctionsPrivate::Functions::MemoryBarrierByRegion': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei, GLboolean)
      QOpenGLExtraFunctionsPrivate::Functions::TexStorage2DMultisample':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint, GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::GetMultisamplefv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLbitfield)
      QOpenGLExtraFunctionsPrivate::Functions::SampleMaski': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetTexLevelParameteriv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLenum, GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::GetTexLevelParameterfv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLintptr, GLsizei)
      QOpenGLExtraFunctionsPrivate::Functions::BindVertexBuffer': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLenum, GLboolean,
      GLuint) QOpenGLExtraFunctionsPrivate::Functions::VertexAttribFormat':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLenum, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribIFormat': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribBinding': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::VertexBindingDivisor': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)()
      QOpenGLExtraFunctionsPrivate::Functions::BlendBarrier': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::BlendEquationSeparatei': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::BlendEquationi': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLenum, GLenum,
      GLenum) QOpenGLExtraFunctionsPrivate::Functions::BlendFuncSeparatei':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::BlendFunci': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLboolean, GLboolean,
      GLboolean, GLboolean)
      QOpenGLExtraFunctionsPrivate::Functions::ColorMaski': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint, GLint,
      GLint, GLint, GLuint, GLenum, GLint, GLint, GLint, GLint, GLsizei,
      GLsizei, GLsizei)
      QOpenGLExtraFunctionsPrivate::Functions::CopyImageSubData': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLDEBUGPROC, const void *)
      QOpenGLExtraFunctionsPrivate::Functions::DebugMessageCallback': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLenum, GLsizei,
      const GLuint *, GLboolean)
      QOpenGLExtraFunctionsPrivate::Functions::DebugMessageControl': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLuint, GLenum,
      GLsizei, const GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::DebugMessageInsert': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::Disablei': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, GLenum, const
      void *, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::DrawElementsBaseVertex': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, GLenum, const
      void *, GLsizei, GLint) QOpenGLExtraFunctionsPrivate::Functions::
      DrawElementsInstancedBaseVertex': gives a type Python has no way to
      take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint, GLuint, GLsizei,
      GLenum, const void *, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::DrawRangeElementsBaseVertex':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::Enablei': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLuint, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::FramebufferTexture': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member GLuint (*)(GLuint, GLsizei, GLenum *,
      GLenum *, GLuint *, GLenum *, GLsizei *, GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::GetDebugMessageLog': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member GLenum (*)()
      QOpenGLExtraFunctionsPrivate::Functions::GetGraphicsResetStatus': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint, GLsizei, GLsizei
      *, GLchar *) QOpenGLExtraFunctionsPrivate::Functions::GetObjectLabel':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const void *, GLsizei, GLsizei *,
      GLchar *) QOpenGLExtraFunctionsPrivate::Functions::GetObjectPtrLabel':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, void **)
      QOpenGLExtraFunctionsPrivate::Functions::GetPointerv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetSamplerParameterIiv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetSamplerParameterIuiv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetTexParameterIiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetTexParameterIuiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::GetnUniformfv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetnUniformiv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetnUniformuiv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member GLboolean (*)(GLenum, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::IsEnabledi': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat)
      QOpenGLExtraFunctionsPrivate::Functions::MinSampleShading': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint, GLsizei, const
      GLchar *) QOpenGLExtraFunctionsPrivate::Functions::ObjectLabel': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const void *, GLsizei, const
      GLchar *) QOpenGLExtraFunctionsPrivate::Functions::ObjectPtrLabel':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::PatchParameteri': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)()
      QOpenGLExtraFunctionsPrivate::Functions::PopDebugGroup': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat, GLfloat, GLfloat,
      GLfloat, GLfloat, GLfloat, GLfloat, GLfloat)
      QOpenGLExtraFunctionsPrivate::Functions::PrimitiveBoundingBox': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint, GLsizei, const
      GLchar *) QOpenGLExtraFunctionsPrivate::Functions::PushDebugGroup':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLsizei, GLsizei,
      GLenum, GLenum, GLsizei, void *)
      QOpenGLExtraFunctionsPrivate::Functions::ReadnPixels': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, const GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameterIiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameterIuiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::TexBuffer': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLuint, GLintptr,
      GLsizeiptr) QOpenGLExtraFunctionsPrivate::Functions::TexBufferRange':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, const GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::TexParameterIiv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::TexParameterIuiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei, GLsizei, GLboolean)
      QOpenGLExtraFunctionsPrivate::Functions::TexStorage3DMultisample':
      gives a type Python has no way to take yet.

    What to expect
    --------------

    - The C++ QOpenGLExtraFunctionsPrivate::Functions is created at the first
      use, not by 'QOpenGLExtraFunctionsPrivate::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLExtraFunctionsPrivate::Functions back gives
      a copy the ritual made for Python, in a new cute
      QOpenGLExtraFunctionsPrivate::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLExtraFunctionsPrivate::Functions'

    #  Qt's '~QOpenGLExtraFunctionsPrivate::Functions()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QOpenGLExtraFunctionsPrivate::Functions behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN28QOpenGLExtraFunctionsPrivate9FunctionsD1Ev')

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
      Gives a new QOpenGLExtraFunctionsPrivate::Functions made by Qt's copy
      constructor: a C++ QOpenGLExtraFunctionsPrivate::Functions of its own,
      which Python owns, holding what this one holds.
      """
      return QOpenGLExtraFunctionsPrivate.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLExtraFunctionsPrivate::Functions whole."""
      return QOpenGLExtraFunctionsPrivate.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLExtraFunctionsPrivate::Functions::Functions()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglextrafunctionsprivate-functions.html
      """
      #  QOpenGLExtraFunctionsPrivate::Functions::Functions()
      self._noteCreation(
          QOpenGLExtraFunctionsPrivate.Functions, lambda: Rituals.call(
              'ritual_ZN28QOpenGLExtraFunctionsPrivate9FunctionsC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLExtraFunctionsPrivate.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLExtraFunctionsPrivate::Functions::Functions(const
      QOpenGLExtraFunctionsPrivate::Functions &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglextrafunctionsprivate-functions.html

      Parameters
      ----------

      other : QOpenGLExtraFunctionsPrivate.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLExtraFunctionsPrivate::Functions, which stays Python's own.
      """
      #  QOpenGLExtraFunctionsPrivate::Functions::Functions(const
      #      QOpenGLExtraFunctionsPrivate::Functions &other)
      self._noteCreation(
          QOpenGLExtraFunctionsPrivate.Functions, lambda: Rituals.call(
              'ritual_ZN28QOpenGLExtraFunctionsPrivate9FunctionsC1ERKS0_',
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
  __qt_class__ = 'QOpenGLExtraFunctionsPrivate'

  #  Qt's '~QOpenGLExtraFunctionsPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QOpenGLExtraFunctionsPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QOpenGLExtraFunctionsPrivateD1Ev'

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

  def __copy__(self) -> QOpenGLExtraFunctionsPrivate:
    """
    Gives a new QOpenGLExtraFunctionsPrivate made by Qt's copy constructor: a
    C++ QOpenGLExtraFunctionsPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QOpenGLExtraFunctionsPrivate(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLExtraFunctionsPrivate:
    """As '__copy__': C++ copies a QOpenGLExtraFunctionsPrivate whole."""
    return QOpenGLExtraFunctionsPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLExtraFunctionsPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLExtraFunctionsPrivate::QOpenGLExtraFunctionsPrivate(const
    QOpenGLExtraFunctionsPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextrafunctionsprivate.html

    Parameters
    ----------

    other : QOpenGLExtraFunctionsPrivate
      Passed on as a value: Qt reads the C++ QOpenGLExtraFunctionsPrivate,
      which stays Python's own.
    """
    #  QOpenGLExtraFunctionsPrivate::QOpenGLExtraFunctionsPrivate(const
    #      QOpenGLExtraFunctionsPrivate &other)
    self._noteCreation(QOpenGLExtraFunctionsPrivate, lambda: Rituals.call(
        'ritual_ZN28QOpenGLExtraFunctionsPrivateC1ERKS_',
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
