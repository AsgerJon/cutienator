"""
Qt3DRender::Render::RenderSurfaceSelector binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/rendersurfaceselector_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::Render::RenderSurfaceSelector to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QSize
  from ..QtGui import QSurface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class RenderSurfaceSelector(Qt3DRender.Render.FrameGraphNode):
  """
  The cute side of Qt's Qt3DRender::Render::RenderSurfaceSelector: a plain
  Python object standing in front of one C++
  Qt3DRender::Render::RenderSurfaceSelector.

  It is built on the cute 'Qt3DRender::Render::FrameGraphNode', as Qt's
  Qt3DRender::Render::RenderSurfaceSelector is built on Qt's
  Qt3DRender::Render::FrameGraphNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::RenderSurfaceSelector that has a
  ritual and that Python can call so far, 7 names in all: 'renderTargetSize',
  'setRenderTargetSize', 'syncFromFrontEnd', 'surface', 'width', 'height',
  'devicePixelRatio'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's Qt3DRender::Render::RenderSurfaceSelector that
  Python can read are attributes, 6 in all: 'm_surfaceObj', 'm_surface',
  'm_renderTargetSize', 'm_width', 'm_height', 'm_devicePixelRatio'; see the
  section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::RenderSurfaceSelector is created at the first
    use, not by 'Qt3DRender::Render::RenderSurfaceSelector(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::RenderSurfaceSelector.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::RenderSurfaceSelector'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::RenderSurfaceSelector, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_surfaceObj = Field()
  m_surface = Field()
  m_renderTargetSize = Field()
  m_width = Field()
  m_height = Field()
  m_devicePixelRatio = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_surfaceObj.GET
  def _getM_surfaceObj(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject *
    Qt3DRender::Render::RenderSurfaceSelector::m_surfaceObj'.
    """
    #  reads the data member QObject *
    #      Qt3DRender::Render::RenderSurfaceSelector::m_surfaceObj
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render21RenderSurfaceSelector12m_surfaceOb'
        'j',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @m_surface.GET
  def _getM_surface(self) -> Optional[QSurface]:
    """
    Reads Qt's data member 'QSurface *
    Qt3DRender::Render::RenderSurfaceSelector::m_surface'.
    """
    #  reads the data member QSurface *
    #      Qt3DRender::Render::RenderSurfaceSelector::m_surface
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render21RenderSurfaceSelector9m_surface',
    )
    from ..QtGui import QSurface
    return QSurface._cuteAt(address)

  @m_renderTargetSize.GET
  def _getM_renderTargetSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize
    Qt3DRender::Render::RenderSurfaceSelector::m_renderTargetSize' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DRender::Render::RenderSurfaceSelector. It keeps this
    object alive while it is held.
    """
    #  reads the data member QSize
    #      Qt3DRender::Render::RenderSurfaceSelector::m_renderTargetSize
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render21RenderSurfaceSelector18m_renderTar'
        'getSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_width.GET
  def _getM_width(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::RenderSurfaceSelector::m_width'.
    """
    #  reads the data member int
    #      Qt3DRender::Render::RenderSurfaceSelector::m_width
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render21RenderSurfaceSelector7m_width',
    )

  @m_height.GET
  def _getM_height(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::RenderSurfaceSelector::m_height'.
    """
    #  reads the data member int
    #      Qt3DRender::Render::RenderSurfaceSelector::m_height
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render21RenderSurfaceSelector8m_height',
    )

  @m_devicePixelRatio.GET
  def _getM_devicePixelRatio(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DRender::Render::RenderSurfaceSelector::m_devicePixelRatio'.
    """
    #  reads the data member float
    #      Qt3DRender::Render::RenderSurfaceSelector::m_devicePixelRatio
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render21RenderSurfaceSelector18m_devicePix'
        'elRatio',
    )

  def renderTargetSize(self) -> QSize:
    """
    Calls Qt's 'QSize
    Qt3DRender::Render::RenderSurfaceSelector::renderTargetSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-rendersurfaceselector.html

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize Qt3DRender::Render::RenderSurfaceSelector::renderTargetSize()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render21RenderSurfaceSelector16renderTarget'
        'SizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def surface(self) -> Optional[QSurface]:
    """
    Calls Qt's 'QSurface
    *Qt3DRender::Render::RenderSurfaceSelector::surface() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-rendersurfaceselector.html

    Returns
    -------

    Optional[QSurface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSurface *Qt3DRender::Render::RenderSurfaceSelector::surface() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render21RenderSurfaceSelector7surfaceEv',
    )
    from ..QtGui import QSurface
    return QSurface._cuteAt(address)

  def width(self) -> int:
    """
    Calls Qt's 'int Qt3DRender::Render::RenderSurfaceSelector::width()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-rendersurfaceselector.html#width
    """
    #  int Qt3DRender::Render::RenderSurfaceSelector::width() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render21RenderSurfaceSelector5widthEv',
    )

  def height(self) -> int:
    """
    Calls Qt's 'int Qt3DRender::Render::RenderSurfaceSelector::height()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-rendersurfaceselector.html
    """
    #  int Qt3DRender::Render::RenderSurfaceSelector::height() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render21RenderSurfaceSelector6heightEv',
    )

  def devicePixelRatio(self) -> float:
    """
    Calls Qt's 'float
    Qt3DRender::Render::RenderSurfaceSelector::devicePixelRatio() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-rendersurfaceselector.html
    """
    #  float Qt3DRender::Render::RenderSurfaceSelector::devicePixelRatio()
    #      const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render21RenderSurfaceSelector16devicePixelR'
        'atioEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_surfaceObj.SET
  def _setM_surfaceObj(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject *
    Qt3DRender::Render::RenderSurfaceSelector::m_surfaceObj'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('m_surfaceObj', value, QObject, NoneType)
    #  writes the data member QObject *
    #      Qt3DRender::Render::RenderSurfaceSelector::m_surfaceObj
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render21RenderSurfaceSelector12m_surfaceOb'
        'j',
        self._addressOf(value, 'QObject'),
    )

  @m_surface.SET
  def _setM_surface(self, value: QSurface) -> None:
    """
    Writes Qt's data member 'QSurface *
    Qt3DRender::Render::RenderSurfaceSelector::m_surface'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QSurface
    if not isinstance(value, (QSurface, NoneType)):
      raise TypeException('m_surface', value, QSurface, NoneType)
    #  writes the data member QSurface *
    #      Qt3DRender::Render::RenderSurfaceSelector::m_surface
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render21RenderSurfaceSelector9m_surface',
        self._addressOf(value, 'QSurface'),
    )

  @m_renderTargetSize.SET
  def _setM_renderTargetSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    Qt3DRender::Render::RenderSurfaceSelector::m_renderTargetSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_renderTargetSize', value, QSize)
    #  writes the data member QSize
    #      Qt3DRender::Render::RenderSurfaceSelector::m_renderTargetSize
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render21RenderSurfaceSelector18m_renderTar'
        'getSize',
        self._valueOf(value),
    )

  @m_width.SET
  def _setM_width(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::RenderSurfaceSelector::m_width'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_width', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::RenderSurfaceSelector::m_width
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render21RenderSurfaceSelector7m_width',
        value,
    )

  @m_height.SET
  def _setM_height(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::RenderSurfaceSelector::m_height'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_height', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::RenderSurfaceSelector::m_height
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render21RenderSurfaceSelector8m_height',
        value,
    )

  @m_devicePixelRatio.SET
  def _setM_devicePixelRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DRender::Render::RenderSurfaceSelector::m_devicePixelRatio'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_devicePixelRatio', value, int, float)
    #  writes the data member float
    #      Qt3DRender::Render::RenderSurfaceSelector::m_devicePixelRatio
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render21RenderSurfaceSelector18m_devicePix'
        'elRatio',
        value,
    )

  @overload(QSize)
  def setRenderTargetSize(self, size: QSize) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::RenderSurfaceSelector::setRenderTargetSize(const
    QSize &size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-rendersurfaceselector.html

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void Qt3DRender::Render::RenderSurfaceSelector::setRenderTargetSize(
    #      const QSize &size)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render21RenderSurfaceSelector19setRenderTarg'
        'etSizeERK5QSize',
        self._valueOf(size),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::RenderSurfaceSelector::RenderSurfaceSelector()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-rendersurfaceselector.html
    """
    #  Qt3DRender::Render::RenderSurfaceSelector::RenderSurfaceSelector()
    self._noteCreation(RenderSurfaceSelector, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render21RenderSurfaceSelectorC1Ev',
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

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::RenderSurfaceSelector::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-rendersurfaceselector.html

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::RenderSurfaceSelector::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN10Qt3DRender6Render21RenderSurfaceSelector16syncFromFront'
        'EndEPKN8Qt3DCore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render21RenderSurfaceSelector16syncFro'
          'mFrontEndEPKN8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)
