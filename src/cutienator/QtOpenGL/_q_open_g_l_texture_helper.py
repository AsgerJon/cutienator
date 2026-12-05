"""
QOpenGLTextureHelper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/6.12.0/QtOpenGL/private/qopengltexturehelper_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QOpenGLTextureHelper to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QOpenGLContext
  from . import QOpenGLPixelTransferOptions
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpenGLContext = WAIT['QOpenGLContext']
  QOpenGLPixelTransferOptions = WAIT['QOpenGLPixelTransferOptions']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpenGLTextureHelper(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpenGLTextureHelper: a plain Python object standing
  in front of one C++ QOpenGLTextureHelper.

  C++ hands a QOpenGLTextureHelper around as a copy, so every C++
  QOpenGLTextureHelper behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpenGLTextureHelper that has a ritual and that
  Python can call so far, 72 names in all: 'glTextureParameteri',
  'glTextureParameteriv', 'glTextureParameterf', 'glTextureParameterfv',
  'glGenerateTextureMipmap', 'glTextureStorage3D', 'glTextureStorage2D',
  'glTextureStorage1D', 'glTextureStorage3DMultisample',
  'glTextureStorage2DMultisample', 'glTextureImage3D', 'glTextureImage2D',
  'glTextureImage1D', 'glTextureSubImage3D', 'glTextureSubImage2D',
  'glTextureSubImage1D', 'glTextureImage3DMultisample',
  'glTextureImage2DMultisample', 'glCompressedTextureSubImage1D',
  'glCompressedTextureSubImage2D', 'glCompressedTextureSubImage3D',
  'glCompressedTextureImage1D', 'glCompressedTextureImage2D',
  'glCompressedTextureImage3D', 'dsa_TextureParameteri',
  'dsa_TextureParameteriv', 'dsa_TextureParameterf',
  'dsa_TextureParameterfv', 'dsa_GenerateTextureMipmap',
  'dsa_TextureStorage3D', 'dsa_TextureStorage2D', 'dsa_TextureStorage1D',
  'dsa_TextureStorage3DMultisample', 'dsa_TextureStorage2DMultisample',
  'dsa_TextureImage3D', 'dsa_TextureImage2D', 'dsa_TextureImage1D',
  'dsa_TextureSubImage3D', 'dsa_TextureSubImage2D', 'dsa_TextureSubImage1D',
  'dsa_TextureImage3DMultisample', 'dsa_TextureImage2DMultisample',
  'dsa_CompressedTextureSubImage1D', 'dsa_CompressedTextureSubImage2D',
  'dsa_CompressedTextureSubImage3D', 'dsa_CompressedTextureImage1D',
  'dsa_CompressedTextureImage2D', 'dsa_CompressedTextureImage3D',
  'glTexImage1D', 'glTexSubImage1D', 'glTexImage3D', 'glTexSubImage3D',
  'glGetCompressedTexImage', 'glCompressedTexSubImage1D',
  'glCompressedTexSubImage2D', 'glCompressedTexSubImage3D',
  'glCompressedTexImage1D', 'glCompressedTexImage2D',
  'glCompressedTexImage3D', 'glActiveTexture', 'glGenerateMipmap',
  'glTexImage3DMultisample', 'glTexImage2DMultisample', 'glTexStorage3D',
  'glTexStorage2D', 'glTexStorage1D', 'glTexStorage3DMultisample',
  'glTexStorage2DMultisample', 'glTexBufferRange', 'glTextureView',
  'savePixelUploadOptions', 'setPixelUploadOptions'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QOpenGLTextureHelper that Python can read are attributes, 47 in all:
  'functions', 'TextureParameteriEXT', 'TextureParameterivEXT',
  'TextureParameterfEXT', 'TextureParameterfvEXT',
  'GenerateTextureMipmapEXT', 'TextureStorage3DEXT', 'TextureStorage2DEXT',
  'TextureStorage1DEXT', 'TextureStorage3DMultisampleEXT',
  'TextureStorage2DMultisampleEXT', 'TextureImage3DEXT', 'TextureImage2DEXT',
  'TextureImage1DEXT', 'TextureSubImage3DEXT', 'TextureSubImage2DEXT',
  'TextureSubImage1DEXT', 'CompressedTextureSubImage1DEXT',
  'CompressedTextureSubImage2DEXT', 'CompressedTextureSubImage3DEXT',
  'CompressedTextureImage1DEXT', 'CompressedTextureImage2DEXT',
  'CompressedTextureImage3DEXT', 'TextureImage3DMultisampleNV',
  'TextureImage2DMultisampleNV', 'TexImage1D', 'TexSubImage1D', 'TexImage3D',
  'TexSubImage3D', 'GetCompressedTexImage', 'CompressedTexSubImage1D',
  'CompressedTexSubImage2D', 'CompressedTexSubImage3D',
  'CompressedTexImage1D', 'CompressedTexImage2D', 'CompressedTexImage3D',
  'ActiveTexture', 'GenerateMipmap', 'TexImage3DMultisample',
  'TexImage2DMultisample', 'TexStorage3D', 'TexStorage2D', 'TexStorage1D',
  'TexStorage3DMultisample', 'TexStorage2DMultisample', 'TexBufferRange',
  'TextureView'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QOpenGLTextureHelper::qt_TextureParameteri(GLuint texture,
    GLenum target, GLenum bindingTarget, GLenum pname, GLint param)': one of
    Qt's own inner workings.
  - Qt's 'void QOpenGLTextureHelper::qt_TextureParameteriv(GLuint texture,
    GLenum target, GLenum bindingTarget, GLenum pname, const GLint *params)':
    one of Qt's own inner workings.
  - Qt's 'void QOpenGLTextureHelper::qt_TextureParameterf(GLuint texture,
    GLenum target, GLenum bindingTarget, GLenum pname, GLfloat param)': one
    of Qt's own inner workings.
  - Qt's 'void QOpenGLTextureHelper::qt_TextureParameterfv(GLuint texture,
    GLenum target, GLenum bindingTarget, GLenum pname, const GLfloat
    *params)': one of Qt's own inner workings.
  - Qt's 'void QOpenGLTextureHelper::qt_GenerateTextureMipmap(GLuint texture,
    GLenum target, GLenum bindingTarget)': one of Qt's own inner workings.
  - Qt's 'void QOpenGLTextureHelper::qt_TextureStorage3D(GLuint texture,
    GLenum target, GLenum bindingTarget, GLsizei levels, GLenum
    internalFormat, GLsizei width, GLsizei height, GLsizei depth)': one of
    Qt's own inner workings.
  - Qt's 'void QOpenGLTextureHelper::qt_TextureStorage2D(GLuint texture,
    GLenum target, GLenum bindingTarget, GLsizei levels, GLenum
    internalFormat, GLsizei width, GLsizei height)': one of Qt's own inner
    workings.
  - Qt's 'void QOpenGLTextureHelper::qt_TextureStorage1D(GLuint texture,
    GLenum target, GLenum bindingTarget, GLsizei levels, GLenum
    internalFormat, GLsizei width)': one of Qt's own inner workings.
  - Qt's 'void QOpenGLTextureHelper::qt_TextureStorage3DMultisample(GLuint
    texture, GLenum target, GLenum bindingTarget, GLsizei samples, GLenum
    internalFormat, GLsizei width, GLsizei height, GLsizei depth, GLboolean
    fixedSampleLocations)': one of Qt's own inner workings.
  - Qt's 'void QOpenGLTextureHelper::qt_TextureStorage2DMultisample(GLuint
    texture, GLenum target, GLenum bindingTarget, GLsizei samples, GLenum
    internalFormat, GLsizei width, GLsizei height, GLboolean
    fixedSampleLocations)': one of Qt's own inner workings.
  - Qt's 'void QOpenGLTextureHelper::qt_TextureImage3D(GLuint texture, GLenum
    target, GLenum bindingTarget, GLint level, GLenum internalFormat, GLsizei
    width, GLsizei height, GLsizei depth, GLint border, GLenum format, GLenum
    type, const GLvoid *pixels)': one of Qt's own inner workings.
  - Qt's 'void QOpenGLTextureHelper::qt_TextureImage2D(GLuint texture, GLenum
    target, GLenum bindingTarget, GLint level, GLenum internalFormat, GLsizei
    width, GLsizei height, GLint border, GLenum format, GLenum type, const
    GLvoid *pixels)': one of Qt's own inner workings.
  - Qt's 'void QOpenGLTextureHelper::qt_TextureImage1D(GLuint texture, GLenum
    target, GLenum bindingTarget, GLint level, GLenum internalFormat, GLsizei
    width, GLint border, GLenum format, GLenum type, const GLvoid *pixels)':
    one of Qt's own inner workings.
  - Qt's 'void QOpenGLTextureHelper::qt_TextureSubImage3D(GLuint texture,
    GLenum target, GLenum bindingTarget, GLint level, GLint xoffset, GLint
    yoffset, GLint zoffset, GLsizei width, GLsizei height, GLsizei depth,
    GLenum format, GLenum type, const GLvoid *pixels)': one of Qt's own inner
    workings.
  - Qt's 'void QOpenGLTextureHelper::qt_TextureSubImage2D(GLuint texture,
    GLenum target, GLenum bindingTarget, GLint level, GLint xoffset, GLint
    yoffset, GLsizei width, GLsizei height, GLenum format, GLenum type, const
    GLvoid *pixels)': one of Qt's own inner workings.
  - Qt's 'void QOpenGLTextureHelper::qt_TextureSubImage1D(GLuint texture,
    GLenum target, GLenum bindingTarget, GLint level, GLint xoffset, GLsizei
    width, GLenum format, GLenum type, const GLvoid *pixels)': one of Qt's
    own inner workings.
  - Qt's 'void QOpenGLTextureHelper::qt_TextureImage3DMultisample(GLuint
    texture, GLenum target, GLenum bindingTarget, GLsizei samples, GLint
    internalFormat, GLsizei width, GLsizei height, GLsizei depth, GLboolean
    fixedSampleLocations)': one of Qt's own inner workings.
  - Qt's 'void QOpenGLTextureHelper::qt_TextureImage2DMultisample(GLuint
    texture, GLenum target, GLenum bindingTarget, GLsizei samples, GLint
    internalFormat, GLsizei width, GLsizei height, GLboolean
    fixedSampleLocations)': one of Qt's own inner workings.
  - Qt's 'void QOpenGLTextureHelper::qt_CompressedTextureSubImage1D(GLuint
    texture, GLenum target, GLenum bindingTarget, GLint level, GLint xoffset,
    GLsizei width, GLenum format, GLsizei imageSize, const GLvoid *bits)':
    one of Qt's own inner workings.
  - Qt's 'void QOpenGLTextureHelper::qt_CompressedTextureSubImage2D(GLuint
    texture, GLenum target, GLenum bindingTarget, GLint level, GLint xoffset,
    GLint yoffset, GLsizei width, GLsizei height, GLenum format, GLsizei
    imageSize, const GLvoid *bits)': one of Qt's own inner workings.
  - Qt's 'void QOpenGLTextureHelper::qt_CompressedTextureSubImage3D(GLuint
    texture, GLenum target, GLenum bindingTarget, GLint level, GLint xoffset,
    GLint yoffset, GLint zoffset, GLsizei width, GLsizei height, GLsizei
    depth, GLenum format, GLsizei imageSize, const GLvoid *bits)': one of
    Qt's own inner workings.
  - Qt's 'void QOpenGLTextureHelper::qt_CompressedTextureImage1D(GLuint
    texture, GLenum target, GLenum bindingTarget, GLint level, GLenum
    internalFormat, GLsizei width, GLint border, GLsizei imageSize, const
    GLvoid *bits)': one of Qt's own inner workings.
  - Qt's 'void QOpenGLTextureHelper::qt_CompressedTextureImage2D(GLuint
    texture, GLenum target, GLenum bindingTarget, GLint level, GLenum
    internalFormat, GLsizei width, GLsizei height, GLint border, GLsizei
    imageSize, const GLvoid *bits)': one of Qt's own inner workings.
  - Qt's 'void QOpenGLTextureHelper::qt_CompressedTextureImage3D(GLuint
    texture, GLenum target, GLenum bindingTarget, GLint level, GLenum
    internalFormat, GLsizei width, GLsizei height, GLsizei depth, GLint
    border, GLsizei imageSize, const GLvoid *bits)': one of Qt's own inner
    workings.
  - Qt's 'QOpenGLTextureHelper::~QOpenGLTextureHelper()': the destructor:
    Python removes its C++ QOpenGLTextureHelper by it, and has no other use
    for it.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLenum, GLint)
    QOpenGLTextureHelper::TextureParameteriEXT': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLenum, const GLint
    *) QOpenGLTextureHelper::TextureParameterivEXT': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLenum, GLfloat)
    QOpenGLTextureHelper::TextureParameterfEXT': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLenum, const
    GLfloat *) QOpenGLTextureHelper::TextureParameterfvEXT': a data member of
    a type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum)
    QOpenGLTextureHelper::GenerateTextureMipmapEXT': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLsizei, GLenum,
    GLsizei, GLsizei, GLsizei) QOpenGLTextureHelper::TextureStorage3DEXT': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLsizei, GLenum,
    GLsizei, GLsizei) QOpenGLTextureHelper::TextureStorage2DEXT': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLsizei, GLenum,
    GLsizei) QOpenGLTextureHelper::TextureStorage1DEXT': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLsizei, GLenum,
    GLsizei, GLsizei, GLsizei, GLboolean)
    QOpenGLTextureHelper::TextureStorage3DMultisampleEXT': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLsizei, GLenum,
    GLsizei, GLsizei, GLboolean)
    QOpenGLTextureHelper::TextureStorage2DMultisampleEXT': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint, GLenum,
    GLsizei, GLsizei, GLsizei, GLint, GLenum, GLenum, const GLvoid *)
    QOpenGLTextureHelper::TextureImage3DEXT': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint, GLenum,
    GLsizei, GLsizei, GLint, GLenum, GLenum, const GLvoid *)
    QOpenGLTextureHelper::TextureImage2DEXT': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint, GLenum,
    GLsizei, GLint, GLenum, GLenum, const GLvoid *)
    QOpenGLTextureHelper::TextureImage1DEXT': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint, GLint,
    GLint, GLint, GLsizei, GLsizei, GLsizei, GLenum, GLenum, const GLvoid *)
    QOpenGLTextureHelper::TextureSubImage3DEXT': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint, GLint,
    GLint, GLsizei, GLsizei, GLenum, GLenum, const GLvoid *)
    QOpenGLTextureHelper::TextureSubImage2DEXT': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint, GLint,
    GLsizei, GLenum, GLenum, const GLvoid *)
    QOpenGLTextureHelper::TextureSubImage1DEXT': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint, GLint,
    GLsizei, GLenum, GLsizei, const GLvoid *)
    QOpenGLTextureHelper::CompressedTextureSubImage1DEXT': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint, GLint,
    GLint, GLsizei, GLsizei, GLenum, GLsizei, const GLvoid *)
    QOpenGLTextureHelper::CompressedTextureSubImage2DEXT': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint, GLint,
    GLint, GLint, GLsizei, GLsizei, GLsizei, GLenum, GLsizei, const GLvoid *)
    QOpenGLTextureHelper::CompressedTextureSubImage3DEXT': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint, GLenum,
    GLsizei, GLint, GLsizei, const GLvoid *)
    QOpenGLTextureHelper::CompressedTextureImage1DEXT': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint, GLenum,
    GLsizei, GLsizei, GLint, GLsizei, const GLvoid *)
    QOpenGLTextureHelper::CompressedTextureImage2DEXT': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint, GLenum,
    GLsizei, GLsizei, GLsizei, GLint, GLsizei, const GLvoid *)
    QOpenGLTextureHelper::CompressedTextureImage3DEXT': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLsizei, GLint,
    GLsizei, GLsizei, GLsizei, GLboolean)
    QOpenGLTextureHelper::TextureImage3DMultisampleNV': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLsizei, GLint,
    GLsizei, GLsizei, GLboolean)
    QOpenGLTextureHelper::TextureImage2DMultisampleNV': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLsizei,
    GLint, GLenum, GLenum, const GLvoid *) QOpenGLTextureHelper::TexImage1D':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLsizei,
    GLenum, GLenum, const GLvoid *) QOpenGLTextureHelper::TexSubImage1D': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLsizei,
    GLsizei, GLsizei, GLint, GLenum, GLenum, const GLvoid *)
    QOpenGLTextureHelper::TexImage3D': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
    GLsizei, GLsizei, GLsizei, GLenum, GLenum, const GLvoid *)
    QOpenGLTextureHelper::TexSubImage3D': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLint, GLvoid *)
    QOpenGLTextureHelper::GetCompressedTexImage': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLsizei,
    GLenum, GLsizei, const GLvoid *)
    QOpenGLTextureHelper::CompressedTexSubImage1D': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLint,
    GLsizei, GLsizei, GLenum, GLsizei, const GLvoid *)
    QOpenGLTextureHelper::CompressedTexSubImage2D': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
    GLsizei, GLsizei, GLsizei, GLenum, GLsizei, const GLvoid *)
    QOpenGLTextureHelper::CompressedTexSubImage3D': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLint, GLenum, GLsizei,
    GLint, GLsizei, const GLvoid *)
    QOpenGLTextureHelper::CompressedTexImage1D': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLint, GLenum, GLsizei,
    GLsizei, GLint, GLsizei, const GLvoid *)
    QOpenGLTextureHelper::CompressedTexImage2D': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLint, GLenum, GLsizei,
    GLsizei, GLsizei, GLint, GLsizei, const GLvoid *)
    QOpenGLTextureHelper::CompressedTexImage3D': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum)
    QOpenGLTextureHelper::ActiveTexture': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum)
    QOpenGLTextureHelper::GenerateMipmap': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLint, GLsizei,
    GLsizei, GLsizei, GLboolean)
    QOpenGLTextureHelper::TexImage3DMultisample': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLint, GLsizei,
    GLsizei, GLboolean) QOpenGLTextureHelper::TexImage2DMultisample': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
    GLsizei, GLsizei) QOpenGLTextureHelper::TexStorage3D': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
    GLsizei) QOpenGLTextureHelper::TexStorage2D': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei)
    QOpenGLTextureHelper::TexStorage1D': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
    GLsizei, GLsizei, GLboolean)
    QOpenGLTextureHelper::TexStorage3DMultisample': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
    GLsizei, GLboolean) QOpenGLTextureHelper::TexStorage2DMultisample': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLenum, GLuint, GLintptr,
    GLsizeiptr) QOpenGLTextureHelper::TexBufferRange': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLuint, GLenum,
    GLuint, GLuint, GLuint, GLuint) QOpenGLTextureHelper::TextureView': a
    data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QOpenGLTextureHelper is created at the first use, not by
    'QOpenGLTextureHelper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLTextureHelper back gives a copy the ritual
    made for Python, in a new cute QOpenGLTextureHelper.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLTextureHelper'

  #  What C++ makes a QOpenGLTextureHelper of, unasked, where a
  #  QOpenGLTextureHelper is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QOpenGLTextureHelper is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QOpenGLContext',)

  #  Qt's '~QOpenGLTextureHelper()'. Naming it makes this a value class:
  #  Python owns every C++ QOpenGLTextureHelper behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QOpenGLTextureHelperD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLTextureHelper, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  functions = Field()
  TextureParameteriEXT = Field()
  TextureParameterivEXT = Field()
  TextureParameterfEXT = Field()
  TextureParameterfvEXT = Field()
  GenerateTextureMipmapEXT = Field()
  TextureStorage3DEXT = Field()
  TextureStorage2DEXT = Field()
  TextureStorage1DEXT = Field()
  TextureStorage3DMultisampleEXT = Field()
  TextureStorage2DMultisampleEXT = Field()
  TextureImage3DEXT = Field()
  TextureImage2DEXT = Field()
  TextureImage1DEXT = Field()
  TextureSubImage3DEXT = Field()
  TextureSubImage2DEXT = Field()
  TextureSubImage1DEXT = Field()
  CompressedTextureSubImage1DEXT = Field()
  CompressedTextureSubImage2DEXT = Field()
  CompressedTextureSubImage3DEXT = Field()
  CompressedTextureImage1DEXT = Field()
  CompressedTextureImage2DEXT = Field()
  CompressedTextureImage3DEXT = Field()
  TextureImage3DMultisampleNV = Field()
  TextureImage2DMultisampleNV = Field()
  TexImage1D = Field()
  TexSubImage1D = Field()
  TexImage3D = Field()
  TexSubImage3D = Field()
  GetCompressedTexImage = Field()
  CompressedTexSubImage1D = Field()
  CompressedTexSubImage2D = Field()
  CompressedTexSubImage3D = Field()
  CompressedTexImage1D = Field()
  CompressedTexImage2D = Field()
  CompressedTexImage3D = Field()
  ActiveTexture = Field()
  GenerateMipmap = Field()
  TexImage3DMultisample = Field()
  TexImage2DMultisample = Field()
  TexStorage3D = Field()
  TexStorage2D = Field()
  TexStorage1D = Field()
  TexStorage3DMultisample = Field()
  TexStorage2DMultisample = Field()
  TexBufferRange = Field()
  TextureView = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @functions.GET
  def _getFunctions(self) -> Optional[QOpenGLFunctions]:
    """
    Reads Qt's data member 'QOpenGLFunctions *
    QOpenGLTextureHelper::functions'.
    """
    #  reads the data member QOpenGLFunctions *
    #      QOpenGLTextureHelper::functions
    address = self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper9functions',
    )
    from ..QtGui import QOpenGLFunctions
    return QOpenGLFunctions._cuteAt(address)

  @TextureParameteriEXT.GET
  def _getTextureParameteriEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLenum, GLint)
    QOpenGLTextureHelper::TextureParameteriEXT'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLenum, GLint)
    #      QOpenGLTextureHelper::TextureParameteriEXT
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper20TextureParameteriEXT',
    )

  @TextureParameterivEXT.GET
  def _getTextureParameterivEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLenum, const GLint *)
    QOpenGLTextureHelper::TextureParameterivEXT'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLenum, const GLint *)
    #      QOpenGLTextureHelper::TextureParameterivEXT
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper21TextureParameterivEXT',
    )

  @TextureParameterfEXT.GET
  def _getTextureParameterfEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLenum, GLfloat)
    QOpenGLTextureHelper::TextureParameterfEXT'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLenum, GLfloat)
    #      QOpenGLTextureHelper::TextureParameterfEXT
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper20TextureParameterfEXT',
    )

  @TextureParameterfvEXT.GET
  def _getTextureParameterfvEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLenum, const GLfloat *)
    QOpenGLTextureHelper::TextureParameterfvEXT'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLenum, const GLfloat
    #      *) QOpenGLTextureHelper::TextureParameterfvEXT
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper21TextureParameterfvEXT',
    )

  @GenerateTextureMipmapEXT.GET
  def _getGenerateTextureMipmapEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum)
    QOpenGLTextureHelper::GenerateTextureMipmapEXT'.
    """
    #  reads the data member void (*)(GLuint, GLenum)
    #      QOpenGLTextureHelper::GenerateTextureMipmapEXT
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper24GenerateTextureMipmapEXT',
    )

  @TextureStorage3DEXT.GET
  def _getTextureStorage3DEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLsizei, GLenum,
    GLsizei, GLsizei, GLsizei) QOpenGLTextureHelper::TextureStorage3DEXT'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLsizei, GLenum,
    #      GLsizei, GLsizei, GLsizei)
    #      QOpenGLTextureHelper::TextureStorage3DEXT
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper19TextureStorage3DEXT',
    )

  @TextureStorage2DEXT.GET
  def _getTextureStorage2DEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLsizei, GLenum,
    GLsizei, GLsizei) QOpenGLTextureHelper::TextureStorage2DEXT'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLsizei, GLenum,
    #      GLsizei, GLsizei) QOpenGLTextureHelper::TextureStorage2DEXT
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper19TextureStorage2DEXT',
    )

  @TextureStorage1DEXT.GET
  def _getTextureStorage1DEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLsizei, GLenum,
    GLsizei) QOpenGLTextureHelper::TextureStorage1DEXT'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLsizei, GLenum,
    #      GLsizei) QOpenGLTextureHelper::TextureStorage1DEXT
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper19TextureStorage1DEXT',
    )

  @TextureStorage3DMultisampleEXT.GET
  def _getTextureStorage3DMultisampleEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLsizei, GLenum,
    GLsizei, GLsizei, GLsizei, GLboolean)
    QOpenGLTextureHelper::TextureStorage3DMultisampleEXT'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLsizei, GLenum,
    #      GLsizei, GLsizei, GLsizei, GLboolean)
    #      QOpenGLTextureHelper::TextureStorage3DMultisampleEXT
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper30TextureStorage3DMultisampleEXT',
    )

  @TextureStorage2DMultisampleEXT.GET
  def _getTextureStorage2DMultisampleEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLsizei, GLenum,
    GLsizei, GLsizei, GLboolean)
    QOpenGLTextureHelper::TextureStorage2DMultisampleEXT'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLsizei, GLenum,
    #      GLsizei, GLsizei, GLboolean)
    #      QOpenGLTextureHelper::TextureStorage2DMultisampleEXT
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper30TextureStorage2DMultisampleEXT',
    )

  @TextureImage3DEXT.GET
  def _getTextureImage3DEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLint, GLenum, GLsizei,
    GLsizei, GLsizei, GLint, GLenum, GLenum, const GLvoid *)
    QOpenGLTextureHelper::TextureImage3DEXT'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLint, GLenum, GLsizei,
    #      GLsizei, GLsizei, GLint, GLenum, GLenum, const GLvoid *)
    #      QOpenGLTextureHelper::TextureImage3DEXT
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper17TextureImage3DEXT',
    )

  @TextureImage2DEXT.GET
  def _getTextureImage2DEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLint, GLenum, GLsizei,
    GLsizei, GLint, GLenum, GLenum, const GLvoid *)
    QOpenGLTextureHelper::TextureImage2DEXT'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLint, GLenum, GLsizei,
    #      GLsizei, GLint, GLenum, GLenum, const GLvoid *)
    #      QOpenGLTextureHelper::TextureImage2DEXT
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper17TextureImage2DEXT',
    )

  @TextureImage1DEXT.GET
  def _getTextureImage1DEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLint, GLenum, GLsizei,
    GLint, GLenum, GLenum, const GLvoid *)
    QOpenGLTextureHelper::TextureImage1DEXT'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLint, GLenum, GLsizei,
    #      GLint, GLenum, GLenum, const GLvoid *)
    #      QOpenGLTextureHelper::TextureImage1DEXT
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper17TextureImage1DEXT',
    )

  @TextureSubImage3DEXT.GET
  def _getTextureSubImage3DEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLint, GLint, GLint,
    GLint, GLsizei, GLsizei, GLsizei, GLenum, GLenum, const GLvoid *)
    QOpenGLTextureHelper::TextureSubImage3DEXT'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLint, GLint, GLint,
    #      GLint, GLsizei, GLsizei, GLsizei, GLenum, GLenum, const GLvoid *)
    #      QOpenGLTextureHelper::TextureSubImage3DEXT
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper20TextureSubImage3DEXT',
    )

  @TextureSubImage2DEXT.GET
  def _getTextureSubImage2DEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLint, GLint, GLint,
    GLsizei, GLsizei, GLenum, GLenum, const GLvoid *)
    QOpenGLTextureHelper::TextureSubImage2DEXT'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLint, GLint, GLint,
    #      GLsizei, GLsizei, GLenum, GLenum, const GLvoid *)
    #      QOpenGLTextureHelper::TextureSubImage2DEXT
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper20TextureSubImage2DEXT',
    )

  @TextureSubImage1DEXT.GET
  def _getTextureSubImage1DEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLint, GLint, GLsizei,
    GLenum, GLenum, const GLvoid *)
    QOpenGLTextureHelper::TextureSubImage1DEXT'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLint, GLint, GLsizei,
    #      GLenum, GLenum, const GLvoid *)
    #      QOpenGLTextureHelper::TextureSubImage1DEXT
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper20TextureSubImage1DEXT',
    )

  @CompressedTextureSubImage1DEXT.GET
  def _getCompressedTextureSubImage1DEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLint, GLint, GLsizei,
    GLenum, GLsizei, const GLvoid *)
    QOpenGLTextureHelper::CompressedTextureSubImage1DEXT'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLint, GLint, GLsizei,
    #      GLenum, GLsizei, const GLvoid *)
    #      QOpenGLTextureHelper::CompressedTextureSubImage1DEXT
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper30CompressedTextureSubImage1DEXT',
    )

  @CompressedTextureSubImage2DEXT.GET
  def _getCompressedTextureSubImage2DEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLint, GLint, GLint,
    GLsizei, GLsizei, GLenum, GLsizei, const GLvoid *)
    QOpenGLTextureHelper::CompressedTextureSubImage2DEXT'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLint, GLint, GLint,
    #      GLsizei, GLsizei, GLenum, GLsizei, const GLvoid *)
    #      QOpenGLTextureHelper::CompressedTextureSubImage2DEXT
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper30CompressedTextureSubImage2DEXT',
    )

  @CompressedTextureSubImage3DEXT.GET
  def _getCompressedTextureSubImage3DEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLint, GLint, GLint,
    GLint, GLsizei, GLsizei, GLsizei, GLenum, GLsizei, const GLvoid *)
    QOpenGLTextureHelper::CompressedTextureSubImage3DEXT'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLint, GLint, GLint,
    #      GLint, GLsizei, GLsizei, GLsizei, GLenum, GLsizei, const GLvoid *)
    #      QOpenGLTextureHelper::CompressedTextureSubImage3DEXT
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper30CompressedTextureSubImage3DEXT',
    )

  @CompressedTextureImage1DEXT.GET
  def _getCompressedTextureImage1DEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLint, GLenum, GLsizei,
    GLint, GLsizei, const GLvoid *)
    QOpenGLTextureHelper::CompressedTextureImage1DEXT'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLint, GLenum, GLsizei,
    #      GLint, GLsizei, const GLvoid *)
    #      QOpenGLTextureHelper::CompressedTextureImage1DEXT
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper27CompressedTextureImage1DEXT',
    )

  @CompressedTextureImage2DEXT.GET
  def _getCompressedTextureImage2DEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLint, GLenum, GLsizei,
    GLsizei, GLint, GLsizei, const GLvoid *)
    QOpenGLTextureHelper::CompressedTextureImage2DEXT'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLint, GLenum, GLsizei,
    #      GLsizei, GLint, GLsizei, const GLvoid *)
    #      QOpenGLTextureHelper::CompressedTextureImage2DEXT
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper27CompressedTextureImage2DEXT',
    )

  @CompressedTextureImage3DEXT.GET
  def _getCompressedTextureImage3DEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLint, GLenum, GLsizei,
    GLsizei, GLsizei, GLint, GLsizei, const GLvoid *)
    QOpenGLTextureHelper::CompressedTextureImage3DEXT'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLint, GLenum, GLsizei,
    #      GLsizei, GLsizei, GLint, GLsizei, const GLvoid *)
    #      QOpenGLTextureHelper::CompressedTextureImage3DEXT
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper27CompressedTextureImage3DEXT',
    )

  @TextureImage3DMultisampleNV.GET
  def _getTextureImage3DMultisampleNV(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLsizei, GLint, GLsizei,
    GLsizei, GLsizei, GLboolean)
    QOpenGLTextureHelper::TextureImage3DMultisampleNV'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLsizei, GLint,
    #      GLsizei, GLsizei, GLsizei, GLboolean)
    #      QOpenGLTextureHelper::TextureImage3DMultisampleNV
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper27TextureImage3DMultisampleNV',
    )

  @TextureImage2DMultisampleNV.GET
  def _getTextureImage2DMultisampleNV(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLsizei, GLint, GLsizei,
    GLsizei, GLboolean) QOpenGLTextureHelper::TextureImage2DMultisampleNV'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLsizei, GLint,
    #      GLsizei, GLsizei, GLboolean)
    #      QOpenGLTextureHelper::TextureImage2DMultisampleNV
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper27TextureImage2DMultisampleNV',
    )

  @TexImage1D.GET
  def _getTexImage1D(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLsizei, GLint,
    GLenum, GLenum, const GLvoid *) QOpenGLTextureHelper::TexImage1D'.
    """
    #  reads the data member void (*)(GLenum, GLint, GLint, GLsizei, GLint,
    #      GLenum, GLenum, const GLvoid *) QOpenGLTextureHelper::TexImage1D
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper10TexImage1D',
    )

  @TexSubImage1D.GET
  def _getTexSubImage1D(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLsizei, GLenum,
    GLenum, const GLvoid *) QOpenGLTextureHelper::TexSubImage1D'.
    """
    #  reads the data member void (*)(GLenum, GLint, GLint, GLsizei, GLenum,
    #      GLenum, const GLvoid *) QOpenGLTextureHelper::TexSubImage1D
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper13TexSubImage1D',
    )

  @TexImage3D.GET
  def _getTexImage3D(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLsizei, GLsizei,
    GLsizei, GLint, GLenum, GLenum, const GLvoid *)
    QOpenGLTextureHelper::TexImage3D'.
    """
    #  reads the data member void (*)(GLenum, GLint, GLint, GLsizei, GLsizei,
    #      GLsizei, GLint, GLenum, GLenum, const GLvoid *)
    #      QOpenGLTextureHelper::TexImage3D
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper10TexImage3D',
    )

  @TexSubImage3D.GET
  def _getTexSubImage3D(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLint, GLint,
    GLsizei, GLsizei, GLsizei, GLenum, GLenum, const GLvoid *)
    QOpenGLTextureHelper::TexSubImage3D'.
    """
    #  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
    #      GLsizei, GLsizei, GLsizei, GLenum, GLenum, const GLvoid *)
    #      QOpenGLTextureHelper::TexSubImage3D
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper13TexSubImage3D',
    )

  @GetCompressedTexImage.GET
  def _getGetCompressedTexImage(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLint, GLvoid *)
    QOpenGLTextureHelper::GetCompressedTexImage'.
    """
    #  reads the data member void (*)(GLenum, GLint, GLvoid *)
    #      QOpenGLTextureHelper::GetCompressedTexImage
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper21GetCompressedTexImage',
    )

  @CompressedTexSubImage1D.GET
  def _getCompressedTexSubImage1D(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLsizei, GLenum,
    GLsizei, const GLvoid *) QOpenGLTextureHelper::CompressedTexSubImage1D'.
    """
    #  reads the data member void (*)(GLenum, GLint, GLint, GLsizei, GLenum,
    #      GLsizei, const GLvoid *)
    #      QOpenGLTextureHelper::CompressedTexSubImage1D
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper23CompressedTexSubImage1D',
    )

  @CompressedTexSubImage2D.GET
  def _getCompressedTexSubImage2D(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLint, GLsizei,
    GLsizei, GLenum, GLsizei, const GLvoid *)
    QOpenGLTextureHelper::CompressedTexSubImage2D'.
    """
    #  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLsizei,
    #      GLsizei, GLenum, GLsizei, const GLvoid *)
    #      QOpenGLTextureHelper::CompressedTexSubImage2D
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper23CompressedTexSubImage2D',
    )

  @CompressedTexSubImage3D.GET
  def _getCompressedTexSubImage3D(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLint, GLint,
    GLsizei, GLsizei, GLsizei, GLenum, GLsizei, const GLvoid *)
    QOpenGLTextureHelper::CompressedTexSubImage3D'.
    """
    #  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
    #      GLsizei, GLsizei, GLsizei, GLenum, GLsizei, const GLvoid *)
    #      QOpenGLTextureHelper::CompressedTexSubImage3D
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper23CompressedTexSubImage3D',
    )

  @CompressedTexImage1D.GET
  def _getCompressedTexImage1D(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLint, GLenum, GLsizei, GLint,
    GLsizei, const GLvoid *) QOpenGLTextureHelper::CompressedTexImage1D'.
    """
    #  reads the data member void (*)(GLenum, GLint, GLenum, GLsizei, GLint,
    #      GLsizei, const GLvoid *)
    #      QOpenGLTextureHelper::CompressedTexImage1D
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper20CompressedTexImage1D',
    )

  @CompressedTexImage2D.GET
  def _getCompressedTexImage2D(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLint, GLenum, GLsizei, GLsizei,
    GLint, GLsizei, const GLvoid *)
    QOpenGLTextureHelper::CompressedTexImage2D'.
    """
    #  reads the data member void (*)(GLenum, GLint, GLenum, GLsizei,
    #      GLsizei, GLint, GLsizei, const GLvoid *)
    #      QOpenGLTextureHelper::CompressedTexImage2D
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper20CompressedTexImage2D',
    )

  @CompressedTexImage3D.GET
  def _getCompressedTexImage3D(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLint, GLenum, GLsizei, GLsizei,
    GLsizei, GLint, GLsizei, const GLvoid *)
    QOpenGLTextureHelper::CompressedTexImage3D'.
    """
    #  reads the data member void (*)(GLenum, GLint, GLenum, GLsizei,
    #      GLsizei, GLsizei, GLint, GLsizei, const GLvoid *)
    #      QOpenGLTextureHelper::CompressedTexImage3D
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper20CompressedTexImage3D',
    )

  @ActiveTexture.GET
  def _getActiveTexture(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum)
    QOpenGLTextureHelper::ActiveTexture'.
    """
    #  reads the data member void (*)(GLenum)
    #      QOpenGLTextureHelper::ActiveTexture
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper13ActiveTexture',
    )

  @GenerateMipmap.GET
  def _getGenerateMipmap(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum)
    QOpenGLTextureHelper::GenerateMipmap'.
    """
    #  reads the data member void (*)(GLenum)
    #      QOpenGLTextureHelper::GenerateMipmap
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper14GenerateMipmap',
    )

  @TexImage3DMultisample.GET
  def _getTexImage3DMultisample(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLsizei, GLint, GLsizei,
    GLsizei, GLsizei, GLboolean)
    QOpenGLTextureHelper::TexImage3DMultisample'.
    """
    #  reads the data member void (*)(GLenum, GLsizei, GLint, GLsizei,
    #      GLsizei, GLsizei, GLboolean)
    #      QOpenGLTextureHelper::TexImage3DMultisample
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper21TexImage3DMultisample',
    )

  @TexImage2DMultisample.GET
  def _getTexImage2DMultisample(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLsizei, GLint, GLsizei,
    GLsizei, GLboolean) QOpenGLTextureHelper::TexImage2DMultisample'.
    """
    #  reads the data member void (*)(GLenum, GLsizei, GLint, GLsizei,
    #      GLsizei, GLboolean) QOpenGLTextureHelper::TexImage2DMultisample
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper21TexImage2DMultisample',
    )

  @TexStorage3D.GET
  def _getTexStorage3D(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, GLsizei,
    GLsizei, GLsizei) QOpenGLTextureHelper::TexStorage3D'.
    """
    #  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
    #      GLsizei, GLsizei) QOpenGLTextureHelper::TexStorage3D
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper12TexStorage3D',
    )

  @TexStorage2D.GET
  def _getTexStorage2D(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, GLsizei,
    GLsizei) QOpenGLTextureHelper::TexStorage2D'.
    """
    #  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
    #      GLsizei) QOpenGLTextureHelper::TexStorage2D
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper12TexStorage2D',
    )

  @TexStorage1D.GET
  def _getTexStorage1D(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, GLsizei)
    QOpenGLTextureHelper::TexStorage1D'.
    """
    #  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei)
    #      QOpenGLTextureHelper::TexStorage1D
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper12TexStorage1D',
    )

  @TexStorage3DMultisample.GET
  def _getTexStorage3DMultisample(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, GLsizei,
    GLsizei, GLsizei, GLboolean)
    QOpenGLTextureHelper::TexStorage3DMultisample'.
    """
    #  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
    #      GLsizei, GLsizei, GLboolean)
    #      QOpenGLTextureHelper::TexStorage3DMultisample
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper23TexStorage3DMultisample',
    )

  @TexStorage2DMultisample.GET
  def _getTexStorage2DMultisample(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, GLsizei,
    GLsizei, GLboolean) QOpenGLTextureHelper::TexStorage2DMultisample'.
    """
    #  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
    #      GLsizei, GLboolean) QOpenGLTextureHelper::TexStorage2DMultisample
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper23TexStorage2DMultisample',
    )

  @TexBufferRange.GET
  def _getTexBufferRange(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLenum, GLuint, GLintptr,
    GLsizeiptr) QOpenGLTextureHelper::TexBufferRange'.
    """
    #  reads the data member void (*)(GLenum, GLenum, GLuint, GLintptr,
    #      GLsizeiptr) QOpenGLTextureHelper::TexBufferRange
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper14TexBufferRange',
    )

  @TextureView.GET
  def _getTextureView(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLuint, GLenum, GLuint,
    GLuint, GLuint, GLuint) QOpenGLTextureHelper::TextureView'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLuint, GLenum, GLuint,
    #      GLuint, GLuint, GLuint) QOpenGLTextureHelper::TextureView
    return self.uglySide.call(
        'ritual_get_20QOpenGLTextureHelper11TextureView',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @functions.SET
  def _setFunctions(self, value: QOpenGLFunctions) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions *
    QOpenGLTextureHelper::functions'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QOpenGLFunctions
    if not isinstance(value, (QOpenGLFunctions, NoneType)):
      raise TypeException('functions', value, QOpenGLFunctions, NoneType)
    #  writes the data member QOpenGLFunctions *
    #      QOpenGLTextureHelper::functions
    self.uglySide.call(
        'ritual_set_20QOpenGLTextureHelper9functions',
        self._addressOf(value, 'QOpenGLFunctions'),
    )

  @overload(QOpenGLPixelTransferOptions)
  def setPixelUploadOptions(
      self,
      options: QOpenGLPixelTransferOptions,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::setPixelUploadOptions(const
    QOpenGLPixelTransferOptions &options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#setPixelUploadOptions

    Parameters
    ----------

    options : QOpenGLPixelTransferOptions
      Passed on as a value: Qt reads the C++ QOpenGLPixelTransferOptions,
      which stays Python's own.
    """
    #  void QOpenGLTextureHelper::setPixelUploadOptions(const
    #      QOpenGLPixelTransferOptions &options)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper21setPixelUploadOptionsERK27QOpenGL'
        'PixelTransferOptions',
        self._valueOf(options),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpenGLTextureHelper:
    """
    Gives a new QOpenGLTextureHelper made by Qt's copy constructor: a C++
    QOpenGLTextureHelper of its own, which Python owns, holding what this one
    holds.
    """
    return QOpenGLTextureHelper(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLTextureHelper:
    """As '__copy__': C++ copies a QOpenGLTextureHelper whole."""
    return QOpenGLTextureHelper(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QOpenGLContext)
  @overload(NoneType)
  def __init__(self, context: Optional[QOpenGLContext]) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLTextureHelper::QOpenGLTextureHelper(QOpenGLContext *context)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#QOpenGLTextureHelper

    Parameters
    ----------

    context : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QOpenGLTextureHelper::QOpenGLTextureHelper(QOpenGLContext *context)
    self._noteCreation(QOpenGLTextureHelper, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN20QOpenGLTextureHelperC1EP14QOpenGLContext',
        self._addressOf(context),
    ))

  @overload(THIS)
  def __init__(self, other: QOpenGLTextureHelper) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLTextureHelper::QOpenGLTextureHelper(const QOpenGLTextureHelper
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#QOpenGLTextureHelper

    Parameters
    ----------

    other : QOpenGLTextureHelper
      Passed on as a value: Qt reads the C++ QOpenGLTextureHelper, which
      stays Python's own.
    """
    #  QOpenGLTextureHelper::QOpenGLTextureHelper(const QOpenGLTextureHelper
    #      &other)
    self._noteCreation(QOpenGLTextureHelper, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN20QOpenGLTextureHelperC1ERKS_',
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

  @overload(int, int, int, int, int)
  def glTextureParameteri(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      pname: int,
      param: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTextureParameteri(GLuint
    texture, GLenum target, GLenum bindingTarget, GLenum pname, GLint
    param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glTextureParameteri

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::glTextureParameteri(GLuint texture, GLenum
    #      target, GLenum bindingTarget, GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper19glTextureParameteriEjjjji',
        texture, target, bindingTarget, pname, param,
    )

  @overload(int, int, int, int, object)
  def glTextureParameteriv(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTextureParameteriv(GLuint
    texture, GLenum target, GLenum bindingTarget, GLenum pname, const GLint
    *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glTextureParameteriv

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLTextureHelper::glTextureParameteriv(GLuint texture, GLenum
    #      target, GLenum bindingTarget, GLenum pname, const GLint *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper20glTextureParameterivEjjjjPKi',
        texture, target, bindingTarget, pname, params[0],
    )

  @overload(int, int, int, int, float)
  def glTextureParameterf(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      pname: int,
      param: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTextureParameterf(GLuint
    texture, GLenum target, GLenum bindingTarget, GLenum pname, GLfloat
    param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glTextureParameterf

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::glTextureParameterf(GLuint texture, GLenum
    #      target, GLenum bindingTarget, GLenum pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper19glTextureParameterfEjjjjf',
        texture, target, bindingTarget, pname, param,
    )

  @overload(int, int, int, int, object)
  def glTextureParameterfv(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTextureParameterfv(GLuint
    texture, GLenum target, GLenum bindingTarget, GLenum pname, const GLfloat
    *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glTextureParameterfv

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLTextureHelper::glTextureParameterfv(GLuint texture, GLenum
    #      target, GLenum bindingTarget, GLenum pname, const GLfloat *params)
    params = self._memoryOf(params, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper20glTextureParameterfvEjjjjPKf',
        texture, target, bindingTarget, pname, params[0],
    )

  @overload(int, int, int)
  def glGenerateTextureMipmap(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glGenerateTextureMipmap(GLuint
    texture, GLenum target, GLenum bindingTarget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glGenerateTextureMipmap

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::glGenerateTextureMipmap(GLuint texture,
    #      GLenum target, GLenum bindingTarget)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper23glGenerateTextureMipmapEjjj',
        texture, target, bindingTarget,
    )

  @overload(int, int, int, int, int, int, int, int)
  def glTextureStorage3D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      levels: int,
      internalFormat: int,
      width: int,
      height: int,
      depth: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTextureStorage3D(GLuint texture,
    GLenum target, GLenum bindingTarget, GLsizei levels, GLenum
    internalFormat, GLsizei width, GLsizei height, GLsizei depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glTextureStorage3D

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    levels : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::glTextureStorage3D(GLuint texture, GLenum
    #      target, GLenum bindingTarget, GLsizei levels, GLenum
    #      internalFormat, GLsizei width, GLsizei height, GLsizei depth)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper18glTextureStorage3DEjjjijiii',
        texture, target, bindingTarget, levels, internalFormat, width,
        height, depth,
    )

  @overload(int, int, int, int, int, int, int)
  def glTextureStorage2D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      levels: int,
      internalFormat: int,
      width: int,
      height: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTextureStorage2D(GLuint texture,
    GLenum target, GLenum bindingTarget, GLsizei levels, GLenum
    internalFormat, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glTextureStorage2D

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    levels : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::glTextureStorage2D(GLuint texture, GLenum
    #      target, GLenum bindingTarget, GLsizei levels, GLenum
    #      internalFormat, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper18glTextureStorage2DEjjjijii',
        texture, target, bindingTarget, levels, internalFormat, width,
        height,
    )

  @overload(int, int, int, int, int, int)
  def glTextureStorage1D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      levels: int,
      internalFormat: int,
      width: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTextureStorage1D(GLuint texture,
    GLenum target, GLenum bindingTarget, GLsizei levels, GLenum
    internalFormat, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glTextureStorage1D

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    levels : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::glTextureStorage1D(GLuint texture, GLenum
    #      target, GLenum bindingTarget, GLsizei levels, GLenum
    #      internalFormat, GLsizei width)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper18glTextureStorage1DEjjjiji',
        texture, target, bindingTarget, levels, internalFormat, width,
    )

  @overload(int, int, int, int, int, int, int, int, int)
  def glTextureStorage3DMultisample(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      samples: int,
      internalFormat: int,
      width: int,
      height: int,
      depth: int,
      fixedSampleLocations: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLTextureHelper::glTextureStorage3DMultisample(GLuint texture,
    GLenum target, GLenum bindingTarget, GLsizei samples, GLenum
    internalFormat, GLsizei width, GLsizei height, GLsizei depth, GLboolean
    fixedSampleLocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    samples : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.

    fixedSampleLocations : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::glTextureStorage3DMultisample(GLuint
    #      texture, GLenum target, GLenum bindingTarget, GLsizei samples,
    #      GLenum internalFormat, GLsizei width, GLsizei height, GLsizei
    #      depth, GLboolean fixedSampleLocations)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper29glTextureStorage3DMultisampleEjjj'
        'ijiiih',
        texture, target, bindingTarget, samples, internalFormat, width,
        height, depth, fixedSampleLocations,
    )

  @overload(int, int, int, int, int, int, int, int)
  def glTextureStorage2DMultisample(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      samples: int,
      internalFormat: int,
      width: int,
      height: int,
      fixedSampleLocations: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLTextureHelper::glTextureStorage2DMultisample(GLuint texture,
    GLenum target, GLenum bindingTarget, GLsizei samples, GLenum
    internalFormat, GLsizei width, GLsizei height, GLboolean
    fixedSampleLocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    samples : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    fixedSampleLocations : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::glTextureStorage2DMultisample(GLuint
    #      texture, GLenum target, GLenum bindingTarget, GLsizei samples,
    #      GLenum internalFormat, GLsizei width, GLsizei height, GLboolean
    #      fixedSampleLocations)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper29glTextureStorage2DMultisampleEjjj'
        'ijiih',
        texture, target, bindingTarget, samples, internalFormat, width,
        height, fixedSampleLocations,
    )

  @overload(int, int, int, int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, int, int, int, NoneType)
  def glTextureImage3D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      level: int,
      internalFormat: int,
      width: int,
      height: int,
      depth: int,
      border: int,
      format: int,
      type: int,
      pixels: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTextureImage3D(GLuint texture,
    GLenum target, GLenum bindingTarget, GLint level, GLenum internalFormat,
    GLsizei width, GLsizei height, GLsizei depth, GLint border, GLenum
    format, GLenum type, const GLvoid *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glTextureImage3D

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    level : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.

    border : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    pixels : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLTextureHelper::glTextureImage3D(GLuint texture, GLenum
    #      target, GLenum bindingTarget, GLint level, GLenum internalFormat,
    #      GLsizei width, GLsizei height, GLsizei depth, GLint border, GLenum
    #      format, GLenum type, const GLvoid *pixels)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper16glTextureImage3DEjjjijiiiijjPKv',
        texture, target, bindingTarget, level, internalFormat, width, height,
        depth, border, format, type, pixels,
    )

  @overload(int, int, int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, int, int, NoneType)
  def glTextureImage2D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      level: int,
      internalFormat: int,
      width: int,
      height: int,
      border: int,
      format: int,
      type: int,
      pixels: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTextureImage2D(GLuint texture,
    GLenum target, GLenum bindingTarget, GLint level, GLenum internalFormat,
    GLsizei width, GLsizei height, GLint border, GLenum format, GLenum type,
    const GLvoid *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glTextureImage2D

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    level : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    border : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    pixels : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLTextureHelper::glTextureImage2D(GLuint texture, GLenum
    #      target, GLenum bindingTarget, GLint level, GLenum internalFormat,
    #      GLsizei width, GLsizei height, GLint border, GLenum format, GLenum
    #      type, const GLvoid *pixels)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper16glTextureImage2DEjjjijiiijjPKv',
        texture, target, bindingTarget, level, internalFormat, width, height,
        border, format, type, pixels,
    )

  @overload(int, int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, int, NoneType)
  def glTextureImage1D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      level: int,
      internalFormat: int,
      width: int,
      border: int,
      format: int,
      type: int,
      pixels: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTextureImage1D(GLuint texture,
    GLenum target, GLenum bindingTarget, GLint level, GLenum internalFormat,
    GLsizei width, GLint border, GLenum format, GLenum type, const GLvoid
    *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glTextureImage1D

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    level : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    border : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    pixels : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLTextureHelper::glTextureImage1D(GLuint texture, GLenum
    #      target, GLenum bindingTarget, GLint level, GLenum internalFormat,
    #      GLsizei width, GLint border, GLenum format, GLenum type, const
    #      GLvoid *pixels)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper16glTextureImage1DEjjjijiijjPKv',
        texture, target, bindingTarget, level, internalFormat, width, border,
        format, type, pixels,
    )

  @overload(int, int, int, int, int, int, int, int, int, int, int, int, int)
  @overload(
      int, int, int, int, int, int, int, int, int, int, int, int, NoneType,
  )
  @overload(
      int, int, int, int, int, int, int, int, int, int, int, int, int,
      QOpenGLPixelTransferOptions,
  )
  @overload(
      int, int, int, int, int, int, int, int, int, int, int, int, int,
      NoneType,
  )
  @overload(
      int, int, int, int, int, int, int, int, int, int, int, int, NoneType,
      QOpenGLPixelTransferOptions,
  )
  @overload(
      int, int, int, int, int, int, int, int, int, int, int, int, NoneType,
      NoneType,
  )
  def glTextureSubImage3D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      level: int,
      xoffset: int,
      yoffset: int,
      zoffset: int,
      width: int,
      height: int,
      depth: int,
      format: int,
      type: int,
      pixels: Optional[int],
      options: Optional[QOpenGLPixelTransferOptions] = None,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTextureSubImage3D(GLuint
    texture, GLenum target, GLenum bindingTarget, GLint level, GLint xoffset,
    GLint yoffset, GLint zoffset, GLsizei width, GLsizei height, GLsizei
    depth, GLenum format, GLenum type, const GLvoid *pixels, const
    QOpenGLPixelTransferOptions *const options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glTextureSubImage3D

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    level : int
      Passed on as it is.

    xoffset : int
      Passed on as it is.

    yoffset : int
      Passed on as it is.

    zoffset : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    pixels : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.

    options : Optional[QOpenGLPixelTransferOptions]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QOpenGLTextureHelper::glTextureSubImage3D(GLuint texture, GLenum
    #      target, GLenum bindingTarget, GLint level, GLint xoffset, GLint
    #      yoffset, GLint zoffset, GLsizei width, GLsizei height, GLsizei
    #      depth, GLenum format, GLenum type, const GLvoid *pixels, const
    #      QOpenGLPixelTransferOptions *const options)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper19glTextureSubImage3DEjjjiiiiiiijjP'
        'KvPK27QOpenGLPixelTransferOptions',
        texture, target, bindingTarget, level, xoffset, yoffset, zoffset,
        width, height, depth, format, type, pixels, self._addressOf(options),
    )

  @overload(int, int, int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, int, int, NoneType)
  @overload(
      int, int, int, int, int, int, int, int, int, int, int,
      QOpenGLPixelTransferOptions,
  )
  @overload(int, int, int, int, int, int, int, int, int, int, int, NoneType)
  @overload(
      int, int, int, int, int, int, int, int, int, int, NoneType,
      QOpenGLPixelTransferOptions,
  )
  @overload(
      int, int, int, int, int, int, int, int, int, int, NoneType, NoneType,
  )
  def glTextureSubImage2D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      level: int,
      xoffset: int,
      yoffset: int,
      width: int,
      height: int,
      format: int,
      type: int,
      pixels: Optional[int],
      options: Optional[QOpenGLPixelTransferOptions] = None,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTextureSubImage2D(GLuint
    texture, GLenum target, GLenum bindingTarget, GLint level, GLint xoffset,
    GLint yoffset, GLsizei width, GLsizei height, GLenum format, GLenum type,
    const GLvoid *pixels, const QOpenGLPixelTransferOptions *const options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glTextureSubImage2D

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    level : int
      Passed on as it is.

    xoffset : int
      Passed on as it is.

    yoffset : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    pixels : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.

    options : Optional[QOpenGLPixelTransferOptions]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QOpenGLTextureHelper::glTextureSubImage2D(GLuint texture, GLenum
    #      target, GLenum bindingTarget, GLint level, GLint xoffset, GLint
    #      yoffset, GLsizei width, GLsizei height, GLenum format, GLenum
    #      type, const GLvoid *pixels, const QOpenGLPixelTransferOptions
    #      *const options)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper19glTextureSubImage2DEjjjiiiiijjPKv'
        'PK27QOpenGLPixelTransferOptions',
        texture, target, bindingTarget, level, xoffset, yoffset, width,
        height, format, type, pixels, self._addressOf(options),
    )

  @overload(int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, NoneType)
  @overload(
      int, int, int, int, int, int, int, int, int,
      QOpenGLPixelTransferOptions,
  )
  @overload(int, int, int, int, int, int, int, int, int, NoneType)
  @overload(
      int, int, int, int, int, int, int, int, NoneType,
      QOpenGLPixelTransferOptions,
  )
  @overload(int, int, int, int, int, int, int, int, NoneType, NoneType)
  def glTextureSubImage1D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      level: int,
      xoffset: int,
      width: int,
      format: int,
      type: int,
      pixels: Optional[int],
      options: Optional[QOpenGLPixelTransferOptions] = None,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTextureSubImage1D(GLuint
    texture, GLenum target, GLenum bindingTarget, GLint level, GLint xoffset,
    GLsizei width, GLenum format, GLenum type, const GLvoid *pixels, const
    QOpenGLPixelTransferOptions *const options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glTextureSubImage1D

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    level : int
      Passed on as it is.

    xoffset : int
      Passed on as it is.

    width : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    pixels : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.

    options : Optional[QOpenGLPixelTransferOptions]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QOpenGLTextureHelper::glTextureSubImage1D(GLuint texture, GLenum
    #      target, GLenum bindingTarget, GLint level, GLint xoffset, GLsizei
    #      width, GLenum format, GLenum type, const GLvoid *pixels, const
    #      QOpenGLPixelTransferOptions *const options)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper19glTextureSubImage1DEjjjiiijjPKvPK'
        '27QOpenGLPixelTransferOptions',
        texture, target, bindingTarget, level, xoffset, width, format, type,
        pixels, self._addressOf(options),
    )

  @overload(int, int, int, int, int, int, int, int, int)
  def glTextureImage3DMultisample(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      samples: int,
      internalFormat: int,
      width: int,
      height: int,
      depth: int,
      fixedSampleLocations: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTextureImage3DMultisample(GLuint
    texture, GLenum target, GLenum bindingTarget, GLsizei samples, GLint
    internalFormat, GLsizei width, GLsizei height, GLsizei depth, GLboolean
    fixedSampleLocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    samples : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.

    fixedSampleLocations : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::glTextureImage3DMultisample(GLuint texture,
    #      GLenum target, GLenum bindingTarget, GLsizei samples, GLint
    #      internalFormat, GLsizei width, GLsizei height, GLsizei depth,
    #      GLboolean fixedSampleLocations)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper27glTextureImage3DMultisampleEjjjii'
        'iiih',
        texture, target, bindingTarget, samples, internalFormat, width,
        height, depth, fixedSampleLocations,
    )

  @overload(int, int, int, int, int, int, int, int)
  def glTextureImage2DMultisample(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      samples: int,
      internalFormat: int,
      width: int,
      height: int,
      fixedSampleLocations: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTextureImage2DMultisample(GLuint
    texture, GLenum target, GLenum bindingTarget, GLsizei samples, GLint
    internalFormat, GLsizei width, GLsizei height, GLboolean
    fixedSampleLocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    samples : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    fixedSampleLocations : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::glTextureImage2DMultisample(GLuint texture,
    #      GLenum target, GLenum bindingTarget, GLsizei samples, GLint
    #      internalFormat, GLsizei width, GLsizei height, GLboolean
    #      fixedSampleLocations)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper27glTextureImage2DMultisampleEjjjii'
        'iih',
        texture, target, bindingTarget, samples, internalFormat, width,
        height, fixedSampleLocations,
    )

  @overload(int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, NoneType)
  @overload(
      int, int, int, int, int, int, int, int, int,
      QOpenGLPixelTransferOptions,
  )
  @overload(int, int, int, int, int, int, int, int, int, NoneType)
  @overload(
      int, int, int, int, int, int, int, int, NoneType,
      QOpenGLPixelTransferOptions,
  )
  @overload(int, int, int, int, int, int, int, int, NoneType, NoneType)
  def glCompressedTextureSubImage1D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      level: int,
      xoffset: int,
      width: int,
      format: int,
      imageSize: int,
      bits: Optional[int],
      options: Optional[QOpenGLPixelTransferOptions] = None,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLTextureHelper::glCompressedTextureSubImage1D(GLuint texture,
    GLenum target, GLenum bindingTarget, GLint level, GLint xoffset, GLsizei
    width, GLenum format, GLsizei imageSize, const GLvoid *bits, const
    QOpenGLPixelTransferOptions *const options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    level : int
      Passed on as it is.

    xoffset : int
      Passed on as it is.

    width : int
      Passed on as it is.

    format : int
      Passed on as it is.

    imageSize : int
      Passed on as it is.

    bits : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.

    options : Optional[QOpenGLPixelTransferOptions]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QOpenGLTextureHelper::glCompressedTextureSubImage1D(GLuint
    #      texture, GLenum target, GLenum bindingTarget, GLint level, GLint
    #      xoffset, GLsizei width, GLenum format, GLsizei imageSize, const
    #      GLvoid *bits, const QOpenGLPixelTransferOptions *const options)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper29glCompressedTextureSubImage1DEjjj'
        'iiijiPKvPK27QOpenGLPixelTransferOptions',
        texture, target, bindingTarget, level, xoffset, width, format,
        imageSize, bits, self._addressOf(options),
    )

  @overload(int, int, int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, int, int, NoneType)
  @overload(
      int, int, int, int, int, int, int, int, int, int, int,
      QOpenGLPixelTransferOptions,
  )
  @overload(int, int, int, int, int, int, int, int, int, int, int, NoneType)
  @overload(
      int, int, int, int, int, int, int, int, int, int, NoneType,
      QOpenGLPixelTransferOptions,
  )
  @overload(
      int, int, int, int, int, int, int, int, int, int, NoneType, NoneType,
  )
  def glCompressedTextureSubImage2D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      level: int,
      xoffset: int,
      yoffset: int,
      width: int,
      height: int,
      format: int,
      imageSize: int,
      bits: Optional[int],
      options: Optional[QOpenGLPixelTransferOptions] = None,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLTextureHelper::glCompressedTextureSubImage2D(GLuint texture,
    GLenum target, GLenum bindingTarget, GLint level, GLint xoffset, GLint
    yoffset, GLsizei width, GLsizei height, GLenum format, GLsizei imageSize,
    const GLvoid *bits, const QOpenGLPixelTransferOptions *const options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    level : int
      Passed on as it is.

    xoffset : int
      Passed on as it is.

    yoffset : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    format : int
      Passed on as it is.

    imageSize : int
      Passed on as it is.

    bits : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.

    options : Optional[QOpenGLPixelTransferOptions]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QOpenGLTextureHelper::glCompressedTextureSubImage2D(GLuint
    #      texture, GLenum target, GLenum bindingTarget, GLint level, GLint
    #      xoffset, GLint yoffset, GLsizei width, GLsizei height, GLenum
    #      format, GLsizei imageSize, const GLvoid *bits, const
    #      QOpenGLPixelTransferOptions *const options)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper29glCompressedTextureSubImage2DEjjj'
        'iiiiijiPKvPK27QOpenGLPixelTransferOptions',
        texture, target, bindingTarget, level, xoffset, yoffset, width,
        height, format, imageSize, bits, self._addressOf(options),
    )

  @overload(int, int, int, int, int, int, int, int, int, int, int, int, int)
  @overload(
      int, int, int, int, int, int, int, int, int, int, int, int, NoneType,
  )
  @overload(
      int, int, int, int, int, int, int, int, int, int, int, int, int,
      QOpenGLPixelTransferOptions,
  )
  @overload(
      int, int, int, int, int, int, int, int, int, int, int, int, int,
      NoneType,
  )
  @overload(
      int, int, int, int, int, int, int, int, int, int, int, int, NoneType,
      QOpenGLPixelTransferOptions,
  )
  @overload(
      int, int, int, int, int, int, int, int, int, int, int, int, NoneType,
      NoneType,
  )
  def glCompressedTextureSubImage3D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      level: int,
      xoffset: int,
      yoffset: int,
      zoffset: int,
      width: int,
      height: int,
      depth: int,
      format: int,
      imageSize: int,
      bits: Optional[int],
      options: Optional[QOpenGLPixelTransferOptions] = None,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLTextureHelper::glCompressedTextureSubImage3D(GLuint texture,
    GLenum target, GLenum bindingTarget, GLint level, GLint xoffset, GLint
    yoffset, GLint zoffset, GLsizei width, GLsizei height, GLsizei depth,
    GLenum format, GLsizei imageSize, const GLvoid *bits, const
    QOpenGLPixelTransferOptions *const options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    level : int
      Passed on as it is.

    xoffset : int
      Passed on as it is.

    yoffset : int
      Passed on as it is.

    zoffset : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.

    format : int
      Passed on as it is.

    imageSize : int
      Passed on as it is.

    bits : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.

    options : Optional[QOpenGLPixelTransferOptions]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QOpenGLTextureHelper::glCompressedTextureSubImage3D(GLuint
    #      texture, GLenum target, GLenum bindingTarget, GLint level, GLint
    #      xoffset, GLint yoffset, GLint zoffset, GLsizei width, GLsizei
    #      height, GLsizei depth, GLenum format, GLsizei imageSize, const
    #      GLvoid *bits, const QOpenGLPixelTransferOptions *const options)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper29glCompressedTextureSubImage3DEjjj'
        'iiiiiiijiPKvPK27QOpenGLPixelTransferOptions',
        texture, target, bindingTarget, level, xoffset, yoffset, zoffset,
        width, height, depth, format, imageSize, bits,
        self._addressOf(options),
    )

  @overload(int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, NoneType)
  @overload(
      int, int, int, int, int, int, int, int, int,
      QOpenGLPixelTransferOptions,
  )
  @overload(int, int, int, int, int, int, int, int, int, NoneType)
  @overload(
      int, int, int, int, int, int, int, int, NoneType,
      QOpenGLPixelTransferOptions,
  )
  @overload(int, int, int, int, int, int, int, int, NoneType, NoneType)
  def glCompressedTextureImage1D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      level: int,
      internalFormat: int,
      width: int,
      border: int,
      imageSize: int,
      bits: Optional[int],
      options: Optional[QOpenGLPixelTransferOptions] = None,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glCompressedTextureImage1D(GLuint
    texture, GLenum target, GLenum bindingTarget, GLint level, GLenum
    internalFormat, GLsizei width, GLint border, GLsizei imageSize, const
    GLvoid *bits, const QOpenGLPixelTransferOptions *const options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    level : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    border : int
      Passed on as it is.

    imageSize : int
      Passed on as it is.

    bits : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.

    options : Optional[QOpenGLPixelTransferOptions]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QOpenGLTextureHelper::glCompressedTextureImage1D(GLuint texture,
    #      GLenum target, GLenum bindingTarget, GLint level, GLenum
    #      internalFormat, GLsizei width, GLint border, GLsizei imageSize,
    #      const GLvoid *bits, const QOpenGLPixelTransferOptions *const
    #      options)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper26glCompressedTextureImage1DEjjjiji'
        'iiPKvPK27QOpenGLPixelTransferOptions',
        texture, target, bindingTarget, level, internalFormat, width, border,
        imageSize, bits, self._addressOf(options),
    )

  @overload(int, int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, int, NoneType)
  @overload(
      int, int, int, int, int, int, int, int, int, int,
      QOpenGLPixelTransferOptions,
  )
  @overload(int, int, int, int, int, int, int, int, int, int, NoneType)
  @overload(
      int, int, int, int, int, int, int, int, int, NoneType,
      QOpenGLPixelTransferOptions,
  )
  @overload(int, int, int, int, int, int, int, int, int, NoneType, NoneType)
  def glCompressedTextureImage2D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      level: int,
      internalFormat: int,
      width: int,
      height: int,
      border: int,
      imageSize: int,
      bits: Optional[int],
      options: Optional[QOpenGLPixelTransferOptions] = None,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glCompressedTextureImage2D(GLuint
    texture, GLenum target, GLenum bindingTarget, GLint level, GLenum
    internalFormat, GLsizei width, GLsizei height, GLint border, GLsizei
    imageSize, const GLvoid *bits, const QOpenGLPixelTransferOptions *const
    options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    level : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    border : int
      Passed on as it is.

    imageSize : int
      Passed on as it is.

    bits : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.

    options : Optional[QOpenGLPixelTransferOptions]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QOpenGLTextureHelper::glCompressedTextureImage2D(GLuint texture,
    #      GLenum target, GLenum bindingTarget, GLint level, GLenum
    #      internalFormat, GLsizei width, GLsizei height, GLint border,
    #      GLsizei imageSize, const GLvoid *bits, const
    #      QOpenGLPixelTransferOptions *const options)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper26glCompressedTextureImage2DEjjjiji'
        'iiiPKvPK27QOpenGLPixelTransferOptions',
        texture, target, bindingTarget, level, internalFormat, width, height,
        border, imageSize, bits, self._addressOf(options),
    )

  @overload(int, int, int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, int, int, NoneType)
  @overload(
      int, int, int, int, int, int, int, int, int, int, int,
      QOpenGLPixelTransferOptions,
  )
  @overload(int, int, int, int, int, int, int, int, int, int, int, NoneType)
  @overload(
      int, int, int, int, int, int, int, int, int, int, NoneType,
      QOpenGLPixelTransferOptions,
  )
  @overload(
      int, int, int, int, int, int, int, int, int, int, NoneType, NoneType,
  )
  def glCompressedTextureImage3D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      level: int,
      internalFormat: int,
      width: int,
      height: int,
      depth: int,
      border: int,
      imageSize: int,
      bits: Optional[int],
      options: Optional[QOpenGLPixelTransferOptions] = None,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glCompressedTextureImage3D(GLuint
    texture, GLenum target, GLenum bindingTarget, GLint level, GLenum
    internalFormat, GLsizei width, GLsizei height, GLsizei depth, GLint
    border, GLsizei imageSize, const GLvoid *bits, const
    QOpenGLPixelTransferOptions *const options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    level : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.

    border : int
      Passed on as it is.

    imageSize : int
      Passed on as it is.

    bits : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.

    options : Optional[QOpenGLPixelTransferOptions]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QOpenGLTextureHelper::glCompressedTextureImage3D(GLuint texture,
    #      GLenum target, GLenum bindingTarget, GLint level, GLenum
    #      internalFormat, GLsizei width, GLsizei height, GLsizei depth,
    #      GLint border, GLsizei imageSize, const GLvoid *bits, const
    #      QOpenGLPixelTransferOptions *const options)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper26glCompressedTextureImage3DEjjjiji'
        'iiiiPKvPK27QOpenGLPixelTransferOptions',
        texture, target, bindingTarget, level, internalFormat, width, height,
        depth, border, imageSize, bits, self._addressOf(options),
    )

  @overload(int, int, int, int, int)
  def dsa_TextureParameteri(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      pname: int,
      param: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::dsa_TextureParameteri(GLuint
    texture, GLenum target, GLenum bindingTarget, GLenum pname, GLint
    param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#dsa_TextureParameteri

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::dsa_TextureParameteri(GLuint texture,
    #      GLenum target, GLenum bindingTarget, GLenum pname, GLint param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper21dsa_TextureParameteriEjjjji',
        texture, target, bindingTarget, pname, param,
    )

  @overload(int, int, int, int, object)
  def dsa_TextureParameteriv(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::dsa_TextureParameteriv(GLuint
    texture, GLenum target, GLenum bindingTarget, GLenum pname, const GLint
    *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#dsa_TextureParameteriv

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLTextureHelper::dsa_TextureParameteriv(GLuint texture,
    #      GLenum target, GLenum bindingTarget, GLenum pname, const GLint
    #      *params)
    params = self._memoryOf(params, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper22dsa_TextureParameterivEjjjjPKi',
        texture, target, bindingTarget, pname, params[0],
    )

  @overload(int, int, int, int, float)
  def dsa_TextureParameterf(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      pname: int,
      param: float,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::dsa_TextureParameterf(GLuint
    texture, GLenum target, GLenum bindingTarget, GLenum pname, GLfloat
    param)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#dsa_TextureParameterf

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    param : float
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::dsa_TextureParameterf(GLuint texture,
    #      GLenum target, GLenum bindingTarget, GLenum pname, GLfloat param)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper21dsa_TextureParameterfEjjjjf',
        texture, target, bindingTarget, pname, param,
    )

  @overload(int, int, int, int, object)
  def dsa_TextureParameterfv(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      pname: int,
      params: object,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::dsa_TextureParameterfv(GLuint
    texture, GLenum target, GLenum bindingTarget, GLenum pname, const GLfloat
    *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#dsa_TextureParameterfv

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLTextureHelper::dsa_TextureParameterfv(GLuint texture,
    #      GLenum target, GLenum bindingTarget, GLenum pname, const GLfloat
    #      *params)
    params = self._memoryOf(params, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper22dsa_TextureParameterfvEjjjjPKf',
        texture, target, bindingTarget, pname, params[0],
    )

  @overload(int, int, int)
  def dsa_GenerateTextureMipmap(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::dsa_GenerateTextureMipmap(GLuint
    texture, GLenum target, GLenum bindingTarget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::dsa_GenerateTextureMipmap(GLuint texture,
    #      GLenum target, GLenum bindingTarget)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper25dsa_GenerateTextureMipmapEjjj',
        texture, target, bindingTarget,
    )

  @overload(int, int, int, int, int, int, int, int)
  def dsa_TextureStorage3D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      levels: int,
      internalFormat: int,
      width: int,
      height: int,
      depth: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::dsa_TextureStorage3D(GLuint
    texture, GLenum target, GLenum bindingTarget, GLsizei levels, GLenum
    internalFormat, GLsizei width, GLsizei height, GLsizei depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#dsa_TextureStorage3D

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    levels : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::dsa_TextureStorage3D(GLuint texture, GLenum
    #      target, GLenum bindingTarget, GLsizei levels, GLenum
    #      internalFormat, GLsizei width, GLsizei height, GLsizei depth)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper20dsa_TextureStorage3DEjjjijiii',
        texture, target, bindingTarget, levels, internalFormat, width,
        height, depth,
    )

  @overload(int, int, int, int, int, int, int)
  def dsa_TextureStorage2D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      levels: int,
      internalFormat: int,
      width: int,
      height: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::dsa_TextureStorage2D(GLuint
    texture, GLenum target, GLenum bindingTarget, GLsizei levels, GLenum
    internalFormat, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#dsa_TextureStorage2D

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    levels : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::dsa_TextureStorage2D(GLuint texture, GLenum
    #      target, GLenum bindingTarget, GLsizei levels, GLenum
    #      internalFormat, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper20dsa_TextureStorage2DEjjjijii',
        texture, target, bindingTarget, levels, internalFormat, width,
        height,
    )

  @overload(int, int, int, int, int, int)
  def dsa_TextureStorage1D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      levels: int,
      internalFormat: int,
      width: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::dsa_TextureStorage1D(GLuint
    texture, GLenum target, GLenum bindingTarget, GLsizei levels, GLenum
    internalFormat, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#dsa_TextureStorage1D

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    levels : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::dsa_TextureStorage1D(GLuint texture, GLenum
    #      target, GLenum bindingTarget, GLsizei levels, GLenum
    #      internalFormat, GLsizei width)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper20dsa_TextureStorage1DEjjjiji',
        texture, target, bindingTarget, levels, internalFormat, width,
    )

  @overload(int, int, int, int, int, int, int, int, int)
  def dsa_TextureStorage3DMultisample(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      samples: int,
      internalFormat: int,
      width: int,
      height: int,
      depth: int,
      fixedSampleLocations: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLTextureHelper::dsa_TextureStorage3DMultisample(GLuint texture,
    GLenum target, GLenum bindingTarget, GLsizei samples, GLenum
    internalFormat, GLsizei width, GLsizei height, GLsizei depth, GLboolean
    fixedSampleLocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    samples : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.

    fixedSampleLocations : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::dsa_TextureStorage3DMultisample(GLuint
    #      texture, GLenum target, GLenum bindingTarget, GLsizei samples,
    #      GLenum internalFormat, GLsizei width, GLsizei height, GLsizei
    #      depth, GLboolean fixedSampleLocations)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper31dsa_TextureStorage3DMultisampleEj'
        'jjijiiih',
        texture, target, bindingTarget, samples, internalFormat, width,
        height, depth, fixedSampleLocations,
    )

  @overload(int, int, int, int, int, int, int, int)
  def dsa_TextureStorage2DMultisample(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      samples: int,
      internalFormat: int,
      width: int,
      height: int,
      fixedSampleLocations: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLTextureHelper::dsa_TextureStorage2DMultisample(GLuint texture,
    GLenum target, GLenum bindingTarget, GLsizei samples, GLenum
    internalFormat, GLsizei width, GLsizei height, GLboolean
    fixedSampleLocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    samples : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    fixedSampleLocations : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::dsa_TextureStorage2DMultisample(GLuint
    #      texture, GLenum target, GLenum bindingTarget, GLsizei samples,
    #      GLenum internalFormat, GLsizei width, GLsizei height, GLboolean
    #      fixedSampleLocations)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper31dsa_TextureStorage2DMultisampleEj'
        'jjijiih',
        texture, target, bindingTarget, samples, internalFormat, width,
        height, fixedSampleLocations,
    )

  @overload(int, int, int, int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, int, int, int, NoneType)
  def dsa_TextureImage3D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      level: int,
      internalFormat: int,
      width: int,
      height: int,
      depth: int,
      border: int,
      format: int,
      type: int,
      pixels: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::dsa_TextureImage3D(GLuint texture,
    GLenum target, GLenum bindingTarget, GLint level, GLenum internalFormat,
    GLsizei width, GLsizei height, GLsizei depth, GLint border, GLenum
    format, GLenum type, const GLvoid *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#dsa_TextureImage3D

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    level : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.

    border : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    pixels : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLTextureHelper::dsa_TextureImage3D(GLuint texture, GLenum
    #      target, GLenum bindingTarget, GLint level, GLenum internalFormat,
    #      GLsizei width, GLsizei height, GLsizei depth, GLint border, GLenum
    #      format, GLenum type, const GLvoid *pixels)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper18dsa_TextureImage3DEjjjijiiiijjPKv',
        texture, target, bindingTarget, level, internalFormat, width, height,
        depth, border, format, type, pixels,
    )

  @overload(int, int, int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, int, int, NoneType)
  def dsa_TextureImage2D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      level: int,
      internalFormat: int,
      width: int,
      height: int,
      border: int,
      format: int,
      type: int,
      pixels: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::dsa_TextureImage2D(GLuint texture,
    GLenum target, GLenum bindingTarget, GLint level, GLenum internalFormat,
    GLsizei width, GLsizei height, GLint border, GLenum format, GLenum type,
    const GLvoid *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#dsa_TextureImage2D

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    level : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    border : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    pixels : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLTextureHelper::dsa_TextureImage2D(GLuint texture, GLenum
    #      target, GLenum bindingTarget, GLint level, GLenum internalFormat,
    #      GLsizei width, GLsizei height, GLint border, GLenum format, GLenum
    #      type, const GLvoid *pixels)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper18dsa_TextureImage2DEjjjijiiijjPKv',
        texture, target, bindingTarget, level, internalFormat, width, height,
        border, format, type, pixels,
    )

  @overload(int, int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, int, NoneType)
  def dsa_TextureImage1D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      level: int,
      internalFormat: int,
      width: int,
      border: int,
      format: int,
      type: int,
      pixels: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::dsa_TextureImage1D(GLuint texture,
    GLenum target, GLenum bindingTarget, GLint level, GLenum internalFormat,
    GLsizei width, GLint border, GLenum format, GLenum type, const GLvoid
    *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#dsa_TextureImage1D

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    level : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    border : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    pixels : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLTextureHelper::dsa_TextureImage1D(GLuint texture, GLenum
    #      target, GLenum bindingTarget, GLint level, GLenum internalFormat,
    #      GLsizei width, GLint border, GLenum format, GLenum type, const
    #      GLvoid *pixels)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper18dsa_TextureImage1DEjjjijiijjPKv',
        texture, target, bindingTarget, level, internalFormat, width, border,
        format, type, pixels,
    )

  @overload(int, int, int, int, int, int, int, int, int, int, int, int, int)
  @overload(
      int, int, int, int, int, int, int, int, int, int, int, int, NoneType,
  )
  def dsa_TextureSubImage3D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      level: int,
      xoffset: int,
      yoffset: int,
      zoffset: int,
      width: int,
      height: int,
      depth: int,
      format: int,
      type: int,
      pixels: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::dsa_TextureSubImage3D(GLuint
    texture, GLenum target, GLenum bindingTarget, GLint level, GLint xoffset,
    GLint yoffset, GLint zoffset, GLsizei width, GLsizei height, GLsizei
    depth, GLenum format, GLenum type, const GLvoid *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#dsa_TextureSubImage3D

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    level : int
      Passed on as it is.

    xoffset : int
      Passed on as it is.

    yoffset : int
      Passed on as it is.

    zoffset : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    pixels : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLTextureHelper::dsa_TextureSubImage3D(GLuint texture,
    #      GLenum target, GLenum bindingTarget, GLint level, GLint xoffset,
    #      GLint yoffset, GLint zoffset, GLsizei width, GLsizei height,
    #      GLsizei depth, GLenum format, GLenum type, const GLvoid *pixels)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper21dsa_TextureSubImage3DEjjjiiiiiiij'
        'jPKv',
        texture, target, bindingTarget, level, xoffset, yoffset, zoffset,
        width, height, depth, format, type, pixels,
    )

  @overload(int, int, int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, int, int, NoneType)
  def dsa_TextureSubImage2D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      level: int,
      xoffset: int,
      yoffset: int,
      width: int,
      height: int,
      format: int,
      type: int,
      pixels: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::dsa_TextureSubImage2D(GLuint
    texture, GLenum target, GLenum bindingTarget, GLint level, GLint xoffset,
    GLint yoffset, GLsizei width, GLsizei height, GLenum format, GLenum type,
    const GLvoid *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#dsa_TextureSubImage2D

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    level : int
      Passed on as it is.

    xoffset : int
      Passed on as it is.

    yoffset : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    pixels : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLTextureHelper::dsa_TextureSubImage2D(GLuint texture,
    #      GLenum target, GLenum bindingTarget, GLint level, GLint xoffset,
    #      GLint yoffset, GLsizei width, GLsizei height, GLenum format,
    #      GLenum type, const GLvoid *pixels)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper21dsa_TextureSubImage2DEjjjiiiiijjP'
        'Kv',
        texture, target, bindingTarget, level, xoffset, yoffset, width,
        height, format, type, pixels,
    )

  @overload(int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, NoneType)
  def dsa_TextureSubImage1D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      level: int,
      xoffset: int,
      width: int,
      format: int,
      type: int,
      pixels: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::dsa_TextureSubImage1D(GLuint
    texture, GLenum target, GLenum bindingTarget, GLint level, GLint xoffset,
    GLsizei width, GLenum format, GLenum type, const GLvoid *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#dsa_TextureSubImage1D

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    level : int
      Passed on as it is.

    xoffset : int
      Passed on as it is.

    width : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    pixels : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLTextureHelper::dsa_TextureSubImage1D(GLuint texture,
    #      GLenum target, GLenum bindingTarget, GLint level, GLint xoffset,
    #      GLsizei width, GLenum format, GLenum type, const GLvoid *pixels)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper21dsa_TextureSubImage1DEjjjiiijjPKv',
        texture, target, bindingTarget, level, xoffset, width, format, type,
        pixels,
    )

  @overload(int, int, int, int, int, int, int, int, int)
  def dsa_TextureImage3DMultisample(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      samples: int,
      internalFormat: int,
      width: int,
      height: int,
      depth: int,
      fixedSampleLocations: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLTextureHelper::dsa_TextureImage3DMultisample(GLuint texture,
    GLenum target, GLenum bindingTarget, GLsizei samples, GLint
    internalFormat, GLsizei width, GLsizei height, GLsizei depth, GLboolean
    fixedSampleLocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    samples : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.

    fixedSampleLocations : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::dsa_TextureImage3DMultisample(GLuint
    #      texture, GLenum target, GLenum bindingTarget, GLsizei samples,
    #      GLint internalFormat, GLsizei width, GLsizei height, GLsizei
    #      depth, GLboolean fixedSampleLocations)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper29dsa_TextureImage3DMultisampleEjjj'
        'iiiiih',
        texture, target, bindingTarget, samples, internalFormat, width,
        height, depth, fixedSampleLocations,
    )

  @overload(int, int, int, int, int, int, int, int)
  def dsa_TextureImage2DMultisample(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      samples: int,
      internalFormat: int,
      width: int,
      height: int,
      fixedSampleLocations: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLTextureHelper::dsa_TextureImage2DMultisample(GLuint texture,
    GLenum target, GLenum bindingTarget, GLsizei samples, GLint
    internalFormat, GLsizei width, GLsizei height, GLboolean
    fixedSampleLocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    samples : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    fixedSampleLocations : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::dsa_TextureImage2DMultisample(GLuint
    #      texture, GLenum target, GLenum bindingTarget, GLsizei samples,
    #      GLint internalFormat, GLsizei width, GLsizei height, GLboolean
    #      fixedSampleLocations)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper29dsa_TextureImage2DMultisampleEjjj'
        'iiiih',
        texture, target, bindingTarget, samples, internalFormat, width,
        height, fixedSampleLocations,
    )

  @overload(int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, NoneType)
  def dsa_CompressedTextureSubImage1D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      level: int,
      xoffset: int,
      width: int,
      format: int,
      imageSize: int,
      bits: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLTextureHelper::dsa_CompressedTextureSubImage1D(GLuint texture,
    GLenum target, GLenum bindingTarget, GLint level, GLint xoffset, GLsizei
    width, GLenum format, GLsizei imageSize, const GLvoid *bits)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    level : int
      Passed on as it is.

    xoffset : int
      Passed on as it is.

    width : int
      Passed on as it is.

    format : int
      Passed on as it is.

    imageSize : int
      Passed on as it is.

    bits : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLTextureHelper::dsa_CompressedTextureSubImage1D(GLuint
    #      texture, GLenum target, GLenum bindingTarget, GLint level, GLint
    #      xoffset, GLsizei width, GLenum format, GLsizei imageSize, const
    #      GLvoid *bits)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper31dsa_CompressedTextureSubImage1DEj'
        'jjiiijiPKv',
        texture, target, bindingTarget, level, xoffset, width, format,
        imageSize, bits,
    )

  @overload(int, int, int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, int, int, NoneType)
  def dsa_CompressedTextureSubImage2D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      level: int,
      xoffset: int,
      yoffset: int,
      width: int,
      height: int,
      format: int,
      imageSize: int,
      bits: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLTextureHelper::dsa_CompressedTextureSubImage2D(GLuint texture,
    GLenum target, GLenum bindingTarget, GLint level, GLint xoffset, GLint
    yoffset, GLsizei width, GLsizei height, GLenum format, GLsizei imageSize,
    const GLvoid *bits)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    level : int
      Passed on as it is.

    xoffset : int
      Passed on as it is.

    yoffset : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    format : int
      Passed on as it is.

    imageSize : int
      Passed on as it is.

    bits : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLTextureHelper::dsa_CompressedTextureSubImage2D(GLuint
    #      texture, GLenum target, GLenum bindingTarget, GLint level, GLint
    #      xoffset, GLint yoffset, GLsizei width, GLsizei height, GLenum
    #      format, GLsizei imageSize, const GLvoid *bits)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper31dsa_CompressedTextureSubImage2DEj'
        'jjiiiiijiPKv',
        texture, target, bindingTarget, level, xoffset, yoffset, width,
        height, format, imageSize, bits,
    )

  @overload(int, int, int, int, int, int, int, int, int, int, int, int, int)
  @overload(
      int, int, int, int, int, int, int, int, int, int, int, int, NoneType,
  )
  def dsa_CompressedTextureSubImage3D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      level: int,
      xoffset: int,
      yoffset: int,
      zoffset: int,
      width: int,
      height: int,
      depth: int,
      format: int,
      imageSize: int,
      bits: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLTextureHelper::dsa_CompressedTextureSubImage3D(GLuint texture,
    GLenum target, GLenum bindingTarget, GLint level, GLint xoffset, GLint
    yoffset, GLint zoffset, GLsizei width, GLsizei height, GLsizei depth,
    GLenum format, GLsizei imageSize, const GLvoid *bits)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    level : int
      Passed on as it is.

    xoffset : int
      Passed on as it is.

    yoffset : int
      Passed on as it is.

    zoffset : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.

    format : int
      Passed on as it is.

    imageSize : int
      Passed on as it is.

    bits : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLTextureHelper::dsa_CompressedTextureSubImage3D(GLuint
    #      texture, GLenum target, GLenum bindingTarget, GLint level, GLint
    #      xoffset, GLint yoffset, GLint zoffset, GLsizei width, GLsizei
    #      height, GLsizei depth, GLenum format, GLsizei imageSize, const
    #      GLvoid *bits)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper31dsa_CompressedTextureSubImage3DEj'
        'jjiiiiiiijiPKv',
        texture, target, bindingTarget, level, xoffset, yoffset, zoffset,
        width, height, depth, format, imageSize, bits,
    )

  @overload(int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, NoneType)
  def dsa_CompressedTextureImage1D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      level: int,
      internalFormat: int,
      width: int,
      border: int,
      imageSize: int,
      bits: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLTextureHelper::dsa_CompressedTextureImage1D(GLuint texture, GLenum
    target, GLenum bindingTarget, GLint level, GLenum internalFormat, GLsizei
    width, GLint border, GLsizei imageSize, const GLvoid *bits)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    level : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    border : int
      Passed on as it is.

    imageSize : int
      Passed on as it is.

    bits : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLTextureHelper::dsa_CompressedTextureImage1D(GLuint
    #      texture, GLenum target, GLenum bindingTarget, GLint level, GLenum
    #      internalFormat, GLsizei width, GLint border, GLsizei imageSize,
    #      const GLvoid *bits)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper28dsa_CompressedTextureImage1DEjjji'
        'jiiiPKv',
        texture, target, bindingTarget, level, internalFormat, width, border,
        imageSize, bits,
    )

  @overload(int, int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, int, NoneType)
  def dsa_CompressedTextureImage2D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      level: int,
      internalFormat: int,
      width: int,
      height: int,
      border: int,
      imageSize: int,
      bits: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLTextureHelper::dsa_CompressedTextureImage2D(GLuint texture, GLenum
    target, GLenum bindingTarget, GLint level, GLenum internalFormat, GLsizei
    width, GLsizei height, GLint border, GLsizei imageSize, const GLvoid
    *bits)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    level : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    border : int
      Passed on as it is.

    imageSize : int
      Passed on as it is.

    bits : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLTextureHelper::dsa_CompressedTextureImage2D(GLuint
    #      texture, GLenum target, GLenum bindingTarget, GLint level, GLenum
    #      internalFormat, GLsizei width, GLsizei height, GLint border,
    #      GLsizei imageSize, const GLvoid *bits)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper28dsa_CompressedTextureImage2DEjjji'
        'jiiiiPKv',
        texture, target, bindingTarget, level, internalFormat, width, height,
        border, imageSize, bits,
    )

  @overload(int, int, int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, int, int, NoneType)
  def dsa_CompressedTextureImage3D(
      self,
      texture: int,
      target: int,
      bindingTarget: int,
      level: int,
      internalFormat: int,
      width: int,
      height: int,
      depth: int,
      border: int,
      imageSize: int,
      bits: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGLTextureHelper::dsa_CompressedTextureImage3D(GLuint texture, GLenum
    target, GLenum bindingTarget, GLint level, GLenum internalFormat, GLsizei
    width, GLsizei height, GLsizei depth, GLint border, GLsizei imageSize,
    const GLvoid *bits)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    bindingTarget : int
      Passed on as it is.

    level : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.

    border : int
      Passed on as it is.

    imageSize : int
      Passed on as it is.

    bits : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLTextureHelper::dsa_CompressedTextureImage3D(GLuint
    #      texture, GLenum target, GLenum bindingTarget, GLint level, GLenum
    #      internalFormat, GLsizei width, GLsizei height, GLsizei depth,
    #      GLint border, GLsizei imageSize, const GLvoid *bits)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper28dsa_CompressedTextureImage3DEjjji'
        'jiiiiiPKv',
        texture, target, bindingTarget, level, internalFormat, width, height,
        depth, border, imageSize, bits,
    )

  @overload(int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, NoneType)
  def glTexImage1D(
      self,
      target: int,
      level: int,
      internalFormat: int,
      width: int,
      border: int,
      format: int,
      type: int,
      pixels: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTexImage1D(GLenum target, GLint
    level, GLint internalFormat, GLsizei width, GLint border, GLenum format,
    GLenum type, const GLvoid *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glTexImage1D

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    border : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    pixels : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLTextureHelper::glTexImage1D(GLenum target, GLint level,
    #      GLint internalFormat, GLsizei width, GLint border, GLenum format,
    #      GLenum type, const GLvoid *pixels)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper12glTexImage1DEjiiiijjPKv',
        target, level, internalFormat, width, border, format, type, pixels,
    )

  @overload(int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, NoneType)
  def glTexSubImage1D(
      self,
      target: int,
      level: int,
      xoffset: int,
      width: int,
      format: int,
      type: int,
      pixels: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTexSubImage1D(GLenum target,
    GLint level, GLint xoffset, GLsizei width, GLenum format, GLenum type,
    const GLvoid *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glTexSubImage1D

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
      Passed on as it is.

    xoffset : int
      Passed on as it is.

    width : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    pixels : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLTextureHelper::glTexSubImage1D(GLenum target, GLint level,
    #      GLint xoffset, GLsizei width, GLenum format, GLenum type, const
    #      GLvoid *pixels)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper15glTexSubImage1DEjiiijjPKv',
        target, level, xoffset, width, format, type, pixels,
    )

  @overload(int, int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, int, NoneType)
  def glTexImage3D(
      self,
      target: int,
      level: int,
      internalFormat: int,
      width: int,
      height: int,
      depth: int,
      border: int,
      format: int,
      type: int,
      pixels: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTexImage3D(GLenum target, GLint
    level, GLint internalFormat, GLsizei width, GLsizei height, GLsizei
    depth, GLint border, GLenum format, GLenum type, const GLvoid *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glTexImage3D

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.

    border : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    pixels : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLTextureHelper::glTexImage3D(GLenum target, GLint level,
    #      GLint internalFormat, GLsizei width, GLsizei height, GLsizei
    #      depth, GLint border, GLenum format, GLenum type, const GLvoid
    #      *pixels)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper12glTexImage3DEjiiiiiijjPKv',
        target, level, internalFormat, width, height, depth, border, format,
        type, pixels,
    )

  @overload(int, int, int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, int, int, NoneType)
  def glTexSubImage3D(
      self,
      target: int,
      level: int,
      xoffset: int,
      yoffset: int,
      zoffset: int,
      width: int,
      height: int,
      depth: int,
      format: int,
      type: int,
      pixels: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTexSubImage3D(GLenum target,
    GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei width,
    GLsizei height, GLsizei depth, GLenum format, GLenum type, const GLvoid
    *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glTexSubImage3D

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
      Passed on as it is.

    xoffset : int
      Passed on as it is.

    yoffset : int
      Passed on as it is.

    zoffset : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.

    format : int
      Passed on as it is.

    type : int
      Passed on as it is.

    pixels : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLTextureHelper::glTexSubImage3D(GLenum target, GLint level,
    #      GLint xoffset, GLint yoffset, GLint zoffset, GLsizei width,
    #      GLsizei height, GLsizei depth, GLenum format, GLenum type, const
    #      GLvoid *pixels)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper15glTexSubImage3DEjiiiiiiijjPKv',
        target, level, xoffset, yoffset, zoffset, width, height, depth,
        format, type, pixels,
    )

  @overload(int, int, int)
  @overload(int, int, NoneType)
  def glGetCompressedTexImage(
      self,
      target: int,
      level: int,
      img: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glGetCompressedTexImage(GLenum
    target, GLint level, GLvoid *img)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glGetCompressedTexImage

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
      Passed on as it is.

    img : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLTextureHelper::glGetCompressedTexImage(GLenum target,
    #      GLint level, GLvoid *img)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper23glGetCompressedTexImageEjiPv',
        target, level, img,
    )

  @overload(int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, NoneType)
  def glCompressedTexSubImage1D(
      self,
      target: int,
      level: int,
      xoffset: int,
      width: int,
      format: int,
      imageSize: int,
      data: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glCompressedTexSubImage1D(GLenum
    target, GLint level, GLint xoffset, GLsizei width, GLenum format, GLsizei
    imageSize, const GLvoid *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
      Passed on as it is.

    xoffset : int
      Passed on as it is.

    width : int
      Passed on as it is.

    format : int
      Passed on as it is.

    imageSize : int
      Passed on as it is.

    data : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLTextureHelper::glCompressedTexSubImage1D(GLenum target,
    #      GLint level, GLint xoffset, GLsizei width, GLenum format, GLsizei
    #      imageSize, const GLvoid *data)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper25glCompressedTexSubImage1DEjiiijiP'
        'Kv',
        target, level, xoffset, width, format, imageSize, data,
    )

  @overload(int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, NoneType)
  def glCompressedTexSubImage2D(
      self,
      target: int,
      level: int,
      xoffset: int,
      yoffset: int,
      width: int,
      height: int,
      format: int,
      imageSize: int,
      data: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glCompressedTexSubImage2D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei
    height, GLenum format, GLsizei imageSize, const GLvoid *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
      Passed on as it is.

    xoffset : int
      Passed on as it is.

    yoffset : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    format : int
      Passed on as it is.

    imageSize : int
      Passed on as it is.

    data : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLTextureHelper::glCompressedTexSubImage2D(GLenum target,
    #      GLint level, GLint xoffset, GLint yoffset, GLsizei width, GLsizei
    #      height, GLenum format, GLsizei imageSize, const GLvoid *data)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper25glCompressedTexSubImage2DEjiiiiij'
        'iPKv',
        target, level, xoffset, yoffset, width, height, format, imageSize,
        data,
    )

  @overload(int, int, int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, int, int, NoneType)
  def glCompressedTexSubImage3D(
      self,
      target: int,
      level: int,
      xoffset: int,
      yoffset: int,
      zoffset: int,
      width: int,
      height: int,
      depth: int,
      format: int,
      imageSize: int,
      data: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glCompressedTexSubImage3D(GLenum
    target, GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei
    width, GLsizei height, GLsizei depth, GLenum format, GLsizei imageSize,
    const GLvoid *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
      Passed on as it is.

    xoffset : int
      Passed on as it is.

    yoffset : int
      Passed on as it is.

    zoffset : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.

    format : int
      Passed on as it is.

    imageSize : int
      Passed on as it is.

    data : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLTextureHelper::glCompressedTexSubImage3D(GLenum target,
    #      GLint level, GLint xoffset, GLint yoffset, GLint zoffset, GLsizei
    #      width, GLsizei height, GLsizei depth, GLenum format, GLsizei
    #      imageSize, const GLvoid *data)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper25glCompressedTexSubImage3DEjiiiiii'
        'ijiPKv',
        target, level, xoffset, yoffset, zoffset, width, height, depth,
        format, imageSize, data,
    )

  @overload(int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, NoneType)
  def glCompressedTexImage1D(
      self,
      target: int,
      level: int,
      internalFormat: int,
      width: int,
      border: int,
      imageSize: int,
      data: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glCompressedTexImage1D(GLenum
    target, GLint level, GLenum internalFormat, GLsizei width, GLint border,
    GLsizei imageSize, const GLvoid *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glCompressedTexImage1D

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    border : int
      Passed on as it is.

    imageSize : int
      Passed on as it is.

    data : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLTextureHelper::glCompressedTexImage1D(GLenum target, GLint
    #      level, GLenum internalFormat, GLsizei width, GLint border, GLsizei
    #      imageSize, const GLvoid *data)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper22glCompressedTexImage1DEjijiiiPKv',
        target, level, internalFormat, width, border, imageSize, data,
    )

  @overload(int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, NoneType)
  def glCompressedTexImage2D(
      self,
      target: int,
      level: int,
      internalFormat: int,
      width: int,
      height: int,
      border: int,
      imageSize: int,
      data: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glCompressedTexImage2D(GLenum
    target, GLint level, GLenum internalFormat, GLsizei width, GLsizei
    height, GLint border, GLsizei imageSize, const GLvoid *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glCompressedTexImage2D

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    border : int
      Passed on as it is.

    imageSize : int
      Passed on as it is.

    data : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLTextureHelper::glCompressedTexImage2D(GLenum target, GLint
    #      level, GLenum internalFormat, GLsizei width, GLsizei height, GLint
    #      border, GLsizei imageSize, const GLvoid *data)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper22glCompressedTexImage2DEjijiiiiPKv',
        target, level, internalFormat, width, height, border, imageSize,
        data,
    )

  @overload(int, int, int, int, int, int, int, int, int)
  @overload(int, int, int, int, int, int, int, int, NoneType)
  def glCompressedTexImage3D(
      self,
      target: int,
      level: int,
      internalFormat: int,
      width: int,
      height: int,
      depth: int,
      border: int,
      imageSize: int,
      data: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glCompressedTexImage3D(GLenum
    target, GLint level, GLenum internalFormat, GLsizei width, GLsizei
    height, GLsizei depth, GLint border, GLsizei imageSize, const GLvoid
    *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glCompressedTexImage3D

    Parameters
    ----------

    target : int
      Passed on as it is.

    level : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.

    border : int
      Passed on as it is.

    imageSize : int
      Passed on as it is.

    data : Optional[int]
      The address of a 'GLvoid', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  void QOpenGLTextureHelper::glCompressedTexImage3D(GLenum target, GLint
    #      level, GLenum internalFormat, GLsizei width, GLsizei height,
    #      GLsizei depth, GLint border, GLsizei imageSize, const GLvoid
    #      *data)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper22glCompressedTexImage3DEjijiiiiiPK'
        'v',
        target, level, internalFormat, width, height, depth, border,
        imageSize, data,
    )

  @overload(int)
  def glActiveTexture(self, texture: int) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glActiveTexture(GLenum texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glActiveTexture

    Parameters
    ----------

    texture : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::glActiveTexture(GLenum texture)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper15glActiveTextureEj', texture,
    )

  @overload(int)
  def glGenerateMipmap(self, target: int) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glGenerateMipmap(GLenum target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glGenerateMipmap

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::glGenerateMipmap(GLenum target)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper16glGenerateMipmapEj', target,
    )

  @overload(int, int, int, int, int, int, int)
  def glTexImage3DMultisample(
      self,
      target: int,
      samples: int,
      internalFormat: int,
      width: int,
      height: int,
      depth: int,
      fixedSampleLocations: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTexImage3DMultisample(GLenum
    target, GLsizei samples, GLint internalFormat, GLsizei width, GLsizei
    height, GLsizei depth, GLboolean fixedSampleLocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glTexImage3DMultisample

    Parameters
    ----------

    target : int
      Passed on as it is.

    samples : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.

    fixedSampleLocations : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::glTexImage3DMultisample(GLenum target,
    #      GLsizei samples, GLint internalFormat, GLsizei width, GLsizei
    #      height, GLsizei depth, GLboolean fixedSampleLocations)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper23glTexImage3DMultisampleEjiiiiih',
        target, samples, internalFormat, width, height, depth,
        fixedSampleLocations,
    )

  @overload(int, int, int, int, int, int)
  def glTexImage2DMultisample(
      self,
      target: int,
      samples: int,
      internalFormat: int,
      width: int,
      height: int,
      fixedSampleLocations: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTexImage2DMultisample(GLenum
    target, GLsizei samples, GLint internalFormat, GLsizei width, GLsizei
    height, GLboolean fixedSampleLocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glTexImage2DMultisample

    Parameters
    ----------

    target : int
      Passed on as it is.

    samples : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    fixedSampleLocations : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::glTexImage2DMultisample(GLenum target,
    #      GLsizei samples, GLint internalFormat, GLsizei width, GLsizei
    #      height, GLboolean fixedSampleLocations)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper23glTexImage2DMultisampleEjiiiih',
        target, samples, internalFormat, width, height, fixedSampleLocations,
    )

  @overload(int, int, int, int, int, int)
  def glTexStorage3D(
      self,
      target: int,
      levels: int,
      internalFormat: int,
      width: int,
      height: int,
      depth: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTexStorage3D(GLenum target,
    GLsizei levels, GLenum internalFormat, GLsizei width, GLsizei height,
    GLsizei depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glTexStorage3D

    Parameters
    ----------

    target : int
      Passed on as it is.

    levels : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::glTexStorage3D(GLenum target, GLsizei
    #      levels, GLenum internalFormat, GLsizei width, GLsizei height,
    #      GLsizei depth)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper14glTexStorage3DEjijiii',
        target, levels, internalFormat, width, height, depth,
    )

  @overload(int, int, int, int, int)
  def glTexStorage2D(
      self,
      target: int,
      levels: int,
      internalFormat: int,
      width: int,
      height: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTexStorage2D(GLenum target,
    GLsizei levels, GLenum internalFormat, GLsizei width, GLsizei height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glTexStorage2D

    Parameters
    ----------

    target : int
      Passed on as it is.

    levels : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::glTexStorage2D(GLenum target, GLsizei
    #      levels, GLenum internalFormat, GLsizei width, GLsizei height)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper14glTexStorage2DEjijii',
        target, levels, internalFormat, width, height,
    )

  @overload(int, int, int, int)
  def glTexStorage1D(
      self,
      target: int,
      levels: int,
      internalFormat: int,
      width: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTexStorage1D(GLenum target,
    GLsizei levels, GLenum internalFormat, GLsizei width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glTexStorage1D

    Parameters
    ----------

    target : int
      Passed on as it is.

    levels : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::glTexStorage1D(GLenum target, GLsizei
    #      levels, GLenum internalFormat, GLsizei width)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper14glTexStorage1DEjiji',
        target, levels, internalFormat, width,
    )

  @overload(int, int, int, int, int, int, int)
  def glTexStorage3DMultisample(
      self,
      target: int,
      samples: int,
      internalFormat: int,
      width: int,
      height: int,
      depth: int,
      fixedSampleLocations: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTexStorage3DMultisample(GLenum
    target, GLsizei samples, GLenum internalFormat, GLsizei width, GLsizei
    height, GLsizei depth, GLboolean fixedSampleLocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    samples : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.

    fixedSampleLocations : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::glTexStorage3DMultisample(GLenum target,
    #      GLsizei samples, GLenum internalFormat, GLsizei width, GLsizei
    #      height, GLsizei depth, GLboolean fixedSampleLocations)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper25glTexStorage3DMultisampleEjijiiih',
        target, samples, internalFormat, width, height, depth,
        fixedSampleLocations,
    )

  @overload(int, int, int, int, int, int)
  def glTexStorage2DMultisample(
      self,
      target: int,
      samples: int,
      internalFormat: int,
      width: int,
      height: int,
      fixedSampleLocations: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTexStorage2DMultisample(GLenum
    target, GLsizei samples, GLenum internalFormat, GLsizei width, GLsizei
    height, GLboolean fixedSampleLocations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    samples : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    fixedSampleLocations : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::glTexStorage2DMultisample(GLenum target,
    #      GLsizei samples, GLenum internalFormat, GLsizei width, GLsizei
    #      height, GLboolean fixedSampleLocations)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper25glTexStorage2DMultisampleEjijiih',
        target, samples, internalFormat, width, height, fixedSampleLocations,
    )

  @overload(int, int, int, int, int)
  def glTexBufferRange(
      self,
      target: int,
      internalFormat: int,
      buffer: int,
      offset: int,
      size: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTexBufferRange(GLenum target,
    GLenum internalFormat, GLuint buffer, GLintptr offset, GLsizeiptr size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glTexBufferRange

    Parameters
    ----------

    target : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    buffer : int
      Passed on as it is.

    offset : int
      Passed on as it is.

    size : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::glTexBufferRange(GLenum target, GLenum
    #      internalFormat, GLuint buffer, GLintptr offset, GLsizeiptr size)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper16glTexBufferRangeEjjjll',
        target, internalFormat, buffer, offset, size,
    )

  @overload(int, int, int, int, int, int, int, int)
  def glTextureView(
      self,
      texture: int,
      target: int,
      origTexture: int,
      internalFormat: int,
      minLevel: int,
      numLevels: int,
      minLayer: int,
      numLayers: int,
  ) -> None:
    """
    Calls Qt's 'void QOpenGLTextureHelper::glTextureView(GLuint texture,
    GLenum target, GLuint origTexture, GLenum internalFormat, GLuint
    minLevel, GLuint numLevels, GLuint minLayer, GLuint numLayers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#glTextureView

    Parameters
    ----------

    texture : int
      Passed on as it is.

    target : int
      Passed on as it is.

    origTexture : int
      Passed on as it is.

    internalFormat : int
      Passed on as it is.

    minLevel : int
      Passed on as it is.

    numLevels : int
      Passed on as it is.

    minLayer : int
      Passed on as it is.

    numLayers : int
      Passed on as it is.
    """
    #  void QOpenGLTextureHelper::glTextureView(GLuint texture, GLenum
    #      target, GLuint origTexture, GLenum internalFormat, GLuint
    #      minLevel, GLuint numLevels, GLuint minLayer, GLuint numLayers)
    self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper13glTextureViewEjjjjjjjj',
        texture, target, origTexture, internalFormat, minLevel, numLevels,
        minLayer, numLayers,
    )

  def savePixelUploadOptions(self) -> QOpenGLPixelTransferOptions:
    """
    Calls Qt's 'QOpenGLPixelTransferOptions
    QOpenGLTextureHelper::savePixelUploadOptions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltexturehelper.html#savePixelUploadOptions

    Returns
    -------

    QOpenGLPixelTransferOptions
      A new cute QOpenGLPixelTransferOptions around the copy Qt gave back.
      Python owns it.
    """
    #  QOpenGLPixelTransferOptions
    #      QOpenGLTextureHelper::savePixelUploadOptions()
    address = self.uglySide.call(
        'ritual_ZN20QOpenGLTextureHelper22savePixelUploadOptionsEv',
    )
    from . import QOpenGLPixelTransferOptions
    return QOpenGLPixelTransferOptions._cuteOwning(address)
