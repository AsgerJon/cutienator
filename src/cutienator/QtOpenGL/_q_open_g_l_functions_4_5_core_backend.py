"""
QOpenGLFunctions_4_5_CoreBackend binding of the Qt C++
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


class QOpenGLFunctions_4_5_CoreBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_4_5_CoreBackend: a plain Python
  object standing in front of one C++ QOpenGLFunctions_4_5_CoreBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_4_5_CoreBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_4_5_CoreBackend around as a copy, so every C++
  QOpenGLFunctions_4_5_CoreBackend behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_4_5_CoreBackend that has a ritual
  and that Python can call so far, 2 names in all: 'versionStatus', 'init'.
  It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QOpenGLFunctions_4_5_CoreBackend::~QOpenGLFunctions_4_5_CoreBackend()':
    the destructor: Python removes its C++ QOpenGLFunctions_4_5_CoreBackend
    by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on
  'QOpenGLFunctions_4_5_CoreBackend.

  What to expect
  --------------

  - The C++ QOpenGLFunctions_4_5_CoreBackend is created at the first use, not
    by 'QOpenGLFunctions_4_5_CoreBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_4_5_CoreBackend back gives a copy
    the ritual made for Python, in a new cute
    QOpenGLFunctions_4_5_CoreBackend.
  - Qt's private 'init', for which Qt's library has no name, is written by
    hand on Qt's code: 'backend.init()' asks the backend's context again for
    the address of each function of OpenGL 4.5 the class declares. A backend
    without a context is refused with 'RuntimeError'.
  """

  #  The classes Qt writes inside QOpenGLFunctions_4_5_CoreBackend, each a
  #  class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_4_5_CoreBackend::Functions: a
    plain Python object standing in front of one C++
    QOpenGLFunctions_4_5_CoreBackend::Functions.

    C++ hands a QOpenGLFunctions_4_5_CoreBackend::Functions around as a copy,
    so every C++ QOpenGLFunctions_4_5_CoreBackend::Functions behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_4_5_CoreBackend::Functions yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QOpenGLFunctions_4_5_CoreBackend::Functions that Python can read are
    attributes, 106 in all: 'TextureBarrier', 'ReadnPixels',
    'GetnUniformuiv', 'GetnUniformiv', 'GetnUniformfv', 'GetnUniformdv',
    'GetnTexImage', 'GetnCompressedTexImage', 'GetGraphicsResetStatus',
    'GetCompressedTextureSubImage', 'GetTextureSubImage',
    'MemoryBarrierByRegion', 'CreateQueries', 'CreateProgramPipelines',
    'CreateSamplers', 'GetVertexArrayIndexed64iv', 'GetVertexArrayIndexediv',
    'GetVertexArrayiv', 'VertexArrayBindingDivisor',
    'VertexArrayAttribLFormat', 'VertexArrayAttribIFormat',
    'VertexArrayAttribFormat', 'VertexArrayAttribBinding',
    'VertexArrayVertexBuffers', 'VertexArrayVertexBuffer',
    'VertexArrayElementBuffer', 'EnableVertexArrayAttrib',
    'DisableVertexArrayAttrib', 'CreateVertexArrays',
    'GetTextureParameteriv', 'GetTextureParameterIuiv',
    'GetTextureParameterIiv', 'GetTextureParameterfv',
    'GetTextureLevelParameteriv', 'GetTextureLevelParameterfv',
    'GetCompressedTextureImage', 'GetTextureImage', 'BindTextureUnit',
    'GenerateTextureMipmap', 'TextureParameteriv', 'TextureParameterIuiv',
    'TextureParameterIiv', 'TextureParameteri', 'TextureParameterfv',
    'TextureParameterf', 'CopyTextureSubImage3D', 'CopyTextureSubImage2D',
    'CopyTextureSubImage1D', 'CompressedTextureSubImage3D',
    'CompressedTextureSubImage2D', 'CompressedTextureSubImage1D',
    'TextureSubImage3D', 'TextureSubImage2D', 'TextureSubImage1D',
    'TextureStorage3DMultisample', 'TextureStorage2DMultisample',
    'TextureStorage3D', 'TextureStorage2D', 'TextureStorage1D',
    'TextureBufferRange', 'TextureBuffer', 'CreateTextures',
    'GetNamedRenderbufferParameteriv', 'NamedRenderbufferStorageMultisample',
    'NamedRenderbufferStorage', 'CreateRenderbuffers',
    'GetNamedFramebufferAttachmentParameteriv',
    'GetNamedFramebufferParameteriv', 'CheckNamedFramebufferStatus',
    'BlitNamedFramebuffer', 'ClearNamedFramebufferfi',
    'ClearNamedFramebufferfv', 'ClearNamedFramebufferuiv',
    'ClearNamedFramebufferiv', 'InvalidateNamedFramebufferSubData',
    'InvalidateNamedFramebufferData', 'NamedFramebufferReadBuffer',
    'NamedFramebufferDrawBuffers', 'NamedFramebufferDrawBuffer',
    'NamedFramebufferTextureLayer', 'NamedFramebufferTexture',
    'NamedFramebufferParameteri', 'NamedFramebufferRenderbuffer',
    'CreateFramebuffers', 'GetNamedBufferSubData', 'GetNamedBufferPointerv',
    'GetNamedBufferParameteri64v', 'GetNamedBufferParameteriv',
    'FlushMappedNamedBufferRange', 'UnmapNamedBuffer', 'MapNamedBufferRange',
    'MapNamedBuffer', 'ClearNamedBufferSubData', 'ClearNamedBufferData',
    'CopyNamedBufferSubData', 'NamedBufferSubData', 'NamedBufferData',
    'NamedBufferStorage', 'CreateBuffers', 'GetTransformFeedbacki64_v',
    'GetTransformFeedbacki_v', 'GetTransformFeedbackiv',
    'TransformFeedbackBufferRange', 'TransformFeedbackBufferBase',
    'CreateTransformFeedbacks', 'ClipControl'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_4_5_CoreBackend::Functions::~Functions()': the
      destructor: Python removes its C++
      QOpenGLFunctions_4_5_CoreBackend::Functions by it, and has no other use
      for it.
    - Qt's 'writes the data member void (*)()
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureBarrier': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLsizei, GLsizei,
      GLenum, GLenum, GLsizei, void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::ReadnPixels': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnUniformuiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnUniformiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, GLfloat
      *) QOpenGLFunctions_4_5_CoreBackend::Functions::GetnUniformfv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, GLdouble
      *) QOpenGLFunctions_4_5_CoreBackend::Functions::GetnUniformdv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLenum, GLenum,
      GLsizei, void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnTexImage': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLsizei, void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnCompressedTexImage': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLenum (*)()
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetGraphicsResetStatus': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint, GLsizei, GLsizei, GLsizei, GLsizei, void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      GetCompressedTextureSubImage': a data member of a type Python has no
      way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint, GLsizei, GLsizei, GLsizei, GLenum, GLenum, GLsizei, void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureSubImage': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLbitfield)
      QOpenGLFunctions_4_5_CoreBackend::Functions::MemoryBarrierByRegion': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateQueries': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateProgramPipelines': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateSamplers': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLenum, GLint64
      *) QOpenGLFunctions_4_5_CoreBackend::Functions::
      GetVertexArrayIndexed64iv': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetVertexArrayIndexediv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetVertexArrayiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      VertexArrayBindingDivisor': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLint, GLenum,
      GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayAttribLFormat':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLint, GLenum,
      GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayAttribIFormat':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLint, GLenum,
      GLboolean, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayAttribFormat':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayAttribBinding':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLsizei, const
      GLuint *, const GLintptr *, const GLsizei *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayVertexBuffers':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLuint, GLintptr,
      GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayVertexBuffer':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayElementBuffer':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::EnableVertexArrayAttrib':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::DisableVertexArrayAttrib':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateVertexArrays': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureParameteriv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureParameterIuiv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureParameterIiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLfloat *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureParameterfv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      GetTextureLevelParameteriv': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLenum, GLfloat *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      GetTextureLevelParameterfv': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLsizei, void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      GetCompressedTextureImage': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLenum, GLenum,
      GLsizei, void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureImage': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::BindTextureUnit': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GenerateTextureMipmap': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, const GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameteriv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, const GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameterIuiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, const GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameterIiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameteri': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, const GLfloat *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameterfv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLfloat)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameterf': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint, GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CopyTextureSubImage3D': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CopyTextureSubImage2D': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint, GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CopyTextureSubImage1D': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint, GLsizei, GLsizei, GLsizei, GLenum, GLsizei, const void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      CompressedTextureSubImage3D': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint, GLint,
      GLsizei, GLsizei, GLenum, GLsizei, const void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      CompressedTextureSubImage2D': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint, GLsizei,
      GLenum, GLsizei, const void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      CompressedTextureSubImage1D': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint, GLsizei, GLsizei, GLsizei, GLenum, GLenum, const void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureSubImage3D': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint, GLint,
      GLsizei, GLsizei, GLenum, GLenum, const void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureSubImage2D': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint, GLsizei,
      GLenum, GLenum, const void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureSubImage1D': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, GLenum, GLsizei,
      GLsizei, GLsizei, GLboolean)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      TextureStorage3DMultisample': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, GLenum, GLsizei,
      GLsizei, GLboolean) QOpenGLFunctions_4_5_CoreBackend::Functions::
      TextureStorage2DMultisample': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, GLenum, GLsizei,
      GLsizei, GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureStorage3D': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, GLenum, GLsizei,
      GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureStorage2D': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, GLenum, GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureStorage1D': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLuint, GLintptr,
      GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureBufferRange': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureBuffer': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateTextures': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      GetNamedRenderbufferParameteriv': a data member of a type Python has no
      way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, GLenum, GLsizei,
      GLsizei) QOpenGLFunctions_4_5_CoreBackend::Functions::
      NamedRenderbufferStorageMultisample': a data member of a type Python
      has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLsizei, GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedRenderbufferStorage':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateRenderbuffers': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      GetNamedFramebufferAttachmentParameteriv': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      GetNamedFramebufferParameteriv': a data member of a type Python has no
      way to hand over yet.
    - Qt's 'writes the data member GLenum (*)(GLuint, GLenum)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      CheckNamedFramebufferStatus': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLint, GLint,
      GLint, GLint, GLint, GLint, GLint, GLint, GLbitfield, GLenum)
      QOpenGLFunctions_4_5_CoreBackend::Functions::BlitNamedFramebuffer': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLfloat, GLint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedFramebufferfi':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint, const
      GLfloat *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedFramebufferfv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint, const
      GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedFramebufferuiv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint, const
      GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedFramebufferiv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, const GLenum *,
      GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      InvalidateNamedFramebufferSubData': a data member of a type Python has
      no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, const GLenum *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      InvalidateNamedFramebufferData': a data member of a type Python has no
      way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      NamedFramebufferReadBuffer': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, const GLenum *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      NamedFramebufferDrawBuffers': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      NamedFramebufferDrawBuffer': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLuint, GLint,
      GLint) QOpenGLFunctions_4_5_CoreBackend::Functions::
      NamedFramebufferTextureLayer': a data member of a type Python has no
      way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLuint, GLint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedFramebufferTexture':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      NamedFramebufferParameteri': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLenum, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      NamedFramebufferRenderbuffer': a data member of a type Python has no
      way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateFramebuffers': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLintptr, GLsizeiptr,
      void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetNamedBufferSubData': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLvoid **)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetNamedBufferPointerv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint64 *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      GetNamedBufferParameteri64v': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      GetNamedBufferParameteriv': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLintptr, GLsizeiptr)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      FlushMappedNamedBufferRange': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::UnmapNamedBuffer': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLvoid *(*)(GLuint, GLintptr, GLsizeiptr,
      GLbitfield)
      QOpenGLFunctions_4_5_CoreBackend::Functions::MapNamedBufferRange': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLvoid *(*)(GLuint, GLenum)
      QOpenGLFunctions_4_5_CoreBackend::Functions::MapNamedBuffer': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLintptr,
      GLsizeiptr, GLenum, GLenum, const void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedBufferSubData':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLenum, GLenum,
      const void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedBufferData': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLintptr,
      GLintptr, GLsizeiptr)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CopyNamedBufferSubData': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLintptr, GLsizeiptr,
      const void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedBufferSubData': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizeiptr, const void *,
      GLenum) QOpenGLFunctions_4_5_CoreBackend::Functions::NamedBufferData':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizeiptr, const void *,
      GLbitfield)
      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedBufferStorage': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateBuffers': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLuint, GLint64
      *) QOpenGLFunctions_4_5_CoreBackend::Functions::
      GetTransformFeedbacki64_v': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLuint, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTransformFeedbacki_v':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTransformFeedbackiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLuint, GLintptr,
      GLsizeiptr) QOpenGLFunctions_4_5_CoreBackend::Functions::
      TransformFeedbackBufferRange': a data member of a type Python has no
      way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      TransformFeedbackBufferBase': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateTransformFeedbacks':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum)
      QOpenGLFunctions_4_5_CoreBackend::Functions::ClipControl': a data
      member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_4_5_CoreBackend::Functions is created at the
      first use, not by 'QOpenGLFunctions_4_5_CoreBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_4_5_CoreBackend::Functions back
      gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_4_5_CoreBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_4_5_CoreBackend::Functions'

    #  Qt's '~QOpenGLFunctions_4_5_CoreBackend::Functions()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QOpenGLFunctions_4_5_CoreBackend::Functions behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN32QOpenGLFunctions_4_5_CoreBackend9FunctionsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QOpenGLFunctions_4_5_CoreBackend::Functions,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    TextureBarrier = Field()
    ReadnPixels = Field()
    GetnUniformuiv = Field()
    GetnUniformiv = Field()
    GetnUniformfv = Field()
    GetnUniformdv = Field()
    GetnTexImage = Field()
    GetnCompressedTexImage = Field()
    GetGraphicsResetStatus = Field()
    GetCompressedTextureSubImage = Field()
    GetTextureSubImage = Field()
    MemoryBarrierByRegion = Field()
    CreateQueries = Field()
    CreateProgramPipelines = Field()
    CreateSamplers = Field()
    GetVertexArrayIndexed64iv = Field()
    GetVertexArrayIndexediv = Field()
    GetVertexArrayiv = Field()
    VertexArrayBindingDivisor = Field()
    VertexArrayAttribLFormat = Field()
    VertexArrayAttribIFormat = Field()
    VertexArrayAttribFormat = Field()
    VertexArrayAttribBinding = Field()
    VertexArrayVertexBuffers = Field()
    VertexArrayVertexBuffer = Field()
    VertexArrayElementBuffer = Field()
    EnableVertexArrayAttrib = Field()
    DisableVertexArrayAttrib = Field()
    CreateVertexArrays = Field()
    GetTextureParameteriv = Field()
    GetTextureParameterIuiv = Field()
    GetTextureParameterIiv = Field()
    GetTextureParameterfv = Field()
    GetTextureLevelParameteriv = Field()
    GetTextureLevelParameterfv = Field()
    GetCompressedTextureImage = Field()
    GetTextureImage = Field()
    BindTextureUnit = Field()
    GenerateTextureMipmap = Field()
    TextureParameteriv = Field()
    TextureParameterIuiv = Field()
    TextureParameterIiv = Field()
    TextureParameteri = Field()
    TextureParameterfv = Field()
    TextureParameterf = Field()
    CopyTextureSubImage3D = Field()
    CopyTextureSubImage2D = Field()
    CopyTextureSubImage1D = Field()
    CompressedTextureSubImage3D = Field()
    CompressedTextureSubImage2D = Field()
    CompressedTextureSubImage1D = Field()
    TextureSubImage3D = Field()
    TextureSubImage2D = Field()
    TextureSubImage1D = Field()
    TextureStorage3DMultisample = Field()
    TextureStorage2DMultisample = Field()
    TextureStorage3D = Field()
    TextureStorage2D = Field()
    TextureStorage1D = Field()
    TextureBufferRange = Field()
    TextureBuffer = Field()
    CreateTextures = Field()
    GetNamedRenderbufferParameteriv = Field()
    NamedRenderbufferStorageMultisample = Field()
    NamedRenderbufferStorage = Field()
    CreateRenderbuffers = Field()
    GetNamedFramebufferAttachmentParameteriv = Field()
    GetNamedFramebufferParameteriv = Field()
    CheckNamedFramebufferStatus = Field()
    BlitNamedFramebuffer = Field()
    ClearNamedFramebufferfi = Field()
    ClearNamedFramebufferfv = Field()
    ClearNamedFramebufferuiv = Field()
    ClearNamedFramebufferiv = Field()
    InvalidateNamedFramebufferSubData = Field()
    InvalidateNamedFramebufferData = Field()
    NamedFramebufferReadBuffer = Field()
    NamedFramebufferDrawBuffers = Field()
    NamedFramebufferDrawBuffer = Field()
    NamedFramebufferTextureLayer = Field()
    NamedFramebufferTexture = Field()
    NamedFramebufferParameteri = Field()
    NamedFramebufferRenderbuffer = Field()
    CreateFramebuffers = Field()
    GetNamedBufferSubData = Field()
    GetNamedBufferPointerv = Field()
    GetNamedBufferParameteri64v = Field()
    GetNamedBufferParameteriv = Field()
    FlushMappedNamedBufferRange = Field()
    UnmapNamedBuffer = Field()
    MapNamedBufferRange = Field()
    MapNamedBuffer = Field()
    ClearNamedBufferSubData = Field()
    ClearNamedBufferData = Field()
    CopyNamedBufferSubData = Field()
    NamedBufferSubData = Field()
    NamedBufferData = Field()
    NamedBufferStorage = Field()
    CreateBuffers = Field()
    GetTransformFeedbacki64_v = Field()
    GetTransformFeedbacki_v = Field()
    GetTransformFeedbackiv = Field()
    TransformFeedbackBufferRange = Field()
    TransformFeedbackBufferBase = Field()
    CreateTransformFeedbacks = Field()
    ClipControl = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @TextureBarrier.GET
    def _getTextureBarrier(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)()
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureBarrier'.
      """
      #  reads the data member void (*)()
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureBarrier
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions14Texture'
          'Barrier',
      )

    @ReadnPixels.GET
    def _getReadnPixels(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLsizei, GLsizei,
      GLenum, GLenum, GLsizei, void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::ReadnPixels'.
      """
      #  reads the data member void (*)(GLint, GLint, GLsizei, GLsizei,
      #      GLenum, GLenum, GLsizei, void *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::ReadnPixels
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions11ReadnPi'
          'xels',
      )

    @GetnUniformuiv.GET
    def _getGetnUniformuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnUniformuiv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLuint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnUniformuiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions14GetnUni'
          'formuiv',
      )

    @GetnUniformiv.GET
    def _getGetnUniformiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnUniformiv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnUniformiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions13GetnUni'
          'formiv',
      )

    @GetnUniformfv.GET
    def _getGetnUniformfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLfloat *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnUniformfv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLfloat *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnUniformfv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions13GetnUni'
          'formfv',
      )

    @GetnUniformdv.GET
    def _getGetnUniformdv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, GLdouble *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnUniformdv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, GLdouble *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnUniformdv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions13GetnUni'
          'formdv',
      )

    @GetnTexImage.GET
    def _getGetnTexImage(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLenum, GLenum,
      GLsizei, void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnTexImage'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLenum, GLenum,
      #      GLsizei, void *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnTexImage
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions12GetnTex'
          'Image',
      )

    @GetnCompressedTexImage.GET
    def _getGetnCompressedTexImage(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLsizei, void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnCompressedTexImage'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLsizei, void *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      GetnCompressedTexImage
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions22GetnCom'
          'pressedTexImage',
      )

    @GetGraphicsResetStatus.GET
    def _getGetGraphicsResetStatus(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLenum (*)()
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetGraphicsResetStatus'.
      """
      #  reads the data member GLenum (*)()
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      GetGraphicsResetStatus
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions22GetGrap'
          'hicsResetStatus',
      )

    @GetCompressedTextureSubImage.GET
    def _getGetCompressedTextureSubImage(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint, GLint, GLint,
      GLsizei, GLsizei, GLsizei, GLsizei, void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetCompressedTextureSubImage'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
      #      GLsizei, GLsizei, GLsizei, GLsizei, void *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      GetCompressedTextureSubImage
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions28GetComp'
          'ressedTextureSubImage',
      )

    @GetTextureSubImage.GET
    def _getGetTextureSubImage(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint, GLint, GLint,
      GLsizei, GLsizei, GLsizei, GLenum, GLenum, GLsizei, void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureSubImage'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
      #      GLsizei, GLsizei, GLsizei, GLenum, GLenum, GLsizei, void *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureSubImage
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions18GetText'
          'ureSubImage',
      )

    @MemoryBarrierByRegion.GET
    def _getMemoryBarrierByRegion(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLbitfield)
      QOpenGLFunctions_4_5_CoreBackend::Functions::MemoryBarrierByRegion'.
      """
      #  reads the data member void (*)(GLbitfield)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      MemoryBarrierByRegion
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions21MemoryB'
          'arrierByRegion',
      )

    @CreateQueries.GET
    def _getCreateQueries(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateQueries'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLuint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateQueries
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions13CreateQ'
          'ueries',
      )

    @CreateProgramPipelines.GET
    def _getCreateProgramPipelines(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateProgramPipelines'.
      """
      #  reads the data member void (*)(GLsizei, GLuint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      CreateProgramPipelines
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions22CreateP'
          'rogramPipelines',
      )

    @CreateSamplers.GET
    def _getCreateSamplers(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateSamplers'.
      """
      #  reads the data member void (*)(GLsizei, GLuint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateSamplers
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions14CreateS'
          'amplers',
      )

    @GetVertexArrayIndexed64iv.GET
    def _getGetVertexArrayIndexed64iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLenum, GLint64 *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetVertexArrayIndexed64iv'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLenum, GLint64 *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      GetVertexArrayIndexed64iv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions25GetVert'
          'exArrayIndexed64iv',
      )

    @GetVertexArrayIndexediv.GET
    def _getGetVertexArrayIndexediv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetVertexArrayIndexediv'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLenum, GLint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      GetVertexArrayIndexediv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions23GetVert'
          'exArrayIndexediv',
      )

    @GetVertexArrayiv.GET
    def _getGetVertexArrayiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetVertexArrayiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::GetVertexArrayiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions16GetVert'
          'exArrayiv',
      )

    @VertexArrayBindingDivisor.GET
    def _getVertexArrayBindingDivisor(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayBindingDivisor'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLuint)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      VertexArrayBindingDivisor
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions25VertexA'
          'rrayBindingDivisor',
      )

    @VertexArrayAttribLFormat.GET
    def _getVertexArrayAttribLFormat(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLint, GLenum, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayAttribLFormat'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLint, GLenum,
      #      GLuint) QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      VertexArrayAttribLFormat
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions24VertexA'
          'rrayAttribLFormat',
      )

    @VertexArrayAttribIFormat.GET
    def _getVertexArrayAttribIFormat(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLint, GLenum, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayAttribIFormat'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLint, GLenum,
      #      GLuint) QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      VertexArrayAttribIFormat
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions24VertexA'
          'rrayAttribIFormat',
      )

    @VertexArrayAttribFormat.GET
    def _getVertexArrayAttribFormat(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLint, GLenum,
      GLboolean, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayAttribFormat'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLint, GLenum,
      #      GLboolean, GLuint) QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      VertexArrayAttribFormat
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions23VertexA'
          'rrayAttribFormat',
      )

    @VertexArrayAttribBinding.GET
    def _getVertexArrayAttribBinding(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayAttribBinding'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLuint)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      VertexArrayAttribBinding
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions24VertexA'
          'rrayAttribBinding',
      )

    @VertexArrayVertexBuffers.GET
    def _getVertexArrayVertexBuffers(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLsizei, const GLuint
      *, const GLintptr *, const GLsizei *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayVertexBuffers'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLsizei, const GLuint
      #      *, const GLintptr *, const GLsizei *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      VertexArrayVertexBuffers
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions24VertexA'
          'rrayVertexBuffers',
      )

    @VertexArrayVertexBuffer.GET
    def _getVertexArrayVertexBuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLuint, GLintptr,
      GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayVertexBuffer'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLuint, GLintptr,
      #      GLsizei) QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      VertexArrayVertexBuffer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions23VertexA'
          'rrayVertexBuffer',
      )

    @VertexArrayElementBuffer.GET
    def _getVertexArrayElementBuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayElementBuffer'.
      """
      #  reads the data member void (*)(GLuint, GLuint)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      VertexArrayElementBuffer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions24VertexA'
          'rrayElementBuffer',
      )

    @EnableVertexArrayAttrib.GET
    def _getEnableVertexArrayAttrib(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::EnableVertexArrayAttrib'.
      """
      #  reads the data member void (*)(GLuint, GLuint)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      EnableVertexArrayAttrib
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions23EnableV'
          'ertexArrayAttrib',
      )

    @DisableVertexArrayAttrib.GET
    def _getDisableVertexArrayAttrib(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::DisableVertexArrayAttrib'.
      """
      #  reads the data member void (*)(GLuint, GLuint)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      DisableVertexArrayAttrib
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions24Disable'
          'VertexArrayAttrib',
      )

    @CreateVertexArrays.GET
    def _getCreateVertexArrays(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateVertexArrays'.
      """
      #  reads the data member void (*)(GLsizei, GLuint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateVertexArrays
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions18CreateV'
          'ertexArrays',
      )

    @GetTextureParameteriv.GET
    def _getGetTextureParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureParameteriv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      GetTextureParameteriv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions21GetText'
          'ureParameteriv',
      )

    @GetTextureParameterIuiv.GET
    def _getGetTextureParameterIuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureParameterIuiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLuint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      GetTextureParameterIuiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions23GetText'
          'ureParameterIuiv',
      )

    @GetTextureParameterIiv.GET
    def _getGetTextureParameterIiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureParameterIiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      GetTextureParameterIiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions22GetText'
          'ureParameterIiv',
      )

    @GetTextureParameterfv.GET
    def _getGetTextureParameterfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLfloat *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureParameterfv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLfloat *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      GetTextureParameterfv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions21GetText'
          'ureParameterfv',
      )

    @GetTextureLevelParameteriv.GET
    def _getGetTextureLevelParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureLevelParameteriv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLenum, GLint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      GetTextureLevelParameteriv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions26GetText'
          'ureLevelParameteriv',
      )

    @GetTextureLevelParameterfv.GET
    def _getGetTextureLevelParameterfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLenum, GLfloat *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureLevelParameterfv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLenum, GLfloat *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      GetTextureLevelParameterfv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions26GetText'
          'ureLevelParameterfv',
      )

    @GetCompressedTextureImage.GET
    def _getGetCompressedTextureImage(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLsizei, void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetCompressedTextureImage'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLsizei, void *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      GetCompressedTextureImage
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions25GetComp'
          'ressedTextureImage',
      )

    @GetTextureImage.GET
    def _getGetTextureImage(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLenum, GLenum,
      GLsizei, void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureImage'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLenum, GLenum,
      #      GLsizei, void *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureImage
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions15GetText'
          'ureImage',
      )

    @BindTextureUnit.GET
    def _getBindTextureUnit(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::BindTextureUnit'.
      """
      #  reads the data member void (*)(GLuint, GLuint)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::BindTextureUnit
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions15BindTex'
          'tureUnit',
      )

    @GenerateTextureMipmap.GET
    def _getGenerateTextureMipmap(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GenerateTextureMipmap'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      GenerateTextureMipmap
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions21Generat'
          'eTextureMipmap',
      )

    @TextureParameteriv.GET
    def _getTextureParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, const GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameteriv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, const GLint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameteriv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions18Texture'
          'Parameteriv',
      )

    @TextureParameterIuiv.GET
    def _getTextureParameterIuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, const GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameterIuiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, const GLuint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      TextureParameterIuiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions20Texture'
          'ParameterIuiv',
      )

    @TextureParameterIiv.GET
    def _getTextureParameterIiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, const GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameterIiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, const GLint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameterIiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions19Texture'
          'ParameterIiv',
      )

    @TextureParameteri.GET
    def _getTextureParameteri(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameteri'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameteri
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions17Texture'
          'Parameteri',
      )

    @TextureParameterfv.GET
    def _getTextureParameterfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, const GLfloat *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameterfv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, const GLfloat *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameterfv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions18Texture'
          'Parameterfv',
      )

    @TextureParameterf.GET
    def _getTextureParameterf(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLfloat)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameterf'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLfloat)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameterf
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions17Texture'
          'Parameterf',
      )

    @CopyTextureSubImage3D.GET
    def _getCopyTextureSubImage3D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint, GLint, GLint,
      GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CopyTextureSubImage3D'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
      #      GLint, GLint, GLsizei, GLsizei)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      CopyTextureSubImage3D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions21CopyTex'
          'tureSubImage3D',
      )

    @CopyTextureSubImage2D.GET
    def _getCopyTextureSubImage2D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint, GLint, GLint,
      GLint, GLsizei, GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CopyTextureSubImage2D'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
      #      GLint, GLsizei, GLsizei)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      CopyTextureSubImage2D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions21CopyTex'
          'tureSubImage2D',
      )

    @CopyTextureSubImage1D.GET
    def _getCopyTextureSubImage1D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint, GLint, GLint,
      GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CopyTextureSubImage1D'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
      #      GLsizei) QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      CopyTextureSubImage1D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions21CopyTex'
          'tureSubImage1D',
      )

    @CompressedTextureSubImage3D.GET
    def _getCompressedTextureSubImage3D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint, GLint, GLint,
      GLsizei, GLsizei, GLsizei, GLenum, GLsizei, const void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CompressedTextureSubImage3D'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
      #      GLsizei, GLsizei, GLsizei, GLenum, GLsizei, const void *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      CompressedTextureSubImage3D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions27Compres'
          'sedTextureSubImage3D',
      )

    @CompressedTextureSubImage2D.GET
    def _getCompressedTextureSubImage2D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint, GLint, GLsizei,
      GLsizei, GLenum, GLsizei, const void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CompressedTextureSubImage2D'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLsizei,
      #      GLsizei, GLenum, GLsizei, const void *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      CompressedTextureSubImage2D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions27Compres'
          'sedTextureSubImage2D',
      )

    @CompressedTextureSubImage1D.GET
    def _getCompressedTextureSubImage1D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint, GLsizei, GLenum,
      GLsizei, const void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CompressedTextureSubImage1D'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint, GLsizei,
      #      GLenum, GLsizei, const void *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      CompressedTextureSubImage1D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions27Compres'
          'sedTextureSubImage1D',
      )

    @TextureSubImage3D.GET
    def _getTextureSubImage3D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint, GLint, GLint,
      GLsizei, GLsizei, GLsizei, GLenum, GLenum, const void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureSubImage3D'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
      #      GLsizei, GLsizei, GLsizei, GLenum, GLenum, const void *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureSubImage3D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions17Texture'
          'SubImage3D',
      )

    @TextureSubImage2D.GET
    def _getTextureSubImage2D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint, GLint, GLsizei,
      GLsizei, GLenum, GLenum, const void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureSubImage2D'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLsizei,
      #      GLsizei, GLenum, GLenum, const void *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureSubImage2D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions17Texture'
          'SubImage2D',
      )

    @TextureSubImage1D.GET
    def _getTextureSubImage1D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint, GLsizei, GLenum,
      GLenum, const void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureSubImage1D'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint, GLsizei,
      #      GLenum, GLenum, const void *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureSubImage1D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions17Texture'
          'SubImage1D',
      )

    @TextureStorage3DMultisample.GET
    def _getTextureStorage3DMultisample(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, GLenum, GLsizei,
      GLsizei, GLsizei, GLboolean)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureStorage3DMultisample'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, GLenum, GLsizei,
      #      GLsizei, GLsizei, GLboolean)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      TextureStorage3DMultisample
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions27Texture'
          'Storage3DMultisample',
      )

    @TextureStorage2DMultisample.GET
    def _getTextureStorage2DMultisample(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, GLenum, GLsizei,
      GLsizei, GLboolean)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureStorage2DMultisample'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, GLenum, GLsizei,
      #      GLsizei, GLboolean)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      TextureStorage2DMultisample
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions27Texture'
          'Storage2DMultisample',
      )

    @TextureStorage3D.GET
    def _getTextureStorage3D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, GLenum, GLsizei,
      GLsizei, GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureStorage3D'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, GLenum, GLsizei,
      #      GLsizei, GLsizei)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureStorage3D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions16Texture'
          'Storage3D',
      )

    @TextureStorage2D.GET
    def _getTextureStorage2D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, GLenum, GLsizei,
      GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureStorage2D'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, GLenum, GLsizei,
      #      GLsizei)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureStorage2D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions16Texture'
          'Storage2D',
      )

    @TextureStorage1D.GET
    def _getTextureStorage1D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, GLenum, GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureStorage1D'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, GLenum, GLsizei)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureStorage1D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions16Texture'
          'Storage1D',
      )

    @TextureBufferRange.GET
    def _getTextureBufferRange(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLuint, GLintptr,
      GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureBufferRange'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLuint, GLintptr,
      #      GLsizei)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureBufferRange
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions18Texture'
          'BufferRange',
      )

    @TextureBuffer.GET
    def _getTextureBuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureBuffer'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLuint)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureBuffer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions13Texture'
          'Buffer',
      )

    @CreateTextures.GET
    def _getCreateTextures(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateTextures'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLuint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateTextures
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions14CreateT'
          'extures',
      )

    @GetNamedRenderbufferParameteriv.GET
    def _getGetNamedRenderbufferParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetNamedRenderbufferParameteriv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      GetNamedRenderbufferParameteriv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions31GetName'
          'dRenderbufferParameteriv',
      )

    @NamedRenderbufferStorageMultisample.GET
    def _getNamedRenderbufferStorageMultisample(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, GLenum, GLsizei,
      GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedRenderbufferStorageMultisample'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, GLenum, GLsizei,
      #      GLsizei) QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      NamedRenderbufferStorageMultisample
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions35NamedRe'
          'nderbufferStorageMultisample',
      )

    @NamedRenderbufferStorage.GET
    def _getNamedRenderbufferStorage(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLsizei, GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedRenderbufferStorage'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLsizei, GLsizei)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      NamedRenderbufferStorage
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions24NamedRe'
          'nderbufferStorage',
      )

    @CreateRenderbuffers.GET
    def _getCreateRenderbuffers(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateRenderbuffers'.
      """
      #  reads the data member void (*)(GLsizei, GLuint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateRenderbuffers
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions19CreateR'
          'enderbuffers',
      )

    @GetNamedFramebufferAttachmentParameteriv.GET
    def _getGetNamedFramebufferAttachmentParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetNamedFramebufferAttachmentParameteriv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLenum, GLint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      GetNamedFramebufferAttachmentParameteriv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions40GetName'
          'dFramebufferAttachmentParameteriv',
      )

    @GetNamedFramebufferParameteriv.GET
    def _getGetNamedFramebufferParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetNamedFramebufferParameteriv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      GetNamedFramebufferParameteriv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions30GetName'
          'dFramebufferParameteriv',
      )

    @CheckNamedFramebufferStatus.GET
    def _getCheckNamedFramebufferStatus(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLenum (*)(GLuint, GLenum)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CheckNamedFramebufferStatus'.
      """
      #  reads the data member GLenum (*)(GLuint, GLenum)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      CheckNamedFramebufferStatus
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions27CheckNa'
          'medFramebufferStatus',
      )

    @BlitNamedFramebuffer.GET
    def _getBlitNamedFramebuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLint, GLint, GLint,
      GLint, GLint, GLint, GLint, GLint, GLbitfield, GLenum)
      QOpenGLFunctions_4_5_CoreBackend::Functions::BlitNamedFramebuffer'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLint, GLint, GLint,
      #      GLint, GLint, GLint, GLint, GLint, GLbitfield, GLenum)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      BlitNamedFramebuffer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions20BlitNam'
          'edFramebuffer',
      )

    @ClearNamedFramebufferfi.GET
    def _getClearNamedFramebufferfi(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLfloat, GLint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedFramebufferfi'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLfloat, GLint)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      ClearNamedFramebufferfi
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions23ClearNa'
          'medFramebufferfi',
      )

    @ClearNamedFramebufferfv.GET
    def _getClearNamedFramebufferfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint, const GLfloat
      *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedFramebufferfv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint, const GLfloat
      #      *) QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      ClearNamedFramebufferfv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions23ClearNa'
          'medFramebufferfv',
      )

    @ClearNamedFramebufferuiv.GET
    def _getClearNamedFramebufferuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint, const GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedFramebufferuiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint, const GLuint
      #      *) QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      ClearNamedFramebufferuiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions24ClearNa'
          'medFramebufferuiv',
      )

    @ClearNamedFramebufferiv.GET
    def _getClearNamedFramebufferiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint, const GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedFramebufferiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint, const GLint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      ClearNamedFramebufferiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions23ClearNa'
          'medFramebufferiv',
      )

    @InvalidateNamedFramebufferSubData.GET
    def _getInvalidateNamedFramebufferSubData(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, const GLenum *,
      GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::InvalidateNamedFramebufferSubData'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, const GLenum *,
      #      GLint, GLint, GLsizei, GLsizei)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      InvalidateNamedFramebufferSubData
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions33Invalid'
          'ateNamedFramebufferSubData',
      )

    @InvalidateNamedFramebufferData.GET
    def _getInvalidateNamedFramebufferData(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, const GLenum *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::InvalidateNamedFramebufferData'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, const GLenum *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      InvalidateNamedFramebufferData
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions30Invalid'
          'ateNamedFramebufferData',
      )

    @NamedFramebufferReadBuffer.GET
    def _getNamedFramebufferReadBuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum)
      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedFramebufferReadBuffer'.
      """
      #  reads the data member void (*)(GLuint, GLenum)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      NamedFramebufferReadBuffer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions26NamedFr'
          'amebufferReadBuffer',
      )

    @NamedFramebufferDrawBuffers.GET
    def _getNamedFramebufferDrawBuffers(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, const GLenum *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedFramebufferDrawBuffers'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, const GLenum *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      NamedFramebufferDrawBuffers
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions27NamedFr'
          'amebufferDrawBuffers',
      )

    @NamedFramebufferDrawBuffer.GET
    def _getNamedFramebufferDrawBuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum)
      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedFramebufferDrawBuffer'.
      """
      #  reads the data member void (*)(GLuint, GLenum)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      NamedFramebufferDrawBuffer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions26NamedFr'
          'amebufferDrawBuffer',
      )

    @NamedFramebufferTextureLayer.GET
    def _getNamedFramebufferTextureLayer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLuint, GLint, GLint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedFramebufferTextureLayer'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLuint, GLint, GLint)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      NamedFramebufferTextureLayer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions28NamedFr'
          'amebufferTextureLayer',
      )

    @NamedFramebufferTexture.GET
    def _getNamedFramebufferTexture(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLuint, GLint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedFramebufferTexture'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLuint, GLint)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      NamedFramebufferTexture
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions23NamedFr'
          'amebufferTexture',
      )

    @NamedFramebufferParameteri.GET
    def _getNamedFramebufferParameteri(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedFramebufferParameteri'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      NamedFramebufferParameteri
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions26NamedFr'
          'amebufferParameteri',
      )

    @NamedFramebufferRenderbuffer.GET
    def _getNamedFramebufferRenderbuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLenum, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedFramebufferRenderbuffer'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLenum, GLuint)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      NamedFramebufferRenderbuffer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions28NamedFr'
          'amebufferRenderbuffer',
      )

    @CreateFramebuffers.GET
    def _getCreateFramebuffers(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateFramebuffers'.
      """
      #  reads the data member void (*)(GLsizei, GLuint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateFramebuffers
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions18CreateF'
          'ramebuffers',
      )

    @GetNamedBufferSubData.GET
    def _getGetNamedBufferSubData(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLintptr, GLsizeiptr, void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetNamedBufferSubData'.
      """
      #  reads the data member void (*)(GLuint, GLintptr, GLsizeiptr, void *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      GetNamedBufferSubData
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions21GetName'
          'dBufferSubData',
      )

    @GetNamedBufferPointerv.GET
    def _getGetNamedBufferPointerv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLvoid **)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetNamedBufferPointerv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLvoid **)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      GetNamedBufferPointerv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions22GetName'
          'dBufferPointerv',
      )

    @GetNamedBufferParameteri64v.GET
    def _getGetNamedBufferParameteri64v(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint64 *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetNamedBufferParameteri64v'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint64 *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      GetNamedBufferParameteri64v
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions27GetName'
          'dBufferParameteri64v',
      )

    @GetNamedBufferParameteriv.GET
    def _getGetNamedBufferParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetNamedBufferParameteriv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      GetNamedBufferParameteriv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions25GetName'
          'dBufferParameteriv',
      )

    @FlushMappedNamedBufferRange.GET
    def _getFlushMappedNamedBufferRange(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLintptr, GLsizeiptr)
      QOpenGLFunctions_4_5_CoreBackend::Functions::FlushMappedNamedBufferRange'.
      """
      #  reads the data member void (*)(GLuint, GLintptr, GLsizeiptr)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      FlushMappedNamedBufferRange
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions27FlushMa'
          'ppedNamedBufferRange',
      )

    @UnmapNamedBuffer.GET
    def _getUnmapNamedBuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::UnmapNamedBuffer'.
      """
      #  reads the data member GLboolean (*)(GLuint)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::UnmapNamedBuffer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions16UnmapNa'
          'medBuffer',
      )

    @MapNamedBufferRange.GET
    def _getMapNamedBufferRange(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLvoid *(*)(GLuint, GLintptr, GLsizeiptr,
      GLbitfield)
      QOpenGLFunctions_4_5_CoreBackend::Functions::MapNamedBufferRange'.
      """
      #  reads the data member GLvoid *(*)(GLuint, GLintptr, GLsizeiptr,
      #      GLbitfield)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::MapNamedBufferRange
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions19MapName'
          'dBufferRange',
      )

    @MapNamedBuffer.GET
    def _getMapNamedBuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLvoid *(*)(GLuint, GLenum)
      QOpenGLFunctions_4_5_CoreBackend::Functions::MapNamedBuffer'.
      """
      #  reads the data member GLvoid *(*)(GLuint, GLenum)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::MapNamedBuffer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions14MapName'
          'dBuffer',
      )

    @ClearNamedBufferSubData.GET
    def _getClearNamedBufferSubData(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLintptr, GLsizeiptr,
      GLenum, GLenum, const void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedBufferSubData'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLintptr, GLsizeiptr,
      #      GLenum, GLenum, const void *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      ClearNamedBufferSubData
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions23ClearNa'
          'medBufferSubData',
      )

    @ClearNamedBufferData.GET
    def _getClearNamedBufferData(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLenum, GLenum, const
      void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedBufferData'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLenum, GLenum, const
      #      void *) QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      ClearNamedBufferData
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions20ClearNa'
          'medBufferData',
      )

    @CopyNamedBufferSubData.GET
    def _getCopyNamedBufferSubData(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLintptr, GLintptr,
      GLsizeiptr)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CopyNamedBufferSubData'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLintptr, GLintptr,
      #      GLsizeiptr) QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      CopyNamedBufferSubData
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions22CopyNam'
          'edBufferSubData',
      )

    @NamedBufferSubData.GET
    def _getNamedBufferSubData(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLintptr, GLsizeiptr, const
      void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedBufferSubData'.
      """
      #  reads the data member void (*)(GLuint, GLintptr, GLsizeiptr, const
      #      void *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedBufferSubData
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions18NamedBu'
          'fferSubData',
      )

    @NamedBufferData.GET
    def _getNamedBufferData(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizeiptr, const void *,
      GLenum) QOpenGLFunctions_4_5_CoreBackend::Functions::NamedBufferData'.
      """
      #  reads the data member void (*)(GLuint, GLsizeiptr, const void *,
      #      GLenum)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedBufferData
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions15NamedBu'
          'fferData',
      )

    @NamedBufferStorage.GET
    def _getNamedBufferStorage(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizeiptr, const void *,
      GLbitfield)
      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedBufferStorage'.
      """
      #  reads the data member void (*)(GLuint, GLsizeiptr, const void *,
      #      GLbitfield)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedBufferStorage
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions18NamedBu'
          'fferStorage',
      )

    @CreateBuffers.GET
    def _getCreateBuffers(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateBuffers'.
      """
      #  reads the data member void (*)(GLsizei, GLuint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateBuffers
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions13CreateB'
          'uffers',
      )

    @GetTransformFeedbacki64_v.GET
    def _getGetTransformFeedbacki64_v(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLuint, GLint64 *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTransformFeedbacki64_v'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLuint, GLint64 *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      GetTransformFeedbacki64_v
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions25GetTran'
          'sformFeedbacki64_v',
      )

    @GetTransformFeedbacki_v.GET
    def _getGetTransformFeedbacki_v(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLuint, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTransformFeedbacki_v'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLuint, GLint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      GetTransformFeedbacki_v
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions23GetTran'
          'sformFeedbacki_v',
      )

    @GetTransformFeedbackiv.GET
    def _getGetTransformFeedbackiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTransformFeedbackiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      GetTransformFeedbackiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions22GetTran'
          'sformFeedbackiv',
      )

    @TransformFeedbackBufferRange.GET
    def _getTransformFeedbackBufferRange(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLuint, GLintptr,
      GLsizeiptr)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TransformFeedbackBufferRange'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLuint, GLintptr,
      #      GLsizeiptr) QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      TransformFeedbackBufferRange
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions28Transfo'
          'rmFeedbackBufferRange',
      )

    @TransformFeedbackBufferBase.GET
    def _getTransformFeedbackBufferBase(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TransformFeedbackBufferBase'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLuint)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      TransformFeedbackBufferBase
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions27Transfo'
          'rmFeedbackBufferBase',
      )

    @CreateTransformFeedbacks.GET
    def _getCreateTransformFeedbacks(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateTransformFeedbacks'.
      """
      #  reads the data member void (*)(GLsizei, GLuint *)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::
      #      CreateTransformFeedbacks
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions24CreateT'
          'ransformFeedbacks',
      )

    @ClipControl.GET
    def _getClipControl(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum)
      QOpenGLFunctions_4_5_CoreBackend::Functions::ClipControl'.
      """
      #  reads the data member void (*)(GLenum, GLenum)
      #      QOpenGLFunctions_4_5_CoreBackend::Functions::ClipControl
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions11ClipCon'
          'trol',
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
      Gives a new QOpenGLFunctions_4_5_CoreBackend::Functions made by Qt's
      copy constructor: a C++ QOpenGLFunctions_4_5_CoreBackend::Functions of
      its own, which Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_4_5_CoreBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_4_5_CoreBackend::Functions whole."""
      return QOpenGLFunctions_4_5_CoreBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_4_5_CoreBackend::Functions::Functions()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_4_5_corebackend-functions.html
      """
      #  QOpenGLFunctions_4_5_CoreBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_4_5_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN32QOpenGLFunctions_4_5_CoreBackend9FunctionsC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_4_5_CoreBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_4_5_CoreBackend::Functions::Functions(const
      QOpenGLFunctions_4_5_CoreBackend::Functions &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_4_5_corebackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_4_5_CoreBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_4_5_CoreBackend::Functions, which stays Python's
        own.
      """
      #  QOpenGLFunctions_4_5_CoreBackend::Functions::Functions(const
      #      QOpenGLFunctions_4_5_CoreBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_4_5_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN32QOpenGLFunctions_4_5_CoreBackend9FunctionsC1ERKS0'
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
    Calls Qt's 'Version QOpenGLFunctions_4_5_CoreBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_corebackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_4_5_CoreBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN32QOpenGLFunctions_4_5_CoreBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_4_5_CoreBackend'

  #  Qt's '~QOpenGLFunctions_4_5_CoreBackend()'. Naming it makes this a value
  #  class: Python owns every C++ QOpenGLFunctions_4_5_CoreBackend behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QOpenGLFunctions_4_5_CoreBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_4_5_CoreBackend:
    """
    Gives a new QOpenGLFunctions_4_5_CoreBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_4_5_CoreBackend of its own, which
    Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_4_5_CoreBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_4_5_CoreBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_4_5_CoreBackend whole."""
    return QOpenGLFunctions_4_5_CoreBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_4_5_CoreBackend) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLFunctions_4_5_CoreBackend::QOpenGLFunctions_4_5_CoreBackend(const
    QOpenGLFunctions_4_5_CoreBackend &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_corebackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_4_5_CoreBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_4_5_CoreBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_4_5_CoreBackend::
    #      QOpenGLFunctions_4_5_CoreBackend(const
    #      QOpenGLFunctions_4_5_CoreBackend &other)
    self._noteCreation(
        QOpenGLFunctions_4_5_CoreBackend, lambda: Rituals.callFrom(
            'QtOpenGL', 'ritual_ZN32QOpenGLFunctions_4_5_CoreBackendC1ERKS_',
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
    of OpenGL 4.5 the class declares, and keeps them in the backend, as Qt's
    private 'void QOpenGLFunctions_4_5_CoreBackend::init()' does, which Qt's
    constructor calls. Written by hand on Qt's code, by the ritual
    'ritual_cute_functions_4_5_core_backend_init': Qt's library has no name
    for it. A function the context has no address for (one the driver
    lacks, or any, where the context is not created) is kept as null, as in
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_corebackend.html

    Raises
    ------

    RuntimeError
      The backend has no context ('context' is None): Qt would read
      through a null address. Nothing reaches the context.
    """
    #  void QOpenGLFunctions_4_5_CoreBackend::init()
    asked = self.uglySide.call(
        'ritual_cute_functions_4_5_core_backend_init')
    if not asked:
      infoSpec = """The QOpenGLFunctions_4_5_CoreBackend has no context to
      ask for the addresses of its functions: 'context' is None."""
      raise RuntimeError(' '.join(infoSpec.split()))
