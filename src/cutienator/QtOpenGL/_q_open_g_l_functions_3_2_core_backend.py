"""
QOpenGLFunctions_3_2_CoreBackend binding of the Qt C++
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


class QOpenGLFunctions_3_2_CoreBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_3_2_CoreBackend: a plain Python
  object standing in front of one C++ QOpenGLFunctions_3_2_CoreBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_3_2_CoreBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_3_2_CoreBackend around as a copy, so every C++
  QOpenGLFunctions_3_2_CoreBackend behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_3_2_CoreBackend that has a ritual
  and that Python can call so far, 2 names in all: 'versionStatus', 'init'.
  It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QOpenGLFunctions_3_2_CoreBackend::~QOpenGLFunctions_3_2_CoreBackend()':
    the destructor: Python removes its C++ QOpenGLFunctions_3_2_CoreBackend
    by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on
  'QOpenGLFunctions_3_2_CoreBackend::init()', which Qt's library has no name
  for (the constructor from a QOpenGLContext, whose lines in Qt's header call
  it).

  What to expect
  --------------

  - The C++ QOpenGLFunctions_3_2_CoreBackend is created at the first use, not
    by 'QOpenGLFunctions_3_2_CoreBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_3_2_CoreBackend back gives a copy
    the ritual made for Python, in a new cute
    QOpenGLFunctions_3_2_CoreBackend.
  - Qt's 'init', which Qt's library has no name for, is written by hand, on a
    hand ritual copying Qt's lines: 'backend.init()' asks the context of the
    backend for its functions of OpenGL again, and raises 'RuntimeError'
    where the backend has no context.
  """

  #  The classes Qt writes inside QOpenGLFunctions_3_2_CoreBackend, each a
  #  class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_3_2_CoreBackend::Functions: a
    plain Python object standing in front of one C++
    QOpenGLFunctions_3_2_CoreBackend::Functions.

    C++ hands a QOpenGLFunctions_3_2_CoreBackend::Functions around as a copy,
    so every C++ QOpenGLFunctions_3_2_CoreBackend::Functions behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_3_2_CoreBackend::Functions yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QOpenGLFunctions_3_2_CoreBackend::Functions that Python can read are
    attributes, 19 in all: 'SampleMaski', 'GetMultisamplefv',
    'TexImage3DMultisample', 'TexImage2DMultisample', 'GetSynciv',
    'GetInteger64v', 'WaitSync', 'ClientWaitSync', 'DeleteSync', 'IsSync',
    'FenceSync', 'ProvokingVertex', 'MultiDrawElementsBaseVertex',
    'DrawElementsInstancedBaseVertex', 'DrawRangeElementsBaseVertex',
    'DrawElementsBaseVertex', 'FramebufferTexture', 'GetBufferParameteri64v',
    'GetInteger64i_v'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_3_2_CoreBackend::Functions::~Functions()': the
      destructor: Python removes its C++
      QOpenGLFunctions_3_2_CoreBackend::Functions by it, and has no other use
      for it.
    - Qt's 'writes the data member void (*)(GLuint, GLbitfield)
      QOpenGLFunctions_3_2_CoreBackend::Functions::SampleMaski': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLfloat *)
      QOpenGLFunctions_3_2_CoreBackend::Functions::GetMultisamplefv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei, GLsizei, GLboolean)
      QOpenGLFunctions_3_2_CoreBackend::Functions::TexImage3DMultisample': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei, GLboolean)
      QOpenGLFunctions_3_2_CoreBackend::Functions::TexImage2DMultisample': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsync, GLenum, GLsizei, GLsizei
      *, GLint *) QOpenGLFunctions_3_2_CoreBackend::Functions::GetSynciv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint64 *)
      QOpenGLFunctions_3_2_CoreBackend::Functions::GetInteger64v': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsync, GLbitfield, GLuint64)
      QOpenGLFunctions_3_2_CoreBackend::Functions::WaitSync': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLenum (*)(GLsync, GLbitfield, GLuint64)
      QOpenGLFunctions_3_2_CoreBackend::Functions::ClientWaitSync': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsync)
      QOpenGLFunctions_3_2_CoreBackend::Functions::DeleteSync': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLsync)
      QOpenGLFunctions_3_2_CoreBackend::Functions::IsSync': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLsync (*)(GLenum, GLbitfield)
      QOpenGLFunctions_3_2_CoreBackend::Functions::FenceSync': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctions_3_2_CoreBackend::Functions::ProvokingVertex': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLsizei *, GLenum,
      const GLvoid *const *, GLsizei, const GLint *)
      QOpenGLFunctions_3_2_CoreBackend::Functions::
      MultiDrawElementsBaseVertex': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, const
      GLvoid *, GLsizei, GLint) QOpenGLFunctions_3_2_CoreBackend::Functions::
      DrawElementsInstancedBaseVertex': a data member of a type Python has no
      way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLuint, GLsizei,
      GLenum, const GLvoid *, GLint)
      QOpenGLFunctions_3_2_CoreBackend::Functions::
      DrawRangeElementsBaseVertex': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, const
      GLvoid *, GLint)
      QOpenGLFunctions_3_2_CoreBackend::Functions::DrawElementsBaseVertex': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLuint, GLint)
      QOpenGLFunctions_3_2_CoreBackend::Functions::FramebufferTexture': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint64 *)
      QOpenGLFunctions_3_2_CoreBackend::Functions::GetBufferParameteri64v': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLint64 *)
      QOpenGLFunctions_3_2_CoreBackend::Functions::GetInteger64i_v': a data
      member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_3_2_CoreBackend::Functions is created at the
      first use, not by 'QOpenGLFunctions_3_2_CoreBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_3_2_CoreBackend::Functions back
      gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_3_2_CoreBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_3_2_CoreBackend::Functions'

    #  Qt's '~QOpenGLFunctions_3_2_CoreBackend::Functions()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QOpenGLFunctions_3_2_CoreBackend::Functions behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN32QOpenGLFunctions_3_2_CoreBackend9FunctionsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QOpenGLFunctions_3_2_CoreBackend::Functions,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    SampleMaski = Field()
    GetMultisamplefv = Field()
    TexImage3DMultisample = Field()
    TexImage2DMultisample = Field()
    GetSynciv = Field()
    GetInteger64v = Field()
    WaitSync = Field()
    ClientWaitSync = Field()
    DeleteSync = Field()
    IsSync = Field()
    FenceSync = Field()
    ProvokingVertex = Field()
    MultiDrawElementsBaseVertex = Field()
    DrawElementsInstancedBaseVertex = Field()
    DrawRangeElementsBaseVertex = Field()
    DrawElementsBaseVertex = Field()
    FramebufferTexture = Field()
    GetBufferParameteri64v = Field()
    GetInteger64i_v = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @SampleMaski.GET
    def _getSampleMaski(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLbitfield)
      QOpenGLFunctions_3_2_CoreBackend::Functions::SampleMaski'.
      """
      #  reads the data member void (*)(GLuint, GLbitfield)
      #      QOpenGLFunctions_3_2_CoreBackend::Functions::SampleMaski
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions11SampleM'
          'aski',
      )

    @GetMultisamplefv.GET
    def _getGetMultisamplefv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLfloat *)
      QOpenGLFunctions_3_2_CoreBackend::Functions::GetMultisamplefv'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLfloat *)
      #      QOpenGLFunctions_3_2_CoreBackend::Functions::GetMultisamplefv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions16GetMult'
          'isamplefv',
      )

    @TexImage3DMultisample.GET
    def _getTexImage3DMultisample(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei, GLsizei, GLboolean)
      QOpenGLFunctions_3_2_CoreBackend::Functions::TexImage3DMultisample'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      #      GLsizei, GLsizei, GLboolean)
      #      QOpenGLFunctions_3_2_CoreBackend::Functions::
      #      TexImage3DMultisample
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions21TexImag'
          'e3DMultisample',
      )

    @TexImage2DMultisample.GET
    def _getTexImage2DMultisample(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei, GLboolean)
      QOpenGLFunctions_3_2_CoreBackend::Functions::TexImage2DMultisample'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      #      GLsizei, GLboolean)
      #      QOpenGLFunctions_3_2_CoreBackend::Functions::
      #      TexImage2DMultisample
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions21TexImag'
          'e2DMultisample',
      )

    @GetSynciv.GET
    def _getGetSynciv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsync, GLenum, GLsizei, GLsizei *,
      GLint *) QOpenGLFunctions_3_2_CoreBackend::Functions::GetSynciv'.
      """
      #  reads the data member void (*)(GLsync, GLenum, GLsizei, GLsizei *,
      #      GLint *) QOpenGLFunctions_3_2_CoreBackend::Functions::GetSynciv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions9GetSynci'
          'v',
      )

    @GetInteger64v.GET
    def _getGetInteger64v(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint64 *)
      QOpenGLFunctions_3_2_CoreBackend::Functions::GetInteger64v'.
      """
      #  reads the data member void (*)(GLenum, GLint64 *)
      #      QOpenGLFunctions_3_2_CoreBackend::Functions::GetInteger64v
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions13GetInte'
          'ger64v',
      )

    @WaitSync.GET
    def _getWaitSync(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsync, GLbitfield, GLuint64)
      QOpenGLFunctions_3_2_CoreBackend::Functions::WaitSync'.
      """
      #  reads the data member void (*)(GLsync, GLbitfield, GLuint64)
      #      QOpenGLFunctions_3_2_CoreBackend::Functions::WaitSync
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions8WaitSync',
      )

    @ClientWaitSync.GET
    def _getClientWaitSync(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLenum (*)(GLsync, GLbitfield, GLuint64)
      QOpenGLFunctions_3_2_CoreBackend::Functions::ClientWaitSync'.
      """
      #  reads the data member GLenum (*)(GLsync, GLbitfield, GLuint64)
      #      QOpenGLFunctions_3_2_CoreBackend::Functions::ClientWaitSync
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions14ClientW'
          'aitSync',
      )

    @DeleteSync.GET
    def _getDeleteSync(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsync)
      QOpenGLFunctions_3_2_CoreBackend::Functions::DeleteSync'.
      """
      #  reads the data member void (*)(GLsync)
      #      QOpenGLFunctions_3_2_CoreBackend::Functions::DeleteSync
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions10DeleteS'
          'ync',
      )

    @IsSync.GET
    def _getIsSync(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLsync)
      QOpenGLFunctions_3_2_CoreBackend::Functions::IsSync'.
      """
      #  reads the data member GLboolean (*)(GLsync)
      #      QOpenGLFunctions_3_2_CoreBackend::Functions::IsSync
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions6IsSync',
      )

    @FenceSync.GET
    def _getFenceSync(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLsync (*)(GLenum, GLbitfield)
      QOpenGLFunctions_3_2_CoreBackend::Functions::FenceSync'.
      """
      #  reads the data member GLsync (*)(GLenum, GLbitfield)
      #      QOpenGLFunctions_3_2_CoreBackend::Functions::FenceSync
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions9FenceSyn'
          'c',
      )

    @ProvokingVertex.GET
    def _getProvokingVertex(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctions_3_2_CoreBackend::Functions::ProvokingVertex'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctions_3_2_CoreBackend::Functions::ProvokingVertex
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions15Provoki'
          'ngVertex',
      )

    @MultiDrawElementsBaseVertex.GET
    def _getMultiDrawElementsBaseVertex(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLsizei *, GLenum, const
      GLvoid *const *, GLsizei, const GLint *)
      QOpenGLFunctions_3_2_CoreBackend::Functions::MultiDrawElementsBaseVertex'.
      """
      #  reads the data member void (*)(GLenum, const GLsizei *, GLenum,
      #      const GLvoid *const *, GLsizei, const GLint *)
      #      QOpenGLFunctions_3_2_CoreBackend::Functions::
      #      MultiDrawElementsBaseVertex
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions27MultiDr'
          'awElementsBaseVertex',
      )

    @DrawElementsInstancedBaseVertex.GET
    def _getDrawElementsInstancedBaseVertex(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, const GLvoid
      *, GLsizei, GLint)
      QOpenGLFunctions_3_2_CoreBackend::Functions::DrawElementsInstancedBaseVertex'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLenum, const GLvoid
      #      *, GLsizei, GLint) QOpenGLFunctions_3_2_CoreBackend::Functions::
      #      DrawElementsInstancedBaseVertex
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions31DrawEle'
          'mentsInstancedBaseVertex',
      )

    @DrawRangeElementsBaseVertex.GET
    def _getDrawRangeElementsBaseVertex(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLuint, GLsizei,
      GLenum, const GLvoid *, GLint)
      QOpenGLFunctions_3_2_CoreBackend::Functions::DrawRangeElementsBaseVertex'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLuint, GLsizei,
      #      GLenum, const GLvoid *, GLint)
      #      QOpenGLFunctions_3_2_CoreBackend::Functions::
      #      DrawRangeElementsBaseVertex
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions27DrawRan'
          'geElementsBaseVertex',
      )

    @DrawElementsBaseVertex.GET
    def _getDrawElementsBaseVertex(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, const GLvoid
      *, GLint)
      QOpenGLFunctions_3_2_CoreBackend::Functions::DrawElementsBaseVertex'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLenum, const GLvoid
      #      *, GLint) QOpenGLFunctions_3_2_CoreBackend::Functions::
      #      DrawElementsBaseVertex
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions22DrawEle'
          'mentsBaseVertex',
      )

    @FramebufferTexture.GET
    def _getFramebufferTexture(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLuint, GLint)
      QOpenGLFunctions_3_2_CoreBackend::Functions::FramebufferTexture'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLuint, GLint)
      #      QOpenGLFunctions_3_2_CoreBackend::Functions::FramebufferTexture
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions18Framebu'
          'fferTexture',
      )

    @GetBufferParameteri64v.GET
    def _getGetBufferParameteri64v(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint64 *)
      QOpenGLFunctions_3_2_CoreBackend::Functions::GetBufferParameteri64v'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint64 *)
      #      QOpenGLFunctions_3_2_CoreBackend::Functions::
      #      GetBufferParameteri64v
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions22GetBuff'
          'erParameteri64v',
      )

    @GetInteger64i_v.GET
    def _getGetInteger64i_v(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLint64 *)
      QOpenGLFunctions_3_2_CoreBackend::Functions::GetInteger64i_v'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLint64 *)
      #      QOpenGLFunctions_3_2_CoreBackend::Functions::GetInteger64i_v
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions15GetInte'
          'ger64i_v',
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
      Gives a new QOpenGLFunctions_3_2_CoreBackend::Functions made by Qt's
      copy constructor: a C++ QOpenGLFunctions_3_2_CoreBackend::Functions of
      its own, which Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_3_2_CoreBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_3_2_CoreBackend::Functions whole."""
      return QOpenGLFunctions_3_2_CoreBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_3_2_CoreBackend::Functions::Functions()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_3_2_corebackend-functions.html
      """
      #  QOpenGLFunctions_3_2_CoreBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_3_2_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN32QOpenGLFunctions_3_2_CoreBackend9FunctionsC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_3_2_CoreBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_3_2_CoreBackend::Functions::Functions(const
      QOpenGLFunctions_3_2_CoreBackend::Functions &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_3_2_corebackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_3_2_CoreBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_3_2_CoreBackend::Functions, which stays Python's
        own.
      """
      #  QOpenGLFunctions_3_2_CoreBackend::Functions::Functions(const
      #      QOpenGLFunctions_3_2_CoreBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_3_2_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN32QOpenGLFunctions_3_2_CoreBackend9FunctionsC1ERKS0'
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
    Calls Qt's 'Version QOpenGLFunctions_3_2_CoreBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_3_2_corebackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_3_2_CoreBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN32QOpenGLFunctions_3_2_CoreBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_3_2_CoreBackend'

  #  Qt's '~QOpenGLFunctions_3_2_CoreBackend()'. Naming it makes this a value
  #  class: Python owns every C++ QOpenGLFunctions_3_2_CoreBackend behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QOpenGLFunctions_3_2_CoreBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_3_2_CoreBackend:
    """
    Gives a new QOpenGLFunctions_3_2_CoreBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_3_2_CoreBackend of its own, which
    Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_3_2_CoreBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_3_2_CoreBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_3_2_CoreBackend whole."""
    return QOpenGLFunctions_3_2_CoreBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_3_2_CoreBackend) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLFunctions_3_2_CoreBackend::QOpenGLFunctions_3_2_CoreBackend(const
    QOpenGLFunctions_3_2_CoreBackend &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_3_2_corebackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_3_2_CoreBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_3_2_CoreBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_3_2_CoreBackend::
    #      QOpenGLFunctions_3_2_CoreBackend(const
    #      QOpenGLFunctions_3_2_CoreBackend &other)
    self._noteCreation(
        QOpenGLFunctions_3_2_CoreBackend, lambda: Rituals.callFrom(
            'QtOpenGL', 'ritual_ZN32QOpenGLFunctions_3_2_CoreBackendC1ERKS_',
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
    Calls Qt's 'void QOpenGLFunctions_3_2_CoreBackend::init()': asks the
    context of the backend for the address of each function of OpenGL 3.2 the
    backend holds by its name, and keeps it in the backend, as Qt's
    constructor does. Written by hand, on the hand ritual
    'ritual_cute_functions_3_2_core_backend_init', a copy of Qt's lines: Qt's
    library has no name for the function.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_3_2_corebackend.html

    A context Qt has not created ('QOpenGLContext.create') gives no address
    for any function, and each is then nothing, as in C++.

    Raises
    ------

    RuntimeError
      The backend has no context: Qt would read through a null address.
    """
    #  void QOpenGLFunctions_3_2_CoreBackend::init()
    ritual = 'ritual_cute_functions_3_2_core_backend_init'
    if not self.uglySide.call(ritual):
      infoSpec = """The backend has no context, which
      QOpenGLFunctions_3_2_CoreBackend.init asks for the functions of
      OpenGL."""
      raise RuntimeError(' '.join(infoSpec.split()))
