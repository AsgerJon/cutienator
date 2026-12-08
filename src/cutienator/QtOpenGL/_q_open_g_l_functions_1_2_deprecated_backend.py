"""
QOpenGLFunctions_1_2_DeprecatedBackend binding of the Qt C++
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


class QOpenGLFunctions_1_2_DeprecatedBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_1_2_DeprecatedBackend: a plain
  Python object standing in front of one C++
  QOpenGLFunctions_1_2_DeprecatedBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_1_2_DeprecatedBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_1_2_DeprecatedBackend around as a copy, so
  every C++ QOpenGLFunctions_1_2_DeprecatedBackend behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_1_2_DeprecatedBackend that has a
  ritual and that Python can call so far, 2 names in all: 'versionStatus',
  'init'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLFunctions_1_2_DeprecatedBackend::
    ~QOpenGLFunctions_1_2_DeprecatedBackend()': the destructor: Python
    removes its C++ QOpenGLFunctions_1_2_DeprecatedBackend by it, and has no
    other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on
  'QOpenGLFunctions_1_2_DeprecatedBackend::init()', which Qt's library has
  no name for (the constructor from a QOpenGLContext, whose lines in Qt's
  header call it).

  What to expect
  --------------

  - The C++ QOpenGLFunctions_1_2_DeprecatedBackend is created at the first
    use, not by 'QOpenGLFunctions_1_2_DeprecatedBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_1_2_DeprecatedBackend back gives a
    copy the ritual made for Python, in a new cute
    QOpenGLFunctions_1_2_DeprecatedBackend.
  - Qt's 'init', which Qt's library has no name for, is written by hand, on
    a hand ritual copying Qt's lines: 'backend.init()' asks the context of
    the backend for its functions of OpenGL again, and raises 'RuntimeError'
    where the backend has no context.
  """

  #  The classes Qt writes inside QOpenGLFunctions_1_2_DeprecatedBackend,
  #  each a class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_1_2_DeprecatedBackend::Functions:
    a plain Python object standing in front of one C++
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions.

    C++ hands a QOpenGLFunctions_1_2_DeprecatedBackend::Functions around as a
    copy, so every C++ QOpenGLFunctions_1_2_DeprecatedBackend::Functions
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_1_2_DeprecatedBackend::Functions
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QOpenGLFunctions_1_2_DeprecatedBackend::Functions that
    Python can read are attributes, 32 in all: 'ColorTableParameterfv',
    'ColorTableParameteriv', 'CopyColorTable', 'GetColorTable',
    'GetColorTableParameterfv', 'GetColorTableParameteriv', 'ColorSubTable',
    'CopyColorSubTable', 'ConvolutionFilter1D', 'ConvolutionFilter2D',
    'ConvolutionParameterf', 'ConvolutionParameterfv',
    'ConvolutionParameteri', 'ConvolutionParameteriv',
    'CopyConvolutionFilter1D', 'CopyConvolutionFilter2D',
    'GetConvolutionFilter', 'GetConvolutionParameterfv',
    'GetConvolutionParameteriv', 'GetSeparableFilter', 'SeparableFilter2D',
    'GetHistogram', 'GetHistogramParameterfv', 'GetHistogramParameteriv',
    'GetMinmax', 'GetMinmaxParameterfv', 'GetMinmaxParameteriv', 'Histogram',
    'Minmax', 'ResetHistogram', 'ResetMinmax', 'ColorTable'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_1_2_DeprecatedBackend::Functions::~Functions()':
      the destructor: Python removes its C++
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions by it, and has no
      other use for it.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLfloat *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      ColorTableParameterfv': a data member of a type Python has no way to
      hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLint *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      ColorTableParameteriv': a data member of a type Python has no way to
      hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint, GLint,
      GLsizei)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::CopyColorTable': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum, GLvoid *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetColorTable': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      GetColorTableParameterfv': a data member of a type Python has no way to
      hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      GetColorTableParameteriv': a data member of a type Python has no way to
      hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLsizei, GLenum,
      GLenum, const GLvoid *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ColorSubTable': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLint, GLint,
      GLsizei)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::CopyColorSubTable':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLsizei, GLenum,
      GLenum, const GLvoid *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      ConvolutionFilter1D': a data member of a type Python has no way to hand
      over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLsizei, GLsizei,
      GLenum, GLenum, const GLvoid *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      ConvolutionFilter2D': a data member of a type Python has no way to hand
      over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLfloat)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      ConvolutionParameterf': a data member of a type Python has no way to
      hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLfloat *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      ConvolutionParameterfv': a data member of a type Python has no way to
      hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      ConvolutionParameteri': a data member of a type Python has no way to
      hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLint *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      ConvolutionParameteriv': a data member of a type Python has no way to
      hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint, GLint,
      GLsizei) QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      CopyConvolutionFilter1D': a data member of a type Python has no way to
      hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint, GLint,
      GLsizei, GLsizei) QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      CopyConvolutionFilter2D': a data member of a type Python has no way to
      hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum, GLvoid *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      GetConvolutionFilter': a data member of a type Python has no way to
      hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      GetConvolutionParameterfv': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      GetConvolutionParameteriv': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum, GLvoid *,
      GLvoid *, GLvoid *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetSeparableFilter':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLsizei, GLsizei,
      GLenum, GLenum, const GLvoid *, const GLvoid *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::SeparableFilter2D':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLboolean, GLenum,
      GLenum, GLvoid *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetHistogram': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      GetHistogramParameterfv': a data member of a type Python has no way to
      hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      GetHistogramParameteriv': a data member of a type Python has no way to
      hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLboolean, GLenum,
      GLenum, GLvoid *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetMinmax': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      GetMinmaxParameterfv': a data member of a type Python has no way to
      hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      GetMinmaxParameteriv': a data member of a type Python has no way to
      hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum,
      GLboolean)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::Histogram': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLboolean)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::Minmax': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ResetHistogram': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ResetMinmax': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLsizei, GLenum,
      GLenum, const GLvoid *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ColorTable': a data
      member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_1_2_DeprecatedBackend::Functions is created at
      the first use, not by
      'QOpenGLFunctions_1_2_DeprecatedBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_1_2_DeprecatedBackend::Functions
      back gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_1_2_DeprecatedBackend::Functions'

    #  Qt's '~QOpenGLFunctions_1_2_DeprecatedBackend::Functions()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QOpenGLFunctions_1_2_DeprecatedBackend::Functions behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN38QOpenGLFunctions_1_2_DeprecatedBackend9FunctionsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QOpenGLFunctions_1_2_DeprecatedBackend::Functions, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    ColorTableParameterfv = Field()
    ColorTableParameteriv = Field()
    CopyColorTable = Field()
    GetColorTable = Field()
    GetColorTableParameterfv = Field()
    GetColorTableParameteriv = Field()
    ColorSubTable = Field()
    CopyColorSubTable = Field()
    ConvolutionFilter1D = Field()
    ConvolutionFilter2D = Field()
    ConvolutionParameterf = Field()
    ConvolutionParameterfv = Field()
    ConvolutionParameteri = Field()
    ConvolutionParameteriv = Field()
    CopyConvolutionFilter1D = Field()
    CopyConvolutionFilter2D = Field()
    GetConvolutionFilter = Field()
    GetConvolutionParameterfv = Field()
    GetConvolutionParameteriv = Field()
    GetSeparableFilter = Field()
    SeparableFilter2D = Field()
    GetHistogram = Field()
    GetHistogramParameterfv = Field()
    GetHistogramParameteriv = Field()
    GetMinmax = Field()
    GetMinmaxParameterfv = Field()
    GetMinmaxParameteriv = Field()
    Histogram = Field()
    Minmax = Field()
    ResetHistogram = Field()
    ResetMinmax = Field()
    ColorTable = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @ColorTableParameterfv.GET
    def _getColorTableParameterfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLfloat *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ColorTableParameterfv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLfloat *)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      #      ColorTableParameterfv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions21C'
          'olorTableParameterfv',
      )

    @ColorTableParameteriv.GET
    def _getColorTableParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLint *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ColorTableParameteriv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLint *)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      #      ColorTableParameteriv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions21C'
          'olorTableParameteriv',
      )

    @CopyColorTable.GET
    def _getCopyColorTable(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint, GLint, GLsizei)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::CopyColorTable'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint, GLint,
      #      GLsizei) QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      #      CopyColorTable
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions14C'
          'opyColorTable',
      )

    @GetColorTable.GET
    def _getGetColorTable(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum, GLvoid *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetColorTable'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLenum, GLvoid *)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetColorTable
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions13G'
          'etColorTable',
      )

    @GetColorTableParameterfv.GET
    def _getGetColorTableParameterfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetColorTableParameterfv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLfloat *)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      #      GetColorTableParameterfv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions24G'
          'etColorTableParameterfv',
      )

    @GetColorTableParameteriv.GET
    def _getGetColorTableParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetColorTableParameteriv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint *)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      #      GetColorTableParameteriv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions24G'
          'etColorTableParameteriv',
      )

    @ColorSubTable.GET
    def _getColorSubTable(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLsizei, GLenum,
      GLenum, const GLvoid *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ColorSubTable'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLsizei, GLenum,
      #      GLenum, const GLvoid *)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ColorSubTable
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions13C'
          'olorSubTable',
      )

    @CopyColorSubTable.GET
    def _getCopyColorSubTable(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLint, GLint,
      GLsizei)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::CopyColorSubTable'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLint, GLint,
      #      GLsizei) QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      #      CopyColorSubTable
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions17C'
          'opyColorSubTable',
      )

    @ConvolutionFilter1D.GET
    def _getConvolutionFilter1D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLsizei, GLenum,
      GLenum, const GLvoid *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ConvolutionFilter1D'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLsizei, GLenum,
      #      GLenum, const GLvoid *)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      #      ConvolutionFilter1D
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions19C'
          'onvolutionFilter1D',
      )

    @ConvolutionFilter2D.GET
    def _getConvolutionFilter2D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLsizei, GLsizei,
      GLenum, GLenum, const GLvoid *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ConvolutionFilter2D'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLsizei, GLsizei,
      #      GLenum, GLenum, const GLvoid *)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      #      ConvolutionFilter2D
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions19C'
          'onvolutionFilter2D',
      )

    @ConvolutionParameterf.GET
    def _getConvolutionParameterf(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLfloat)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ConvolutionParameterf'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLfloat)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      #      ConvolutionParameterf
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions21C'
          'onvolutionParameterf',
      )

    @ConvolutionParameterfv.GET
    def _getConvolutionParameterfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLfloat *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ConvolutionParameterfv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLfloat *)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      #      ConvolutionParameterfv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions22C'
          'onvolutionParameterfv',
      )

    @ConvolutionParameteri.GET
    def _getConvolutionParameteri(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ConvolutionParameteri'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      #      ConvolutionParameteri
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions21C'
          'onvolutionParameteri',
      )

    @ConvolutionParameteriv.GET
    def _getConvolutionParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLint *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ConvolutionParameteriv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLint *)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      #      ConvolutionParameteriv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions22C'
          'onvolutionParameteriv',
      )

    @CopyConvolutionFilter1D.GET
    def _getCopyConvolutionFilter1D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint, GLint, GLsizei)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::CopyConvolutionFilter1D'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint, GLint,
      #      GLsizei) QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      #      CopyConvolutionFilter1D
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions23C'
          'opyConvolutionFilter1D',
      )

    @CopyConvolutionFilter2D.GET
    def _getCopyConvolutionFilter2D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint, GLint, GLsizei,
      GLsizei)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::CopyConvolutionFilter2D'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint, GLint,
      #      GLsizei, GLsizei)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      #      CopyConvolutionFilter2D
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions23C'
          'opyConvolutionFilter2D',
      )

    @GetConvolutionFilter.GET
    def _getGetConvolutionFilter(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum, GLvoid *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetConvolutionFilter'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLenum, GLvoid *)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      #      GetConvolutionFilter
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions20G'
          'etConvolutionFilter',
      )

    @GetConvolutionParameterfv.GET
    def _getGetConvolutionParameterfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetConvolutionParameterfv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLfloat *)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      #      GetConvolutionParameterfv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions25G'
          'etConvolutionParameterfv',
      )

    @GetConvolutionParameteriv.GET
    def _getGetConvolutionParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetConvolutionParameteriv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint *)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      #      GetConvolutionParameteriv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions25G'
          'etConvolutionParameteriv',
      )

    @GetSeparableFilter.GET
    def _getGetSeparableFilter(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum, GLvoid *,
      GLvoid *, GLvoid *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetSeparableFilter'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLenum, GLvoid *,
      #      GLvoid *, GLvoid *)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      #      GetSeparableFilter
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions18G'
          'etSeparableFilter',
      )

    @SeparableFilter2D.GET
    def _getSeparableFilter2D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLsizei, GLsizei,
      GLenum, GLenum, const GLvoid *, const GLvoid *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::SeparableFilter2D'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLsizei, GLsizei,
      #      GLenum, GLenum, const GLvoid *, const GLvoid *)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      #      SeparableFilter2D
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions17S'
          'eparableFilter2D',
      )

    @GetHistogram.GET
    def _getGetHistogram(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLboolean, GLenum, GLenum,
      GLvoid *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetHistogram'.
      """
      #  reads the data member void (*)(GLenum, GLboolean, GLenum, GLenum,
      #      GLvoid *)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetHistogram
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions12G'
          'etHistogram',
      )

    @GetHistogramParameterfv.GET
    def _getGetHistogramParameterfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetHistogramParameterfv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLfloat *)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      #      GetHistogramParameterfv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions23G'
          'etHistogramParameterfv',
      )

    @GetHistogramParameteriv.GET
    def _getGetHistogramParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetHistogramParameteriv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint *)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      #      GetHistogramParameteriv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions23G'
          'etHistogramParameteriv',
      )

    @GetMinmax.GET
    def _getGetMinmax(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLboolean, GLenum, GLenum,
      GLvoid *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetMinmax'.
      """
      #  reads the data member void (*)(GLenum, GLboolean, GLenum, GLenum,
      #      GLvoid *)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetMinmax
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions9Ge'
          'tMinmax',
      )

    @GetMinmaxParameterfv.GET
    def _getGetMinmaxParameterfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetMinmaxParameterfv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLfloat *)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      #      GetMinmaxParameterfv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions20G'
          'etMinmaxParameterfv',
      )

    @GetMinmaxParameteriv.GET
    def _getGetMinmaxParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetMinmaxParameteriv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint *)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      #      GetMinmaxParameteriv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions20G'
          'etMinmaxParameteriv',
      )

    @Histogram.GET
    def _getHistogram(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, GLboolean)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::Histogram'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLenum, GLboolean)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::Histogram
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions9Hi'
          'stogram',
      )

    @Minmax.GET
    def _getMinmax(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLboolean)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::Minmax'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLboolean)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::Minmax
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions6Mi'
          'nmax',
      )

    @ResetHistogram.GET
    def _getResetHistogram(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ResetHistogram'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::
      #      ResetHistogram
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions14R'
          'esetHistogram',
      )

    @ResetMinmax.GET
    def _getResetMinmax(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ResetMinmax'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ResetMinmax
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions11R'
          'esetMinmax',
      )

    @ColorTable.GET
    def _getColorTable(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLsizei, GLenum,
      GLenum, const GLvoid *)
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ColorTable'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLsizei, GLenum,
      #      GLenum, const GLvoid *)
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ColorTable
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions10C'
          'olorTable',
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
      Gives a new QOpenGLFunctions_1_2_DeprecatedBackend::Functions made by
      Qt's copy constructor: a C++
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions of its own, which
      Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_1_2_DeprecatedBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_1_2_DeprecatedBackend::Functions whole."""
      return QOpenGLFunctions_1_2_DeprecatedBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_1_2_DeprecatedBackend::Functions::Functions()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_1_2_deprecatedbackend-functions.html
      """
      #  QOpenGLFunctions_1_2_DeprecatedBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_1_2_DeprecatedBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN38QOpenGLFunctions_1_2_DeprecatedBackend9FunctionsC'
              '1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_1_2_DeprecatedBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_1_2_DeprecatedBackend::Functions::Functions(const
      QOpenGLFunctions_1_2_DeprecatedBackend::Functions &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_1_2_deprecatedbackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_1_2_DeprecatedBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_1_2_DeprecatedBackend::Functions, which stays
        Python's own.
      """
      #  QOpenGLFunctions_1_2_DeprecatedBackend::Functions::Functions(const
      #      QOpenGLFunctions_1_2_DeprecatedBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_1_2_DeprecatedBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN38QOpenGLFunctions_1_2_DeprecatedBackend9FunctionsC'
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
    QOpenGLFunctions_1_2_DeprecatedBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_2_deprecatedbackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_1_2_DeprecatedBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN38QOpenGLFunctions_1_2_DeprecatedBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_1_2_DeprecatedBackend'

  #  Qt's '~QOpenGLFunctions_1_2_DeprecatedBackend()'. Naming it makes this a
  #  value class: Python owns every C++
  #  QOpenGLFunctions_1_2_DeprecatedBackend behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN38QOpenGLFunctions_1_2_DeprecatedBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_1_2_DeprecatedBackend:
    """
    Gives a new QOpenGLFunctions_1_2_DeprecatedBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_1_2_DeprecatedBackend of its own,
    which Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_1_2_DeprecatedBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_1_2_DeprecatedBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_1_2_DeprecatedBackend whole."""
    return QOpenGLFunctions_1_2_DeprecatedBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_1_2_DeprecatedBackend) -> None:
    """
    Notes what was given, for Qt's 'QOpenGLFunctions_1_2_DeprecatedBackend::
    QOpenGLFunctions_1_2_DeprecatedBackend(const
    QOpenGLFunctions_1_2_DeprecatedBackend &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_2_deprecatedbackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_1_2_DeprecatedBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_1_2_DeprecatedBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_1_2_DeprecatedBackend::
    #      QOpenGLFunctions_1_2_DeprecatedBackend(const
    #      QOpenGLFunctions_1_2_DeprecatedBackend &other)
    self._noteCreation(
        QOpenGLFunctions_1_2_DeprecatedBackend, lambda: Rituals.callFrom(
            'QtOpenGL',
            'ritual_ZN38QOpenGLFunctions_1_2_DeprecatedBackendC1ERKS_',
            self._valueOf(other),
        ))

  def init(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_2_DeprecatedBackend::init()': asks
    the context of the backend for the address of each function of OpenGL 1.2
    the backend holds, those only the compatibility profile has, by its name,
    and keeps it in the backend, as Qt's constructor does. Written by hand,
    on the hand ritual 'ritual_cute_functions_1_2_deprecated_backend_init', a
    copy of Qt's lines: Qt's library has no name for the function.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_2_deprecatedbackend.html

    Raises
    ------

    RuntimeError
      The backend has no context: Qt would read through a null address.
    """
    #  void QOpenGLFunctions_1_2_DeprecatedBackend::init()
    ritual = 'ritual_cute_functions_1_2_deprecated_backend_init'
    if not self.uglySide.call(ritual):
      infoSpec = """The backend has no context, which
      QOpenGLFunctions_1_2_DeprecatedBackend.init asks for the functions of
      OpenGL."""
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
