"""
Qt3DExtras::Qt3DWindowPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qt3dwindow_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DExtras::Qt3DWindowPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtGui import QWindowPrivate
from . import Qt3DExtras

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Qt3DWindowPrivate(QWindowPrivate):
  """
  The cute side of Qt's Qt3DExtras::Qt3DWindowPrivate: a plain Python object
  standing in front of one C++ Qt3DExtras::Qt3DWindowPrivate.

  It is built on the cute 'QWindowPrivate', as Qt's
  Qt3DExtras::Qt3DWindowPrivate is built on Qt's QWindowPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::Qt3DWindowPrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DExtras::Qt3DWindowPrivate that Python can read are attributes, 11 in
  all: 'm_aspectEngine', 'm_renderAspect', 'm_inputAspect', 'm_logicAspect',
  'm_renderSettings', 'm_forwardRenderer', 'm_defaultCamera',
  'm_inputSettings', 'm_root', 'm_userRoot', 'm_initialized'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const Qt3DWindow *Qt3DExtras::Qt3DWindowPrivate::q_func() const':
    takes in Python what 'Qt3DWindow
    *Qt3DExtras::Qt3DWindowPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DExtras::Qt3DWindowPrivate is created at the first use, not by
    'Qt3DExtras::Qt3DWindowPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::Qt3DWindowPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::Qt3DWindowPrivate'

  #  A C++ Qt3DExtras::Qt3DWindowPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_Qt3DWindowPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::Qt3DWindowPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_aspectEngine = Field()
  m_renderAspect = Field()
  m_inputAspect = Field()
  m_logicAspect = Field()
  m_renderSettings = Field()
  m_forwardRenderer = Field()
  m_defaultCamera = Field()
  m_inputSettings = Field()
  m_root = Field()
  m_userRoot = Field()
  m_initialized = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_aspectEngine.GET
  def _getM_aspectEngine(self) -> Optional[Qt3DCore.QAspectEngine]:
    """
    Reads Qt's data member 'Qt3DCore::QAspectEngine *
    Qt3DExtras::Qt3DWindowPrivate::m_aspectEngine'.
    """
    #  reads the data member Qt3DCore::QAspectEngine *
    #      Qt3DExtras::Qt3DWindowPrivate::m_aspectEngine
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras17Qt3DWindowPrivate14m_aspectEngine',
    )
    return Qt3DCore.QAspectEngine._cuteAt(address)

  @m_renderAspect.GET
  def _getM_renderAspect(self) -> Optional[Qt3DRender.QRenderAspect]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderAspect *
    Qt3DExtras::Qt3DWindowPrivate::m_renderAspect'.
    """
    #  reads the data member Qt3DRender::QRenderAspect *
    #      Qt3DExtras::Qt3DWindowPrivate::m_renderAspect
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras17Qt3DWindowPrivate14m_renderAspect',
    )
    return Qt3DRender.QRenderAspect._cuteAt(address)

  @m_inputAspect.GET
  def _getM_inputAspect(self) -> Optional[Qt3DInput.QInputAspect]:
    """
    Reads Qt's data member 'Qt3DInput::QInputAspect *
    Qt3DExtras::Qt3DWindowPrivate::m_inputAspect'.
    """
    #  reads the data member Qt3DInput::QInputAspect *
    #      Qt3DExtras::Qt3DWindowPrivate::m_inputAspect
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras17Qt3DWindowPrivate13m_inputAspect',
    )
    return Qt3DInput.QInputAspect._cuteAt(address)

  @m_logicAspect.GET
  def _getM_logicAspect(self) -> Optional[Qt3DLogic.QLogicAspect]:
    """
    Reads Qt's data member 'Qt3DLogic::QLogicAspect *
    Qt3DExtras::Qt3DWindowPrivate::m_logicAspect'.
    """
    #  reads the data member Qt3DLogic::QLogicAspect *
    #      Qt3DExtras::Qt3DWindowPrivate::m_logicAspect
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras17Qt3DWindowPrivate13m_logicAspect',
    )
    return Qt3DLogic.QLogicAspect._cuteAt(address)

  @m_renderSettings.GET
  def _getM_renderSettings(self) -> Optional[Qt3DRender.QRenderSettings]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderSettings *
    Qt3DExtras::Qt3DWindowPrivate::m_renderSettings'.
    """
    #  reads the data member Qt3DRender::QRenderSettings *
    #      Qt3DExtras::Qt3DWindowPrivate::m_renderSettings
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras17Qt3DWindowPrivate16m_renderSettings',
    )
    return Qt3DRender.QRenderSettings._cuteAt(address)

  @m_forwardRenderer.GET
  def _getM_forwardRenderer(self) -> Optional[Qt3DExtras.QForwardRenderer]:
    """
    Reads Qt's data member 'Qt3DExtras::QForwardRenderer *
    Qt3DExtras::Qt3DWindowPrivate::m_forwardRenderer'.
    """
    #  reads the data member Qt3DExtras::QForwardRenderer *
    #      Qt3DExtras::Qt3DWindowPrivate::m_forwardRenderer
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras17Qt3DWindowPrivate17m_forwardRenderer',
    )
    return Qt3DExtras.QForwardRenderer._cuteAt(address)

  @m_defaultCamera.GET
  def _getM_defaultCamera(self) -> Optional[Qt3DRender.QCamera]:
    """
    Reads Qt's data member 'Qt3DRender::QCamera *
    Qt3DExtras::Qt3DWindowPrivate::m_defaultCamera'.
    """
    #  reads the data member Qt3DRender::QCamera *
    #      Qt3DExtras::Qt3DWindowPrivate::m_defaultCamera
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras17Qt3DWindowPrivate15m_defaultCamera',
    )
    return Qt3DRender.QCamera._cuteAt(address)

  @m_inputSettings.GET
  def _getM_inputSettings(self) -> Optional[Qt3DInput.QInputSettings]:
    """
    Reads Qt's data member 'Qt3DInput::QInputSettings *
    Qt3DExtras::Qt3DWindowPrivate::m_inputSettings'.
    """
    #  reads the data member Qt3DInput::QInputSettings *
    #      Qt3DExtras::Qt3DWindowPrivate::m_inputSettings
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras17Qt3DWindowPrivate15m_inputSettings',
    )
    return Qt3DInput.QInputSettings._cuteAt(address)

  @m_root.GET
  def _getM_root(self) -> Optional[Qt3DCore.QEntity]:
    """
    Reads Qt's data member 'Qt3DCore::QEntity *
    Qt3DExtras::Qt3DWindowPrivate::m_root'.
    """
    #  reads the data member Qt3DCore::QEntity *
    #      Qt3DExtras::Qt3DWindowPrivate::m_root
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras17Qt3DWindowPrivate6m_root',
    )
    return Qt3DCore.QEntity._cuteAt(address)

  @m_userRoot.GET
  def _getM_userRoot(self) -> Optional[Qt3DCore.QEntity]:
    """
    Reads Qt's data member 'Qt3DCore::QEntity *
    Qt3DExtras::Qt3DWindowPrivate::m_userRoot'.
    """
    #  reads the data member Qt3DCore::QEntity *
    #      Qt3DExtras::Qt3DWindowPrivate::m_userRoot
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras17Qt3DWindowPrivate10m_userRoot',
    )
    return Qt3DCore.QEntity._cuteAt(address)

  @m_initialized.GET
  def _getM_initialized(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DExtras::Qt3DWindowPrivate::m_initialized'.
    """
    #  reads the data member bool
    #      Qt3DExtras::Qt3DWindowPrivate::m_initialized
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras17Qt3DWindowPrivate13m_initialized',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_aspectEngine.SET
  def _setM_aspectEngine(self, value: Qt3DCore.QAspectEngine) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAspectEngine *
    Qt3DExtras::Qt3DWindowPrivate::m_aspectEngine'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAspectEngine, NoneType)):
      raise TypeException(
          'm_aspectEngine', value, Qt3DCore.QAspectEngine, NoneType)
    #  writes the data member Qt3DCore::QAspectEngine *
    #      Qt3DExtras::Qt3DWindowPrivate::m_aspectEngine
    self.uglySide.call(
        'ritual_set_10Qt3DExtras17Qt3DWindowPrivate14m_aspectEngine',
        self._addressOf(value),
    )

  @m_renderAspect.SET
  def _setM_renderAspect(self, value: Qt3DRender.QRenderAspect) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderAspect *
    Qt3DExtras::Qt3DWindowPrivate::m_renderAspect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderAspect, NoneType)):
      raise TypeException(
          'm_renderAspect', value, Qt3DRender.QRenderAspect, NoneType)
    #  writes the data member Qt3DRender::QRenderAspect *
    #      Qt3DExtras::Qt3DWindowPrivate::m_renderAspect
    self.uglySide.call(
        'ritual_set_10Qt3DExtras17Qt3DWindowPrivate14m_renderAspect',
        self._addressOf(value),
    )

  @m_inputAspect.SET
  def _setM_inputAspect(self, value: Qt3DInput.QInputAspect) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QInputAspect *
    Qt3DExtras::Qt3DWindowPrivate::m_inputAspect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QInputAspect, NoneType)):
      raise TypeException(
          'm_inputAspect', value, Qt3DInput.QInputAspect, NoneType)
    #  writes the data member Qt3DInput::QInputAspect *
    #      Qt3DExtras::Qt3DWindowPrivate::m_inputAspect
    self.uglySide.call(
        'ritual_set_10Qt3DExtras17Qt3DWindowPrivate13m_inputAspect',
        self._addressOf(value),
    )

  @m_logicAspect.SET
  def _setM_logicAspect(self, value: Qt3DLogic.QLogicAspect) -> None:
    """
    Writes Qt's data member 'Qt3DLogic::QLogicAspect *
    Qt3DExtras::Qt3DWindowPrivate::m_logicAspect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DLogic.QLogicAspect, NoneType)):
      raise TypeException(
          'm_logicAspect', value, Qt3DLogic.QLogicAspect, NoneType)
    #  writes the data member Qt3DLogic::QLogicAspect *
    #      Qt3DExtras::Qt3DWindowPrivate::m_logicAspect
    self.uglySide.call(
        'ritual_set_10Qt3DExtras17Qt3DWindowPrivate13m_logicAspect',
        self._addressOf(value),
    )

  @m_renderSettings.SET
  def _setM_renderSettings(self, value: Qt3DRender.QRenderSettings) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderSettings *
    Qt3DExtras::Qt3DWindowPrivate::m_renderSettings'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderSettings, NoneType)):
      raise TypeException(
          'm_renderSettings', value, Qt3DRender.QRenderSettings, NoneType)
    #  writes the data member Qt3DRender::QRenderSettings *
    #      Qt3DExtras::Qt3DWindowPrivate::m_renderSettings
    self.uglySide.call(
        'ritual_set_10Qt3DExtras17Qt3DWindowPrivate16m_renderSettings',
        self._addressOf(value),
    )

  @m_forwardRenderer.SET
  def _setM_forwardRenderer(
      self,
      value: Qt3DExtras.QForwardRenderer,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DExtras::QForwardRenderer *
    Qt3DExtras::Qt3DWindowPrivate::m_forwardRenderer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DExtras.QForwardRenderer, NoneType)):
      raise TypeException(
          'm_forwardRenderer', value, Qt3DExtras.QForwardRenderer, NoneType)
    #  writes the data member Qt3DExtras::QForwardRenderer *
    #      Qt3DExtras::Qt3DWindowPrivate::m_forwardRenderer
    self.uglySide.call(
        'ritual_set_10Qt3DExtras17Qt3DWindowPrivate17m_forwardRenderer',
        self._addressOf(value),
    )

  @m_defaultCamera.SET
  def _setM_defaultCamera(self, value: Qt3DRender.QCamera) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QCamera *
    Qt3DExtras::Qt3DWindowPrivate::m_defaultCamera'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QCamera, NoneType)):
      raise TypeException(
          'm_defaultCamera', value, Qt3DRender.QCamera, NoneType)
    #  writes the data member Qt3DRender::QCamera *
    #      Qt3DExtras::Qt3DWindowPrivate::m_defaultCamera
    self.uglySide.call(
        'ritual_set_10Qt3DExtras17Qt3DWindowPrivate15m_defaultCamera',
        self._addressOf(value),
    )

  @m_inputSettings.SET
  def _setM_inputSettings(self, value: Qt3DInput.QInputSettings) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QInputSettings *
    Qt3DExtras::Qt3DWindowPrivate::m_inputSettings'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QInputSettings, NoneType)):
      raise TypeException(
          'm_inputSettings', value, Qt3DInput.QInputSettings, NoneType)
    #  writes the data member Qt3DInput::QInputSettings *
    #      Qt3DExtras::Qt3DWindowPrivate::m_inputSettings
    self.uglySide.call(
        'ritual_set_10Qt3DExtras17Qt3DWindowPrivate15m_inputSettings',
        self._addressOf(value),
    )

  @m_root.SET
  def _setM_root(self, value: Qt3DCore.QEntity) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QEntity *
    Qt3DExtras::Qt3DWindowPrivate::m_root'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QEntity, NoneType)):
      raise TypeException('m_root', value, Qt3DCore.QEntity, NoneType)
    #  writes the data member Qt3DCore::QEntity *
    #      Qt3DExtras::Qt3DWindowPrivate::m_root
    self.uglySide.call(
        'ritual_set_10Qt3DExtras17Qt3DWindowPrivate6m_root',
        self._addressOf(value),
    )

  @m_userRoot.SET
  def _setM_userRoot(self, value: Qt3DCore.QEntity) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QEntity *
    Qt3DExtras::Qt3DWindowPrivate::m_userRoot'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QEntity, NoneType)):
      raise TypeException('m_userRoot', value, Qt3DCore.QEntity, NoneType)
    #  writes the data member Qt3DCore::QEntity *
    #      Qt3DExtras::Qt3DWindowPrivate::m_userRoot
    self.uglySide.call(
        'ritual_set_10Qt3DExtras17Qt3DWindowPrivate10m_userRoot',
        self._addressOf(value),
    )

  @m_initialized.SET
  def _setM_initialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DExtras::Qt3DWindowPrivate::m_initialized'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_initialized', value, bool)
    #  writes the data member bool
    #      Qt3DExtras::Qt3DWindowPrivate::m_initialized
    self.uglySide.call(
        'ritual_set_10Qt3DExtras17Qt3DWindowPrivate13m_initialized', value,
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
    'Qt3DExtras::Qt3DWindowPrivate::Qt3DWindowPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qt3dwindowprivate.html
    """
    #  Qt3DExtras::Qt3DWindowPrivate::Qt3DWindowPrivate()
    self._noteCreation(Qt3DWindowPrivate, lambda: Rituals.callFrom(
        'Qt3DExtras', 'ritual_ZN10Qt3DExtras17Qt3DWindowPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DExtras.Qt3DWindow]:
    """
    Calls Qt's 'Qt3DWindow *Qt3DExtras::Qt3DWindowPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qt3dwindowprivate.html#q_func

    Returns
    -------

    Optional[Qt3DExtras.Qt3DWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Qt3DWindow *Qt3DExtras::Qt3DWindowPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras17Qt3DWindowPrivate6q_funcEv',
    )
    return Qt3DExtras.Qt3DWindow._cuteAt(address)
