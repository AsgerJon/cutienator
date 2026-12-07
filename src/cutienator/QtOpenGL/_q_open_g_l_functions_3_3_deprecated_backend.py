"""
QOpenGLFunctions_3_3_DeprecatedBackend binding of the Qt C++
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


class QOpenGLFunctions_3_3_DeprecatedBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_3_3_DeprecatedBackend: a plain
  Python object standing in front of one C++
  QOpenGLFunctions_3_3_DeprecatedBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_3_3_DeprecatedBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_3_3_DeprecatedBackend around as a copy, so
  every C++ QOpenGLFunctions_3_3_DeprecatedBackend behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_3_3_DeprecatedBackend that has a
  ritual and that Python can call so far, 2 names in all: 'versionStatus',
  'init'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLFunctions_3_3_DeprecatedBackend::
    ~QOpenGLFunctions_3_3_DeprecatedBackend()': the destructor: Python
    removes its C++ QOpenGLFunctions_3_3_DeprecatedBackend by it, and has no
    other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on
  'QOpenGLFunctions_3_3_DeprecatedBackend.

  What to expect
  --------------

  - The C++ QOpenGLFunctions_3_3_DeprecatedBackend is created at the first
    use, not by 'QOpenGLFunctions_3_3_DeprecatedBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_3_3_DeprecatedBackend back gives a
    copy the ritual made for Python, in a new cute
    QOpenGLFunctions_3_3_DeprecatedBackend.
  - Qt's private 'init', for which Qt's library has no name, is written by
    hand on Qt's code: 'backend.init()' asks the backend's context again for
    the address of each function of OpenGL 3.3's compatibility profile the
    class declares. A backend without a context is refused with
    'RuntimeError'.
  """

  #  The classes Qt writes inside QOpenGLFunctions_3_3_DeprecatedBackend,
  #  each a class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_3_3_DeprecatedBackend::Functions:
    a plain Python object standing in front of one C++
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions.

    C++ hands a QOpenGLFunctions_3_3_DeprecatedBackend::Functions around as a
    copy, so every C++ QOpenGLFunctions_3_3_DeprecatedBackend::Functions
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_3_3_DeprecatedBackend::Functions
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QOpenGLFunctions_3_3_DeprecatedBackend::Functions that
    Python can read are attributes, 30 in all: 'SecondaryColorP3uiv',
    'SecondaryColorP3ui', 'ColorP4uiv', 'ColorP4ui', 'ColorP3uiv',
    'ColorP3ui', 'NormalP3uiv', 'NormalP3ui', 'MultiTexCoordP4uiv',
    'MultiTexCoordP4ui', 'MultiTexCoordP3uiv', 'MultiTexCoordP3ui',
    'MultiTexCoordP2uiv', 'MultiTexCoordP2ui', 'MultiTexCoordP1uiv',
    'MultiTexCoordP1ui', 'TexCoordP4uiv', 'TexCoordP4ui', 'TexCoordP3uiv',
    'TexCoordP3ui', 'TexCoordP2uiv', 'TexCoordP2ui', 'TexCoordP1uiv',
    'TexCoordP1ui', 'VertexP4uiv', 'VertexP4ui', 'VertexP3uiv', 'VertexP3ui',
    'VertexP2uiv', 'VertexP2ui'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_3_3_DeprecatedBackend::Functions::~Functions()':
      the destructor: Python removes its C++
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions by it, and has no
      other use for it.
    - Qt's 'writes the data member void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::
      SecondaryColorP3uiv': a data member of a type Python has no way to hand
      over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::SecondaryColorP3ui':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::ColorP4uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::ColorP4ui': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::ColorP3uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::ColorP3ui': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::NormalP3uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::NormalP3ui': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP4uiv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP4ui':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP3uiv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP3ui':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP2uiv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP2ui':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP1uiv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP1ui':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP4uiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP4ui': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP3uiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP3ui': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP2uiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP2ui': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP1uiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP1ui': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP4uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP4ui': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP3uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP3ui': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP2uiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP2ui': a data
      member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_3_3_DeprecatedBackend::Functions is created at
      the first use, not by
      'QOpenGLFunctions_3_3_DeprecatedBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_3_3_DeprecatedBackend::Functions
      back gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_3_3_DeprecatedBackend::Functions'

    #  Qt's '~QOpenGLFunctions_3_3_DeprecatedBackend::Functions()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QOpenGLFunctions_3_3_DeprecatedBackend::Functions behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN38QOpenGLFunctions_3_3_DeprecatedBackend9FunctionsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QOpenGLFunctions_3_3_DeprecatedBackend::Functions, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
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

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @SecondaryColorP3uiv.GET
    def _getSecondaryColorP3uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::SecondaryColorP3uiv'.
      """
      #  reads the data member void (*)(GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::
      #      SecondaryColorP3uiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions19S'
          'econdaryColorP3uiv',
      )

    @SecondaryColorP3ui.GET
    def _getSecondaryColorP3ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::SecondaryColorP3ui'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::
      #      SecondaryColorP3ui
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions18S'
          'econdaryColorP3ui',
      )

    @ColorP4uiv.GET
    def _getColorP4uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::ColorP4uiv'.
      """
      #  reads the data member void (*)(GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::ColorP4uiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions10C'
          'olorP4uiv',
      )

    @ColorP4ui.GET
    def _getColorP4ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::ColorP4ui'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::ColorP4ui
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions9Co'
          'lorP4ui',
      )

    @ColorP3uiv.GET
    def _getColorP3uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::ColorP3uiv'.
      """
      #  reads the data member void (*)(GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::ColorP3uiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions10C'
          'olorP3uiv',
      )

    @ColorP3ui.GET
    def _getColorP3ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::ColorP3ui'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::ColorP3ui
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions9Co'
          'lorP3ui',
      )

    @NormalP3uiv.GET
    def _getNormalP3uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::NormalP3uiv'.
      """
      #  reads the data member void (*)(GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::NormalP3uiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions11N'
          'ormalP3uiv',
      )

    @NormalP3ui.GET
    def _getNormalP3ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::NormalP3ui'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::NormalP3ui
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions10N'
          'ormalP3ui',
      )

    @MultiTexCoordP4uiv.GET
    def _getMultiTexCoordP4uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP4uiv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::
      #      MultiTexCoordP4uiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions18M'
          'ultiTexCoordP4uiv',
      )

    @MultiTexCoordP4ui.GET
    def _getMultiTexCoordP4ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP4ui'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLuint)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::
      #      MultiTexCoordP4ui
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions17M'
          'ultiTexCoordP4ui',
      )

    @MultiTexCoordP3uiv.GET
    def _getMultiTexCoordP3uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP3uiv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::
      #      MultiTexCoordP3uiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions18M'
          'ultiTexCoordP3uiv',
      )

    @MultiTexCoordP3ui.GET
    def _getMultiTexCoordP3ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP3ui'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLuint)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::
      #      MultiTexCoordP3ui
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions17M'
          'ultiTexCoordP3ui',
      )

    @MultiTexCoordP2uiv.GET
    def _getMultiTexCoordP2uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP2uiv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::
      #      MultiTexCoordP2uiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions18M'
          'ultiTexCoordP2uiv',
      )

    @MultiTexCoordP2ui.GET
    def _getMultiTexCoordP2ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP2ui'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLuint)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::
      #      MultiTexCoordP2ui
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions17M'
          'ultiTexCoordP2ui',
      )

    @MultiTexCoordP1uiv.GET
    def _getMultiTexCoordP1uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP1uiv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::
      #      MultiTexCoordP1uiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions18M'
          'ultiTexCoordP1uiv',
      )

    @MultiTexCoordP1ui.GET
    def _getMultiTexCoordP1ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP1ui'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLuint)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::
      #      MultiTexCoordP1ui
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions17M'
          'ultiTexCoordP1ui',
      )

    @TexCoordP4uiv.GET
    def _getTexCoordP4uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP4uiv'.
      """
      #  reads the data member void (*)(GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP4uiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions13T'
          'exCoordP4uiv',
      )

    @TexCoordP4ui.GET
    def _getTexCoordP4ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP4ui'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP4ui
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions12T'
          'exCoordP4ui',
      )

    @TexCoordP3uiv.GET
    def _getTexCoordP3uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP3uiv'.
      """
      #  reads the data member void (*)(GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP3uiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions13T'
          'exCoordP3uiv',
      )

    @TexCoordP3ui.GET
    def _getTexCoordP3ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP3ui'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP3ui
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions12T'
          'exCoordP3ui',
      )

    @TexCoordP2uiv.GET
    def _getTexCoordP2uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP2uiv'.
      """
      #  reads the data member void (*)(GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP2uiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions13T'
          'exCoordP2uiv',
      )

    @TexCoordP2ui.GET
    def _getTexCoordP2ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP2ui'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP2ui
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions12T'
          'exCoordP2ui',
      )

    @TexCoordP1uiv.GET
    def _getTexCoordP1uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP1uiv'.
      """
      #  reads the data member void (*)(GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP1uiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions13T'
          'exCoordP1uiv',
      )

    @TexCoordP1ui.GET
    def _getTexCoordP1ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP1ui'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP1ui
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions12T'
          'exCoordP1ui',
      )

    @VertexP4uiv.GET
    def _getVertexP4uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP4uiv'.
      """
      #  reads the data member void (*)(GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP4uiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions11V'
          'ertexP4uiv',
      )

    @VertexP4ui.GET
    def _getVertexP4ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP4ui'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP4ui
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions10V'
          'ertexP4ui',
      )

    @VertexP3uiv.GET
    def _getVertexP3uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP3uiv'.
      """
      #  reads the data member void (*)(GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP3uiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions11V'
          'ertexP3uiv',
      )

    @VertexP3ui.GET
    def _getVertexP3ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP3ui'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP3ui
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions10V'
          'ertexP3ui',
      )

    @VertexP2uiv.GET
    def _getVertexP2uiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLuint *)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP2uiv'.
      """
      #  reads the data member void (*)(GLenum, const GLuint *)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP2uiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions11V'
          'ertexP2uiv',
      )

    @VertexP2ui.GET
    def _getVertexP2ui(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP2ui'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP2ui
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions10V'
          'ertexP2ui',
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
      Gives a new QOpenGLFunctions_3_3_DeprecatedBackend::Functions made by
      Qt's copy constructor: a C++
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions of its own, which
      Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_3_3_DeprecatedBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_3_3_DeprecatedBackend::Functions whole."""
      return QOpenGLFunctions_3_3_DeprecatedBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_3_3_DeprecatedBackend::Functions::Functions()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_3_3_deprecatedbackend-functions.html
      """
      #  QOpenGLFunctions_3_3_DeprecatedBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_3_3_DeprecatedBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN38QOpenGLFunctions_3_3_DeprecatedBackend9FunctionsC'
              '1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_3_3_DeprecatedBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_3_3_DeprecatedBackend::Functions::Functions(const
      QOpenGLFunctions_3_3_DeprecatedBackend::Functions &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_3_3_deprecatedbackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_3_3_DeprecatedBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_3_3_DeprecatedBackend::Functions, which stays
        Python's own.
      """
      #  QOpenGLFunctions_3_3_DeprecatedBackend::Functions::Functions(const
      #      QOpenGLFunctions_3_3_DeprecatedBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_3_3_DeprecatedBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN38QOpenGLFunctions_3_3_DeprecatedBackend9FunctionsC'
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
    QOpenGLFunctions_3_3_DeprecatedBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_3_3_deprecatedbackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_3_3_DeprecatedBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN38QOpenGLFunctions_3_3_DeprecatedBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_3_3_DeprecatedBackend'

  #  Qt's '~QOpenGLFunctions_3_3_DeprecatedBackend()'. Naming it makes this a
  #  value class: Python owns every C++
  #  QOpenGLFunctions_3_3_DeprecatedBackend behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN38QOpenGLFunctions_3_3_DeprecatedBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_3_3_DeprecatedBackend:
    """
    Gives a new QOpenGLFunctions_3_3_DeprecatedBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_3_3_DeprecatedBackend of its own,
    which Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_3_3_DeprecatedBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_3_3_DeprecatedBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_3_3_DeprecatedBackend whole."""
    return QOpenGLFunctions_3_3_DeprecatedBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_3_3_DeprecatedBackend) -> None:
    """
    Notes what was given, for Qt's 'QOpenGLFunctions_3_3_DeprecatedBackend::
    QOpenGLFunctions_3_3_DeprecatedBackend(const
    QOpenGLFunctions_3_3_DeprecatedBackend &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_3_3_deprecatedbackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_3_3_DeprecatedBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_3_3_DeprecatedBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_3_3_DeprecatedBackend::
    #      QOpenGLFunctions_3_3_DeprecatedBackend(const
    #      QOpenGLFunctions_3_3_DeprecatedBackend &other)
    self._noteCreation(
        QOpenGLFunctions_3_3_DeprecatedBackend, lambda: Rituals.callFrom(
            'QtOpenGL',
            'ritual_ZN38QOpenGLFunctions_3_3_DeprecatedBackendC1ERKS_',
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
    of OpenGL 3.3's compatibility profile the class declares, and keeps
    them in the backend, as Qt's private 'void
    QOpenGLFunctions_3_3_DeprecatedBackend::init()' does, which Qt's
    constructor calls. Written by hand on Qt's code, by the ritual
    'ritual_cute_functions_3_3_deprecated_backend_init': Qt's library has
    no name for it. A function the context has no address for (one the
    driver lacks, or any, where the context is not created) is kept as
    null, as in Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_3_3_deprecatedbackend.html

    Raises
    ------

    RuntimeError
      The backend has no context ('context' is None): Qt would read
      through a null address. Nothing reaches the context.
    """
    #  void QOpenGLFunctions_3_3_DeprecatedBackend::init()
    asked = self.uglySide.call(
        'ritual_cute_functions_3_3_deprecated_backend_init')
    if not asked:
      infoSpec = """The QOpenGLFunctions_3_3_DeprecatedBackend has no
      context to ask for the addresses of its functions: 'context' is
      None."""
      raise RuntimeError(' '.join(infoSpec.split()))
