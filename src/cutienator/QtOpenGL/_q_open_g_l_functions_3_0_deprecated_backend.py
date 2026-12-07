"""
QOpenGLFunctions_3_0_DeprecatedBackend binding of the Qt C++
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


class QOpenGLFunctions_3_0_DeprecatedBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_3_0_DeprecatedBackend: a plain
  Python object standing in front of one C++
  QOpenGLFunctions_3_0_DeprecatedBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_3_0_DeprecatedBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_3_0_DeprecatedBackend around as a copy, so
  every C++ QOpenGLFunctions_3_0_DeprecatedBackend behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_3_0_DeprecatedBackend that has a
  ritual and that Python can call so far, 2 names in all: 'versionStatus',
  'init'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLFunctions_3_0_DeprecatedBackend::
    ~QOpenGLFunctions_3_0_DeprecatedBackend()': the destructor: Python
    removes its C++ QOpenGLFunctions_3_0_DeprecatedBackend by it, and has no
    other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on
  'QOpenGLFunctions_3_0_DeprecatedBackend::init()', which Qt's library has no
  name for (the constructor from a QOpenGLContext, whose lines in Qt's header
  call it).

  What to expect
  --------------

  - The C++ QOpenGLFunctions_3_0_DeprecatedBackend is created at the first
    use, not by 'QOpenGLFunctions_3_0_DeprecatedBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_3_0_DeprecatedBackend back gives a
    copy the ritual made for Python, in a new cute
    QOpenGLFunctions_3_0_DeprecatedBackend.
  - Qt's 'init', which Qt's library has no name for, is written by hand, on a
    hand ritual copying Qt's lines: 'backend.init()' asks the context of the
    backend for its functions of OpenGL again, and raises 'RuntimeError'
    where the backend has no context.
  """

  #  The classes Qt writes inside QOpenGLFunctions_3_0_DeprecatedBackend,
  #  each a class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_3_0_DeprecatedBackend::Functions:
    a plain Python object standing in front of one C++
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions.

    C++ hands a QOpenGLFunctions_3_0_DeprecatedBackend::Functions around as a
    copy, so every C++ QOpenGLFunctions_3_0_DeprecatedBackend::Functions
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_3_0_DeprecatedBackend::Functions
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QOpenGLFunctions_3_0_DeprecatedBackend::Functions that
    Python can read are attributes, 20 in all: 'VertexAttribI4usv',
    'VertexAttribI4ubv', 'VertexAttribI4sv', 'VertexAttribI4bv',
    'VertexAttribI4uiv', 'VertexAttribI3uiv', 'VertexAttribI2uiv',
    'VertexAttribI1uiv', 'VertexAttribI4iv', 'VertexAttribI3iv',
    'VertexAttribI2iv', 'VertexAttribI1iv', 'VertexAttribI4ui',
    'VertexAttribI3ui', 'VertexAttribI2ui', 'VertexAttribI1ui',
    'VertexAttribI4i', 'VertexAttribI3i', 'VertexAttribI2i',
    'VertexAttribI1i'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_3_0_DeprecatedBackend::Functions::~Functions()':
      the destructor: Python removes its C++
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions by it, and has no
      other use for it.
    - Qt's 'writes the data member void (*)(GLuint, const GLushort *)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4usv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLubyte *)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4ubv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4sv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLbyte *)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4bv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4uiv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI3uiv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI2uiv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI1uiv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLint *)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4iv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLint *)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI3iv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLint *)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI2iv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLint *)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI1iv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLuint, GLuint,
      GLuint)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4ui': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLuint, GLuint)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI3ui': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI2ui': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI1ui': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4i': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint, GLint)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI3i': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLint)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI2i': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI1i': a
      data member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_3_0_DeprecatedBackend::Functions is created at
      the first use, not by
      'QOpenGLFunctions_3_0_DeprecatedBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_3_0_DeprecatedBackend::Functions
      back gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_3_0_DeprecatedBackend::Functions'

    #  Qt's '~QOpenGLFunctions_3_0_DeprecatedBackend::Functions()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QOpenGLFunctions_3_0_DeprecatedBackend::Functions behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN38QOpenGLFunctions_3_0_DeprecatedBackend9FunctionsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QOpenGLFunctions_3_0_DeprecatedBackend::Functions, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    VertexAttribI4usv = Field()
    VertexAttribI4ubv = Field()
    VertexAttribI4sv = Field()
    VertexAttribI4bv = Field()
    VertexAttribI4uiv = Field()
    VertexAttribI3uiv = Field()
    VertexAttribI2uiv = Field()
    VertexAttribI1uiv = Field()
    VertexAttribI4iv = Field()
    VertexAttribI3iv = Field()
    VertexAttribI2iv = Field()
    VertexAttribI1iv = Field()
    VertexAttribI4ui = Field()
    VertexAttribI3ui = Field()
    VertexAttribI2ui = Field()
    VertexAttribI1ui = Field()
    VertexAttribI4i = Field()
    VertexAttribI3i = Field()
    VertexAttribI2i = Field()
    VertexAttribI1i = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @VertexAttribI4usv.GET
    def _getVertexAttribI4usv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLushort *)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4usv'.
      """
      #  reads the data member void (*)(GLuint, const GLushort *)
      #      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::
      #      VertexAttribI4usv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions17V'
          'ertexAttribI4usv',
      )

    @VertexAttribI4ubv.GET
    def _getVertexAttribI4ubv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLubyte *)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4ubv'.
      """
      #  reads the data member void (*)(GLuint, const GLubyte *)
      #      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::
      #      VertexAttribI4ubv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions17V'
          'ertexAttribI4ubv',
      )

    @VertexAttribI4sv.GET
    def _getVertexAttribI4sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4sv'.
      """
      #  reads the data member void (*)(GLuint, const GLshort *)
      #      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::
      #      VertexAttribI4sv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16V'
          'ertexAttribI4sv',
      )

    @VertexAttribI4bv.GET
    def _getVertexAttribI4bv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLbyte *)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4bv'.
      """
      #  reads the data member void (*)(GLuint, const GLbyte *)
      #      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::
      #      VertexAttribI4bv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16V'
          'ertexAttribI4bv',
      )

    @VertexAttribI4uiv.GET
    def _getVertexAttribI4uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4uiv'.
      """
      #  reads the data member void (*)(GLuint, const GLuint *)
      #      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::
      #      VertexAttribI4uiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions17V'
          'ertexAttribI4uiv',
      )

    @VertexAttribI3uiv.GET
    def _getVertexAttribI3uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI3uiv'.
      """
      #  reads the data member void (*)(GLuint, const GLuint *)
      #      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::
      #      VertexAttribI3uiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions17V'
          'ertexAttribI3uiv',
      )

    @VertexAttribI2uiv.GET
    def _getVertexAttribI2uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI2uiv'.
      """
      #  reads the data member void (*)(GLuint, const GLuint *)
      #      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::
      #      VertexAttribI2uiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions17V'
          'ertexAttribI2uiv',
      )

    @VertexAttribI1uiv.GET
    def _getVertexAttribI1uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI1uiv'.
      """
      #  reads the data member void (*)(GLuint, const GLuint *)
      #      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::
      #      VertexAttribI1uiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions17V'
          'ertexAttribI1uiv',
      )

    @VertexAttribI4iv.GET
    def _getVertexAttribI4iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLint *)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4iv'.
      """
      #  reads the data member void (*)(GLuint, const GLint *)
      #      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::
      #      VertexAttribI4iv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16V'
          'ertexAttribI4iv',
      )

    @VertexAttribI3iv.GET
    def _getVertexAttribI3iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLint *)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI3iv'.
      """
      #  reads the data member void (*)(GLuint, const GLint *)
      #      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::
      #      VertexAttribI3iv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16V'
          'ertexAttribI3iv',
      )

    @VertexAttribI2iv.GET
    def _getVertexAttribI2iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLint *)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI2iv'.
      """
      #  reads the data member void (*)(GLuint, const GLint *)
      #      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::
      #      VertexAttribI2iv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16V'
          'ertexAttribI2iv',
      )

    @VertexAttribI1iv.GET
    def _getVertexAttribI1iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLint *)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI1iv'.
      """
      #  reads the data member void (*)(GLuint, const GLint *)
      #      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::
      #      VertexAttribI1iv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16V'
          'ertexAttribI1iv',
      )

    @VertexAttribI4ui.GET
    def _getVertexAttribI4ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLuint, GLuint,
      GLuint)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4ui'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLuint, GLuint,
      #      GLuint) QOpenGLFunctions_3_0_DeprecatedBackend::Functions::
      #      VertexAttribI4ui
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16V'
          'ertexAttribI4ui',
      )

    @VertexAttribI3ui.GET
    def _getVertexAttribI3ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLuint, GLuint)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI3ui'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLuint, GLuint)
      #      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::
      #      VertexAttribI3ui
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16V'
          'ertexAttribI3ui',
      )

    @VertexAttribI2ui.GET
    def _getVertexAttribI2ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI2ui'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLuint)
      #      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::
      #      VertexAttribI2ui
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16V'
          'ertexAttribI2ui',
      )

    @VertexAttribI1ui.GET
    def _getVertexAttribI1ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI1ui'.
      """
      #  reads the data member void (*)(GLuint, GLuint)
      #      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::
      #      VertexAttribI1ui
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16V'
          'ertexAttribI1ui',
      )

    @VertexAttribI4i.GET
    def _getVertexAttribI4i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint, GLint, GLint)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4i'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint)
      #      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::
      #      VertexAttribI4i
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions15V'
          'ertexAttribI4i',
      )

    @VertexAttribI3i.GET
    def _getVertexAttribI3i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint, GLint)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI3i'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint, GLint)
      #      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::
      #      VertexAttribI3i
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions15V'
          'ertexAttribI3i',
      )

    @VertexAttribI2i.GET
    def _getVertexAttribI2i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLint)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI2i'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLint)
      #      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::
      #      VertexAttribI2i
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions15V'
          'ertexAttribI2i',
      )

    @VertexAttribI1i.GET
    def _getVertexAttribI1i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint)
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI1i'.
      """
      #  reads the data member void (*)(GLuint, GLint)
      #      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::
      #      VertexAttribI1i
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions15V'
          'ertexAttribI1i',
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
      Gives a new QOpenGLFunctions_3_0_DeprecatedBackend::Functions made by
      Qt's copy constructor: a C++
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions of its own, which
      Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_3_0_DeprecatedBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_3_0_DeprecatedBackend::Functions whole."""
      return QOpenGLFunctions_3_0_DeprecatedBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_3_0_DeprecatedBackend::Functions::Functions()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_3_0_deprecatedbackend-functions.html
      """
      #  QOpenGLFunctions_3_0_DeprecatedBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_3_0_DeprecatedBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN38QOpenGLFunctions_3_0_DeprecatedBackend9FunctionsC'
              '1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_3_0_DeprecatedBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_3_0_DeprecatedBackend::Functions::Functions(const
      QOpenGLFunctions_3_0_DeprecatedBackend::Functions &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_3_0_deprecatedbackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_3_0_DeprecatedBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_3_0_DeprecatedBackend::Functions, which stays
        Python's own.
      """
      #  QOpenGLFunctions_3_0_DeprecatedBackend::Functions::Functions(const
      #      QOpenGLFunctions_3_0_DeprecatedBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_3_0_DeprecatedBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN38QOpenGLFunctions_3_0_DeprecatedBackend9FunctionsC'
              '1ERKS0_',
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
    Calls Qt's 'Version
    QOpenGLFunctions_3_0_DeprecatedBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_3_0_deprecatedbackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_3_0_DeprecatedBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN38QOpenGLFunctions_3_0_DeprecatedBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_3_0_DeprecatedBackend'

  #  Qt's '~QOpenGLFunctions_3_0_DeprecatedBackend()'. Naming it makes this a
  #  value class: Python owns every C++
  #  QOpenGLFunctions_3_0_DeprecatedBackend behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN38QOpenGLFunctions_3_0_DeprecatedBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_3_0_DeprecatedBackend:
    """
    Gives a new QOpenGLFunctions_3_0_DeprecatedBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_3_0_DeprecatedBackend of its own,
    which Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_3_0_DeprecatedBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_3_0_DeprecatedBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_3_0_DeprecatedBackend whole."""
    return QOpenGLFunctions_3_0_DeprecatedBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_3_0_DeprecatedBackend) -> None:
    """
    Notes what was given, for Qt's 'QOpenGLFunctions_3_0_DeprecatedBackend::
    QOpenGLFunctions_3_0_DeprecatedBackend(const
    QOpenGLFunctions_3_0_DeprecatedBackend &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_3_0_deprecatedbackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_3_0_DeprecatedBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_3_0_DeprecatedBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_3_0_DeprecatedBackend::
    #      QOpenGLFunctions_3_0_DeprecatedBackend(const
    #      QOpenGLFunctions_3_0_DeprecatedBackend &other)
    self._noteCreation(
        QOpenGLFunctions_3_0_DeprecatedBackend, lambda: Rituals.callFrom(
            'QtOpenGL',
            'ritual_ZN38QOpenGLFunctions_3_0_DeprecatedBackendC1ERKS_',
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
    Calls Qt's 'void QOpenGLFunctions_3_0_DeprecatedBackend::init()': asks
    the context of the backend for the address of each function of OpenGL 3.0
    (deprecated) the backend holds by its name, and keeps it in the backend,
    as Qt's constructor does. Written by hand, on the hand ritual
    'ritual_cute_functions_3_0_deprecated_backend_init', a copy of Qt's
    lines: Qt's library has no name for the function.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_3_0_deprecatedbackend.html

    A context Qt has not created ('QOpenGLContext.create') gives no address
    for any function, and each is then nothing, as in C++.

    Raises
    ------

    RuntimeError
      The backend has no context: Qt would read through a null address.
    """
    #  void QOpenGLFunctions_3_0_DeprecatedBackend::init()
    ritual = 'ritual_cute_functions_3_0_deprecated_backend_init'
    if not self.uglySide.call(ritual):
      infoSpec = """The backend has no context, which
      QOpenGLFunctions_3_0_DeprecatedBackend.init asks for the functions of
      OpenGL."""
      raise RuntimeError(' '.join(infoSpec.split()))
