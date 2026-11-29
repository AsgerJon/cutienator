"""
QOpenGLFunctions_1_4_DeprecatedBackend binding of the Qt C++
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


class QOpenGLFunctions_1_4_DeprecatedBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_1_4_DeprecatedBackend: a plain
  Python object standing in front of one C++
  QOpenGLFunctions_1_4_DeprecatedBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_1_4_DeprecatedBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_1_4_DeprecatedBackend around as a copy, so
  every C++ QOpenGLFunctions_1_4_DeprecatedBackend behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_1_4_DeprecatedBackend that has a
  ritual and that Python can call so far, 1 name in all: 'versionStatus'. It
  can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLFunctions_1_4_DeprecatedBackend::
    ~QOpenGLFunctions_1_4_DeprecatedBackend()': the destructor: Python
    removes its C++ QOpenGLFunctions_1_4_DeprecatedBackend by it, and has no
    other use for it.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QOpenGLFunctions_1_4_DeprecatedBackend.

  What to expect
  --------------

  - The C++ QOpenGLFunctions_1_4_DeprecatedBackend is created at the first
    use, not by 'QOpenGLFunctions_1_4_DeprecatedBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_1_4_DeprecatedBackend back gives a
    copy the ritual made for Python, in a new cute
    QOpenGLFunctions_1_4_DeprecatedBackend.
  - Each name of Qt's QOpenGLFunctions_1_4_DeprecatedBackend that has no cute
    function yet, 'init', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The classes Qt writes inside QOpenGLFunctions_1_4_DeprecatedBackend,
  #  each a class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_1_4_DeprecatedBackend::Functions:
    a plain Python object standing in front of one C++
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions.

    C++ hands a QOpenGLFunctions_1_4_DeprecatedBackend::Functions around as a
    copy, so every C++ QOpenGLFunctions_1_4_DeprecatedBackend::Functions
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_1_4_DeprecatedBackend::Functions
    yet. It can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_1_4_DeprecatedBackend::Functions::~Functions()':
      the destructor: Python removes its C++
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions by it, and has no
      other use for it.
    - Qt's 'reads the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3sv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3s': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLint *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3iv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLint)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3i': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3fv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3f': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3dv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3d': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2sv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLshort, GLshort)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2s': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLint *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2iv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2i': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2fv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat, GLfloat)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2f': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2dv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble, GLdouble)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2d': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLenum, GLsizei, const
      GLvoid *) QOpenGLFunctions_1_4_DeprecatedBackend::Functions::
      SecondaryColorPointer': gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLushort *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3usv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLushort, GLushort, GLushort)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3us':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLuint *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3uiv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3ui':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLubyte *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3ubv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLubyte, GLubyte, GLubyte)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3ub':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLshort *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3sv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLshort, GLshort, GLshort)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3s':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLint *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3iv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLint)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3i':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3fv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3f':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3dv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble, GLdouble, GLdouble)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3d':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLbyte *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3bv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLbyte, GLbyte, GLbyte)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3b':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, const GLvoid *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoordPointer':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLdouble *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoorddv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoordd': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLfloat *)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoordfv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat)
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoordf': gives a
      type Python has no way to take yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_1_4_DeprecatedBackend::Functions is created at
      the first use, not by
      'QOpenGLFunctions_1_4_DeprecatedBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_1_4_DeprecatedBackend::Functions
      back gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_1_4_DeprecatedBackend::Functions'

    #  Qt's '~QOpenGLFunctions_1_4_DeprecatedBackend::Functions()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QOpenGLFunctions_1_4_DeprecatedBackend::Functions behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN38QOpenGLFunctions_1_4_DeprecatedBackend9FunctionsD1Ev')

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
      Gives a new QOpenGLFunctions_1_4_DeprecatedBackend::Functions made by
      Qt's copy constructor: a C++
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions of its own, which
      Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_1_4_DeprecatedBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_1_4_DeprecatedBackend::Functions whole."""
      return QOpenGLFunctions_1_4_DeprecatedBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_1_4_DeprecatedBackend::Functions::Functions()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_1_4_deprecatedbackend-functions.html
      """
      #  QOpenGLFunctions_1_4_DeprecatedBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_1_4_DeprecatedBackend.Functions, lambda: Rituals.call(
              'ritual_ZN38QOpenGLFunctions_1_4_DeprecatedBackend9FunctionsC'
              '1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_1_4_DeprecatedBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_1_4_DeprecatedBackend::Functions::Functions(const
      QOpenGLFunctions_1_4_DeprecatedBackend::Functions &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_1_4_deprecatedbackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_1_4_DeprecatedBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_1_4_DeprecatedBackend::Functions, which stays
        Python's own.
      """
      #  QOpenGLFunctions_1_4_DeprecatedBackend::Functions::Functions(const
      #      QOpenGLFunctions_1_4_DeprecatedBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_1_4_DeprecatedBackend.Functions, lambda: Rituals.call(
              'ritual_ZN38QOpenGLFunctions_1_4_DeprecatedBackend9FunctionsC'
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
    QOpenGLFunctions_1_4_DeprecatedBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_4_deprecatedbackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_1_4_DeprecatedBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.call(
        'ritual_ZN38QOpenGLFunctions_1_4_DeprecatedBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_1_4_DeprecatedBackend'

  #  Qt's '~QOpenGLFunctions_1_4_DeprecatedBackend()'. Naming it makes this a
  #  value class: Python owns every C++
  #  QOpenGLFunctions_1_4_DeprecatedBackend behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN38QOpenGLFunctions_1_4_DeprecatedBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_1_4_DeprecatedBackend:
    """
    Gives a new QOpenGLFunctions_1_4_DeprecatedBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_1_4_DeprecatedBackend of its own,
    which Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_1_4_DeprecatedBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_1_4_DeprecatedBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_1_4_DeprecatedBackend whole."""
    return QOpenGLFunctions_1_4_DeprecatedBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_1_4_DeprecatedBackend) -> None:
    """
    Notes what was given, for Qt's 'QOpenGLFunctions_1_4_DeprecatedBackend::
    QOpenGLFunctions_1_4_DeprecatedBackend(const
    QOpenGLFunctions_1_4_DeprecatedBackend &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_4_deprecatedbackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_1_4_DeprecatedBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_1_4_DeprecatedBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_1_4_DeprecatedBackend::
    #      QOpenGLFunctions_1_4_DeprecatedBackend(const
    #      QOpenGLFunctions_1_4_DeprecatedBackend &other)
    self._noteCreation(
        QOpenGLFunctions_1_4_DeprecatedBackend, lambda: Rituals.call(
            'ritual_ZN38QOpenGLFunctions_1_4_DeprecatedBackendC1ERKS_',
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
    Qt's 'void QOpenGLFunctions_1_4_DeprecatedBackend::init()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: expected '(' for function-style cast or type construction.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_1_4_DeprecatedBackend.init' has no cute function "
        "yet. Qt's 'void QOpenGLFunctions_1_4_DeprecatedBackend::init()': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: expected '(' for function-style "
        "cast or type construction.")
