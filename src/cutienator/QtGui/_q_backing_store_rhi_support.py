"""
QBackingStoreRhiSupport binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qbackingstorerhisupport_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QBackingStoreRhiSupport to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QPlatformBackingStoreRhiConfig, QRhi, QSurface

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QRhiSwapChain, QSurfaceFormat, QWindow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSurfaceFormat = WAIT['QSurfaceFormat']
  QWindow = WAIT['QWindow']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBackingStoreRhiSupport(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBackingStoreRhiSupport: a plain Python object
  standing in front of one C++ QBackingStoreRhiSupport.

  C++ hands a QBackingStoreRhiSupport around as a copy, so every C++
  QBackingStoreRhiSupport behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QBackingStoreRhiSupport that has a ritual and that
  Python can call so far, 9 names in all: 'reset', 'setFormat', 'setWindow',
  'setConfig', 'create', 'swapChainForWindow', 'surfaceTypeForConfig',
  'apiToRhiBackend', 'rhi'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QBackingStoreRhiSupport that Python
  can read are attributes, 5 in all: 'm_format', 'm_window', 'm_config',
  'm_rhi', 'm_openGLFallbackSurface'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QBackingStoreRhiSupport::~QBackingStoreRhiSupport()': the
    destructor: Python removes its C++ QBackingStoreRhiSupport by it, and has
    no other use for it.
  - Qt's 'bool
    QBackingStoreRhiSupport::checkForceRhi(QPlatformBackingStoreRhiConfig
    *outConfig, QSurface::SurfaceType *outType)': names
    'QSurface::SurfaceType', which has no cute class yet.

  What to expect
  --------------

  - The C++ QBackingStoreRhiSupport is created at the first use, not by
    'QBackingStoreRhiSupport(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QBackingStoreRhiSupport back gives a copy the ritual
    made for Python, in a new cute QBackingStoreRhiSupport.
  - Each name of Qt's QBackingStoreRhiSupport that has no cute function yet,
    'checkForceRhi', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QPlatformBackingStoreRhiConfig)
  def surfaceTypeForConfig(
      config: QPlatformBackingStoreRhiConfig,
  ) -> QSurface.SurfaceType:
    """
    Calls Qt's 'QSurface::SurfaceType
    QBackingStoreRhiSupport::surfaceTypeForConfig(const
    QPlatformBackingStoreRhiConfig &config)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbackingstorerhisupport.html#surfaceTypeForConfig

    Parameters
    ----------

    config : QPlatformBackingStoreRhiConfig
      Passed on as a value: Qt reads the C++ QPlatformBackingStoreRhiConfig,
      which stays Python's own.

    Returns
    -------

    QSurface.SurfaceType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSurface.SurfaceType(number)' gives.
    """
    #  QSurface::SurfaceType
    #      QBackingStoreRhiSupport::surfaceTypeForConfig(const
    #      QPlatformBackingStoreRhiConfig &config)
    return QSurface.SurfaceType(Rituals.call(
        'ritual_ZN23QBackingStoreRhiSupport20surfaceTypeForConfigERK30QPlat'
        'formBackingStoreRhiConfig',
        CuteMixin._valueOf(config),
    ))

  @staticmethod
  @overload(QPlatformBackingStoreRhiConfig.Api)
  def apiToRhiBackend(
      api: QPlatformBackingStoreRhiConfig.Api,
  ) -> QRhi.Implementation:
    """
    Calls Qt's 'QRhi::Implementation
    QBackingStoreRhiSupport::apiToRhiBackend(
    QPlatformBackingStoreRhiConfig::Api api)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbackingstorerhisupport.html#apiToRhiBackend

    Parameters
    ----------

    api : QPlatformBackingStoreRhiConfig.Api
      Passed on as its number.

    Returns
    -------

    QRhi.Implementation
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QRhi.Implementation(number)' gives.
    """
    #  QRhi::Implementation QBackingStoreRhiSupport::apiToRhiBackend(
    #      QPlatformBackingStoreRhiConfig::Api api)
    return QRhi.Implementation(Rituals.call(
        'ritual_ZN23QBackingStoreRhiSupport15apiToRhiBackendEN30QPlatformBa'
        'ckingStoreRhiConfig3ApiE',
        api.value,
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBackingStoreRhiSupport'

  #  Qt's '~QBackingStoreRhiSupport()'. Naming it makes this a value class:
  #  Python owns every C++ QBackingStoreRhiSupport behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QBackingStoreRhiSupportD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBackingStoreRhiSupport, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_format = Field()
  m_window = Field()
  m_config = Field()
  m_rhi = Field()
  m_openGLFallbackSurface = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_format.GET
  def _getM_format(self) -> QSurfaceFormat:
    """
    Reads Qt's data member 'QSurfaceFormat QBackingStoreRhiSupport::m_format'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QBackingStoreRhiSupport. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSurfaceFormat QBackingStoreRhiSupport::m_format
    address = self.uglySide.call(
        'ritual_get_23QBackingStoreRhiSupport8m_format',
    )
    from . import QSurfaceFormat
    return QSurfaceFormat._cuteInside(address, self)

  @m_window.GET
  def _getM_window(self) -> Optional[QWindow]:
    """
    Reads Qt's data member 'QWindow * QBackingStoreRhiSupport::m_window'.
    """
    #  reads the data member QWindow * QBackingStoreRhiSupport::m_window
    address = self.uglySide.call(
        'ritual_get_23QBackingStoreRhiSupport8m_window',
    )
    from . import QWindow
    return QWindow._cuteAt(address)

  @m_config.GET
  def _getM_config(self) -> QPlatformBackingStoreRhiConfig:
    """
    Reads Qt's data member 'QPlatformBackingStoreRhiConfig
    QBackingStoreRhiSupport::m_config' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QBackingStoreRhiSupport. It keeps this object alive while it is held.
    """
    #  reads the data member QPlatformBackingStoreRhiConfig
    #      QBackingStoreRhiSupport::m_config
    address = self.uglySide.call(
        'ritual_get_23QBackingStoreRhiSupport8m_config',
    )
    return QPlatformBackingStoreRhiConfig._cuteInside(address, self)

  @m_rhi.GET
  def _getM_rhi(self) -> Optional[QRhi]:
    """
    Reads Qt's data member 'QRhi * QBackingStoreRhiSupport::m_rhi'.
    """
    #  reads the data member QRhi * QBackingStoreRhiSupport::m_rhi
    address = self.uglySide.call(
        'ritual_get_23QBackingStoreRhiSupport5m_rhi',
    )
    return QRhi._cuteAt(address)

  @m_openGLFallbackSurface.GET
  def _getM_openGLFallbackSurface(self) -> Optional[QOffscreenSurface]:
    """
    Reads Qt's data member 'QOffscreenSurface *
    QBackingStoreRhiSupport::m_openGLFallbackSurface'.
    """
    #  reads the data member QOffscreenSurface *
    #      QBackingStoreRhiSupport::m_openGLFallbackSurface
    address = self.uglySide.call(
        'ritual_get_23QBackingStoreRhiSupport23m_openGLFallbackSurface',
    )
    from . import QOffscreenSurface
    return QOffscreenSurface._cuteAt(address)

  def rhi(self) -> Optional[QRhi]:
    """
    Calls Qt's 'QRhi *QBackingStoreRhiSupport::rhi() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbackingstorerhisupport.html#rhi

    Returns
    -------

    Optional[QRhi]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhi *QBackingStoreRhiSupport::rhi() const
    address = self.uglySide.call('ritual_ZNK23QBackingStoreRhiSupport3rhiEv')
    return QRhi._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_format.SET
  def _setM_format(self, value: QSurfaceFormat) -> None:
    """
    Writes Qt's data member 'QSurfaceFormat
    QBackingStoreRhiSupport::m_format'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSurfaceFormat
    if not isinstance(value, QSurfaceFormat):
      raise TypeException('m_format', value, QSurfaceFormat)
    #  writes the data member QSurfaceFormat
    #      QBackingStoreRhiSupport::m_format
    self.uglySide.call(
        'ritual_set_23QBackingStoreRhiSupport8m_format',
        self._valueOf(value),
    )

  @m_window.SET
  def _setM_window(self, value: QWindow) -> None:
    """
    Writes Qt's data member 'QWindow * QBackingStoreRhiSupport::m_window'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QWindow
    if not isinstance(value, (QWindow, NoneType)):
      raise TypeException('m_window', value, QWindow, NoneType)
    #  writes the data member QWindow * QBackingStoreRhiSupport::m_window
    self.uglySide.call(
        'ritual_set_23QBackingStoreRhiSupport8m_window',
        self._addressOf(value),
    )

  @m_config.SET
  def _setM_config(self, value: QPlatformBackingStoreRhiConfig) -> None:
    """
    Writes Qt's data member 'QPlatformBackingStoreRhiConfig
    QBackingStoreRhiSupport::m_config'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QPlatformBackingStoreRhiConfig):
      raise TypeException('m_config', value, QPlatformBackingStoreRhiConfig)
    #  writes the data member QPlatformBackingStoreRhiConfig
    #      QBackingStoreRhiSupport::m_config
    self.uglySide.call(
        'ritual_set_23QBackingStoreRhiSupport8m_config',
        self._valueOf(value),
    )

  @m_rhi.SET
  def _setM_rhi(self, value: QRhi) -> None:
    """
    Writes Qt's data member 'QRhi * QBackingStoreRhiSupport::m_rhi'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QRhi, NoneType)):
      raise TypeException('m_rhi', value, QRhi, NoneType)
    #  writes the data member QRhi * QBackingStoreRhiSupport::m_rhi
    self.uglySide.call(
        'ritual_set_23QBackingStoreRhiSupport5m_rhi', self._addressOf(value),
    )

  @m_openGLFallbackSurface.SET
  def _setM_openGLFallbackSurface(self, value: QOffscreenSurface) -> None:
    """
    Writes Qt's data member 'QOffscreenSurface *
    QBackingStoreRhiSupport::m_openGLFallbackSurface'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOffscreenSurface
    if not isinstance(value, (QOffscreenSurface, NoneType)):
      raise TypeException(
          'm_openGLFallbackSurface', value, QOffscreenSurface, NoneType)
    #  writes the data member QOffscreenSurface *
    #      QBackingStoreRhiSupport::m_openGLFallbackSurface
    self.uglySide.call(
        'ritual_set_23QBackingStoreRhiSupport23m_openGLFallbackSurface',
        self._addressOf(value),
    )

  @overload(QSurfaceFormat)
  def setFormat(self, format: QSurfaceFormat) -> None:
    """
    Calls Qt's 'void QBackingStoreRhiSupport::setFormat(const QSurfaceFormat
    &format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbackingstorerhisupport.html#setFormat

    Parameters
    ----------

    format : QSurfaceFormat
      Passed on as a value: Qt reads the C++ QSurfaceFormat, which stays
      Python's own.
    """
    #  void QBackingStoreRhiSupport::setFormat(const QSurfaceFormat &format)
    self.uglySide.call(
        'ritual_ZN23QBackingStoreRhiSupport9setFormatERK14QSurfaceFormat',
        self._valueOf(format),
    )

  @overload(QWindow)
  @overload(NoneType)
  def setWindow(self, window: Optional[QWindow]) -> None:
    """
    Calls Qt's 'void QBackingStoreRhiSupport::setWindow(QWindow *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbackingstorerhisupport.html#setWindow

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QBackingStoreRhiSupport::setWindow(QWindow *window)
    self.uglySide.call(
        'ritual_ZN23QBackingStoreRhiSupport9setWindowEP7QWindow',
        self._addressOf(window),
    )

  @overload(QPlatformBackingStoreRhiConfig)
  def setConfig(self, config: QPlatformBackingStoreRhiConfig) -> None:
    """
    Calls Qt's 'void QBackingStoreRhiSupport::setConfig(const
    QPlatformBackingStoreRhiConfig &config)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbackingstorerhisupport.html#setConfig

    Parameters
    ----------

    config : QPlatformBackingStoreRhiConfig
      Passed on as a value: Qt reads the C++ QPlatformBackingStoreRhiConfig,
      which stays Python's own.
    """
    #  void QBackingStoreRhiSupport::setConfig(const
    #      QPlatformBackingStoreRhiConfig &config)
    self.uglySide.call(
        'ritual_ZN23QBackingStoreRhiSupport9setConfigERK30QPlatformBackingS'
        'toreRhiConfig',
        self._valueOf(config),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QBackingStoreRhiSupport:
    """
    Gives a new QBackingStoreRhiSupport made by Qt's copy constructor: a C++
    QBackingStoreRhiSupport of its own, which Python owns, holding what this
    one holds.
    """
    return QBackingStoreRhiSupport(self)

  def __deepcopy__(self, memo: dict) -> QBackingStoreRhiSupport:
    """As '__copy__': C++ copies a QBackingStoreRhiSupport whole."""
    return QBackingStoreRhiSupport(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QBackingStoreRhiSupport::QBackingStoreRhiSupport()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbackingstorerhisupport.html
    """
    #  QBackingStoreRhiSupport::QBackingStoreRhiSupport()
    self._noteCreation(QBackingStoreRhiSupport, lambda: Rituals.call(
        'ritual_ZN23QBackingStoreRhiSupportC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QBackingStoreRhiSupport) -> None:
    """
    Notes what was given, for Qt's
    'QBackingStoreRhiSupport::QBackingStoreRhiSupport(const
    QBackingStoreRhiSupport &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbackingstorerhisupport.html

    Parameters
    ----------

    other : QBackingStoreRhiSupport
      Passed on as a value: Qt reads the C++ QBackingStoreRhiSupport, which
      stays Python's own.
    """
    #  QBackingStoreRhiSupport::QBackingStoreRhiSupport(const
    #      QBackingStoreRhiSupport &other)
    self._noteCreation(QBackingStoreRhiSupport, lambda: Rituals.call(
        'ritual_ZN23QBackingStoreRhiSupportC1ERKS_', self._valueOf(other),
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

  def reset(self) -> None:
    """
    Calls Qt's 'void QBackingStoreRhiSupport::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qbackingstorerhisupport.html#reset
    """
    #  void QBackingStoreRhiSupport::reset()
    self.uglySide.call('ritual_ZN23QBackingStoreRhiSupport5resetEv')

  def create(self) -> bool:
    """
    Calls Qt's 'bool QBackingStoreRhiSupport::create()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbackingstorerhisupport.html#create
    """
    #  bool QBackingStoreRhiSupport::create()
    return self.uglySide.call('ritual_ZN23QBackingStoreRhiSupport6createEv')

  @overload(QWindow)
  @overload(NoneType)
  def swapChainForWindow(
      self,
      window: Optional[QWindow],
  ) -> Optional[QRhiSwapChain]:
    """
    Calls Qt's 'QRhiSwapChain
    *QBackingStoreRhiSupport::swapChainForWindow(QWindow *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbackingstorerhisupport.html#swapChainForWindow

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QRhiSwapChain]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiSwapChain *QBackingStoreRhiSupport::swapChainForWindow(QWindow
    #      *window)
    address = self.uglySide.call(
        'ritual_ZN23QBackingStoreRhiSupport18swapChainForWindowEP7QWindow',
        self._addressOf(window),
    )
    from . import QRhiSwapChain
    return QRhiSwapChain._cuteAt(address)

  @staticmethod
  def checkForceRhi(*__, **_) -> Never:
    """
    Qt's 'bool
    QBackingStoreRhiSupport::checkForceRhi(QPlatformBackingStoreRhiConfig
    *outConfig, QSurface::SurfaceType *outType)': names
    'QSurface::SurfaceType', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QBackingStoreRhiSupport.checkForceRhi' has no cute function yet. "
        "Qt's 'bool "
        "QBackingStoreRhiSupport::checkForceRhi(QPlatformBackingStoreRhiConf"
        "ig *outConfig, QSurface::SurfaceType *outType)': names "
        "'QSurface::SurfaceType', which has no cute class yet.")
