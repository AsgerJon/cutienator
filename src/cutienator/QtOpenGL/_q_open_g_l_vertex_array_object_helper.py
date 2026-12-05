"""
QOpenGLVertexArrayObjectHelper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/6.12.0/QtOpenGL/private/qopenglvertexarrayobject_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QOpenGLVertexArrayObjectHelper to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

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


class QOpenGLVertexArrayObjectHelper(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpenGLVertexArrayObjectHelper: a plain Python object
  standing in front of one C++ QOpenGLVertexArrayObjectHelper.

  What exists
  -----------

  Every function of Qt's QOpenGLVertexArrayObjectHelper that has a ritual and
  that Python can call so far, 7 names in all: 'initializeFromContext',
  'vertexArrayObjectHelperForContext', 'isValid', 'glGenVertexArrays',
  'glDeleteVertexArrays', 'glBindVertexArray', 'glIsVertexArray'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QOpenGLVertexArrayObjectHelper that Python can read are attributes, 4 in
  all: 'GenVertexArrays', 'DeleteVertexArrays', 'BindVertexArray',
  'IsVertexArray'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member qt_GenVertexArrays_t
    QOpenGLVertexArrayObjectHelper::GenVertexArrays': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member qt_DeleteVertexArrays_t
    QOpenGLVertexArrayObjectHelper::DeleteVertexArrays': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member qt_BindVertexArray_t
    QOpenGLVertexArrayObjectHelper::BindVertexArray': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member qt_IsVertexArray_t
    QOpenGLVertexArrayObjectHelper::IsVertexArray': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 10 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QOpenGLVertexArrayObjectHelper is created at the first use, not
    by 'QOpenGLVertexArrayObjectHelper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOpenGLVertexArrayObjectHelper.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QOpenGLContext)
  @overload(NoneType)
  def vertexArrayObjectHelperForContext(
      context: Optional[QOpenGLContext],
  ) -> Optional[QOpenGLVertexArrayObjectHelper]:
    """
    Calls Qt's 'QOpenGLVertexArrayObjectHelper
    *QOpenGLVertexArrayObjectHelper::vertexArrayObjectHelperForContext(
    QOpenGLContext *context)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglvertexarrayobjecthelper.html

    Parameters
    ----------

    context : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QOpenGLVertexArrayObjectHelper]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGLVertexArrayObjectHelper *QOpenGLVertexArrayObjectHelper::
    #      vertexArrayObjectHelperForContext(QOpenGLContext *context)
    address = Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN30QOpenGLVertexArrayObjectHelper33vertexArrayObjectHelper'
        'ForContextEP14QOpenGLContext',
        CuteMixin._addressOf(context),
    )
    return QOpenGLVertexArrayObjectHelper._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLVertexArrayObjectHelper'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLVertexArrayObjectHelper, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  GenVertexArrays = Field()
  DeleteVertexArrays = Field()
  BindVertexArray = Field()
  IsVertexArray = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @GenVertexArrays.GET
  def _getGenVertexArrays(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QOpenGLVertexArrayObjectHelper::qt_GenVertexArrays_t
    QOpenGLVertexArrayObjectHelper::GenVertexArrays'.
    """
    #  reads the data member qt_GenVertexArrays_t
    #      QOpenGLVertexArrayObjectHelper::GenVertexArrays
    return self.uglySide.call(
        'ritual_get_30QOpenGLVertexArrayObjectHelper15GenVertexArrays',
    )

  @DeleteVertexArrays.GET
  def _getDeleteVertexArrays(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QOpenGLVertexArrayObjectHelper::qt_DeleteVertexArrays_t
    QOpenGLVertexArrayObjectHelper::DeleteVertexArrays'.
    """
    #  reads the data member qt_DeleteVertexArrays_t
    #      QOpenGLVertexArrayObjectHelper::DeleteVertexArrays
    return self.uglySide.call(
        'ritual_get_30QOpenGLVertexArrayObjectHelper18DeleteVertexArrays',
    )

  @BindVertexArray.GET
  def _getBindVertexArray(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QOpenGLVertexArrayObjectHelper::qt_BindVertexArray_t
    QOpenGLVertexArrayObjectHelper::BindVertexArray'.
    """
    #  reads the data member qt_BindVertexArray_t
    #      QOpenGLVertexArrayObjectHelper::BindVertexArray
    return self.uglySide.call(
        'ritual_get_30QOpenGLVertexArrayObjectHelper15BindVertexArray',
    )

  @IsVertexArray.GET
  def _getIsVertexArray(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QOpenGLVertexArrayObjectHelper::qt_IsVertexArray_t
    QOpenGLVertexArrayObjectHelper::IsVertexArray'.
    """
    #  reads the data member qt_IsVertexArray_t
    #      QOpenGLVertexArrayObjectHelper::IsVertexArray
    return self.uglySide.call(
        'ritual_get_30QOpenGLVertexArrayObjectHelper13IsVertexArray',
    )

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QOpenGLVertexArrayObjectHelper::isValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglvertexarrayobjecthelper.html#isValid
    """
    #  bool QOpenGLVertexArrayObjectHelper::isValid() const
    return self.uglySide.call(
        'ritual_ZNK30QOpenGLVertexArrayObjectHelper7isValidEv',
    )

  @overload(int)
  def glIsVertexArray(self, array: int) -> int:
    """
    Calls Qt's 'GLboolean
    QOpenGLVertexArrayObjectHelper::glIsVertexArray(GLuint array) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglvertexarrayobjecthelper.html

    Parameters
    ----------

    array : int
      Passed on as it is.
    """
    #  GLboolean QOpenGLVertexArrayObjectHelper::glIsVertexArray(GLuint
    #      array) const
    return self.uglySide.call(
        'ritual_ZNK30QOpenGLVertexArrayObjectHelper15glIsVertexArrayEj',
        array,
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QOpenGLContext)
  @overload(NoneType)
  def __init__(self, context: Optional[QOpenGLContext]) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLVertexArrayObjectHelper::QOpenGLVertexArrayObjectHelper(
    QOpenGLContext *context)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglvertexarrayobjecthelper.html

    Parameters
    ----------

    context : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QOpenGLVertexArrayObjectHelper::QOpenGLVertexArrayObjectHelper(
    #      QOpenGLContext *context)
    self._noteCreation(
        QOpenGLVertexArrayObjectHelper, lambda: Rituals.callFrom(
            'QtOpenGL',
            'ritual_ZN30QOpenGLVertexArrayObjectHelperC1EP14QOpenGLContext',
            self._addressOf(context),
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

  @overload(QOpenGLContext)
  @overload(NoneType)
  def initializeFromContext(self, context: Optional[QOpenGLContext]) -> None:
    """
    Calls Qt's 'void
    QOpenGLVertexArrayObjectHelper::initializeFromContext(QOpenGLContext
    *context)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglvertexarrayobjecthelper.html

    Parameters
    ----------

    context : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QOpenGLVertexArrayObjectHelper::initializeFromContext(
    #      QOpenGLContext *context)
    self.uglySide.call(
        'ritual_ZN30QOpenGLVertexArrayObjectHelper21initializeFromContextEP'
        '14QOpenGLContext',
        self._addressOf(context),
    )

  @overload(int)
  def glGenVertexArrays(self, n: int) -> int:
    """
    Calls Qt's 'void
    QOpenGLVertexArrayObjectHelper::glGenVertexArrays(GLsizei n, GLuint
    *arrays) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglvertexarrayobjecthelper.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'arrays', in that order.
    """
    #  void QOpenGLVertexArrayObjectHelper::glGenVertexArrays(GLsizei n,
    #      GLuint *arrays) const
    arrays = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZNK30QOpenGLVertexArrayObjectHelper17glGenVertexArraysEiPj',
        n, ctypes.addressof(arrays),
    )
    return arrays.value

  @overload(int, object)
  def glDeleteVertexArrays(self, n: int, arrays: object) -> None:
    """
    Calls Qt's 'void
    QOpenGLVertexArrayObjectHelper::glDeleteVertexArrays(GLsizei n, const
    GLuint *arrays) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglvertexarrayobjecthelper.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    arrays : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QOpenGLVertexArrayObjectHelper::glDeleteVertexArrays(GLsizei n,
    #      const GLuint *arrays) const
    arrays = self._memoryOf(arrays, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZNK30QOpenGLVertexArrayObjectHelper20glDeleteVertexArraysEi'
        'PKj',
        n, arrays[0],
    )

  @overload(int)
  def glBindVertexArray(self, array: int) -> None:
    """
    Calls Qt's 'void QOpenGLVertexArrayObjectHelper::glBindVertexArray(GLuint
    array) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglvertexarrayobjecthelper.html

    Parameters
    ----------

    array : int
      Passed on as it is.
    """
    #  void QOpenGLVertexArrayObjectHelper::glBindVertexArray(GLuint array)
    #      const
    self.uglySide.call(
        'ritual_ZNK30QOpenGLVertexArrayObjectHelper17glBindVertexArrayEj',
        array,
    )
