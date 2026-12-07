"""
QOpenGLFunctions_1_1_CoreBackend binding of the Qt C++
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


class QOpenGLFunctions_1_1_CoreBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_1_1_CoreBackend: a plain Python
  object standing in front of one C++ QOpenGLFunctions_1_1_CoreBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_1_1_CoreBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_1_1_CoreBackend around as a copy, so every C++
  QOpenGLFunctions_1_1_CoreBackend behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_1_1_CoreBackend that has a ritual
  and that Python can call so far, 2 names in all: 'versionStatus', 'init'.
  It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QOpenGLFunctions_1_1_CoreBackend::~QOpenGLFunctions_1_1_CoreBackend()':
    the destructor: Python removes its C++ QOpenGLFunctions_1_1_CoreBackend
    by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on
  'QOpenGLFunctions_1_1_CoreBackend::init()', which Qt's library has no name
  for (the constructor from a QOpenGLContext, whose lines in Qt's header
  call it).

  What to expect
  --------------

  - The C++ QOpenGLFunctions_1_1_CoreBackend is created at the first use, not
    by 'QOpenGLFunctions_1_1_CoreBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_1_1_CoreBackend back gives a copy
    the ritual made for Python, in a new cute
    QOpenGLFunctions_1_1_CoreBackend.
  - Qt's 'init', which Qt's library has no name for, is written by hand, on
    a hand ritual copying Qt's lines: 'backend.init()' asks the context of
    the backend for its functions of OpenGL again, and raises 'RuntimeError'
    where the backend has no context.
  """

  #  The classes Qt writes inside QOpenGLFunctions_1_1_CoreBackend, each a
  #  class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_1_1_CoreBackend::Functions: a
    plain Python object standing in front of one C++
    QOpenGLFunctions_1_1_CoreBackend::Functions.

    C++ hands a QOpenGLFunctions_1_1_CoreBackend::Functions around as a copy,
    so every C++ QOpenGLFunctions_1_1_CoreBackend::Functions behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_1_1_CoreBackend::Functions yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QOpenGLFunctions_1_1_CoreBackend::Functions that Python can read are
    attributes, 16 in all: 'Indexubv', 'Indexub', 'IsTexture', 'GenTextures',
    'DeleteTextures', 'BindTexture', 'TexSubImage2D', 'TexSubImage1D',
    'CopyTexSubImage2D', 'CopyTexSubImage1D', 'CopyTexImage2D',
    'CopyTexImage1D', 'PolygonOffset', 'GetPointerv', 'DrawElements',
    'DrawArrays'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_1_1_CoreBackend::Functions::~Functions()': the
      destructor: Python removes its C++
      QOpenGLFunctions_1_1_CoreBackend::Functions by it, and has no other use
      for it.
    - Qt's 'writes the data member void (*)(const GLubyte *)
      QOpenGLFunctions_1_1_CoreBackend::Functions::Indexubv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLubyte)
      QOpenGLFunctions_1_1_CoreBackend::Functions::Indexub': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLuint)
      QOpenGLFunctions_1_1_CoreBackend::Functions::IsTexture': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_1_1_CoreBackend::Functions::GenTextures': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, const GLuint *)
      QOpenGLFunctions_1_1_CoreBackend::Functions::DeleteTextures': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_1_1_CoreBackend::Functions::BindTexture': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLint,
      GLsizei, GLsizei, GLenum, GLenum, const GLvoid *)
      QOpenGLFunctions_1_1_CoreBackend::Functions::TexSubImage2D': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLsizei,
      GLenum, GLenum, const GLvoid *)
      QOpenGLFunctions_1_1_CoreBackend::Functions::TexSubImage1D': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLint,
      GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctions_1_1_CoreBackend::Functions::CopyTexSubImage2D': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLint,
      GLint, GLsizei)
      QOpenGLFunctions_1_1_CoreBackend::Functions::CopyTexSubImage1D': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLenum, GLint,
      GLint, GLsizei, GLsizei, GLint)
      QOpenGLFunctions_1_1_CoreBackend::Functions::CopyTexImage2D': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLenum, GLint,
      GLint, GLsizei, GLint)
      QOpenGLFunctions_1_1_CoreBackend::Functions::CopyTexImage1D': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat)
      QOpenGLFunctions_1_1_CoreBackend::Functions::PolygonOffset': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLvoid **)
      QOpenGLFunctions_1_1_CoreBackend::Functions::GetPointerv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, const
      GLvoid *) QOpenGLFunctions_1_1_CoreBackend::Functions::DrawElements': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLsizei)
      QOpenGLFunctions_1_1_CoreBackend::Functions::DrawArrays': a data member
      of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_1_1_CoreBackend::Functions is created at the
      first use, not by 'QOpenGLFunctions_1_1_CoreBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_1_1_CoreBackend::Functions back
      gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_1_1_CoreBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_1_1_CoreBackend::Functions'

    #  Qt's '~QOpenGLFunctions_1_1_CoreBackend::Functions()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QOpenGLFunctions_1_1_CoreBackend::Functions behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN32QOpenGLFunctions_1_1_CoreBackend9FunctionsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QOpenGLFunctions_1_1_CoreBackend::Functions,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    Indexubv = Field()
    Indexub = Field()
    IsTexture = Field()
    GenTextures = Field()
    DeleteTextures = Field()
    BindTexture = Field()
    TexSubImage2D = Field()
    TexSubImage1D = Field()
    CopyTexSubImage2D = Field()
    CopyTexSubImage1D = Field()
    CopyTexImage2D = Field()
    CopyTexImage1D = Field()
    PolygonOffset = Field()
    GetPointerv = Field()
    DrawElements = Field()
    DrawArrays = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @Indexubv.GET
    def _getIndexubv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLubyte *)
      QOpenGLFunctions_1_1_CoreBackend::Functions::Indexubv'.
      """
      #  reads the data member void (*)(const GLubyte *)
      #      QOpenGLFunctions_1_1_CoreBackend::Functions::Indexubv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions8Indexubv',
      )

    @Indexub.GET
    def _getIndexub(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLubyte)
      QOpenGLFunctions_1_1_CoreBackend::Functions::Indexub'.
      """
      #  reads the data member void (*)(GLubyte)
      #      QOpenGLFunctions_1_1_CoreBackend::Functions::Indexub
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions7Indexub',
      )

    @IsTexture.GET
    def _getIsTexture(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLuint)
      QOpenGLFunctions_1_1_CoreBackend::Functions::IsTexture'.
      """
      #  reads the data member GLboolean (*)(GLuint)
      #      QOpenGLFunctions_1_1_CoreBackend::Functions::IsTexture
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions9IsTextur'
          'e',
      )

    @GenTextures.GET
    def _getGenTextures(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_1_1_CoreBackend::Functions::GenTextures'.
      """
      #  reads the data member void (*)(GLsizei, GLuint *)
      #      QOpenGLFunctions_1_1_CoreBackend::Functions::GenTextures
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions11GenText'
          'ures',
      )

    @DeleteTextures.GET
    def _getDeleteTextures(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, const GLuint *)
      QOpenGLFunctions_1_1_CoreBackend::Functions::DeleteTextures'.
      """
      #  reads the data member void (*)(GLsizei, const GLuint *)
      #      QOpenGLFunctions_1_1_CoreBackend::Functions::DeleteTextures
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions14DeleteT'
          'extures',
      )

    @BindTexture.GET
    def _getBindTexture(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_1_1_CoreBackend::Functions::BindTexture'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_1_1_CoreBackend::Functions::BindTexture
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions11BindTex'
          'ture',
      )

    @TexSubImage2D.GET
    def _getTexSubImage2D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLint, GLsizei,
      GLsizei, GLenum, GLenum, const GLvoid *)
      QOpenGLFunctions_1_1_CoreBackend::Functions::TexSubImage2D'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLsizei,
      #      GLsizei, GLenum, GLenum, const GLvoid *)
      #      QOpenGLFunctions_1_1_CoreBackend::Functions::TexSubImage2D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions13TexSubI'
          'mage2D',
      )

    @TexSubImage1D.GET
    def _getTexSubImage1D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLsizei, GLenum,
      GLenum, const GLvoid *)
      QOpenGLFunctions_1_1_CoreBackend::Functions::TexSubImage1D'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLint, GLsizei,
      #      GLenum, GLenum, const GLvoid *)
      #      QOpenGLFunctions_1_1_CoreBackend::Functions::TexSubImage1D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions13TexSubI'
          'mage1D',
      )

    @CopyTexSubImage2D.GET
    def _getCopyTexSubImage2D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLint, GLint,
      GLint, GLsizei, GLsizei)
      QOpenGLFunctions_1_1_CoreBackend::Functions::CopyTexSubImage2D'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
      #      GLint, GLsizei, GLsizei)
      #      QOpenGLFunctions_1_1_CoreBackend::Functions::CopyTexSubImage2D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions17CopyTex'
          'SubImage2D',
      )

    @CopyTexSubImage1D.GET
    def _getCopyTexSubImage1D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLint, GLint,
      GLsizei)
      QOpenGLFunctions_1_1_CoreBackend::Functions::CopyTexSubImage1D'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
      #      GLsizei)
      #      QOpenGLFunctions_1_1_CoreBackend::Functions::CopyTexSubImage1D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions17CopyTex'
          'SubImage1D',
      )

    @CopyTexImage2D.GET
    def _getCopyTexImage2D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLenum, GLint, GLint,
      GLsizei, GLsizei, GLint)
      QOpenGLFunctions_1_1_CoreBackend::Functions::CopyTexImage2D'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLenum, GLint, GLint,
      #      GLsizei, GLsizei, GLint)
      #      QOpenGLFunctions_1_1_CoreBackend::Functions::CopyTexImage2D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions14CopyTex'
          'Image2D',
      )

    @CopyTexImage1D.GET
    def _getCopyTexImage1D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLenum, GLint, GLint,
      GLsizei, GLint)
      QOpenGLFunctions_1_1_CoreBackend::Functions::CopyTexImage1D'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLenum, GLint, GLint,
      #      GLsizei, GLint)
      #      QOpenGLFunctions_1_1_CoreBackend::Functions::CopyTexImage1D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions14CopyTex'
          'Image1D',
      )

    @PolygonOffset.GET
    def _getPolygonOffset(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat)
      QOpenGLFunctions_1_1_CoreBackend::Functions::PolygonOffset'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat)
      #      QOpenGLFunctions_1_1_CoreBackend::Functions::PolygonOffset
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions13Polygon'
          'Offset',
      )

    @GetPointerv.GET
    def _getGetPointerv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLvoid **)
      QOpenGLFunctions_1_1_CoreBackend::Functions::GetPointerv'.
      """
      #  reads the data member void (*)(GLenum, GLvoid **)
      #      QOpenGLFunctions_1_1_CoreBackend::Functions::GetPointerv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions11GetPoin'
          'terv',
      )

    @DrawElements.GET
    def _getDrawElements(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, const GLvoid
      *) QOpenGLFunctions_1_1_CoreBackend::Functions::DrawElements'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLenum, const GLvoid
      #      *) QOpenGLFunctions_1_1_CoreBackend::Functions::DrawElements
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions12DrawEle'
          'ments',
      )

    @DrawArrays.GET
    def _getDrawArrays(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLsizei)
      QOpenGLFunctions_1_1_CoreBackend::Functions::DrawArrays'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLsizei)
      #      QOpenGLFunctions_1_1_CoreBackend::Functions::DrawArrays
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions10DrawArr'
          'ays',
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
      Gives a new QOpenGLFunctions_1_1_CoreBackend::Functions made by Qt's
      copy constructor: a C++ QOpenGLFunctions_1_1_CoreBackend::Functions of
      its own, which Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_1_1_CoreBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_1_1_CoreBackend::Functions whole."""
      return QOpenGLFunctions_1_1_CoreBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_1_1_CoreBackend::Functions::Functions()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_1_1_corebackend-functions.html
      """
      #  QOpenGLFunctions_1_1_CoreBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_1_1_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN32QOpenGLFunctions_1_1_CoreBackend9FunctionsC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_1_1_CoreBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_1_1_CoreBackend::Functions::Functions(const
      QOpenGLFunctions_1_1_CoreBackend::Functions &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_1_1_corebackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_1_1_CoreBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_1_1_CoreBackend::Functions, which stays Python's
        own.
      """
      #  QOpenGLFunctions_1_1_CoreBackend::Functions::Functions(const
      #      QOpenGLFunctions_1_1_CoreBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_1_1_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN32QOpenGLFunctions_1_1_CoreBackend9FunctionsC1ERKS0'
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
    Calls Qt's 'Version QOpenGLFunctions_1_1_CoreBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_1_corebackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_1_1_CoreBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN32QOpenGLFunctions_1_1_CoreBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_1_1_CoreBackend'

  #  Qt's '~QOpenGLFunctions_1_1_CoreBackend()'. Naming it makes this a value
  #  class: Python owns every C++ QOpenGLFunctions_1_1_CoreBackend behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QOpenGLFunctions_1_1_CoreBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_1_1_CoreBackend:
    """
    Gives a new QOpenGLFunctions_1_1_CoreBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_1_1_CoreBackend of its own, which
    Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_1_1_CoreBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_1_1_CoreBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_1_1_CoreBackend whole."""
    return QOpenGLFunctions_1_1_CoreBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_1_1_CoreBackend) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLFunctions_1_1_CoreBackend::QOpenGLFunctions_1_1_CoreBackend(const
    QOpenGLFunctions_1_1_CoreBackend &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_1_corebackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_1_1_CoreBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_1_1_CoreBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_1_1_CoreBackend::
    #      QOpenGLFunctions_1_1_CoreBackend(const
    #      QOpenGLFunctions_1_1_CoreBackend &other)
    self._noteCreation(
        QOpenGLFunctions_1_1_CoreBackend, lambda: Rituals.callFrom(
            'QtOpenGL', 'ritual_ZN32QOpenGLFunctions_1_1_CoreBackendC1ERKS_',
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
    Calls Qt's 'void QOpenGLFunctions_1_1_CoreBackend::init()': asks the
    context of the backend for the address of each function of OpenGL 1.1 the
    backend holds by its name, and keeps it in the backend, as Qt's
    constructor does. Written by hand, on the hand ritual
    'ritual_cute_functions_1_1_core_backend_init', a copy of Qt's lines: Qt's
    library has no name for the function.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_1_corebackend.html

    Raises
    ------

    RuntimeError
      The backend has no context: Qt would read through a null address.
    """
    #  void QOpenGLFunctions_1_1_CoreBackend::init()
    ritual = 'ritual_cute_functions_1_1_core_backend_init'
    if not self.uglySide.call(ritual):
      infoSpec = """The backend has no context, which
      QOpenGLFunctions_1_1_CoreBackend.init asks for the functions of
      OpenGL."""
      raise RuntimeError(' '.join(infoSpec.split()))
