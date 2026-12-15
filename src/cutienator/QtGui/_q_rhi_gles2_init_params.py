"""
QRhiGles2InitParams binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiGles2InitParams in
#  'rhi/qrhi_platform.h', a folder of headers ClassGenerator writes no class
#  file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QOffscreenSurface, QOpenGLContext, QRhiInitParams, QSurface
from . import QSurfaceFormat, QWindow

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional, Tuple


class QRhiGles2InitParams(QRhiInitParams):
  """
  The cute side of Qt's QRhiGles2InitParams: what a program makes a QRhi
  with that draws by OpenGL, or by OpenGL ES:

    params = QRhiGles2InitParams()
    params.fallbackSurface = QRhiGles2InitParams.newFallbackSurface()
    rhi = QRhi.create(QRhi.Implementation.OpenGLES2, params)

  'rhi' is None where the computer has no OpenGL. It is built on the cute
  'QRhiInitParams', as Qt's is on Qt's.

  A struct of C++ with data members, which a program makes. C++ hands one
  around as a copy, so every C++ object behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  The data members of Qt's struct are attributes, 4 in all, named here with
  what each holds in one just made: 'format' (the format
  'QSurfaceFormat.defaultFormat()' gives), 'fallbackSurface' (None),
  'window' (None) and 'shareContext' (None); see the section 'NAMESPACE'.
  The static 'newFallbackSurface' is here too. It can be made from Python,
  in 2 ways; see '__init__'.

  What each is for
  ----------------

  - 'fallbackSurface' has to be there: OpenGL draws onto a surface always,
    and this one is used where no window is. 'newFallbackSurface()' makes
    one. 'QRhi.create' raises ValueError without it.
  - 'window' is the window the QRhi will draw into, where there is one. Qt
    recommends naming it on a computer with several screens or graphics
    cards. Its surface type has to be 'QSurface.SurfaceType.OpenGLSurface'.
  - 'format' says what is asked of OpenGL. A program that tests depths or
    stencils asks for it in the format of the surface and of the window
    too: 'params.format.setDepthBufferSize(24)'.
  - 'shareContext' is an OpenGL context of the program whose textures and
    buffers the QRhi may use.

  What to expect
  --------------

  - The objects set here are held by this object, and by a QRhi made with
    it until that QRhi is gone, so the program need not hold them.
  - Qt reads the parameters as the QRhi is made and never again: they may
    change or go after that.
  - 'format' stands for the member itself: a change made through it changes
    this object. Anything but what a member holds is refused with
    'TypeException', and never reaches C++.
  - A surface has to be made on the main thread, as a window has, also for
    a QRhi of another thread.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload()
  @overload(QSurfaceFormat)
  def newFallbackSurface(
      format: Optional[QSurfaceFormat] = None,
  ) -> QOffscreenSurface:
    """
    Calls Qt's 'static QOffscreenSurface
    *QRhiGles2InitParams::newFallbackSurface(const QSurfaceFormat
    &format)': makes a surface no one sees, for 'fallbackSurface'. To be
    called on the main thread.

    Parameters
    ----------

    format : QSurfaceFormat
      Passed on as a value: Qt reads the C++ QSurfaceFormat, which stays
      Python's own. May be left out, as in Qt: it is then what
      'QSurfaceFormat.defaultFormat()' gives.

    Returns
    -------

    QOffscreenSurface
      A new cute QOffscreenSurface around the surface Qt made, which is the
      program's: Qt removes it once nothing holds its cute object.
    """
    #  static QOffscreenSurface *QRhiGles2InitParams::newFallbackSurface(
    #      const QSurfaceFormat &format)
    if format is None:
      format = QSurfaceFormat.defaultFormat()
    address = Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_gles2_init_params_new_fallback_surface',
        QRhiGles2InitParams._valueOf(format))
    return QOffscreenSurface._cuteTaken(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiGles2InitParams'

  #  The destructor the compiler writes for the struct. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_gles2_init_params_drop'

  #  Fallback Variables

  #  Private Variables
  #  The cute objects whose addresses the C++ object holds. Nothing but the
  #  setters below writes those, so each is what its member names.
  __kept_surface__: Optional[QSurface] = None
  __kept_window__: Optional[QWindow] = None
  __kept_context__: Optional[QOpenGLContext] = None

  #  Public Variables
  #  The data members of the struct, each read and written where the C++
  #  object is.
  format = Field()
  fallbackSurface = Field()
  window = Field()
  shareContext = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @format.GET
  def _getFormat(self) -> QSurfaceFormat:
    """
    Reads Qt's data member 'QSurfaceFormat QRhiGles2InitParams::format' in
    place: what is asked of OpenGL. What it gives stands for the member
    itself, and a change made through it changes this object. It keeps
    this object alive while it is held.
    """
    #  reads the data member QSurfaceFormat QRhiGles2InitParams::format
    address = self.uglySide.call('ritual_cute_rhi_gles2_init_params_format')
    return QSurfaceFormat._cuteInside(address, self)

  @fallbackSurface.GET
  def _getFallbackSurface(self) -> Optional[QSurface]:
    """
    Reads Qt's data member 'QSurface
    *QRhiGles2InitParams::fallbackSurface': the surface OpenGL draws onto
    where no window is. Gives the cute object that was set, or None.
    """
    #  reads the data member QSurface *QRhiGles2InitParams::fallbackSurface
    address = self.uglySide.call(
        'ritual_cute_rhi_gles2_init_params_fallback_surface')
    return None if address is None else self.__kept_surface__

  @window.GET
  def _getWindow(self) -> Optional[QWindow]:
    """
    Reads Qt's data member 'QWindow *QRhiGles2InitParams::window': the
    window the QRhi will draw into. Gives the cute object that was set, or
    None.
    """
    #  reads the data member QWindow *QRhiGles2InitParams::window
    address = self.uglySide.call('ritual_cute_rhi_gles2_init_params_window')
    return None if address is None else self.__kept_window__

  @shareContext.GET
  def _getShareContext(self) -> Optional[QOpenGLContext]:
    """
    Reads Qt's data member 'QOpenGLContext
    *QRhiGles2InitParams::shareContext': the OpenGL context whose textures
    and buffers the QRhi may use. Gives the cute object that was set, or
    None.
    """
    #  reads the data member QOpenGLContext
    #      *QRhiGles2InitParams::shareContext
    address = self.uglySide.call(
        'ritual_cute_rhi_gles2_init_params_share_context')
    return None if address is None else self.__kept_context__

  def _keptForRhi(self) -> Tuple[Any, ...]:
    """
    Gives the cute objects a QRhi made with these parameters goes on using,
    which 'QRhi.create' holds until the QRhi is gone: the surface, the
    window and the context that are set.

    Raises
    ------

    ValueError
      'fallbackSurface' is None: Qt takes it for granted, and the program
      would end.

    RuntimeError
      Qt has removed the surface, the window or the context.
    """
    if self.fallbackSurface is None:
      infoSpec = """'QRhi.create' was handed a '%s' with no
      'fallbackSurface': OpenGL needs a surface to draw onto where no
      window is. '%s.newFallbackSurface()' makes one."""
      name = type(self).__name__
      raise ValueError(' '.join((infoSpec % (name, name)).split()))
    named = (self.fallbackSurface, self.window, self.shareContext)
    kept = (*(one for one in named if one is not None),)
    for one in kept:
      #  Raises where Qt has removed the C++ object.
      one.uglySide.getAddress()
    return kept

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @format.SET
  def _setFormat(self, value: QSurfaceFormat) -> None:
    """
    Writes Qt's data member 'QSurfaceFormat QRhiGles2InitParams::format'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSurfaceFormat):
      raise TypeException('format', value, QSurfaceFormat)
    #  writes the data member QSurfaceFormat QRhiGles2InitParams::format
    self.uglySide.call(
        'ritual_cute_rhi_gles2_init_params_set_format',
        self._valueOf(value),
    )

  @fallbackSurface.SET
  def _setFallbackSurface(self, value: Optional[QSurface]) -> None:
    """
    Writes Qt's data member 'QSurface
    *QRhiGles2InitParams::fallbackSurface', and holds the cute object.
    Anything but a QSurface, as a QOffscreenSurface, or None is refused
    with 'TypeException'.
    """
    if value is not None and not isinstance(value, QSurface):
      raise TypeException('fallbackSurface', value, QSurface, type(None))
    #  writes the data member QSurface *QRhiGles2InitParams::fallbackSurface
    self.uglySide.call(
        'ritual_cute_rhi_gles2_init_params_set_fallback_surface',
        self._lentAddressOf(value, 'QSurface'),
    )
    self.__kept_surface__ = value

  @window.SET
  def _setWindow(self, value: Optional[QWindow]) -> None:
    """
    Writes Qt's data member 'QWindow *QRhiGles2InitParams::window', and
    holds the cute object. Anything but a QWindow or None is refused with
    'TypeException'.
    """
    if value is not None and not isinstance(value, QWindow):
      raise TypeException('window', value, QWindow, type(None))
    #  writes the data member QWindow *QRhiGles2InitParams::window
    self.uglySide.call(
        'ritual_cute_rhi_gles2_init_params_set_window',
        self._lentAddressOf(value),
    )
    self.__kept_window__ = value

  @shareContext.SET
  def _setShareContext(self, value: Optional[QOpenGLContext]) -> None:
    """
    Writes Qt's data member 'QOpenGLContext
    *QRhiGles2InitParams::shareContext', and holds the cute object.
    Anything but a QOpenGLContext or None is refused with 'TypeException'.
    """
    if value is not None and not isinstance(value, QOpenGLContext):
      raise TypeException(
          'shareContext', value, QOpenGLContext, type(None))
    #  writes the data member QOpenGLContext
    #      *QRhiGles2InitParams::shareContext
    self.uglySide.call(
        'ritual_cute_rhi_gles2_init_params_set_share_context',
        self._lentAddressOf(value),
    )
    self.__kept_context__ = value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiGles2InitParams:
    """
    Gives a new QRhiGles2InitParams made by C++'s copy constructor: a C++
    object of its own, which Python owns, holding what this one holds.
    """
    return QRhiGles2InitParams(self)

  def __deepcopy__(self, memo: dict) -> QRhiGles2InitParams:
    """As '__copy__': C++ copies a QRhiGles2InitParams whole."""
    return QRhiGles2InitParams(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Calls Qt's 'QRhiGles2InitParams::QRhiGles2InitParams()' at once: the
    'format' is what 'QSurfaceFormat.defaultFormat()' gives now.
    """
    #  QRhiGles2InitParams::QRhiGles2InitParams()
    self._noteCreation(
        QRhiGles2InitParams, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_gles2_init_params_new',
        ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QRhiGles2InitParams) -> None:
    """
    Calls C++'s copy constructor of QRhiGles2InitParams at once, as C++
    does: it reads what it is handed as it is now. The copy names the same
    surface, window and context, and holds them too.

    Parameters
    ----------

    other : QRhiGles2InitParams
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiGles2InitParams::QRhiGles2InitParams(const QRhiGles2InitParams
    #      &other)
    self._noteCreation(
        QRhiGles2InitParams, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_gles2_init_params_copy',
            self._valueOf(other),
        ))
    self._getUglySide()
    self.__kept_surface__ = other.__kept_surface__
    self.__kept_window__ = other.__kept_window__
    self.__kept_context__ = other.__kept_context__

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
