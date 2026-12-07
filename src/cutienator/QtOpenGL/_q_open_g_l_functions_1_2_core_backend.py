"""
QOpenGLFunctions_1_2_CoreBackend binding of the Qt C++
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


class QOpenGLFunctions_1_2_CoreBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_1_2_CoreBackend: a plain Python
  object standing in front of one C++ QOpenGLFunctions_1_2_CoreBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_1_2_CoreBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_1_2_CoreBackend around as a copy, so every C++
  QOpenGLFunctions_1_2_CoreBackend behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_1_2_CoreBackend that has a ritual
  and that Python can call so far, 2 names in all: 'versionStatus', 'init'.
  It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QOpenGLFunctions_1_2_CoreBackend::~QOpenGLFunctions_1_2_CoreBackend()':
    the destructor: Python removes its C++ QOpenGLFunctions_1_2_CoreBackend
    by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on
  'QOpenGLFunctions_1_2_CoreBackend::init()', which Qt's library has no name
  for (the constructor from a QOpenGLContext, whose lines in Qt's header
  call it).

  What to expect
  --------------

  - The C++ QOpenGLFunctions_1_2_CoreBackend is created at the first use, not
    by 'QOpenGLFunctions_1_2_CoreBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_1_2_CoreBackend back gives a copy
    the ritual made for Python, in a new cute
    QOpenGLFunctions_1_2_CoreBackend.
  - Qt's 'init', which Qt's library has no name for, is written by hand, on
    a hand ritual copying Qt's lines: 'backend.init()' asks the context of
    the backend for its functions of OpenGL again, and raises 'RuntimeError'
    where the backend has no context.
  """

  #  The classes Qt writes inside QOpenGLFunctions_1_2_CoreBackend, each a
  #  class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_1_2_CoreBackend::Functions: a
    plain Python object standing in front of one C++
    QOpenGLFunctions_1_2_CoreBackend::Functions.

    C++ hands a QOpenGLFunctions_1_2_CoreBackend::Functions around as a copy,
    so every C++ QOpenGLFunctions_1_2_CoreBackend::Functions behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_1_2_CoreBackend::Functions yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QOpenGLFunctions_1_2_CoreBackend::Functions that Python can read are
    attributes, 6 in all: 'CopyTexSubImage3D', 'TexSubImage3D', 'TexImage3D',
    'DrawRangeElements', 'BlendEquation', 'BlendColor'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_1_2_CoreBackend::Functions::~Functions()': the
      destructor: Python removes its C++
      QOpenGLFunctions_1_2_CoreBackend::Functions by it, and has no other use
      for it.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLint,
      GLint, GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctions_1_2_CoreBackend::Functions::CopyTexSubImage3D': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLint,
      GLint, GLsizei, GLsizei, GLsizei, GLenum, GLenum, const GLvoid *)
      QOpenGLFunctions_1_2_CoreBackend::Functions::TexSubImage3D': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLsizei,
      GLsizei, GLsizei, GLint, GLenum, GLenum, const GLvoid *)
      QOpenGLFunctions_1_2_CoreBackend::Functions::TexImage3D': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLuint, GLuint, GLsizei,
      GLenum, const GLvoid *)
      QOpenGLFunctions_1_2_CoreBackend::Functions::DrawRangeElements': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum)
      QOpenGLFunctions_1_2_CoreBackend::Functions::BlendEquation': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLfloat, GLfloat, GLfloat,
      GLfloat) QOpenGLFunctions_1_2_CoreBackend::Functions::BlendColor': a
      data member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_1_2_CoreBackend::Functions is created at the
      first use, not by 'QOpenGLFunctions_1_2_CoreBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_1_2_CoreBackend::Functions back
      gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_1_2_CoreBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_1_2_CoreBackend::Functions'

    #  Qt's '~QOpenGLFunctions_1_2_CoreBackend::Functions()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QOpenGLFunctions_1_2_CoreBackend::Functions behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN32QOpenGLFunctions_1_2_CoreBackend9FunctionsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QOpenGLFunctions_1_2_CoreBackend::Functions,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    CopyTexSubImage3D = Field()
    TexSubImage3D = Field()
    TexImage3D = Field()
    DrawRangeElements = Field()
    BlendEquation = Field()
    BlendColor = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @CopyTexSubImage3D.GET
    def _getCopyTexSubImage3D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLint, GLint,
      GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctions_1_2_CoreBackend::Functions::CopyTexSubImage3D'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
      #      GLint, GLint, GLsizei, GLsizei)
      #      QOpenGLFunctions_1_2_CoreBackend::Functions::CopyTexSubImage3D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_2_CoreBackend9Functions17CopyTex'
          'SubImage3D',
      )

    @TexSubImage3D.GET
    def _getTexSubImage3D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLint, GLint,
      GLsizei, GLsizei, GLsizei, GLenum, GLenum, const GLvoid *)
      QOpenGLFunctions_1_2_CoreBackend::Functions::TexSubImage3D'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
      #      GLsizei, GLsizei, GLsizei, GLenum, GLenum, const GLvoid *)
      #      QOpenGLFunctions_1_2_CoreBackend::Functions::TexSubImage3D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_2_CoreBackend9Functions13TexSubI'
          'mage3D',
      )

    @TexImage3D.GET
    def _getTexImage3D(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLsizei,
      GLsizei, GLsizei, GLint, GLenum, GLenum, const GLvoid *)
      QOpenGLFunctions_1_2_CoreBackend::Functions::TexImage3D'.
      """
      #  reads the data member void (*)(GLenum, GLint, GLint, GLsizei,
      #      GLsizei, GLsizei, GLint, GLenum, GLenum, const GLvoid *)
      #      QOpenGLFunctions_1_2_CoreBackend::Functions::TexImage3D
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_2_CoreBackend9Functions10TexImag'
          'e3D',
      )

    @DrawRangeElements.GET
    def _getDrawRangeElements(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLuint, GLuint, GLsizei,
      GLenum, const GLvoid *)
      QOpenGLFunctions_1_2_CoreBackend::Functions::DrawRangeElements'.
      """
      #  reads the data member void (*)(GLenum, GLuint, GLuint, GLsizei,
      #      GLenum, const GLvoid *)
      #      QOpenGLFunctions_1_2_CoreBackend::Functions::DrawRangeElements
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_2_CoreBackend9Functions17DrawRan'
          'geElements',
      )

    @BlendEquation.GET
    def _getBlendEquation(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum)
      QOpenGLFunctions_1_2_CoreBackend::Functions::BlendEquation'.
      """
      #  reads the data member void (*)(GLenum)
      #      QOpenGLFunctions_1_2_CoreBackend::Functions::BlendEquation
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_2_CoreBackend9Functions13BlendEq'
          'uation',
      )

    @BlendColor.GET
    def _getBlendColor(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
      QOpenGLFunctions_1_2_CoreBackend::Functions::BlendColor'.
      """
      #  reads the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
      #      QOpenGLFunctions_1_2_CoreBackend::Functions::BlendColor
      return self.uglySide.call(
          'ritual_get_32QOpenGLFunctions_1_2_CoreBackend9Functions10BlendCo'
          'lor',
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
      Gives a new QOpenGLFunctions_1_2_CoreBackend::Functions made by Qt's
      copy constructor: a C++ QOpenGLFunctions_1_2_CoreBackend::Functions of
      its own, which Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_1_2_CoreBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_1_2_CoreBackend::Functions whole."""
      return QOpenGLFunctions_1_2_CoreBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_1_2_CoreBackend::Functions::Functions()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_1_2_corebackend-functions.html
      """
      #  QOpenGLFunctions_1_2_CoreBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_1_2_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN32QOpenGLFunctions_1_2_CoreBackend9FunctionsC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_1_2_CoreBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_1_2_CoreBackend::Functions::Functions(const
      QOpenGLFunctions_1_2_CoreBackend::Functions &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_1_2_corebackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_1_2_CoreBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_1_2_CoreBackend::Functions, which stays Python's
        own.
      """
      #  QOpenGLFunctions_1_2_CoreBackend::Functions::Functions(const
      #      QOpenGLFunctions_1_2_CoreBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_1_2_CoreBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN32QOpenGLFunctions_1_2_CoreBackend9FunctionsC1ERKS0'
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
    Calls Qt's 'Version QOpenGLFunctions_1_2_CoreBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_2_corebackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_1_2_CoreBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN32QOpenGLFunctions_1_2_CoreBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_1_2_CoreBackend'

  #  Qt's '~QOpenGLFunctions_1_2_CoreBackend()'. Naming it makes this a value
  #  class: Python owns every C++ QOpenGLFunctions_1_2_CoreBackend behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QOpenGLFunctions_1_2_CoreBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_1_2_CoreBackend:
    """
    Gives a new QOpenGLFunctions_1_2_CoreBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_1_2_CoreBackend of its own, which
    Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_1_2_CoreBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_1_2_CoreBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_1_2_CoreBackend whole."""
    return QOpenGLFunctions_1_2_CoreBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_1_2_CoreBackend) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLFunctions_1_2_CoreBackend::QOpenGLFunctions_1_2_CoreBackend(const
    QOpenGLFunctions_1_2_CoreBackend &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_2_corebackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_1_2_CoreBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_1_2_CoreBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_1_2_CoreBackend::
    #      QOpenGLFunctions_1_2_CoreBackend(const
    #      QOpenGLFunctions_1_2_CoreBackend &other)
    self._noteCreation(
        QOpenGLFunctions_1_2_CoreBackend, lambda: Rituals.callFrom(
            'QtOpenGL', 'ritual_ZN32QOpenGLFunctions_1_2_CoreBackendC1ERKS_',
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
    Calls Qt's 'void QOpenGLFunctions_1_2_CoreBackend::init()': asks the
    context of the backend for the address of each function of OpenGL 1.2 the
    backend holds by its name, and keeps it in the backend, as Qt's
    constructor does. Written by hand, on the hand ritual
    'ritual_cute_functions_1_2_core_backend_init', a copy of Qt's lines: Qt's
    library has no name for the function.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_1_2_corebackend.html

    Raises
    ------

    RuntimeError
      The backend has no context: Qt would read through a null address.
    """
    #  void QOpenGLFunctions_1_2_CoreBackend::init()
    ritual = 'ritual_cute_functions_1_2_core_backend_init'
    if not self.uglySide.call(ritual):
      infoSpec = """The backend has no context, which
      QOpenGLFunctions_1_2_CoreBackend.init asks for the functions of
      OpenGL."""
      raise RuntimeError(' '.join(infoSpec.split()))
