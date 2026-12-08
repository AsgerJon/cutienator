"""
QOpenGLFunctions_4_2_CoreBackend binding of the Qt C++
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


class QOpenGLFunctions_4_2_CoreBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_4_2_CoreBackend: a plain Python
  object standing in front of one C++ QOpenGLFunctions_4_2_CoreBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_4_2_CoreBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_4_2_CoreBackend around as a copy, so every C++
  QOpenGLFunctions_4_2_CoreBackend behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_4_2_CoreBackend that has a ritual
  and that Python can call so far, 2 names in all: 'versionStatus', 'init'.
  It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QOpenGLFunctions_4_2_CoreBackend::~QOpenGLFunctions_4_2_CoreBackend()':
    the destructor: Python removes its C++ QOpenGLFunctions_4_2_CoreBackend
    by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on
  'QOpenGLFunctions_4_2_CoreBackend.

  What to expect
  --------------

  - The C++ QOpenGLFunctions_4_2_CoreBackend is created at the first use, not
    by 'QOpenGLFunctions_4_2_CoreBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_4_2_CoreBackend back gives a copy
    the ritual made for Python, in a new cute
    QOpenGLFunctions_4_2_CoreBackend.
  - Qt's private 'init', for which Qt's library has no name, is written by
    hand on Qt's code: 'backend.init()' asks the backend's context again for
    the address of each function of OpenGL 4.2 the class declares. A backend
    without a context is refused with 'RuntimeError'.
  """

  #  The classes Qt writes inside QOpenGLFunctions_4_2_CoreBackend, each a
  #  class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_4_2_CoreBackend::Functions: a
    plain Python object standing in front of one C++
    QOpenGLFunctions_4_2_CoreBackend::Functions.

    C++ hands a QOpenGLFunctions_4_2_CoreBackend::Functions around as a copy,
    so every C++ QOpenGLFunctions_4_2_CoreBackend::Functions behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_4_2_CoreBackend::Functions yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QOpenGLFunctions_4_2_CoreBackend::Functions that Python can read are
    attributes, 12 in all: 'TexStorage3D', 'TexStorage2D', 'TexStorage1D',
    'MemoryBarrier', 'BindImageTexture', 'GetActiveAtomicCounterBufferiv',
    'GetInternalformativ', 'DrawTransformFeedbackStreamInstanced',
    'DrawTransformFeedbackInstanced',
    'DrawElementsInstancedBaseVertexBaseInstance',
    'DrawElementsInstancedBaseInstance', 'DrawArraysInstancedBaseInstance';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_4_2_CoreBackend::Functions::~Functions()': the
      destructor: Python removes its C++
      QOpenGLFunctions_4_2_CoreBackend::Functions by it, and has no other use
      for it.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei, GLsizei)
      QOpenGLFunctions_4_2_CoreBackend::Functions::TexStorage3D': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei) QOpenGLFunctions_4_2_CoreBackend::Functions::TexStorage2D': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei)
      QOpenGLFunctions_4_2_CoreBackend::Functions::TexStorage1D': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLbitfield)
      QOpenGLFunctions_4_2_CoreBackend::Functions::MemoryBarrier': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLint, GLboolean,
      GLint, GLenum, GLenum)
      QOpenGLFunctions_4_2_CoreBackend::Functions::BindImageTexture': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_2_CoreBackend::Functions::
      GetActiveAtomicCounterBufferiv': a data member of a type Python has no
      way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum, GLsizei,
      GLint *)
      QOpenGLFunctions_4_2_CoreBackend::Functions::GetInternalformativ': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLuint, GLsizei)
      QOpenGLFunctions_4_2_CoreBackend::Functions::
      DrawTransformFeedbackStreamInstanced': a data member of a type Python
      has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLsizei)
      QOpenGLFunctions_4_2_CoreBackend::Functions::
      DrawTransformFeedbackInstanced': a data member of a type Python has no
      way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, const
      void *, GLsizei, GLint, GLuint)
      QOpenGLFunctions_4_2_CoreBackend::Functions::
      DrawElementsInstancedBaseVertexBaseInstance': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, const
      void *, GLsizei, GLuint) QOpenGLFunctions_4_2_CoreBackend::Functions::
      DrawElementsInstancedBaseInstance': a data member of a type Python has
      no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLsizei, GLsizei,
      GLuint) QOpenGLFunctions_4_2_CoreBackend::Functions::
      DrawArraysInstancedBaseInstance': a data member of a type Python has no
      way to hand over yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_4_2_CoreBackend::Functions is created at the
      first use, not by 'QOpenGLFunctions_4_2_CoreBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_4_2_CoreBackend::Functions back
      gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_4_2_CoreBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_4_2_CoreBackend::Functions'

    #  Qt's '~QOpenGLFunctions_4_2_CoreBackend::Functions()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QOpenGLFunctions_4_2_CoreBackend::Functions behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN32QOpenGLFunctions_4_2_CoreBackend9FunctionsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QOpenGLFunctions_4_2_CoreBackend::Functions,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    TexStorage3D = Field()
    TexStorage2D = Field()
    TexStorage1D = Field()
    MemoryBarrier = Field()
    BindImageTexture = Field()
    GetActiveAtomicCounterBufferiv = Field()
    GetInternalformativ = Field()
    DrawTransformFeedbackStreamInstanced = Field()
    DrawTransformFeedbackInstanced = Field()
    DrawElementsInstancedBaseVertexBaseInstance = Field()
    DrawElementsInstancedBaseInstance = Field()
    DrawArraysInstancedBaseInstance = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @TexStorage3D.GET
    def _getTexStorage3D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei, GLsizei)
      QOpenGLFunctions_4_2_CoreBackend::Functions::TexStorage3D'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      #      GLsizei, GLsizei)
      #      QOpenGLFunctions_4_2_CoreBackend::Functions::TexStorage3D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_2_CoreBackend9Functions12TexStor'
          'age3D',
      )

    @TexStorage2D.GET
    def _getTexStorage2D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei) QOpenGLFunctions_4_2_CoreBackend::Functions::TexStorage2D'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      #      GLsizei)
      #      QOpenGLFunctions_4_2_CoreBackend::Functions::TexStorage2D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_2_CoreBackend9Functions12TexStor'
          'age2D',
      )

    @TexStorage1D.GET
    def _getTexStorage1D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, GLsizei)
      QOpenGLFunctions_4_2_CoreBackend::Functions::TexStorage1D'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei)
      #      QOpenGLFunctions_4_2_CoreBackend::Functions::TexStorage1D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_2_CoreBackend9Functions12TexStor'
          'age1D',
      )

    @MemoryBarrier.GET
    def _getMemoryBarrier(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLbitfield)
      QOpenGLFunctions_4_2_CoreBackend::Functions::MemoryBarrier'.
      """
      #  reads the data member void (*)(GLbitfield)
      #      QOpenGLFunctions_4_2_CoreBackend::Functions::MemoryBarrier
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_2_CoreBackend9Functions13MemoryB'
          'arrier',
      )

    @BindImageTexture.GET
    def _getBindImageTexture(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLint, GLboolean,
      GLint, GLenum, GLenum)
      QOpenGLFunctions_4_2_CoreBackend::Functions::BindImageTexture'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLint, GLboolean,
      #      GLint, GLenum, GLenum)
      #      QOpenGLFunctions_4_2_CoreBackend::Functions::BindImageTexture
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_2_CoreBackend9Functions16BindIma'
          'geTexture',
      )

    @GetActiveAtomicCounterBufferiv.GET
    def _getGetActiveAtomicCounterBufferiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_2_CoreBackend::Functions::GetActiveAtomicCounterBufferiv'.
      """
      #  reads the data member void (*)(GLuint, GLuint, GLenum, GLint *)
      #      QOpenGLFunctions_4_2_CoreBackend::Functions::
      #      GetActiveAtomicCounterBufferiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_2_CoreBackend9Functions30GetActi'
          'veAtomicCounterBufferiv',
      )

    @GetInternalformativ.GET
    def _getGetInternalformativ(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum, GLsizei, GLint
      *) QOpenGLFunctions_4_2_CoreBackend::Functions::GetInternalformativ'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLenum, GLsizei,
      #      GLint *)
      #      QOpenGLFunctions_4_2_CoreBackend::Functions::GetInternalformativ
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_2_CoreBackend9Functions19GetInte'
          'rnalformativ',
      )

    @DrawTransformFeedbackStreamInstanced.GET
    def _getDrawTransformFeedbackStreamInstanced(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLuint, GLsizei)
      QOpenGLFunctions_4_2_CoreBackend::Functions::DrawTransformFeedbackStreamInstanced'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLuint, GLsizei)
      #      QOpenGLFunctions_4_2_CoreBackend::Functions::
      #      DrawTransformFeedbackStreamInstanced
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_2_CoreBackend9Functions36DrawTra'
          'nsformFeedbackStreamInstanced',
      )

    @DrawTransformFeedbackInstanced.GET
    def _getDrawTransformFeedbackInstanced(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLsizei)
      QOpenGLFunctions_4_2_CoreBackend::Functions::DrawTransformFeedbackInstanced'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLsizei)
      #      QOpenGLFunctions_4_2_CoreBackend::Functions::
      #      DrawTransformFeedbackInstanced
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_2_CoreBackend9Functions30DrawTra'
          'nsformFeedbackInstanced',
      )

    @DrawElementsInstancedBaseVertexBaseInstance.GET
    def _getDrawElementsInstancedBaseVertexBaseInstance(
        self,
    ) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, const void *,
      GLsizei, GLint, GLuint)
      QOpenGLFunctions_4_2_CoreBackend::Functions::DrawElementsInstancedBaseVertexBaseInstance'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLenum, const void
      #      *, GLsizei, GLint, GLuint)
      #      QOpenGLFunctions_4_2_CoreBackend::Functions::
      #      DrawElementsInstancedBaseVertexBaseInstance
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_2_CoreBackend9Functions43DrawEle'
          'mentsInstancedBaseVertexBaseInstance',
      )

    @DrawElementsInstancedBaseInstance.GET
    def _getDrawElementsInstancedBaseInstance(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, const void *,
      GLsizei, GLuint)
      QOpenGLFunctions_4_2_CoreBackend::Functions::DrawElementsInstancedBaseInstance'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLenum, const void
      #      *, GLsizei, GLuint)
      #      QOpenGLFunctions_4_2_CoreBackend::Functions::
      #      DrawElementsInstancedBaseInstance
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_2_CoreBackend9Functions33DrawEle'
          'mentsInstancedBaseInstance',
      )

    @DrawArraysInstancedBaseInstance.GET
    def _getDrawArraysInstancedBaseInstance(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLsizei, GLsizei,
      GLuint)
      QOpenGLFunctions_4_2_CoreBackend::Functions::DrawArraysInstancedBaseInstance'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLsizei, GLsizei,
      #      GLuint) QOpenGLFunctions_4_2_CoreBackend::Functions::
      #      DrawArraysInstancedBaseInstance
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_4_2_CoreBackend9Functions31DrawArr'
          'aysInstancedBaseInstance',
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
      Gives a new QOpenGLFunctions_4_2_CoreBackend::Functions made by Qt's
      copy constructor: a C++ QOpenGLFunctions_4_2_CoreBackend::Functions of
      its own, which Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_4_2_CoreBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_4_2_CoreBackend::Functions whole."""
      return QOpenGLFunctions_4_2_CoreBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_4_2_CoreBackend::Functions::Functions()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_4_2_corebackend-functions.html
      """
      #  QOpenGLFunctions_4_2_CoreBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_4_2_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN32QOpenGLFunctions_4_2_CoreBackend9FunctionsC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_4_2_CoreBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_4_2_CoreBackend::Functions::Functions(const
      QOpenGLFunctions_4_2_CoreBackend::Functions &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_4_2_corebackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_4_2_CoreBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_4_2_CoreBackend::Functions, which stays Python's
        own.
      """
      #  QOpenGLFunctions_4_2_CoreBackend::Functions::Functions(const
      #      QOpenGLFunctions_4_2_CoreBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_4_2_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN32QOpenGLFunctions_4_2_CoreBackend9FunctionsC1ERKS0'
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
    Calls Qt's 'Version QOpenGLFunctions_4_2_CoreBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_2_corebackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_4_2_CoreBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN32QOpenGLFunctions_4_2_CoreBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_4_2_CoreBackend'

  #  Qt's '~QOpenGLFunctions_4_2_CoreBackend()'. Naming it makes this a value
  #  class: Python owns every C++ QOpenGLFunctions_4_2_CoreBackend behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QOpenGLFunctions_4_2_CoreBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_4_2_CoreBackend:
    """
    Gives a new QOpenGLFunctions_4_2_CoreBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_4_2_CoreBackend of its own, which
    Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_4_2_CoreBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_4_2_CoreBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_4_2_CoreBackend whole."""
    return QOpenGLFunctions_4_2_CoreBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_4_2_CoreBackend) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLFunctions_4_2_CoreBackend::QOpenGLFunctions_4_2_CoreBackend(const
    QOpenGLFunctions_4_2_CoreBackend &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_2_corebackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_4_2_CoreBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_4_2_CoreBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_4_2_CoreBackend::
    #      QOpenGLFunctions_4_2_CoreBackend(const
    #      QOpenGLFunctions_4_2_CoreBackend &other)
    self._noteCreation(
        QOpenGLFunctions_4_2_CoreBackend, lambda: Rituals.callFrom(
            'QtOpenGL', 'ritual_ZN32QOpenGLFunctions_4_2_CoreBackendC1ERKS_',
            self._valueOf(other),
        ))

  def init(self) -> None:
    """
    Asks the backend's context, by name, for the address of each function
    of OpenGL 4.2 the class declares, and keeps them in the backend, as Qt's
    private 'void QOpenGLFunctions_4_2_CoreBackend::init()' does, which Qt's
    constructor calls. Written by hand on Qt's code, by the ritual
    'ritual_cute_functions_4_2_core_backend_init': Qt's library has no name
    for it. A function the context has no address for (one the driver
    lacks, or any, where the context is not created) is kept as null, as in
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_2_corebackend.html

    Raises
    ------

    RuntimeError
      The backend has no context ('context' is None): Qt would read
      through a null address. Nothing reaches the context.
    """
    #  void QOpenGLFunctions_4_2_CoreBackend::init()
    asked = self.uglySide.call(
        'ritual_cute_functions_4_2_core_backend_init')
    if not asked:
      infoSpec = """The QOpenGLFunctions_4_2_CoreBackend has no context to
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
