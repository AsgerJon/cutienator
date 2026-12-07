"""
QOpenGLFunctions_4_0_CoreBackend binding of the Qt C++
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


class QOpenGLFunctions_4_0_CoreBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_4_0_CoreBackend: a plain Python
  object standing in front of one C++ QOpenGLFunctions_4_0_CoreBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_4_0_CoreBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_4_0_CoreBackend around as a copy, so every C++
  QOpenGLFunctions_4_0_CoreBackend behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_4_0_CoreBackend that has a ritual
  and that Python can call so far, 2 names in all: 'versionStatus', 'init'.
  It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QOpenGLFunctions_4_0_CoreBackend::~QOpenGLFunctions_4_0_CoreBackend()':
    the destructor: Python removes its C++ QOpenGLFunctions_4_0_CoreBackend
    by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on
  'QOpenGLFunctions_4_0_CoreBackend.

  What to expect
  --------------

  - The C++ QOpenGLFunctions_4_0_CoreBackend is created at the first use, not
    by 'QOpenGLFunctions_4_0_CoreBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_4_0_CoreBackend back gives a copy
    the ritual made for Python, in a new cute
    QOpenGLFunctions_4_0_CoreBackend.
  - Qt's private 'init', for which Qt's library has no name, is written by
    hand on Qt's code: 'backend.init()' asks the backend's context again for
    the address of each function of OpenGL 4.0 the class declares. A backend
    without a context is refused with 'RuntimeError'.
  """

  #  The classes Qt writes inside QOpenGLFunctions_4_0_CoreBackend, each a
  #  class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_4_0_CoreBackend::Functions: a
    plain Python object standing in front of one C++
    QOpenGLFunctions_4_0_CoreBackend::Functions.

    C++ hands a QOpenGLFunctions_4_0_CoreBackend::Functions around as a copy,
    so every C++ QOpenGLFunctions_4_0_CoreBackend::Functions behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_4_0_CoreBackend::Functions yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QOpenGLFunctions_4_0_CoreBackend::Functions that Python can read are
    attributes, 46 in all: 'GetQueryIndexediv', 'EndQueryIndexed',
    'BeginQueryIndexed', 'DrawTransformFeedbackStream',
    'DrawTransformFeedback', 'ResumeTransformFeedback',
    'PauseTransformFeedback', 'IsTransformFeedback', 'GenTransformFeedbacks',
    'DeleteTransformFeedbacks', 'BindTransformFeedback', 'PatchParameterfv',
    'PatchParameteri', 'GetProgramStageiv', 'GetUniformSubroutineuiv',
    'UniformSubroutinesuiv', 'GetActiveSubroutineName',
    'GetActiveSubroutineUniformName', 'GetActiveSubroutineUniformiv',
    'GetSubroutineIndex', 'GetSubroutineUniformLocation', 'GetUniformdv',
    'UniformMatrix4x3dv', 'UniformMatrix4x2dv', 'UniformMatrix3x4dv',
    'UniformMatrix3x2dv', 'UniformMatrix2x4dv', 'UniformMatrix2x3dv',
    'UniformMatrix4dv', 'UniformMatrix3dv', 'UniformMatrix2dv', 'Uniform4dv',
    'Uniform3dv', 'Uniform2dv', 'Uniform1dv', 'Uniform4d', 'Uniform3d',
    'Uniform2d', 'Uniform1d', 'DrawElementsIndirect', 'DrawArraysIndirect',
    'BlendFuncSeparatei', 'BlendFunci', 'BlendEquationSeparatei',
    'BlendEquationi', 'MinSampleShading'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_4_0_CoreBackend::Functions::~Functions()': the
      destructor: Python removes its C++
      QOpenGLFunctions_4_0_CoreBackend::Functions by it, and has no other use
      for it.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::GetQueryIndexediv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_4_0_CoreBackend::Functions::EndQueryIndexed': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLuint)
      QOpenGLFunctions_4_0_CoreBackend::Functions::BeginQueryIndexed': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLuint)
      QOpenGLFunctions_4_0_CoreBackend::Functions::
      DrawTransformFeedbackStream': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_4_0_CoreBackend::Functions::DrawTransformFeedback': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)()
      QOpenGLFunctions_4_0_CoreBackend::Functions::ResumeTransformFeedback':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)()
      QOpenGLFunctions_4_0_CoreBackend::Functions::PauseTransformFeedback': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLuint)
      QOpenGLFunctions_4_0_CoreBackend::Functions::IsTransformFeedback': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::GenTransformFeedbacks': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, const GLuint *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::DeleteTransformFeedbacks':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_4_0_CoreBackend::Functions::BindTransformFeedback': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLfloat *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::PatchParameterfv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint)
      QOpenGLFunctions_4_0_CoreBackend::Functions::PatchParameteri': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLenum, GLint *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::GetProgramStageiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLuint *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::GetUniformSubroutineuiv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, const GLuint *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformSubroutinesuiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLuint, GLsizei,
      GLsizei *, GLchar *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::GetActiveSubroutineName':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLuint, GLsizei,
      GLsizei *, GLchar *) QOpenGLFunctions_4_0_CoreBackend::Functions::
      GetActiveSubroutineUniformName': a data member of a type Python has no
      way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLuint, GLenum,
      GLint *) QOpenGLFunctions_4_0_CoreBackend::Functions::
      GetActiveSubroutineUniformiv': a data member of a type Python has no
      way to hand over yet.
    - Qt's 'writes the data member GLuint (*)(GLuint, GLenum, const GLchar *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::GetSubroutineIndex': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLint (*)(GLuint, GLenum, const GLchar *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::
      GetSubroutineUniformLocation': a data member of a type Python has no
      way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLint, GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::GetUniformdv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, GLboolean, const
      GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix4x3dv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, GLboolean, const
      GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix4x2dv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, GLboolean, const
      GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix3x4dv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, GLboolean, const
      GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix3x2dv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, GLboolean, const
      GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix2x4dv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, GLboolean, const
      GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix2x3dv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, GLboolean, const
      GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix4dv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, GLboolean, const
      GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix3dv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, GLboolean, const
      GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix2dv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform4dv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform3dv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform2dv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLsizei, const GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform1dv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLdouble, GLdouble,
      GLdouble, GLdouble)
      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform4d': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLdouble, GLdouble,
      GLdouble) QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform3d': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLdouble, GLdouble)
      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform2d': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLdouble)
      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform1d': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, const GLvoid *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::DrawElementsIndirect': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, const GLvoid *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::DrawArraysIndirect': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLenum, GLenum,
      GLenum)
      QOpenGLFunctions_4_0_CoreBackend::Functions::BlendFuncSeparatei': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLenum)
      QOpenGLFunctions_4_0_CoreBackend::Functions::BlendFunci': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLenum)
      QOpenGLFunctions_4_0_CoreBackend::Functions::BlendEquationSeparatei': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum)
      QOpenGLFunctions_4_0_CoreBackend::Functions::BlendEquationi': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat)
      QOpenGLFunctions_4_0_CoreBackend::Functions::MinSampleShading': a data
      member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_4_0_CoreBackend::Functions is created at the
      first use, not by 'QOpenGLFunctions_4_0_CoreBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_4_0_CoreBackend::Functions back
      gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_4_0_CoreBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_4_0_CoreBackend::Functions'

    #  Qt's '~QOpenGLFunctions_4_0_CoreBackend::Functions()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QOpenGLFunctions_4_0_CoreBackend::Functions behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN32QOpenGLFunctions_4_0_CoreBackend9FunctionsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QOpenGLFunctions_4_0_CoreBackend::Functions,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    GetQueryIndexediv = Field()
    EndQueryIndexed = Field()
    BeginQueryIndexed = Field()
    DrawTransformFeedbackStream = Field()
    DrawTransformFeedback = Field()
    ResumeTransformFeedback = Field()
    PauseTransformFeedback = Field()
    IsTransformFeedback = Field()
    GenTransformFeedbacks = Field()
    DeleteTransformFeedbacks = Field()
    BindTransformFeedback = Field()
    PatchParameterfv = Field()
    PatchParameteri = Field()
    GetProgramStageiv = Field()
    GetUniformSubroutineuiv = Field()
    UniformSubroutinesuiv = Field()
    GetActiveSubroutineName = Field()
    GetActiveSubroutineUniformName = Field()
    GetActiveSubroutineUniformiv = Field()
    GetSubroutineIndex = Field()
    GetSubroutineUniformLocation = Field()
    GetUniformdv = Field()
    UniformMatrix4x3dv = Field()
    UniformMatrix4x2dv = Field()
    UniformMatrix3x4dv = Field()
    UniformMatrix3x2dv = Field()
    UniformMatrix2x4dv = Field()
    UniformMatrix2x3dv = Field()
    UniformMatrix4dv = Field()
    UniformMatrix3dv = Field()
    UniformMatrix2dv = Field()
    Uniform4dv = Field()
    Uniform3dv = Field()
    Uniform2dv = Field()
    Uniform1dv = Field()
    Uniform4d = Field()
    Uniform3d = Field()
    Uniform2d = Field()
    Uniform1d = Field()
    DrawElementsIndirect = Field()
    DrawArraysIndirect = Field()
    BlendFuncSeparatei = Field()
    BlendFunci = Field()
    BlendEquationSeparatei = Field()
    BlendEquationi = Field()
    MinSampleShading = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @GetQueryIndexediv.GET
    def _getGetQueryIndexediv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::GetQueryIndexediv'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLenum, GLint *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::GetQueryIndexediv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions17GetQuer'
          'yIndexediv',
      )

    @EndQueryIndexed.GET
    def _getEndQueryIndexed(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_4_0_CoreBackend::Functions::EndQueryIndexed'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::EndQueryIndexed
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions15EndQuer'
          'yIndexed',
      )

    @BeginQueryIndexed.GET
    def _getBeginQueryIndexed(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLuint)
      QOpenGLFunctions_4_0_CoreBackend::Functions::BeginQueryIndexed'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLuint)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::BeginQueryIndexed
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions17BeginQu'
          'eryIndexed',
      )

    @DrawTransformFeedbackStream.GET
    def _getDrawTransformFeedbackStream(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLuint)
      QOpenGLFunctions_4_0_CoreBackend::Functions::DrawTransformFeedbackStream'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLuint)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::
      #      DrawTransformFeedbackStream
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions27DrawTra'
          'nsformFeedbackStream',
      )

    @DrawTransformFeedback.GET
    def _getDrawTransformFeedback(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_4_0_CoreBackend::Functions::DrawTransformFeedback'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::
      #      DrawTransformFeedback
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions21DrawTra'
          'nsformFeedback',
      )

    @ResumeTransformFeedback.GET
    def _getResumeTransformFeedback(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)()
      QOpenGLFunctions_4_0_CoreBackend::Functions::ResumeTransformFeedback'.
      """
      #  reads the data member void (*)()
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::
      #      ResumeTransformFeedback
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions23ResumeT'
          'ransformFeedback',
      )

    @PauseTransformFeedback.GET
    def _getPauseTransformFeedback(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)()
      QOpenGLFunctions_4_0_CoreBackend::Functions::PauseTransformFeedback'.
      """
      #  reads the data member void (*)()
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::
      #      PauseTransformFeedback
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions22PauseTr'
          'ansformFeedback',
      )

    @IsTransformFeedback.GET
    def _getIsTransformFeedback(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLuint)
      QOpenGLFunctions_4_0_CoreBackend::Functions::IsTransformFeedback'.
      """
      #  reads the data member GLboolean (*)(GLuint)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::IsTransformFeedback
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions19IsTrans'
          'formFeedback',
      )

    @GenTransformFeedbacks.GET
    def _getGenTransformFeedbacks(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::GenTransformFeedbacks'.
      """
      #  reads the data member void (*)(GLsizei, GLuint *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::
      #      GenTransformFeedbacks
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions21GenTran'
          'sformFeedbacks',
      )

    @DeleteTransformFeedbacks.GET
    def _getDeleteTransformFeedbacks(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, const GLuint *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::DeleteTransformFeedbacks'.
      """
      #  reads the data member void (*)(GLsizei, const GLuint *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::
      #      DeleteTransformFeedbacks
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions24DeleteT'
          'ransformFeedbacks',
      )

    @BindTransformFeedback.GET
    def _getBindTransformFeedback(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_4_0_CoreBackend::Functions::BindTransformFeedback'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::
      #      BindTransformFeedback
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions21BindTra'
          'nsformFeedback',
      )

    @PatchParameterfv.GET
    def _getPatchParameterfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLfloat *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::PatchParameterfv'.
      """
      #  reads the data member void (*)(GLenum, const GLfloat *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::PatchParameterfv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions16PatchPa'
          'rameterfv',
      )

    @PatchParameteri.GET
    def _getPatchParameteri(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint)
      QOpenGLFunctions_4_0_CoreBackend::Functions::PatchParameteri'.
      """
      #  reads the data member void (*)(GLenum, GLint)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::PatchParameteri
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions15PatchPa'
          'rameteri',
      )

    @GetProgramStageiv.GET
    def _getGetProgramStageiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLenum, GLint *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::GetProgramStageiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLenum, GLint *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::GetProgramStageiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions17GetProg'
          'ramStageiv',
      )

    @GetUniformSubroutineuiv.GET
    def _getGetUniformSubroutineuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLuint *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::GetUniformSubroutineuiv'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLuint *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::
      #      GetUniformSubroutineuiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions23GetUnif'
          'ormSubroutineuiv',
      )

    @UniformSubroutinesuiv.GET
    def _getUniformSubroutinesuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, const GLuint *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformSubroutinesuiv'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, const GLuint *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::
      #      UniformSubroutinesuiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions21Uniform'
          'Subroutinesuiv',
      )

    @GetActiveSubroutineName.GET
    def _getGetActiveSubroutineName(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLuint, GLsizei,
      GLsizei *, GLchar *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::GetActiveSubroutineName'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLuint, GLsizei,
      #      GLsizei *, GLchar *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::
      #      GetActiveSubroutineName
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions23GetActi'
          'veSubroutineName',
      )

    @GetActiveSubroutineUniformName.GET
    def _getGetActiveSubroutineUniformName(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLuint, GLsizei,
      GLsizei *, GLchar *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::GetActiveSubroutineUniformName'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLuint, GLsizei,
      #      GLsizei *, GLchar *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::
      #      GetActiveSubroutineUniformName
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions30GetActi'
          'veSubroutineUniformName',
      )

    @GetActiveSubroutineUniformiv.GET
    def _getGetActiveSubroutineUniformiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLuint, GLenum, GLint
      *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::GetActiveSubroutineUniformiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLuint, GLenum, GLint
      #      *) QOpenGLFunctions_4_0_CoreBackend::Functions::
      #      GetActiveSubroutineUniformiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions28GetActi'
          'veSubroutineUniformiv',
      )

    @GetSubroutineIndex.GET
    def _getGetSubroutineIndex(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLuint (*)(GLuint, GLenum, const GLchar *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::GetSubroutineIndex'.
      """
      #  reads the data member GLuint (*)(GLuint, GLenum, const GLchar *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::GetSubroutineIndex
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions18GetSubr'
          'outineIndex',
      )

    @GetSubroutineUniformLocation.GET
    def _getGetSubroutineUniformLocation(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLint (*)(GLuint, GLenum, const GLchar *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::GetSubroutineUniformLocation'.
      """
      #  reads the data member GLint (*)(GLuint, GLenum, const GLchar *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::
      #      GetSubroutineUniformLocation
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions28GetSubr'
          'outineUniformLocation',
      )

    @GetUniformdv.GET
    def _getGetUniformdv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLint, GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::GetUniformdv'.
      """
      #  reads the data member void (*)(GLuint, GLint, GLdouble *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::GetUniformdv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions12GetUnif'
          'ormdv',
      )

    @UniformMatrix4x3dv.GET
    def _getUniformMatrix4x3dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, GLboolean, const
      GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix4x3dv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, GLboolean, const
      #      GLdouble *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix4x3dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions18Uniform'
          'Matrix4x3dv',
      )

    @UniformMatrix4x2dv.GET
    def _getUniformMatrix4x2dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, GLboolean, const
      GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix4x2dv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, GLboolean, const
      #      GLdouble *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix4x2dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions18Uniform'
          'Matrix4x2dv',
      )

    @UniformMatrix3x4dv.GET
    def _getUniformMatrix3x4dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, GLboolean, const
      GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix3x4dv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, GLboolean, const
      #      GLdouble *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix3x4dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions18Uniform'
          'Matrix3x4dv',
      )

    @UniformMatrix3x2dv.GET
    def _getUniformMatrix3x2dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, GLboolean, const
      GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix3x2dv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, GLboolean, const
      #      GLdouble *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix3x2dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions18Uniform'
          'Matrix3x2dv',
      )

    @UniformMatrix2x4dv.GET
    def _getUniformMatrix2x4dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, GLboolean, const
      GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix2x4dv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, GLboolean, const
      #      GLdouble *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix2x4dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions18Uniform'
          'Matrix2x4dv',
      )

    @UniformMatrix2x3dv.GET
    def _getUniformMatrix2x3dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, GLboolean, const
      GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix2x3dv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, GLboolean, const
      #      GLdouble *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix2x3dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions18Uniform'
          'Matrix2x3dv',
      )

    @UniformMatrix4dv.GET
    def _getUniformMatrix4dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, GLboolean, const
      GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix4dv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, GLboolean, const
      #      GLdouble *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix4dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions16Uniform'
          'Matrix4dv',
      )

    @UniformMatrix3dv.GET
    def _getUniformMatrix3dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, GLboolean, const
      GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix3dv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, GLboolean, const
      #      GLdouble *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix3dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions16Uniform'
          'Matrix3dv',
      )

    @UniformMatrix2dv.GET
    def _getUniformMatrix2dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, GLboolean, const
      GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix2dv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, GLboolean, const
      #      GLdouble *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix2dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions16Uniform'
          'Matrix2dv',
      )

    @Uniform4dv.GET
    def _getUniform4dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform4dv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLdouble *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform4dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions10Uniform'
          '4dv',
      )

    @Uniform3dv.GET
    def _getUniform3dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform3dv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLdouble *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform3dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions10Uniform'
          '3dv',
      )

    @Uniform2dv.GET
    def _getUniform2dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform2dv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLdouble *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform2dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions10Uniform'
          '2dv',
      )

    @Uniform1dv.GET
    def _getUniform1dv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLsizei, const GLdouble *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform1dv'.
      """
      #  reads the data member void (*)(GLint, GLsizei, const GLdouble *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform1dv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions10Uniform'
          '1dv',
      )

    @Uniform4d.GET
    def _getUniform4d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLdouble, GLdouble, GLdouble,
      GLdouble) QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform4d'.
      """
      #  reads the data member void (*)(GLint, GLdouble, GLdouble, GLdouble,
      #      GLdouble) QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform4d
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions9Uniform4'
          'd',
      )

    @Uniform3d.GET
    def _getUniform3d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform3d'.
      """
      #  reads the data member void (*)(GLint, GLdouble, GLdouble, GLdouble)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform3d
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions9Uniform3'
          'd',
      )

    @Uniform2d.GET
    def _getUniform2d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLdouble, GLdouble)
      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform2d'.
      """
      #  reads the data member void (*)(GLint, GLdouble, GLdouble)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform2d
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions9Uniform2'
          'd',
      )

    @Uniform1d.GET
    def _getUniform1d(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLdouble)
      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform1d'.
      """
      #  reads the data member void (*)(GLint, GLdouble)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform1d
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions9Uniform1'
          'd',
      )

    @DrawElementsIndirect.GET
    def _getDrawElementsIndirect(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, const GLvoid *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::DrawElementsIndirect'.
      """
      #  reads the data member void (*)(GLenum, GLenum, const GLvoid *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::
      #      DrawElementsIndirect
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions20DrawEle'
          'mentsIndirect',
      )

    @DrawArraysIndirect.GET
    def _getDrawArraysIndirect(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, const GLvoid *)
      QOpenGLFunctions_4_0_CoreBackend::Functions::DrawArraysIndirect'.
      """
      #  reads the data member void (*)(GLenum, const GLvoid *)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::DrawArraysIndirect
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions18DrawArr'
          'aysIndirect',
      )

    @BlendFuncSeparatei.GET
    def _getBlendFuncSeparatei(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLenum, GLenum,
      GLenum)
      QOpenGLFunctions_4_0_CoreBackend::Functions::BlendFuncSeparatei'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLenum, GLenum,
      #      GLenum)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::BlendFuncSeparatei
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions18BlendFu'
          'ncSeparatei',
      )

    @BlendFunci.GET
    def _getBlendFunci(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLenum)
      QOpenGLFunctions_4_0_CoreBackend::Functions::BlendFunci'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLenum)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::BlendFunci
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions10BlendFu'
          'nci',
      )

    @BlendEquationSeparatei.GET
    def _getBlendEquationSeparatei(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLenum)
      QOpenGLFunctions_4_0_CoreBackend::Functions::BlendEquationSeparatei'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLenum)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::
      #      BlendEquationSeparatei
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions22BlendEq'
          'uationSeparatei',
      )

    @BlendEquationi.GET
    def _getBlendEquationi(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum)
      QOpenGLFunctions_4_0_CoreBackend::Functions::BlendEquationi'.
      """
      #  reads the data member void (*)(GLuint, GLenum)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::BlendEquationi
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions14BlendEq'
          'uationi',
      )

    @MinSampleShading.GET
    def _getMinSampleShading(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat)
      QOpenGLFunctions_4_0_CoreBackend::Functions::MinSampleShading'.
      """
      #  reads the data member void (*)(GLfloat)
      #      QOpenGLFunctions_4_0_CoreBackend::Functions::MinSampleShading
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions16MinSamp'
          'leShading',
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
      Gives a new QOpenGLFunctions_4_0_CoreBackend::Functions made by Qt's
      copy constructor: a C++ QOpenGLFunctions_4_0_CoreBackend::Functions of
      its own, which Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_4_0_CoreBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_4_0_CoreBackend::Functions whole."""
      return QOpenGLFunctions_4_0_CoreBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_4_0_CoreBackend::Functions::Functions()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_4_0_corebackend-functions.html
      """
      #  QOpenGLFunctions_4_0_CoreBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_4_0_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN32QOpenGLFunctions_4_0_CoreBackend9FunctionsC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_4_0_CoreBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_4_0_CoreBackend::Functions::Functions(const
      QOpenGLFunctions_4_0_CoreBackend::Functions &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_4_0_corebackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_4_0_CoreBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_4_0_CoreBackend::Functions, which stays Python's
        own.
      """
      #  QOpenGLFunctions_4_0_CoreBackend::Functions::Functions(const
      #      QOpenGLFunctions_4_0_CoreBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_4_0_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN32QOpenGLFunctions_4_0_CoreBackend9FunctionsC1ERKS0'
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
    Calls Qt's 'Version QOpenGLFunctions_4_0_CoreBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_0_corebackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_4_0_CoreBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN32QOpenGLFunctions_4_0_CoreBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_4_0_CoreBackend'

  #  Qt's '~QOpenGLFunctions_4_0_CoreBackend()'. Naming it makes this a value
  #  class: Python owns every C++ QOpenGLFunctions_4_0_CoreBackend behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QOpenGLFunctions_4_0_CoreBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_4_0_CoreBackend:
    """
    Gives a new QOpenGLFunctions_4_0_CoreBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_4_0_CoreBackend of its own, which
    Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_4_0_CoreBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_4_0_CoreBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_4_0_CoreBackend whole."""
    return QOpenGLFunctions_4_0_CoreBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_4_0_CoreBackend) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLFunctions_4_0_CoreBackend::QOpenGLFunctions_4_0_CoreBackend(const
    QOpenGLFunctions_4_0_CoreBackend &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_0_corebackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_4_0_CoreBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_4_0_CoreBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_4_0_CoreBackend::
    #      QOpenGLFunctions_4_0_CoreBackend(const
    #      QOpenGLFunctions_4_0_CoreBackend &other)
    self._noteCreation(
        QOpenGLFunctions_4_0_CoreBackend, lambda: Rituals.callFrom(
            'QtOpenGL', 'ritual_ZN32QOpenGLFunctions_4_0_CoreBackendC1ERKS_',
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
    of OpenGL 4.0 the class declares, and keeps them in the backend, as Qt's
    private 'void QOpenGLFunctions_4_0_CoreBackend::init()' does, which Qt's
    constructor calls. Written by hand on Qt's code, by the ritual
    'ritual_cute_functions_4_0_core_backend_init': Qt's library has no name
    for it. A function the context has no address for (one the driver
    lacks, or any, where the context is not created) is kept as null, as in
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_0_corebackend.html

    Raises
    ------

    RuntimeError
      The backend has no context ('context' is None): Qt would read
      through a null address. Nothing reaches the context.
    """
    #  void QOpenGLFunctions_4_0_CoreBackend::init()
    asked = self.uglySide.call(
        'ritual_cute_functions_4_0_core_backend_init')
    if not asked:
      infoSpec = """The QOpenGLFunctions_4_0_CoreBackend has no context to
      ask for the addresses of its functions: 'context' is None."""
      raise RuntimeError(' '.join(infoSpec.split()))
