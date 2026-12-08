"""
QOpenGLFunctions_1_0_CoreBackend binding of the Qt C++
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


class QOpenGLFunctions_1_0_CoreBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_1_0_CoreBackend: a plain Python
  object standing in front of one C++ QOpenGLFunctions_1_0_CoreBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_1_0_CoreBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_1_0_CoreBackend around as a copy, so every C++
  QOpenGLFunctions_1_0_CoreBackend behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_1_0_CoreBackend that has a ritual
  and that Python can call so far, 2 names in all: 'versionStatus', 'init'.
  It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QOpenGLFunctions_1_0_CoreBackend::~QOpenGLFunctions_1_0_CoreBackend()':
    the destructor: Python removes its C++ QOpenGLFunctions_1_0_CoreBackend
    by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on
  'QOpenGLFunctions_1_0_CoreBackend::init()', which Qt's library has no name
  for (the constructor from a QOpenGLContext, whose lines in Qt's header
  call it).

  What to expect
  --------------

  - The C++ QOpenGLFunctions_1_0_CoreBackend is created at the first use, not
    by 'QOpenGLFunctions_1_0_CoreBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_1_0_CoreBackend back gives a copy
    the ritual made for Python, in a new cute
    QOpenGLFunctions_1_0_CoreBackend.
  - Qt's 'init', which Qt's library has no name for, is written by hand, on
    a hand ritual copying Qt's lines: 'backend.init()' asks the context of
    the backend for its functions of OpenGL again, and raises 'RuntimeError'
    where the backend has no context.
  """

  #  The classes Qt writes inside QOpenGLFunctions_1_0_CoreBackend, each a
  #  class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_1_0_CoreBackend::Functions: a
    plain Python object standing in front of one C++
    QOpenGLFunctions_1_0_CoreBackend::Functions.

    C++ hands a QOpenGLFunctions_1_0_CoreBackend::Functions around as a copy,
    so every C++ QOpenGLFunctions_1_0_CoreBackend::Functions behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_1_0_CoreBackend::Functions yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QOpenGLFunctions_1_0_CoreBackend::Functions that Python can read are
    attributes, 48 in all: 'Viewport', 'DepthRange', 'IsEnabled',
    'GetTexLevelParameteriv', 'GetTexLevelParameterfv', 'GetTexParameteriv',
    'GetTexParameterfv', 'GetTexImage', 'GetString', 'GetIntegerv',
    'GetFloatv', 'GetError', 'GetDoublev', 'GetBooleanv', 'ReadPixels',
    'ReadBuffer', 'PixelStorei', 'PixelStoref', 'DepthFunc', 'StencilOp',
    'StencilFunc', 'LogicOp', 'BlendFunc', 'Flush', 'Finish', 'Enable',
    'Disable', 'DepthMask', 'ColorMask', 'StencilMask', 'ClearDepth',
    'ClearStencil', 'ClearColor', 'Clear', 'DrawBuffer', 'TexImage2D',
    'TexImage1D', 'TexParameteriv', 'TexParameteri', 'TexParameterfv',
    'TexParameterf', 'Scissor', 'PolygonMode', 'PointSize', 'LineWidth',
    'Hint', 'FrontFace', 'CullFace'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_1_0_CoreBackend::Functions::~Functions()': the
      destructor: Python removes its C++
      QOpenGLFunctions_1_0_CoreBackend::Functions by it, and has no other use
      for it.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctions_1_0_CoreBackend::Functions::Viewport': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble, GLdouble)
      QOpenGLFunctions_1_0_CoreBackend::Functions::DepthRange': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::IsEnabled': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLenum, GLint *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexLevelParameteriv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLenum, GLfloat *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexLevelParameterfv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexParameteriv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexParameterfv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLenum, GLenum,
      GLvoid *) QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexImage': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetIntegerv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLfloat *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetFloatv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLenum (*)()
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetError': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLdouble *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetDoublev': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLboolean *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetBooleanv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLsizei, GLsizei,
      GLenum, GLenum, GLvoid *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::ReadPixels': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::ReadBuffer': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint)
      QOpenGLFunctions_1_0_CoreBackend::Functions::PixelStorei': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLfloat)
      QOpenGLFunctions_1_0_CoreBackend::Functions::PixelStoref': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::DepthFunc': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::StencilOp': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLuint)
      QOpenGLFunctions_1_0_CoreBackend::Functions::StencilFunc': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::LogicOp': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::BlendFunc': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)()
      QOpenGLFunctions_1_0_CoreBackend::Functions::Flush': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)()
      QOpenGLFunctions_1_0_CoreBackend::Functions::Finish': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::Enable': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::Disable': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLboolean)
      QOpenGLFunctions_1_0_CoreBackend::Functions::DepthMask': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLboolean, GLboolean, GLboolean,
      GLboolean) QOpenGLFunctions_1_0_CoreBackend::Functions::ColorMask': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctions_1_0_CoreBackend::Functions::StencilMask': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLdouble)
      QOpenGLFunctions_1_0_CoreBackend::Functions::ClearDepth': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint)
      QOpenGLFunctions_1_0_CoreBackend::Functions::ClearStencil': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat, GLfloat,
      GLfloat) QOpenGLFunctions_1_0_CoreBackend::Functions::ClearColor': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLbitfield)
      QOpenGLFunctions_1_0_CoreBackend::Functions::Clear': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::DrawBuffer': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLsizei,
      GLsizei, GLint, GLenum, GLenum, const GLvoid *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::TexImage2D': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLsizei,
      GLint, GLenum, GLenum, const GLvoid *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::TexImage1D': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLint *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::TexParameteriv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint)
      QOpenGLFunctions_1_0_CoreBackend::Functions::TexParameteri': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLfloat *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::TexParameterfv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLfloat)
      QOpenGLFunctions_1_0_CoreBackend::Functions::TexParameterf': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctions_1_0_CoreBackend::Functions::Scissor': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::PolygonMode': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat)
      QOpenGLFunctions_1_0_CoreBackend::Functions::PointSize': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat)
      QOpenGLFunctions_1_0_CoreBackend::Functions::LineWidth': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::Hint': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::FrontFace': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::CullFace': a data member
      of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_1_0_CoreBackend::Functions is created at the
      first use, not by 'QOpenGLFunctions_1_0_CoreBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_1_0_CoreBackend::Functions back
      gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_1_0_CoreBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_1_0_CoreBackend::Functions'

    #  Qt's '~QOpenGLFunctions_1_0_CoreBackend::Functions()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QOpenGLFunctions_1_0_CoreBackend::Functions behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN32QOpenGLFunctions_1_0_CoreBackend9FunctionsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QOpenGLFunctions_1_0_CoreBackend::Functions,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    Viewport = Field()
    DepthRange = Field()
    IsEnabled = Field()
    GetTexLevelParameteriv = Field()
    GetTexLevelParameterfv = Field()
    GetTexParameteriv = Field()
    GetTexParameterfv = Field()
    GetTexImage = Field()
    GetString = Field()
    GetIntegerv = Field()
    GetFloatv = Field()
    GetError = Field()
    GetDoublev = Field()
    GetBooleanv = Field()
    ReadPixels = Field()
    ReadBuffer = Field()
    PixelStorei = Field()
    PixelStoref = Field()
    DepthFunc = Field()
    StencilOp = Field()
    StencilFunc = Field()
    LogicOp = Field()
    BlendFunc = Field()
    Flush = Field()
    Finish = Field()
    Enable = Field()
    Disable = Field()
    DepthMask = Field()
    ColorMask = Field()
    StencilMask = Field()
    ClearDepth = Field()
    ClearStencil = Field()
    ClearColor = Field()
    Clear = Field()
    DrawBuffer = Field()
    TexImage2D = Field()
    TexImage1D = Field()
    TexParameteriv = Field()
    TexParameteri = Field()
    TexParameterfv = Field()
    TexParameterf = Field()
    Scissor = Field()
    PolygonMode = Field()
    PointSize = Field()
    LineWidth = Field()
    Hint = Field()
    FrontFace = Field()
    CullFace = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @Viewport.GET
    def _getViewport(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctions_1_0_CoreBackend::Functions::Viewport'.
      """
      #  reads the data member void (*)(GLint, GLint, GLsizei, GLsizei)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::Viewport
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions8Viewport',
      )

    @DepthRange.GET
    def _getDepthRange(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble, GLdouble)
      QOpenGLFunctions_1_0_CoreBackend::Functions::DepthRange'.
      """
      #  reads the data member void (*)(GLdouble, GLdouble)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::DepthRange
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions10DepthRa'
          'nge',
      )

    @IsEnabled.GET
    def _getIsEnabled(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::IsEnabled'.
      """
      #  reads the data member GLboolean (*)(GLenum)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::IsEnabled
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions9IsEnable'
          'd',
      )

    @GetTexLevelParameteriv.GET
    def _getGetTexLevelParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLenum, GLint *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexLevelParameteriv'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLenum, GLint *)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::
      #      GetTexLevelParameteriv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions22GetTexL'
          'evelParameteriv',
      )

    @GetTexLevelParameterfv.GET
    def _getGetTexLevelParameterfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLenum, GLfloat *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexLevelParameterfv'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLenum, GLfloat *)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::
      #      GetTexLevelParameterfv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions22GetTexL'
          'evelParameterfv',
      )

    @GetTexParameteriv.GET
    def _getGetTexParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexParameteriv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint *)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexParameteriv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions17GetTexP'
          'arameteriv',
      )

    @GetTexParameterfv.GET
    def _getGetTexParameterfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexParameterfv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLfloat *)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexParameterfv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions17GetTexP'
          'arameterfv',
      )

    @GetTexImage.GET
    def _getGetTexImage(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLenum, GLenum, GLvoid
      *) QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexImage'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLenum, GLenum, GLvoid
      #      *) QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexImage
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions11GetTexI'
          'mage',
      )

    @GetString.GET
    def _getGetString(self) -> Optional[int]:
      """
      Reads Qt's data member 'const GLubyte *(*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetString'.
      """
      #  reads the data member const GLubyte *(*)(GLenum)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::GetString
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions9GetStrin'
          'g',
      )

    @GetIntegerv.GET
    def _getGetIntegerv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetIntegerv'.
      """
      #  reads the data member void (*)(GLenum, GLint *)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::GetIntegerv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions11GetInte'
          'gerv',
      )

    @GetFloatv.GET
    def _getGetFloatv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLfloat *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetFloatv'.
      """
      #  reads the data member void (*)(GLenum, GLfloat *)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::GetFloatv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions9GetFloat'
          'v',
      )

    @GetError.GET
    def _getGetError(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLenum (*)()
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetError'.
      """
      #  reads the data member GLenum (*)()
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::GetError
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions8GetError',
      )

    @GetDoublev.GET
    def _getGetDoublev(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLdouble *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetDoublev'.
      """
      #  reads the data member void (*)(GLenum, GLdouble *)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::GetDoublev
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions10GetDoub'
          'lev',
      )

    @GetBooleanv.GET
    def _getGetBooleanv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLboolean *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetBooleanv'.
      """
      #  reads the data member void (*)(GLenum, GLboolean *)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::GetBooleanv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions11GetBool'
          'eanv',
      )

    @ReadPixels.GET
    def _getReadPixels(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLsizei, GLsizei,
      GLenum, GLenum, GLvoid *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::ReadPixels'.
      """
      #  reads the data member void (*)(GLint, GLint, GLsizei, GLsizei,
      #      GLenum, GLenum, GLvoid *)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::ReadPixels
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions10ReadPix'
          'els',
      )

    @ReadBuffer.GET
    def _getReadBuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::ReadBuffer'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::ReadBuffer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions10ReadBuf'
          'fer',
      )

    @PixelStorei.GET
    def _getPixelStorei(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint)
      QOpenGLFunctions_1_0_CoreBackend::Functions::PixelStorei'.
      """
      #  reads the data member void (*)(GLenum, GLint)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::PixelStorei
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions11PixelSt'
          'orei',
      )

    @PixelStoref.GET
    def _getPixelStoref(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLfloat)
      QOpenGLFunctions_1_0_CoreBackend::Functions::PixelStoref'.
      """
      #  reads the data member void (*)(GLenum, GLfloat)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::PixelStoref
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions11PixelSt'
          'oref',
      )

    @DepthFunc.GET
    def _getDepthFunc(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::DepthFunc'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::DepthFunc
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions9DepthFun'
          'c',
      )

    @StencilOp.GET
    def _getStencilOp(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::StencilOp'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLenum)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::StencilOp
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions9StencilO'
          'p',
      )

    @StencilFunc.GET
    def _getStencilFunc(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLuint)
      QOpenGLFunctions_1_0_CoreBackend::Functions::StencilFunc'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLuint)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::StencilFunc
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions11Stencil'
          'Func',
      )

    @LogicOp.GET
    def _getLogicOp(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::LogicOp'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::LogicOp
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions7LogicOp',
      )

    @BlendFunc.GET
    def _getBlendFunc(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::BlendFunc'.
      """
      #  reads the data member void (*)(GLenum, GLenum)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::BlendFunc
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions9BlendFun'
          'c',
      )

    @Flush.GET
    def _getFlush(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)()
      QOpenGLFunctions_1_0_CoreBackend::Functions::Flush'.
      """
      #  reads the data member void (*)()
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::Flush
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions5Flush',
      )

    @Finish.GET
    def _getFinish(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)()
      QOpenGLFunctions_1_0_CoreBackend::Functions::Finish'.
      """
      #  reads the data member void (*)()
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::Finish
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions6Finish',
      )

    @Enable.GET
    def _getEnable(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::Enable'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::Enable
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions6Enable',
      )

    @Disable.GET
    def _getDisable(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::Disable'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::Disable
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions7Disable',
      )

    @DepthMask.GET
    def _getDepthMask(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLboolean)
      QOpenGLFunctions_1_0_CoreBackend::Functions::DepthMask'.
      """
      #  reads the data member void (*)(GLboolean)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::DepthMask
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions9DepthMas'
          'k',
      )

    @ColorMask.GET
    def _getColorMask(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLboolean, GLboolean, GLboolean,
      GLboolean) QOpenGLFunctions_1_0_CoreBackend::Functions::ColorMask'.
      """
      #  reads the data member void (*)(GLboolean, GLboolean, GLboolean,
      #      GLboolean)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::ColorMask
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions9ColorMas'
          'k',
      )

    @StencilMask.GET
    def _getStencilMask(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctions_1_0_CoreBackend::Functions::StencilMask'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::StencilMask
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions11Stencil'
          'Mask',
      )

    @ClearDepth.GET
    def _getClearDepth(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLdouble)
      QOpenGLFunctions_1_0_CoreBackend::Functions::ClearDepth'.
      """
      #  reads the data member void (*)(GLdouble)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::ClearDepth
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions10ClearDe'
          'pth',
      )

    @ClearStencil.GET
    def _getClearStencil(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint)
      QOpenGLFunctions_1_0_CoreBackend::Functions::ClearStencil'.
      """
      #  reads the data member void (*)(GLint)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::ClearStencil
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions12ClearSt'
          'encil',
      )

    @ClearColor.GET
    def _getClearColor(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_0_CoreBackend::Functions::ClearColor'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::ClearColor
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions10ClearCo'
          'lor',
      )

    @Clear.GET
    def _getClear(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLbitfield)
      QOpenGLFunctions_1_0_CoreBackend::Functions::Clear'.
      """
      #  reads the data member void (*)(GLbitfield)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::Clear
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions5Clear',
      )

    @DrawBuffer.GET
    def _getDrawBuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::DrawBuffer'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::DrawBuffer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions10DrawBuf'
          'fer',
      )

    @TexImage2D.GET
    def _getTexImage2D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLsizei,
      GLsizei, GLint, GLenum, GLenum, const GLvoid *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::TexImage2D'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLint, GLsizei,
      #      GLsizei, GLint, GLenum, GLenum, const GLvoid *)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::TexImage2D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions10TexImag'
          'e2D',
      )

    @TexImage1D.GET
    def _getTexImage1D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLsizei, GLint,
      GLenum, GLenum, const GLvoid *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::TexImage1D'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLint, GLsizei, GLint,
      #      GLenum, GLenum, const GLvoid *)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::TexImage1D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions10TexImag'
          'e1D',
      )

    @TexParameteriv.GET
    def _getTexParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLint *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::TexParameteriv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLint *)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::TexParameteriv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions14TexPara'
          'meteriv',
      )

    @TexParameteri.GET
    def _getTexParameteri(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint)
      QOpenGLFunctions_1_0_CoreBackend::Functions::TexParameteri'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::TexParameteri
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions13TexPara'
          'meteri',
      )

    @TexParameterfv.GET
    def _getTexParameterfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLfloat *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::TexParameterfv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLfloat *)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::TexParameterfv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions14TexPara'
          'meterfv',
      )

    @TexParameterf.GET
    def _getTexParameterf(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLfloat)
      QOpenGLFunctions_1_0_CoreBackend::Functions::TexParameterf'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLfloat)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::TexParameterf
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions13TexPara'
          'meterf',
      )

    @Scissor.GET
    def _getScissor(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctions_1_0_CoreBackend::Functions::Scissor'.
      """
      #  reads the data member void (*)(GLint, GLint, GLsizei, GLsizei)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::Scissor
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions7Scissor',
      )

    @PolygonMode.GET
    def _getPolygonMode(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::PolygonMode'.
      """
      #  reads the data member void (*)(GLenum, GLenum)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::PolygonMode
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions11Polygon'
          'Mode',
      )

    @PointSize.GET
    def _getPointSize(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat)
      QOpenGLFunctions_1_0_CoreBackend::Functions::PointSize'.
      """
      #  reads the data member void (*)(GLfloat)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::PointSize
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions9PointSiz'
          'e',
      )

    @LineWidth.GET
    def _getLineWidth(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat)
      QOpenGLFunctions_1_0_CoreBackend::Functions::LineWidth'.
      """
      #  reads the data member void (*)(GLfloat)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::LineWidth
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions9LineWidt'
          'h',
      )

    @Hint.GET
    def _getHint(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::Hint'.
      """
      #  reads the data member void (*)(GLenum, GLenum)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::Hint
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions4Hint',
      )

    @FrontFace.GET
    def _getFrontFace(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::FrontFace'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::FrontFace
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions9FrontFac'
          'e',
      )

    @CullFace.GET
    def _getCullFace(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::CullFace'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctions_1_0_CoreBackend::Functions::CullFace
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions8CullFace',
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
      Gives a new QOpenGLFunctions_1_0_CoreBackend::Functions made by Qt's
      copy constructor: a C++ QOpenGLFunctions_1_0_CoreBackend::Functions of
      its own, which Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_1_0_CoreBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_1_0_CoreBackend::Functions whole."""
      return QOpenGLFunctions_1_0_CoreBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_1_0_CoreBackend::Functions::Functions()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_1_0_corebackend-functions.html
      """
      #  QOpenGLFunctions_1_0_CoreBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_1_0_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN32QOpenGLFunctions_1_0_CoreBackend9FunctionsC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_1_0_CoreBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_1_0_CoreBackend::Functions::Functions(const
      QOpenGLFunctions_1_0_CoreBackend::Functions &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_1_0_corebackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_1_0_CoreBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_1_0_CoreBackend::Functions, which stays Python's
        own.
      """
      #  QOpenGLFunctions_1_0_CoreBackend::Functions::Functions(const
      #      QOpenGLFunctions_1_0_CoreBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_1_0_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN32QOpenGLFunctions_1_0_CoreBackend9FunctionsC1ERKS0'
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
    Calls Qt's 'Version QOpenGLFunctions_1_0_CoreBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_0_corebackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_1_0_CoreBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN32QOpenGLFunctions_1_0_CoreBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_1_0_CoreBackend'

  #  Qt's '~QOpenGLFunctions_1_0_CoreBackend()'. Naming it makes this a value
  #  class: Python owns every C++ QOpenGLFunctions_1_0_CoreBackend behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QOpenGLFunctions_1_0_CoreBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_1_0_CoreBackend:
    """
    Gives a new QOpenGLFunctions_1_0_CoreBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_1_0_CoreBackend of its own, which
    Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_1_0_CoreBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_1_0_CoreBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_1_0_CoreBackend whole."""
    return QOpenGLFunctions_1_0_CoreBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_1_0_CoreBackend) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLFunctions_1_0_CoreBackend::QOpenGLFunctions_1_0_CoreBackend(const
    QOpenGLFunctions_1_0_CoreBackend &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_0_corebackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_1_0_CoreBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_1_0_CoreBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_1_0_CoreBackend::
    #      QOpenGLFunctions_1_0_CoreBackend(const
    #      QOpenGLFunctions_1_0_CoreBackend &other)
    self._noteCreation(
        QOpenGLFunctions_1_0_CoreBackend, lambda: Rituals.callFrom(
            'QtOpenGL', 'ritual_ZN32QOpenGLFunctions_1_0_CoreBackendC1ERKS_',
            self._valueOf(other),
        ))

  def init(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_0_CoreBackend::init()': asks the
    context of the backend for the address of each function of OpenGL 1.0 the
    backend holds by its name, and keeps it in the backend, as Qt's
    constructor does. Written by hand, on the hand ritual
    'ritual_cute_functions_1_0_core_backend_init', a copy of Qt's lines: Qt's
    library has no name for the function.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_0_corebackend.html

    Raises
    ------

    RuntimeError
      The backend has no context: Qt would read through a null address.
    """
    #  void QOpenGLFunctions_1_0_CoreBackend::init()
    ritual = 'ritual_cute_functions_1_0_core_backend_init'
    if not self.uglySide.call(ritual):
      infoSpec = """The backend has no context, which
      QOpenGLFunctions_1_0_CoreBackend.init asks for the functions of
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
