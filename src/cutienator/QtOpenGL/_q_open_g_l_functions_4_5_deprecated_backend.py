"""
QOpenGLFunctions_4_5_DeprecatedBackend binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
#  lost, save 'init', written by hand on 2026-12-06 and kept by hand; see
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


class QOpenGLFunctions_4_5_DeprecatedBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_4_5_DeprecatedBackend: a plain
  Python object standing in front of one C++
  QOpenGLFunctions_4_5_DeprecatedBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_4_5_DeprecatedBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_4_5_DeprecatedBackend around as a copy, so
  every C++ QOpenGLFunctions_4_5_DeprecatedBackend behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_4_5_DeprecatedBackend that has a
  ritual and that Python can call so far, 2 names in all: 'versionStatus',
  'init'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLFunctions_4_5_DeprecatedBackend::
    ~QOpenGLFunctions_4_5_DeprecatedBackend()': the destructor: Python
    removes its C++ QOpenGLFunctions_4_5_DeprecatedBackend by it, and has no
    other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on
  'QOpenGLFunctions_4_5_DeprecatedBackend.

  What to expect
  --------------

  - The C++ QOpenGLFunctions_4_5_DeprecatedBackend is created at the first
    use, not by 'QOpenGLFunctions_4_5_DeprecatedBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_4_5_DeprecatedBackend back gives a
    copy the ritual made for Python, in a new cute
    QOpenGLFunctions_4_5_DeprecatedBackend.
  - Qt's private 'init', for which Qt's library has no name, is written by
    hand on Qt's code: 'backend.init()' asks the backend's context again for
    the address of each function of OpenGL 4.5's compatibility profile the
    class declares. A backend without a context is refused with
    'RuntimeError'.
  """

  #  The classes Qt writes inside QOpenGLFunctions_4_5_DeprecatedBackend,
  #  each a class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_4_5_DeprecatedBackend::Functions:
    a plain Python object standing in front of one C++
    QOpenGLFunctions_4_5_DeprecatedBackend::Functions.

    C++ hands a QOpenGLFunctions_4_5_DeprecatedBackend::Functions around as a
    copy, so every C++ QOpenGLFunctions_4_5_DeprecatedBackend::Functions
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_4_5_DeprecatedBackend::Functions
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QOpenGLFunctions_4_5_DeprecatedBackend::Functions that
    Python can read are attributes, 12 in all: 'GetnMinmax', 'GetnHistogram',
    'GetnSeparableFilter', 'GetnConvolutionFilter', 'GetnColorTable',
    'GetnPolygonStipple', 'GetnPixelMapusv', 'GetnPixelMapuiv',
    'GetnPixelMapfv', 'GetnMapiv', 'GetnMapfv', 'GetnMapdv'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_4_5_DeprecatedBackend::Functions::~Functions()':
      the destructor: Python removes its C++
      QOpenGLFunctions_4_5_DeprecatedBackend::Functions by it, and has no
      other use for it.
    - Qt's 'writes the data member void (*)(GLenum, GLboolean, GLenum,
      GLenum, GLsizei, GLvoid *)
      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnMinmax': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLboolean, GLenum,
      GLenum, GLsizei, GLvoid *)
      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnHistogram': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum, GLsizei,
      GLvoid *, GLsizei, GLvoid *, GLvoid *)
      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::
      GetnSeparableFilter': a data member of a type Python has no way to hand
      over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum, GLsizei,
      GLvoid *) QOpenGLFunctions_4_5_DeprecatedBackend::Functions::
      GetnConvolutionFilter': a data member of a type Python has no way to
      hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum, GLsizei,
      GLvoid *)
      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnColorTable': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLsizei, GLubyte *)
      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnPolygonStipple':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLushort *)
      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnPixelMapusv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLuint *)
      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnPixelMapuiv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLfloat *)
      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnPixelMapfv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLsizei, GLint *)
      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnMapiv': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLsizei, GLfloat
      *) QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnMapfv': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member void (*)(GLenum, GLenum, GLsizei, GLdouble
      *) QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnMapdv': a
      data member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_4_5_DeprecatedBackend::Functions is created at
      the first use, not by
      'QOpenGLFunctions_4_5_DeprecatedBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_4_5_DeprecatedBackend::Functions
      back gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_4_5_DeprecatedBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_4_5_DeprecatedBackend::Functions'

    #  Qt's '~QOpenGLFunctions_4_5_DeprecatedBackend::Functions()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QOpenGLFunctions_4_5_DeprecatedBackend::Functions behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN38QOpenGLFunctions_4_5_DeprecatedBackend9FunctionsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QOpenGLFunctions_4_5_DeprecatedBackend::Functions, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    GetnMinmax = Field()
    GetnHistogram = Field()
    GetnSeparableFilter = Field()
    GetnConvolutionFilter = Field()
    GetnColorTable = Field()
    GetnPolygonStipple = Field()
    GetnPixelMapusv = Field()
    GetnPixelMapuiv = Field()
    GetnPixelMapfv = Field()
    GetnMapiv = Field()
    GetnMapfv = Field()
    GetnMapdv = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @GetnMinmax.GET
    def _getGetnMinmax(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLboolean, GLenum, GLenum,
      GLsizei, GLvoid *)
      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnMinmax'.
      """
      #  reads the data member void (*)(GLenum, GLboolean, GLenum, GLenum,
      #      GLsizei, GLvoid *)
      #      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnMinmax
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions10G'
          'etnMinmax',
      )

    @GetnHistogram.GET
    def _getGetnHistogram(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLboolean, GLenum, GLenum,
      GLsizei, GLvoid *)
      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnHistogram'.
      """
      #  reads the data member void (*)(GLenum, GLboolean, GLenum, GLenum,
      #      GLsizei, GLvoid *)
      #      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnHistogram
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions13G'
          'etnHistogram',
      )

    @GetnSeparableFilter.GET
    def _getGetnSeparableFilter(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum, GLsizei,
      GLvoid *, GLsizei, GLvoid *, GLvoid *)
      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnSeparableFilter'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLenum, GLsizei,
      #      GLvoid *, GLsizei, GLvoid *, GLvoid *)
      #      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::
      #      GetnSeparableFilter
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions19G'
          'etnSeparableFilter',
      )

    @GetnConvolutionFilter.GET
    def _getGetnConvolutionFilter(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum, GLsizei,
      GLvoid *)
      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnConvolutionFilter'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLenum, GLsizei,
      #      GLvoid *) QOpenGLFunctions_4_5_DeprecatedBackend::Functions::
      #      GetnConvolutionFilter
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions21G'
          'etnConvolutionFilter',
      )

    @GetnColorTable.GET
    def _getGetnColorTable(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum, GLsizei,
      GLvoid *)
      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnColorTable'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLenum, GLsizei,
      #      GLvoid *) QOpenGLFunctions_4_5_DeprecatedBackend::Functions::
      #      GetnColorTable
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions14G'
          'etnColorTable',
      )

    @GetnPolygonStipple.GET
    def _getGetnPolygonStipple(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLsizei, GLubyte *)
      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnPolygonStipple'.
      """
      #  reads the data member void (*)(GLsizei, GLubyte *)
      #      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::
      #      GetnPolygonStipple
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions18G'
          'etnPolygonStipple',
      )

    @GetnPixelMapusv.GET
    def _getGetnPixelMapusv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLushort *)
      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnPixelMapusv'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLushort *)
      #      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::
      #      GetnPixelMapusv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions15G'
          'etnPixelMapusv',
      )

    @GetnPixelMapuiv.GET
    def _getGetnPixelMapuiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLuint *)
      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnPixelMapuiv'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLuint *)
      #      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::
      #      GetnPixelMapuiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions15G'
          'etnPixelMapuiv',
      )

    @GetnPixelMapfv.GET
    def _getGetnPixelMapfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLsizei, GLfloat *)
      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnPixelMapfv'.
      """
      #  reads the data member void (*)(GLenum, GLsizei, GLfloat *)
      #      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::
      #      GetnPixelMapfv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions14G'
          'etnPixelMapfv',
      )

    @GetnMapiv.GET
    def _getGetnMapiv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLsizei, GLint *)
      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnMapiv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLsizei, GLint *)
      #      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnMapiv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions9Ge'
          'tnMapiv',
      )

    @GetnMapfv.GET
    def _getGetnMapfv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLsizei, GLfloat *)
      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnMapfv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLsizei, GLfloat *)
      #      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnMapfv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions9Ge'
          'tnMapfv',
      )

    @GetnMapdv.GET
    def _getGetnMapdv(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(GLenum, GLenum, GLsizei, GLdouble *)
      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnMapdv'.
      """
      #  reads the data member void (*)(GLenum, GLenum, GLsizei, GLdouble *)
      #      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnMapdv
      return self.uglySide.call(
          'ritual_get_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions9Ge'
          'tnMapdv',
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
      Gives a new QOpenGLFunctions_4_5_DeprecatedBackend::Functions made by
      Qt's copy constructor: a C++
      QOpenGLFunctions_4_5_DeprecatedBackend::Functions of its own, which
      Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_4_5_DeprecatedBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_4_5_DeprecatedBackend::Functions whole."""
      return QOpenGLFunctions_4_5_DeprecatedBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_4_5_DeprecatedBackend::Functions::Functions()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_4_5_deprecatedbackend-functions.html
      """
      #  QOpenGLFunctions_4_5_DeprecatedBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_4_5_DeprecatedBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN38QOpenGLFunctions_4_5_DeprecatedBackend9FunctionsC'
              '1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_4_5_DeprecatedBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_4_5_DeprecatedBackend::Functions::Functions(const
      QOpenGLFunctions_4_5_DeprecatedBackend::Functions &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_4_5_deprecatedbackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_4_5_DeprecatedBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_4_5_DeprecatedBackend::Functions, which stays
        Python's own.
      """
      #  QOpenGLFunctions_4_5_DeprecatedBackend::Functions::Functions(const
      #      QOpenGLFunctions_4_5_DeprecatedBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_4_5_DeprecatedBackend.Functions,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN38QOpenGLFunctions_4_5_DeprecatedBackend9FunctionsC'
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
    QOpenGLFunctions_4_5_DeprecatedBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_deprecatedbackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_4_5_DeprecatedBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN38QOpenGLFunctions_4_5_DeprecatedBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_4_5_DeprecatedBackend'

  #  Qt's '~QOpenGLFunctions_4_5_DeprecatedBackend()'. Naming it makes this a
  #  value class: Python owns every C++
  #  QOpenGLFunctions_4_5_DeprecatedBackend behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN38QOpenGLFunctions_4_5_DeprecatedBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_4_5_DeprecatedBackend:
    """
    Gives a new QOpenGLFunctions_4_5_DeprecatedBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_4_5_DeprecatedBackend of its own,
    which Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_4_5_DeprecatedBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_4_5_DeprecatedBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_4_5_DeprecatedBackend whole."""
    return QOpenGLFunctions_4_5_DeprecatedBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_4_5_DeprecatedBackend) -> None:
    """
    Notes what was given, for Qt's 'QOpenGLFunctions_4_5_DeprecatedBackend::
    QOpenGLFunctions_4_5_DeprecatedBackend(const
    QOpenGLFunctions_4_5_DeprecatedBackend &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_deprecatedbackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_4_5_DeprecatedBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_4_5_DeprecatedBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_4_5_DeprecatedBackend::
    #      QOpenGLFunctions_4_5_DeprecatedBackend(const
    #      QOpenGLFunctions_4_5_DeprecatedBackend &other)
    self._noteCreation(
        QOpenGLFunctions_4_5_DeprecatedBackend, lambda: Rituals.callFrom(
            'QtOpenGL',
            'ritual_ZN38QOpenGLFunctions_4_5_DeprecatedBackendC1ERKS_',
            self._valueOf(other),
        ))

  def init(self) -> None:
    """
    Asks the backend's context, by name, for the address of each function
    of OpenGL 4.5's compatibility profile the class declares, and keeps
    them in the backend, as Qt's private 'void
    QOpenGLFunctions_4_5_DeprecatedBackend::init()' does, which Qt's
    constructor calls. Written by hand on Qt's code, by the ritual
    'ritual_cute_functions_4_5_deprecated_backend_init': Qt's library has
    no name for it. A function the context has no address for (one the
    driver lacks, or any, where the context is not created) is kept as
    null, as in Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_5_deprecatedbackend.html

    Raises
    ------

    RuntimeError
      The backend has no context ('context' is None): Qt would read
      through a null address. Nothing reaches the context.
    """
    #  void QOpenGLFunctions_4_5_DeprecatedBackend::init()
    asked = self.uglySide.call(
        'ritual_cute_functions_4_5_deprecated_backend_init')
    if not asked:
      infoSpec = """The QOpenGLFunctions_4_5_DeprecatedBackend has no
      context to ask for the addresses of its functions: 'context' is
      None."""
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
