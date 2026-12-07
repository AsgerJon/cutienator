"""
QOpenGLFunctions_3_1_CoreBackend binding of the Qt C++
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


class QOpenGLFunctions_3_1_CoreBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_3_1_CoreBackend: a plain Python
  object standing in front of one C++ QOpenGLFunctions_3_1_CoreBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_3_1_CoreBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_3_1_CoreBackend around as a copy, so every C++
  QOpenGLFunctions_3_1_CoreBackend behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_3_1_CoreBackend that has a ritual
  and that Python can call so far, 2 names in all: 'versionStatus', 'init'.
  It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QOpenGLFunctions_3_1_CoreBackend::~QOpenGLFunctions_3_1_CoreBackend()':
    the destructor: Python removes its C++ QOpenGLFunctions_3_1_CoreBackend
    by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on
  'QOpenGLFunctions_3_1_CoreBackend::init()', which Qt's library has no name
  for (the constructor from a QOpenGLContext, whose lines in Qt's header call
  it).

  What to expect
  --------------

  - The C++ QOpenGLFunctions_3_1_CoreBackend is created at the first use, not
    by 'QOpenGLFunctions_3_1_CoreBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_3_1_CoreBackend back gives a copy
    the ritual made for Python, in a new cute
    QOpenGLFunctions_3_1_CoreBackend.
  - Qt's 'init', which Qt's library has no name for, is written by hand, on a
    hand ritual copying Qt's lines: 'backend.init()' asks the context of the
    backend for its functions of OpenGL again, and raises 'RuntimeError'
    where the backend has no context.
  """

  #  The classes Qt writes inside QOpenGLFunctions_3_1_CoreBackend, each a
  #  class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_3_1_CoreBackend::Functions: a
    plain Python object standing in front of one C++
    QOpenGLFunctions_3_1_CoreBackend::Functions.

    C++ hands a QOpenGLFunctions_3_1_CoreBackend::Functions around as a copy,
    so every C++ QOpenGLFunctions_3_1_CoreBackend::Functions behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_3_1_CoreBackend::Functions yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QOpenGLFunctions_3_1_CoreBackend::Functions that Python can read are
    attributes, 12 in all: 'CopyBufferSubData', 'UniformBlockBinding',
    'GetActiveUniformBlockName', 'GetActiveUniformBlockiv',
    'GetUniformBlockIndex', 'GetActiveUniformName', 'GetActiveUniformsiv',
    'GetUniformIndices', 'PrimitiveRestartIndex', 'TexBuffer',
    'DrawElementsInstanced', 'DrawArraysInstanced'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_3_1_CoreBackend::Functions::~Functions()': the
      destructor: Python removes its C++
      QOpenGLFunctions_3_1_CoreBackend::Functions by it, and has no other use
      for it.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLintptr,
      GLintptr, GLsizeiptr)
      QOpenGLFunctions_3_1_CoreBackend::Functions::CopyBufferSubData': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_3_1_CoreBackend::Functions::UniformBlockBinding': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLsizei, GLsizei
      *, GLchar *) QOpenGLFunctions_3_1_CoreBackend::Functions::
      GetActiveUniformBlockName': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLenum, GLint *)
      QOpenGLFunctions_3_1_CoreBackend::Functions::GetActiveUniformBlockiv':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLuint (*)(GLuint, const GLchar *)
      QOpenGLFunctions_3_1_CoreBackend::Functions::GetUniformBlockIndex': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLsizei, GLsizei
      *, GLchar *)
      QOpenGLFunctions_3_1_CoreBackend::Functions::GetActiveUniformName': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, const GLuint *,
      GLenum, GLint *)
      QOpenGLFunctions_3_1_CoreBackend::Functions::GetActiveUniformsiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLsizei, const GLchar
      *const *, GLuint *)
      QOpenGLFunctions_3_1_CoreBackend::Functions::GetUniformIndices': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint)
      QOpenGLFunctions_3_1_CoreBackend::Functions::PrimitiveRestartIndex': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLuint)
      QOpenGLFunctions_3_1_CoreBackend::Functions::TexBuffer': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, const
      GLvoid *, GLsizei)
      QOpenGLFunctions_3_1_CoreBackend::Functions::DrawElementsInstanced': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLsizei, GLsizei)
      QOpenGLFunctions_3_1_CoreBackend::Functions::DrawArraysInstanced': a
      data member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_3_1_CoreBackend::Functions is created at the
      first use, not by 'QOpenGLFunctions_3_1_CoreBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_3_1_CoreBackend::Functions back
      gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_3_1_CoreBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_3_1_CoreBackend::Functions'

    #  Qt's '~QOpenGLFunctions_3_1_CoreBackend::Functions()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QOpenGLFunctions_3_1_CoreBackend::Functions behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN32QOpenGLFunctions_3_1_CoreBackend9FunctionsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QOpenGLFunctions_3_1_CoreBackend::Functions,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    CopyBufferSubData = Field()
    UniformBlockBinding = Field()
    GetActiveUniformBlockName = Field()
    GetActiveUniformBlockiv = Field()
    GetUniformBlockIndex = Field()
    GetActiveUniformName = Field()
    GetActiveUniformsiv = Field()
    GetUniformIndices = Field()
    PrimitiveRestartIndex = Field()
    TexBuffer = Field()
    DrawElementsInstanced = Field()
    DrawArraysInstanced = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @CopyBufferSubData.GET
    def _getCopyBufferSubData(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLintptr, GLintptr,
      GLsizeiptr)
      QOpenGLFunctions_3_1_CoreBackend::Functions::CopyBufferSubData'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLintptr, GLintptr,
      #      GLsizeiptr)
      #      QOpenGLFunctions_3_1_CoreBackend::Functions::CopyBufferSubData
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_1_CoreBackend9Functions17CopyBuf'
          'ferSubData',
      )

    @UniformBlockBinding.GET
    def _getUniformBlockBinding(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_3_1_CoreBackend::Functions::UniformBlockBinding'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLuint)
      #      QOpenGLFunctions_3_1_CoreBackend::Functions::UniformBlockBinding
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_1_CoreBackend9Functions19Uniform'
          'BlockBinding',
      )

    @GetActiveUniformBlockName.GET
    def _getGetActiveUniformBlockName(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLsizei, GLsizei *,
      GLchar *)
      QOpenGLFunctions_3_1_CoreBackend::Functions::GetActiveUniformBlockName'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *,
      #      GLchar *) QOpenGLFunctions_3_1_CoreBackend::Functions::
      #      GetActiveUniformBlockName
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_1_CoreBackend9Functions25GetActi'
          'veUniformBlockName',
      )

    @GetActiveUniformBlockiv.GET
    def _getGetActiveUniformBlockiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLenum, GLint *)
      QOpenGLFunctions_3_1_CoreBackend::Functions::GetActiveUniformBlockiv'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLenum, GLint *)
      #      QOpenGLFunctions_3_1_CoreBackend::Functions::
      #      GetActiveUniformBlockiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_1_CoreBackend9Functions23GetActi'
          'veUniformBlockiv',
      )

    @GetUniformBlockIndex.GET
    def _getGetUniformBlockIndex(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLuint (*)(GLuint, const GLchar *)
      QOpenGLFunctions_3_1_CoreBackend::Functions::GetUniformBlockIndex'.
      """
      #  reads the data member GLuint (*)(GLuint, const GLchar *)
      #      QOpenGLFunctions_3_1_CoreBackend::Functions::
      #      GetUniformBlockIndex
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_1_CoreBackend9Functions20GetUnif'
          'ormBlockIndex',
      )

    @GetActiveUniformName.GET
    def _getGetActiveUniformName(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLsizei, GLsizei *,
      GLchar *)
      QOpenGLFunctions_3_1_CoreBackend::Functions::GetActiveUniformName'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *,
      #      GLchar *) QOpenGLFunctions_3_1_CoreBackend::Functions::
      #      GetActiveUniformName
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_1_CoreBackend9Functions20GetActi'
          'veUniformName',
      )

    @GetActiveUniformsiv.GET
    def _getGetActiveUniformsiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, const GLuint *,
      GLenum, GLint *)
      QOpenGLFunctions_3_1_CoreBackend::Functions::GetActiveUniformsiv'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, const GLuint *,
      #      GLenum, GLint *)
      #      QOpenGLFunctions_3_1_CoreBackend::Functions::GetActiveUniformsiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_1_CoreBackend9Functions19GetActi'
          'veUniformsiv',
      )

    @GetUniformIndices.GET
    def _getGetUniformIndices(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLsizei, const GLchar *const
      *, GLuint *)
      QOpenGLFunctions_3_1_CoreBackend::Functions::GetUniformIndices'.
      """
      #  reads the data member void (*)(GLuint, GLsizei, const GLchar *const
      #      *, GLuint *)
      #      QOpenGLFunctions_3_1_CoreBackend::Functions::GetUniformIndices
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_1_CoreBackend9Functions17GetUnif'
          'ormIndices',
      )

    @PrimitiveRestartIndex.GET
    def _getPrimitiveRestartIndex(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint)
      QOpenGLFunctions_3_1_CoreBackend::Functions::PrimitiveRestartIndex'.
      """
      #  reads the data member void (*)(GLuint)
      #      QOpenGLFunctions_3_1_CoreBackend::Functions::
      #      PrimitiveRestartIndex
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_1_CoreBackend9Functions21Primiti'
          'veRestartIndex',
      )

    @TexBuffer.GET
    def _getTexBuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLuint)
      QOpenGLFunctions_3_1_CoreBackend::Functions::TexBuffer'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLuint)
      #      QOpenGLFunctions_3_1_CoreBackend::Functions::TexBuffer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_1_CoreBackend9Functions9TexBuffe'
          'r',
      )

    @DrawElementsInstanced.GET
    def _getDrawElementsInstanced(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, const GLvoid
      *, GLsizei)
      QOpenGLFunctions_3_1_CoreBackend::Functions::DrawElementsInstanced'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLenum, const GLvoid
      #      *, GLsizei) QOpenGLFunctions_3_1_CoreBackend::Functions::
      #      DrawElementsInstanced
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_1_CoreBackend9Functions21DrawEle'
          'mentsInstanced',
      )

    @DrawArraysInstanced.GET
    def _getDrawArraysInstanced(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLsizei, GLsizei)
      QOpenGLFunctions_3_1_CoreBackend::Functions::DrawArraysInstanced'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLsizei, GLsizei)
      #      QOpenGLFunctions_3_1_CoreBackend::Functions::DrawArraysInstanced
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_3_1_CoreBackend9Functions19DrawArr'
          'aysInstanced',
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
      Gives a new QOpenGLFunctions_3_1_CoreBackend::Functions made by Qt's
      copy constructor: a C++ QOpenGLFunctions_3_1_CoreBackend::Functions of
      its own, which Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_3_1_CoreBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_3_1_CoreBackend::Functions whole."""
      return QOpenGLFunctions_3_1_CoreBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_3_1_CoreBackend::Functions::Functions()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_3_1_corebackend-functions.html
      """
      #  QOpenGLFunctions_3_1_CoreBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_3_1_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN32QOpenGLFunctions_3_1_CoreBackend9FunctionsC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_3_1_CoreBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_3_1_CoreBackend::Functions::Functions(const
      QOpenGLFunctions_3_1_CoreBackend::Functions &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_3_1_corebackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_3_1_CoreBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_3_1_CoreBackend::Functions, which stays Python's
        own.
      """
      #  QOpenGLFunctions_3_1_CoreBackend::Functions::Functions(const
      #      QOpenGLFunctions_3_1_CoreBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_3_1_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN32QOpenGLFunctions_3_1_CoreBackend9FunctionsC1ERKS0'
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
    Calls Qt's 'Version QOpenGLFunctions_3_1_CoreBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_3_1_corebackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_3_1_CoreBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN32QOpenGLFunctions_3_1_CoreBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_3_1_CoreBackend'

  #  Qt's '~QOpenGLFunctions_3_1_CoreBackend()'. Naming it makes this a value
  #  class: Python owns every C++ QOpenGLFunctions_3_1_CoreBackend behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QOpenGLFunctions_3_1_CoreBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_3_1_CoreBackend:
    """
    Gives a new QOpenGLFunctions_3_1_CoreBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_3_1_CoreBackend of its own, which
    Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_3_1_CoreBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_3_1_CoreBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_3_1_CoreBackend whole."""
    return QOpenGLFunctions_3_1_CoreBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_3_1_CoreBackend) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLFunctions_3_1_CoreBackend::QOpenGLFunctions_3_1_CoreBackend(const
    QOpenGLFunctions_3_1_CoreBackend &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_3_1_corebackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_3_1_CoreBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_3_1_CoreBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_3_1_CoreBackend::
    #      QOpenGLFunctions_3_1_CoreBackend(const
    #      QOpenGLFunctions_3_1_CoreBackend &other)
    self._noteCreation(
        QOpenGLFunctions_3_1_CoreBackend, lambda: Rituals.callFrom(
            'QtOpenGL', 'ritual_ZN32QOpenGLFunctions_3_1_CoreBackendC1ERKS_',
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
    Calls Qt's 'void QOpenGLFunctions_3_1_CoreBackend::init()': asks the
    context of the backend for the address of each function of OpenGL 3.1 the
    backend holds by its name, and keeps it in the backend, as Qt's
    constructor does. Written by hand, on the hand ritual
    'ritual_cute_functions_3_1_core_backend_init', a copy of Qt's lines: Qt's
    library has no name for the function.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_3_1_corebackend.html

    A context Qt has not created ('QOpenGLContext.create') gives no address
    for any function, and each is then nothing, as in C++.

    Raises
    ------

    RuntimeError
      The backend has no context: Qt would read through a null address.
    """
    #  void QOpenGLFunctions_3_1_CoreBackend::init()
    ritual = 'ritual_cute_functions_3_1_core_backend_init'
    if not self.uglySide.call(ritual):
      infoSpec = """The backend has no context, which
      QOpenGLFunctions_3_1_CoreBackend.init asks for the functions of
      OpenGL."""
      raise RuntimeError(' '.join(infoSpec.split()))
