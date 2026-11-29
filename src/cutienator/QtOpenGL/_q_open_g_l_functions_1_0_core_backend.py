"""
QOpenGLFunctions_1_0_CoreBackend binding of the Qt C++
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


class QOpenGLFunctions_1_0_CoreBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_1_0_CoreBackend: a plain Python
  object standing in front of one C++ QOpenGLFunctions_1_0_CoreBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_1_0_CoreBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_1_0_CoreBackend around as a copy, so every C++
  QOpenGLFunctions_1_0_CoreBackend behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_1_0_CoreBackend that has a ritual
  and that Python can call so far, 1 name in all: 'versionStatus'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QOpenGLFunctions_1_0_CoreBackend::~QOpenGLFunctions_1_0_CoreBackend()':
    the destructor: Python removes its C++ QOpenGLFunctions_1_0_CoreBackend
    by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QOpenGLFunctions_1_0_CoreBackend.

  What to expect
  --------------

  - The C++ QOpenGLFunctions_1_0_CoreBackend is created at the first use, not
    by 'QOpenGLFunctions_1_0_CoreBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_1_0_CoreBackend back gives a copy
    the ritual made for Python, in a new cute
    QOpenGLFunctions_1_0_CoreBackend.
  - Each name of Qt's QOpenGLFunctions_1_0_CoreBackend that has no cute
    function yet, 'init', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The classes Qt writes inside QOpenGLFunctions_1_0_CoreBackend, each a
  #  class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_1_0_CoreBackend::Functions: a
    plain Python object standing in front of one C++
    QOpenGLFunctions_1_0_CoreBackend::Functions.

    C++ hands a QOpenGLFunctions_1_0_CoreBackend::Functions around as a copy,
    so every C++ QOpenGLFunctions_1_0_CoreBackend::Functions behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_1_0_CoreBackend::Functions yet. It
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_1_0_CoreBackend::Functions::~Functions()': the
      destructor: Python removes its C++
      QOpenGLFunctions_1_0_CoreBackend::Functions by it, and has no other use
      for it.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctions_1_0_CoreBackend::Functions::Viewport': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble, GLdouble)
      QOpenGLFunctions_1_0_CoreBackend::Functions::DepthRange': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member GLboolean (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::IsEnabled': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLenum, GLint *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexLevelParameteriv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLenum, GLfloat *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexLevelParameterfv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexParameteriv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLfloat *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexParameterfv': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLenum, GLenum,
      GLvoid *) QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexImage':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member const GLubyte *(*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetString': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetIntegerv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLfloat *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetFloatv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member GLenum (*)()
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetError': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLdouble *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetDoublev': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLboolean *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::GetBooleanv': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLsizei, GLsizei,
      GLenum, GLenum, GLvoid *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::ReadPixels': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::ReadBuffer': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint)
      QOpenGLFunctions_1_0_CoreBackend::Functions::PixelStorei': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLfloat)
      QOpenGLFunctions_1_0_CoreBackend::Functions::PixelStoref': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::DepthFunc': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::StencilOp': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLuint)
      QOpenGLFunctions_1_0_CoreBackend::Functions::StencilFunc': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::LogicOp': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::BlendFunc': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)()
      QOpenGLFunctions_1_0_CoreBackend::Functions::Flush': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)()
      QOpenGLFunctions_1_0_CoreBackend::Functions::Finish': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::Enable': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::Disable': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLboolean)
      QOpenGLFunctions_1_0_CoreBackend::Functions::DepthMask': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLboolean, GLboolean, GLboolean,
      GLboolean) QOpenGLFunctions_1_0_CoreBackend::Functions::ColorMask':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctions_1_0_CoreBackend::Functions::StencilMask': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLdouble)
      QOpenGLFunctions_1_0_CoreBackend::Functions::ClearDepth': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint)
      QOpenGLFunctions_1_0_CoreBackend::Functions::ClearStencil': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat, GLfloat, GLfloat,
      GLfloat) QOpenGLFunctions_1_0_CoreBackend::Functions::ClearColor':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLbitfield)
      QOpenGLFunctions_1_0_CoreBackend::Functions::Clear': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::DrawBuffer': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLint, GLsizei,
      GLsizei, GLint, GLenum, GLenum, const GLvoid *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::TexImage2D': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLint, GLsizei,
      GLint, GLenum, GLenum, const GLvoid *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::TexImage1D': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, const GLint *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::TexParameteriv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint)
      QOpenGLFunctions_1_0_CoreBackend::Functions::TexParameteri': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, const GLfloat *)
      QOpenGLFunctions_1_0_CoreBackend::Functions::TexParameterfv': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLfloat)
      QOpenGLFunctions_1_0_CoreBackend::Functions::TexParameterf': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctions_1_0_CoreBackend::Functions::Scissor': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::PolygonMode': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat)
      QOpenGLFunctions_1_0_CoreBackend::Functions::PointSize': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLfloat)
      QOpenGLFunctions_1_0_CoreBackend::Functions::LineWidth': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::Hint': gives a type Python
      has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::FrontFace': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum)
      QOpenGLFunctions_1_0_CoreBackend::Functions::CullFace': gives a type
      Python has no way to take yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_1_0_CoreBackend::Functions is created at the
      first use, not by 'QOpenGLFunctions_1_0_CoreBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_1_0_CoreBackend::Functions back
      gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_1_0_CoreBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_1_0_CoreBackend::Functions'

    #  Qt's '~QOpenGLFunctions_1_0_CoreBackend::Functions()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QOpenGLFunctions_1_0_CoreBackend::Functions behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN32QOpenGLFunctions_1_0_CoreBackend9FunctionsD1Ev')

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
      Gives a new QOpenGLFunctions_1_0_CoreBackend::Functions made by Qt's
      copy constructor: a C++ QOpenGLFunctions_1_0_CoreBackend::Functions of
      its own, which Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_1_0_CoreBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_1_0_CoreBackend::Functions whole."""
      return QOpenGLFunctions_1_0_CoreBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_1_0_CoreBackend::Functions::Functions()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_1_0_corebackend-functions.html
      """
      #  QOpenGLFunctions_1_0_CoreBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_1_0_CoreBackend.Functions, lambda: Rituals.call(
              'ritual_ZN32QOpenGLFunctions_1_0_CoreBackend9FunctionsC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_1_0_CoreBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_1_0_CoreBackend::Functions::Functions(const
      QOpenGLFunctions_1_0_CoreBackend::Functions &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_1_0_corebackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_1_0_CoreBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_1_0_CoreBackend::Functions, which stays Python's
        own.
      """
      #  QOpenGLFunctions_1_0_CoreBackend::Functions::Functions(const
      #      QOpenGLFunctions_1_0_CoreBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_1_0_CoreBackend.Functions, lambda: Rituals.call(
              'ritual_ZN32QOpenGLFunctions_1_0_CoreBackend9FunctionsC1ERKS0'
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
    Calls Qt's 'Version QOpenGLFunctions_1_0_CoreBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_0_corebackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_1_0_CoreBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.call(
        'ritual_ZN32QOpenGLFunctions_1_0_CoreBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_1_0_CoreBackend'

  #  Qt's '~QOpenGLFunctions_1_0_CoreBackend()'. Naming it makes this a value
  #  class: Python owns every C++ QOpenGLFunctions_1_0_CoreBackend behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QOpenGLFunctions_1_0_CoreBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_1_0_CoreBackend:
    """
    Gives a new QOpenGLFunctions_1_0_CoreBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_1_0_CoreBackend of its own, which
    Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_1_0_CoreBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_1_0_CoreBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_1_0_CoreBackend whole."""
    return QOpenGLFunctions_1_0_CoreBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_1_0_CoreBackend) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLFunctions_1_0_CoreBackend::QOpenGLFunctions_1_0_CoreBackend(const
    QOpenGLFunctions_1_0_CoreBackend &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_0_corebackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_1_0_CoreBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_1_0_CoreBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_1_0_CoreBackend::
    #      QOpenGLFunctions_1_0_CoreBackend(const
    #      QOpenGLFunctions_1_0_CoreBackend &other)
    self._noteCreation(
        QOpenGLFunctions_1_0_CoreBackend, lambda: Rituals.call(
            'ritual_ZN32QOpenGLFunctions_1_0_CoreBackendC1ERKS_',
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
    Qt's 'void QOpenGLFunctions_1_0_CoreBackend::init()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: expected '(' for function-style cast or type construction.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_1_0_CoreBackend.init' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_1_0_CoreBackend::init()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: expected '(' for function-style cast or type "
        "construction.")
