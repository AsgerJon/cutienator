"""
QOpenGLFunctions_2_0_DeprecatedBackend binding of the Qt C++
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


class QOpenGLFunctions_2_0_DeprecatedBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_2_0_DeprecatedBackend: a plain
  Python object standing in front of one C++
  QOpenGLFunctions_2_0_DeprecatedBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_2_0_DeprecatedBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_2_0_DeprecatedBackend around as a copy, so
  every C++ QOpenGLFunctions_2_0_DeprecatedBackend behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_2_0_DeprecatedBackend that has a
  ritual and that Python can call so far, 2 names in all: 'versionStatus',
  'init'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLFunctions_2_0_DeprecatedBackend::
    ~QOpenGLFunctions_2_0_DeprecatedBackend()': the destructor: Python
    removes its C++ QOpenGLFunctions_2_0_DeprecatedBackend by it, and has no
    other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on
  'QOpenGLFunctions_2_0_DeprecatedBackend::init()', which Qt's library has no
  name for (the constructor from a QOpenGLContext, whose lines in Qt's header
  call it).

  What to expect
  --------------

  - The C++ QOpenGLFunctions_2_0_DeprecatedBackend is created at the first
    use, not by 'QOpenGLFunctions_2_0_DeprecatedBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_2_0_DeprecatedBackend back gives a
    copy the ritual made for Python, in a new cute
    QOpenGLFunctions_2_0_DeprecatedBackend.
  - Qt's 'init', which Qt's library has no name for, is written by hand, on a
    hand ritual copying Qt's lines: 'backend.init()' asks the context of the
    backend for its functions of OpenGL again, and raises 'RuntimeError'
    where the backend has no context.
  """

  #  The classes Qt writes inside QOpenGLFunctions_2_0_DeprecatedBackend,
  #  each a class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_2_0_DeprecatedBackend::Functions:
    a plain Python object standing in front of one C++
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions.

    C++ hands a QOpenGLFunctions_2_0_DeprecatedBackend::Functions around as a
    copy, so every C++ QOpenGLFunctions_2_0_DeprecatedBackend::Functions
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_2_0_DeprecatedBackend::Functions
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QOpenGLFunctions_2_0_DeprecatedBackend::Functions that
    Python can read are attributes, 36 in all: 'VertexAttrib4usv',
    'VertexAttrib4uiv', 'VertexAttrib4ubv', 'VertexAttrib4sv',
    'VertexAttrib4s', 'VertexAttrib4iv', 'VertexAttrib4fv', 'VertexAttrib4f',
    'VertexAttrib4dv', 'VertexAttrib4d', 'VertexAttrib4bv',
    'VertexAttrib4Nusv', 'VertexAttrib4Nuiv', 'VertexAttrib4Nubv',
    'VertexAttrib4Nub', 'VertexAttrib4Nsv', 'VertexAttrib4Niv',
    'VertexAttrib4Nbv', 'VertexAttrib3sv', 'VertexAttrib3s',
    'VertexAttrib3fv', 'VertexAttrib3f', 'VertexAttrib3dv', 'VertexAttrib3d',
    'VertexAttrib2sv', 'VertexAttrib2s', 'VertexAttrib2fv', 'VertexAttrib2f',
    'VertexAttrib2dv', 'VertexAttrib2d', 'VertexAttrib1sv', 'VertexAttrib1s',
    'VertexAttrib1fv', 'VertexAttrib1f', 'VertexAttrib1dv', 'VertexAttrib1d';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_2_0_DeprecatedBackend::Functions::~Functions()':
      the destructor: Python removes its C++
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions by it, and has no
      other use for it.
    - Qt's 'writes the data member void (*)(GLuint, const GLushort *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4usv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4uiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLubyte *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4ubv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4sv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLshort, GLshort,
      GLshort, GLshort)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4s': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLint *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4iv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLfloat, GLfloat,
      GLfloat, GLfloat)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4f': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4dv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLdouble, GLdouble,
      GLdouble, GLdouble)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4d': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLbyte *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4bv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLushort *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nusv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nuiv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLubyte *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nubv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLubyte, GLubyte,
      GLubyte, GLubyte)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nub': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nsv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLint *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Niv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLbyte *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nbv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3sv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLshort, GLshort,
      GLshort)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3s': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLfloat, GLfloat,
      GLfloat)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3f': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3dv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLdouble, GLdouble,
      GLdouble)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3d': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2sv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLshort, GLshort)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2s': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLfloat, GLfloat)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2f': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2dv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLdouble, GLdouble)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2d': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1sv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLshort)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1s': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLfloat)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1f': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1dv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLdouble)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1d': a
      data member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_2_0_DeprecatedBackend::Functions is created at
      the first use, not by
      'QOpenGLFunctions_2_0_DeprecatedBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_2_0_DeprecatedBackend::Functions
      back gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_2_0_DeprecatedBackend::Functions'

    #  Qt's '~QOpenGLFunctions_2_0_DeprecatedBackend::Functions()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QOpenGLFunctions_2_0_DeprecatedBackend::Functions behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN38QOpenGLFunctions_2_0_DeprecatedBackend9FunctionsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QOpenGLFunctions_2_0_DeprecatedBackend::Functions, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    VertexAttrib4usv = Field()
    VertexAttrib4uiv = Field()
    VertexAttrib4ubv = Field()
    VertexAttrib4sv = Field()
    VertexAttrib4s = Field()
    VertexAttrib4iv = Field()
    VertexAttrib4fv = Field()
    VertexAttrib4f = Field()
    VertexAttrib4dv = Field()
    VertexAttrib4d = Field()
    VertexAttrib4bv = Field()
    VertexAttrib4Nusv = Field()
    VertexAttrib4Nuiv = Field()
    VertexAttrib4Nubv = Field()
    VertexAttrib4Nub = Field()
    VertexAttrib4Nsv = Field()
    VertexAttrib4Niv = Field()
    VertexAttrib4Nbv = Field()
    VertexAttrib3sv = Field()
    VertexAttrib3s = Field()
    VertexAttrib3fv = Field()
    VertexAttrib3f = Field()
    VertexAttrib3dv = Field()
    VertexAttrib3d = Field()
    VertexAttrib2sv = Field()
    VertexAttrib2s = Field()
    VertexAttrib2fv = Field()
    VertexAttrib2f = Field()
    VertexAttrib2dv = Field()
    VertexAttrib2d = Field()
    VertexAttrib1sv = Field()
    VertexAttrib1s = Field()
    VertexAttrib1fv = Field()
    VertexAttrib1f = Field()
    VertexAttrib1dv = Field()
    VertexAttrib1d = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @VertexAttrib4usv.GET
    def _getVertexAttrib4usv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLushort *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4usv'.
      """
      #  reads the data member void (*)(GLuint, const GLushort *)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib4usv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions16V'
          'ertexAttrib4usv',
      )

    @VertexAttrib4uiv.GET
    def _getVertexAttrib4uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4uiv'.
      """
      #  reads the data member void (*)(GLuint, const GLuint *)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib4uiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions16V'
          'ertexAttrib4uiv',
      )

    @VertexAttrib4ubv.GET
    def _getVertexAttrib4ubv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLubyte *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4ubv'.
      """
      #  reads the data member void (*)(GLuint, const GLubyte *)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib4ubv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions16V'
          'ertexAttrib4ubv',
      )

    @VertexAttrib4sv.GET
    def _getVertexAttrib4sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4sv'.
      """
      #  reads the data member void (*)(GLuint, const GLshort *)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib4sv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15V'
          'ertexAttrib4sv',
      )

    @VertexAttrib4s.GET
    def _getVertexAttrib4s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLshort, GLshort, GLshort,
      GLshort)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4s'.
      """
      #  reads the data member void (*)(GLuint, GLshort, GLshort, GLshort,
      #      GLshort) QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib4s
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14V'
          'ertexAttrib4s',
      )

    @VertexAttrib4iv.GET
    def _getVertexAttrib4iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLint *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4iv'.
      """
      #  reads the data member void (*)(GLuint, const GLint *)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib4iv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15V'
          'ertexAttrib4iv',
      )

    @VertexAttrib4fv.GET
    def _getVertexAttrib4fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4fv'.
      """
      #  reads the data member void (*)(GLuint, const GLfloat *)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib4fv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15V'
          'ertexAttrib4fv',
      )

    @VertexAttrib4f.GET
    def _getVertexAttrib4f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLfloat, GLfloat, GLfloat,
      GLfloat)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4f'.
      """
      #  reads the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat,
      #      GLfloat) QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib4f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14V'
          'ertexAttrib4f',
      )

    @VertexAttrib4dv.GET
    def _getVertexAttrib4dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4dv'.
      """
      #  reads the data member void (*)(GLuint, const GLdouble *)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib4dv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15V'
          'ertexAttrib4dv',
      )

    @VertexAttrib4d.GET
    def _getVertexAttrib4d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLdouble, GLdouble, GLdouble,
      GLdouble)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4d'.
      """
      #  reads the data member void (*)(GLuint, GLdouble, GLdouble, GLdouble,
      #      GLdouble) QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib4d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14V'
          'ertexAttrib4d',
      )

    @VertexAttrib4bv.GET
    def _getVertexAttrib4bv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLbyte *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4bv'.
      """
      #  reads the data member void (*)(GLuint, const GLbyte *)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib4bv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15V'
          'ertexAttrib4bv',
      )

    @VertexAttrib4Nusv.GET
    def _getVertexAttrib4Nusv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLushort *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nusv'.
      """
      #  reads the data member void (*)(GLuint, const GLushort *)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib4Nusv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions17V'
          'ertexAttrib4Nusv',
      )

    @VertexAttrib4Nuiv.GET
    def _getVertexAttrib4Nuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nuiv'.
      """
      #  reads the data member void (*)(GLuint, const GLuint *)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib4Nuiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions17V'
          'ertexAttrib4Nuiv',
      )

    @VertexAttrib4Nubv.GET
    def _getVertexAttrib4Nubv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLubyte *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nubv'.
      """
      #  reads the data member void (*)(GLuint, const GLubyte *)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib4Nubv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions17V'
          'ertexAttrib4Nubv',
      )

    @VertexAttrib4Nub.GET
    def _getVertexAttrib4Nub(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLubyte, GLubyte, GLubyte,
      GLubyte)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nub'.
      """
      #  reads the data member void (*)(GLuint, GLubyte, GLubyte, GLubyte,
      #      GLubyte) QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib4Nub
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions16V'
          'ertexAttrib4Nub',
      )

    @VertexAttrib4Nsv.GET
    def _getVertexAttrib4Nsv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nsv'.
      """
      #  reads the data member void (*)(GLuint, const GLshort *)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib4Nsv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions16V'
          'ertexAttrib4Nsv',
      )

    @VertexAttrib4Niv.GET
    def _getVertexAttrib4Niv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLint *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Niv'.
      """
      #  reads the data member void (*)(GLuint, const GLint *)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib4Niv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions16V'
          'ertexAttrib4Niv',
      )

    @VertexAttrib4Nbv.GET
    def _getVertexAttrib4Nbv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLbyte *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nbv'.
      """
      #  reads the data member void (*)(GLuint, const GLbyte *)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib4Nbv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions16V'
          'ertexAttrib4Nbv',
      )

    @VertexAttrib3sv.GET
    def _getVertexAttrib3sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3sv'.
      """
      #  reads the data member void (*)(GLuint, const GLshort *)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib3sv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15V'
          'ertexAttrib3sv',
      )

    @VertexAttrib3s.GET
    def _getVertexAttrib3s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLshort, GLshort, GLshort)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3s'.
      """
      #  reads the data member void (*)(GLuint, GLshort, GLshort, GLshort)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib3s
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14V'
          'ertexAttrib3s',
      )

    @VertexAttrib3fv.GET
    def _getVertexAttrib3fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3fv'.
      """
      #  reads the data member void (*)(GLuint, const GLfloat *)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib3fv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15V'
          'ertexAttrib3fv',
      )

    @VertexAttrib3f.GET
    def _getVertexAttrib3f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3f'.
      """
      #  reads the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib3f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14V'
          'ertexAttrib3f',
      )

    @VertexAttrib3dv.GET
    def _getVertexAttrib3dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3dv'.
      """
      #  reads the data member void (*)(GLuint, const GLdouble *)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib3dv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15V'
          'ertexAttrib3dv',
      )

    @VertexAttrib3d.GET
    def _getVertexAttrib3d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3d'.
      """
      #  reads the data member void (*)(GLuint, GLdouble, GLdouble, GLdouble)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib3d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14V'
          'ertexAttrib3d',
      )

    @VertexAttrib2sv.GET
    def _getVertexAttrib2sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2sv'.
      """
      #  reads the data member void (*)(GLuint, const GLshort *)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib2sv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15V'
          'ertexAttrib2sv',
      )

    @VertexAttrib2s.GET
    def _getVertexAttrib2s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLshort, GLshort)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2s'.
      """
      #  reads the data member void (*)(GLuint, GLshort, GLshort)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib2s
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14V'
          'ertexAttrib2s',
      )

    @VertexAttrib2fv.GET
    def _getVertexAttrib2fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2fv'.
      """
      #  reads the data member void (*)(GLuint, const GLfloat *)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib2fv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15V'
          'ertexAttrib2fv',
      )

    @VertexAttrib2f.GET
    def _getVertexAttrib2f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLfloat, GLfloat)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2f'.
      """
      #  reads the data member void (*)(GLuint, GLfloat, GLfloat)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib2f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14V'
          'ertexAttrib2f',
      )

    @VertexAttrib2dv.GET
    def _getVertexAttrib2dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2dv'.
      """
      #  reads the data member void (*)(GLuint, const GLdouble *)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib2dv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15V'
          'ertexAttrib2dv',
      )

    @VertexAttrib2d.GET
    def _getVertexAttrib2d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLdouble, GLdouble)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2d'.
      """
      #  reads the data member void (*)(GLuint, GLdouble, GLdouble)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib2d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14V'
          'ertexAttrib2d',
      )

    @VertexAttrib1sv.GET
    def _getVertexAttrib1sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1sv'.
      """
      #  reads the data member void (*)(GLuint, const GLshort *)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib1sv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15V'
          'ertexAttrib1sv',
      )

    @VertexAttrib1s.GET
    def _getVertexAttrib1s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLshort)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1s'.
      """
      #  reads the data member void (*)(GLuint, GLshort)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib1s
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14V'
          'ertexAttrib1s',
      )

    @VertexAttrib1fv.GET
    def _getVertexAttrib1fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1fv'.
      """
      #  reads the data member void (*)(GLuint, const GLfloat *)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib1fv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15V'
          'ertexAttrib1fv',
      )

    @VertexAttrib1f.GET
    def _getVertexAttrib1f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLfloat)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1f'.
      """
      #  reads the data member void (*)(GLuint, GLfloat)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib1f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14V'
          'ertexAttrib1f',
      )

    @VertexAttrib1dv.GET
    def _getVertexAttrib1dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1dv'.
      """
      #  reads the data member void (*)(GLuint, const GLdouble *)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib1dv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15V'
          'ertexAttrib1dv',
      )

    @VertexAttrib1d.GET
    def _getVertexAttrib1d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLdouble)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1d'.
      """
      #  reads the data member void (*)(GLuint, GLdouble)
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::
      #      VertexAttrib1d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14V'
          'ertexAttrib1d',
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
      Gives a new QOpenGLFunctions_2_0_DeprecatedBackend::Functions made by
      Qt's copy constructor: a C++
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions of its own, which
      Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_2_0_DeprecatedBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_2_0_DeprecatedBackend::Functions whole."""
      return QOpenGLFunctions_2_0_DeprecatedBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_2_0_DeprecatedBackend::Functions::Functions()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_2_0_deprecatedbackend-functions.html
      """
      #  QOpenGLFunctions_2_0_DeprecatedBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_2_0_DeprecatedBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN38QOpenGLFunctions_2_0_DeprecatedBackend9FunctionsC'
              '1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_2_0_DeprecatedBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_2_0_DeprecatedBackend::Functions::Functions(const
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_2_0_deprecatedbackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_2_0_DeprecatedBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_2_0_DeprecatedBackend::Functions, which stays
        Python's own.
      """
      #  QOpenGLFunctions_2_0_DeprecatedBackend::Functions::Functions(const
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_2_0_DeprecatedBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN38QOpenGLFunctions_2_0_DeprecatedBackend9FunctionsC'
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
    QOpenGLFunctions_2_0_DeprecatedBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_0_deprecatedbackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_2_0_DeprecatedBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN38QOpenGLFunctions_2_0_DeprecatedBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_2_0_DeprecatedBackend'

  #  Qt's '~QOpenGLFunctions_2_0_DeprecatedBackend()'. Naming it makes this a
  #  value class: Python owns every C++
  #  QOpenGLFunctions_2_0_DeprecatedBackend behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN38QOpenGLFunctions_2_0_DeprecatedBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_2_0_DeprecatedBackend:
    """
    Gives a new QOpenGLFunctions_2_0_DeprecatedBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_2_0_DeprecatedBackend of its own,
    which Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_2_0_DeprecatedBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_2_0_DeprecatedBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_2_0_DeprecatedBackend whole."""
    return QOpenGLFunctions_2_0_DeprecatedBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_2_0_DeprecatedBackend) -> None:
    """
    Notes what was given, for Qt's 'QOpenGLFunctions_2_0_DeprecatedBackend::
    QOpenGLFunctions_2_0_DeprecatedBackend(const
    QOpenGLFunctions_2_0_DeprecatedBackend &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_0_deprecatedbackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_2_0_DeprecatedBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_2_0_DeprecatedBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_2_0_DeprecatedBackend::
    #      QOpenGLFunctions_2_0_DeprecatedBackend(const
    #      QOpenGLFunctions_2_0_DeprecatedBackend &other)
    self._noteCreation(
        QOpenGLFunctions_2_0_DeprecatedBackend, lambda: Rituals.callFrom(
            'QtOpenGL',
            'ritual_ZN38QOpenGLFunctions_2_0_DeprecatedBackendC1ERKS_',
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
    Calls Qt's 'void QOpenGLFunctions_2_0_DeprecatedBackend::init()': asks
    the context of the backend for the address of each function of OpenGL 2.0
    (deprecated) the backend holds by its name, and keeps it in the backend,
    as Qt's constructor does. Written by hand, on the hand ritual
    'ritual_cute_functions_2_0_deprecated_backend_init', a copy of Qt's
    lines: Qt's library has no name for the function.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_0_deprecatedbackend.html

    A context Qt has not created ('QOpenGLContext.create') gives no address
    for any function, and each is then nothing, as in C++.

    Raises
    ------

    RuntimeError
      The backend has no context: Qt would read through a null address.
    """
    #  void QOpenGLFunctions_2_0_DeprecatedBackend::init()
    ritual = 'ritual_cute_functions_2_0_deprecated_backend_init'
    if not self.uglySide.call(ritual):
      infoSpec = """The backend has no context, which
      QOpenGLFunctions_2_0_DeprecatedBackend.init asks for the functions of
      OpenGL."""
      raise RuntimeError(' '.join(infoSpec.split()))
