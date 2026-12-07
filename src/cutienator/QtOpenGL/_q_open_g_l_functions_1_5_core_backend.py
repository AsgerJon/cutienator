"""
QOpenGLFunctions_1_5_CoreBackend binding of the Qt C++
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


class QOpenGLFunctions_1_5_CoreBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_1_5_CoreBackend: a plain Python
  object standing in front of one C++ QOpenGLFunctions_1_5_CoreBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_1_5_CoreBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_1_5_CoreBackend around as a copy, so every C++
  QOpenGLFunctions_1_5_CoreBackend behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_1_5_CoreBackend that has a ritual
  and that Python can call so far, 2 names in all: 'versionStatus', 'init'.
  It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QOpenGLFunctions_1_5_CoreBackend::~QOpenGLFunctions_1_5_CoreBackend()':
    the destructor: Python removes its C++ QOpenGLFunctions_1_5_CoreBackend
    by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on
  'QOpenGLFunctions_1_5_CoreBackend::init()', which Qt's library has no name
  for (the constructor from a QOpenGLContext, whose lines in Qt's header call
  it).

  What to expect
  --------------

  - The C++ QOpenGLFunctions_1_5_CoreBackend is created at the first use, not
    by 'QOpenGLFunctions_1_5_CoreBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_1_5_CoreBackend back gives a copy
    the ritual made for Python, in a new cute
    QOpenGLFunctions_1_5_CoreBackend.
  - Qt's 'init', which Qt's library has no name for, is written by hand, on a
    hand ritual copying Qt's lines: 'backend.init()' asks the context of the
    backend for its functions of OpenGL again, and raises 'RuntimeError'
    where the backend has no context.
  """

  #  The classes Qt writes inside QOpenGLFunctions_1_5_CoreBackend, each a
  #  class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_1_5_CoreBackend::Functions: a
    plain Python object standing in front of one C++
    QOpenGLFunctions_1_5_CoreBackend::Functions.

    C++ hands a QOpenGLFunctions_1_5_CoreBackend::Functions around as a copy,
    so every C++ QOpenGLFunctions_1_5_CoreBackend::Functions behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_1_5_CoreBackend::Functions yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QOpenGLFunctions_1_5_CoreBackend::Functions that Python can read are
    attributes, 19 in all: 'GetBufferPointerv', 'GetBufferParameteriv',
    'UnmapBuffer', 'MapBuffer', 'GetBufferSubData', 'BufferSubData',
    'BufferData', 'IsBuffer', 'GenBuffers', 'DeleteBuffers', 'BindBuffer',
    'GetQueryObjectuiv', 'GetQueryObjectiv', 'GetQueryiv', 'EndQuery',
    'BeginQuery', 'IsQuery', 'DeleteQueries', 'GenQueries'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_1_5_CoreBackend::Functions::~Functions()': the
      destructor: Python removes its C++
      QOpenGLFunctions_1_5_CoreBackend::Functions by it, and has no other use
      for it.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLvoid **)
      QOpenGLFunctions_1_5_CoreBackend::Functions::GetBufferPointerv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_5_CoreBackend::Functions::GetBufferParameteriv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLenum)
      QOpenGLFunctions_1_5_CoreBackend::Functions::UnmapBuffer': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLvoid *(*)(GLenum, GLenum)
      QOpenGLFunctions_1_5_CoreBackend::Functions::MapBuffer': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLintptr, GLsizeiptr,
      GLvoid *)
      QOpenGLFunctions_1_5_CoreBackend::Functions::GetBufferSubData': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLintptr, GLsizeiptr,
      const GLvoid *)
      QOpenGLFunctions_1_5_CoreBackend::Functions::BufferSubData': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizeiptr, const GLvoid
      *, GLenum) QOpenGLFunctions_1_5_CoreBackend::Functions::BufferData': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLuint)
      QOpenGLFunctions_1_5_CoreBackend::Functions::IsBuffer': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_1_5_CoreBackend::Functions::GenBuffers': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, const GLuint *)
      QOpenGLFunctions_1_5_CoreBackend::Functions::DeleteBuffers': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_1_5_CoreBackend::Functions::BindBuffer': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLuint *)
      QOpenGLFunctions_1_5_CoreBackend::Functions::GetQueryObjectuiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_1_5_CoreBackend::Functions::GetQueryObjectiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_5_CoreBackend::Functions::GetQueryiv': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctions_1_5_CoreBackend::Functions::EndQuery': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint)
      QOpenGLFunctions_1_5_CoreBackend::Functions::BeginQuery': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member GLboolean (*)(GLuint)
      QOpenGLFunctions_1_5_CoreBackend::Functions::IsQuery': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, const GLuint *)
      QOpenGLFunctions_1_5_CoreBackend::Functions::DeleteQueries': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_1_5_CoreBackend::Functions::GenQueries': a data member
      of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_1_5_CoreBackend::Functions is created at the
      first use, not by 'QOpenGLFunctions_1_5_CoreBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_1_5_CoreBackend::Functions back
      gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_1_5_CoreBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_1_5_CoreBackend::Functions'

    #  Qt's '~QOpenGLFunctions_1_5_CoreBackend::Functions()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QOpenGLFunctions_1_5_CoreBackend::Functions behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN32QOpenGLFunctions_1_5_CoreBackend9FunctionsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QOpenGLFunctions_1_5_CoreBackend::Functions,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    GetBufferPointerv = Field()
    GetBufferParameteriv = Field()
    UnmapBuffer = Field()
    MapBuffer = Field()
    GetBufferSubData = Field()
    BufferSubData = Field()
    BufferData = Field()
    IsBuffer = Field()
    GenBuffers = Field()
    DeleteBuffers = Field()
    BindBuffer = Field()
    GetQueryObjectuiv = Field()
    GetQueryObjectiv = Field()
    GetQueryiv = Field()
    EndQuery = Field()
    BeginQuery = Field()
    IsQuery = Field()
    DeleteQueries = Field()
    GenQueries = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @GetBufferPointerv.GET
    def _getGetBufferPointerv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLvoid **)
      QOpenGLFunctions_1_5_CoreBackend::Functions::GetBufferPointerv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLvoid **)
      #      QOpenGLFunctions_1_5_CoreBackend::Functions::GetBufferPointerv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions17GetBuff'
          'erPointerv',
      )

    @GetBufferParameteriv.GET
    def _getGetBufferParameteriv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_5_CoreBackend::Functions::GetBufferParameteriv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint *)
      #      QOpenGLFunctions_1_5_CoreBackend::Functions::
      #      GetBufferParameteriv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions20GetBuff'
          'erParameteriv',
      )

    @UnmapBuffer.GET
    def _getUnmapBuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLenum)
      QOpenGLFunctions_1_5_CoreBackend::Functions::UnmapBuffer'.
      """
      #  reads the data member GLboolean (*)(GLenum)
      #      QOpenGLFunctions_1_5_CoreBackend::Functions::UnmapBuffer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions11UnmapBu'
          'ffer',
      )

    @MapBuffer.GET
    def _getMapBuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLvoid *(*)(GLenum, GLenum)
      QOpenGLFunctions_1_5_CoreBackend::Functions::MapBuffer'.
      """
      #  reads the data member GLvoid *(*)(GLenum, GLenum)
      #      QOpenGLFunctions_1_5_CoreBackend::Functions::MapBuffer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions9MapBuffe'
          'r',
      )

    @GetBufferSubData.GET
    def _getGetBufferSubData(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLintptr, GLsizeiptr, GLvoid
      *) QOpenGLFunctions_1_5_CoreBackend::Functions::GetBufferSubData'.
      """
      #  reads the data member void (*)(GLenum, GLintptr, GLsizeiptr, GLvoid
      #      *) QOpenGLFunctions_1_5_CoreBackend::Functions::GetBufferSubData
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions16GetBuff'
          'erSubData',
      )

    @BufferSubData.GET
    def _getBufferSubData(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLintptr, GLsizeiptr, const
      GLvoid *) QOpenGLFunctions_1_5_CoreBackend::Functions::BufferSubData'.
      """
      #  reads the data member void (*)(GLenum, GLintptr, GLsizeiptr, const
      #      GLvoid *)
      #      QOpenGLFunctions_1_5_CoreBackend::Functions::BufferSubData
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions13BufferS'
          'ubData',
      )

    @BufferData.GET
    def _getBufferData(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizeiptr, const GLvoid *,
      GLenum) QOpenGLFunctions_1_5_CoreBackend::Functions::BufferData'.
      """
      #  reads the data member void (*)(GLenum, GLsizeiptr, const GLvoid *,
      #      GLenum) QOpenGLFunctions_1_5_CoreBackend::Functions::BufferData
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions10BufferD'
          'ata',
      )

    @IsBuffer.GET
    def _getIsBuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLuint)
      QOpenGLFunctions_1_5_CoreBackend::Functions::IsBuffer'.
      """
      #  reads the data member GLboolean (*)(GLuint)
      #      QOpenGLFunctions_1_5_CoreBackend::Functions::IsBuffer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions8IsBuffer',
      )

    @GenBuffers.GET
    def _getGenBuffers(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_1_5_CoreBackend::Functions::GenBuffers'.
      """
      #  reads the data member void (*)(GLsizei, GLuint *)
      #      QOpenGLFunctions_1_5_CoreBackend::Functions::GenBuffers
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions10GenBuff'
          'ers',
      )

    @DeleteBuffers.GET
    def _getDeleteBuffers(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, const GLuint *)
      QOpenGLFunctions_1_5_CoreBackend::Functions::DeleteBuffers'.
      """
      #  reads the data member void (*)(GLsizei, const GLuint *)
      #      QOpenGLFunctions_1_5_CoreBackend::Functions::DeleteBuffers
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions13DeleteB'
          'uffers',
      )

    @BindBuffer.GET
    def _getBindBuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_1_5_CoreBackend::Functions::BindBuffer'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_1_5_CoreBackend::Functions::BindBuffer
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions10BindBuf'
          'fer',
      )

    @GetQueryObjectuiv.GET
    def _getGetQueryObjectuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLuint *)
      QOpenGLFunctions_1_5_CoreBackend::Functions::GetQueryObjectuiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLuint *)
      #      QOpenGLFunctions_1_5_CoreBackend::Functions::GetQueryObjectuiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions17GetQuer'
          'yObjectuiv',
      )

    @GetQueryObjectiv.GET
    def _getGetQueryObjectiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLuint, GLenum, GLint *)
      QOpenGLFunctions_1_5_CoreBackend::Functions::GetQueryObjectiv'.
      """
      #  reads the data member void (*)(GLuint, GLenum, GLint *)
      #      QOpenGLFunctions_1_5_CoreBackend::Functions::GetQueryObjectiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions16GetQuer'
          'yObjectiv',
      )

    @GetQueryiv.GET
    def _getGetQueryiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_5_CoreBackend::Functions::GetQueryiv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLint *)
      #      QOpenGLFunctions_1_5_CoreBackend::Functions::GetQueryiv
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions10GetQuer'
          'yiv',
      )

    @EndQuery.GET
    def _getEndQuery(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctions_1_5_CoreBackend::Functions::EndQuery'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctions_1_5_CoreBackend::Functions::EndQuery
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions8EndQuery',
      )

    @BeginQuery.GET
    def _getBeginQuery(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint)
      QOpenGLFunctions_1_5_CoreBackend::Functions::BeginQuery'.
      """
      #  reads the data member void (*)(GLenum, GLuint)
      #      QOpenGLFunctions_1_5_CoreBackend::Functions::BeginQuery
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions10BeginQu'
          'ery',
      )

    @IsQuery.GET
    def _getIsQuery(self) -> Optional[int]:
      """
      Reads Qt's data member 'GLboolean (*)(GLuint)
      QOpenGLFunctions_1_5_CoreBackend::Functions::IsQuery'.
      """
      #  reads the data member GLboolean (*)(GLuint)
      #      QOpenGLFunctions_1_5_CoreBackend::Functions::IsQuery
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions7IsQuery',
      )

    @DeleteQueries.GET
    def _getDeleteQueries(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, const GLuint *)
      QOpenGLFunctions_1_5_CoreBackend::Functions::DeleteQueries'.
      """
      #  reads the data member void (*)(GLsizei, const GLuint *)
      #      QOpenGLFunctions_1_5_CoreBackend::Functions::DeleteQueries
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions13DeleteQ'
          'ueries',
      )

    @GenQueries.GET
    def _getGenQueries(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLuint *)
      QOpenGLFunctions_1_5_CoreBackend::Functions::GenQueries'.
      """
      #  reads the data member void (*)(GLsizei, GLuint *)
      #      QOpenGLFunctions_1_5_CoreBackend::Functions::GenQueries
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions10GenQuer'
          'ies',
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
      Gives a new QOpenGLFunctions_1_5_CoreBackend::Functions made by Qt's
      copy constructor: a C++ QOpenGLFunctions_1_5_CoreBackend::Functions of
      its own, which Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_1_5_CoreBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_1_5_CoreBackend::Functions whole."""
      return QOpenGLFunctions_1_5_CoreBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_1_5_CoreBackend::Functions::Functions()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_1_5_corebackend-functions.html
      """
      #  QOpenGLFunctions_1_5_CoreBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_1_5_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN32QOpenGLFunctions_1_5_CoreBackend9FunctionsC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_1_5_CoreBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_1_5_CoreBackend::Functions::Functions(const
      QOpenGLFunctions_1_5_CoreBackend::Functions &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_1_5_corebackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_1_5_CoreBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_1_5_CoreBackend::Functions, which stays Python's
        own.
      """
      #  QOpenGLFunctions_1_5_CoreBackend::Functions::Functions(const
      #      QOpenGLFunctions_1_5_CoreBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_1_5_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN32QOpenGLFunctions_1_5_CoreBackend9FunctionsC1ERKS0'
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
    Calls Qt's 'Version QOpenGLFunctions_1_5_CoreBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5_corebackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_1_5_CoreBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN32QOpenGLFunctions_1_5_CoreBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_1_5_CoreBackend'

  #  Qt's '~QOpenGLFunctions_1_5_CoreBackend()'. Naming it makes this a value
  #  class: Python owns every C++ QOpenGLFunctions_1_5_CoreBackend behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QOpenGLFunctions_1_5_CoreBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_1_5_CoreBackend:
    """
    Gives a new QOpenGLFunctions_1_5_CoreBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_1_5_CoreBackend of its own, which
    Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_1_5_CoreBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_1_5_CoreBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_1_5_CoreBackend whole."""
    return QOpenGLFunctions_1_5_CoreBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_1_5_CoreBackend) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLFunctions_1_5_CoreBackend::QOpenGLFunctions_1_5_CoreBackend(const
    QOpenGLFunctions_1_5_CoreBackend &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5_corebackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_1_5_CoreBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_1_5_CoreBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_1_5_CoreBackend::
    #      QOpenGLFunctions_1_5_CoreBackend(const
    #      QOpenGLFunctions_1_5_CoreBackend &other)
    self._noteCreation(
        QOpenGLFunctions_1_5_CoreBackend, lambda: Rituals.callFrom(
            'QtOpenGL', 'ritual_ZN32QOpenGLFunctions_1_5_CoreBackendC1ERKS_',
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
    Calls Qt's 'void QOpenGLFunctions_1_5_CoreBackend::init()': asks the
    context of the backend for the address of each function of OpenGL 1.5 the
    backend holds by its name, and keeps it in the backend, as Qt's
    constructor does. Written by hand, on the hand ritual
    'ritual_cute_functions_1_5_core_backend_init', a copy of Qt's lines: Qt's
    library has no name for the function.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_5_corebackend.html

    A context Qt has not created ('QOpenGLContext.create') gives no address
    for any function, and each is then nothing, as in C++.

    Raises
    ------

    RuntimeError
      The backend has no context: Qt would read through a null address.
    """
    #  void QOpenGLFunctions_1_5_CoreBackend::init()
    ritual = 'ritual_cute_functions_1_5_core_backend_init'
    if not self.uglySide.call(ritual):
      infoSpec = """The backend has no context, which
      QOpenGLFunctions_1_5_CoreBackend.init asks for the functions of
      OpenGL."""
      raise RuntimeError(' '.join(infoSpec.split()))
