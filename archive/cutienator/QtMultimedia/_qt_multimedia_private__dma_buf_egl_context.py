"""
QtMultimediaPrivate::DmaBufEglContext binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qdmabuftextureimporter_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QtMultimediaPrivate::DmaBufEglContext to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QOpenGLContext, QRhi
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhi = WAIT['QRhi']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class DmaBufEglContext(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtMultimediaPrivate::DmaBufEglContext: a plain Python
  object standing in front of one C++ QtMultimediaPrivate::DmaBufEglContext.

  C++ hands a QtMultimediaPrivate::DmaBufEglContext around as a copy, so
  every C++ QtMultimediaPrivate::DmaBufEglContext behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtMultimediaPrivate::DmaBufEglContext that has a
  ritual and that Python can call so far, 4 names in all: 'isValid',
  'invalidate', 'glContext', 'eglDisplay'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's
  QtMultimediaPrivate::DmaBufEglContext that Python can read are attributes,
  3 in all: 'm_glContext', 'm_eglDisplay', 'm_valid'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtMultimediaPrivate::DmaBufEglContext::~DmaBufEglContext()': the
    destructor: Python removes its C++ QtMultimediaPrivate::DmaBufEglContext
    by it, and has no other use for it.
  - Qt's 'writes the data member EGLDisplay
    QtMultimediaPrivate::DmaBufEglContext::m_eglDisplay': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QtMultimediaPrivate::DmaBufEglContext is created at the first
    use, not by 'QtMultimediaPrivate::DmaBufEglContext(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMultimediaPrivate::DmaBufEglContext back gives a
    copy the ritual made for Python, in a new cute
    QtMultimediaPrivate::DmaBufEglContext.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMultimediaPrivate::DmaBufEglContext'

  #  Qt's '~QtMultimediaPrivate::DmaBufEglContext()'. Naming it makes this a
  #  value class: Python owns every C++ QtMultimediaPrivate::DmaBufEglContext
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QtMultimediaPrivate16DmaBufEglContextD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtMultimediaPrivate::DmaBufEglContext, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_glContext = Field()
  m_eglDisplay = Field()
  m_valid = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_glContext.GET
  def _getM_glContext(self) -> Optional[QOpenGLContext]:
    """
    Reads Qt's data member 'QOpenGLContext *
    QtMultimediaPrivate::DmaBufEglContext::m_glContext'.
    """
    #  reads the data member QOpenGLContext *
    #      QtMultimediaPrivate::DmaBufEglContext::m_glContext
    address = self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate16DmaBufEglContext11m_glContext',
    )
    from ..QtGui import QOpenGLContext
    return QOpenGLContext._cuteAt(address)

  @m_eglDisplay.GET
  def _getM_eglDisplay(self) -> Optional[int]:
    """
    Reads Qt's data member 'EGLDisplay
    QtMultimediaPrivate::DmaBufEglContext::m_eglDisplay'.
    """
    #  reads the data member EGLDisplay
    #      QtMultimediaPrivate::DmaBufEglContext::m_eglDisplay
    return self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate16DmaBufEglContext12m_eglDisplay',
    )

  @m_valid.GET
  def _getM_valid(self) -> bool:
    """
    Reads Qt's data member 'bool
    QtMultimediaPrivate::DmaBufEglContext::m_valid'.
    """
    #  reads the data member bool
    #      QtMultimediaPrivate::DmaBufEglContext::m_valid
    return self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate16DmaBufEglContext7m_valid',
    )

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QtMultimediaPrivate::DmaBufEglContext::isValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-dmabufeglcontext.html#isValid
    """
    #  bool QtMultimediaPrivate::DmaBufEglContext::isValid() const
    return self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate16DmaBufEglContext7isValidEv',
    )

  def glContext(self) -> Optional[QOpenGLContext]:
    """
    Calls Qt's 'QOpenGLContext
    *QtMultimediaPrivate::DmaBufEglContext::glContext() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-dmabufeglcontext.html

    Returns
    -------

    Optional[QOpenGLContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGLContext *QtMultimediaPrivate::DmaBufEglContext::glContext()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate16DmaBufEglContext9glContextEv',
    )
    from ..QtGui import QOpenGLContext
    return QOpenGLContext._cuteAt(address)

  def eglDisplay(self) -> Optional[int]:
    """
    Calls Qt's 'EGLDisplay
    QtMultimediaPrivate::DmaBufEglContext::eglDisplay() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-dmabufeglcontext.html

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'EGLDisplay', as a number; None when Qt
      gave back no address.
    """
    #  EGLDisplay QtMultimediaPrivate::DmaBufEglContext::eglDisplay() const
    return self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate16DmaBufEglContext10eglDisplayEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_glContext.SET
  def _setM_glContext(self, value: QOpenGLContext) -> None:
    """
    Writes Qt's data member 'QOpenGLContext *
    QtMultimediaPrivate::DmaBufEglContext::m_glContext'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QOpenGLContext
    if not isinstance(value, (QOpenGLContext, NoneType)):
      raise TypeException('m_glContext', value, QOpenGLContext, NoneType)
    #  writes the data member QOpenGLContext *
    #      QtMultimediaPrivate::DmaBufEglContext::m_glContext
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate16DmaBufEglContext11m_glContext',
        self._addressOf(value),
    )

  @m_valid.SET
  def _setM_valid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QtMultimediaPrivate::DmaBufEglContext::m_valid'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_valid', value, bool)
    #  writes the data member bool
    #      QtMultimediaPrivate::DmaBufEglContext::m_valid
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate16DmaBufEglContext7m_valid', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> DmaBufEglContext:
    """
    Gives a new QtMultimediaPrivate::DmaBufEglContext made by Qt's copy
    constructor: a C++ QtMultimediaPrivate::DmaBufEglContext of its own,
    which Python owns, holding what this one holds.
    """
    return DmaBufEglContext(self)

  def __deepcopy__(self, memo: dict) -> DmaBufEglContext:
    """As '__copy__': C++ copies a QtMultimediaPrivate::DmaBufEglContext whole."""
    return DmaBufEglContext(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QRhi)
  @overload(NoneType)
  def __init__(self, rhi: Optional[QRhi]) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::DmaBufEglContext::DmaBufEglContext(QRhi *rhi)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-dmabufeglcontext.html

    Parameters
    ----------

    rhi : Optional[QRhi]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QtMultimediaPrivate::DmaBufEglContext::DmaBufEglContext(QRhi *rhi)
    self._noteCreation(DmaBufEglContext, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN19QtMultimediaPrivate16DmaBufEglContextC1EP4QRhi',
        self._addressOf(rhi),
    ))

  @overload(THIS)
  def __init__(self, other: DmaBufEglContext) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::DmaBufEglContext::DmaBufEglContext(const
    QtMultimediaPrivate::DmaBufEglContext &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-dmabufeglcontext.html

    Parameters
    ----------

    other : DmaBufEglContext
      Passed on as a value: Qt reads the C++
      QtMultimediaPrivate::DmaBufEglContext, which stays Python's own.
    """
    #  QtMultimediaPrivate::DmaBufEglContext::DmaBufEglContext(const
    #      QtMultimediaPrivate::DmaBufEglContext &other)
    self._noteCreation(DmaBufEglContext, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN19QtMultimediaPrivate16DmaBufEglContextC1ERKS0_',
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

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QtMultimediaPrivate::DmaBufEglContext::invalidate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-dmabufeglcontext.html
    """
    #  void QtMultimediaPrivate::DmaBufEglContext::invalidate()
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate16DmaBufEglContext10invalidateEv',
    )
