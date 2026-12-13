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
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QOpenGLFunctionsPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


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

  2 of the 4 functions Qt declares: 1 not a gap; 1 leans on
  'QOpenGLFunctionsPrivate.

  What to expect
  --------------

  - The C++ QOpenGLExtraFunctionsPrivate is created by
    'QOpenGLExtraFunctionsPrivate(...)' at once, as C++ creates it: Qt reads
    what it is handed as it is then.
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
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QOpenGLExtraFunctionsPrivate::Functions that Python can read are
    attributes, 216 in all: 'ReadBuffer', 'DrawRangeElements', 'TexImage3D',
    'TexSubImage3D', 'CopyTexSubImage3D', 'CompressedTexImage3D',
    'CompressedTexSubImage3D', 'GenQueries', 'DeleteQueries', 'IsQuery',
    'BeginQuery', 'EndQuery', 'GetQueryiv', 'GetQueryObjectuiv',
    'UnmapBuffer', 'GetBufferPointerv', 'DrawBuffers', 'UniformMatrix2x3fv',
    'UniformMatrix3x2fv', 'UniformMatrix2x4fv', 'UniformMatrix4x2fv',
    'UniformMatrix3x4fv', 'UniformMatrix4x3fv', 'BlitFramebuffer',
    'RenderbufferStorageMultisample', 'FramebufferTextureLayer',
    'MapBufferRange', 'FlushMappedBufferRange', 'BindVertexArray',
    'DeleteVertexArrays', 'GenVertexArrays', 'IsVertexArray',
    'GetIntegeri_v', 'BeginTransformFeedback', 'EndTransformFeedback',
    'BindBufferRange', 'BindBufferBase', 'TransformFeedbackVaryings',
    'GetTransformFeedbackVarying', 'VertexAttribIPointer',
    'GetVertexAttribIiv', 'GetVertexAttribIuiv', 'VertexAttribI4i',
    'VertexAttribI4ui', 'VertexAttribI4iv', 'VertexAttribI4uiv',
    'GetUniformuiv', 'GetFragDataLocation', 'Uniform1ui', 'Uniform2ui',
    'Uniform3ui', 'Uniform4ui', 'Uniform1uiv', 'Uniform2uiv', 'Uniform3uiv',
    'Uniform4uiv', 'ClearBufferiv', 'ClearBufferuiv', 'ClearBufferfv',
    'ClearBufferfi', 'GetStringi', 'CopyBufferSubData', 'GetUniformIndices',
    'GetActiveUniformsiv', 'GetUniformBlockIndex', 'GetActiveUniformBlockiv',
    'GetActiveUniformBlockName', 'UniformBlockBinding',
    'DrawArraysInstanced', 'DrawElementsInstanced', 'FenceSync', 'IsSync',
    'DeleteSync', 'ClientWaitSync', 'WaitSync', 'GetInteger64v', 'GetSynciv',
    'GetInteger64i_v', 'GetBufferParameteri64v', 'GenSamplers',
    'DeleteSamplers', 'IsSampler', 'BindSampler', 'SamplerParameteri',
    'SamplerParameteriv', 'SamplerParameterf', 'SamplerParameterfv',
    'GetSamplerParameteriv', 'GetSamplerParameterfv', 'VertexAttribDivisor',
    'BindTransformFeedback', 'DeleteTransformFeedbacks',
    'GenTransformFeedbacks', 'IsTransformFeedback', 'PauseTransformFeedback',
    'ResumeTransformFeedback', 'GetProgramBinary', 'ProgramBinary',
    'ProgramParameteri', 'InvalidateFramebuffer', 'InvalidateSubFramebuffer',
    'TexStorage2D', 'TexStorage3D', 'GetInternalformativ', 'DispatchCompute',
    'DispatchComputeIndirect', 'DrawArraysIndirect', 'DrawElementsIndirect',
    'FramebufferParameteri', 'GetFramebufferParameteriv',
    'GetProgramInterfaceiv', 'GetProgramResourceIndex',
    'GetProgramResourceName', 'GetProgramResourceiv',
    'GetProgramResourceLocation', 'UseProgramStages', 'ActiveShaderProgram',
    'CreateShaderProgramv', 'BindProgramPipeline', 'DeleteProgramPipelines',
    'GenProgramPipelines', 'IsProgramPipeline', 'GetProgramPipelineiv',
    'ProgramUniform1i', 'ProgramUniform2i', 'ProgramUniform3i',
    'ProgramUniform4i', 'ProgramUniform1ui', 'ProgramUniform2ui',
    'ProgramUniform3ui', 'ProgramUniform4ui', 'ProgramUniform1f',
    'ProgramUniform2f', 'ProgramUniform3f', 'ProgramUniform4f',
    'ProgramUniform1iv', 'ProgramUniform2iv', 'ProgramUniform3iv',
    'ProgramUniform4iv', 'ProgramUniform1uiv', 'ProgramUniform2uiv',
    'ProgramUniform3uiv', 'ProgramUniform4uiv', 'ProgramUniform1fv',
    'ProgramUniform2fv', 'ProgramUniform3fv', 'ProgramUniform4fv',
    'ProgramUniformMatrix2fv', 'ProgramUniformMatrix3fv',
    'ProgramUniformMatrix4fv', 'ProgramUniformMatrix2x3fv',
    'ProgramUniformMatrix3x2fv', 'ProgramUniformMatrix2x4fv',
    'ProgramUniformMatrix4x2fv', 'ProgramUniformMatrix3x4fv',
    'ProgramUniformMatrix4x3fv', 'ValidateProgramPipeline',
    'GetProgramPipelineInfoLog', 'BindImageTexture', 'GetBooleani_v',
    'MemoryBarrier', 'MemoryBarrierByRegion', 'TexStorage2DMultisample',
    'GetMultisamplefv', 'SampleMaski', 'GetTexLevelParameteriv',
    'GetTexLevelParameterfv', 'BindVertexBuffer', 'VertexAttribFormat',
    'VertexAttribIFormat', 'VertexAttribBinding', 'VertexBindingDivisor',
    'BlendBarrier', 'BlendEquationSeparatei', 'BlendEquationi',
    'BlendFuncSeparatei', 'BlendFunci', 'ColorMaski', 'CopyImageSubData',
    'DebugMessageCallback', 'DebugMessageControl', 'DebugMessageInsert',
    'Disablei', 'DrawElementsBaseVertex', 'DrawElementsInstancedBaseVertex',
    'DrawRangeElementsBaseVertex', 'Enablei', 'FramebufferTexture',
    'GetDebugMessageLog', 'GetGraphicsResetStatus', 'GetObjectLabel',
    'GetObjectPtrLabel', 'GetPointerv', 'GetSamplerParameterIiv',
    'GetSamplerParameterIuiv', 'GetTexParameterIiv', 'GetTexParameterIuiv',
    'GetnUniformfv', 'GetnUniformiv', 'GetnUniformuiv', 'IsEnabledi',
    'MinSampleShading', 'ObjectLabel', 'ObjectPtrLabel', 'PatchParameteri',
    'PopDebugGroup', 'PrimitiveBoundingBox', 'PushDebugGroup', 'ReadnPixels',
    'SamplerParameterIiv', 'SamplerParameterIuiv', 'TexBuffer',
    'TexBufferRange', 'TexParameterIiv', 'TexParameterIuiv',
    'TexStorage3DMultisample'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLExtraFunctionsPrivate::Functions::~Functions()': the
      destructor: Python removes its C++
      QOpenGLExtraFunctionsPrivate::Functions by it, and has no other use for
      it.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::ReadBuffer': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLuint, GLsizei,
      GLenum, const void *)
      QOpenGLExtraFunctionsPrivate::Functions::DrawRangeElements': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLsizei,
      GLsizei, GLsizei, GLint, GLenum, GLenum, const void *)
      QOpenGLExtraFunctionsPrivate::Functions::TexImage3D': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLint,
      GLint, GLsizei, GLsizei, GLsizei, GLenum, GLenum, const void *)
      QOpenGLExtraFunctionsPrivate::Functions::TexSubImage3D': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLint,
      GLint, GLint, GLint, GLsizei, GLsizei)
      QOpenGLExtraFunctionsPrivate::Functions::CopyTexSubImage3D': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLenum, GLsizei,
      GLsizei, GLsizei, GLint, GLsizei, const void *)
      QOpenGLExtraFunctionsPrivate::Functions::CompressedTexImage3D': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLint,
      GLint, GLsizei, GLsizei, GLsizei, GLenum, GLsizei, const void *)
      QOpenGLExtraFunctionsPrivate::Functions::CompressedTexSubImage3D': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GenQueries': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::DeleteQueries': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::IsQuery': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::BeginQuery': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::EndQuery': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetQueryiv': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetQueryObjectuiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::UnmapBuffer': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, void **)
      QOpenGLExtraFunctionsPrivate::Functions::GetBufferPointerv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, const GLenum *)
      QOpenGLExtraFunctionsPrivate::Functions::DrawBuffers': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix2x3fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix3x2fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix2x4fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix4x2fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix3x4fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix4x3fv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLint, GLint,
      GLint, GLint, GLint, GLint, GLbitfield, GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::BlitFramebuffer': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei) QOpenGLExtraFunctionsPrivate::Functions::
      RenderbufferStorageMultisample': a data member of a type Python has no
      way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLuint, GLint,
      GLint)
      QOpenGLExtraFunctionsPrivate::Functions::FramebufferTextureLayer': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void *(*)(GLenum, GLintptr, GLsizeiptr,
      GLbitfield) QOpenGLExtraFunctionsPrivate::Functions::MapBufferRange': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLintptr, GLsizeiptr)
      QOpenGLExtraFunctionsPrivate::Functions::FlushMappedBufferRange': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::BindVertexArray': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::DeleteVertexArrays': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GenVertexArrays': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::IsVertexArray': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetIntegeri_v': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::BeginTransformFeedback': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)()
      QOpenGLExtraFunctionsPrivate::Functions::EndTransformFeedback': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLuint, GLintptr,
      GLsizeiptr) QOpenGLExtraFunctionsPrivate::Functions::BindBufferRange':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::BindBufferBase': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, const GLchar
      *const *, GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::TransformFeedbackVaryings': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLsizei, GLsizei
      *, GLsizei *, GLenum *, GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::GetTransformFeedbackVarying':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLenum, GLsizei,
      const void *)
      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribIPointer': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetVertexAttribIiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetVertexAttribIuiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint) QOpenGLExtraFunctionsPrivate::Functions::VertexAttribI4i': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLuint, GLuint,
      GLuint) QOpenGLExtraFunctionsPrivate::Functions::VertexAttribI4ui': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribI4iv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribI4uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetUniformuiv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLint (*)(GLuint, const GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::GetFragDataLocation': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::Uniform1ui': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::Uniform2ui': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLuint, GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::Uniform3ui': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLuint, GLuint, GLuint,
      GLuint) QOpenGLExtraFunctionsPrivate::Functions::Uniform4ui': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::Uniform1uiv': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::Uniform2uiv': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::Uniform3uiv': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::Uniform4uiv': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, const GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::ClearBufferiv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::ClearBufferuiv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ClearBufferfv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLfloat, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::ClearBufferfi': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLintptr,
      GLintptr, GLsizeiptr)
      QOpenGLExtraFunctionsPrivate::Functions::CopyBufferSubData': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, const GLchar
      *const *, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetUniformIndices': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, const GLuint *,
      GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetActiveUniformsiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLuint (*)(GLuint, const GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::GetUniformBlockIndex': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetActiveUniformBlockiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLsizei, GLsizei
      *, GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::GetActiveUniformBlockName': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::UniformBlockBinding': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLsizei, GLsizei)
      QOpenGLExtraFunctionsPrivate::Functions::DrawArraysInstanced': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, const
      void *, GLsizei)
      QOpenGLExtraFunctionsPrivate::Functions::DrawElementsInstanced': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLsync (*)(GLenum, GLbitfield)
      QOpenGLExtraFunctionsPrivate::Functions::FenceSync': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLsync)
      QOpenGLExtraFunctionsPrivate::Functions::IsSync': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsync)
      QOpenGLExtraFunctionsPrivate::Functions::DeleteSync': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLenum (*)(GLsync, GLbitfield, GLuint64)
      QOpenGLExtraFunctionsPrivate::Functions::ClientWaitSync': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsync, GLbitfield, GLuint64)
      QOpenGLExtraFunctionsPrivate::Functions::WaitSync': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint64 *)
      QOpenGLExtraFunctionsPrivate::Functions::GetInteger64v': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsync, GLenum, GLsizei, GLsizei
      *, GLint *) QOpenGLExtraFunctionsPrivate::Functions::GetSynciv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLint64 *)
      QOpenGLExtraFunctionsPrivate::Functions::GetInteger64i_v': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint64 *)
      QOpenGLExtraFunctionsPrivate::Functions::GetBufferParameteri64v': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GenSamplers': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::DeleteSamplers': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::IsSampler': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::BindSampler': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameteri': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, const GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameteriv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLfloat)
      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameterf': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameterfv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetSamplerParameteriv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::GetSamplerParameterfv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribDivisor': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::BindTransformFeedback': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::DeleteTransformFeedbacks': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GenTransformFeedbacks': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::IsTransformFeedback': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)()
      QOpenGLExtraFunctionsPrivate::Functions::PauseTransformFeedback': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)()
      QOpenGLExtraFunctionsPrivate::Functions::ResumeTransformFeedback': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, GLsizei *,
      GLenum *, void *)
      QOpenGLExtraFunctionsPrivate::Functions::GetProgramBinary': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, const void *,
      GLsizei) QOpenGLExtraFunctionsPrivate::Functions::ProgramBinary': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramParameteri': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, const GLenum *)
      QOpenGLExtraFunctionsPrivate::Functions::InvalidateFramebuffer': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, const GLenum *,
      GLint, GLint, GLsizei, GLsizei)
      QOpenGLExtraFunctionsPrivate::Functions::InvalidateSubFramebuffer': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei) QOpenGLExtraFunctionsPrivate::Functions::TexStorage2D': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei, GLsizei)
      QOpenGLExtraFunctionsPrivate::Functions::TexStorage3D': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum, GLsizei,
      GLint *) QOpenGLExtraFunctionsPrivate::Functions::GetInternalformativ':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::DispatchCompute': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLintptr)
      QOpenGLExtraFunctionsPrivate::Functions::DispatchComputeIndirect': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const void *)
      QOpenGLExtraFunctionsPrivate::Functions::DrawArraysIndirect': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const void *)
      QOpenGLExtraFunctionsPrivate::Functions::DrawElementsIndirect': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::FramebufferParameteri': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetFramebufferParameteriv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetProgramInterfaceiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLuint (*)(GLuint, GLenum, const GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::GetProgramResourceIndex': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLuint, GLsizei,
      GLsizei *, GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::GetProgramResourceName': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLuint, GLsizei,
      const GLenum *, GLsizei, GLsizei *, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetProgramResourceiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLint (*)(GLuint, GLenum, const GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::GetProgramResourceLocation': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLbitfield, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::UseProgramStages': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::ActiveShaderProgram': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLuint (*)(GLenum, GLsizei, const GLchar
      *const *)
      QOpenGLExtraFunctionsPrivate::Functions::CreateShaderProgramv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::BindProgramPipeline': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::DeleteProgramPipelines': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GenProgramPipelines': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::IsProgramPipeline': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetProgramPipelineiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1i': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2i': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3i': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4i': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1ui': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2ui': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLuint, GLuint,
      GLuint) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3ui': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLuint, GLuint,
      GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4ui': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLfloat)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLfloat, GLfloat)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLfloat, GLfloat,
      GLfloat) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3f': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLfloat, GLfloat,
      GLfloat, GLfloat)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLint *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1iv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLint *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2iv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLint *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3iv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLint *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4iv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLuint *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1uiv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLuint *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2uiv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLuint *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3uiv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLuint *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4uiv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLfloat *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1fv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLfloat *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2fv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLfloat *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3fv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, const
      GLfloat *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4fv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix2fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix3fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix4fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix2x3fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix3x2fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix2x4fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix4x2fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix3x4fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei,
      GLboolean, const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix4x3fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::ValidateProgramPipeline': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, GLsizei *,
      GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::GetProgramPipelineInfoLog': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLint, GLboolean,
      GLint, GLenum, GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::BindImageTexture': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLboolean *)
      QOpenGLExtraFunctionsPrivate::Functions::GetBooleani_v': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLbitfield)
      QOpenGLExtraFunctionsPrivate::Functions::MemoryBarrier': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLbitfield)
      QOpenGLExtraFunctionsPrivate::Functions::MemoryBarrierByRegion': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei, GLboolean)
      QOpenGLExtraFunctionsPrivate::Functions::TexStorage2DMultisample': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::GetMultisamplefv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLbitfield)
      QOpenGLExtraFunctionsPrivate::Functions::SampleMaski': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetTexLevelParameteriv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLenum, GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::GetTexLevelParameterfv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLintptr,
      GLsizei) QOpenGLExtraFunctionsPrivate::Functions::BindVertexBuffer': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLenum, GLboolean,
      GLuint) QOpenGLExtraFunctionsPrivate::Functions::VertexAttribFormat': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLenum, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribIFormat': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribBinding': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::VertexBindingDivisor': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)()
      QOpenGLExtraFunctionsPrivate::Functions::BlendBarrier': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::BlendEquationSeparatei': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::BlendEquationi': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLenum, GLenum,
      GLenum) QOpenGLExtraFunctionsPrivate::Functions::BlendFuncSeparatei': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::BlendFunci': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLboolean, GLboolean,
      GLboolean, GLboolean)
      QOpenGLExtraFunctionsPrivate::Functions::ColorMaski': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint, GLint,
      GLint, GLint, GLuint, GLenum, GLint, GLint, GLint, GLint, GLsizei,
      GLsizei, GLsizei)
      QOpenGLExtraFunctionsPrivate::Functions::CopyImageSubData': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLDEBUGPROC, const void *)
      QOpenGLExtraFunctionsPrivate::Functions::DebugMessageCallback': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum, GLsizei,
      const GLuint *, GLboolean)
      QOpenGLExtraFunctionsPrivate::Functions::DebugMessageControl': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLuint, GLenum,
      GLsizei, const GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::DebugMessageInsert': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::Disablei': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, const
      void *, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::DrawElementsBaseVertex': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, const
      void *, GLsizei, GLint) QOpenGLExtraFunctionsPrivate::Functions::
      DrawElementsInstancedBaseVertex': a data member of a type Python has no
      way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLuint, GLsizei,
      GLenum, const void *, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::DrawRangeElementsBaseVertex':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::Enablei': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLuint, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::FramebufferTexture': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLuint (*)(GLuint, GLsizei, GLenum *,
      GLenum *, GLuint *, GLenum *, GLsizei *, GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::GetDebugMessageLog': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLenum (*)()
      QOpenGLExtraFunctionsPrivate::Functions::GetGraphicsResetStatus': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLsizei, GLsizei
      *, GLchar *) QOpenGLExtraFunctionsPrivate::Functions::GetObjectLabel':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const void *, GLsizei, GLsizei *,
      GLchar *) QOpenGLExtraFunctionsPrivate::Functions::GetObjectPtrLabel':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, void **)
      QOpenGLExtraFunctionsPrivate::Functions::GetPointerv': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetSamplerParameterIiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetSamplerParameterIuiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetTexParameterIiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetTexParameterIuiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, GLfloat
      *) QOpenGLExtraFunctionsPrivate::Functions::GetnUniformfv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetnUniformiv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetnUniformuiv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLenum, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::IsEnabledi': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat)
      QOpenGLExtraFunctionsPrivate::Functions::MinSampleShading': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLsizei, const
      GLchar *) QOpenGLExtraFunctionsPrivate::Functions::ObjectLabel': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const void *, GLsizei, const
      GLchar *) QOpenGLExtraFunctionsPrivate::Functions::ObjectPtrLabel': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::PatchParameteri': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)()
      QOpenGLExtraFunctionsPrivate::Functions::PopDebugGroup': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat, GLfloat,
      GLfloat, GLfloat, GLfloat, GLfloat, GLfloat)
      QOpenGLExtraFunctionsPrivate::Functions::PrimitiveBoundingBox': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLsizei, const
      GLchar *) QOpenGLExtraFunctionsPrivate::Functions::PushDebugGroup': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLsizei, GLsizei,
      GLenum, GLenum, GLsizei, void *)
      QOpenGLExtraFunctionsPrivate::Functions::ReadnPixels': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, const GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameterIiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameterIuiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::TexBuffer': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLuint, GLintptr,
      GLsizeiptr) QOpenGLExtraFunctionsPrivate::Functions::TexBufferRange': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::TexParameterIiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::TexParameterIuiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei, GLsizei, GLboolean)
      QOpenGLExtraFunctionsPrivate::Functions::TexStorage3DMultisample': a
      data member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QOpenGLExtraFunctionsPrivate::Functions is created by
      'QOpenGLExtraFunctionsPrivate::Functions(...)' at once where it is
      handed a cute object, a list, a map or memory, which Qt reads as it is
      then, as C++ does; else at the first use.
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
    #  The data members of Qt's QOpenGLExtraFunctionsPrivate::Functions, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    ReadBuffer = Field()
    DrawRangeElements = Field()
    TexImage3D = Field()
    TexSubImage3D = Field()
    CopyTexSubImage3D = Field()
    CompressedTexImage3D = Field()
    CompressedTexSubImage3D = Field()
    GenQueries = Field()
    DeleteQueries = Field()
    IsQuery = Field()
    BeginQuery = Field()
    EndQuery = Field()
    GetQueryiv = Field()
    GetQueryObjectuiv = Field()
    UnmapBuffer = Field()
    GetBufferPointerv = Field()
    DrawBuffers = Field()
    UniformMatrix2x3fv = Field()
    UniformMatrix3x2fv = Field()
    UniformMatrix2x4fv = Field()
    UniformMatrix4x2fv = Field()
    UniformMatrix3x4fv = Field()
    UniformMatrix4x3fv = Field()
    BlitFramebuffer = Field()
    RenderbufferStorageMultisample = Field()
    FramebufferTextureLayer = Field()
    MapBufferRange = Field()
    FlushMappedBufferRange = Field()
    BindVertexArray = Field()
    DeleteVertexArrays = Field()
    GenVertexArrays = Field()
    IsVertexArray = Field()
    GetIntegeri_v = Field()
    BeginTransformFeedback = Field()
    EndTransformFeedback = Field()
    BindBufferRange = Field()
    BindBufferBase = Field()
    TransformFeedbackVaryings = Field()
    GetTransformFeedbackVarying = Field()
    VertexAttribIPointer = Field()
    GetVertexAttribIiv = Field()
    GetVertexAttribIuiv = Field()
    VertexAttribI4i = Field()
    VertexAttribI4ui = Field()
    VertexAttribI4iv = Field()
    VertexAttribI4uiv = Field()
    GetUniformuiv = Field()
    GetFragDataLocation = Field()
    Uniform1ui = Field()
    Uniform2ui = Field()
    Uniform3ui = Field()
    Uniform4ui = Field()
    Uniform1uiv = Field()
    Uniform2uiv = Field()
    Uniform3uiv = Field()
    Uniform4uiv = Field()
    ClearBufferiv = Field()
    ClearBufferuiv = Field()
    ClearBufferfv = Field()
    ClearBufferfi = Field()
    GetStringi = Field()
    CopyBufferSubData = Field()
    GetUniformIndices = Field()
    GetActiveUniformsiv = Field()
    GetUniformBlockIndex = Field()
    GetActiveUniformBlockiv = Field()
    GetActiveUniformBlockName = Field()
    UniformBlockBinding = Field()
    DrawArraysInstanced = Field()
    DrawElementsInstanced = Field()
    FenceSync = Field()
    IsSync = Field()
    DeleteSync = Field()
    ClientWaitSync = Field()
    WaitSync = Field()
    GetInteger64v = Field()
    GetSynciv = Field()
    GetInteger64i_v = Field()
    GetBufferParameteri64v = Field()
    GenSamplers = Field()
    DeleteSamplers = Field()
    IsSampler = Field()
    BindSampler = Field()
    SamplerParameteri = Field()
    SamplerParameteriv = Field()
    SamplerParameterf = Field()
    SamplerParameterfv = Field()
    GetSamplerParameteriv = Field()
    GetSamplerParameterfv = Field()
    VertexAttribDivisor = Field()
    BindTransformFeedback = Field()
    DeleteTransformFeedbacks = Field()
    GenTransformFeedbacks = Field()
    IsTransformFeedback = Field()
    PauseTransformFeedback = Field()
    ResumeTransformFeedback = Field()
    GetProgramBinary = Field()
    ProgramBinary = Field()
    ProgramParameteri = Field()
    InvalidateFramebuffer = Field()
    InvalidateSubFramebuffer = Field()
    TexStorage2D = Field()
    TexStorage3D = Field()
    GetInternalformativ = Field()
    DispatchCompute = Field()
    DispatchComputeIndirect = Field()
    DrawArraysIndirect = Field()
    DrawElementsIndirect = Field()
    FramebufferParameteri = Field()
    GetFramebufferParameteriv = Field()
    GetProgramInterfaceiv = Field()
    GetProgramResourceIndex = Field()
    GetProgramResourceName = Field()
    GetProgramResourceiv = Field()
    GetProgramResourceLocation = Field()
    UseProgramStages = Field()
    ActiveShaderProgram = Field()
    CreateShaderProgramv = Field()
    BindProgramPipeline = Field()
    DeleteProgramPipelines = Field()
    GenProgramPipelines = Field()
    IsProgramPipeline = Field()
    GetProgramPipelineiv = Field()
    ProgramUniform1i = Field()
    ProgramUniform2i = Field()
    ProgramUniform3i = Field()
    ProgramUniform4i = Field()
    ProgramUniform1ui = Field()
    ProgramUniform2ui = Field()
    ProgramUniform3ui = Field()
    ProgramUniform4ui = Field()
    ProgramUniform1f = Field()
    ProgramUniform2f = Field()
    ProgramUniform3f = Field()
    ProgramUniform4f = Field()
    ProgramUniform1iv = Field()
    ProgramUniform2iv = Field()
    ProgramUniform3iv = Field()
    ProgramUniform4iv = Field()
    ProgramUniform1uiv = Field()
    ProgramUniform2uiv = Field()
    ProgramUniform3uiv = Field()
    ProgramUniform4uiv = Field()
    ProgramUniform1fv = Field()
    ProgramUniform2fv = Field()
    ProgramUniform3fv = Field()
    ProgramUniform4fv = Field()
    ProgramUniformMatrix2fv = Field()
    ProgramUniformMatrix3fv = Field()
    ProgramUniformMatrix4fv = Field()
    ProgramUniformMatrix2x3fv = Field()
    ProgramUniformMatrix3x2fv = Field()
    ProgramUniformMatrix2x4fv = Field()
    ProgramUniformMatrix4x2fv = Field()
    ProgramUniformMatrix3x4fv = Field()
    ProgramUniformMatrix4x3fv = Field()
    ValidateProgramPipeline = Field()
    GetProgramPipelineInfoLog = Field()
    BindImageTexture = Field()
    GetBooleani_v = Field()
    MemoryBarrier = Field()
    MemoryBarrierByRegion = Field()
    TexStorage2DMultisample = Field()
    GetMultisamplefv = Field()
    SampleMaski = Field()
    GetTexLevelParameteriv = Field()
    GetTexLevelParameterfv = Field()
    BindVertexBuffer = Field()
    VertexAttribFormat = Field()
    VertexAttribIFormat = Field()
    VertexAttribBinding = Field()
    VertexBindingDivisor = Field()
    BlendBarrier = Field()
    BlendEquationSeparatei = Field()
    BlendEquationi = Field()
    BlendFuncSeparatei = Field()
    BlendFunci = Field()
    ColorMaski = Field()
    CopyImageSubData = Field()
    DebugMessageCallback = Field()
    DebugMessageControl = Field()
    DebugMessageInsert = Field()
    Disablei = Field()
    DrawElementsBaseVertex = Field()
    DrawElementsInstancedBaseVertex = Field()
    DrawRangeElementsBaseVertex = Field()
    Enablei = Field()
    FramebufferTexture = Field()
    GetDebugMessageLog = Field()
    GetGraphicsResetStatus = Field()
    GetObjectLabel = Field()
    GetObjectPtrLabel = Field()
    GetPointerv = Field()
    GetSamplerParameterIiv = Field()
    GetSamplerParameterIuiv = Field()
    GetTexParameterIiv = Field()
    GetTexParameterIuiv = Field()
    GetnUniformfv = Field()
    GetnUniformiv = Field()
    GetnUniformuiv = Field()
    IsEnabledi = Field()
    MinSampleShading = Field()
    ObjectLabel = Field()
    ObjectPtrLabel = Field()
    PatchParameteri = Field()
    PopDebugGroup = Field()
    PrimitiveBoundingBox = Field()
    PushDebugGroup = Field()
    ReadnPixels = Field()
    SamplerParameterIiv = Field()
    SamplerParameterIuiv = Field()
    TexBuffer = Field()
    TexBufferRange = Field()
    TexParameterIiv = Field()
    TexParameterIuiv = Field()
    TexStorage3DMultisample = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @ReadBuffer.GET
    def _getReadBuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::ReadBuffer'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLExtraFunctionsPrivate::Functions::ReadBuffer
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10ReadBuffer',
      )

    @DrawRangeElements.GET
    def _getDrawRangeElements(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLuint, GLsizei,
      GLenum, const void *)
      QOpenGLExtraFunctionsPrivate::Functions::DrawRangeElements'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLuint, GLsizei,
      #      GLenum, const void *)
      #      QOpenGLExtraFunctionsPrivate::Functions::DrawRangeElements
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17DrawRangeEl'
          'ements',
      )

    @TexImage3D.GET
    def _getTexImage3D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLsizei,
      GLsizei, GLsizei, GLint, GLenum, GLenum, const void *)
      QOpenGLExtraFunctionsPrivate::Functions::TexImage3D'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLint, GLsizei,
      #      GLsizei, GLsizei, GLint, GLenum, GLenum, const void *)
      #      QOpenGLExtraFunctionsPrivate::Functions::TexImage3D
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10TexImage3D',
      )

    @TexSubImage3D.GET
    def _getTexSubImage3D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLint, GLint,
      GLsizei, GLsizei, GLsizei, GLenum, GLenum, const void *)
      QOpenGLExtraFunctionsPrivate::Functions::TexSubImage3D'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
      #      GLsizei, GLsizei, GLsizei, GLenum, GLenum, const void *)
      #      QOpenGLExtraFunctionsPrivate::Functions::TexSubImage3D
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13TexSubImage'
          '3D',
      )

    @CopyTexSubImage3D.GET
    def _getCopyTexSubImage3D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLint, GLint,
      GLint, GLint, GLsizei, GLsizei)
      QOpenGLExtraFunctionsPrivate::Functions::CopyTexSubImage3D'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
      #      GLint, GLint, GLsizei, GLsizei)
      #      QOpenGLExtraFunctionsPrivate::Functions::CopyTexSubImage3D
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17CopyTexSubI'
          'mage3D',
      )

    @CompressedTexImage3D.GET
    def _getCompressedTexImage3D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLenum, GLsizei,
      GLsizei, GLsizei, GLint, GLsizei, const void *)
      QOpenGLExtraFunctionsPrivate::Functions::CompressedTexImage3D'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLenum, GLsizei,
      #      GLsizei, GLsizei, GLint, GLsizei, const void *)
      #      QOpenGLExtraFunctionsPrivate::Functions::CompressedTexImage3D
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions20CompressedT'
          'exImage3D',
      )

    @CompressedTexSubImage3D.GET
    def _getCompressedTexSubImage3D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLint, GLint,
      GLsizei, GLsizei, GLsizei, GLenum, GLsizei, const void *)
      QOpenGLExtraFunctionsPrivate::Functions::CompressedTexSubImage3D'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
      #      GLsizei, GLsizei, GLsizei, GLenum, GLsizei, const void *)
      #      QOpenGLExtraFunctionsPrivate::Functions::CompressedTexSubImage3D
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions23CompressedT'
          'exSubImage3D',
      )

    @GenQueries.GET
    def _getGenQueries(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GenQueries'.
      """
      #  reads the data member void (*)(GLsizei, GLuint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GenQueries
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10GenQueries',
      )

    @DeleteQueries.GET
    def _getDeleteQueries(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::DeleteQueries'.
      """
      #  reads the data member void (*)(GLsizei, const GLuint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::DeleteQueries
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13DeleteQueri'
          'es',
      )

    @IsQuery.GET
    def _getIsQuery(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::IsQuery'.
      """
      #  reads the data member GLboolean (*)(GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::IsQuery
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions7IsQuery',
      )

    @BeginQuery.GET
    def _getBeginQuery(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::BeginQuery'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::BeginQuery
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10BeginQuery',
      )

    @EndQuery.GET
    def _getEndQuery(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::EndQuery'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLExtraFunctionsPrivate::Functions::EndQuery
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions8EndQuery',
      )

    @GetQueryiv.GET
    def _getGetQueryiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetQueryiv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetQueryiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10GetQueryiv',
      )

    @GetQueryObjectuiv.GET
    def _getGetQueryObjectuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetQueryObjectuiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLuint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetQueryObjectuiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17GetQueryObj'
          'ectuiv',
      )

    @UnmapBuffer.GET
    def _getUnmapBuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::UnmapBuffer'.
      """
      #  reads the data member GLboolean (*)(GLenum)
      #      QOpenGLExtraFunctionsPrivate::Functions::UnmapBuffer
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions11UnmapBuffer',
      )

    @GetBufferPointerv.GET
    def _getGetBufferPointerv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, void **)
      QOpenGLExtraFunctionsPrivate::Functions::GetBufferPointerv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, void **)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetBufferPointerv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17GetBufferPo'
          'interv',
      )

    @DrawBuffers.GET
    def _getDrawBuffers(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, const GLenum *)
      QOpenGLExtraFunctionsPrivate::Functions::DrawBuffers'.
      """
      #  reads the data member void (*)(GLsizei, const GLenum *)
      #      QOpenGLExtraFunctionsPrivate::Functions::DrawBuffers
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions11DrawBuffers',
      )

    @UniformMatrix2x3fv.GET
    def _getUniformMatrix2x3fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix2x3fv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, GLboolean, const
      #      GLfloat *)
      #      QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix2x3fv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18UniformMatr'
          'ix2x3fv',
      )

    @UniformMatrix3x2fv.GET
    def _getUniformMatrix3x2fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix3x2fv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, GLboolean, const
      #      GLfloat *)
      #      QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix3x2fv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18UniformMatr'
          'ix3x2fv',
      )

    @UniformMatrix2x4fv.GET
    def _getUniformMatrix2x4fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix2x4fv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, GLboolean, const
      #      GLfloat *)
      #      QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix2x4fv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18UniformMatr'
          'ix2x4fv',
      )

    @UniformMatrix4x2fv.GET
    def _getUniformMatrix4x2fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix4x2fv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, GLboolean, const
      #      GLfloat *)
      #      QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix4x2fv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18UniformMatr'
          'ix4x2fv',
      )

    @UniformMatrix3x4fv.GET
    def _getUniformMatrix3x4fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix3x4fv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, GLboolean, const
      #      GLfloat *)
      #      QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix3x4fv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18UniformMatr'
          'ix3x4fv',
      )

    @UniformMatrix4x3fv.GET
    def _getUniformMatrix4x3fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, GLboolean, const
      GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix4x3fv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, GLboolean, const
      #      GLfloat *)
      #      QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix4x3fv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18UniformMatr'
          'ix4x3fv',
      )

    @BlitFramebuffer.GET
    def _getBlitFramebuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLint, GLint, GLint,
      GLint, GLint, GLint, GLbitfield, GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::BlitFramebuffer'.
      """
      #  reads the data member void (*)(GLint, GLint, GLint, GLint, GLint,
      #      GLint, GLint, GLint, GLbitfield, GLenum)
      #      QOpenGLExtraFunctionsPrivate::Functions::BlitFramebuffer
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions15BlitFramebu'
          'ffer',
      )

    @RenderbufferStorageMultisample.GET
    def _getRenderbufferStorageMultisample(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei)
      QOpenGLExtraFunctionsPrivate::Functions::RenderbufferStorageMultisample'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      #      GLsizei) QOpenGLExtraFunctionsPrivate::Functions::
      #      RenderbufferStorageMultisample
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions30Renderbuffe'
          'rStorageMultisample',
      )

    @FramebufferTextureLayer.GET
    def _getFramebufferTextureLayer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLuint, GLint, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::FramebufferTextureLayer'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLuint, GLint, GLint)
      #      QOpenGLExtraFunctionsPrivate::Functions::FramebufferTextureLayer
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions23Framebuffer'
          'TextureLayer',
      )

    @MapBufferRange.GET
    def _getMapBufferRange(self) -> Optional[int]:
      """
      Reads Qt's data member 'void *(*)(GLenum, GLintptr, GLsizeiptr,
      GLbitfield) QOpenGLExtraFunctionsPrivate::Functions::MapBufferRange'.
      """
      #  reads the data member void *(*)(GLenum, GLintptr, GLsizeiptr,
      #      GLbitfield)
      #      QOpenGLExtraFunctionsPrivate::Functions::MapBufferRange
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions14MapBufferRa'
          'nge',
      )

    @FlushMappedBufferRange.GET
    def _getFlushMappedBufferRange(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLintptr, GLsizeiptr)
      QOpenGLExtraFunctionsPrivate::Functions::FlushMappedBufferRange'.
      """
      #  reads the data member void (*)(GLenum, GLintptr, GLsizeiptr)
      #      QOpenGLExtraFunctionsPrivate::Functions::FlushMappedBufferRange
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions22FlushMapped'
          'BufferRange',
      )

    @BindVertexArray.GET
    def _getBindVertexArray(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::BindVertexArray'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::BindVertexArray
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions15BindVertexA'
          'rray',
      )

    @DeleteVertexArrays.GET
    def _getDeleteVertexArrays(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::DeleteVertexArrays'.
      """
      #  reads the data member void (*)(GLsizei, const GLuint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::DeleteVertexArrays
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18DeleteVerte'
          'xArrays',
      )

    @GenVertexArrays.GET
    def _getGenVertexArrays(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GenVertexArrays'.
      """
      #  reads the data member void (*)(GLsizei, GLuint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GenVertexArrays
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions15GenVertexAr'
          'rays',
      )

    @IsVertexArray.GET
    def _getIsVertexArray(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::IsVertexArray'.
      """
      #  reads the data member GLboolean (*)(GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::IsVertexArray
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13IsVertexArr'
          'ay',
      )

    @GetIntegeri_v.GET
    def _getGetIntegeri_v(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetIntegeri_v'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetIntegeri_v
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13GetIntegeri'
          '_v',
      )

    @BeginTransformFeedback.GET
    def _getBeginTransformFeedback(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::BeginTransformFeedback'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLExtraFunctionsPrivate::Functions::BeginTransformFeedback
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions22BeginTransf'
          'ormFeedback',
      )

    @EndTransformFeedback.GET
    def _getEndTransformFeedback(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)()
      QOpenGLExtraFunctionsPrivate::Functions::EndTransformFeedback'.
      """
      #  reads the data member void (*)()
      #      QOpenGLExtraFunctionsPrivate::Functions::EndTransformFeedback
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions20EndTransfor'
          'mFeedback',
      )

    @BindBufferRange.GET
    def _getBindBufferRange(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLuint, GLintptr,
      GLsizeiptr) QOpenGLExtraFunctionsPrivate::Functions::BindBufferRange'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLuint, GLintptr,
      #      GLsizeiptr)
      #      QOpenGLExtraFunctionsPrivate::Functions::BindBufferRange
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions15BindBufferR'
          'ange',
      )

    @BindBufferBase.GET
    def _getBindBufferBase(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::BindBufferBase'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::BindBufferBase
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions14BindBufferB'
          'ase',
      )

    @TransformFeedbackVaryings.GET
    def _getTransformFeedbackVaryings(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, const GLchar *const
      *, GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::TransformFeedbackVaryings'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, const GLchar *const
      #      *, GLenum) QOpenGLExtraFunctionsPrivate::Functions::
      #      TransformFeedbackVaryings
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions25TransformFe'
          'edbackVaryings',
      )

    @GetTransformFeedbackVarying.GET
    def _getGetTransformFeedbackVarying(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLsizei, GLsizei *,
      GLsizei *, GLenum *, GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::GetTransformFeedbackVarying'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *,
      #      GLsizei *, GLenum *, GLchar *)
      #      QOpenGLExtraFunctionsPrivate::Functions::
      #      GetTransformFeedbackVarying
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions27GetTransfor'
          'mFeedbackVarying',
      )

    @VertexAttribIPointer.GET
    def _getVertexAttribIPointer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLenum, GLsizei, const
      void *) QOpenGLExtraFunctionsPrivate::Functions::VertexAttribIPointer'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLenum, GLsizei, const
      #      void *)
      #      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribIPointer
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions20VertexAttri'
          'bIPointer',
      )

    @GetVertexAttribIiv.GET
    def _getGetVertexAttribIiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetVertexAttribIiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetVertexAttribIiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18GetVertexAt'
          'tribIiv',
      )

    @GetVertexAttribIuiv.GET
    def _getGetVertexAttribIuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetVertexAttribIuiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLuint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetVertexAttribIuiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19GetVertexAt'
          'tribIuiv',
      )

    @VertexAttribI4i.GET
    def _getVertexAttribI4i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint, GLint, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribI4i'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint)
      #      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribI4i
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions15VertexAttri'
          'bI4i',
      )

    @VertexAttribI4ui.GET
    def _getVertexAttribI4ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLuint, GLuint,
      GLuint) QOpenGLExtraFunctionsPrivate::Functions::VertexAttribI4ui'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLuint, GLuint,
      #      GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribI4ui
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16VertexAttri'
          'bI4ui',
      )

    @VertexAttribI4iv.GET
    def _getVertexAttribI4iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribI4iv'.
      """
      #  reads the data member void (*)(GLuint, const GLint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribI4iv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16VertexAttri'
          'bI4iv',
      )

    @VertexAttribI4uiv.GET
    def _getVertexAttribI4uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribI4uiv'.
      """
      #  reads the data member void (*)(GLuint, const GLuint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribI4uiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17VertexAttri'
          'bI4uiv',
      )

    @GetUniformuiv.GET
    def _getGetUniformuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetUniformuiv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLuint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetUniformuiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13GetUniformu'
          'iv',
      )

    @GetFragDataLocation.GET
    def _getGetFragDataLocation(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLint (*)(GLuint, const GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::GetFragDataLocation'.
      """
      #  reads the data member GLint (*)(GLuint, const GLchar *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetFragDataLocation
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19GetFragData'
          'Location',
      )

    @Uniform1ui.GET
    def _getUniform1ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::Uniform1ui'.
      """
      #  reads the data member void (*)(GLint, GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::Uniform1ui
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10Uniform1ui',
      )

    @Uniform2ui.GET
    def _getUniform2ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::Uniform2ui'.
      """
      #  reads the data member void (*)(GLint, GLuint, GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::Uniform2ui
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10Uniform2ui',
      )

    @Uniform3ui.GET
    def _getUniform3ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLuint, GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::Uniform3ui'.
      """
      #  reads the data member void (*)(GLint, GLuint, GLuint, GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::Uniform3ui
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10Uniform3ui',
      )

    @Uniform4ui.GET
    def _getUniform4ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLuint, GLuint, GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::Uniform4ui'.
      """
      #  reads the data member void (*)(GLint, GLuint, GLuint, GLuint,
      #      GLuint) QOpenGLExtraFunctionsPrivate::Functions::Uniform4ui
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10Uniform4ui',
      )

    @Uniform1uiv.GET
    def _getUniform1uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::Uniform1uiv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLuint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::Uniform1uiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions11Uniform1uiv',
      )

    @Uniform2uiv.GET
    def _getUniform2uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::Uniform2uiv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLuint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::Uniform2uiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions11Uniform2uiv',
      )

    @Uniform3uiv.GET
    def _getUniform3uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::Uniform3uiv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLuint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::Uniform3uiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions11Uniform3uiv',
      )

    @Uniform4uiv.GET
    def _getUniform4uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::Uniform4uiv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLuint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::Uniform4uiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions11Uniform4uiv',
      )

    @ClearBufferiv.GET
    def _getClearBufferiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, const GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::ClearBufferiv'.
      """
      #  reads the data member void (*)(GLenum, GLint, const GLint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::ClearBufferiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13ClearBuffer'
          'iv',
      )

    @ClearBufferuiv.GET
    def _getClearBufferuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::ClearBufferuiv'.
      """
      #  reads the data member void (*)(GLenum, GLint, const GLuint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::ClearBufferuiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions14ClearBuffer'
          'uiv',
      )

    @ClearBufferfv.GET
    def _getClearBufferfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ClearBufferfv'.
      """
      #  reads the data member void (*)(GLenum, GLint, const GLfloat *)
      #      QOpenGLExtraFunctionsPrivate::Functions::ClearBufferfv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13ClearBuffer'
          'fv',
      )

    @ClearBufferfi.GET
    def _getClearBufferfi(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLfloat, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::ClearBufferfi'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLfloat, GLint)
      #      QOpenGLExtraFunctionsPrivate::Functions::ClearBufferfi
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13ClearBuffer'
          'fi',
      )

    @GetStringi.GET
    def _getGetStringi(self) -> Optional[int]:
      """
      Reads Qt's data member 'const GLubyte *(*)(GLenum, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::GetStringi'.
      """
      #  reads the data member const GLubyte *(*)(GLenum, GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetStringi
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10GetStringi',
      )

    @CopyBufferSubData.GET
    def _getCopyBufferSubData(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLintptr, GLintptr,
      GLsizeiptr)
      QOpenGLExtraFunctionsPrivate::Functions::CopyBufferSubData'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLintptr, GLintptr,
      #      GLsizeiptr)
      #      QOpenGLExtraFunctionsPrivate::Functions::CopyBufferSubData
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17CopyBufferS'
          'ubData',
      )

    @GetUniformIndices.GET
    def _getGetUniformIndices(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, const GLchar *const
      *, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetUniformIndices'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, const GLchar *const
      #      *, GLuint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetUniformIndices
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17GetUniformI'
          'ndices',
      )

    @GetActiveUniformsiv.GET
    def _getGetActiveUniformsiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, const GLuint *,
      GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetActiveUniformsiv'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, const GLuint *,
      #      GLenum, GLint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetActiveUniformsiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19GetActiveUn'
          'iformsiv',
      )

    @GetUniformBlockIndex.GET
    def _getGetUniformBlockIndex(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLuint (*)(GLuint, const GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::GetUniformBlockIndex'.
      """
      #  reads the data member GLuint (*)(GLuint, const GLchar *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetUniformBlockIndex
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions20GetUniformB'
          'lockIndex',
      )

    @GetActiveUniformBlockiv.GET
    def _getGetActiveUniformBlockiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetActiveUniformBlockiv'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLenum, GLint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetActiveUniformBlockiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions23GetActiveUn'
          'iformBlockiv',
      )

    @GetActiveUniformBlockName.GET
    def _getGetActiveUniformBlockName(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLsizei, GLsizei *,
      GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::GetActiveUniformBlockName'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *,
      #      GLchar *) QOpenGLExtraFunctionsPrivate::Functions::
      #      GetActiveUniformBlockName
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions25GetActiveUn'
          'iformBlockName',
      )

    @UniformBlockBinding.GET
    def _getUniformBlockBinding(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::UniformBlockBinding'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::UniformBlockBinding
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19UniformBloc'
          'kBinding',
      )

    @DrawArraysInstanced.GET
    def _getDrawArraysInstanced(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLsizei, GLsizei)
      QOpenGLExtraFunctionsPrivate::Functions::DrawArraysInstanced'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLsizei, GLsizei)
      #      QOpenGLExtraFunctionsPrivate::Functions::DrawArraysInstanced
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19DrawArraysI'
          'nstanced',
      )

    @DrawElementsInstanced.GET
    def _getDrawElementsInstanced(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, const void *,
      GLsizei)
      QOpenGLExtraFunctionsPrivate::Functions::DrawElementsInstanced'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLenum, const void
      #      *, GLsizei)
      #      QOpenGLExtraFunctionsPrivate::Functions::DrawElementsInstanced
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions21DrawElement'
          'sInstanced',
      )

    @FenceSync.GET
    def _getFenceSync(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLsync (*)(GLenum, GLbitfield)
      QOpenGLExtraFunctionsPrivate::Functions::FenceSync'.
      """
      #  reads the data member GLsync (*)(GLenum, GLbitfield)
      #      QOpenGLExtraFunctionsPrivate::Functions::FenceSync
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions9FenceSync',
      )

    @IsSync.GET
    def _getIsSync(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLsync)
      QOpenGLExtraFunctionsPrivate::Functions::IsSync'.
      """
      #  reads the data member GLboolean (*)(GLsync)
      #      QOpenGLExtraFunctionsPrivate::Functions::IsSync
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions6IsSync',
      )

    @DeleteSync.GET
    def _getDeleteSync(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsync)
      QOpenGLExtraFunctionsPrivate::Functions::DeleteSync'.
      """
      #  reads the data member void (*)(GLsync)
      #      QOpenGLExtraFunctionsPrivate::Functions::DeleteSync
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10DeleteSync',
      )

    @ClientWaitSync.GET
    def _getClientWaitSync(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLenum (*)(GLsync, GLbitfield, GLuint64)
      QOpenGLExtraFunctionsPrivate::Functions::ClientWaitSync'.
      """
      #  reads the data member GLenum (*)(GLsync, GLbitfield, GLuint64)
      #      QOpenGLExtraFunctionsPrivate::Functions::ClientWaitSync
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions14ClientWaitS'
          'ync',
      )

    @WaitSync.GET
    def _getWaitSync(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsync, GLbitfield, GLuint64)
      QOpenGLExtraFunctionsPrivate::Functions::WaitSync'.
      """
      #  reads the data member void (*)(GLsync, GLbitfield, GLuint64)
      #      QOpenGLExtraFunctionsPrivate::Functions::WaitSync
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions8WaitSync',
      )

    @GetInteger64v.GET
    def _getGetInteger64v(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint64 *)
      QOpenGLExtraFunctionsPrivate::Functions::GetInteger64v'.
      """
      #  reads the data member void (*)(GLenum, GLint64 *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetInteger64v
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13GetInteger6'
          '4v',
      )

    @GetSynciv.GET
    def _getGetSynciv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsync, GLenum, GLsizei, GLsizei *,
      GLint *) QOpenGLExtraFunctionsPrivate::Functions::GetSynciv'.
      """
      #  reads the data member void (*)(GLsync, GLenum, GLsizei, GLsizei *,
      #      GLint *) QOpenGLExtraFunctionsPrivate::Functions::GetSynciv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions9GetSynciv',
      )

    @GetInteger64i_v.GET
    def _getGetInteger64i_v(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLint64 *)
      QOpenGLExtraFunctionsPrivate::Functions::GetInteger64i_v'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLint64 *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetInteger64i_v
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions15GetInteger6'
          '4i_v',
      )

    @GetBufferParameteri64v.GET
    def _getGetBufferParameteri64v(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint64 *)
      QOpenGLExtraFunctionsPrivate::Functions::GetBufferParameteri64v'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint64 *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetBufferParameteri64v
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions22GetBufferPa'
          'rameteri64v',
      )

    @GenSamplers.GET
    def _getGenSamplers(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GenSamplers'.
      """
      #  reads the data member void (*)(GLsizei, GLuint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GenSamplers
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions11GenSamplers',
      )

    @DeleteSamplers.GET
    def _getDeleteSamplers(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::DeleteSamplers'.
      """
      #  reads the data member void (*)(GLsizei, const GLuint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::DeleteSamplers
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions14DeleteSampl'
          'ers',
      )

    @IsSampler.GET
    def _getIsSampler(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::IsSampler'.
      """
      #  reads the data member GLboolean (*)(GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::IsSampler
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions9IsSampler',
      )

    @BindSampler.GET
    def _getBindSampler(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::BindSampler'.
      """
      #  reads the data member void (*)(GLuint, GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::BindSampler
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions11BindSampler',
      )

    @SamplerParameteri.GET
    def _getSamplerParameteri(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameteri'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint)
      #      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameteri
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17SamplerPara'
          'meteri',
      )

    @SamplerParameteriv.GET
    def _getSamplerParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, const GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameteriv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, const GLint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameteriv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18SamplerPara'
          'meteriv',
      )

    @SamplerParameterf.GET
    def _getSamplerParameterf(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLfloat)
      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameterf'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLfloat)
      #      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameterf
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17SamplerPara'
          'meterf',
      )

    @SamplerParameterfv.GET
    def _getSamplerParameterfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameterfv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, const GLfloat *)
      #      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameterfv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18SamplerPara'
          'meterfv',
      )

    @GetSamplerParameteriv.GET
    def _getGetSamplerParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetSamplerParameteriv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetSamplerParameteriv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions21GetSamplerP'
          'arameteriv',
      )

    @GetSamplerParameterfv.GET
    def _getGetSamplerParameterfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::GetSamplerParameterfv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLfloat *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetSamplerParameterfv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions21GetSamplerP'
          'arameterfv',
      )

    @VertexAttribDivisor.GET
    def _getVertexAttribDivisor(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribDivisor'.
      """
      #  reads the data member void (*)(GLuint, GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribDivisor
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19VertexAttri'
          'bDivisor',
      )

    @BindTransformFeedback.GET
    def _getBindTransformFeedback(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::BindTransformFeedback'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::BindTransformFeedback
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions21BindTransfo'
          'rmFeedback',
      )

    @DeleteTransformFeedbacks.GET
    def _getDeleteTransformFeedbacks(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::DeleteTransformFeedbacks'.
      """
      #  reads the data member void (*)(GLsizei, const GLuint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::
      #      DeleteTransformFeedbacks
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions24DeleteTrans'
          'formFeedbacks',
      )

    @GenTransformFeedbacks.GET
    def _getGenTransformFeedbacks(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GenTransformFeedbacks'.
      """
      #  reads the data member void (*)(GLsizei, GLuint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GenTransformFeedbacks
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions21GenTransfor'
          'mFeedbacks',
      )

    @IsTransformFeedback.GET
    def _getIsTransformFeedback(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::IsTransformFeedback'.
      """
      #  reads the data member GLboolean (*)(GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::IsTransformFeedback
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19IsTransform'
          'Feedback',
      )

    @PauseTransformFeedback.GET
    def _getPauseTransformFeedback(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)()
      QOpenGLExtraFunctionsPrivate::Functions::PauseTransformFeedback'.
      """
      #  reads the data member void (*)()
      #      QOpenGLExtraFunctionsPrivate::Functions::PauseTransformFeedback
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions22PauseTransf'
          'ormFeedback',
      )

    @ResumeTransformFeedback.GET
    def _getResumeTransformFeedback(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)()
      QOpenGLExtraFunctionsPrivate::Functions::ResumeTransformFeedback'.
      """
      #  reads the data member void (*)()
      #      QOpenGLExtraFunctionsPrivate::Functions::ResumeTransformFeedback
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions23ResumeTrans'
          'formFeedback',
      )

    @GetProgramBinary.GET
    def _getGetProgramBinary(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, GLsizei *, GLenum *,
      void *) QOpenGLExtraFunctionsPrivate::Functions::GetProgramBinary'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLenum *,
      #      void *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetProgramBinary
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16GetProgramB'
          'inary',
      )

    @ProgramBinary.GET
    def _getProgramBinary(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, const void *, GLsizei)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramBinary'.
      """
      #  reads the data member void (*)(GLuint, GLenum, const void *,
      #      GLsizei) QOpenGLExtraFunctionsPrivate::Functions::ProgramBinary
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13ProgramBina'
          'ry',
      )

    @ProgramParameteri.GET
    def _getProgramParameteri(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramParameteri'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint)
      #      QOpenGLExtraFunctionsPrivate::Functions::ProgramParameteri
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17ProgramPara'
          'meteri',
      )

    @InvalidateFramebuffer.GET
    def _getInvalidateFramebuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, const GLenum *)
      QOpenGLExtraFunctionsPrivate::Functions::InvalidateFramebuffer'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, const GLenum *)
      #      QOpenGLExtraFunctionsPrivate::Functions::InvalidateFramebuffer
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions21InvalidateF'
          'ramebuffer',
      )

    @InvalidateSubFramebuffer.GET
    def _getInvalidateSubFramebuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, const GLenum *,
      GLint, GLint, GLsizei, GLsizei)
      QOpenGLExtraFunctionsPrivate::Functions::InvalidateSubFramebuffer'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, const GLenum *,
      #      GLint, GLint, GLsizei, GLsizei)
      #      QOpenGLExtraFunctionsPrivate::Functions::
      #      InvalidateSubFramebuffer
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions24InvalidateS'
          'ubFramebuffer',
      )

    @TexStorage2D.GET
    def _getTexStorage2D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei) QOpenGLExtraFunctionsPrivate::Functions::TexStorage2D'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      #      GLsizei) QOpenGLExtraFunctionsPrivate::Functions::TexStorage2D
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions12TexStorage2'
          'D',
      )

    @TexStorage3D.GET
    def _getTexStorage3D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei, GLsizei)
      QOpenGLExtraFunctionsPrivate::Functions::TexStorage3D'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      #      GLsizei, GLsizei)
      #      QOpenGLExtraFunctionsPrivate::Functions::TexStorage3D
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions12TexStorage3'
          'D',
      )

    @GetInternalformativ.GET
    def _getGetInternalformativ(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum, GLsizei, GLint
      *) QOpenGLExtraFunctionsPrivate::Functions::GetInternalformativ'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLenum, GLsizei,
      #      GLint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetInternalformativ
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19GetInternal'
          'formativ',
      )

    @DispatchCompute.GET
    def _getDispatchCompute(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::DispatchCompute'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::DispatchCompute
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions15DispatchCom'
          'pute',
      )

    @DispatchComputeIndirect.GET
    def _getDispatchComputeIndirect(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLintptr)
      QOpenGLExtraFunctionsPrivate::Functions::DispatchComputeIndirect'.
      """
      #  reads the data member void (*)(GLintptr)
      #      QOpenGLExtraFunctionsPrivate::Functions::DispatchComputeIndirect
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions23DispatchCom'
          'puteIndirect',
      )

    @DrawArraysIndirect.GET
    def _getDrawArraysIndirect(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const void *)
      QOpenGLExtraFunctionsPrivate::Functions::DrawArraysIndirect'.
      """
      #  reads the data member void (*)(GLenum, const void *)
      #      QOpenGLExtraFunctionsPrivate::Functions::DrawArraysIndirect
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18DrawArraysI'
          'ndirect',
      )

    @DrawElementsIndirect.GET
    def _getDrawElementsIndirect(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const void *)
      QOpenGLExtraFunctionsPrivate::Functions::DrawElementsIndirect'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const void *)
      #      QOpenGLExtraFunctionsPrivate::Functions::DrawElementsIndirect
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions20DrawElement'
          'sIndirect',
      )

    @FramebufferParameteri.GET
    def _getFramebufferParameteri(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::FramebufferParameteri'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint)
      #      QOpenGLExtraFunctionsPrivate::Functions::FramebufferParameteri
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions21Framebuffer'
          'Parameteri',
      )

    @GetFramebufferParameteriv.GET
    def _getGetFramebufferParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetFramebufferParameteriv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::
      #      GetFramebufferParameteriv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions25GetFramebuf'
          'ferParameteriv',
      )

    @GetProgramInterfaceiv.GET
    def _getGetProgramInterfaceiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetProgramInterfaceiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLenum, GLint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetProgramInterfaceiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions21GetProgramI'
          'nterfaceiv',
      )

    @GetProgramResourceIndex.GET
    def _getGetProgramResourceIndex(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLuint (*)(GLuint, GLenum, const GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::GetProgramResourceIndex'.
      """
      #  reads the data member GLuint (*)(GLuint, GLenum, const GLchar *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetProgramResourceIndex
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions23GetProgramR'
          'esourceIndex',
      )

    @GetProgramResourceName.GET
    def _getGetProgramResourceName(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLuint, GLsizei,
      GLsizei *, GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::GetProgramResourceName'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLuint, GLsizei,
      #      GLsizei *, GLchar *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetProgramResourceName
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions22GetProgramR'
          'esourceName',
      )

    @GetProgramResourceiv.GET
    def _getGetProgramResourceiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLuint, GLsizei, const
      GLenum *, GLsizei, GLsizei *, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetProgramResourceiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLuint, GLsizei,
      #      const GLenum *, GLsizei, GLsizei *, GLint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetProgramResourceiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions20GetProgramR'
          'esourceiv',
      )

    @GetProgramResourceLocation.GET
    def _getGetProgramResourceLocation(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLint (*)(GLuint, GLenum, const GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::GetProgramResourceLocation'.
      """
      #  reads the data member GLint (*)(GLuint, GLenum, const GLchar *)
      #      QOpenGLExtraFunctionsPrivate::Functions::
      #      GetProgramResourceLocation
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions26GetProgramR'
          'esourceLocation',
      )

    @UseProgramStages.GET
    def _getUseProgramStages(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLbitfield, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::UseProgramStages'.
      """
      #  reads the data member void (*)(GLuint, GLbitfield, GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::UseProgramStages
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16UseProgramS'
          'tages',
      )

    @ActiveShaderProgram.GET
    def _getActiveShaderProgram(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::ActiveShaderProgram'.
      """
      #  reads the data member void (*)(GLuint, GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::ActiveShaderProgram
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19ActiveShade'
          'rProgram',
      )

    @CreateShaderProgramv.GET
    def _getCreateShaderProgramv(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLuint (*)(GLenum, GLsizei, const GLchar *const
      *) QOpenGLExtraFunctionsPrivate::Functions::CreateShaderProgramv'.
      """
      #  reads the data member GLuint (*)(GLenum, GLsizei, const GLchar
      #      *const *)
      #      QOpenGLExtraFunctionsPrivate::Functions::CreateShaderProgramv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions20CreateShade'
          'rProgramv',
      )

    @BindProgramPipeline.GET
    def _getBindProgramPipeline(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::BindProgramPipeline'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::BindProgramPipeline
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19BindProgram'
          'Pipeline',
      )

    @DeleteProgramPipelines.GET
    def _getDeleteProgramPipelines(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::DeleteProgramPipelines'.
      """
      #  reads the data member void (*)(GLsizei, const GLuint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::DeleteProgramPipelines
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions22DeleteProgr'
          'amPipelines',
      )

    @GenProgramPipelines.GET
    def _getGenProgramPipelines(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GenProgramPipelines'.
      """
      #  reads the data member void (*)(GLsizei, GLuint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GenProgramPipelines
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19GenProgramP'
          'ipelines',
      )

    @IsProgramPipeline.GET
    def _getIsProgramPipeline(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::IsProgramPipeline'.
      """
      #  reads the data member GLboolean (*)(GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::IsProgramPipeline
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17IsProgramPi'
          'peline',
      )

    @GetProgramPipelineiv.GET
    def _getGetProgramPipelineiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetProgramPipelineiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetProgramPipelineiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions20GetProgramP'
          'ipelineiv',
      )

    @ProgramUniform1i.GET
    def _getProgramUniform1i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1i'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint)
      #      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1i
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16ProgramUnif'
          'orm1i',
      )

    @ProgramUniform2i.GET
    def _getProgramUniform2i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2i'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint, GLint)
      #      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2i
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16ProgramUnif'
          'orm2i',
      )

    @ProgramUniform3i.GET
    def _getProgramUniform3i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint, GLint, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3i'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint)
      #      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3i
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16ProgramUnif'
          'orm3i',
      )

    @ProgramUniform4i.GET
    def _getProgramUniform4i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint, GLint, GLint,
      GLint) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4i'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
      #      GLint) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4i
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16ProgramUnif'
          'orm4i',
      )

    @ProgramUniform1ui.GET
    def _getProgramUniform1ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1ui'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1ui
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUnif'
          'orm1ui',
      )

    @ProgramUniform2ui.GET
    def _getProgramUniform2ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2ui'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLuint, GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2ui
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUnif'
          'orm2ui',
      )

    @ProgramUniform3ui.GET
    def _getProgramUniform3ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLuint, GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3ui'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLuint, GLuint,
      #      GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3ui
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUnif'
          'orm3ui',
      )

    @ProgramUniform4ui.GET
    def _getProgramUniform4ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLuint, GLuint, GLuint,
      GLuint) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4ui'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLuint, GLuint,
      #      GLuint, GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4ui
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUnif'
          'orm4ui',
      )

    @ProgramUniform1f.GET
    def _getProgramUniform1f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLfloat)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1f'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLfloat)
      #      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1f
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16ProgramUnif'
          'orm1f',
      )

    @ProgramUniform2f.GET
    def _getProgramUniform2f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLfloat, GLfloat)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2f'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLfloat, GLfloat)
      #      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2f
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16ProgramUnif'
          'orm2f',
      )

    @ProgramUniform3f.GET
    def _getProgramUniform3f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLfloat, GLfloat,
      GLfloat) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3f'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLfloat, GLfloat,
      #      GLfloat)
      #      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3f
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16ProgramUnif'
          'orm3f',
      )

    @ProgramUniform4f.GET
    def _getProgramUniform4f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLfloat, GLfloat,
      GLfloat, GLfloat)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4f'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLfloat, GLfloat,
      #      GLfloat, GLfloat)
      #      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4f
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16ProgramUnif'
          'orm4f',
      )

    @ProgramUniform1iv.GET
    def _getProgramUniform1iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1iv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const GLint
      #      *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1iv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUnif'
          'orm1iv',
      )

    @ProgramUniform2iv.GET
    def _getProgramUniform2iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2iv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const GLint
      #      *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2iv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUnif'
          'orm2iv',
      )

    @ProgramUniform3iv.GET
    def _getProgramUniform3iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3iv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const GLint
      #      *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3iv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUnif'
          'orm3iv',
      )

    @ProgramUniform4iv.GET
    def _getProgramUniform4iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4iv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const GLint
      #      *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4iv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUnif'
          'orm4iv',
      )

    @ProgramUniform1uiv.GET
    def _getProgramUniform1uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLuint
      *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1uiv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const GLuint
      #      *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1uiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18ProgramUnif'
          'orm1uiv',
      )

    @ProgramUniform2uiv.GET
    def _getProgramUniform2uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLuint
      *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2uiv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const GLuint
      #      *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2uiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18ProgramUnif'
          'orm2uiv',
      )

    @ProgramUniform3uiv.GET
    def _getProgramUniform3uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLuint
      *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3uiv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const GLuint
      #      *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3uiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18ProgramUnif'
          'orm3uiv',
      )

    @ProgramUniform4uiv.GET
    def _getProgramUniform4uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLuint
      *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4uiv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const GLuint
      #      *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4uiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18ProgramUnif'
          'orm4uiv',
      )

    @ProgramUniform1fv.GET
    def _getProgramUniform1fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLfloat
      *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1fv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const GLfloat
      #      *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1fv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUnif'
          'orm1fv',
      )

    @ProgramUniform2fv.GET
    def _getProgramUniform2fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLfloat
      *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2fv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const GLfloat
      #      *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2fv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUnif'
          'orm2fv',
      )

    @ProgramUniform3fv.GET
    def _getProgramUniform3fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLfloat
      *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3fv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const GLfloat
      #      *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3fv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUnif'
          'orm3fv',
      )

    @ProgramUniform4fv.GET
    def _getProgramUniform4fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, const GLfloat
      *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4fv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, const GLfloat
      #      *) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4fv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUnif'
          'orm4fv',
      )

    @ProgramUniformMatrix2fv.GET
    def _getProgramUniformMatrix2fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix2fv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLfloat *)
      #      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix2fv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions23ProgramUnif'
          'ormMatrix2fv',
      )

    @ProgramUniformMatrix3fv.GET
    def _getProgramUniformMatrix3fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix3fv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLfloat *)
      #      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix3fv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions23ProgramUnif'
          'ormMatrix3fv',
      )

    @ProgramUniformMatrix4fv.GET
    def _getProgramUniformMatrix4fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix4fv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLfloat *)
      #      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix4fv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions23ProgramUnif'
          'ormMatrix4fv',
      )

    @ProgramUniformMatrix2x3fv.GET
    def _getProgramUniformMatrix2x3fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix2x3fv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLfloat *) QOpenGLExtraFunctionsPrivate::Functions::
      #      ProgramUniformMatrix2x3fv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions25ProgramUnif'
          'ormMatrix2x3fv',
      )

    @ProgramUniformMatrix3x2fv.GET
    def _getProgramUniformMatrix3x2fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix3x2fv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLfloat *) QOpenGLExtraFunctionsPrivate::Functions::
      #      ProgramUniformMatrix3x2fv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions25ProgramUnif'
          'ormMatrix3x2fv',
      )

    @ProgramUniformMatrix2x4fv.GET
    def _getProgramUniformMatrix2x4fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix2x4fv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLfloat *) QOpenGLExtraFunctionsPrivate::Functions::
      #      ProgramUniformMatrix2x4fv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions25ProgramUnif'
          'ormMatrix2x4fv',
      )

    @ProgramUniformMatrix4x2fv.GET
    def _getProgramUniformMatrix4x2fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix4x2fv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLfloat *) QOpenGLExtraFunctionsPrivate::Functions::
      #      ProgramUniformMatrix4x2fv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions25ProgramUnif'
          'ormMatrix4x2fv',
      )

    @ProgramUniformMatrix3x4fv.GET
    def _getProgramUniformMatrix3x4fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix3x4fv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLfloat *) QOpenGLExtraFunctionsPrivate::Functions::
      #      ProgramUniformMatrix3x4fv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions25ProgramUnif'
          'ormMatrix3x4fv',
      )

    @ProgramUniformMatrix4x3fv.GET
    def _getProgramUniformMatrix4x3fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLboolean,
      const GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix4x3fv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean,
      #      const GLfloat *) QOpenGLExtraFunctionsPrivate::Functions::
      #      ProgramUniformMatrix4x3fv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions25ProgramUnif'
          'ormMatrix4x3fv',
      )

    @ValidateProgramPipeline.GET
    def _getValidateProgramPipeline(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::ValidateProgramPipeline'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::ValidateProgramPipeline
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions23ValidatePro'
          'gramPipeline',
      )

    @GetProgramPipelineInfoLog.GET
    def _getGetProgramPipelineInfoLog(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, GLsizei *, GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::GetProgramPipelineInfoLog'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLchar *)
      #      QOpenGLExtraFunctionsPrivate::Functions::
      #      GetProgramPipelineInfoLog
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions25GetProgramP'
          'ipelineInfoLog',
      )

    @BindImageTexture.GET
    def _getBindImageTexture(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLint, GLboolean,
      GLint, GLenum, GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::BindImageTexture'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLint, GLboolean,
      #      GLint, GLenum, GLenum)
      #      QOpenGLExtraFunctionsPrivate::Functions::BindImageTexture
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16BindImageTe'
          'xture',
      )

    @GetBooleani_v.GET
    def _getGetBooleani_v(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLboolean *)
      QOpenGLExtraFunctionsPrivate::Functions::GetBooleani_v'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLboolean *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetBooleani_v
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13GetBooleani'
          '_v',
      )

    @MemoryBarrier.GET
    def _getMemoryBarrier(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLbitfield)
      QOpenGLExtraFunctionsPrivate::Functions::MemoryBarrier'.
      """
      #  reads the data member void (*)(GLbitfield)
      #      QOpenGLExtraFunctionsPrivate::Functions::MemoryBarrier
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13MemoryBarri'
          'er',
      )

    @MemoryBarrierByRegion.GET
    def _getMemoryBarrierByRegion(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLbitfield)
      QOpenGLExtraFunctionsPrivate::Functions::MemoryBarrierByRegion'.
      """
      #  reads the data member void (*)(GLbitfield)
      #      QOpenGLExtraFunctionsPrivate::Functions::MemoryBarrierByRegion
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions21MemoryBarri'
          'erByRegion',
      )

    @TexStorage2DMultisample.GET
    def _getTexStorage2DMultisample(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei, GLboolean)
      QOpenGLExtraFunctionsPrivate::Functions::TexStorage2DMultisample'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      #      GLsizei, GLboolean)
      #      QOpenGLExtraFunctionsPrivate::Functions::TexStorage2DMultisample
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions23TexStorage2'
          'DMultisample',
      )

    @GetMultisamplefv.GET
    def _getGetMultisamplefv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::GetMultisamplefv'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLfloat *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetMultisamplefv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16GetMultisam'
          'plefv',
      )

    @SampleMaski.GET
    def _getSampleMaski(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLbitfield)
      QOpenGLExtraFunctionsPrivate::Functions::SampleMaski'.
      """
      #  reads the data member void (*)(GLuint, GLbitfield)
      #      QOpenGLExtraFunctionsPrivate::Functions::SampleMaski
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions11SampleMaski',
      )

    @GetTexLevelParameteriv.GET
    def _getGetTexLevelParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetTexLevelParameteriv'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLenum, GLint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetTexLevelParameteriv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions22GetTexLevel'
          'Parameteriv',
      )

    @GetTexLevelParameterfv.GET
    def _getGetTexLevelParameterfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLenum, GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::GetTexLevelParameterfv'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLenum, GLfloat *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetTexLevelParameterfv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions22GetTexLevel'
          'Parameterfv',
      )

    @BindVertexBuffer.GET
    def _getBindVertexBuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLintptr, GLsizei)
      QOpenGLExtraFunctionsPrivate::Functions::BindVertexBuffer'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLintptr, GLsizei)
      #      QOpenGLExtraFunctionsPrivate::Functions::BindVertexBuffer
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16BindVertexB'
          'uffer',
      )

    @VertexAttribFormat.GET
    def _getVertexAttribFormat(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLenum, GLboolean,
      GLuint) QOpenGLExtraFunctionsPrivate::Functions::VertexAttribFormat'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLenum, GLboolean,
      #      GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribFormat
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18VertexAttri'
          'bFormat',
      )

    @VertexAttribIFormat.GET
    def _getVertexAttribIFormat(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLenum, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribIFormat'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLenum, GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribIFormat
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19VertexAttri'
          'bIFormat',
      )

    @VertexAttribBinding.GET
    def _getVertexAttribBinding(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribBinding'.
      """
      #  reads the data member void (*)(GLuint, GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribBinding
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19VertexAttri'
          'bBinding',
      )

    @VertexBindingDivisor.GET
    def _getVertexBindingDivisor(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::VertexBindingDivisor'.
      """
      #  reads the data member void (*)(GLuint, GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::VertexBindingDivisor
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions20VertexBindi'
          'ngDivisor',
      )

    @BlendBarrier.GET
    def _getBlendBarrier(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)()
      QOpenGLExtraFunctionsPrivate::Functions::BlendBarrier'.
      """
      #  reads the data member void (*)()
      #      QOpenGLExtraFunctionsPrivate::Functions::BlendBarrier
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions12BlendBarrie'
          'r',
      )

    @BlendEquationSeparatei.GET
    def _getBlendEquationSeparatei(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::BlendEquationSeparatei'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLenum)
      #      QOpenGLExtraFunctionsPrivate::Functions::BlendEquationSeparatei
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions22BlendEquati'
          'onSeparatei',
      )

    @BlendEquationi.GET
    def _getBlendEquationi(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::BlendEquationi'.
      """
      #  reads the data member void (*)(GLuint, GLenum)
      #      QOpenGLExtraFunctionsPrivate::Functions::BlendEquationi
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions14BlendEquati'
          'oni',
      )

    @BlendFuncSeparatei.GET
    def _getBlendFuncSeparatei(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLenum, GLenum,
      GLenum) QOpenGLExtraFunctionsPrivate::Functions::BlendFuncSeparatei'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLenum, GLenum,
      #      GLenum)
      #      QOpenGLExtraFunctionsPrivate::Functions::BlendFuncSeparatei
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18BlendFuncSe'
          'paratei',
      )

    @BlendFunci.GET
    def _getBlendFunci(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLenum)
      QOpenGLExtraFunctionsPrivate::Functions::BlendFunci'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLenum)
      #      QOpenGLExtraFunctionsPrivate::Functions::BlendFunci
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10BlendFunci',
      )

    @ColorMaski.GET
    def _getColorMaski(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLboolean, GLboolean,
      GLboolean, GLboolean)
      QOpenGLExtraFunctionsPrivate::Functions::ColorMaski'.
      """
      #  reads the data member void (*)(GLuint, GLboolean, GLboolean,
      #      GLboolean, GLboolean)
      #      QOpenGLExtraFunctionsPrivate::Functions::ColorMaski
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10ColorMaski',
      )

    @CopyImageSubData.GET
    def _getCopyImageSubData(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint, GLint, GLint,
      GLint, GLuint, GLenum, GLint, GLint, GLint, GLint, GLsizei, GLsizei,
      GLsizei) QOpenGLExtraFunctionsPrivate::Functions::CopyImageSubData'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint, GLint, GLint,
      #      GLint, GLuint, GLenum, GLint, GLint, GLint, GLint, GLsizei,
      #      GLsizei, GLsizei)
      #      QOpenGLExtraFunctionsPrivate::Functions::CopyImageSubData
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16CopyImageSu'
          'bData',
      )

    @DebugMessageCallback.GET
    def _getDebugMessageCallback(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLDEBUGPROC, const void *)
      QOpenGLExtraFunctionsPrivate::Functions::DebugMessageCallback'.
      """
      #  reads the data member void (*)(GLDEBUGPROC, const void *)
      #      QOpenGLExtraFunctionsPrivate::Functions::DebugMessageCallback
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions20DebugMessag'
          'eCallback',
      )

    @DebugMessageControl.GET
    def _getDebugMessageControl(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum, GLsizei, const
      GLuint *, GLboolean)
      QOpenGLExtraFunctionsPrivate::Functions::DebugMessageControl'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLenum, GLsizei,
      #      const GLuint *, GLboolean)
      #      QOpenGLExtraFunctionsPrivate::Functions::DebugMessageControl
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19DebugMessag'
          'eControl',
      )

    @DebugMessageInsert.GET
    def _getDebugMessageInsert(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLuint, GLenum,
      GLsizei, const GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::DebugMessageInsert'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLuint, GLenum,
      #      GLsizei, const GLchar *)
      #      QOpenGLExtraFunctionsPrivate::Functions::DebugMessageInsert
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18DebugMessag'
          'eInsert',
      )

    @Disablei.GET
    def _getDisablei(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::Disablei'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::Disablei
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions8Disablei',
      )

    @DrawElementsBaseVertex.GET
    def _getDrawElementsBaseVertex(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, const void *,
      GLint)
      QOpenGLExtraFunctionsPrivate::Functions::DrawElementsBaseVertex'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLenum, const void
      #      *, GLint)
      #      QOpenGLExtraFunctionsPrivate::Functions::DrawElementsBaseVertex
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions22DrawElement'
          'sBaseVertex',
      )

    @DrawElementsInstancedBaseVertex.GET
    def _getDrawElementsInstancedBaseVertex(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, const void *,
      GLsizei, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::DrawElementsInstancedBaseVertex'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLenum, const void
      #      *, GLsizei, GLint) QOpenGLExtraFunctionsPrivate::Functions::
      #      DrawElementsInstancedBaseVertex
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions31DrawElement'
          'sInstancedBaseVertex',
      )

    @DrawRangeElementsBaseVertex.GET
    def _getDrawRangeElementsBaseVertex(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLuint, GLsizei,
      GLenum, const void *, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::DrawRangeElementsBaseVertex'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLuint, GLsizei,
      #      GLenum, const void *, GLint)
      #      QOpenGLExtraFunctionsPrivate::Functions::
      #      DrawRangeElementsBaseVertex
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions27DrawRangeEl'
          'ementsBaseVertex',
      )

    @Enablei.GET
    def _getEnablei(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::Enablei'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::Enablei
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions7Enablei',
      )

    @FramebufferTexture.GET
    def _getFramebufferTexture(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLuint, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::FramebufferTexture'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLuint, GLint)
      #      QOpenGLExtraFunctionsPrivate::Functions::FramebufferTexture
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18Framebuffer'
          'Texture',
      )

    @GetDebugMessageLog.GET
    def _getGetDebugMessageLog(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLuint (*)(GLuint, GLsizei, GLenum *, GLenum *,
      GLuint *, GLenum *, GLsizei *, GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::GetDebugMessageLog'.
      """
      #  reads the data member GLuint (*)(GLuint, GLsizei, GLenum *, GLenum
      #      *, GLuint *, GLenum *, GLsizei *, GLchar *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetDebugMessageLog
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18GetDebugMes'
          'sageLog',
      )

    @GetGraphicsResetStatus.GET
    def _getGetGraphicsResetStatus(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLenum (*)()
      QOpenGLExtraFunctionsPrivate::Functions::GetGraphicsResetStatus'.
      """
      #  reads the data member GLenum (*)()
      #      QOpenGLExtraFunctionsPrivate::Functions::GetGraphicsResetStatus
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions22GetGraphics'
          'ResetStatus',
      )

    @GetObjectLabel.GET
    def _getGetObjectLabel(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLsizei, GLsizei *,
      GLchar *) QOpenGLExtraFunctionsPrivate::Functions::GetObjectLabel'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLsizei, GLsizei *,
      #      GLchar *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetObjectLabel
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions14GetObjectLa'
          'bel',
      )

    @GetObjectPtrLabel.GET
    def _getGetObjectPtrLabel(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const void *, GLsizei, GLsizei *,
      GLchar *) QOpenGLExtraFunctionsPrivate::Functions::GetObjectPtrLabel'.
      """
      #  reads the data member void (*)(const void *, GLsizei, GLsizei *,
      #      GLchar *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetObjectPtrLabel
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17GetObjectPt'
          'rLabel',
      )

    @GetPointerv.GET
    def _getGetPointerv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, void **)
      QOpenGLExtraFunctionsPrivate::Functions::GetPointerv'.
      """
      #  reads the data member void (*)(GLenum, void **)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetPointerv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions11GetPointerv',
      )

    @GetSamplerParameterIiv.GET
    def _getGetSamplerParameterIiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetSamplerParameterIiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetSamplerParameterIiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions22GetSamplerP'
          'arameterIiv',
      )

    @GetSamplerParameterIuiv.GET
    def _getGetSamplerParameterIuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetSamplerParameterIuiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLuint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetSamplerParameterIuiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions23GetSamplerP'
          'arameterIuiv',
      )

    @GetTexParameterIiv.GET
    def _getGetTexParameterIiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetTexParameterIiv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetTexParameterIiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18GetTexParam'
          'eterIiv',
      )

    @GetTexParameterIuiv.GET
    def _getGetTexParameterIuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetTexParameterIuiv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLuint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetTexParameterIuiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19GetTexParam'
          'eterIuiv',
      )

    @GetnUniformfv.GET
    def _getGetnUniformfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLfloat *)
      QOpenGLExtraFunctionsPrivate::Functions::GetnUniformfv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLfloat *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetnUniformfv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13GetnUniform'
          'fv',
      )

    @GetnUniformiv.GET
    def _getGetnUniformiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetnUniformiv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetnUniformiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13GetnUniform'
          'iv',
      )

    @GetnUniformuiv.GET
    def _getGetnUniformuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::GetnUniformuiv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLuint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::GetnUniformuiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions14GetnUniform'
          'uiv',
      )

    @IsEnabledi.GET
    def _getIsEnabledi(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLenum, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::IsEnabledi'.
      """
      #  reads the data member GLboolean (*)(GLenum, GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::IsEnabledi
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10IsEnabledi',
      )

    @MinSampleShading.GET
    def _getMinSampleShading(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat)
      QOpenGLExtraFunctionsPrivate::Functions::MinSampleShading'.
      """
      #  reads the data member void (*)(GLfloat)
      #      QOpenGLExtraFunctionsPrivate::Functions::MinSampleShading
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16MinSampleSh'
          'ading',
      )

    @ObjectLabel.GET
    def _getObjectLabel(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLsizei, const GLchar
      *) QOpenGLExtraFunctionsPrivate::Functions::ObjectLabel'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLsizei, const GLchar
      #      *) QOpenGLExtraFunctionsPrivate::Functions::ObjectLabel
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions11ObjectLabel',
      )

    @ObjectPtrLabel.GET
    def _getObjectPtrLabel(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const void *, GLsizei, const GLchar *)
      QOpenGLExtraFunctionsPrivate::Functions::ObjectPtrLabel'.
      """
      #  reads the data member void (*)(const void *, GLsizei, const GLchar
      #      *) QOpenGLExtraFunctionsPrivate::Functions::ObjectPtrLabel
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions14ObjectPtrLa'
          'bel',
      )

    @PatchParameteri.GET
    def _getPatchParameteri(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint)
      QOpenGLExtraFunctionsPrivate::Functions::PatchParameteri'.
      """
      #  reads the data member void (*)(GLenum, GLint)
      #      QOpenGLExtraFunctionsPrivate::Functions::PatchParameteri
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions15PatchParame'
          'teri',
      )

    @PopDebugGroup.GET
    def _getPopDebugGroup(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)()
      QOpenGLExtraFunctionsPrivate::Functions::PopDebugGroup'.
      """
      #  reads the data member void (*)()
      #      QOpenGLExtraFunctionsPrivate::Functions::PopDebugGroup
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13PopDebugGro'
          'up',
      )

    @PrimitiveBoundingBox.GET
    def _getPrimitiveBoundingBox(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat, GLfloat, GLfloat,
      GLfloat, GLfloat, GLfloat, GLfloat)
      QOpenGLExtraFunctionsPrivate::Functions::PrimitiveBoundingBox'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat,
      #      GLfloat, GLfloat, GLfloat, GLfloat)
      #      QOpenGLExtraFunctionsPrivate::Functions::PrimitiveBoundingBox
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions20PrimitiveBo'
          'undingBox',
      )

    @PushDebugGroup.GET
    def _getPushDebugGroup(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLsizei, const GLchar
      *) QOpenGLExtraFunctionsPrivate::Functions::PushDebugGroup'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLsizei, const GLchar
      #      *) QOpenGLExtraFunctionsPrivate::Functions::PushDebugGroup
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions14PushDebugGr'
          'oup',
      )

    @ReadnPixels.GET
    def _getReadnPixels(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLsizei, GLsizei,
      GLenum, GLenum, GLsizei, void *)
      QOpenGLExtraFunctionsPrivate::Functions::ReadnPixels'.
      """
      #  reads the data member void (*)(GLint, GLint, GLsizei, GLsizei,
      #      GLenum, GLenum, GLsizei, void *)
      #      QOpenGLExtraFunctionsPrivate::Functions::ReadnPixels
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions11ReadnPixels',
      )

    @SamplerParameterIiv.GET
    def _getSamplerParameterIiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, const GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameterIiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, const GLint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameterIiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19SamplerPara'
          'meterIiv',
      )

    @SamplerParameterIuiv.GET
    def _getSamplerParameterIuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameterIuiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, const GLuint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameterIuiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions20SamplerPara'
          'meterIuiv',
      )

    @TexBuffer.GET
    def _getTexBuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLuint)
      QOpenGLExtraFunctionsPrivate::Functions::TexBuffer'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLuint)
      #      QOpenGLExtraFunctionsPrivate::Functions::TexBuffer
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions9TexBuffer',
      )

    @TexBufferRange.GET
    def _getTexBufferRange(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLuint, GLintptr,
      GLsizeiptr) QOpenGLExtraFunctionsPrivate::Functions::TexBufferRange'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLuint, GLintptr,
      #      GLsizeiptr)
      #      QOpenGLExtraFunctionsPrivate::Functions::TexBufferRange
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions14TexBufferRa'
          'nge',
      )

    @TexParameterIiv.GET
    def _getTexParameterIiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLint *)
      QOpenGLExtraFunctionsPrivate::Functions::TexParameterIiv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::TexParameterIiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions15TexParamete'
          'rIiv',
      )

    @TexParameterIuiv.GET
    def _getTexParameterIuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLuint *)
      QOpenGLExtraFunctionsPrivate::Functions::TexParameterIuiv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLuint *)
      #      QOpenGLExtraFunctionsPrivate::Functions::TexParameterIuiv
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16TexParamete'
          'rIuiv',
      )

    @TexStorage3DMultisample.GET
    def _getTexStorage3DMultisample(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei, GLsizei, GLboolean)
      QOpenGLExtraFunctionsPrivate::Functions::TexStorage3DMultisample'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      #      GLsizei, GLsizei, GLboolean)
      #      QOpenGLExtraFunctionsPrivate::Functions::TexStorage3DMultisample
      return self.uglySide.call(
          'ritual_get_28QOpenGLExtraFunctionsPrivate9Functions23TexStorage3'
          'DMultisample',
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
          QOpenGLExtraFunctionsPrivate.Functions, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN28QOpenGLExtraFunctionsPrivate9FunctionsC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLExtraFunctionsPrivate.Functions,
    ) -> None:
      """
      Calls Qt's 'QOpenGLExtraFunctionsPrivate::Functions::Functions(const
      QOpenGLExtraFunctionsPrivate::Functions &other)' at once, as C++ does:
      Qt reads what it is handed as it is now.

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
          QOpenGLExtraFunctionsPrivate.Functions, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN28QOpenGLExtraFunctionsPrivate9FunctionsC1ERKS0_',
              self._valueOf(other),
          ))
      self._getUglySide()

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
    Calls Qt's
    'QOpenGLExtraFunctionsPrivate::QOpenGLExtraFunctionsPrivate(const
    QOpenGLExtraFunctionsPrivate &other)' at once, as C++ does: Qt reads what
    it is handed as it is now.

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
    self._noteCreation(
        QOpenGLExtraFunctionsPrivate, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN28QOpenGLExtraFunctionsPrivateC1ERKS_',
            self._valueOf(other),
        ))
    self._getUglySide()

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
