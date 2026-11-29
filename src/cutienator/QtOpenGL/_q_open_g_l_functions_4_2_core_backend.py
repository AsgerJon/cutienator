"""
QOpenGLFunctions_4_2_CoreBackend binding of the Qt C++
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
  and that Python can call so far, 1 name in all: 'versionStatus'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QOpenGLFunctions_4_2_CoreBackend::~QOpenGLFunctions_4_2_CoreBackend()':
    the destructor: Python removes its C++ QOpenGLFunctions_4_2_CoreBackend
    by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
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
  - Each name of Qt's QOpenGLFunctions_4_2_CoreBackend that has no cute
    function yet, 'init', holds a function that raises 'NotImplementedError',
    and its docstring says why.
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
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_4_2_CoreBackend::Functions::~Functions()': the
      destructor: Python removes its C++
      QOpenGLFunctions_4_2_CoreBackend::Functions by it, and has no other use
      for it.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei, GLsizei)
      QOpenGLFunctions_4_2_CoreBackend::Functions::TexStorage3D': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei) QOpenGLFunctions_4_2_CoreBackend::Functions::TexStorage2D':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei)
      QOpenGLFunctions_4_2_CoreBackend::Functions::TexStorage1D': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLbitfield)
      QOpenGLFunctions_4_2_CoreBackend::Functions::MemoryBarrier': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLint, GLboolean,
      GLint, GLenum, GLenum)
      QOpenGLFunctions_4_2_CoreBackend::Functions::BindImageTexture': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLenum, GLint *)
      QOpenGLFunctions_4_2_CoreBackend::Functions::
      GetActiveAtomicCounterBufferiv': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLenum, GLsizei,
      GLint *)
      QOpenGLFunctions_4_2_CoreBackend::Functions::GetInternalformativ':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint, GLuint, GLsizei)
      QOpenGLFunctions_4_2_CoreBackend::Functions::
      DrawTransformFeedbackStreamInstanced': gives a type Python has no way
      to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint, GLsizei)
      QOpenGLFunctions_4_2_CoreBackend::Functions::
      DrawTransformFeedbackInstanced': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, GLenum, const
      void *, GLsizei, GLint, GLuint)
      QOpenGLFunctions_4_2_CoreBackend::Functions::
      DrawElementsInstancedBaseVertexBaseInstance': gives a type Python has
      no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, GLenum, const
      void *, GLsizei, GLuint) QOpenGLFunctions_4_2_CoreBackend::Functions::
      DrawElementsInstancedBaseInstance': gives a type Python has no way to
      take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLint, GLsizei, GLsizei,
      GLuint) QOpenGLFunctions_4_2_CoreBackend::Functions::
      DrawArraysInstancedBaseInstance': gives a type Python has no way to
      take yet.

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
          QOpenGLFunctions_4_2_CoreBackend.Functions, lambda: Rituals.call(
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
          QOpenGLFunctions_4_2_CoreBackend.Functions, lambda: Rituals.call(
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
    return QOpenGLVersionFunctionsBackend.Version(Rituals.call(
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
        QOpenGLFunctions_4_2_CoreBackend, lambda: Rituals.call(
            'ritual_ZN32QOpenGLFunctions_4_2_CoreBackendC1ERKS_',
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
    Qt's 'void QOpenGLFunctions_4_2_CoreBackend::init()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: expected '(' for function-style cast or type construction.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_2_CoreBackend.init' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_4_2_CoreBackend::init()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: expected '(' for function-style cast or type "
        "construction.")
