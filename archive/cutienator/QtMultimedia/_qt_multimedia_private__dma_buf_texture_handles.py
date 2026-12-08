"""
QtMultimediaPrivate::DmaBufTextureHandles binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qdmabuftextureimporter_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QtMultimediaPrivate::DmaBufTextureHandles to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import WAIT
from ..occult import Rituals
from . import QVideoFrameTexturesHandles

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QRhi
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhi = WAIT['QRhi']


class DmaBufTextureHandles(QVideoFrameTexturesHandles):
  """
  The cute side of Qt's QtMultimediaPrivate::DmaBufTextureHandles: a plain
  Python object standing in front of one C++
  QtMultimediaPrivate::DmaBufTextureHandles.

  It is built on the cute 'QVideoFrameTexturesHandles', as Qt's
  QtMultimediaPrivate::DmaBufTextureHandles is built on Qt's
  QVideoFrameTexturesHandles, and has everything that class has.

  C++ hands a QtMultimediaPrivate::DmaBufTextureHandles around as a copy, so
  every C++ QtMultimediaPrivate::DmaBufTextureHandles behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtMultimediaPrivate::DmaBufTextureHandles that has a
  ritual and that Python can call so far, 1 name in all: 'textureHandle'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QtMultimediaPrivate::DmaBufTextureHandles that Python can read are
  attributes, 3 in all: 'm_rhi', 'm_glContext', 'm_nPlanes'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QtMultimediaPrivate::DmaBufTextureHandles::DmaBufTextureHandles(QRhi
    &rhi, QOpenGLContext *glContext, int nPlanes, std::array<GLuint, 4>
    textures, std::shared_ptr<void> parentKeepAlive)': takes a type Python
    has no way to hand over yet.
  - Qt's
    'QtMultimediaPrivate::DmaBufTextureHandles::~DmaBufTextureHandles()': the
    destructor: Python removes its C++
    QtMultimediaPrivate::DmaBufTextureHandles by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QtMultimediaPrivate::DmaBufTextureHandles is created at the first
    use, not by 'QtMultimediaPrivate::DmaBufTextureHandles(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMultimediaPrivate::DmaBufTextureHandles back gives
    a copy the ritual made for Python, in a new cute
    QtMultimediaPrivate::DmaBufTextureHandles.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMultimediaPrivate::DmaBufTextureHandles'

  #  Qt's '~QtMultimediaPrivate::DmaBufTextureHandles()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QtMultimediaPrivate::DmaBufTextureHandles behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN19QtMultimediaPrivate20DmaBufTextureHandlesD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtMultimediaPrivate::DmaBufTextureHandles, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_rhi = Field()
  m_glContext = Field()
  m_nPlanes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rhi.GET
  def _getM_rhi(self) -> Optional[QRhi]:
    """
    Reads Qt's data member 'QRhi &
    QtMultimediaPrivate::DmaBufTextureHandles::m_rhi'.
    """
    #  reads the data member QRhi &
    #      QtMultimediaPrivate::DmaBufTextureHandles::m_rhi
    address = self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate20DmaBufTextureHandles5m_rhi',
    )
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  @m_glContext.GET
  def _getM_glContext(self) -> Optional[QOpenGLContext]:
    """
    Reads Qt's data member 'QOpenGLContext *
    QtMultimediaPrivate::DmaBufTextureHandles::m_glContext'.
    """
    #  reads the data member QOpenGLContext *const
    #      QtMultimediaPrivate::DmaBufTextureHandles::m_glContext
    address = self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate20DmaBufTextureHandles11m_glContex'
        't',
    )
    from ..QtGui import QOpenGLContext
    return QOpenGLContext._cuteAt(address)

  @m_nPlanes.GET
  def _getM_nPlanes(self) -> int:
    """
    Reads Qt's data member 'int
    QtMultimediaPrivate::DmaBufTextureHandles::m_nPlanes'.
    """
    #  reads the data member const int
    #      QtMultimediaPrivate::DmaBufTextureHandles::m_nPlanes
    return self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate20DmaBufTextureHandles9m_nPlanes',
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

  def __copy__(self) -> DmaBufTextureHandles:
    """
    Gives a new QtMultimediaPrivate::DmaBufTextureHandles made by Qt's copy
    constructor: a C++ QtMultimediaPrivate::DmaBufTextureHandles of its own,
    which Python owns, holding what this one holds.
    """
    return DmaBufTextureHandles(self)

  def __deepcopy__(self, memo: dict) -> DmaBufTextureHandles:
    """As '__copy__': C++ copies a QtMultimediaPrivate::DmaBufTextureHandles whole."""
    return DmaBufTextureHandles(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: DmaBufTextureHandles) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::DmaBufTextureHandles::DmaBufTextureHandles(const
    QtMultimediaPrivate::DmaBufTextureHandles &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-dmabuftexturehandles.html

    Parameters
    ----------

    other : DmaBufTextureHandles
      Passed on as a value: Qt reads the C++
      QtMultimediaPrivate::DmaBufTextureHandles, which stays Python's own.
    """
    #  QtMultimediaPrivate::DmaBufTextureHandles::DmaBufTextureHandles(const
    #      QtMultimediaPrivate::DmaBufTextureHandles &other)
    self._noteCreation(DmaBufTextureHandles, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN19QtMultimediaPrivate20DmaBufTextureHandlesC1ERKS0_',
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

  @overload(QRhi, int)
  def textureHandle(self, a0: QRhi, plane: int) -> int:
    """
    Calls Qt's 'quint64
    QtMultimediaPrivate::DmaBufTextureHandles::textureHandle(QRhi &a0, int
    plane)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-dmabuftexturehandles.html

    Parameters
    ----------

    a0 : QRhi
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    plane : int
      Passed on as it is.
    """
    #  quint64 QtMultimediaPrivate::DmaBufTextureHandles::textureHandle(QRhi
    #      &a0, int plane)
    return self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate20DmaBufTextureHandles13textureHandl'
        'eER4QRhii',
        self._addressOf(a0), plane,
    )
