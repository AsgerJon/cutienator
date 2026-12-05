"""
Qt3DExtras::QForwardRendererPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qforwardrenderer_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DExtras::QForwardRendererPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DRender import Qt3DRender
from . import Qt3DExtras

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QForwardRendererPrivate(Qt3DRender.QTechniqueFilterPrivate):
  """
  The cute side of Qt's Qt3DExtras::QForwardRendererPrivate: a plain Python
  object standing in front of one C++ Qt3DExtras::QForwardRendererPrivate.

  It is built on the cute 'Qt3DRender::QTechniqueFilterPrivate', as Qt's
  Qt3DExtras::QForwardRendererPrivate is built on Qt's
  Qt3DRender::QTechniqueFilterPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QForwardRendererPrivate that has a
  ritual and that Python can call so far, 2 names in all: 'init', 'q_func'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's Qt3DExtras::QForwardRendererPrivate that Python can read are
  attributes, 6 in all: 'm_surfaceSelector', 'm_viewport',
  'm_cameraSelector', 'm_clearBuffer', 'm_frustumCulling', 'm_debugOverlay';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QForwardRenderer
    *Qt3DExtras::QForwardRendererPrivate::q_func() const': takes in Python
    what 'QForwardRenderer *Qt3DExtras::QForwardRendererPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ Qt3DExtras::QForwardRendererPrivate is created at the first use,
    not by 'Qt3DExtras::QForwardRendererPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QForwardRendererPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QForwardRendererPrivate'

  #  A C++ Qt3DExtras::QForwardRendererPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QForwardRendererPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QForwardRendererPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_surfaceSelector = Field()
  m_viewport = Field()
  m_cameraSelector = Field()
  m_clearBuffer = Field()
  m_frustumCulling = Field()
  m_debugOverlay = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_surfaceSelector.GET
  def _getM_surfaceSelector(
      self,
  ) -> Optional[Qt3DRender.QRenderSurfaceSelector]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderSurfaceSelector *
    Qt3DExtras::QForwardRendererPrivate::m_surfaceSelector'.
    """
    #  reads the data member Qt3DRender::QRenderSurfaceSelector *
    #      Qt3DExtras::QForwardRendererPrivate::m_surfaceSelector
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras23QForwardRendererPrivate17m_surfaceSelecto'
        'r',
    )
    return Qt3DRender.QRenderSurfaceSelector._cuteAt(address)

  @m_viewport.GET
  def _getM_viewport(self) -> Optional[Qt3DRender.QViewport]:
    """
    Reads Qt's data member 'Qt3DRender::QViewport *
    Qt3DExtras::QForwardRendererPrivate::m_viewport'.
    """
    #  reads the data member Qt3DRender::QViewport *
    #      Qt3DExtras::QForwardRendererPrivate::m_viewport
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras23QForwardRendererPrivate10m_viewport',
    )
    return Qt3DRender.QViewport._cuteAt(address)

  @m_cameraSelector.GET
  def _getM_cameraSelector(self) -> Optional[Qt3DRender.QCameraSelector]:
    """
    Reads Qt's data member 'Qt3DRender::QCameraSelector *
    Qt3DExtras::QForwardRendererPrivate::m_cameraSelector'.
    """
    #  reads the data member Qt3DRender::QCameraSelector *
    #      Qt3DExtras::QForwardRendererPrivate::m_cameraSelector
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras23QForwardRendererPrivate16m_cameraSelector',
    )
    return Qt3DRender.QCameraSelector._cuteAt(address)

  @m_clearBuffer.GET
  def _getM_clearBuffer(self) -> Optional[Qt3DRender.QClearBuffers]:
    """
    Reads Qt's data member 'Qt3DRender::QClearBuffers *
    Qt3DExtras::QForwardRendererPrivate::m_clearBuffer'.
    """
    #  reads the data member Qt3DRender::QClearBuffers *
    #      Qt3DExtras::QForwardRendererPrivate::m_clearBuffer
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras23QForwardRendererPrivate13m_clearBuffer',
    )
    return Qt3DRender.QClearBuffers._cuteAt(address)

  @m_frustumCulling.GET
  def _getM_frustumCulling(self) -> Optional[Qt3DRender.QFrustumCulling]:
    """
    Reads Qt's data member 'Qt3DRender::QFrustumCulling *
    Qt3DExtras::QForwardRendererPrivate::m_frustumCulling'.
    """
    #  reads the data member Qt3DRender::QFrustumCulling *
    #      Qt3DExtras::QForwardRendererPrivate::m_frustumCulling
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras23QForwardRendererPrivate16m_frustumCulling',
    )
    return Qt3DRender.QFrustumCulling._cuteAt(address)

  @m_debugOverlay.GET
  def _getM_debugOverlay(self) -> Optional[Qt3DRender.QDebugOverlay]:
    """
    Reads Qt's data member 'Qt3DRender::QDebugOverlay *
    Qt3DExtras::QForwardRendererPrivate::m_debugOverlay'.
    """
    #  reads the data member Qt3DRender::QDebugOverlay *
    #      Qt3DExtras::QForwardRendererPrivate::m_debugOverlay
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras23QForwardRendererPrivate14m_debugOverlay',
    )
    return Qt3DRender.QDebugOverlay._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_surfaceSelector.SET
  def _setM_surfaceSelector(
      self,
      value: Qt3DRender.QRenderSurfaceSelector,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderSurfaceSelector *
    Qt3DExtras::QForwardRendererPrivate::m_surfaceSelector'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderSurfaceSelector, NoneType)):
      raise TypeException(
          'm_surfaceSelector', value, Qt3DRender.QRenderSurfaceSelector, NoneType)
    #  writes the data member Qt3DRender::QRenderSurfaceSelector *
    #      Qt3DExtras::QForwardRendererPrivate::m_surfaceSelector
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QForwardRendererPrivate17m_surfaceSelecto'
        'r',
        self._addressOf(value),
    )

  @m_viewport.SET
  def _setM_viewport(self, value: Qt3DRender.QViewport) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QViewport *
    Qt3DExtras::QForwardRendererPrivate::m_viewport'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QViewport, NoneType)):
      raise TypeException(
          'm_viewport', value, Qt3DRender.QViewport, NoneType)
    #  writes the data member Qt3DRender::QViewport *
    #      Qt3DExtras::QForwardRendererPrivate::m_viewport
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QForwardRendererPrivate10m_viewport',
        self._addressOf(value),
    )

  @m_cameraSelector.SET
  def _setM_cameraSelector(self, value: Qt3DRender.QCameraSelector) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QCameraSelector *
    Qt3DExtras::QForwardRendererPrivate::m_cameraSelector'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QCameraSelector, NoneType)):
      raise TypeException(
          'm_cameraSelector', value, Qt3DRender.QCameraSelector, NoneType)
    #  writes the data member Qt3DRender::QCameraSelector *
    #      Qt3DExtras::QForwardRendererPrivate::m_cameraSelector
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QForwardRendererPrivate16m_cameraSelector',
        self._addressOf(value),
    )

  @m_clearBuffer.SET
  def _setM_clearBuffer(self, value: Qt3DRender.QClearBuffers) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QClearBuffers *
    Qt3DExtras::QForwardRendererPrivate::m_clearBuffer'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QClearBuffers, NoneType)):
      raise TypeException(
          'm_clearBuffer', value, Qt3DRender.QClearBuffers, NoneType)
    #  writes the data member Qt3DRender::QClearBuffers *
    #      Qt3DExtras::QForwardRendererPrivate::m_clearBuffer
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QForwardRendererPrivate13m_clearBuffer',
        self._addressOf(value),
    )

  @m_frustumCulling.SET
  def _setM_frustumCulling(self, value: Qt3DRender.QFrustumCulling) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QFrustumCulling *
    Qt3DExtras::QForwardRendererPrivate::m_frustumCulling'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QFrustumCulling, NoneType)):
      raise TypeException(
          'm_frustumCulling', value, Qt3DRender.QFrustumCulling, NoneType)
    #  writes the data member Qt3DRender::QFrustumCulling *
    #      Qt3DExtras::QForwardRendererPrivate::m_frustumCulling
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QForwardRendererPrivate16m_frustumCulling',
        self._addressOf(value),
    )

  @m_debugOverlay.SET
  def _setM_debugOverlay(self, value: Qt3DRender.QDebugOverlay) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QDebugOverlay *
    Qt3DExtras::QForwardRendererPrivate::m_debugOverlay'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QDebugOverlay, NoneType)):
      raise TypeException(
          'm_debugOverlay', value, Qt3DRender.QDebugOverlay, NoneType)
    #  writes the data member Qt3DRender::QDebugOverlay *
    #      Qt3DExtras::QForwardRendererPrivate::m_debugOverlay
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QForwardRendererPrivate14m_debugOverlay',
        self._addressOf(value),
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
    'Qt3DExtras::QForwardRendererPrivate::QForwardRendererPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qforwardrendererprivate.html
    """
    #  Qt3DExtras::QForwardRendererPrivate::QForwardRendererPrivate()
    self._noteCreation(QForwardRendererPrivate, lambda: Rituals.callFrom(
        'Qt3DExtras', 'ritual_ZN10Qt3DExtras23QForwardRendererPrivateC1Ev',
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
    Calls Qt's 'void Qt3DExtras::QForwardRendererPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qforwardrendererprivate.html#init
    """
    #  void Qt3DExtras::QForwardRendererPrivate::init()
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras23QForwardRendererPrivate4initEv',
    )

  def q_func(self) -> Optional[Qt3DExtras.QForwardRenderer]:
    """
    Calls Qt's 'QForwardRenderer
    *Qt3DExtras::QForwardRendererPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qforwardrendererprivate.html#q_func

    Returns
    -------

    Optional[Qt3DExtras.QForwardRenderer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QForwardRenderer *Qt3DExtras::QForwardRendererPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras23QForwardRendererPrivate6q_funcEv',
    )
    return Qt3DExtras.QForwardRenderer._cuteAt(address)
