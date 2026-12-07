"""
QOpenGLFunctions_1_3_DeprecatedBackend binding of the Qt C++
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


class QOpenGLFunctions_1_3_DeprecatedBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_1_3_DeprecatedBackend: a plain
  Python object standing in front of one C++
  QOpenGLFunctions_1_3_DeprecatedBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_1_3_DeprecatedBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_1_3_DeprecatedBackend around as a copy, so
  every C++ QOpenGLFunctions_1_3_DeprecatedBackend behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_1_3_DeprecatedBackend that has a
  ritual and that Python can call so far, 2 names in all: 'versionStatus',
  'init'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLFunctions_1_3_DeprecatedBackend::
    ~QOpenGLFunctions_1_3_DeprecatedBackend()': the destructor: Python
    removes its C++ QOpenGLFunctions_1_3_DeprecatedBackend by it, and has no
    other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on
  'QOpenGLFunctions_1_3_DeprecatedBackend::init()', which Qt's library has no
  name for (the constructor from a QOpenGLContext, whose lines in Qt's header
  call it).

  What to expect
  --------------

  - The C++ QOpenGLFunctions_1_3_DeprecatedBackend is created at the first
    use, not by 'QOpenGLFunctions_1_3_DeprecatedBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_1_3_DeprecatedBackend back gives a
    copy the ritual made for Python, in a new cute
    QOpenGLFunctions_1_3_DeprecatedBackend.
  - Qt's 'init', which Qt's library has no name for, is written by hand, on a
    hand ritual copying Qt's lines: 'backend.init()' asks the context of the
    backend for its functions of OpenGL again, and raises 'RuntimeError'
    where the backend has no context.
  """

  #  The classes Qt writes inside QOpenGLFunctions_1_3_DeprecatedBackend,
  #  each a class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_1_3_DeprecatedBackend::Functions:
    a plain Python object standing in front of one C++
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions.

    C++ hands a QOpenGLFunctions_1_3_DeprecatedBackend::Functions around as a
    copy, so every C++ QOpenGLFunctions_1_3_DeprecatedBackend::Functions
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_1_3_DeprecatedBackend::Functions
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QOpenGLFunctions_1_3_DeprecatedBackend::Functions that
    Python can read are attributes, 37 in all: 'MultTransposeMatrixd',
    'MultTransposeMatrixf', 'LoadTransposeMatrixd', 'LoadTransposeMatrixf',
    'MultiTexCoord4sv', 'MultiTexCoord4s', 'MultiTexCoord4iv',
    'MultiTexCoord4i', 'MultiTexCoord4fv', 'MultiTexCoord4f',
    'MultiTexCoord4dv', 'MultiTexCoord4d', 'MultiTexCoord3sv',
    'MultiTexCoord3s', 'MultiTexCoord3iv', 'MultiTexCoord3i',
    'MultiTexCoord3fv', 'MultiTexCoord3f', 'MultiTexCoord3dv',
    'MultiTexCoord3d', 'MultiTexCoord2sv', 'MultiTexCoord2s',
    'MultiTexCoord2iv', 'MultiTexCoord2i', 'MultiTexCoord2fv',
    'MultiTexCoord2f', 'MultiTexCoord2dv', 'MultiTexCoord2d',
    'MultiTexCoord1sv', 'MultiTexCoord1s', 'MultiTexCoord1iv',
    'MultiTexCoord1i', 'MultiTexCoord1fv', 'MultiTexCoord1f',
    'MultiTexCoord1dv', 'MultiTexCoord1d', 'ClientActiveTexture'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_1_3_DeprecatedBackend::Functions::~Functions()':
      the destructor: Python removes its C++
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions by it, and has no
      other use for it.
    - Qt's 'writes the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      MultTransposeMatrixd': a data member of a type Python has no way to
      hand over yet.
    - Qt's 'writes the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      MultTransposeMatrixf': a data member of a type Python has no way to
      hand over yet.
    - Qt's 'writes the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      LoadTransposeMatrixd': a data member of a type Python has no way to
      hand over yet.
    - Qt's 'writes the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      LoadTransposeMatrixf': a data member of a type Python has no way to
      hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLshort *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4sv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLshort, GLshort,
      GLshort, GLshort)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4s': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLint *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4iv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLint,
      GLint)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4i': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLfloat *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLfloat, GLfloat,
      GLfloat, GLfloat)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4f': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLdouble *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4dv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLdouble, GLdouble,
      GLdouble, GLdouble)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4d': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLshort *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3sv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLshort, GLshort,
      GLshort)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3s': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLint *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3iv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLint)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3i': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLfloat *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLfloat, GLfloat,
      GLfloat)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3f': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLdouble *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3dv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLdouble, GLdouble,
      GLdouble)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3d': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLshort *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2sv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLshort, GLshort)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2s': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLint *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2iv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLint)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2i': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLfloat *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLfloat, GLfloat)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2f': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLdouble *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2dv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLdouble, GLdouble)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2d': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLshort *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1sv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLshort)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1s': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLint *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1iv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1i': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLfloat *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLfloat)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1f': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLdouble *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1dv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLdouble)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1d': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      ClientActiveTexture': a data member of a type Python has no way to hand
      over yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_1_3_DeprecatedBackend::Functions is created at
      the first use, not by
      'QOpenGLFunctions_1_3_DeprecatedBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_1_3_DeprecatedBackend::Functions
      back gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_1_3_DeprecatedBackend::Functions'

    #  Qt's '~QOpenGLFunctions_1_3_DeprecatedBackend::Functions()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QOpenGLFunctions_1_3_DeprecatedBackend::Functions behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN38QOpenGLFunctions_1_3_DeprecatedBackend9FunctionsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QOpenGLFunctions_1_3_DeprecatedBackend::Functions, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    MultTransposeMatrixd = Field()
    MultTransposeMatrixf = Field()
    LoadTransposeMatrixd = Field()
    LoadTransposeMatrixf = Field()
    MultiTexCoord4sv = Field()
    MultiTexCoord4s = Field()
    MultiTexCoord4iv = Field()
    MultiTexCoord4i = Field()
    MultiTexCoord4fv = Field()
    MultiTexCoord4f = Field()
    MultiTexCoord4dv = Field()
    MultiTexCoord4d = Field()
    MultiTexCoord3sv = Field()
    MultiTexCoord3s = Field()
    MultiTexCoord3iv = Field()
    MultiTexCoord3i = Field()
    MultiTexCoord3fv = Field()
    MultiTexCoord3f = Field()
    MultiTexCoord3dv = Field()
    MultiTexCoord3d = Field()
    MultiTexCoord2sv = Field()
    MultiTexCoord2s = Field()
    MultiTexCoord2iv = Field()
    MultiTexCoord2i = Field()
    MultiTexCoord2fv = Field()
    MultiTexCoord2f = Field()
    MultiTexCoord2dv = Field()
    MultiTexCoord2d = Field()
    MultiTexCoord1sv = Field()
    MultiTexCoord1s = Field()
    MultiTexCoord1iv = Field()
    MultiTexCoord1i = Field()
    MultiTexCoord1fv = Field()
    MultiTexCoord1f = Field()
    MultiTexCoord1dv = Field()
    MultiTexCoord1d = Field()
    ClientActiveTexture = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @MultTransposeMatrixd.GET
    def _getMultTransposeMatrixd(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLdouble *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultTransposeMatrixd'.
      """
      #  reads the data member void (*)(const GLdouble *)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultTransposeMatrixd
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions20M'
          'ultTransposeMatrixd',
      )

    @MultTransposeMatrixf.GET
    def _getMultTransposeMatrixf(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLfloat *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultTransposeMatrixf'.
      """
      #  reads the data member void (*)(const GLfloat *)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultTransposeMatrixf
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions20M'
          'ultTransposeMatrixf',
      )

    @LoadTransposeMatrixd.GET
    def _getLoadTransposeMatrixd(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLdouble *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::LoadTransposeMatrixd'.
      """
      #  reads the data member void (*)(const GLdouble *)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      LoadTransposeMatrixd
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions20L'
          'oadTransposeMatrixd',
      )

    @LoadTransposeMatrixf.GET
    def _getLoadTransposeMatrixf(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLfloat *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::LoadTransposeMatrixf'.
      """
      #  reads the data member void (*)(const GLfloat *)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      LoadTransposeMatrixf
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions20L'
          'oadTransposeMatrixf',
      )

    @MultiTexCoord4sv.GET
    def _getMultiTexCoord4sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLshort *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4sv'.
      """
      #  reads the data member void (*)(GLenum, const GLshort *)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord4sv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16M'
          'ultiTexCoord4sv',
      )

    @MultiTexCoord4s.GET
    def _getMultiTexCoord4s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLshort, GLshort, GLshort,
      GLshort)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4s'.
      """
      #  reads the data member void (*)(GLenum, GLshort, GLshort, GLshort,
      #      GLshort) QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord4s
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15M'
          'ultiTexCoord4s',
      )

    @MultiTexCoord4iv.GET
    def _getMultiTexCoord4iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLint *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4iv'.
      """
      #  reads the data member void (*)(GLenum, const GLint *)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord4iv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16M'
          'ultiTexCoord4iv',
      )

    @MultiTexCoord4i.GET
    def _getMultiTexCoord4i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLint, GLint)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4i'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLint)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord4i
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15M'
          'ultiTexCoord4i',
      )

    @MultiTexCoord4fv.GET
    def _getMultiTexCoord4fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLfloat *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4fv'.
      """
      #  reads the data member void (*)(GLenum, const GLfloat *)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord4fv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16M'
          'ultiTexCoord4fv',
      )

    @MultiTexCoord4f.GET
    def _getMultiTexCoord4f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLfloat, GLfloat, GLfloat,
      GLfloat)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4f'.
      """
      #  reads the data member void (*)(GLenum, GLfloat, GLfloat, GLfloat,
      #      GLfloat) QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord4f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15M'
          'ultiTexCoord4f',
      )

    @MultiTexCoord4dv.GET
    def _getMultiTexCoord4dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLdouble *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4dv'.
      """
      #  reads the data member void (*)(GLenum, const GLdouble *)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord4dv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16M'
          'ultiTexCoord4dv',
      )

    @MultiTexCoord4d.GET
    def _getMultiTexCoord4d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLdouble, GLdouble, GLdouble,
      GLdouble)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4d'.
      """
      #  reads the data member void (*)(GLenum, GLdouble, GLdouble, GLdouble,
      #      GLdouble) QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord4d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15M'
          'ultiTexCoord4d',
      )

    @MultiTexCoord3sv.GET
    def _getMultiTexCoord3sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLshort *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3sv'.
      """
      #  reads the data member void (*)(GLenum, const GLshort *)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord3sv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16M'
          'ultiTexCoord3sv',
      )

    @MultiTexCoord3s.GET
    def _getMultiTexCoord3s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3s'.
      """
      #  reads the data member void (*)(GLenum, GLshort, GLshort, GLshort)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord3s
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15M'
          'ultiTexCoord3s',
      )

    @MultiTexCoord3iv.GET
    def _getMultiTexCoord3iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLint *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3iv'.
      """
      #  reads the data member void (*)(GLenum, const GLint *)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord3iv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16M'
          'ultiTexCoord3iv',
      )

    @MultiTexCoord3i.GET
    def _getMultiTexCoord3i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLint)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3i'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLint, GLint)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord3i
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15M'
          'ultiTexCoord3i',
      )

    @MultiTexCoord3fv.GET
    def _getMultiTexCoord3fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLfloat *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3fv'.
      """
      #  reads the data member void (*)(GLenum, const GLfloat *)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord3fv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16M'
          'ultiTexCoord3fv',
      )

    @MultiTexCoord3f.GET
    def _getMultiTexCoord3f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3f'.
      """
      #  reads the data member void (*)(GLenum, GLfloat, GLfloat, GLfloat)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord3f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15M'
          'ultiTexCoord3f',
      )

    @MultiTexCoord3dv.GET
    def _getMultiTexCoord3dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLdouble *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3dv'.
      """
      #  reads the data member void (*)(GLenum, const GLdouble *)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord3dv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16M'
          'ultiTexCoord3dv',
      )

    @MultiTexCoord3d.GET
    def _getMultiTexCoord3d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3d'.
      """
      #  reads the data member void (*)(GLenum, GLdouble, GLdouble, GLdouble)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord3d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15M'
          'ultiTexCoord3d',
      )

    @MultiTexCoord2sv.GET
    def _getMultiTexCoord2sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLshort *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2sv'.
      """
      #  reads the data member void (*)(GLenum, const GLshort *)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord2sv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16M'
          'ultiTexCoord2sv',
      )

    @MultiTexCoord2s.GET
    def _getMultiTexCoord2s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLshort, GLshort)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2s'.
      """
      #  reads the data member void (*)(GLenum, GLshort, GLshort)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord2s
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15M'
          'ultiTexCoord2s',
      )

    @MultiTexCoord2iv.GET
    def _getMultiTexCoord2iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLint *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2iv'.
      """
      #  reads the data member void (*)(GLenum, const GLint *)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord2iv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16M'
          'ultiTexCoord2iv',
      )

    @MultiTexCoord2i.GET
    def _getMultiTexCoord2i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLint)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2i'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLint)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord2i
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15M'
          'ultiTexCoord2i',
      )

    @MultiTexCoord2fv.GET
    def _getMultiTexCoord2fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLfloat *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2fv'.
      """
      #  reads the data member void (*)(GLenum, const GLfloat *)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord2fv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16M'
          'ultiTexCoord2fv',
      )

    @MultiTexCoord2f.GET
    def _getMultiTexCoord2f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLfloat, GLfloat)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2f'.
      """
      #  reads the data member void (*)(GLenum, GLfloat, GLfloat)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord2f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15M'
          'ultiTexCoord2f',
      )

    @MultiTexCoord2dv.GET
    def _getMultiTexCoord2dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLdouble *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2dv'.
      """
      #  reads the data member void (*)(GLenum, const GLdouble *)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord2dv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16M'
          'ultiTexCoord2dv',
      )

    @MultiTexCoord2d.GET
    def _getMultiTexCoord2d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLdouble, GLdouble)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2d'.
      """
      #  reads the data member void (*)(GLenum, GLdouble, GLdouble)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord2d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15M'
          'ultiTexCoord2d',
      )

    @MultiTexCoord1sv.GET
    def _getMultiTexCoord1sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLshort *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1sv'.
      """
      #  reads the data member void (*)(GLenum, const GLshort *)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord1sv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16M'
          'ultiTexCoord1sv',
      )

    @MultiTexCoord1s.GET
    def _getMultiTexCoord1s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLshort)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1s'.
      """
      #  reads the data member void (*)(GLenum, GLshort)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord1s
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15M'
          'ultiTexCoord1s',
      )

    @MultiTexCoord1iv.GET
    def _getMultiTexCoord1iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLint *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1iv'.
      """
      #  reads the data member void (*)(GLenum, const GLint *)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord1iv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16M'
          'ultiTexCoord1iv',
      )

    @MultiTexCoord1i.GET
    def _getMultiTexCoord1i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1i'.
      """
      #  reads the data member void (*)(GLenum, GLint)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord1i
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15M'
          'ultiTexCoord1i',
      )

    @MultiTexCoord1fv.GET
    def _getMultiTexCoord1fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLfloat *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1fv'.
      """
      #  reads the data member void (*)(GLenum, const GLfloat *)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord1fv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16M'
          'ultiTexCoord1fv',
      )

    @MultiTexCoord1f.GET
    def _getMultiTexCoord1f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLfloat)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1f'.
      """
      #  reads the data member void (*)(GLenum, GLfloat)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord1f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15M'
          'ultiTexCoord1f',
      )

    @MultiTexCoord1dv.GET
    def _getMultiTexCoord1dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLdouble *)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1dv'.
      """
      #  reads the data member void (*)(GLenum, const GLdouble *)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord1dv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16M'
          'ultiTexCoord1dv',
      )

    @MultiTexCoord1d.GET
    def _getMultiTexCoord1d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLdouble)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1d'.
      """
      #  reads the data member void (*)(GLenum, GLdouble)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      MultiTexCoord1d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15M'
          'ultiTexCoord1d',
      )

    @ClientActiveTexture.GET
    def _getClientActiveTexture(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::ClientActiveTexture'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::
      #      ClientActiveTexture
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions19C'
          'lientActiveTexture',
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
      Gives a new QOpenGLFunctions_1_3_DeprecatedBackend::Functions made by
      Qt's copy constructor: a C++
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions of its own, which
      Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_1_3_DeprecatedBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_1_3_DeprecatedBackend::Functions whole."""
      return QOpenGLFunctions_1_3_DeprecatedBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_1_3_DeprecatedBackend::Functions::Functions()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_1_3_deprecatedbackend-functions.html
      """
      #  QOpenGLFunctions_1_3_DeprecatedBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_1_3_DeprecatedBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN38QOpenGLFunctions_1_3_DeprecatedBackend9FunctionsC'
              '1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_1_3_DeprecatedBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_1_3_DeprecatedBackend::Functions::Functions(const
      QOpenGLFunctions_1_3_DeprecatedBackend::Functions &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_1_3_deprecatedbackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_1_3_DeprecatedBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_1_3_DeprecatedBackend::Functions, which stays
        Python's own.
      """
      #  QOpenGLFunctions_1_3_DeprecatedBackend::Functions::Functions(const
      #      QOpenGLFunctions_1_3_DeprecatedBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_1_3_DeprecatedBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN38QOpenGLFunctions_1_3_DeprecatedBackend9FunctionsC'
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
    QOpenGLFunctions_1_3_DeprecatedBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_3_deprecatedbackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_1_3_DeprecatedBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN38QOpenGLFunctions_1_3_DeprecatedBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_1_3_DeprecatedBackend'

  #  Qt's '~QOpenGLFunctions_1_3_DeprecatedBackend()'. Naming it makes this a
  #  value class: Python owns every C++
  #  QOpenGLFunctions_1_3_DeprecatedBackend behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN38QOpenGLFunctions_1_3_DeprecatedBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_1_3_DeprecatedBackend:
    """
    Gives a new QOpenGLFunctions_1_3_DeprecatedBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_1_3_DeprecatedBackend of its own,
    which Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_1_3_DeprecatedBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_1_3_DeprecatedBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_1_3_DeprecatedBackend whole."""
    return QOpenGLFunctions_1_3_DeprecatedBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_1_3_DeprecatedBackend) -> None:
    """
    Notes what was given, for Qt's 'QOpenGLFunctions_1_3_DeprecatedBackend::
    QOpenGLFunctions_1_3_DeprecatedBackend(const
    QOpenGLFunctions_1_3_DeprecatedBackend &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_3_deprecatedbackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_1_3_DeprecatedBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_1_3_DeprecatedBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_1_3_DeprecatedBackend::
    #      QOpenGLFunctions_1_3_DeprecatedBackend(const
    #      QOpenGLFunctions_1_3_DeprecatedBackend &other)
    self._noteCreation(
        QOpenGLFunctions_1_3_DeprecatedBackend, lambda: Rituals.callFrom(
            'QtOpenGL',
            'ritual_ZN38QOpenGLFunctions_1_3_DeprecatedBackendC1ERKS_',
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
    Calls Qt's 'void QOpenGLFunctions_1_3_DeprecatedBackend::init()': asks
    the context of the backend for the address of each function of OpenGL 1.3
    (deprecated) the backend holds by its name, and keeps it in the backend,
    as Qt's constructor does. Written by hand, on the hand ritual
    'ritual_cute_functions_1_3_deprecated_backend_init', a copy of Qt's
    lines: Qt's library has no name for the function.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_3_deprecatedbackend.html

    A context Qt has not created ('QOpenGLContext.create') gives no address
    for any function, and each is then nothing, as in C++.

    Raises
    ------

    RuntimeError
      The backend has no context: Qt would read through a null address.
    """
    #  void QOpenGLFunctions_1_3_DeprecatedBackend::init()
    ritual = 'ritual_cute_functions_1_3_deprecated_backend_init'
    if not self.uglySide.call(ritual):
      infoSpec = """The backend has no context, which
      QOpenGLFunctions_1_3_DeprecatedBackend.init asks for the functions of
      OpenGL."""
      raise RuntimeError(' '.join(infoSpec.split()))
