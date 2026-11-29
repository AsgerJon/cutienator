"""
QOpenGLFunctions_4_5_CoreBackend binding of the Qt C++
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
  and that Python can call so far, 1 name in all: 'versionStatus'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QOpenGLFunctions_4_5_CoreBackend::~QOpenGLFunctions_4_5_CoreBackend()':
    the destructor: Python removes its C++ QOpenGLFunctions_4_5_CoreBackend
    by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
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
  - Each name of Qt's QOpenGLFunctions_4_5_CoreBackend that has no cute
    function yet, 'init', holds a function that raises 'NotImplementedError',
    and its docstring says why.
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
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_4_5_CoreBackend::Functions::~Functions()': the
      destructor: Python removes its C++
      QOpenGLFunctions_4_5_CoreBackend::Functions by it, and has no other use
      for it.
    - Qt's 'reads the data member void (*)()
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureBarrier': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLsizei, GLsizei,
      GLenum, GLenum, GLsizei, void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::ReadnPixels': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnUniformuiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnUniformiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLfloat *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnUniformfv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, GLdouble
      *) QOpenGLFunctions_4_5_CoreBackend::Functions::GetnUniformdv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLenum, GLenum,
      GLsizei, void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnTexImage': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLsizei, void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnCompressedTexImage':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member GLenum (*)()
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetGraphicsResetStatus':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint, GLsizei, GLsizei, GLsizei, GLsizei, void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      GetCompressedTextureSubImage': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint, GLsizei, GLsizei, GLsizei, GLenum, GLenum, GLsizei, void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureSubImage': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLbitfield)
      QOpenGLFunctions_4_5_CoreBackend::Functions::MemoryBarrierByRegion':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateQueries': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateProgramPipelines':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateSamplers': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLenum, GLint64 *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      GetVertexArrayIndexed64iv': gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetVertexArrayIndexediv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetVertexArrayiv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      VertexArrayBindingDivisor': gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLint, GLenum,
      GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayAttribLFormat':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLint, GLenum,
      GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayAttribIFormat':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLint, GLenum,
      GLboolean, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayAttribFormat':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayAttribBinding':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLsizei, const
      GLuint *, const GLintptr *, const GLsizei *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayVertexBuffers':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLuint, GLintptr,
      GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayVertexBuffer':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayElementBuffer':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::EnableVertexArrayAttrib':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::DisableVertexArrayAttrib':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateVertexArrays': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureParameteriv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureParameterIuiv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureParameterIiv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLfloat *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureParameterfv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      GetTextureLevelParameteriv': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLenum, GLfloat *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      GetTextureLevelParameterfv': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLsizei, void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      GetCompressedTextureImage': gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLenum, GLenum,
      GLsizei, void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureImage': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::BindTextureUnit': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GenerateTextureMipmap':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, const GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameteriv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, const GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameterIuiv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, const GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameterIiv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameteri': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, const GLfloat *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameterfv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLfloat)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameterf': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint, GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CopyTextureSubImage3D':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CopyTextureSubImage2D':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint, GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CopyTextureSubImage1D':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint, GLsizei, GLsizei, GLsizei, GLenum, GLsizei, const void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      CompressedTextureSubImage3D': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint, GLint,
      GLsizei, GLsizei, GLenum, GLsizei, const void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      CompressedTextureSubImage2D': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint, GLsizei,
      GLenum, GLsizei, const void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      CompressedTextureSubImage1D': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint, GLsizei, GLsizei, GLsizei, GLenum, GLenum, const void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureSubImage3D': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint, GLint,
      GLsizei, GLsizei, GLenum, GLenum, const void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureSubImage2D': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint, GLsizei,
      GLenum, GLenum, const void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureSubImage1D': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, GLenum, GLsizei,
      GLsizei, GLsizei, GLboolean)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      TextureStorage3DMultisample': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, GLenum, GLsizei,
      GLsizei, GLboolean) QOpenGLFunctions_4_5_CoreBackend::Functions::
      TextureStorage2DMultisample': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, GLenum, GLsizei,
      GLsizei, GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureStorage3D': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, GLenum, GLsizei,
      GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureStorage2D': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, GLenum, GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureStorage1D': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLuint, GLintptr,
      GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureBufferRange': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureBuffer': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateTextures': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      GetNamedRenderbufferParameteriv': gives a type Python has no way to
      take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, GLenum, GLsizei,
      GLsizei) QOpenGLFunctions_4_5_CoreBackend::Functions::
      NamedRenderbufferStorageMultisample': gives a type Python has no way to
      take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLsizei, GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedRenderbufferStorage':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateRenderbuffers':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      GetNamedFramebufferAttachmentParameteriv': gives a type Python has no
      way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      GetNamedFramebufferParameteriv': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member GLenum (*)(GLuint, GLenum)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      CheckNamedFramebufferStatus': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLint, GLint,
      GLint, GLint, GLint, GLint, GLint, GLint, GLbitfield, GLenum)
      QOpenGLFunctions_4_5_CoreBackend::Functions::BlitNamedFramebuffer':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLfloat, GLint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedFramebufferfi':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint, const
      GLfloat *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedFramebufferfv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint, const
      GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedFramebufferuiv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint, const GLint
      *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedFramebufferiv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, const GLenum *,
      GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      InvalidateNamedFramebufferSubData': gives a type Python has no way to
      take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, const GLenum *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      InvalidateNamedFramebufferData': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      NamedFramebufferReadBuffer': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizei, const GLenum *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      NamedFramebufferDrawBuffers': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      NamedFramebufferDrawBuffer': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLuint, GLint,
      GLint) QOpenGLFunctions_4_5_CoreBackend::Functions::
      NamedFramebufferTextureLayer': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLuint, GLint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedFramebufferTexture':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      NamedFramebufferParameteri': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLenum, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      NamedFramebufferRenderbuffer': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateFramebuffers': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLintptr, GLsizeiptr, void
      *) QOpenGLFunctions_4_5_CoreBackend::Functions::GetNamedBufferSubData':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLvoid **)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetNamedBufferPointerv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint64 *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      GetNamedBufferParameteri64v': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      GetNamedBufferParameteriv': gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLintptr, GLsizeiptr)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      FlushMappedNamedBufferRange': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member GLboolean (*)(GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::UnmapNamedBuffer': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member GLvoid *(*)(GLuint, GLintptr, GLsizeiptr,
      GLbitfield)
      QOpenGLFunctions_4_5_CoreBackend::Functions::MapNamedBufferRange':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member GLvoid *(*)(GLuint, GLenum)
      QOpenGLFunctions_4_5_CoreBackend::Functions::MapNamedBuffer': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLintptr,
      GLsizeiptr, GLenum, GLenum, const void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedBufferSubData':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLenum, GLenum,
      const void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedBufferData':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLintptr,
      GLintptr, GLsizeiptr)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CopyNamedBufferSubData':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLintptr, GLsizeiptr,
      const void *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedBufferSubData': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizeiptr, const void *,
      GLenum) QOpenGLFunctions_4_5_CoreBackend::Functions::NamedBufferData':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLsizeiptr, const void *,
      GLbitfield)
      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedBufferStorage': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateBuffers': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLuint, GLint64 *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      GetTransformFeedbacki64_v': gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLuint, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTransformFeedbacki_v':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTransformFeedbackiv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLuint, GLintptr,
      GLsizeiptr) QOpenGLFunctions_4_5_CoreBackend::Functions::
      TransformFeedbackBufferRange': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_4_5_CoreBackend::Functions::
      TransformFeedbackBufferBase': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateTransformFeedbacks':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum)
      QOpenGLFunctions_4_5_CoreBackend::Functions::ClipControl': gives a type
      Python has no way to take yet.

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
          QOpenGLFunctions_4_5_CoreBackend.Functions, lambda: Rituals.call(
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
          QOpenGLFunctions_4_5_CoreBackend.Functions, lambda: Rituals.call(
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
    return QOpenGLVersionFunctionsBackend.Version(Rituals.call(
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
        QOpenGLFunctions_4_5_CoreBackend, lambda: Rituals.call(
            'ritual_ZN32QOpenGLFunctions_4_5_CoreBackendC1ERKS_',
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
    Qt's 'void QOpenGLFunctions_4_5_CoreBackend::init()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: expected '(' for function-style cast or type construction.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_5_CoreBackend.init' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_4_5_CoreBackend::init()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: expected '(' for function-style cast or type "
        "construction.")
