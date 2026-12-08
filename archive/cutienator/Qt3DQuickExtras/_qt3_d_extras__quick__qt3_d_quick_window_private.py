"""
Qt3DExtras::Quick::Qt3DQuickWindowPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquickwindow_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DExtras::Quick::Qt3DQuickWindowPrivate to be private: it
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
from ..QtGui import QWindowPrivate
from . import Qt3DExtras

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Qt3DQuickWindowPrivate(QWindowPrivate):
  """
  The cute side of Qt's Qt3DExtras::Quick::Qt3DQuickWindowPrivate: a plain
  Python object standing in front of one C++
  Qt3DExtras::Quick::Qt3DQuickWindowPrivate.

  It is built on the cute 'QWindowPrivate', as Qt's
  Qt3DExtras::Quick::Qt3DQuickWindowPrivate is built on Qt's QWindowPrivate,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::Quick::Qt3DQuickWindowPrivate that has a
  ritual and that Python can call so far, 1 name in all: 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DExtras::Quick::Qt3DQuickWindowPrivate that Python can read are
  attributes, 9 in all: 'm_engine', 'm_renderAspect', 'm_inputAspect',
  'm_logicAspect', 'm_source', 'm_initialized', 'm_camera',
  'm_cameraAspectRatioMode', 'm_incubationController'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const Qt3DQuickWindow
    *Qt3DExtras::Quick::Qt3DQuickWindowPrivate::q_func() const': takes in
    Python what 'Qt3DQuickWindow
    *Qt3DExtras::Quick::Qt3DQuickWindowPrivate::q_func()' takes.
  - Qt's 'writes the data member QPointer<Qt3DRender::QCamera>
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_camera': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ Qt3DExtras::Quick::Qt3DQuickWindowPrivate is created at the first
    use, not by 'Qt3DExtras::Quick::Qt3DQuickWindowPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::Quick::Qt3DQuickWindowPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::Quick::Qt3DQuickWindowPrivate'

  #  A C++ Qt3DExtras::Quick::Qt3DQuickWindowPrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_Quick_Qt3DQuickWindowPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::Quick::Qt3DQuickWindowPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_engine = Field()
  m_renderAspect = Field()
  m_inputAspect = Field()
  m_logicAspect = Field()
  m_source = Field()
  m_initialized = Field()
  m_camera = Field()
  m_cameraAspectRatioMode = Field()
  m_incubationController = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_engine.GET
  def _getM_engine(self) -> Optional[Qt3DCore.Quick.QQmlAspectEngine]:
    """
    Reads Qt's data member 'Qt3DCore::Quick::QQmlAspectEngine *
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_engine'.
    """
    #  reads the data member Qt3DCore::Quick::QQmlAspectEngine *
    #      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_engine
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate8m_engine',
    )
    return Qt3DCore.Quick.QQmlAspectEngine._cuteAt(address)

  @m_renderAspect.GET
  def _getM_renderAspect(self) -> Optional[Qt3DRender.QRenderAspect]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderAspect *
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_renderAspect'.
    """
    #  reads the data member Qt3DRender::QRenderAspect *
    #      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_renderAspect
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate14m_renderAsp'
        'ect',
    )
    return Qt3DRender.QRenderAspect._cuteAt(address)

  @m_inputAspect.GET
  def _getM_inputAspect(self) -> Optional[Qt3DInput.QInputAspect]:
    """
    Reads Qt's data member 'Qt3DInput::QInputAspect *
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_inputAspect'.
    """
    #  reads the data member Qt3DInput::QInputAspect *
    #      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_inputAspect
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate13m_inputAspe'
        'ct',
    )
    return Qt3DInput.QInputAspect._cuteAt(address)

  @m_logicAspect.GET
  def _getM_logicAspect(self) -> Optional[Qt3DLogic.QLogicAspect]:
    """
    Reads Qt's data member 'Qt3DLogic::QLogicAspect *
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_logicAspect'.
    """
    #  reads the data member Qt3DLogic::QLogicAspect *
    #      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_logicAspect
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate13m_logicAspe'
        'ct',
    )
    return Qt3DLogic.QLogicAspect._cuteAt(address)

  @m_source.GET
  def _getM_source(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_source' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DExtras::Quick::Qt3DQuickWindowPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QUrl
    #      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_source
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate8m_source',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_initialized.GET
  def _getM_initialized(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_initialized'.
    """
    #  reads the data member bool
    #      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_initialized
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate13m_initializ'
        'ed',
    )

  @m_camera.GET
  def _getM_camera(self) -> Optional[Qt3DRender.QCamera]:
    """
    Reads Qt's data member 'QPointer<Qt3DRender::QCamera>
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_camera'.
    """
    #  reads the data member QPointer<Qt3DRender::QCamera>
    #      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_camera
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate8m_camera',
    )
    return Qt3DRender.QCamera._cuteAt(address)

  @m_cameraAspectRatioMode.GET
  def _getM_cameraAspectRatioMode(
      self,
  ) -> Qt3DExtras.Quick.Qt3DQuickWindow.CameraAspectRatioMode:
    """
    Reads Qt's data member
    'Qt3DExtras::Quick::Qt3DQuickWindow::CameraAspectRatioMode
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_cameraAspectRatioMode'.
    """
    #  reads the data member Qt3DQuickWindow::CameraAspectRatioMode
    #      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_cameraAspectRatioMode
    return Qt3DExtras.Quick.Qt3DQuickWindow.CameraAspectRatioMode(
        self.uglySide.call(
            'ritual_get_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate23m_camer'
            'aAspectRatioMode',
        ))

  @m_incubationController.GET
  def _getM_incubationController(self) -> Optional[QQmlIncubationController]:
    """
    Reads Qt's data member 'QQmlIncubationController *
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_incubationController'.
    """
    #  reads the data member QQmlIncubationController *
    #      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_incubationController
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate22m_incubatio'
        'nController',
    )
    from ..QtQml import QQmlIncubationController
    return QQmlIncubationController._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_engine.SET
  def _setM_engine(self, value: Qt3DCore.Quick.QQmlAspectEngine) -> None:
    """
    Writes Qt's data member 'Qt3DCore::Quick::QQmlAspectEngine *
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_engine'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.Quick.QQmlAspectEngine, NoneType)):
      raise TypeException(
          'm_engine', value, Qt3DCore.Quick.QQmlAspectEngine, NoneType)
    #  writes the data member Qt3DCore::Quick::QQmlAspectEngine *
    #      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_engine
    self.uglySide.call(
        'ritual_set_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate8m_engine',
        self._addressOf(value),
    )

  @m_renderAspect.SET
  def _setM_renderAspect(self, value: Qt3DRender.QRenderAspect) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderAspect *
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_renderAspect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderAspect, NoneType)):
      raise TypeException(
          'm_renderAspect', value, Qt3DRender.QRenderAspect, NoneType)
    #  writes the data member Qt3DRender::QRenderAspect *
    #      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_renderAspect
    self.uglySide.call(
        'ritual_set_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate14m_renderAsp'
        'ect',
        self._addressOf(value),
    )

  @m_inputAspect.SET
  def _setM_inputAspect(self, value: Qt3DInput.QInputAspect) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QInputAspect *
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_inputAspect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QInputAspect, NoneType)):
      raise TypeException(
          'm_inputAspect', value, Qt3DInput.QInputAspect, NoneType)
    #  writes the data member Qt3DInput::QInputAspect *
    #      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_inputAspect
    self.uglySide.call(
        'ritual_set_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate13m_inputAspe'
        'ct',
        self._addressOf(value),
    )

  @m_logicAspect.SET
  def _setM_logicAspect(self, value: Qt3DLogic.QLogicAspect) -> None:
    """
    Writes Qt's data member 'Qt3DLogic::QLogicAspect *
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_logicAspect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DLogic.QLogicAspect, NoneType)):
      raise TypeException(
          'm_logicAspect', value, Qt3DLogic.QLogicAspect, NoneType)
    #  writes the data member Qt3DLogic::QLogicAspect *
    #      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_logicAspect
    self.uglySide.call(
        'ritual_set_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate13m_logicAspe'
        'ct',
        self._addressOf(value),
    )

  @m_source.SET
  def _setM_source(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_source'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_source', value, QUrl)
    #  writes the data member QUrl
    #      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_source
    self.uglySide.call(
        'ritual_set_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate8m_source',
        self._valueOf(value),
    )

  @m_initialized.SET
  def _setM_initialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_initialized'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_initialized', value, bool)
    #  writes the data member bool
    #      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_initialized
    self.uglySide.call(
        'ritual_set_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate13m_initializ'
        'ed',
        value,
    )

  @m_cameraAspectRatioMode.SET
  def _setM_cameraAspectRatioMode(
      self,
      value: Qt3DExtras.Quick.Qt3DQuickWindow.CameraAspectRatioMode,
  ) -> None:
    """
    Writes Qt's data member
    'Qt3DExtras::Quick::Qt3DQuickWindow::CameraAspectRatioMode
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_cameraAspectRatioMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DExtras.Quick.Qt3DQuickWindow.CameraAspectRatioMode):
      raise TypeException(
          'm_cameraAspectRatioMode', value, Qt3DExtras.Quick.Qt3DQuickWindow.CameraAspectRatioMode)
    #  writes the data member Qt3DQuickWindow::CameraAspectRatioMode
    #      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_cameraAspectRatioMode
    self.uglySide.call(
        'ritual_set_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate23m_cameraAsp'
        'ectRatioMode',
        value.value,
    )

  @m_incubationController.SET
  def _setM_incubationController(
      self,
      value: QQmlIncubationController,
  ) -> None:
    """
    Writes Qt's data member 'QQmlIncubationController *
    Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_incubationController'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlIncubationController
    if not isinstance(value, (QQmlIncubationController, NoneType)):
      raise TypeException(
          'm_incubationController', value, QQmlIncubationController, NoneType)
    #  writes the data member QQmlIncubationController *
    #      Qt3DExtras::Quick::Qt3DQuickWindowPrivate::m_incubationController
    self.uglySide.call(
        'ritual_set_10Qt3DExtras5Quick22Qt3DQuickWindowPrivate22m_incubatio'
        'nController',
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
    'Qt3DExtras::Quick::Qt3DQuickWindowPrivate::Qt3DQuickWindowPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-quick-qt3dquickwindowprivate.html
    """
    #  Qt3DExtras::Quick::Qt3DQuickWindowPrivate::Qt3DQuickWindowPrivate()
    self._noteCreation(Qt3DQuickWindowPrivate, lambda: Rituals.callFrom(
        'Qt3DQuickExtras',
        'ritual_ZN10Qt3DExtras5Quick22Qt3DQuickWindowPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DExtras.Quick.Qt3DQuickWindow]:
    """
    Calls Qt's 'Qt3DQuickWindow
    *Qt3DExtras::Quick::Qt3DQuickWindowPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-quick-qt3dquickwindowprivate.html

    Returns
    -------

    Optional[Qt3DExtras.Quick.Qt3DQuickWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Qt3DQuickWindow *Qt3DExtras::Quick::Qt3DQuickWindowPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras5Quick22Qt3DQuickWindowPrivate6q_funcEv',
    )
    return Qt3DExtras.Quick.Qt3DQuickWindow._cuteAt(address)
