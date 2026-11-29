"""
QOpenGLFunctions_2_0_DeprecatedBackend binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QOpenGLVersionFunctionsBackend

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QOpenGLFunctions_2_0_DeprecatedBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_2_0_DeprecatedBackend: a plain
  Python object standing in front of one C++
  QOpenGLFunctions_2_0_DeprecatedBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_2_0_DeprecatedBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_2_0_DeprecatedBackend around as a copy, so
  every C++ QOpenGLFunctions_2_0_DeprecatedBackend behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_2_0_DeprecatedBackend that has a
  ritual and that Python can call so far, 1 name in all: 'versionStatus'. It
  can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLFunctions_2_0_DeprecatedBackend::
    ~QOpenGLFunctions_2_0_DeprecatedBackend()': the destructor: Python
    removes its C++ QOpenGLFunctions_2_0_DeprecatedBackend by it, and has no
    other use for it.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QOpenGLFunctions_2_0_DeprecatedBackend.

  What to expect
  --------------

  - The C++ QOpenGLFunctions_2_0_DeprecatedBackend is created at the first
    use, not by 'QOpenGLFunctions_2_0_DeprecatedBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_2_0_DeprecatedBackend back gives a
    copy the ritual made for Python, in a new cute
    QOpenGLFunctions_2_0_DeprecatedBackend.
  - Each name of Qt's QOpenGLFunctions_2_0_DeprecatedBackend that has no cute
    function yet, 'init', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The classes Qt writes inside QOpenGLFunctions_2_0_DeprecatedBackend,
  #  each a class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_2_0_DeprecatedBackend::Functions:
    a plain Python object standing in front of one C++
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions.

    C++ hands a QOpenGLFunctions_2_0_DeprecatedBackend::Functions around as a
    copy, so every C++ QOpenGLFunctions_2_0_DeprecatedBackend::Functions
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_2_0_DeprecatedBackend::Functions
    yet. It can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_2_0_DeprecatedBackend::Functions::~Functions()':
      the destructor: Python removes its C++
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions by it, and has no
      other use for it.
    - Qt's 'reads the data member void (*)(GLuint, const GLushort *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4usv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4uiv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLubyte *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4ubv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4sv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLshort, GLshort, GLshort,
      GLshort)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4s':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLint *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4iv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4fv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat,
      GLfloat)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4f':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4dv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLdouble, GLdouble,
      GLdouble, GLdouble)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4d':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLbyte *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4bv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLushort *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nusv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLuint *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nuiv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLubyte *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nubv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLubyte, GLubyte, GLubyte,
      GLubyte)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nub':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nsv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLint *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Niv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLbyte *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nbv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3sv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLshort, GLshort, GLshort)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3s':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3fv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3f':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3dv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLdouble, GLdouble,
      GLdouble)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3d':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2sv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLshort, GLshort)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2s':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2fv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLfloat, GLfloat)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2f':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2dv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLdouble, GLdouble)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2d':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLshort *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1sv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLshort)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1s':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLfloat *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1fv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLfloat)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1f':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, const GLdouble *)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1dv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLdouble)
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1d':
      gives a type Python has no way to take yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_2_0_DeprecatedBackend::Functions is created at
      the first use, not by
      'QOpenGLFunctions_2_0_DeprecatedBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_2_0_DeprecatedBackend::Functions
      back gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_2_0_DeprecatedBackend::Functions'

    #  Qt's '~QOpenGLFunctions_2_0_DeprecatedBackend::Functions()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QOpenGLFunctions_2_0_DeprecatedBackend::Functions behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN38QOpenGLFunctions_2_0_DeprecatedBackend9FunctionsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
      Gives a new QOpenGLFunctions_2_0_DeprecatedBackend::Functions made by
      Qt's copy constructor: a C++
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions of its own, which
      Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_2_0_DeprecatedBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_2_0_DeprecatedBackend::Functions whole."""
      return QOpenGLFunctions_2_0_DeprecatedBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_2_0_DeprecatedBackend::Functions::Functions()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_2_0_deprecatedbackend-functions.html
      """
      #  QOpenGLFunctions_2_0_DeprecatedBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_2_0_DeprecatedBackend.Functions, lambda: Rituals.call(
              'ritual_ZN38QOpenGLFunctions_2_0_DeprecatedBackend9FunctionsC'
              '1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_2_0_DeprecatedBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_2_0_DeprecatedBackend::Functions::Functions(const
      QOpenGLFunctions_2_0_DeprecatedBackend::Functions &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_2_0_deprecatedbackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_2_0_DeprecatedBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_2_0_DeprecatedBackend::Functions, which stays
        Python's own.
      """
      #  QOpenGLFunctions_2_0_DeprecatedBackend::Functions::Functions(const
      #      QOpenGLFunctions_2_0_DeprecatedBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_2_0_DeprecatedBackend.Functions, lambda: Rituals.call(
              'ritual_ZN38QOpenGLFunctions_2_0_DeprecatedBackend9FunctionsC'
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
    QOpenGLFunctions_2_0_DeprecatedBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_0_deprecatedbackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_2_0_DeprecatedBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.call(
        'ritual_ZN38QOpenGLFunctions_2_0_DeprecatedBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_2_0_DeprecatedBackend'

  #  Qt's '~QOpenGLFunctions_2_0_DeprecatedBackend()'. Naming it makes this a
  #  value class: Python owns every C++
  #  QOpenGLFunctions_2_0_DeprecatedBackend behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN38QOpenGLFunctions_2_0_DeprecatedBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_2_0_DeprecatedBackend:
    """
    Gives a new QOpenGLFunctions_2_0_DeprecatedBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_2_0_DeprecatedBackend of its own,
    which Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_2_0_DeprecatedBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_2_0_DeprecatedBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_2_0_DeprecatedBackend whole."""
    return QOpenGLFunctions_2_0_DeprecatedBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_2_0_DeprecatedBackend) -> None:
    """
    Notes what was given, for Qt's 'QOpenGLFunctions_2_0_DeprecatedBackend::
    QOpenGLFunctions_2_0_DeprecatedBackend(const
    QOpenGLFunctions_2_0_DeprecatedBackend &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_2_0_deprecatedbackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_2_0_DeprecatedBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_2_0_DeprecatedBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_2_0_DeprecatedBackend::
    #      QOpenGLFunctions_2_0_DeprecatedBackend(const
    #      QOpenGLFunctions_2_0_DeprecatedBackend &other)
    self._noteCreation(
        QOpenGLFunctions_2_0_DeprecatedBackend, lambda: Rituals.call(
            'ritual_ZN38QOpenGLFunctions_2_0_DeprecatedBackendC1ERKS_',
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

  @staticmethod
  def init(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_2_0_DeprecatedBackend::init()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: expected '(' for function-style cast or type construction.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_2_0_DeprecatedBackend.init' has no cute function "
        "yet. Qt's 'void QOpenGLFunctions_2_0_DeprecatedBackend::init()': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: expected '(' for function-style "
        "cast or type construction.")
