"""
QOpenGLFunctions_1_1_DeprecatedBackend binding of the Qt C++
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


class QOpenGLFunctions_1_1_DeprecatedBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_1_1_DeprecatedBackend: a plain
  Python object standing in front of one C++
  QOpenGLFunctions_1_1_DeprecatedBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_1_1_DeprecatedBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_1_1_DeprecatedBackend around as a copy, so
  every C++ QOpenGLFunctions_1_1_DeprecatedBackend behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_1_1_DeprecatedBackend that has a
  ritual and that Python can call so far, 2 names in all: 'versionStatus',
  'init'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLFunctions_1_1_DeprecatedBackend::
    ~QOpenGLFunctions_1_1_DeprecatedBackend()': the destructor: Python
    removes its C++ QOpenGLFunctions_1_1_DeprecatedBackend by it, and has no
    other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on
  'QOpenGLFunctions_1_1_DeprecatedBackend::init()', which Qt's library has
  no name for (the constructor from a QOpenGLContext, whose lines in Qt's
  header call it).

  What to expect
  --------------

  - The C++ QOpenGLFunctions_1_1_DeprecatedBackend is created at the first
    use, not by 'QOpenGLFunctions_1_1_DeprecatedBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_1_1_DeprecatedBackend back gives a
    copy the ritual made for Python, in a new cute
    QOpenGLFunctions_1_1_DeprecatedBackend.
  - Qt's 'init', which Qt's library has no name for, is written by hand, on
    a hand ritual copying Qt's lines: 'backend.init()' asks the context of
    the backend for its functions of OpenGL again, and raises 'RuntimeError'
    where the backend has no context.
  """

  #  The classes Qt writes inside QOpenGLFunctions_1_1_DeprecatedBackend,
  #  each a class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_1_1_DeprecatedBackend::Functions:
    a plain Python object standing in front of one C++
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions.

    C++ hands a QOpenGLFunctions_1_1_DeprecatedBackend::Functions around as a
    copy, so every C++ QOpenGLFunctions_1_1_DeprecatedBackend::Functions
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_1_1_DeprecatedBackend::Functions
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QOpenGLFunctions_1_1_DeprecatedBackend::Functions that
    Python can read are attributes, 17 in all: 'PushClientAttrib',
    'PopClientAttrib', 'PrioritizeTextures', 'AreTexturesResident',
    'VertexPointer', 'TexCoordPointer', 'NormalPointer', 'InterleavedArrays',
    'IndexPointer', 'EnableClientState', 'EdgeFlagPointer',
    'DisableClientState', 'ColorPointer', 'ArrayElement', 'Indexubv',
    'Indexub', 'GetPointerv'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_1_1_DeprecatedBackend::Functions::~Functions()':
      the destructor: Python removes its C++
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions by it, and has no
      other use for it.
    - Qt's 'writes the data member void (*)(GLbitfield)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::PushClientAttrib': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)()
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::PopClientAttrib': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, const GLuint *, const
      GLfloat *)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::PrioritizeTextures':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLsizei, const GLuint *,
      GLboolean *) QOpenGLFunctions_1_1_DeprecatedBackend::Functions::
      AreTexturesResident': a data member of a type Python has no way to hand
      over yet.
    - Qt's 'writes the data member void (*)(GLint, GLenum, GLsizei, const
      GLvoid *)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::VertexPointer': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLenum, GLsizei, const
      GLvoid *)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::TexCoordPointer': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, const GLvoid *)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::NormalPointer': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, const GLvoid *)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::InterleavedArrays':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, const GLvoid *)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::IndexPointer': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::EnableClientState':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, const GLvoid *)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::EdgeFlagPointer': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::DisableClientState':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint, GLenum, GLsizei, const
      GLvoid *)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::ColorPointer': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLint)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::ArrayElement': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(const GLubyte *)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::Indexubv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLubyte)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::Indexub': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLvoid **)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::GetPointerv': a data
      member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_1_1_DeprecatedBackend::Functions is created at
      the first use, not by
      'QOpenGLFunctions_1_1_DeprecatedBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_1_1_DeprecatedBackend::Functions
      back gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_1_1_DeprecatedBackend::Functions'

    #  Qt's '~QOpenGLFunctions_1_1_DeprecatedBackend::Functions()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QOpenGLFunctions_1_1_DeprecatedBackend::Functions behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN38QOpenGLFunctions_1_1_DeprecatedBackend9FunctionsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QOpenGLFunctions_1_1_DeprecatedBackend::Functions, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    PushClientAttrib = Field()
    PopClientAttrib = Field()
    PrioritizeTextures = Field()
    AreTexturesResident = Field()
    VertexPointer = Field()
    TexCoordPointer = Field()
    NormalPointer = Field()
    InterleavedArrays = Field()
    IndexPointer = Field()
    EnableClientState = Field()
    EdgeFlagPointer = Field()
    DisableClientState = Field()
    ColorPointer = Field()
    ArrayElement = Field()
    Indexubv = Field()
    Indexub = Field()
    GetPointerv = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @PushClientAttrib.GET
    def _getPushClientAttrib(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLbitfield)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::PushClientAttrib'.
      """
      #  reads the data member void (*)(GLbitfield)
      #      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::
      #      PushClientAttrib
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions16P'
          'ushClientAttrib',
      )

    @PopClientAttrib.GET
    def _getPopClientAttrib(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)()
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::PopClientAttrib'.
      """
      #  reads the data member void (*)()
      #      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::
      #      PopClientAttrib
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions15P'
          'opClientAttrib',
      )

    @PrioritizeTextures.GET
    def _getPrioritizeTextures(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, const GLuint *, const GLfloat
      *)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::PrioritizeTextures'.
      """
      #  reads the data member void (*)(GLsizei, const GLuint *, const
      #      GLfloat *) QOpenGLFunctions_1_1_DeprecatedBackend::Functions::
      #      PrioritizeTextures
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions18P'
          'rioritizeTextures',
      )

    @AreTexturesResident.GET
    def _getAreTexturesResident(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLsizei, const GLuint *,
      GLboolean *)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::AreTexturesResident'.
      """
      #  reads the data member GLboolean (*)(GLsizei, const GLuint *,
      #      GLboolean *) QOpenGLFunctions_1_1_DeprecatedBackend::Functions::
      #      AreTexturesResident
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions19A'
          'reTexturesResident',
      )

    @VertexPointer.GET
    def _getVertexPointer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLenum, GLsizei, const GLvoid
      *) QOpenGLFunctions_1_1_DeprecatedBackend::Functions::VertexPointer'.
      """
      #  reads the data member void (*)(GLint, GLenum, GLsizei, const GLvoid
      #      *)
      #      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::VertexPointer
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions13V'
          'ertexPointer',
      )

    @TexCoordPointer.GET
    def _getTexCoordPointer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLenum, GLsizei, const GLvoid
      *) QOpenGLFunctions_1_1_DeprecatedBackend::Functions::TexCoordPointer'.
      """
      #  reads the data member void (*)(GLint, GLenum, GLsizei, const GLvoid
      #      *) QOpenGLFunctions_1_1_DeprecatedBackend::Functions::
      #      TexCoordPointer
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions15T'
          'exCoordPointer',
      )

    @NormalPointer.GET
    def _getNormalPointer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, const GLvoid *)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::NormalPointer'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, const GLvoid *)
      #      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::NormalPointer
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions13N'
          'ormalPointer',
      )

    @InterleavedArrays.GET
    def _getInterleavedArrays(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, const GLvoid *)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::InterleavedArrays'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, const GLvoid *)
      #      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::
      #      InterleavedArrays
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions17I'
          'nterleavedArrays',
      )

    @IndexPointer.GET
    def _getIndexPointer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, const GLvoid *)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::IndexPointer'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, const GLvoid *)
      #      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::IndexPointer
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions12I'
          'ndexPointer',
      )

    @EnableClientState.GET
    def _getEnableClientState(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::EnableClientState'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::
      #      EnableClientState
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions17E'
          'nableClientState',
      )

    @EdgeFlagPointer.GET
    def _getEdgeFlagPointer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, const GLvoid *)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::EdgeFlagPointer'.
      """
      #  reads the data member void (*)(GLsizei, const GLvoid *)
      #      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::
      #      EdgeFlagPointer
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions15E'
          'dgeFlagPointer',
      )

    @DisableClientState.GET
    def _getDisableClientState(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::DisableClientState'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::
      #      DisableClientState
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions18D'
          'isableClientState',
      )

    @ColorPointer.GET
    def _getColorPointer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint, GLenum, GLsizei, const GLvoid
      *) QOpenGLFunctions_1_1_DeprecatedBackend::Functions::ColorPointer'.
      """
      #  reads the data member void (*)(GLint, GLenum, GLsizei, const GLvoid
      #      *)
      #      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::ColorPointer
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions12C'
          'olorPointer',
      )

    @ArrayElement.GET
    def _getArrayElement(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLint)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::ArrayElement'.
      """
      #  reads the data member void (*)(GLint)
      #      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::ArrayElement
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions12A'
          'rrayElement',
      )

    @Indexubv.GET
    def _getIndexubv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(const GLubyte *)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::Indexubv'.
      """
      #  reads the data member void (*)(const GLubyte *)
      #      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::Indexubv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions8In'
          'dexubv',
      )

    @Indexub.GET
    def _getIndexub(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLubyte)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::Indexub'.
      """
      #  reads the data member void (*)(GLubyte)
      #      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::Indexub
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions7In'
          'dexub',
      )

    @GetPointerv.GET
    def _getGetPointerv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLvoid **)
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::GetPointerv'.
      """
      #  reads the data member void (*)(GLenum, GLvoid **)
      #      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::GetPointerv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions11G'
          'etPointerv',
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
      Gives a new QOpenGLFunctions_1_1_DeprecatedBackend::Functions made by
      Qt's copy constructor: a C++
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions of its own, which
      Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_1_1_DeprecatedBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_1_1_DeprecatedBackend::Functions whole."""
      return QOpenGLFunctions_1_1_DeprecatedBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_1_1_DeprecatedBackend::Functions::Functions()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_1_1_deprecatedbackend-functions.html
      """
      #  QOpenGLFunctions_1_1_DeprecatedBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_1_1_DeprecatedBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN38QOpenGLFunctions_1_1_DeprecatedBackend9FunctionsC'
              '1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_1_1_DeprecatedBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_1_1_DeprecatedBackend::Functions::Functions(const
      QOpenGLFunctions_1_1_DeprecatedBackend::Functions &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_1_1_deprecatedbackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_1_1_DeprecatedBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_1_1_DeprecatedBackend::Functions, which stays
        Python's own.
      """
      #  QOpenGLFunctions_1_1_DeprecatedBackend::Functions::Functions(const
      #      QOpenGLFunctions_1_1_DeprecatedBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_1_1_DeprecatedBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN38QOpenGLFunctions_1_1_DeprecatedBackend9FunctionsC'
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
    QOpenGLFunctions_1_1_DeprecatedBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_1_deprecatedbackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_1_1_DeprecatedBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN38QOpenGLFunctions_1_1_DeprecatedBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_1_1_DeprecatedBackend'

  #  Qt's '~QOpenGLFunctions_1_1_DeprecatedBackend()'. Naming it makes this a
  #  value class: Python owns every C++
  #  QOpenGLFunctions_1_1_DeprecatedBackend behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN38QOpenGLFunctions_1_1_DeprecatedBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_1_1_DeprecatedBackend:
    """
    Gives a new QOpenGLFunctions_1_1_DeprecatedBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_1_1_DeprecatedBackend of its own,
    which Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_1_1_DeprecatedBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_1_1_DeprecatedBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_1_1_DeprecatedBackend whole."""
    return QOpenGLFunctions_1_1_DeprecatedBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_1_1_DeprecatedBackend) -> None:
    """
    Notes what was given, for Qt's 'QOpenGLFunctions_1_1_DeprecatedBackend::
    QOpenGLFunctions_1_1_DeprecatedBackend(const
    QOpenGLFunctions_1_1_DeprecatedBackend &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_1_deprecatedbackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_1_1_DeprecatedBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_1_1_DeprecatedBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_1_1_DeprecatedBackend::
    #      QOpenGLFunctions_1_1_DeprecatedBackend(const
    #      QOpenGLFunctions_1_1_DeprecatedBackend &other)
    self._noteCreation(
        QOpenGLFunctions_1_1_DeprecatedBackend, lambda: Rituals.callFrom(
            'QtOpenGL',
            'ritual_ZN38QOpenGLFunctions_1_1_DeprecatedBackendC1ERKS_',
            self._valueOf(other),
        ))

  def init(self) -> None:
    """
    Calls Qt's 'void QOpenGLFunctions_1_1_DeprecatedBackend::init()': asks
    the context of the backend for the address of each function of OpenGL 1.1
    the backend holds, those only the compatibility profile has, by its name,
    and keeps it in the backend, as Qt's constructor does. Written by hand,
    on the hand ritual 'ritual_cute_functions_1_1_deprecated_backend_init', a
    copy of Qt's lines: Qt's library has no name for the function.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_1_deprecatedbackend.html

    Raises
    ------

    RuntimeError
      The backend has no context: Qt would read through a null address.
    """
    #  void QOpenGLFunctions_1_1_DeprecatedBackend::init()
    ritual = 'ritual_cute_functions_1_1_deprecated_backend_init'
    if not self.uglySide.call(ritual):
      infoSpec = """The backend has no context, which
      QOpenGLFunctions_1_1_DeprecatedBackend.init asks for the functions of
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
