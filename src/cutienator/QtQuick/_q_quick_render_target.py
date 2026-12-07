"""
QQuickRenderTarget binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/qquickrendertarget.h, Qt 6.12.0. Changes made here are lost,
#  save '_fitVulkanHandle', '_fitVulkanInt', 'fromVulkanImage', written by
#  hand on 2026-12-06 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QSize
  from ..QtGui import QPaintDevice, QRhiRenderTarget, QRhiTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPaintDevice = WAIT['QPaintDevice']
  QRhiRenderTarget = WAIT['QRhiRenderTarget']
  QRhiTexture = WAIT['QRhiTexture']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickRenderTarget(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickRenderTarget: a plain Python object standing in
  front of one C++ QQuickRenderTarget.

  C++ hands a QQuickRenderTarget around as a copy, so every C++
  QQuickRenderTarget behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickRenderTarget that has a ritual and that Python
  can call so far, 17 names in all: 'isNull', 'devicePixelRatio',
  'setDevicePixelRatio', 'mirrorVertically', 'setMirrorVertically',
  'depthTexture', 'setDepthTexture', 'fromOpenGLTexture',
  'fromOpenGLRenderBuffer', 'fromMetalTexture', 'fromVulkanImage',
  'fromRhiRenderTarget', 'fromPaintDevice', 'detach', 'isEqual', '__eq__',
  '__ne__'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QQuickRenderTarget that Python can read are attributes, 1
  in all: 'd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickRenderTarget::~QQuickRenderTarget()': the destructor: Python
    removes its C++ QQuickRenderTarget by it, and has no other use for it.
  - Qt's 'QQuickRenderTarget &QQuickRenderTarget::operator=(const
    QQuickRenderTarget &other)': assignment: Python binds a name and has no
    operator for it.

  What to expect
  --------------

  - The C++ QQuickRenderTarget is created at the first use, not by
    'QQuickRenderTarget(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickRenderTarget back gives a copy the ritual made
    for Python, in a new cute QQuickRenderTarget.
  - 'fromVulkanImage' is written by hand, on its 3 rituals, one for each
    form Qt declares: a handle of Vulkan (VkImage) is its whole number, 0
    for VK_NULL_HANDLE, and an enum of Vulkan (VkImageLayout, VkFormat)
    its number; 'QQuickRenderTarget.fromVulkanImage(image, layout,
    pixelSize)', with 'format' after 'layout', or with all 8 arguments. A
    number too large for the C++ type raises 'OverflowError'.
  """

  #  The enums Qt writes inside QQuickRenderTarget, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Flag(CuteFlags, scoped=True):
    """
    The flags enum 'QQuickRenderTarget::Flag' of Qt, with the 1 names Qt
    gives in it. Qt names the type of its combinations
    'QQuickRenderTarget::Flags'. C++ keeps these names inside the enum, so
    the class that holds the enum does not have them.
    """

    MultisampleResolve = 0x1

  Flags = Flag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int, QSize)
  @overload(int, QSize, int)
  def fromOpenGLTexture(
      textureId: int,
      pixelSize: QSize,
      sampleCount: int = 1,
  ) -> QQuickRenderTarget:
    """
    Calls Qt's 'QQuickRenderTarget QQuickRenderTarget::fromOpenGLTexture(uint
    textureId, const QSize &pixelSize, int sampleCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendertarget.html#fromOpenGLTexture

    Parameters
    ----------

    textureId : int
      Passed on as it is.

    pixelSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    sampleCount : int
      Passed on as it is. May be left out, as in Qt: it is then 1.

    Returns
    -------

    QQuickRenderTarget
      A new cute QQuickRenderTarget around the copy Qt gave back. Python owns
      it.
    """
    #  QQuickRenderTarget QQuickRenderTarget::fromOpenGLTexture(uint
    #      textureId, const QSize &pixelSize, int sampleCount)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN18QQuickRenderTarget17fromOpenGLTextureEjRK5QSizei',
        textureId, CuteMixin._valueOf(pixelSize), sampleCount,
    )
    return QQuickRenderTarget._cuteOwning(address)

  @staticmethod
  @overload(int, int, QSize)
  @overload(int, int, QSize, int)
  def fromOpenGLTexture(
      textureId: int,
      format: int,
      pixelSize: QSize,
      sampleCount: int = 1,
  ) -> QQuickRenderTarget:
    """
    Calls Qt's 'QQuickRenderTarget QQuickRenderTarget::fromOpenGLTexture(uint
    textureId, uint format, const QSize &pixelSize, int sampleCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendertarget.html#fromOpenGLTexture

    Parameters
    ----------

    textureId : int
      Passed on as it is.

    format : int
      Passed on as it is.

    pixelSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    sampleCount : int
      Passed on as it is. May be left out, as in Qt: it is then 1.

    Returns
    -------

    QQuickRenderTarget
      A new cute QQuickRenderTarget around the copy Qt gave back. Python owns
      it.
    """
    #  QQuickRenderTarget QQuickRenderTarget::fromOpenGLTexture(uint
    #      textureId, uint format, const QSize &pixelSize, int sampleCount)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN18QQuickRenderTarget17fromOpenGLTextureEjjRK5QSizei',
        textureId, format, CuteMixin._valueOf(pixelSize), sampleCount,
    )
    return QQuickRenderTarget._cuteOwning(address)

  @staticmethod
  @overload(int, int, QSize, int, int, Flags)
  def fromOpenGLTexture(
      textureId: int,
      format: int,
      pixelSize: QSize,
      sampleCount: int,
      arraySize: int,
      flags: Flags,
  ) -> QQuickRenderTarget:
    """
    Calls Qt's 'QQuickRenderTarget QQuickRenderTarget::fromOpenGLTexture(uint
    textureId, uint format, QSize pixelSize, int sampleCount, int arraySize,
    Flags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendertarget.html#fromOpenGLTexture

    Parameters
    ----------

    textureId : int
      Passed on as it is.

    format : int
      Passed on as it is.

    pixelSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    sampleCount : int
      Passed on as it is.

    arraySize : int
      Passed on as it is.

    flags : Flags
      Passed on as its number.

    Returns
    -------

    QQuickRenderTarget
      A new cute QQuickRenderTarget around the copy Qt gave back. Python owns
      it.
    """
    #  QQuickRenderTarget QQuickRenderTarget::fromOpenGLTexture(uint
    #      textureId, uint format, QSize pixelSize, int sampleCount, int
    #      arraySize, Flags flags)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN18QQuickRenderTarget17fromOpenGLTextureEjj5QSizeii6QFlags'
        'INS_4FlagEE',
        textureId, format, CuteMixin._valueOf(pixelSize), sampleCount,
        arraySize, flags.value,
    )
    return QQuickRenderTarget._cuteOwning(address)

  @staticmethod
  @overload(int, QSize)
  @overload(int, QSize, int)
  def fromOpenGLRenderBuffer(
      renderbufferId: int,
      pixelSize: QSize,
      sampleCount: int = 1,
  ) -> QQuickRenderTarget:
    """
    Calls Qt's 'QQuickRenderTarget
    QQuickRenderTarget::fromOpenGLRenderBuffer(uint renderbufferId, const
    QSize &pixelSize, int sampleCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendertarget.html#fromOpenGLRenderBuffer

    Parameters
    ----------

    renderbufferId : int
      Passed on as it is.

    pixelSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    sampleCount : int
      Passed on as it is. May be left out, as in Qt: it is then 1.

    Returns
    -------

    QQuickRenderTarget
      A new cute QQuickRenderTarget around the copy Qt gave back. Python owns
      it.
    """
    #  QQuickRenderTarget QQuickRenderTarget::fromOpenGLRenderBuffer(uint
    #      renderbufferId, const QSize &pixelSize, int sampleCount)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN18QQuickRenderTarget22fromOpenGLRenderBufferEjRK5QSizei',
        renderbufferId, CuteMixin._valueOf(pixelSize), sampleCount,
    )
    return QQuickRenderTarget._cuteOwning(address)

  @staticmethod
  @overload(int, QSize)
  @overload(NoneType, QSize)
  @overload(int, QSize, int)
  @overload(NoneType, QSize, int)
  def fromMetalTexture(
      texture: Optional[int],
      pixelSize: QSize,
      sampleCount: int = 1,
  ) -> QQuickRenderTarget:
    """
    Calls Qt's 'QQuickRenderTarget
    QQuickRenderTarget::fromMetalTexture(MTLTexture *texture, const QSize
    &pixelSize, int sampleCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendertarget.html#fromMetalTexture

    Parameters
    ----------

    texture : Optional[int]
      The address of a 'MTLTexture', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    pixelSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    sampleCount : int
      Passed on as it is. May be left out, as in Qt: it is then 1.

    Returns
    -------

    QQuickRenderTarget
      A new cute QQuickRenderTarget around the copy Qt gave back. Python owns
      it.
    """
    #  QQuickRenderTarget QQuickRenderTarget::fromMetalTexture(MTLTexture
    #      *texture, const QSize &pixelSize, int sampleCount)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN18QQuickRenderTarget16fromMetalTextureEP10MTLTextureRK5QS'
        'izei',
        texture, CuteMixin._valueOf(pixelSize), sampleCount,
    )
    return QQuickRenderTarget._cuteOwning(address)

  @staticmethod
  @overload(int, int, QSize)
  @overload(NoneType, int, QSize)
  @overload(int, int, QSize, int)
  @overload(NoneType, int, QSize, int)
  def fromMetalTexture(
      texture: Optional[int],
      format: int,
      pixelSize: QSize,
      sampleCount: int = 1,
  ) -> QQuickRenderTarget:
    """
    Calls Qt's 'QQuickRenderTarget
    QQuickRenderTarget::fromMetalTexture(MTLTexture *texture, uint format,
    const QSize &pixelSize, int sampleCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendertarget.html#fromMetalTexture

    Parameters
    ----------

    texture : Optional[int]
      The address of a 'MTLTexture', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    format : int
      Passed on as it is.

    pixelSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    sampleCount : int
      Passed on as it is. May be left out, as in Qt: it is then 1.

    Returns
    -------

    QQuickRenderTarget
      A new cute QQuickRenderTarget around the copy Qt gave back. Python owns
      it.
    """
    #  QQuickRenderTarget QQuickRenderTarget::fromMetalTexture(MTLTexture
    #      *texture, uint format, const QSize &pixelSize, int sampleCount)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN18QQuickRenderTarget16fromMetalTextureEP10MTLTexturejRK5Q'
        'Sizei',
        texture, format, CuteMixin._valueOf(pixelSize), sampleCount,
    )
    return QQuickRenderTarget._cuteOwning(address)

  @staticmethod
  @overload(int, int, int, QSize, int, int, Flags)
  @overload(NoneType, int, int, QSize, int, int, Flags)
  def fromMetalTexture(
      texture: Optional[int],
      format: int,
      viewFormat: int,
      pixelSize: QSize,
      sampleCount: int,
      arraySize: int,
      flags: Flags,
  ) -> QQuickRenderTarget:
    """
    Calls Qt's 'QQuickRenderTarget
    QQuickRenderTarget::fromMetalTexture(MTLTexture *texture, uint format,
    uint viewFormat, QSize pixelSize, int sampleCount, int arraySize, Flags
    flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendertarget.html#fromMetalTexture

    Parameters
    ----------

    texture : Optional[int]
      The address of a 'MTLTexture', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    format : int
      Passed on as it is.

    viewFormat : int
      Passed on as it is.

    pixelSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    sampleCount : int
      Passed on as it is.

    arraySize : int
      Passed on as it is.

    flags : Flags
      Passed on as its number.

    Returns
    -------

    QQuickRenderTarget
      A new cute QQuickRenderTarget around the copy Qt gave back. Python owns
      it.
    """
    #  QQuickRenderTarget QQuickRenderTarget::fromMetalTexture(MTLTexture
    #      *texture, uint format, uint viewFormat, QSize pixelSize, int
    #      sampleCount, int arraySize, Flags flags)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN18QQuickRenderTarget16fromMetalTextureEP10MTLTexturejj5QS'
        'izeii6QFlagsINS_4FlagEE',
        texture, format, viewFormat, CuteMixin._valueOf(pixelSize),
        sampleCount, arraySize, flags.value,
    )
    return QQuickRenderTarget._cuteOwning(address)

  @staticmethod
  @overload(QRhiRenderTarget)
  @overload(NoneType)
  def fromRhiRenderTarget(
      renderTarget: Optional[QRhiRenderTarget],
  ) -> QQuickRenderTarget:
    """
    Calls Qt's 'QQuickRenderTarget
    QQuickRenderTarget::fromRhiRenderTarget(QRhiRenderTarget *renderTarget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendertarget.html#fromRhiRenderTarget

    Parameters
    ----------

    renderTarget : Optional[QRhiRenderTarget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQuickRenderTarget
      A new cute QQuickRenderTarget around the copy Qt gave back. Python owns
      it.
    """
    #  QQuickRenderTarget
    #      QQuickRenderTarget::fromRhiRenderTarget(QRhiRenderTarget
    #      *renderTarget)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN18QQuickRenderTarget19fromRhiRenderTargetEP16QRhiRenderTa'
        'rget',
        CuteMixin._addressOf(renderTarget),
    )
    return QQuickRenderTarget._cuteOwning(address)

  @staticmethod
  @overload(QPaintDevice)
  @overload(NoneType)
  def fromPaintDevice(device: Optional[QPaintDevice]) -> QQuickRenderTarget:
    """
    Calls Qt's 'QQuickRenderTarget
    QQuickRenderTarget::fromPaintDevice(QPaintDevice *device)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendertarget.html#fromPaintDevice

    Parameters
    ----------

    device : Optional[QPaintDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQuickRenderTarget
      A new cute QQuickRenderTarget around the copy Qt gave back. Python owns
      it.
    """
    #  QQuickRenderTarget QQuickRenderTarget::fromPaintDevice(QPaintDevice
    #      *device)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN18QQuickRenderTarget15fromPaintDeviceEP12QPaintDevice',
        CuteMixin._addressOf(device, 'QPaintDevice'),
    )
    return QQuickRenderTarget._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickRenderTarget'

  #  Qt's '~QQuickRenderTarget()'. Naming it makes this a value class: Python
  #  owns every C++ QQuickRenderTarget behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QQuickRenderTargetD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickRenderTarget, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[QQuickRenderTargetPrivate]:
    """
    Reads Qt's data member 'QQuickRenderTargetPrivate *
    QQuickRenderTarget::d'.
    """
    #  reads the data member QQuickRenderTargetPrivate *
    #      QQuickRenderTarget::d
    address = self.uglySide.call('ritual_get_18QQuickRenderTarget1d')
    from . import QQuickRenderTargetPrivate
    return QQuickRenderTargetPrivate._cuteAt(address)

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QQuickRenderTarget::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickrendertarget.html#isNull
    """
    #  bool QQuickRenderTarget::isNull() const
    return self.uglySide.call('ritual_ZNK18QQuickRenderTarget6isNullEv')

  def devicePixelRatio(self) -> float:
    """
    Calls Qt's 'qreal QQuickRenderTarget::devicePixelRatio() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendertarget.html#devicePixelRatio
    """
    #  qreal QQuickRenderTarget::devicePixelRatio() const
    return self.uglySide.call(
        'ritual_ZNK18QQuickRenderTarget16devicePixelRatioEv',
    )

  def mirrorVertically(self) -> bool:
    """
    Calls Qt's 'bool QQuickRenderTarget::mirrorVertically() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendertarget.html#mirrorVertically
    """
    #  bool QQuickRenderTarget::mirrorVertically() const
    return self.uglySide.call(
        'ritual_ZNK18QQuickRenderTarget16mirrorVerticallyEv',
    )

  def depthTexture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QQuickRenderTarget::depthTexture() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendertarget.html#depthTexture

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QQuickRenderTarget::depthTexture() const
    address = self.uglySide.call(
        'ritual_ZNK18QQuickRenderTarget12depthTextureEv',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @overload(THIS)
  def isEqual(self, other: QQuickRenderTarget) -> bool:
    """
    Calls Qt's 'bool QQuickRenderTarget::isEqual(const QQuickRenderTarget
    &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickrendertarget.html#isEqual

    Parameters
    ----------

    other : QQuickRenderTarget
      Passed on as a value: Qt reads the C++ QQuickRenderTarget, which stays
      Python's own.
    """
    #  bool QQuickRenderTarget::isEqual(const QQuickRenderTarget &other)
    #      const
    return self.uglySide.call(
        'ritual_ZNK18QQuickRenderTarget7isEqualERKS_', self._valueOf(other),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: QQuickRenderTargetPrivate) -> None:
    """
    Writes Qt's data member 'QQuickRenderTargetPrivate *
    QQuickRenderTarget::d'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QQuickRenderTargetPrivate
    if not isinstance(value, (QQuickRenderTargetPrivate, NoneType)):
      raise TypeException('d', value, QQuickRenderTargetPrivate, NoneType)
    #  writes the data member QQuickRenderTargetPrivate *
    #      QQuickRenderTarget::d
    self.uglySide.call(
        'ritual_set_18QQuickRenderTarget1d', self._addressOf(value),
    )

  @overload(float)
  def setDevicePixelRatio(self, ratio: float) -> None:
    """
    Calls Qt's 'void QQuickRenderTarget::setDevicePixelRatio(qreal ratio)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendertarget.html#setDevicePixelRatio

    Parameters
    ----------

    ratio : float
      Passed on as it is.
    """
    #  void QQuickRenderTarget::setDevicePixelRatio(qreal ratio)
    self.uglySide.call(
        'ritual_ZN18QQuickRenderTarget19setDevicePixelRatioEd', ratio,
    )

  @overload(bool)
  def setMirrorVertically(self, enable: bool) -> None:
    """
    Calls Qt's 'void QQuickRenderTarget::setMirrorVertically(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendertarget.html#setMirrorVertically

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QQuickRenderTarget::setMirrorVertically(bool enable)
    self.uglySide.call(
        'ritual_ZN18QQuickRenderTarget19setMirrorVerticallyEb', enable,
    )

  @overload(QRhiTexture)
  @overload(NoneType)
  def setDepthTexture(self, texture: Optional[QRhiTexture]) -> None:
    """
    Calls Qt's 'void QQuickRenderTarget::setDepthTexture(QRhiTexture
    *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendertarget.html#setDepthTexture

    Parameters
    ----------

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickRenderTarget::setDepthTexture(QRhiTexture *texture)
    self.uglySide.call(
        'ritual_ZN18QQuickRenderTarget15setDepthTextureEP11QRhiTexture',
        self._addressOf(texture),
    )

  @staticmethod
  def _fitVulkanHandle(image: int) -> int:
    """
    Gives 'image' back where it fits a handle of Vulkan such as VkImage,
    which has 64 bits without a sign (a pointer where addresses have 64
    bits, as on every system Qt 6 runs on), 0 being VK_NULL_HANDLE. The
    rituals of 'fromVulkanImage' take the handle as the address C++ holds
    it in. Written by hand, for 'fromVulkanImage'.

    Raises
    ------

    OverflowError
      'image' is below 0 or above 2**64 - 1.
    """
    if not 0 <= image < 2 ** 64:
      infoSpec = """A handle of Vulkan has 64 bits without a sign, from 0
      to 2**64 - 1, and %d is not one."""
      raise OverflowError(' '.join((infoSpec % image).split()))
    return image

  @staticmethod
  def _fitVulkanInt(name: str, value: int) -> int:
    """
    Gives 'value' back where it fits C's 'int', as an enum of Vulkan
    (VkImageLayout, VkFormat) and the counts Qt takes as 'int' do; C++
    would cut a larger number short. 'name' is the name of the argument,
    for the message. Written by hand, for 'fromVulkanImage'.

    Raises
    ------

    OverflowError
      'value' is below -2**31 or above 2**31 - 1.
    """
    if not -2 ** 31 <= value < 2 ** 31:
      infoSpec = """Qt takes '%s' as a number of C's 'int', from -2**31 to
      2**31 - 1, and %d is not one."""
      raise OverflowError(' '.join((infoSpec % (name, value)).split()))
    return value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickRenderTarget:
    """
    Gives a new QQuickRenderTarget made by Qt's copy constructor: a C++
    QQuickRenderTarget of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickRenderTarget(self)

  def __deepcopy__(self, memo: dict) -> QQuickRenderTarget:
    """As '__copy__': C++ copies a QQuickRenderTarget whole."""
    return QQuickRenderTarget(self)

  @overload(THIS)
  def __eq__(self, rhs: QQuickRenderTarget) -> bool:
    """
    Calls Qt's 'bool operator==(const QQuickRenderTarget &lhs, const
    QQuickRenderTarget &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickrendertarget.html#operator==

    Parameters
    ----------

    rhs : QQuickRenderTarget
      Passed on as a value: Qt reads the C++ QQuickRenderTarget, which stays
      Python's own.
    """
    #  bool operator==(const QQuickRenderTarget &lhs, const
    #      QQuickRenderTarget &rhs)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZeqRK18QQuickRenderTargetS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QQuickRenderTarget) -> bool:
    """
    Calls Qt's 'bool operator!=(const QQuickRenderTarget &lhs, const
    QQuickRenderTarget &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickrendertarget.html#operator!=

    Parameters
    ----------

    rhs : QQuickRenderTarget
      Passed on as a value: Qt reads the C++ QQuickRenderTarget, which stays
      Python's own.
    """
    #  bool operator!=(const QQuickRenderTarget &lhs, const
    #      QQuickRenderTarget &rhs)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZneRK18QQuickRenderTargetS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickRenderTarget::QQuickRenderTarget()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendertarget.html#QQuickRenderTarget
    """
    #  QQuickRenderTarget::QQuickRenderTarget()
    self._noteCreation(QQuickRenderTarget, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN18QQuickRenderTargetC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickRenderTarget) -> None:
    """
    Notes what was given, for Qt's
    'QQuickRenderTarget::QQuickRenderTarget(const QQuickRenderTarget
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendertarget.html#QQuickRenderTarget

    Parameters
    ----------

    other : QQuickRenderTarget
      Passed on as a value: Qt reads the C++ QQuickRenderTarget, which stays
      Python's own.
    """
    #  QQuickRenderTarget::QQuickRenderTarget(const QQuickRenderTarget
    #      &other)
    self._noteCreation(QQuickRenderTarget, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN18QQuickRenderTargetC1ERKS_',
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

  def detach(self) -> None:
    """
    Calls Qt's 'void QQuickRenderTarget::detach()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickrendertarget.html#detach
    """
    #  void QQuickRenderTarget::detach()
    self.uglySide.call('ritual_ZN18QQuickRenderTarget6detachEv')

  @staticmethod
  @overload(int, int, QSize)
  @overload(int, int, QSize, int)
  def fromVulkanImage(
      image: int,
      layout: int,
      pixelSize: QSize,
      sampleCount: int = 1,
  ) -> QQuickRenderTarget:
    """
    Calls Qt's 'QQuickRenderTarget QQuickRenderTarget::fromVulkanImage(
    VkImage image, VkImageLayout layout, const QSize &pixelSize, int
    sampleCount)'. Written by hand, on its ritual: the handle crosses as
    the address C++ holds it in, the layout as the address of a number of
    C's 'int' made for the call; see '_fitVulkanHandle' and
    '_fitVulkanInt'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendertarget.html#fromVulkanImage

    Parameters
    ----------

    image : int
      The whole number of the handle of the VkImage, 0 for VK_NULL_HANDLE.
      The render target refers to the image and never owns it. Qt takes
      its format to be VK_FORMAT_R8G8B8A8_UNORM.

    layout : int
      The number of the VkImageLayout the image is in now, as 2 for
      VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL.

    pixelSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's
      own.

    sampleCount : int
      Passed on as it is. May be left out, as in Qt: it is then 1.

    Returns
    -------

    QQuickRenderTarget
      A new cute QQuickRenderTarget around the copy Qt gave back. Python
      owns it. A null one, with Qt's warning, for VK_NULL_HANDLE or an
      empty size, as Qt gives.

    Raises
    ------

    OverflowError
      'image' does not fit the 64 bits of a handle of Vulkan, or 'layout'
      or 'sampleCount' does not fit C's 'int'.
    """
    #  QQuickRenderTarget QQuickRenderTarget::fromVulkanImage(VkImage image,
    #      VkImageLayout layout, const QSize &pixelSize, int sampleCount)
    import ctypes
    image = QQuickRenderTarget._fitVulkanHandle(image)
    heldLayout = ctypes.c_int32(
        QQuickRenderTarget._fitVulkanInt('layout', layout))
    sampleCount = QQuickRenderTarget._fitVulkanInt(
        'sampleCount', sampleCount)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN18QQuickRenderTarget15fromVulkanImageEP9VkImage_T13VkIma'
        'geLayoutRK5QSizei',
        image, ctypes.addressof(heldLayout), CuteMixin._valueOf(pixelSize),
        sampleCount,
    )
    return QQuickRenderTarget._cuteOwning(address)

  @staticmethod
  @overload(int, int, int, QSize)
  @overload(int, int, int, QSize, int)
  def fromVulkanImage(
      image: int,
      layout: int,
      format: int,
      pixelSize: QSize,
      sampleCount: int = 1,
  ) -> QQuickRenderTarget:
    """
    Calls Qt's 'QQuickRenderTarget QQuickRenderTarget::fromVulkanImage(
    VkImage image, VkImageLayout layout, VkFormat format, const QSize
    &pixelSize, int sampleCount)'. Written by hand, on its ritual: the
    handle crosses as the address C++ holds it in, the layout and the
    format each as the address of a number of C's 'int' made for the
    call; see '_fitVulkanHandle' and '_fitVulkanInt'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendertarget.html#fromVulkanImage

    Parameters
    ----------

    image : int
      The whole number of the handle of the VkImage, 0 for VK_NULL_HANDLE.
      The render target refers to the image and never owns it.

    layout : int
      The number of the VkImageLayout the image is in now, as 2 for
      VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL.

    format : int
      The number of the VkFormat of the image, as 37 for
      VK_FORMAT_R8G8B8A8_UNORM.

    pixelSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's
      own.

    sampleCount : int
      Passed on as it is. May be left out, as in Qt: it is then 1.

    Returns
    -------

    QQuickRenderTarget
      A new cute QQuickRenderTarget around the copy Qt gave back. Python
      owns it. A null one, with Qt's warning, for VK_NULL_HANDLE or an
      empty size, as Qt gives.

    Raises
    ------

    OverflowError
      'image' does not fit the 64 bits of a handle of Vulkan, or 'layout',
      'format' or 'sampleCount' does not fit C's 'int'.
    """
    #  QQuickRenderTarget QQuickRenderTarget::fromVulkanImage(VkImage image,
    #      VkImageLayout layout, VkFormat format, const QSize &pixelSize, int
    #      sampleCount)
    import ctypes
    image = QQuickRenderTarget._fitVulkanHandle(image)
    heldLayout = ctypes.c_int32(
        QQuickRenderTarget._fitVulkanInt('layout', layout))
    heldFormat = ctypes.c_int32(
        QQuickRenderTarget._fitVulkanInt('format', format))
    sampleCount = QQuickRenderTarget._fitVulkanInt(
        'sampleCount', sampleCount)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN18QQuickRenderTarget15fromVulkanImageEP9VkImage_T13VkIma'
        'geLayout8VkFormatRK5QSizei',
        image, ctypes.addressof(heldLayout), ctypes.addressof(heldFormat),
        CuteMixin._valueOf(pixelSize), sampleCount,
    )
    return QQuickRenderTarget._cuteOwning(address)

  @staticmethod
  @overload(int, int, int, int, QSize, int, int, Flags)
  def fromVulkanImage(
      image: int,
      layout: int,
      format: int,
      viewFormat: int,
      pixelSize: QSize,
      sampleCount: int,
      arraySize: int,
      flags: Flags,
  ) -> QQuickRenderTarget:
    """
    Calls Qt's 'QQuickRenderTarget QQuickRenderTarget::fromVulkanImage(
    VkImage image, VkImageLayout layout, VkFormat format, VkFormat
    viewFormat, QSize pixelSize, int sampleCount, int arraySize, Flags
    flags)'. Written by hand, on its ritual: the handle crosses as the
    address C++ holds it in, the layout and the two formats each as the
    address of a number of C's 'int' made for the call; see
    '_fitVulkanHandle' and '_fitVulkanInt'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendertarget.html#fromVulkanImage

    Parameters
    ----------

    image : int
      The whole number of the handle of the VkImage, 0 for VK_NULL_HANDLE.
      The render target refers to the image and never owns it.

    layout : int
      The number of the VkImageLayout the image is in now, as 2 for
      VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL.

    format : int
      The number of the VkFormat of the image, as 43 for
      VK_FORMAT_R8G8B8A8_SRGB.

    viewFormat : int
      The number of the VkFormat the image is drawn into as, usually
      'format', as 37 for VK_FORMAT_R8G8B8A8_UNORM.

    pixelSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's
      own.

    sampleCount : int
      Passed on as it is.

    arraySize : int
      The number of layers; above 1 the render target is a texture array,
      for multiview drawing. Passed on as it is.

    flags : Flags
      Passed on as its number.

    Returns
    -------

    QQuickRenderTarget
      A new cute QQuickRenderTarget around the copy Qt gave back. Python
      owns it. A null one, with Qt's warning, for VK_NULL_HANDLE or an
      empty size, as Qt gives.

    Raises
    ------

    OverflowError
      'image' does not fit the 64 bits of a handle of Vulkan, or 'layout',
      'format', 'viewFormat', 'sampleCount' or 'arraySize' does not fit
      C's 'int'.
    """
    #  QQuickRenderTarget QQuickRenderTarget::fromVulkanImage(VkImage image,
    #      VkImageLayout layout, VkFormat format, VkFormat viewFormat, QSize
    #      pixelSize, int sampleCount, int arraySize, Flags flags)
    import ctypes
    image = QQuickRenderTarget._fitVulkanHandle(image)
    heldLayout = ctypes.c_int32(
        QQuickRenderTarget._fitVulkanInt('layout', layout))
    heldFormat = ctypes.c_int32(
        QQuickRenderTarget._fitVulkanInt('format', format))
    heldViewFormat = ctypes.c_int32(
        QQuickRenderTarget._fitVulkanInt('viewFormat', viewFormat))
    sampleCount = QQuickRenderTarget._fitVulkanInt(
        'sampleCount', sampleCount)
    arraySize = QQuickRenderTarget._fitVulkanInt('arraySize', arraySize)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN18QQuickRenderTarget15fromVulkanImageEP9VkImage_T13VkIma'
        'geLayout8VkFormatS3_5QSizeii6QFlagsINS_4FlagEE',
        image, ctypes.addressof(heldLayout), ctypes.addressof(heldFormat),
        ctypes.addressof(heldViewFormat), CuteMixin._valueOf(pixelSize),
        sampleCount, arraySize, flags.value,
    )
    return QQuickRenderTarget._cuteOwning(address)
