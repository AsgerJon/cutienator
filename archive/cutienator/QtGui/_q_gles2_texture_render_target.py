"""
QGles2TextureRenderTarget binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QGles2TextureRenderTarget to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QRhiTextureRenderTarget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QSize
  from . import QRhiImplementation, QRhiRenderPassDescriptor
  from . import QRhiTextureRenderTargetDescription
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiImplementation = WAIT['QRhiImplementation']
  QRhiTextureRenderTargetDescription = WAIT['QRhiTextureRenderTargetDescription']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGles2TextureRenderTarget(QRhiTextureRenderTarget):
  """
  The cute side of Qt's QGles2TextureRenderTarget: a plain Python object
  standing in front of one C++ QGles2TextureRenderTarget.

  It is built on the cute 'QRhiTextureRenderTarget', as Qt's
  QGles2TextureRenderTarget is built on Qt's QRhiTextureRenderTarget, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QGles2TextureRenderTarget that has a ritual and that
  Python can call so far, 6 names in all: 'destroy', 'pixelSize',
  'devicePixelRatio', 'sampleCount', 'newCompatibleRenderPassDescriptor',
  'create'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's QGles2TextureRenderTarget that Python can read are
  attributes, 3 in all: 'd', 'framebuffer', 'nonMsaaThrowawayDepthTexture';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGles2TextureRenderTarget::~QGles2TextureRenderTarget()': the
    destructor: Python never removes a C++ QGles2TextureRenderTarget.

  What to expect
  --------------

  - The C++ QGles2TextureRenderTarget is created at the first use, not by
    'QGles2TextureRenderTarget(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGles2TextureRenderTarget.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGles2TextureRenderTarget'

  #  A C++ QGles2TextureRenderTarget Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGles2TextureRenderTarget'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGles2TextureRenderTarget, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  d = Field()
  framebuffer = Field()
  nonMsaaThrowawayDepthTexture = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> QGles2RenderTargetData:
    """
    Reads Qt's data member 'QGles2RenderTargetData
    QGles2TextureRenderTarget::d' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QGles2TextureRenderTarget. It keeps this object alive while it is held.
    """
    #  reads the data member QGles2RenderTargetData
    #      QGles2TextureRenderTarget::d
    address = self.uglySide.call('ritual_get_25QGles2TextureRenderTarget1d')
    from . import QGles2RenderTargetData
    return QGles2RenderTargetData._cuteInside(address, self)

  @framebuffer.GET
  def _getFramebuffer(self) -> int:
    """
    Reads Qt's data member 'GLuint QGles2TextureRenderTarget::framebuffer'.
    """
    #  reads the data member GLuint QGles2TextureRenderTarget::framebuffer
    return self.uglySide.call(
        'ritual_get_25QGles2TextureRenderTarget11framebuffer',
    )

  @nonMsaaThrowawayDepthTexture.GET
  def _getNonMsaaThrowawayDepthTexture(self) -> int:
    """
    Reads Qt's data member 'GLuint
    QGles2TextureRenderTarget::nonMsaaThrowawayDepthTexture'.
    """
    #  reads the data member GLuint
    #      QGles2TextureRenderTarget::nonMsaaThrowawayDepthTexture
    return self.uglySide.call(
        'ritual_get_25QGles2TextureRenderTarget28nonMsaaThrowawayDepthTextu'
        're',
    )

  def pixelSize(self) -> QSize:
    """
    Calls Qt's 'QSize QGles2TextureRenderTarget::pixelSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2texturerendertarget.html#pixelSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QGles2TextureRenderTarget::pixelSize() const
    ritual = 'ritual_ZNK25QGles2TextureRenderTarget9pixelSizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK25QGles2TextureRenderTarget9pixelSizeEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def devicePixelRatio(self) -> float:
    """
    Calls Qt's 'float QGles2TextureRenderTarget::devicePixelRatio() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2texturerendertarget.html#devicePixelRatio
    """
    #  float QGles2TextureRenderTarget::devicePixelRatio() const
    ritual = 'ritual_ZNK25QGles2TextureRenderTarget16devicePixelRatioEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK25QGles2TextureRenderTarget16devicePixelRatioEv')
    return self.uglySide.call(ritual)

  def sampleCount(self) -> int:
    """
    Calls Qt's 'int QGles2TextureRenderTarget::sampleCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2texturerendertarget.html#sampleCount
    """
    #  int QGles2TextureRenderTarget::sampleCount() const
    ritual = 'ritual_ZNK25QGles2TextureRenderTarget11sampleCountEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK25QGles2TextureRenderTarget11sampleCountEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: QGles2RenderTargetData) -> None:
    """
    Writes Qt's data member 'QGles2RenderTargetData
    QGles2TextureRenderTarget::d'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGles2RenderTargetData
    if not isinstance(value, QGles2RenderTargetData):
      raise TypeException('d', value, QGles2RenderTargetData)
    #  writes the data member QGles2RenderTargetData
    #      QGles2TextureRenderTarget::d
    self.uglySide.call(
        'ritual_set_25QGles2TextureRenderTarget1d', self._valueOf(value),
    )

  @framebuffer.SET
  def _setFramebuffer(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint QGles2TextureRenderTarget::framebuffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('framebuffer', value, int)
    #  writes the data member GLuint QGles2TextureRenderTarget::framebuffer
    self.uglySide.call(
        'ritual_set_25QGles2TextureRenderTarget11framebuffer', value,
    )

  @nonMsaaThrowawayDepthTexture.SET
  def _setNonMsaaThrowawayDepthTexture(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint
    QGles2TextureRenderTarget::nonMsaaThrowawayDepthTexture'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nonMsaaThrowawayDepthTexture', value, int)
    #  writes the data member GLuint
    #      QGles2TextureRenderTarget::nonMsaaThrowawayDepthTexture
    self.uglySide.call(
        'ritual_set_25QGles2TextureRenderTarget28nonMsaaThrowawayDepthTextu'
        're',
        value,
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

  @overload(
      QRhiImplementation, QRhiTextureRenderTargetDescription,
      QRhiTextureRenderTarget.Flags,
  )
  @overload(
      NoneType, QRhiTextureRenderTargetDescription,
      QRhiTextureRenderTarget.Flags,
  )
  def __init__(
      self,
      rhi: Optional[QRhiImplementation],
      desc: QRhiTextureRenderTargetDescription,
      flags: QRhiTextureRenderTarget.Flags,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QGles2TextureRenderTarget::QGles2TextureRenderTarget(QRhiImplementation
    *rhi, const QRhiTextureRenderTargetDescription &desc, Flags flags)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2texturerendertarget.html

    Parameters
    ----------

    rhi : Optional[QRhiImplementation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    desc : QRhiTextureRenderTargetDescription
      Passed on as a value: Qt reads the C++
      QRhiTextureRenderTargetDescription, which stays Python's own.

    flags : QRhiTextureRenderTarget.Flags
      Passed on as its number.
    """
    #  QGles2TextureRenderTarget::QGles2TextureRenderTarget(
    #      QRhiImplementation *rhi, const QRhiTextureRenderTargetDescription
    #      &desc, Flags flags)
    self._noteCreation(QGles2TextureRenderTarget, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN25QGles2TextureRenderTargetC1EP18QRhiImplementationRK34QR'
        'hiTextureRenderTargetDescription6QFlagsIN23QRhiTextureRenderTarget'
        '4FlagEE',
        self._addressOf(rhi), self._valueOf(desc), flags.value,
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

  def destroy(self) -> None:
    """
    Calls Qt's 'void QGles2TextureRenderTarget::destroy()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2texturerendertarget.html#destroy
    """
    #  void QGles2TextureRenderTarget::destroy()
    ritual = 'ritual_ZN25QGles2TextureRenderTarget7destroyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN25QGles2TextureRenderTarget7destroyEv'
    self.uglySide.call(ritual)

  def newCompatibleRenderPassDescriptor(
      self,
  ) -> Optional[QRhiRenderPassDescriptor]:
    """
    Calls Qt's 'QRhiRenderPassDescriptor
    *QGles2TextureRenderTarget::newCompatibleRenderPassDescriptor()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2texturerendertarget.html

    Returns
    -------

    Optional[QRhiRenderPassDescriptor]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiRenderPassDescriptor
    #      *QGles2TextureRenderTarget::newCompatibleRenderPassDescriptor()
    ritual = (
        'ritual_ZN25QGles2TextureRenderTarget33newCompatibleRenderPassDescr'
        'iptorEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QGles2TextureRenderTarget33newCompatibleRenderPas'
          'sDescriptorEv')
    address = self.uglySide.call(ritual)
    from . import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  def create(self) -> bool:
    """
    Calls Qt's 'bool QGles2TextureRenderTarget::create()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2texturerendertarget.html#create
    """
    #  bool QGles2TextureRenderTarget::create()
    ritual = 'ritual_ZN25QGles2TextureRenderTarget6createEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN25QGles2TextureRenderTarget6createEv'
    return self.uglySide.call(ritual)
