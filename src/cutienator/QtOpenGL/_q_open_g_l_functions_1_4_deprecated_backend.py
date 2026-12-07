"""
QOpenGLFunctions_1_4_DeprecatedBackend binding of the Qt C++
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


class QOpenGLFunctions_1_4_DeprecatedBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_1_4_DeprecatedBackend: a plain
  Python object standing in front of one C++
  QOpenGLFunctions_1_4_DeprecatedBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_1_4_DeprecatedBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_1_4_DeprecatedBackend around as a copy, so
  every C++ QOpenGLFunctions_1_4_DeprecatedBackend behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_1_4_DeprecatedBackend that has a
  ritual and that Python can call so far, 2 names in all: 'versionStatus',
  'init'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLFunctions_1_4_DeprecatedBackend::
    ~QOpenGLFunctions_1_4_DeprecatedBackend()': the destructor: Python
    removes its C++ QOpenGLFunctions_1_4_DeprecatedBackend by it, and has no
    other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on
  'QOpenGLFunctions_1_4_DeprecatedBackend::init()', which Qt's library has no
  name for (the constructor from a QOpenGLContext, whose lines in Qt's header
  call it).

  What to expect
  --------------

  - The C++ QOpenGLFunctions_1_4_DeprecatedBackend is created at the first
    use, not by 'QOpenGLFunctions_1_4_DeprecatedBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_1_4_DeprecatedBackend back gives a
    copy the ritual made for Python, in a new cute
    QOpenGLFunctions_1_4_DeprecatedBackend.
  - Qt's 'init', which Qt's library has no name for, is written by hand, on a
    hand ritual copying Qt's lines: 'backend.init()' asks the context of the
    backend for its functions of OpenGL again, and raises 'RuntimeError'
    where the backend has no context.
  """

  #  The classes Qt writes inside QOpenGLFunctions_1_4_DeprecatedBackend,
  #  each a class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_1_4_DeprecatedBackend::Functions:
    a plain Python object standing in front of one C++
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions.

    C++ hands a QOpenGLFunctions_1_4_DeprecatedBackend::Functions around as a
    copy, so every C++ QOpenGLFunctions_1_4_DeprecatedBackend::Functions
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_1_4_DeprecatedBackend::Functions
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QOpenGLFunctions_1_4_DeprecatedBackend::Functions that
    Python can read are attributes, 38 in all: 'WindowPos3sv', 'WindowPos3s',
    'WindowPos3iv', 'WindowPos3i', 'WindowPos3fv', 'WindowPos3f',
    'WindowPos3dv', 'WindowPos3d', 'WindowPos2sv', 'WindowPos2s',
    'WindowPos2iv', 'WindowPos2i', 'WindowPos2fv', 'WindowPos2f',
    'WindowPos2dv', 'WindowPos2d', 'SecondaryColorPointer',
    'SecondaryColor3usv', 'SecondaryColor3us', 'SecondaryColor3uiv',
    'SecondaryColor3ui', 'SecondaryColor3ubv', 'SecondaryColor3ub',
    'SecondaryColor3sv', 'SecondaryColor3s', 'SecondaryColor3iv',
    'SecondaryColor3i', 'SecondaryColor3fv', 'SecondaryColor3f',
    'SecondaryColor3dv', 'SecondaryColor3d', 'SecondaryColor3bv',
    'SecondaryColor3b', 'FogCoordPointer', 'FogCoorddv', 'FogCoordd',
    'FogCoordfv', 'FogCoordf'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_1_4_DeprecatedBackend::Functions::~Functions()':
      the destructor: Python removes its C++
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions by it, and has no
      other use for it.
    - Qt's 'writes the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3sv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3s': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLint *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3iv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLint)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3i': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3dv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2sv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLshort, GLshort)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2s': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLint *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2iv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2i': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2fv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2f': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2dv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble, GLdouble)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2d': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLenum, GLsizei, const
      GLvoid *) QOpenGLFunctions_1_4_DeprecatedBackend::Functions::
      SecondaryColorPointer': a data member of a type Python has no way to
      hand over yet.
    - Qt's 'writes the data member void (*)(const GLushort *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3usv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLushort, GLushort, GLushort)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3us':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLuint *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3uiv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3ui':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLubyte *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3ubv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLubyte, GLubyte, GLubyte)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3ub':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3sv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3s': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLint *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3iv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLint)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3i': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3fv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3f': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3dv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3d': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLbyte *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3bv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLbyte, GLbyte, GLbyte)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3b': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, const GLvoid *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoordPointer': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoorddv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoordd': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoordfv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoordf': a data
      member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_1_4_DeprecatedBackend::Functions is created at
      the first use, not by
      'QOpenGLFunctions_1_4_DeprecatedBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_1_4_DeprecatedBackend::Functions
      back gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_1_4_DeprecatedBackend::Functions'

    #  Qt's '~QOpenGLFunctions_1_4_DeprecatedBackend::Functions()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QOpenGLFunctions_1_4_DeprecatedBackend::Functions behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN38QOpenGLFunctions_1_4_DeprecatedBackend9FunctionsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QOpenGLFunctions_1_4_DeprecatedBackend::Functions, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    WindowPos3sv = Field()
    WindowPos3s = Field()
    WindowPos3iv = Field()
    WindowPos3i = Field()
    WindowPos3fv = Field()
    WindowPos3f = Field()
    WindowPos3dv = Field()
    WindowPos3d = Field()
    WindowPos2sv = Field()
    WindowPos2s = Field()
    WindowPos2iv = Field()
    WindowPos2i = Field()
    WindowPos2fv = Field()
    WindowPos2f = Field()
    WindowPos2dv = Field()
    WindowPos2d = Field()
    SecondaryColorPointer = Field()
    SecondaryColor3usv = Field()
    SecondaryColor3us = Field()
    SecondaryColor3uiv = Field()
    SecondaryColor3ui = Field()
    SecondaryColor3ubv = Field()
    SecondaryColor3ub = Field()
    SecondaryColor3sv = Field()
    SecondaryColor3s = Field()
    SecondaryColor3iv = Field()
    SecondaryColor3i = Field()
    SecondaryColor3fv = Field()
    SecondaryColor3f = Field()
    SecondaryColor3dv = Field()
    SecondaryColor3d = Field()
    SecondaryColor3bv = Field()
    SecondaryColor3b = Field()
    FogCoordPointer = Field()
    FogCoorddv = Field()
    FogCoordd = Field()
    FogCoordfv = Field()
    FogCoordf = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @WindowPos3sv.GET
    def _getWindowPos3sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLshort *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3sv'.
      """
      #  reads the data member void (*)(const GLshort *)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3sv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions12W'
          'indowPos3sv',
      )

    @WindowPos3s.GET
    def _getWindowPos3s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3s'.
      """
      #  reads the data member void (*)(GLshort, GLshort, GLshort)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3s
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions11W'
          'indowPos3s',
      )

    @WindowPos3iv.GET
    def _getWindowPos3iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLint *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3iv'.
      """
      #  reads the data member void (*)(const GLint *)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3iv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions12W'
          'indowPos3iv',
      )

    @WindowPos3i.GET
    def _getWindowPos3i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLint)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3i'.
      """
      #  reads the data member void (*)(GLint, GLint, GLint)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3i
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions11W'
          'indowPos3i',
      )

    @WindowPos3fv.GET
    def _getWindowPos3fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLfloat *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3fv'.
      """
      #  reads the data member void (*)(const GLfloat *)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3fv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions12W'
          'indowPos3fv',
      )

    @WindowPos3f.GET
    def _getWindowPos3f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3f'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat, GLfloat)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions11W'
          'indowPos3f',
      )

    @WindowPos3dv.GET
    def _getWindowPos3dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLdouble *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3dv'.
      """
      #  reads the data member void (*)(const GLdouble *)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3dv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions12W'
          'indowPos3dv',
      )

    @WindowPos3d.GET
    def _getWindowPos3d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3d'.
      """
      #  reads the data member void (*)(GLdouble, GLdouble, GLdouble)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions11W'
          'indowPos3d',
      )

    @WindowPos2sv.GET
    def _getWindowPos2sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLshort *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2sv'.
      """
      #  reads the data member void (*)(const GLshort *)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2sv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions12W'
          'indowPos2sv',
      )

    @WindowPos2s.GET
    def _getWindowPos2s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLshort, GLshort)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2s'.
      """
      #  reads the data member void (*)(GLshort, GLshort)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2s
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions11W'
          'indowPos2s',
      )

    @WindowPos2iv.GET
    def _getWindowPos2iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLint *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2iv'.
      """
      #  reads the data member void (*)(const GLint *)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2iv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions12W'
          'indowPos2iv',
      )

    @WindowPos2i.GET
    def _getWindowPos2i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2i'.
      """
      #  reads the data member void (*)(GLint, GLint)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2i
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions11W'
          'indowPos2i',
      )

    @WindowPos2fv.GET
    def _getWindowPos2fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLfloat *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2fv'.
      """
      #  reads the data member void (*)(const GLfloat *)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2fv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions12W'
          'indowPos2fv',
      )

    @WindowPos2f.GET
    def _getWindowPos2f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2f'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions11W'
          'indowPos2f',
      )

    @WindowPos2dv.GET
    def _getWindowPos2dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLdouble *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2dv'.
      """
      #  reads the data member void (*)(const GLdouble *)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2dv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions12W'
          'indowPos2dv',
      )

    @WindowPos2d.GET
    def _getWindowPos2d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble, GLdouble)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2d'.
      """
      #  reads the data member void (*)(GLdouble, GLdouble)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions11W'
          'indowPos2d',
      )

    @SecondaryColorPointer.GET
    def _getSecondaryColorPointer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLenum, GLsizei, const GLvoid
      *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColorPointer'.
      """
      #  reads the data member void (*)(GLint, GLenum, GLsizei, const GLvoid
      #      *) QOpenGLFunctions_1_4_DeprecatedBackend::Functions::
      #      SecondaryColorPointer
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions21S'
          'econdaryColorPointer',
      )

    @SecondaryColor3usv.GET
    def _getSecondaryColor3usv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLushort *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3usv'.
      """
      #  reads the data member void (*)(const GLushort *)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::
      #      SecondaryColor3usv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions18S'
          'econdaryColor3usv',
      )

    @SecondaryColor3us.GET
    def _getSecondaryColor3us(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLushort, GLushort, GLushort)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3us'.
      """
      #  reads the data member void (*)(GLushort, GLushort, GLushort)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::
      #      SecondaryColor3us
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions17S'
          'econdaryColor3us',
      )

    @SecondaryColor3uiv.GET
    def _getSecondaryColor3uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLuint *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3uiv'.
      """
      #  reads the data member void (*)(const GLuint *)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::
      #      SecondaryColor3uiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions18S'
          'econdaryColor3uiv',
      )

    @SecondaryColor3ui.GET
    def _getSecondaryColor3ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3ui'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLuint)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::
      #      SecondaryColor3ui
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions17S'
          'econdaryColor3ui',
      )

    @SecondaryColor3ubv.GET
    def _getSecondaryColor3ubv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLubyte *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3ubv'.
      """
      #  reads the data member void (*)(const GLubyte *)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::
      #      SecondaryColor3ubv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions18S'
          'econdaryColor3ubv',
      )

    @SecondaryColor3ub.GET
    def _getSecondaryColor3ub(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLubyte, GLubyte, GLubyte)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3ub'.
      """
      #  reads the data member void (*)(GLubyte, GLubyte, GLubyte)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::
      #      SecondaryColor3ub
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions17S'
          'econdaryColor3ub',
      )

    @SecondaryColor3sv.GET
    def _getSecondaryColor3sv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLshort *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3sv'.
      """
      #  reads the data member void (*)(const GLshort *)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::
      #      SecondaryColor3sv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions17S'
          'econdaryColor3sv',
      )

    @SecondaryColor3s.GET
    def _getSecondaryColor3s(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3s'.
      """
      #  reads the data member void (*)(GLshort, GLshort, GLshort)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::
      #      SecondaryColor3s
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions16S'
          'econdaryColor3s',
      )

    @SecondaryColor3iv.GET
    def _getSecondaryColor3iv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLint *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3iv'.
      """
      #  reads the data member void (*)(const GLint *)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::
      #      SecondaryColor3iv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions17S'
          'econdaryColor3iv',
      )

    @SecondaryColor3i.GET
    def _getSecondaryColor3i(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLint)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3i'.
      """
      #  reads the data member void (*)(GLint, GLint, GLint)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::
      #      SecondaryColor3i
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions16S'
          'econdaryColor3i',
      )

    @SecondaryColor3fv.GET
    def _getSecondaryColor3fv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLfloat *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3fv'.
      """
      #  reads the data member void (*)(const GLfloat *)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::
      #      SecondaryColor3fv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions17S'
          'econdaryColor3fv',
      )

    @SecondaryColor3f.GET
    def _getSecondaryColor3f(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3f'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat, GLfloat)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::
      #      SecondaryColor3f
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions16S'
          'econdaryColor3f',
      )

    @SecondaryColor3dv.GET
    def _getSecondaryColor3dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLdouble *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3dv'.
      """
      #  reads the data member void (*)(const GLdouble *)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::
      #      SecondaryColor3dv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions17S'
          'econdaryColor3dv',
      )

    @SecondaryColor3d.GET
    def _getSecondaryColor3d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3d'.
      """
      #  reads the data member void (*)(GLdouble, GLdouble, GLdouble)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::
      #      SecondaryColor3d
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions16S'
          'econdaryColor3d',
      )

    @SecondaryColor3bv.GET
    def _getSecondaryColor3bv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLbyte *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3bv'.
      """
      #  reads the data member void (*)(const GLbyte *)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::
      #      SecondaryColor3bv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions17S'
          'econdaryColor3bv',
      )

    @SecondaryColor3b.GET
    def _getSecondaryColor3b(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLbyte, GLbyte, GLbyte)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3b'.
      """
      #  reads the data member void (*)(GLbyte, GLbyte, GLbyte)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::
      #      SecondaryColor3b
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions16S'
          'econdaryColor3b',
      )

    @FogCoordPointer.GET
    def _getFogCoordPointer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, const GLvoid *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoordPointer'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, const GLvoid *)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::
      #      FogCoordPointer
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions15F'
          'ogCoordPointer',
      )

    @FogCoorddv.GET
    def _getFogCoorddv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLdouble *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoorddv'.
      """
      #  reads the data member void (*)(const GLdouble *)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoorddv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions10F'
          'ogCoorddv',
      )

    @FogCoordd.GET
    def _getFogCoordd(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoordd'.
      """
      #  reads the data member void (*)(GLdouble)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoordd
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions9Fo'
          'gCoordd',
      )

    @FogCoordfv.GET
    def _getFogCoordfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLfloat *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoordfv'.
      """
      #  reads the data member void (*)(const GLfloat *)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoordfv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions10F'
          'ogCoordfv',
      )

    @FogCoordf.GET
    def _getFogCoordf(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoordf'.
      """
      #  reads the data member void (*)(GLfloat)
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoordf
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions9Fo'
          'gCoordf',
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
      Gives a new QOpenGLFunctions_1_4_DeprecatedBackend::Functions made by
      Qt's copy constructor: a C++
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions of its own, which
      Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_1_4_DeprecatedBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_1_4_DeprecatedBackend::Functions whole."""
      return QOpenGLFunctions_1_4_DeprecatedBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_1_4_DeprecatedBackend::Functions::Functions()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_1_4_deprecatedbackend-functions.html
      """
      #  QOpenGLFunctions_1_4_DeprecatedBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_1_4_DeprecatedBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN38QOpenGLFunctions_1_4_DeprecatedBackend9FunctionsC'
              '1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_1_4_DeprecatedBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_1_4_DeprecatedBackend::Functions::Functions(const
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_1_4_deprecatedbackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_1_4_DeprecatedBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_1_4_DeprecatedBackend::Functions, which stays
        Python's own.
      """
      #  QOpenGLFunctions_1_4_DeprecatedBackend::Functions::Functions(const
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_1_4_DeprecatedBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN38QOpenGLFunctions_1_4_DeprecatedBackend9FunctionsC'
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
    QOpenGLFunctions_1_4_DeprecatedBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_4_deprecatedbackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_1_4_DeprecatedBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN38QOpenGLFunctions_1_4_DeprecatedBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_1_4_DeprecatedBackend'

  #  Qt's '~QOpenGLFunctions_1_4_DeprecatedBackend()'. Naming it makes this a
  #  value class: Python owns every C++
  #  QOpenGLFunctions_1_4_DeprecatedBackend behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN38QOpenGLFunctions_1_4_DeprecatedBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_1_4_DeprecatedBackend:
    """
    Gives a new QOpenGLFunctions_1_4_DeprecatedBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_1_4_DeprecatedBackend of its own,
    which Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_1_4_DeprecatedBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_1_4_DeprecatedBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_1_4_DeprecatedBackend whole."""
    return QOpenGLFunctions_1_4_DeprecatedBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_1_4_DeprecatedBackend) -> None:
    """
    Notes what was given, for Qt's 'QOpenGLFunctions_1_4_DeprecatedBackend::
    QOpenGLFunctions_1_4_DeprecatedBackend(const
    QOpenGLFunctions_1_4_DeprecatedBackend &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_4_deprecatedbackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_1_4_DeprecatedBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_1_4_DeprecatedBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_1_4_DeprecatedBackend::
    #      QOpenGLFunctions_1_4_DeprecatedBackend(const
    #      QOpenGLFunctions_1_4_DeprecatedBackend &other)
    self._noteCreation(
        QOpenGLFunctions_1_4_DeprecatedBackend, lambda: Rituals.callFrom(
            'QtOpenGL',
            'ritual_ZN38QOpenGLFunctions_1_4_DeprecatedBackendC1ERKS_',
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
    Calls Qt's 'void QOpenGLFunctions_1_4_DeprecatedBackend::init()': asks
    the context of the backend for the address of each function of OpenGL 1.4
    (deprecated) the backend holds by its name, and keeps it in the backend,
    as Qt's constructor does. Written by hand, on the hand ritual
    'ritual_cute_functions_1_4_deprecated_backend_init', a copy of Qt's
    lines: Qt's library has no name for the function.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_4_deprecatedbackend.html

    A context Qt has not created ('QOpenGLContext.create') gives no address
    for any function, and each is then nothing, as in C++.

    Raises
    ------

    RuntimeError
      The backend has no context: Qt would read through a null address.
    """
    #  void QOpenGLFunctions_1_4_DeprecatedBackend::init()
    ritual = 'ritual_cute_functions_1_4_deprecated_backend_init'
    if not self.uglySide.call(ritual):
      infoSpec = """The backend has no context, which
      QOpenGLFunctions_1_4_DeprecatedBackend.init asks for the functions of
      OpenGL."""
      raise RuntimeError(' '.join(infoSpec.split()))
