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
  be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLQueryHelper::~QOpenGLQueryHelper()': the destructor: Python
    removes its C++ QOpenGLQueryHelper by it, and has no other use for it.
  - Qt's 'reads the data member void (*)(GLuint, GLenum, GLuint *)
    QOpenGLQueryHelper::GetQueryObjectuiv': gives a type Python has no way to
    take yet.
  - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint *)
    QOpenGLQueryHelper::GetQueryObjectiv': gives a type Python has no way to
    take yet.
  - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint *)
    QOpenGLQueryHelper::GetQueryiv': gives a type Python has no way to take
    yet.
  - Qt's 'reads the data member void (*)(GLenum)
    QOpenGLQueryHelper::EndQuery': gives a type Python has no way to take
    yet.
  - Qt's 'reads the data member void (*)(GLenum, GLuint)
    QOpenGLQueryHelper::BeginQuery': gives a type Python has no way to take
    yet.
  - Qt's 'reads the data member GLboolean (*)(GLuint)
    QOpenGLQueryHelper::IsQuery': gives a type Python has no way to take yet.
  - Qt's 'reads the data member void (*)(GLsizei, const GLuint *)
    QOpenGLQueryHelper::DeleteQueries': gives a type Python has no way to
    take yet.
  - Qt's 'reads the data member void (*)(GLsizei, GLuint *)
    QOpenGLQueryHelper::GenQueries': gives a type Python has no way to take
    yet.
  - Qt's 'reads the data member void (*)(GLenum, GLint64 *)
    QOpenGLQueryHelper::GetInteger64v': gives a type Python has no way to
    take yet.
  - Qt's 'reads the data member void (*)(GLuint, GLenum, GLuint64 *)
    QOpenGLQueryHelper::GetQueryObjectui64v': gives a type Python has no way
    to take yet.
  - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint64 *)
    QOpenGLQueryHelper::GetQueryObjecti64v': gives a type Python has no way
    to take yet.
  - Qt's 'reads the data member void (*)(GLuint, GLenum)
    QOpenGLQueryHelper::QueryCounter': gives a type Python has no way to take
    yet.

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
    self._noteCreation(QOpenGLQueryHelper, lambda: Rituals.call(
        'ritual_ZN18QOpenGLQueryHelperC1EP14QOpenGLContext',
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
    self._noteCreation(QOpenGLQueryHelper, lambda: Rituals.call(
        'ritual_ZN18QOpenGLQueryHelperC1ERKS_', self._valueOf(other),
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

  @overload(int, list)
  def glDeleteQueries(self, n: int, ids: list) -> None:
    """
    Calls Qt's 'void QOpenGLQueryHelper::glDeleteQueries(GLsizei n, const
    GLuint *ids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglqueryhelper.html#glDeleteQueries

    Parameters
    ----------

    n : int
      Passed on as it is.

    ids : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.
    """
    #  void QOpenGLQueryHelper::glDeleteQueries(GLsizei n, const GLuint *ids)
    ids = (ctypes.c_uint * len(ids))(*ids)
    self.uglySide.call(
        'ritual_ZN18QOpenGLQueryHelper15glDeleteQueriesEiPKj',
        n, ctypes.addressof(ids),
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
