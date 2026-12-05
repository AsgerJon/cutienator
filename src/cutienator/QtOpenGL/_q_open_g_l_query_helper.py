"""
QOpenGLQueryHelper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/6.12.0/QtOpenGL/private/qopenglqueryhelper_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QOpenGLQueryHelper to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QOpenGLContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpenGLContext = WAIT['QOpenGLContext']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpenGLQueryHelper(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpenGLQueryHelper: a plain Python object standing in
  front of one C++ QOpenGLQueryHelper.

  C++ hands a QOpenGLQueryHelper around as a copy, so every C++
  QOpenGLQueryHelper behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpenGLQueryHelper that has a ritual and that Python
  can call so far, 12 names in all: 'glGetQueryObjectuiv',
  'glGetQueryObjectiv', 'glGetQueryiv', 'glEndQuery', 'glBeginQuery',
  'glIsQuery', 'glDeleteQueries', 'glGenQueries', 'glGetInteger64v',
  'glGetQueryObjectui64v', 'glGetQueryObjecti64v', 'glQueryCounter'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QOpenGLQueryHelper that Python can read are attributes, 12 in all:
  'GetQueryObjectuiv', 'GetQueryObjectiv', 'GetQueryiv', 'EndQuery',
  'BeginQuery', 'IsQuery', 'DeleteQueries', 'GenQueries', 'GetInteger64v',
  'GetQueryObjectui64v', 'GetQueryObjecti64v', 'QueryCounter'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLQueryHelper::~QOpenGLQueryHelper()': the destructor: Python
    removes its C++ QOpenGLQueryHelper by it, and has no other use for it.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLuint *)
    QOpenGLQueryHelper::GetQueryObjectuiv': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint *)
    QOpenGLQueryHelper::GetQueryObjectiv': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLenum, GLint *)
    QOpenGLQueryHelper::GetQueryiv': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum)
    QOpenGLQueryHelper::EndQuery': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLuint)
    QOpenGLQueryHelper::BeginQuery': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member GLboolean (*)(GLuint)
    QOpenGLQueryHelper::IsQuery': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member void (*)(GLsizei, const GLuint *)
    QOpenGLQueryHelper::DeleteQueries': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member void (*)(GLsizei, GLuint *)
    QOpenGLQueryHelper::GenQueries': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLint64 *)
    QOpenGLQueryHelper::GetInteger64v': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLuint64 *)
    QOpenGLQueryHelper::GetQueryObjectui64v': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, GLint64 *)
    QOpenGLQueryHelper::GetQueryObjecti64v': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum)
    QOpenGLQueryHelper::QueryCounter': a data member of a type Python has no
    way to hand over yet.

  What to expect
  --------------

  - The C++ QOpenGLQueryHelper is created at the first use, not by
    'QOpenGLQueryHelper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLQueryHelper back gives a copy the ritual made
    for Python, in a new cute QOpenGLQueryHelper.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLQueryHelper'

  #  What C++ makes a QOpenGLQueryHelper of, unasked, where a
  #  QOpenGLQueryHelper is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QOpenGLQueryHelper is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QOpenGLContext',)

  #  Qt's '~QOpenGLQueryHelper()'. Naming it makes this a value class: Python
  #  owns every C++ QOpenGLQueryHelper behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QOpenGLQueryHelperD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLQueryHelper, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  GetQueryObjectuiv = Field()
  GetQueryObjectiv = Field()
  GetQueryiv = Field()
  EndQuery = Field()
  BeginQuery = Field()
  IsQuery = Field()
  DeleteQueries = Field()
  GenQueries = Field()
  GetInteger64v = Field()
  GetQueryObjectui64v = Field()
  GetQueryObjecti64v = Field()
  QueryCounter = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @GetQueryObjectuiv.GET
  def _getGetQueryObjectuiv(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLuint *)
    QOpenGLQueryHelper::GetQueryObjectuiv'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLuint *)
    #      QOpenGLQueryHelper::GetQueryObjectuiv
    return self.uglySide.call(
        'ritual_get_18QOpenGLQueryHelper17GetQueryObjectuiv',
    )

  @GetQueryObjectiv.GET
  def _getGetQueryObjectiv(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLint *)
    QOpenGLQueryHelper::GetQueryObjectiv'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLint *)
    #      QOpenGLQueryHelper::GetQueryObjectiv
    return self.uglySide.call(
        'ritual_get_18QOpenGLQueryHelper16GetQueryObjectiv',
    )

  @GetQueryiv.GET
  def _getGetQueryiv(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLenum, GLint *)
    QOpenGLQueryHelper::GetQueryiv'.
    """
    #  reads the data member void (*)(GLenum, GLenum, GLint *)
    #      QOpenGLQueryHelper::GetQueryiv
    return self.uglySide.call('ritual_get_18QOpenGLQueryHelper10GetQueryiv')

  @EndQuery.GET
  def _getEndQuery(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum) QOpenGLQueryHelper::EndQuery'.
    """
    #  reads the data member void (*)(GLenum) QOpenGLQueryHelper::EndQuery
    return self.uglySide.call('ritual_get_18QOpenGLQueryHelper8EndQuery')

  @BeginQuery.GET
  def _getBeginQuery(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLuint)
    QOpenGLQueryHelper::BeginQuery'.
    """
    #  reads the data member void (*)(GLenum, GLuint)
    #      QOpenGLQueryHelper::BeginQuery
    return self.uglySide.call('ritual_get_18QOpenGLQueryHelper10BeginQuery')

  @IsQuery.GET
  def _getIsQuery(self) -> Optional[int]:
    """
    Reads Qt's data member 'GLboolean (*)(GLuint)
    QOpenGLQueryHelper::IsQuery'.
    """
    #  reads the data member GLboolean (*)(GLuint)
    #      QOpenGLQueryHelper::IsQuery
    return self.uglySide.call('ritual_get_18QOpenGLQueryHelper7IsQuery')

  @DeleteQueries.GET
  def _getDeleteQueries(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLsizei, const GLuint *)
    QOpenGLQueryHelper::DeleteQueries'.
    """
    #  reads the data member void (*)(GLsizei, const GLuint *)
    #      QOpenGLQueryHelper::DeleteQueries
    return self.uglySide.call(
        'ritual_get_18QOpenGLQueryHelper13DeleteQueries',
    )

  @GenQueries.GET
  def _getGenQueries(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLsizei, GLuint *)
    QOpenGLQueryHelper::GenQueries'.
    """
    #  reads the data member void (*)(GLsizei, GLuint *)
    #      QOpenGLQueryHelper::GenQueries
    return self.uglySide.call('ritual_get_18QOpenGLQueryHelper10GenQueries')

  @GetInteger64v.GET
  def _getGetInteger64v(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLint64 *)
    QOpenGLQueryHelper::GetInteger64v'.
    """
    #  reads the data member void (*)(GLenum, GLint64 *)
    #      QOpenGLQueryHelper::GetInteger64v
    return self.uglySide.call(
        'ritual_get_18QOpenGLQueryHelper13GetInteger64v',
    )

  @GetQueryObjectui64v.GET
  def _getGetQueryObjectui64v(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLuint64 *)
    QOpenGLQueryHelper::GetQueryObjectui64v'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLuint64 *)
    #      QOpenGLQueryHelper::GetQueryObjectui64v
    return self.uglySide.call(
        'ritual_get_18QOpenGLQueryHelper19GetQueryObjectui64v',
    )

  @GetQueryObjecti64v.GET
  def _getGetQueryObjecti64v(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, GLint64 *)
    QOpenGLQueryHelper::GetQueryObjecti64v'.
    """
    #  reads the data member void (*)(GLuint, GLenum, GLint64 *)
    #      QOpenGLQueryHelper::GetQueryObjecti64v
    return self.uglySide.call(
        'ritual_get_18QOpenGLQueryHelper18GetQueryObjecti64v',
    )

  @QueryCounter.GET
  def _getQueryCounter(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum)
    QOpenGLQueryHelper::QueryCounter'.
    """
    #  reads the data member void (*)(GLuint, GLenum)
    #      QOpenGLQueryHelper::QueryCounter
    return self.uglySide.call(
        'ritual_get_18QOpenGLQueryHelper12QueryCounter',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpenGLQueryHelper:
    """
    Gives a new QOpenGLQueryHelper made by Qt's copy constructor: a C++
    QOpenGLQueryHelper of its own, which Python owns, holding what this one
    holds.
    """
    return QOpenGLQueryHelper(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLQueryHelper:
    """As '__copy__': C++ copies a QOpenGLQueryHelper whole."""
    return QOpenGLQueryHelper(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QOpenGLContext)
  @overload(NoneType)
  def __init__(self, context: Optional[QOpenGLContext]) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLQueryHelper::QOpenGLQueryHelper(QOpenGLContext *context)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglqueryhelper.html#QOpenGLQueryHelper

    Parameters
    ----------

    context : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QOpenGLQueryHelper::QOpenGLQueryHelper(QOpenGLContext *context)
    self._noteCreation(QOpenGLQueryHelper, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN18QOpenGLQueryHelperC1EP14QOpenGLContext',
        self._addressOf(context),
    ))

  @overload(THIS)
  def __init__(self, other: QOpenGLQueryHelper) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLQueryHelper::QOpenGLQueryHelper(const QOpenGLQueryHelper
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglqueryhelper.html#QOpenGLQueryHelper

    Parameters
    ----------

    other : QOpenGLQueryHelper
      Passed on as a value: Qt reads the C++ QOpenGLQueryHelper, which stays
      Python's own.
    """
    #  QOpenGLQueryHelper::QOpenGLQueryHelper(const QOpenGLQueryHelper
    #      &other)
    self._noteCreation(QOpenGLQueryHelper, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN18QOpenGLQueryHelperC1ERKS_',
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

  @overload(int, int)
  def glGetQueryObjectuiv(self, id: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLQueryHelper::glGetQueryObjectuiv(GLuint id,
    GLenum pname, GLuint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglqueryhelper.html#glGetQueryObjectuiv

    Parameters
    ----------

    id : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLQueryHelper::glGetQueryObjectuiv(GLuint id, GLenum pname,
    #      GLuint *params)
    params = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN18QOpenGLQueryHelper19glGetQueryObjectuivEjjPj',
        id, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetQueryObjectiv(self, id: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLQueryHelper::glGetQueryObjectiv(GLuint id, GLenum
    pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglqueryhelper.html#glGetQueryObjectiv

    Parameters
    ----------

    id : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLQueryHelper::glGetQueryObjectiv(GLuint id, GLenum pname,
    #      GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN18QOpenGLQueryHelper18glGetQueryObjectivEjjPi',
        id, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetQueryiv(self, target: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLQueryHelper::glGetQueryiv(GLenum target, GLenum
    pname, GLint *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglqueryhelper.html#glGetQueryiv

    Parameters
    ----------

    target : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLQueryHelper::glGetQueryiv(GLenum target, GLenum pname,
    #      GLint *params)
    params = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN18QOpenGLQueryHelper12glGetQueryivEjjPi',
        target, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int)
  def glEndQuery(self, target: int) -> None:
    """
    Calls Qt's 'void QOpenGLQueryHelper::glEndQuery(GLenum target)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglqueryhelper.html#glEndQuery

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  void QOpenGLQueryHelper::glEndQuery(GLenum target)
    self.uglySide.call('ritual_ZN18QOpenGLQueryHelper10glEndQueryEj', target)

  @overload(int, int)
  def glBeginQuery(self, target: int, id: int) -> None:
    """
    Calls Qt's 'void QOpenGLQueryHelper::glBeginQuery(GLenum target, GLuint
    id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglqueryhelper.html#glBeginQuery

    Parameters
    ----------

    target : int
      Passed on as it is.

    id : int
      Passed on as it is.
    """
    #  void QOpenGLQueryHelper::glBeginQuery(GLenum target, GLuint id)
    self.uglySide.call(
        'ritual_ZN18QOpenGLQueryHelper12glBeginQueryEjj', target, id,
    )

  @overload(int)
  def glIsQuery(self, id: int) -> int:
    """
    Calls Qt's 'GLboolean QOpenGLQueryHelper::glIsQuery(GLuint id)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglqueryhelper.html#glIsQuery

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLQueryHelper::glIsQuery(GLuint id)
    return self.uglySide.call(
        'ritual_ZN18QOpenGLQueryHelper9glIsQueryEj', id,
    )

  @overload(int, object)
  def glDeleteQueries(self, n: int, ids: object) -> None:
    """
    Calls Qt's 'void QOpenGLQueryHelper::glDeleteQueries(GLsizei n, const
    GLuint *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglqueryhelper.html#glDeleteQueries

    Parameters
    ----------

    n : int
      Passed on as it is.

    ids : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLQueryHelper::glDeleteQueries(GLsizei n, const GLuint *ids)
    ids = self._memoryOf(ids, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN18QOpenGLQueryHelper15glDeleteQueriesEiPKj', n, ids[0],
    )

  @overload(int)
  def glGenQueries(self, n: int) -> int:
    """
    Calls Qt's 'void QOpenGLQueryHelper::glGenQueries(GLsizei n, GLuint
    *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglqueryhelper.html#glGenQueries

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'ids', in that order.
    """
    #  void QOpenGLQueryHelper::glGenQueries(GLsizei n, GLuint *ids)
    ids = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN18QOpenGLQueryHelper12glGenQueriesEiPj',
        n, ctypes.addressof(ids),
    )
    return ids.value

  @overload(int)
  def glGetInteger64v(self, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLQueryHelper::glGetInteger64v(GLenum pname,
    GLint64 *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglqueryhelper.html#glGetInteger64v

    Parameters
    ----------

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLQueryHelper::glGetInteger64v(GLenum pname, GLint64
    #      *params)
    params = ctypes.c_longlong()
    self.uglySide.call(
        'ritual_ZN18QOpenGLQueryHelper15glGetInteger64vEjPl',
        pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetQueryObjectui64v(self, id: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLQueryHelper::glGetQueryObjectui64v(GLuint id,
    GLenum pname, GLuint64 *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglqueryhelper.html#glGetQueryObjectui64v

    Parameters
    ----------

    id : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLQueryHelper::glGetQueryObjectui64v(GLuint id, GLenum
    #      pname, GLuint64 *params)
    params = ctypes.c_ulonglong()
    self.uglySide.call(
        'ritual_ZN18QOpenGLQueryHelper21glGetQueryObjectui64vEjjPm',
        id, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glGetQueryObjecti64v(self, id: int, pname: int) -> int:
    """
    Calls Qt's 'void QOpenGLQueryHelper::glGetQueryObjecti64v(GLuint id,
    GLenum pname, GLint64 *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglqueryhelper.html#glGetQueryObjecti64v

    Parameters
    ----------

    id : int
      Passed on as it is.

    pname : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'params', in that order.
    """
    #  void QOpenGLQueryHelper::glGetQueryObjecti64v(GLuint id, GLenum pname,
    #      GLint64 *params)
    params = ctypes.c_longlong()
    self.uglySide.call(
        'ritual_ZN18QOpenGLQueryHelper20glGetQueryObjecti64vEjjPl',
        id, pname, ctypes.addressof(params),
    )
    return params.value

  @overload(int, int)
  def glQueryCounter(self, id: int, target: int) -> None:
    """
    Calls Qt's 'void QOpenGLQueryHelper::glQueryCounter(GLuint id, GLenum
    target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglqueryhelper.html#glQueryCounter

    Parameters
    ----------

    id : int
      Passed on as it is.

    target : int
      Passed on as it is.
    """
    #  void QOpenGLQueryHelper::glQueryCounter(GLuint id, GLenum target)
    self.uglySide.call(
        'ritual_ZN18QOpenGLQueryHelper14glQueryCounterEjj', id, target,
    )
