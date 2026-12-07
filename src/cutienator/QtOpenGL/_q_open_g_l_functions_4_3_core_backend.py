"""
QOpenGLFunctions_4_3_CoreBackend binding of the Qt C++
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


class QOpenGLFunctions_4_3_CoreBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_4_3_CoreBackend: a plain Python
  object standing in front of one C++ QOpenGLFunctions_4_3_CoreBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_4_3_CoreBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_4_3_CoreBackend around as a copy, so every C++
  QOpenGLFunctions_4_3_CoreBackend behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_4_3_CoreBackend that has a ritual
  and that Python can call so far, 2 names in all: 'versionStatus', 'init'.
  It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QOpenGLFunctions_4_3_CoreBackend::~QOpenGLFunctions_4_3_CoreBackend()':
    the destructor: Python removes its C++ QOpenGLFunctions_4_3_CoreBackend
    by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on
  'QOpenGLFunctions_4_3_CoreBackend.

  What to expect
  --------------

  - The C++ QOpenGLFunctions_4_3_CoreBackend is created at the first use, not
    by 'QOpenGLFunctions_4_3_CoreBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_4_3_CoreBackend back gives a copy
    the ritual made for Python, in a new cute
    QOpenGLFunctions_4_3_CoreBackend.
  - Qt's private 'init', for which Qt's library has no name, is written by
    hand on Qt's code: 'backend.init()' asks the backend's context again for
    the address of each function of OpenGL 4.3 the class declares. A backend
    without a context is refused with 'RuntimeError'.
  """

  #  The classes Qt writes inside QOpenGLFunctions_4_3_CoreBackend, each a
  #  class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_4_3_CoreBackend::Functions: a
    plain Python object standing in front of one C++
    QOpenGLFunctions_4_3_CoreBackend::Functions.

    C++ hands a QOpenGLFunctions_4_3_CoreBackend::Functions around as a copy,
    so every C++ QOpenGLFunctions_4_3_CoreBackend::Functions behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_4_3_CoreBackend::Functions yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QOpenGLFunctions_4_3_CoreBackend::Functions that Python can read are
    attributes, 43 in all: 'TexStorage3DMultisample',
    'TexStorage2DMultisample', 'TexBufferRange', 'ShaderStorageBlockBinding',
    'GetProgramResourceLocationIndex', 'GetProgramResourceLocation',
    'GetProgramResourceiv', 'GetProgramResourceName',
    'GetProgramResourceIndex', 'GetProgramInterfaceiv',
    'MultiDrawElementsIndirect', 'MultiDrawArraysIndirect',
    'InvalidateSubFramebuffer', 'InvalidateFramebuffer',
    'InvalidateBufferData', 'InvalidateBufferSubData', 'InvalidateTexImage',
    'InvalidateTexSubImage', 'GetInternalformati64v',
    'GetFramebufferParameteriv', 'FramebufferParameteri',
    'VertexBindingDivisor', 'VertexAttribBinding', 'VertexAttribLFormat',
    'VertexAttribIFormat', 'VertexAttribFormat', 'BindVertexBuffer',
    'TextureView', 'CopyImageSubData', 'DispatchComputeIndirect',
    'DispatchCompute', 'ClearBufferSubData', 'ClearBufferData',
    'GetObjectPtrLabel', 'ObjectPtrLabel', 'GetObjectLabel', 'ObjectLabel',
    'PopDebugGroup', 'PushDebugGroup', 'GetDebugMessageLog',
    'DebugMessageCallback', 'DebugMessageInsert', 'DebugMessageControl'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_4_3_CoreBackend::Functions::~Functions()': the
      destructor: Python removes its C++
      QOpenGLFunctions_4_3_CoreBackend::Functions by it, and has no other use
      for it.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei, GLsizei, GLboolean)
      QOpenGLFunctions_4_3_CoreBackend::Functions::TexStorage3DMultisample':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei, GLboolean)
      QOpenGLFunctions_4_3_CoreBackend::Functions::TexStorage2DMultisample':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLuint, GLintptr,
      GLsizeiptr)
      QOpenGLFunctions_4_3_CoreBackend::Functions::TexBufferRange': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::
      ShaderStorageBlockBinding': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member GLint (*)(GLuint, GLenum, const GLchar *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::
      GetProgramResourceLocationIndex': a data member of a type Python has no
      way to hand over yet.
    - Qt's 'writes the data member GLint (*)(GLuint, GLenum, const GLchar *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::
      GetProgramResourceLocation': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLuint, GLsizei,
      const GLenum *, GLsizei, GLsizei *, GLint *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::GetProgramResourceiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLuint, GLsizei,
      GLsizei *, GLchar *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::GetProgramResourceName': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLuint (*)(GLuint, GLenum, const GLchar *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::GetProgramResourceIndex':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLenum, GLint *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::GetProgramInterfaceiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const void *,
      GLsizei, GLsizei) QOpenGLFunctions_4_3_CoreBackend::Functions::
      MultiDrawElementsIndirect': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const void *, GLsizei,
      GLsizei)
      QOpenGLFunctions_4_3_CoreBackend::Functions::MultiDrawArraysIndirect':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, const GLenum *,
      GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateSubFramebuffer':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, const GLenum *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateFramebuffer': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateBufferData': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLintptr, GLsizeiptr)
      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateBufferSubData':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateTexImage': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint, GLsizei, GLsizei, GLsizei)
      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateTexSubImage': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum, GLsizei,
      GLint64 *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::GetInternalformati64v': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::
      GetFramebufferParameteriv': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::FramebufferParameteri': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexBindingDivisor': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexAttribBinding': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLenum, GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexAttribLFormat': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLenum, GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexAttribIFormat': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLenum, GLboolean,
      GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexAttribFormat': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLintptr,
      GLsizei)
      QOpenGLFunctions_4_3_CoreBackend::Functions::BindVertexBuffer': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLuint, GLenum,
      GLuint, GLuint, GLuint, GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::TextureView': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint, GLint,
      GLint, GLint, GLuint, GLenum, GLint, GLint, GLint, GLint, GLsizei,
      GLsizei, GLsizei)
      QOpenGLFunctions_4_3_CoreBackend::Functions::CopyImageSubData': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLintptr)
      QOpenGLFunctions_4_3_CoreBackend::Functions::DispatchComputeIndirect':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::DispatchCompute': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLintptr,
      GLsizeiptr, GLenum, GLenum, const void *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::ClearBufferSubData': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum, GLenum,
      const void *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::ClearBufferData': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLvoid *, GLsizei, GLsizei
      *, GLchar *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::GetObjectPtrLabel': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLvoid *, GLsizei, const
      GLchar *) QOpenGLFunctions_4_3_CoreBackend::Functions::ObjectPtrLabel':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLsizei, GLsizei
      *, GLchar *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::GetObjectLabel': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLsizei, const
      GLchar *) QOpenGLFunctions_4_3_CoreBackend::Functions::ObjectLabel': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)()
      QOpenGLFunctions_4_3_CoreBackend::Functions::PopDebugGroup': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLsizei, const
      GLchar *) QOpenGLFunctions_4_3_CoreBackend::Functions::PushDebugGroup':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLuint (*)(GLuint, GLsizei, GLenum *,
      GLenum *, GLuint *, GLenum *, GLsizei *, GLchar *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::GetDebugMessageLog': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLDEBUGPROC, const GLvoid *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::DebugMessageCallback': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLuint, GLenum,
      GLsizei, const GLchar *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::DebugMessageInsert': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum, GLsizei,
      const GLuint *, GLboolean)
      QOpenGLFunctions_4_3_CoreBackend::Functions::DebugMessageControl': a
      data member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_4_3_CoreBackend::Functions is created at the
      first use, not by 'QOpenGLFunctions_4_3_CoreBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_4_3_CoreBackend::Functions back
      gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_4_3_CoreBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_4_3_CoreBackend::Functions'

    #  Qt's '~QOpenGLFunctions_4_3_CoreBackend::Functions()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QOpenGLFunctions_4_3_CoreBackend::Functions behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN32QOpenGLFunctions_4_3_CoreBackend9FunctionsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QOpenGLFunctions_4_3_CoreBackend::Functions,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    TexStorage3DMultisample = Field()
    TexStorage2DMultisample = Field()
    TexBufferRange = Field()
    ShaderStorageBlockBinding = Field()
    GetProgramResourceLocationIndex = Field()
    GetProgramResourceLocation = Field()
    GetProgramResourceiv = Field()
    GetProgramResourceName = Field()
    GetProgramResourceIndex = Field()
    GetProgramInterfaceiv = Field()
    MultiDrawElementsIndirect = Field()
    MultiDrawArraysIndirect = Field()
    InvalidateSubFramebuffer = Field()
    InvalidateFramebuffer = Field()
    InvalidateBufferData = Field()
    InvalidateBufferSubData = Field()
    InvalidateTexImage = Field()
    InvalidateTexSubImage = Field()
    GetInternalformati64v = Field()
    GetFramebufferParameteriv = Field()
    FramebufferParameteri = Field()
    VertexBindingDivisor = Field()
    VertexAttribBinding = Field()
    VertexAttribLFormat = Field()
    VertexAttribIFormat = Field()
    VertexAttribFormat = Field()
    BindVertexBuffer = Field()
    TextureView = Field()
    CopyImageSubData = Field()
    DispatchComputeIndirect = Field()
    DispatchCompute = Field()
    ClearBufferSubData = Field()
    ClearBufferData = Field()
    GetObjectPtrLabel = Field()
    ObjectPtrLabel = Field()
    GetObjectLabel = Field()
    ObjectLabel = Field()
    PopDebugGroup = Field()
    PushDebugGroup = Field()
    GetDebugMessageLog = Field()
    DebugMessageCallback = Field()
    DebugMessageInsert = Field()
    DebugMessageControl = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @TexStorage3DMultisample.GET
    def _getTexStorage3DMultisample(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei, GLsizei, GLboolean)
      QOpenGLFunctions_4_3_CoreBackend::Functions::TexStorage3DMultisample'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      #      GLsizei, GLsizei, GLboolean)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::
      #      TexStorage3DMultisample
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions23TexStor'
          'age3DMultisample',
      )

    @TexStorage2DMultisample.GET
    def _getTexStorage2DMultisample(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei, GLboolean)
      QOpenGLFunctions_4_3_CoreBackend::Functions::TexStorage2DMultisample'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      #      GLsizei, GLboolean)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::
      #      TexStorage2DMultisample
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions23TexStor'
          'age2DMultisample',
      )

    @TexBufferRange.GET
    def _getTexBufferRange(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLuint, GLintptr,
      GLsizeiptr)
      QOpenGLFunctions_4_3_CoreBackend::Functions::TexBufferRange'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLuint, GLintptr,
      #      GLsizeiptr)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::TexBufferRange
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions14TexBuff'
          'erRange',
      )

    @ShaderStorageBlockBinding.GET
    def _getShaderStorageBlockBinding(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::ShaderStorageBlockBinding'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLuint)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::
      #      ShaderStorageBlockBinding
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions25ShaderS'
          'torageBlockBinding',
      )

    @GetProgramResourceLocationIndex.GET
    def _getGetProgramResourceLocationIndex(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLint (*)(GLuint, GLenum, const GLchar *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::GetProgramResourceLocationIndex'.
      """
      #  reads the data member GLint (*)(GLuint, GLenum, const GLchar *)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::
      #      GetProgramResourceLocationIndex
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions31GetProg'
          'ramResourceLocationIndex',
      )

    @GetProgramResourceLocation.GET
    def _getGetProgramResourceLocation(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLint (*)(GLuint, GLenum, const GLchar *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::GetProgramResourceLocation'.
      """
      #  reads the data member GLint (*)(GLuint, GLenum, const GLchar *)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::
      #      GetProgramResourceLocation
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions26GetProg'
          'ramResourceLocation',
      )

    @GetProgramResourceiv.GET
    def _getGetProgramResourceiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLuint, GLsizei, const
      GLenum *, GLsizei, GLsizei *, GLint *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::GetProgramResourceiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLuint, GLsizei,
      #      const GLenum *, GLsizei, GLsizei *, GLint *)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::
      #      GetProgramResourceiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions20GetProg'
          'ramResourceiv',
      )

    @GetProgramResourceName.GET
    def _getGetProgramResourceName(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLuint, GLsizei,
      GLsizei *, GLchar *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::GetProgramResourceName'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLuint, GLsizei,
      #      GLsizei *, GLchar *)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::
      #      GetProgramResourceName
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions22GetProg'
          'ramResourceName',
      )

    @GetProgramResourceIndex.GET
    def _getGetProgramResourceIndex(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLuint (*)(GLuint, GLenum, const GLchar *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::GetProgramResourceIndex'.
      """
      #  reads the data member GLuint (*)(GLuint, GLenum, const GLchar *)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::
      #      GetProgramResourceIndex
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions23GetProg'
          'ramResourceIndex',
      )

    @GetProgramInterfaceiv.GET
    def _getGetProgramInterfaceiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLenum, GLint *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::GetProgramInterfaceiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLenum, GLint *)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::
      #      GetProgramInterfaceiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions21GetProg'
          'ramInterfaceiv',
      )

    @MultiDrawElementsIndirect.GET
    def _getMultiDrawElementsIndirect(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const void *, GLsizei,
      GLsizei)
      QOpenGLFunctions_4_3_CoreBackend::Functions::MultiDrawElementsIndirect'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const void *,
      #      GLsizei, GLsizei) QOpenGLFunctions_4_3_CoreBackend::Functions::
      #      MultiDrawElementsIndirect
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions25MultiDr'
          'awElementsIndirect',
      )

    @MultiDrawArraysIndirect.GET
    def _getMultiDrawArraysIndirect(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const void *, GLsizei,
      GLsizei)
      QOpenGLFunctions_4_3_CoreBackend::Functions::MultiDrawArraysIndirect'.
      """
      #  reads the data member void (*)(GLenum, const void *, GLsizei,
      #      GLsizei) QOpenGLFunctions_4_3_CoreBackend::Functions::
      #      MultiDrawArraysIndirect
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions23MultiDr'
          'awArraysIndirect',
      )

    @InvalidateSubFramebuffer.GET
    def _getInvalidateSubFramebuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, const GLenum *,
      GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateSubFramebuffer'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, const GLenum *,
      #      GLint, GLint, GLsizei, GLsizei)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::
      #      InvalidateSubFramebuffer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions24Invalid'
          'ateSubFramebuffer',
      )

    @InvalidateFramebuffer.GET
    def _getInvalidateFramebuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, const GLenum *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateFramebuffer'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, const GLenum *)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::
      #      InvalidateFramebuffer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions21Invalid'
          'ateFramebuffer',
      )

    @InvalidateBufferData.GET
    def _getInvalidateBufferData(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateBufferData'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::
      #      InvalidateBufferData
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions20Invalid'
          'ateBufferData',
      )

    @InvalidateBufferSubData.GET
    def _getInvalidateBufferSubData(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLintptr, GLsizeiptr)
      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateBufferSubData'.
      """
      #  reads the data member void (*)(GLuint, GLintptr, GLsizeiptr)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::
      #      InvalidateBufferSubData
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions23Invalid'
          'ateBufferSubData',
      )

    @InvalidateTexImage.GET
    def _getInvalidateTexImage(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateTexImage'.
      """
      #  reads the data member void (*)(GLuint, GLint)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateTexImage
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions18Invalid'
          'ateTexImage',
      )

    @InvalidateTexSubImage.GET
    def _getInvalidateTexSubImage(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint, GLint, GLint,
      GLsizei, GLsizei, GLsizei)
      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateTexSubImage'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
      #      GLsizei, GLsizei, GLsizei)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::
      #      InvalidateTexSubImage
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions21Invalid'
          'ateTexSubImage',
      )

    @GetInternalformati64v.GET
    def _getGetInternalformati64v(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum, GLsizei,
      GLint64 *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::GetInternalformati64v'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLenum, GLsizei,
      #      GLint64 *) QOpenGLFunctions_4_3_CoreBackend::Functions::
      #      GetInternalformati64v
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions21GetInte'
          'rnalformati64v',
      )

    @GetFramebufferParameteriv.GET
    def _getGetFramebufferParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::GetFramebufferParameteriv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint *)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::
      #      GetFramebufferParameteriv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions25GetFram'
          'ebufferParameteriv',
      )

    @FramebufferParameteri.GET
    def _getFramebufferParameteri(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::FramebufferParameteri'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::
      #      FramebufferParameteri
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions21Framebu'
          'fferParameteri',
      )

    @VertexBindingDivisor.GET
    def _getVertexBindingDivisor(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexBindingDivisor'.
      """
      #  reads the data member void (*)(GLuint, GLuint)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::
      #      VertexBindingDivisor
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions20VertexB'
          'indingDivisor',
      )

    @VertexAttribBinding.GET
    def _getVertexAttribBinding(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexAttribBinding'.
      """
      #  reads the data member void (*)(GLuint, GLuint)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexAttribBinding
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions19VertexA'
          'ttribBinding',
      )

    @VertexAttribLFormat.GET
    def _getVertexAttribLFormat(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLenum, GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexAttribLFormat'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLenum, GLuint)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexAttribLFormat
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions19VertexA'
          'ttribLFormat',
      )

    @VertexAttribIFormat.GET
    def _getVertexAttribIFormat(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLenum, GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexAttribIFormat'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLenum, GLuint)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexAttribIFormat
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions19VertexA'
          'ttribIFormat',
      )

    @VertexAttribFormat.GET
    def _getVertexAttribFormat(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLenum, GLboolean,
      GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexAttribFormat'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLenum, GLboolean,
      #      GLuint)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexAttribFormat
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions18VertexA'
          'ttribFormat',
      )

    @BindVertexBuffer.GET
    def _getBindVertexBuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLintptr, GLsizei)
      QOpenGLFunctions_4_3_CoreBackend::Functions::BindVertexBuffer'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLintptr, GLsizei)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::BindVertexBuffer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions16BindVer'
          'texBuffer',
      )

    @TextureView.GET
    def _getTextureView(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLuint, GLenum,
      GLuint, GLuint, GLuint, GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::TextureView'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLuint, GLenum,
      #      GLuint, GLuint, GLuint, GLuint)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::TextureView
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions11Texture'
          'View',
      )

    @CopyImageSubData.GET
    def _getCopyImageSubData(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint, GLint, GLint,
      GLint, GLuint, GLenum, GLint, GLint, GLint, GLint, GLsizei, GLsizei,
      GLsizei)
      QOpenGLFunctions_4_3_CoreBackend::Functions::CopyImageSubData'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint, GLint, GLint,
      #      GLint, GLuint, GLenum, GLint, GLint, GLint, GLint, GLsizei,
      #      GLsizei, GLsizei)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::CopyImageSubData
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions16CopyIma'
          'geSubData',
      )

    @DispatchComputeIndirect.GET
    def _getDispatchComputeIndirect(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLintptr)
      QOpenGLFunctions_4_3_CoreBackend::Functions::DispatchComputeIndirect'.
      """
      #  reads the data member void (*)(GLintptr)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::
      #      DispatchComputeIndirect
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions23Dispatc'
          'hComputeIndirect',
      )

    @DispatchCompute.GET
    def _getDispatchCompute(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::DispatchCompute'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLuint)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::DispatchCompute
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions15Dispatc'
          'hCompute',
      )

    @ClearBufferSubData.GET
    def _getClearBufferSubData(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLintptr, GLsizeiptr,
      GLenum, GLenum, const void *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::ClearBufferSubData'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLintptr, GLsizeiptr,
      #      GLenum, GLenum, const void *)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::ClearBufferSubData
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions18ClearBu'
          'fferSubData',
      )

    @ClearBufferData.GET
    def _getClearBufferData(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum, GLenum, const
      void *) QOpenGLFunctions_4_3_CoreBackend::Functions::ClearBufferData'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLenum, GLenum, const
      #      void *)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::ClearBufferData
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions15ClearBu'
          'fferData',
      )

    @GetObjectPtrLabel.GET
    def _getGetObjectPtrLabel(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLvoid *, GLsizei, GLsizei *,
      GLchar *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::GetObjectPtrLabel'.
      """
      #  reads the data member void (*)(const GLvoid *, GLsizei, GLsizei *,
      #      GLchar *)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::GetObjectPtrLabel
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions17GetObje'
          'ctPtrLabel',
      )

    @ObjectPtrLabel.GET
    def _getObjectPtrLabel(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLvoid *, GLsizei, const GLchar
      *) QOpenGLFunctions_4_3_CoreBackend::Functions::ObjectPtrLabel'.
      """
      #  reads the data member void (*)(const GLvoid *, GLsizei, const GLchar
      #      *) QOpenGLFunctions_4_3_CoreBackend::Functions::ObjectPtrLabel
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions14ObjectP'
          'trLabel',
      )

    @GetObjectLabel.GET
    def _getGetObjectLabel(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLsizei, GLsizei *,
      GLchar *) QOpenGLFunctions_4_3_CoreBackend::Functions::GetObjectLabel'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLsizei, GLsizei *,
      #      GLchar *)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::GetObjectLabel
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions14GetObje'
          'ctLabel',
      )

    @ObjectLabel.GET
    def _getObjectLabel(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLsizei, const GLchar
      *) QOpenGLFunctions_4_3_CoreBackend::Functions::ObjectLabel'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLsizei, const GLchar
      #      *) QOpenGLFunctions_4_3_CoreBackend::Functions::ObjectLabel
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions11ObjectL'
          'abel',
      )

    @PopDebugGroup.GET
    def _getPopDebugGroup(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)()
      QOpenGLFunctions_4_3_CoreBackend::Functions::PopDebugGroup'.
      """
      #  reads the data member void (*)()
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::PopDebugGroup
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions13PopDebu'
          'gGroup',
      )

    @PushDebugGroup.GET
    def _getPushDebugGroup(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLsizei, const GLchar
      *) QOpenGLFunctions_4_3_CoreBackend::Functions::PushDebugGroup'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLsizei, const GLchar
      #      *) QOpenGLFunctions_4_3_CoreBackend::Functions::PushDebugGroup
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions14PushDeb'
          'ugGroup',
      )

    @GetDebugMessageLog.GET
    def _getGetDebugMessageLog(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLuint (*)(GLuint, GLsizei, GLenum *, GLenum *,
      GLuint *, GLenum *, GLsizei *, GLchar *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::GetDebugMessageLog'.
      """
      #  reads the data member GLuint (*)(GLuint, GLsizei, GLenum *, GLenum
      #      *, GLuint *, GLenum *, GLsizei *, GLchar *)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::GetDebugMessageLog
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions18GetDebu'
          'gMessageLog',
      )

    @DebugMessageCallback.GET
    def _getDebugMessageCallback(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLDEBUGPROC, const GLvoid *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::DebugMessageCallback'.
      """
      #  reads the data member void (*)(GLDEBUGPROC, const GLvoid *)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::
      #      DebugMessageCallback
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions20DebugMe'
          'ssageCallback',
      )

    @DebugMessageInsert.GET
    def _getDebugMessageInsert(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLuint, GLenum,
      GLsizei, const GLchar *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::DebugMessageInsert'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLuint, GLenum,
      #      GLsizei, const GLchar *)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::DebugMessageInsert
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions18DebugMe'
          'ssageInsert',
      )

    @DebugMessageControl.GET
    def _getDebugMessageControl(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum, GLsizei, const
      GLuint *, GLboolean)
      QOpenGLFunctions_4_3_CoreBackend::Functions::DebugMessageControl'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLenum, GLsizei,
      #      const GLuint *, GLboolean)
      #      QOpenGLFunctions_4_3_CoreBackend::Functions::DebugMessageControl
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions19DebugMe'
          'ssageControl',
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
      Gives a new QOpenGLFunctions_4_3_CoreBackend::Functions made by Qt's
      copy constructor: a C++ QOpenGLFunctions_4_3_CoreBackend::Functions of
      its own, which Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_4_3_CoreBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_4_3_CoreBackend::Functions whole."""
      return QOpenGLFunctions_4_3_CoreBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_4_3_CoreBackend::Functions::Functions()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_4_3_corebackend-functions.html
      """
      #  QOpenGLFunctions_4_3_CoreBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_4_3_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN32QOpenGLFunctions_4_3_CoreBackend9FunctionsC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_4_3_CoreBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_4_3_CoreBackend::Functions::Functions(const
      QOpenGLFunctions_4_3_CoreBackend::Functions &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_4_3_corebackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_4_3_CoreBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_4_3_CoreBackend::Functions, which stays Python's
        own.
      """
      #  QOpenGLFunctions_4_3_CoreBackend::Functions::Functions(const
      #      QOpenGLFunctions_4_3_CoreBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_4_3_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN32QOpenGLFunctions_4_3_CoreBackend9FunctionsC1ERKS0'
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
    Calls Qt's 'Version QOpenGLFunctions_4_3_CoreBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_corebackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_4_3_CoreBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN32QOpenGLFunctions_4_3_CoreBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_4_3_CoreBackend'

  #  Qt's '~QOpenGLFunctions_4_3_CoreBackend()'. Naming it makes this a value
  #  class: Python owns every C++ QOpenGLFunctions_4_3_CoreBackend behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QOpenGLFunctions_4_3_CoreBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_4_3_CoreBackend:
    """
    Gives a new QOpenGLFunctions_4_3_CoreBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_4_3_CoreBackend of its own, which
    Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_4_3_CoreBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_4_3_CoreBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_4_3_CoreBackend whole."""
    return QOpenGLFunctions_4_3_CoreBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_4_3_CoreBackend) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLFunctions_4_3_CoreBackend::QOpenGLFunctions_4_3_CoreBackend(const
    QOpenGLFunctions_4_3_CoreBackend &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_corebackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_4_3_CoreBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_4_3_CoreBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_4_3_CoreBackend::
    #      QOpenGLFunctions_4_3_CoreBackend(const
    #      QOpenGLFunctions_4_3_CoreBackend &other)
    self._noteCreation(
        QOpenGLFunctions_4_3_CoreBackend, lambda: Rituals.callFrom(
            'QtOpenGL', 'ritual_ZN32QOpenGLFunctions_4_3_CoreBackendC1ERKS_',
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
    of OpenGL 4.3 the class declares, and keeps them in the backend, as Qt's
    private 'void QOpenGLFunctions_4_3_CoreBackend::init()' does, which Qt's
    constructor calls. Written by hand on Qt's code, by the ritual
    'ritual_cute_functions_4_3_core_backend_init': Qt's library has no name
    for it. A function the context has no address for (one the driver
    lacks, or any, where the context is not created) is kept as null, as in
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_corebackend.html

    Raises
    ------

    RuntimeError
      The backend has no context ('context' is None): Qt would read
      through a null address. Nothing reaches the context.
    """
    #  void QOpenGLFunctions_4_3_CoreBackend::init()
    asked = self.uglySide.call(
        'ritual_cute_functions_4_3_core_backend_init')
    if not asked:
      infoSpec = """The QOpenGLFunctions_4_3_CoreBackend has no context to
      ask for the addresses of its functions: 'context' is None."""
      raise RuntimeError(' '.join(infoSpec.split()))
