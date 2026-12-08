"""
QOpenGLFunctions_3_3_CoreBackend binding of the Qt C++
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


class QOpenGLFunctions_3_3_CoreBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_3_3_CoreBackend: a plain Python
  object standing in front of one C++ QOpenGLFunctions_3_3_CoreBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_3_3_CoreBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_3_3_CoreBackend around as a copy, so every C++
  QOpenGLFunctions_3_3_CoreBackend behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_3_3_CoreBackend that has a ritual
  and that Python can call so far, 2 names in all: 'versionStatus', 'init'.
  It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QOpenGLFunctions_3_3_CoreBackend::~QOpenGLFunctions_3_3_CoreBackend()':
    the destructor: Python removes its C++ QOpenGLFunctions_3_3_CoreBackend
    by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on
  'QOpenGLFunctions_3_3_CoreBackend.

  What to expect
  --------------

  - The C++ QOpenGLFunctions_3_3_CoreBackend is created at the first use, not
    by 'QOpenGLFunctions_3_3_CoreBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_3_3_CoreBackend back gives a copy
    the ritual made for Python, in a new cute
    QOpenGLFunctions_3_3_CoreBackend.
  - Qt's private 'init', for which Qt's library has no name, is written by
    hand on Qt's code: 'backend.init()' asks the backend's context again for
    the address of each function of OpenGL 3.3 the class declares. A backend
    without a context is refused with 'RuntimeError'.
  """

  #  The classes Qt writes inside QOpenGLFunctions_3_3_CoreBackend, each a
  #  class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_3_3_CoreBackend::Functions: a
    plain Python object standing in front of one C++
    QOpenGLFunctions_3_3_CoreBackend::Functions.

    C++ hands a QOpenGLFunctions_3_3_CoreBackend::Functions around as a copy,
    so every C++ QOpenGLFunctions_3_3_CoreBackend::Functions behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_3_3_CoreBackend::Functions yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QOpenGLFunctions_3_3_CoreBackend::Functions that Python can read are
    attributes, 58 in all: 'VertexAttribP4uiv', 'VertexAttribP4ui',
    'VertexAttribP3uiv', 'VertexAttribP3ui', 'VertexAttribP2uiv',
    'VertexAttribP2ui', 'VertexAttribP1uiv', 'VertexAttribP1ui',
    'SecondaryColorP3uiv', 'SecondaryColorP3ui', 'ColorP4uiv', 'ColorP4ui',
    'ColorP3uiv', 'ColorP3ui', 'NormalP3uiv', 'NormalP3ui',
    'MultiTexCoordP4uiv', 'MultiTexCoordP4ui', 'MultiTexCoordP3uiv',
    'MultiTexCoordP3ui', 'MultiTexCoordP2uiv', 'MultiTexCoordP2ui',
    'MultiTexCoordP1uiv', 'MultiTexCoordP1ui', 'TexCoordP4uiv',
    'TexCoordP4ui', 'TexCoordP3uiv', 'TexCoordP3ui', 'TexCoordP2uiv',
    'TexCoordP2ui', 'TexCoordP1uiv', 'TexCoordP1ui', 'VertexP4uiv',
    'VertexP4ui', 'VertexP3uiv', 'VertexP3ui', 'VertexP2uiv', 'VertexP2ui',
    'GetQueryObjectui64v', 'GetQueryObjecti64v', 'QueryCounter',
    'GetSamplerParameterIuiv', 'GetSamplerParameterfv',
    'GetSamplerParameterIiv', 'GetSamplerParameteriv',
    'SamplerParameterIuiv', 'SamplerParameterIiv', 'SamplerParameterfv',
    'SamplerParameterf', 'SamplerParameteriv', 'SamplerParameteri',
    'BindSampler', 'IsSampler', 'DeleteSamplers', 'GenSamplers',
    'GetFragDataIndex', 'BindFragDataLocationIndexed', 'VertexAttribDivisor';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_3_3_CoreBackend::Functions::~Functions()': the
      destructor: Python removes its C++
      QOpenGLFunctions_3_3_CoreBackend::Functions by it, and has no other use
      for it.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLboolean, const
      GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP4uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLboolean,
      GLuint) QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP4ui':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLboolean, const
      GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP3uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLboolean,
      GLuint) QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP3ui':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLboolean, const
      GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP2uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLboolean,
      GLuint) QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP2ui':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLboolean, const
      GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP1uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLboolean,
      GLuint) QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP1ui':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::SecondaryColorP3uiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::SecondaryColorP3ui': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::ColorP4uiv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::ColorP4ui': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::ColorP3uiv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::ColorP3ui': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::NormalP3uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::NormalP3ui': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP4uiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP4ui': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP3uiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP3ui': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP2uiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP2ui': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP1uiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP1ui': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP4uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP4ui': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP3uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP3ui': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP2uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP2ui': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP1uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP1ui': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP4uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP4ui': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP3uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP3ui': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP2uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP2ui': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLuint64 *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::GetQueryObjectui64v': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint64 *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::GetQueryObjecti64v': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum)
      QOpenGLFunctions_3_3_CoreBackend::Functions::QueryCounter': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::GetSamplerParameterIuiv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLfloat *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::GetSamplerParameterfv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::GetSamplerParameterIiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::GetSamplerParameteriv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameterIuiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, const GLint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameterIiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, const GLfloat *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameterfv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLfloat)
      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameterf': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, const GLint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameteriv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameteri': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::BindSampler': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::IsSampler': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::DeleteSamplers': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::GenSamplers': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLint (*)(GLuint, const GLchar *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::GetFragDataIndex': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLuint, const
      GLchar *) QOpenGLFunctions_3_3_CoreBackend::Functions::
      BindFragDataLocationIndexed': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribDivisor': a
      data member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_3_3_CoreBackend::Functions is created at the
      first use, not by 'QOpenGLFunctions_3_3_CoreBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_3_3_CoreBackend::Functions back
      gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_3_3_CoreBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_3_3_CoreBackend::Functions'

    #  Qt's '~QOpenGLFunctions_3_3_CoreBackend::Functions()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QOpenGLFunctions_3_3_CoreBackend::Functions behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN32QOpenGLFunctions_3_3_CoreBackend9FunctionsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QOpenGLFunctions_3_3_CoreBackend::Functions,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    VertexAttribP4uiv = Field()
    VertexAttribP4ui = Field()
    VertexAttribP3uiv = Field()
    VertexAttribP3ui = Field()
    VertexAttribP2uiv = Field()
    VertexAttribP2ui = Field()
    VertexAttribP1uiv = Field()
    VertexAttribP1ui = Field()
    SecondaryColorP3uiv = Field()
    SecondaryColorP3ui = Field()
    ColorP4uiv = Field()
    ColorP4ui = Field()
    ColorP3uiv = Field()
    ColorP3ui = Field()
    NormalP3uiv = Field()
    NormalP3ui = Field()
    MultiTexCoordP4uiv = Field()
    MultiTexCoordP4ui = Field()
    MultiTexCoordP3uiv = Field()
    MultiTexCoordP3ui = Field()
    MultiTexCoordP2uiv = Field()
    MultiTexCoordP2ui = Field()
    MultiTexCoordP1uiv = Field()
    MultiTexCoordP1ui = Field()
    TexCoordP4uiv = Field()
    TexCoordP4ui = Field()
    TexCoordP3uiv = Field()
    TexCoordP3ui = Field()
    TexCoordP2uiv = Field()
    TexCoordP2ui = Field()
    TexCoordP1uiv = Field()
    TexCoordP1ui = Field()
    VertexP4uiv = Field()
    VertexP4ui = Field()
    VertexP3uiv = Field()
    VertexP3ui = Field()
    VertexP2uiv = Field()
    VertexP2ui = Field()
    GetQueryObjectui64v = Field()
    GetQueryObjecti64v = Field()
    QueryCounter = Field()
    GetSamplerParameterIuiv = Field()
    GetSamplerParameterfv = Field()
    GetSamplerParameterIiv = Field()
    GetSamplerParameteriv = Field()
    SamplerParameterIuiv = Field()
    SamplerParameterIiv = Field()
    SamplerParameterfv = Field()
    SamplerParameterf = Field()
    SamplerParameteriv = Field()
    SamplerParameteri = Field()
    BindSampler = Field()
    IsSampler = Field()
    DeleteSamplers = Field()
    GenSamplers = Field()
    GetFragDataIndex = Field()
    BindFragDataLocationIndexed = Field()
    VertexAttribDivisor = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @VertexAttribP4uiv.GET
    def _getVertexAttribP4uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLboolean, const
      GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP4uiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLboolean, const
      #      GLuint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP4uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions17VertexA'
          'ttribP4uiv',
      )

    @VertexAttribP4ui.GET
    def _getVertexAttribP4ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLboolean, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP4ui'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLboolean, GLuint)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP4ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions16VertexA'
          'ttribP4ui',
      )

    @VertexAttribP3uiv.GET
    def _getVertexAttribP3uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLboolean, const
      GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP3uiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLboolean, const
      #      GLuint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP3uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions17VertexA'
          'ttribP3uiv',
      )

    @VertexAttribP3ui.GET
    def _getVertexAttribP3ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLboolean, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP3ui'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLboolean, GLuint)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP3ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions16VertexA'
          'ttribP3ui',
      )

    @VertexAttribP2uiv.GET
    def _getVertexAttribP2uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLboolean, const
      GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP2uiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLboolean, const
      #      GLuint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP2uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions17VertexA'
          'ttribP2uiv',
      )

    @VertexAttribP2ui.GET
    def _getVertexAttribP2ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLboolean, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP2ui'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLboolean, GLuint)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP2ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions16VertexA'
          'ttribP2ui',
      )

    @VertexAttribP1uiv.GET
    def _getVertexAttribP1uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLboolean, const
      GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP1uiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLboolean, const
      #      GLuint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP1uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions17VertexA'
          'ttribP1uiv',
      )

    @VertexAttribP1ui.GET
    def _getVertexAttribP1ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLboolean, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP1ui'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLboolean, GLuint)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP1ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions16VertexA'
          'ttribP1ui',
      )

    @SecondaryColorP3uiv.GET
    def _getSecondaryColorP3uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::SecondaryColorP3uiv'.
      """
      #  reads the data member void (*)(GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::SecondaryColorP3uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions19Seconda'
          'ryColorP3uiv',
      )

    @SecondaryColorP3ui.GET
    def _getSecondaryColorP3ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::SecondaryColorP3ui'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::SecondaryColorP3ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions18Seconda'
          'ryColorP3ui',
      )

    @ColorP4uiv.GET
    def _getColorP4uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::ColorP4uiv'.
      """
      #  reads the data member void (*)(GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::ColorP4uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions10ColorP4'
          'uiv',
      )

    @ColorP4ui.GET
    def _getColorP4ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::ColorP4ui'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::ColorP4ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions9ColorP4u'
          'i',
      )

    @ColorP3uiv.GET
    def _getColorP3uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::ColorP3uiv'.
      """
      #  reads the data member void (*)(GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::ColorP3uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions10ColorP3'
          'uiv',
      )

    @ColorP3ui.GET
    def _getColorP3ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::ColorP3ui'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::ColorP3ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions9ColorP3u'
          'i',
      )

    @NormalP3uiv.GET
    def _getNormalP3uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::NormalP3uiv'.
      """
      #  reads the data member void (*)(GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::NormalP3uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions11NormalP'
          '3uiv',
      )

    @NormalP3ui.GET
    def _getNormalP3ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::NormalP3ui'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::NormalP3ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions10NormalP'
          '3ui',
      )

    @MultiTexCoordP4uiv.GET
    def _getMultiTexCoordP4uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP4uiv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP4uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions18MultiTe'
          'xCoordP4uiv',
      )

    @MultiTexCoordP4ui.GET
    def _getMultiTexCoordP4ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP4ui'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLuint)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP4ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions17MultiTe'
          'xCoordP4ui',
      )

    @MultiTexCoordP3uiv.GET
    def _getMultiTexCoordP3uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP3uiv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP3uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions18MultiTe'
          'xCoordP3uiv',
      )

    @MultiTexCoordP3ui.GET
    def _getMultiTexCoordP3ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP3ui'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLuint)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP3ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions17MultiTe'
          'xCoordP3ui',
      )

    @MultiTexCoordP2uiv.GET
    def _getMultiTexCoordP2uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP2uiv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP2uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions18MultiTe'
          'xCoordP2uiv',
      )

    @MultiTexCoordP2ui.GET
    def _getMultiTexCoordP2ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP2ui'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLuint)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP2ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions17MultiTe'
          'xCoordP2ui',
      )

    @MultiTexCoordP1uiv.GET
    def _getMultiTexCoordP1uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP1uiv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP1uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions18MultiTe'
          'xCoordP1uiv',
      )

    @MultiTexCoordP1ui.GET
    def _getMultiTexCoordP1ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP1ui'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLuint)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP1ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions17MultiTe'
          'xCoordP1ui',
      )

    @TexCoordP4uiv.GET
    def _getTexCoordP4uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP4uiv'.
      """
      #  reads the data member void (*)(GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP4uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions13TexCoor'
          'dP4uiv',
      )

    @TexCoordP4ui.GET
    def _getTexCoordP4ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP4ui'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP4ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions12TexCoor'
          'dP4ui',
      )

    @TexCoordP3uiv.GET
    def _getTexCoordP3uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP3uiv'.
      """
      #  reads the data member void (*)(GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP3uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions13TexCoor'
          'dP3uiv',
      )

    @TexCoordP3ui.GET
    def _getTexCoordP3ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP3ui'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP3ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions12TexCoor'
          'dP3ui',
      )

    @TexCoordP2uiv.GET
    def _getTexCoordP2uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP2uiv'.
      """
      #  reads the data member void (*)(GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP2uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions13TexCoor'
          'dP2uiv',
      )

    @TexCoordP2ui.GET
    def _getTexCoordP2ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP2ui'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP2ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions12TexCoor'
          'dP2ui',
      )

    @TexCoordP1uiv.GET
    def _getTexCoordP1uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP1uiv'.
      """
      #  reads the data member void (*)(GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP1uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions13TexCoor'
          'dP1uiv',
      )

    @TexCoordP1ui.GET
    def _getTexCoordP1ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP1ui'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP1ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions12TexCoor'
          'dP1ui',
      )

    @VertexP4uiv.GET
    def _getVertexP4uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP4uiv'.
      """
      #  reads the data member void (*)(GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP4uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions11VertexP'
          '4uiv',
      )

    @VertexP4ui.GET
    def _getVertexP4ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP4ui'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP4ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions10VertexP'
          '4ui',
      )

    @VertexP3uiv.GET
    def _getVertexP3uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP3uiv'.
      """
      #  reads the data member void (*)(GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP3uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions11VertexP'
          '3uiv',
      )

    @VertexP3ui.GET
    def _getVertexP3ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP3ui'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP3ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions10VertexP'
          '3ui',
      )

    @VertexP2uiv.GET
    def _getVertexP2uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP2uiv'.
      """
      #  reads the data member void (*)(GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP2uiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions11VertexP'
          '2uiv',
      )

    @VertexP2ui.GET
    def _getVertexP2ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP2ui'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP2ui
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions10VertexP'
          '2ui',
      )

    @GetQueryObjectui64v.GET
    def _getGetQueryObjectui64v(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLuint64 *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::GetQueryObjectui64v'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLuint64 *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::GetQueryObjectui64v
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions19GetQuer'
          'yObjectui64v',
      )

    @GetQueryObjecti64v.GET
    def _getGetQueryObjecti64v(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint64 *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::GetQueryObjecti64v'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint64 *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::GetQueryObjecti64v
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions18GetQuer'
          'yObjecti64v',
      )

    @QueryCounter.GET
    def _getQueryCounter(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum)
      QOpenGLFunctions_3_3_CoreBackend::Functions::QueryCounter'.
      """
      #  reads the data member void (*)(GLuint, GLenum)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::QueryCounter
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions12QueryCo'
          'unter',
      )

    @GetSamplerParameterIuiv.GET
    def _getGetSamplerParameterIuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::GetSamplerParameterIuiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLuint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::
      #      GetSamplerParameterIuiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions23GetSamp'
          'lerParameterIuiv',
      )

    @GetSamplerParameterfv.GET
    def _getGetSamplerParameterfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLfloat *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::GetSamplerParameterfv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLfloat *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::
      #      GetSamplerParameterfv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions21GetSamp'
          'lerParameterfv',
      )

    @GetSamplerParameterIiv.GET
    def _getGetSamplerParameterIiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::GetSamplerParameterIiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::
      #      GetSamplerParameterIiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions22GetSamp'
          'lerParameterIiv',
      )

    @GetSamplerParameteriv.GET
    def _getGetSamplerParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::GetSamplerParameteriv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::
      #      GetSamplerParameteriv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions21GetSamp'
          'lerParameteriv',
      )

    @SamplerParameterIuiv.GET
    def _getSamplerParameterIuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameterIuiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::
      #      SamplerParameterIuiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions20Sampler'
          'ParameterIuiv',
      )

    @SamplerParameterIiv.GET
    def _getSamplerParameterIiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, const GLint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameterIiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, const GLint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameterIiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions19Sampler'
          'ParameterIiv',
      )

    @SamplerParameterfv.GET
    def _getSamplerParameterfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, const GLfloat *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameterfv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, const GLfloat *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameterfv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions18Sampler'
          'Parameterfv',
      )

    @SamplerParameterf.GET
    def _getSamplerParameterf(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLfloat)
      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameterf'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLfloat)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameterf
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions17Sampler'
          'Parameterf',
      )

    @SamplerParameteriv.GET
    def _getSamplerParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, const GLint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameteriv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, const GLint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameteriv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions18Sampler'
          'Parameteriv',
      )

    @SamplerParameteri.GET
    def _getSamplerParameteri(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameteri'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameteri
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions17Sampler'
          'Parameteri',
      )

    @BindSampler.GET
    def _getBindSampler(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::BindSampler'.
      """
      #  reads the data member void (*)(GLuint, GLuint)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::BindSampler
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions11BindSam'
          'pler',
      )

    @IsSampler.GET
    def _getIsSampler(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::IsSampler'.
      """
      #  reads the data member GLboolean (*)(GLuint)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::IsSampler
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions9IsSample'
          'r',
      )

    @DeleteSamplers.GET
    def _getDeleteSamplers(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, const GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::DeleteSamplers'.
      """
      #  reads the data member void (*)(GLsizei, const GLuint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::DeleteSamplers
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions14DeleteS'
          'amplers',
      )

    @GenSamplers.GET
    def _getGenSamplers(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::GenSamplers'.
      """
      #  reads the data member void (*)(GLsizei, GLuint *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::GenSamplers
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions11GenSamp'
          'lers',
      )

    @GetFragDataIndex.GET
    def _getGetFragDataIndex(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLint (*)(GLuint, const GLchar *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::GetFragDataIndex'.
      """
      #  reads the data member GLint (*)(GLuint, const GLchar *)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::GetFragDataIndex
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions16GetFrag'
          'DataIndex',
      )

    @BindFragDataLocationIndexed.GET
    def _getBindFragDataLocationIndexed(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLuint, const GLchar
      *)
      QOpenGLFunctions_3_3_CoreBackend::Functions::BindFragDataLocationIndexed'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLuint, const GLchar
      #      *) QOpenGLFunctions_3_3_CoreBackend::Functions::
      #      BindFragDataLocationIndexed
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions27BindFra'
          'gDataLocationIndexed',
      )

    @VertexAttribDivisor.GET
    def _getVertexAttribDivisor(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint)
      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribDivisor'.
      """
      #  reads the data member void (*)(GLuint, GLuint)
      #      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribDivisor
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions19VertexA'
          'ttribDivisor',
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
      Gives a new QOpenGLFunctions_3_3_CoreBackend::Functions made by Qt's
      copy constructor: a C++ QOpenGLFunctions_3_3_CoreBackend::Functions of
      its own, which Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_3_3_CoreBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_3_3_CoreBackend::Functions whole."""
      return QOpenGLFunctions_3_3_CoreBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_3_3_CoreBackend::Functions::Functions()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_3_3_corebackend-functions.html
      """
      #  QOpenGLFunctions_3_3_CoreBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_3_3_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN32QOpenGLFunctions_3_3_CoreBackend9FunctionsC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_3_3_CoreBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_3_3_CoreBackend::Functions::Functions(const
      QOpenGLFunctions_3_3_CoreBackend::Functions &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_3_3_corebackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_3_3_CoreBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_3_3_CoreBackend::Functions, which stays Python's
        own.
      """
      #  QOpenGLFunctions_3_3_CoreBackend::Functions::Functions(const
      #      QOpenGLFunctions_3_3_CoreBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_3_3_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN32QOpenGLFunctions_3_3_CoreBackend9FunctionsC1ERKS0'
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
    Calls Qt's 'Version QOpenGLFunctions_3_3_CoreBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_3_3_corebackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_3_3_CoreBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN32QOpenGLFunctions_3_3_CoreBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_3_3_CoreBackend'

  #  Qt's '~QOpenGLFunctions_3_3_CoreBackend()'. Naming it makes this a value
  #  class: Python owns every C++ QOpenGLFunctions_3_3_CoreBackend behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QOpenGLFunctions_3_3_CoreBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_3_3_CoreBackend:
    """
    Gives a new QOpenGLFunctions_3_3_CoreBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_3_3_CoreBackend of its own, which
    Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_3_3_CoreBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_3_3_CoreBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_3_3_CoreBackend whole."""
    return QOpenGLFunctions_3_3_CoreBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_3_3_CoreBackend) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLFunctions_3_3_CoreBackend::QOpenGLFunctions_3_3_CoreBackend(const
    QOpenGLFunctions_3_3_CoreBackend &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_3_3_corebackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_3_3_CoreBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_3_3_CoreBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_3_3_CoreBackend::
    #      QOpenGLFunctions_3_3_CoreBackend(const
    #      QOpenGLFunctions_3_3_CoreBackend &other)
    self._noteCreation(
        QOpenGLFunctions_3_3_CoreBackend, lambda: Rituals.callFrom(
            'QtOpenGL', 'ritual_ZN32QOpenGLFunctions_3_3_CoreBackendC1ERKS_',
            self._valueOf(other),
        ))

  def init(self) -> None:
    """
    Asks the backend's context, by name, for the address of each function
    of OpenGL 3.3 the class declares, and keeps them in the backend, as Qt's
    private 'void QOpenGLFunctions_3_3_CoreBackend::init()' does, which Qt's
    constructor calls. Written by hand on Qt's code, by the ritual
    'ritual_cute_functions_3_3_core_backend_init': Qt's library has no name
    for it. A function the context has no address for (one the driver
    lacks, or any, where the context is not created) is kept as null, as in
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_3_3_corebackend.html

    Raises
    ------

    RuntimeError
      The backend has no context ('context' is None): Qt would read
      through a null address. Nothing reaches the context.
    """
    #  void QOpenGLFunctions_3_3_CoreBackend::init()
    asked = self.uglySide.call(
        'ritual_cute_functions_3_3_core_backend_init')
    if not asked:
      infoSpec = """The QOpenGLFunctions_3_3_CoreBackend has no context to
      ask for the addresses of its functions: 'context' is None."""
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
