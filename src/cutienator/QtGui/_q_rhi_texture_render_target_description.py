"""
QRhiTextureRenderTargetDescription binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost,
#  save 'setColorAttachments', written by hand on 2026-12-06 and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from collections.abc import Iterable
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QRhiColorAttachment, QRhiRenderBuffer, QRhiShadingRateMap
  from . import QRhiTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiColorAttachment = WAIT['QRhiColorAttachment']
  QRhiRenderBuffer = WAIT['QRhiRenderBuffer']
  QRhiShadingRateMap = WAIT['QRhiShadingRateMap']
  QRhiTexture = WAIT['QRhiTexture']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRhiTextureRenderTargetDescription(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiTextureRenderTargetDescription: a plain Python
  object standing in front of one C++ QRhiTextureRenderTargetDescription.

  C++ hands a QRhiTextureRenderTargetDescription around as a copy, so every
  C++ QRhiTextureRenderTargetDescription behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QRhiTextureRenderTargetDescription that has a ritual
  and that Python can call so far, 15 names in all: 'setColorAttachments',
  'cbeginColorAttachments', 'cendColorAttachments', 'colorAttachmentAt',
  'colorAttachmentCount', 'depthStencilBuffer', 'setDepthStencilBuffer',
  'depthTexture', 'setDepthTexture', 'depthLayer', 'setDepthLayer',
  'depthResolveTexture', 'setDepthResolveTexture', 'shadingRateMap',
  'setShadingRateMap'. It can be made from Python, in 5 ways; see '__init__'.
  The data members of Qt's QRhiTextureRenderTargetDescription that Python can
  read are attributes, 5 in all: 'm_depthStencilBuffer', 'm_depthTexture',
  'm_depthResolveTexture', 'm_shadingRateMap', 'm_depthLayer'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QRhiTextureRenderTargetDescription::setColorAttachments(std::
    initializer_list<QRhiColorAttachment> list)': its ritual is not called:
    'setColorAttachments' takes one iterable of Python for this form too, by
    the ritual written by hand.
  - Qt's
    'QRhiTextureRenderTargetDescription::~QRhiTextureRenderTargetDescription(
    )': the destructor: Python removes its C++
    QRhiTextureRenderTargetDescription by it, and has no other use for it.

  What has no ritual
  ------------------

  None of the 22 functions Qt declares: its 1 template,
  'setColorAttachments', has a ritual written by hand.

  What to expect
  --------------

  - The C++ QRhiTextureRenderTargetDescription is created at the first use,
    not by 'QRhiTextureRenderTargetDescription(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiTextureRenderTargetDescription back gives a copy
    the ritual made for Python, in a new cute
    QRhiTextureRenderTargetDescription.
  - Qt's template taking a pair of iterators, 'setColorAttachments', is
    written by hand: the pair is one iterable of Python, as
    'setColorAttachments(first, last)' is 'setColorAttachments([a, b])', and
    the list in braces of C++ is called the same way. What is no iterable,
    or holds anything but objects of the class Qt takes, is refused with
    'TypeException' and never reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiTextureRenderTargetDescription'

  #  What C++ makes a QRhiTextureRenderTargetDescription of, unasked, where a
  #  QRhiTextureRenderTargetDescription is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QRhiTextureRenderTargetDescription is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QRhiColorAttachment',)

  #  Qt's '~QRhiTextureRenderTargetDescription()'. Naming it makes this a
  #  value class: Python owns every C++ QRhiTextureRenderTargetDescription
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN34QRhiTextureRenderTargetDescriptionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiTextureRenderTargetDescription, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_depthStencilBuffer = Field()
  m_depthTexture = Field()
  m_depthResolveTexture = Field()
  m_shadingRateMap = Field()
  m_depthLayer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_depthStencilBuffer.GET
  def _getM_depthStencilBuffer(self) -> Optional[QRhiRenderBuffer]:
    """
    Reads Qt's data member 'QRhiRenderBuffer *
    QRhiTextureRenderTargetDescription::m_depthStencilBuffer'.
    """
    #  reads the data member QRhiRenderBuffer *
    #      QRhiTextureRenderTargetDescription::m_depthStencilBuffer
    address = self.uglySide.call(
        'ritual_get_34QRhiTextureRenderTargetDescription20m_depthStencilBuf'
        'fer',
    )
    from . import QRhiRenderBuffer
    return QRhiRenderBuffer._cuteAt(address)

  @m_depthTexture.GET
  def _getM_depthTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QRhiTextureRenderTargetDescription::m_depthTexture'.
    """
    #  reads the data member QRhiTexture *
    #      QRhiTextureRenderTargetDescription::m_depthTexture
    address = self.uglySide.call(
        'ritual_get_34QRhiTextureRenderTargetDescription14m_depthTexture',
    )
    from . import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_depthResolveTexture.GET
  def _getM_depthResolveTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QRhiTextureRenderTargetDescription::m_depthResolveTexture'.
    """
    #  reads the data member QRhiTexture *
    #      QRhiTextureRenderTargetDescription::m_depthResolveTexture
    address = self.uglySide.call(
        'ritual_get_34QRhiTextureRenderTargetDescription21m_depthResolveTex'
        'ture',
    )
    from . import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_shadingRateMap.GET
  def _getM_shadingRateMap(self) -> Optional[QRhiShadingRateMap]:
    """
    Reads Qt's data member 'QRhiShadingRateMap *
    QRhiTextureRenderTargetDescription::m_shadingRateMap'.
    """
    #  reads the data member QRhiShadingRateMap *
    #      QRhiTextureRenderTargetDescription::m_shadingRateMap
    address = self.uglySide.call(
        'ritual_get_34QRhiTextureRenderTargetDescription16m_shadingRateMap',
    )
    from . import QRhiShadingRateMap
    return QRhiShadingRateMap._cuteAt(address)

  @m_depthLayer.GET
  def _getM_depthLayer(self) -> int:
    """
    Reads Qt's data member 'int
    QRhiTextureRenderTargetDescription::m_depthLayer'.
    """
    #  reads the data member int
    #      QRhiTextureRenderTargetDescription::m_depthLayer
    return self.uglySide.call(
        'ritual_get_34QRhiTextureRenderTargetDescription12m_depthLayer',
    )

  def cbeginColorAttachments(self) -> Optional[QRhiColorAttachment]:
    """
    Calls Qt's 'const QRhiColorAttachment
    *QRhiTextureRenderTargetDescription::cbeginColorAttachments() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertargetdescription.html

    Returns
    -------

    Optional[QRhiColorAttachment]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiColorAttachment
    #      *QRhiTextureRenderTargetDescription::cbeginColorAttachments()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK34QRhiTextureRenderTargetDescription22cbeginColorAttachm'
        'entsEv',
    )
    from . import QRhiColorAttachment
    return QRhiColorAttachment._cuteAt(address)

  def cendColorAttachments(self) -> Optional[QRhiColorAttachment]:
    """
    Calls Qt's 'const QRhiColorAttachment
    *QRhiTextureRenderTargetDescription::cendColorAttachments() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertargetdescription.html

    Returns
    -------

    Optional[QRhiColorAttachment]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiColorAttachment
    #      *QRhiTextureRenderTargetDescription::cendColorAttachments() const
    address = self.uglySide.call(
        'ritual_ZNK34QRhiTextureRenderTargetDescription20cendColorAttachmen'
        'tsEv',
    )
    from . import QRhiColorAttachment
    return QRhiColorAttachment._cuteAt(address)

  @overload(int)
  def colorAttachmentAt(self, index: int) -> Optional[QRhiColorAttachment]:
    """
    Calls Qt's 'const QRhiColorAttachment
    *QRhiTextureRenderTargetDescription::colorAttachmentAt(qsizetype index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertargetdescription.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QRhiColorAttachment]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiColorAttachment
    #      *QRhiTextureRenderTargetDescription::colorAttachmentAt(qsizetype
    #      index) const
    address = self.uglySide.call(
        'ritual_ZNK34QRhiTextureRenderTargetDescription17colorAttachmentAtE'
        'x',
        index,
    )
    from . import QRhiColorAttachment
    return QRhiColorAttachment._cuteAt(address)

  def colorAttachmentCount(self) -> int:
    """
    Calls Qt's 'qsizetype
    QRhiTextureRenderTargetDescription::colorAttachmentCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertargetdescription.html
    """
    #  qsizetype QRhiTextureRenderTargetDescription::colorAttachmentCount()
    #      const
    return self.uglySide.call(
        'ritual_ZNK34QRhiTextureRenderTargetDescription20colorAttachmentCou'
        'ntEv',
    )

  def depthStencilBuffer(self) -> Optional[QRhiRenderBuffer]:
    """
    Calls Qt's 'QRhiRenderBuffer
    *QRhiTextureRenderTargetDescription::depthStencilBuffer() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertargetdescription.html

    Returns
    -------

    Optional[QRhiRenderBuffer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiRenderBuffer
    #      *QRhiTextureRenderTargetDescription::depthStencilBuffer() const
    address = self.uglySide.call(
        'ritual_ZNK34QRhiTextureRenderTargetDescription18depthStencilBuffer'
        'Ev',
    )
    from . import QRhiRenderBuffer
    return QRhiRenderBuffer._cuteAt(address)

  def depthTexture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture
    *QRhiTextureRenderTargetDescription::depthTexture() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertargetdescription.html

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QRhiTextureRenderTargetDescription::depthTexture() const
    address = self.uglySide.call(
        'ritual_ZNK34QRhiTextureRenderTargetDescription12depthTextureEv',
    )
    from . import QRhiTexture
    return QRhiTexture._cuteAt(address)

  def depthLayer(self) -> int:
    """
    Calls Qt's 'int QRhiTextureRenderTargetDescription::depthLayer() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertargetdescription.html#depthLayer
    """
    #  int QRhiTextureRenderTargetDescription::depthLayer() const
    return self.uglySide.call(
        'ritual_ZNK34QRhiTextureRenderTargetDescription10depthLayerEv',
    )

  def depthResolveTexture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture
    *QRhiTextureRenderTargetDescription::depthResolveTexture() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertargetdescription.html

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QRhiTextureRenderTargetDescription::depthResolveTexture()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK34QRhiTextureRenderTargetDescription19depthResolveTextur'
        'eEv',
    )
    from . import QRhiTexture
    return QRhiTexture._cuteAt(address)

  def shadingRateMap(self) -> Optional[QRhiShadingRateMap]:
    """
    Calls Qt's 'QRhiShadingRateMap
    *QRhiTextureRenderTargetDescription::shadingRateMap() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertargetdescription.html

    Returns
    -------

    Optional[QRhiShadingRateMap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiShadingRateMap
    #      *QRhiTextureRenderTargetDescription::shadingRateMap() const
    address = self.uglySide.call(
        'ritual_ZNK34QRhiTextureRenderTargetDescription14shadingRateMapEv',
    )
    from . import QRhiShadingRateMap
    return QRhiShadingRateMap._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_depthStencilBuffer.SET
  def _setM_depthStencilBuffer(self, value: QRhiRenderBuffer) -> None:
    """
    Writes Qt's data member 'QRhiRenderBuffer *
    QRhiTextureRenderTargetDescription::m_depthStencilBuffer'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QRhiRenderBuffer
    if not isinstance(value, (QRhiRenderBuffer, NoneType)):
      raise TypeException(
          'm_depthStencilBuffer', value, QRhiRenderBuffer, NoneType)
    #  writes the data member QRhiRenderBuffer *
    #      QRhiTextureRenderTargetDescription::m_depthStencilBuffer
    self.uglySide.call(
        'ritual_set_34QRhiTextureRenderTargetDescription20m_depthStencilBuf'
        'fer',
        self._addressOf(value),
    )

  @m_depthTexture.SET
  def _setM_depthTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QRhiTextureRenderTargetDescription::m_depthTexture'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_depthTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QRhiTextureRenderTargetDescription::m_depthTexture
    self.uglySide.call(
        'ritual_set_34QRhiTextureRenderTargetDescription14m_depthTexture',
        self._addressOf(value),
    )

  @m_depthResolveTexture.SET
  def _setM_depthResolveTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QRhiTextureRenderTargetDescription::m_depthResolveTexture'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException(
          'm_depthResolveTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QRhiTextureRenderTargetDescription::m_depthResolveTexture
    self.uglySide.call(
        'ritual_set_34QRhiTextureRenderTargetDescription21m_depthResolveTex'
        'ture',
        self._addressOf(value),
    )

  @m_shadingRateMap.SET
  def _setM_shadingRateMap(self, value: QRhiShadingRateMap) -> None:
    """
    Writes Qt's data member 'QRhiShadingRateMap *
    QRhiTextureRenderTargetDescription::m_shadingRateMap'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QRhiShadingRateMap
    if not isinstance(value, (QRhiShadingRateMap, NoneType)):
      raise TypeException(
          'm_shadingRateMap', value, QRhiShadingRateMap, NoneType)
    #  writes the data member QRhiShadingRateMap *
    #      QRhiTextureRenderTargetDescription::m_shadingRateMap
    self.uglySide.call(
        'ritual_set_34QRhiTextureRenderTargetDescription16m_shadingRateMap',
        self._addressOf(value),
    )

  @m_depthLayer.SET
  def _setM_depthLayer(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QRhiTextureRenderTargetDescription::m_depthLayer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_depthLayer', value, int)
    #  writes the data member int
    #      QRhiTextureRenderTargetDescription::m_depthLayer
    self.uglySide.call(
        'ritual_set_34QRhiTextureRenderTargetDescription12m_depthLayer',
        value,
    )

  @overload(QRhiRenderBuffer)
  @overload(NoneType)
  def setDepthStencilBuffer(
      self,
      renderBuffer: Optional[QRhiRenderBuffer],
  ) -> None:
    """
    Calls Qt's 'void
    QRhiTextureRenderTargetDescription::setDepthStencilBuffer(
    QRhiRenderBuffer *renderBuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertargetdescription.html

    Parameters
    ----------

    renderBuffer : Optional[QRhiRenderBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiTextureRenderTargetDescription::setDepthStencilBuffer(
    #      QRhiRenderBuffer *renderBuffer)
    self.uglySide.call(
        'ritual_ZN34QRhiTextureRenderTargetDescription21setDepthStencilBuff'
        'erEP16QRhiRenderBuffer',
        self._addressOf(renderBuffer),
    )

  @overload(QRhiTexture)
  @overload(NoneType)
  def setDepthTexture(self, texture: Optional[QRhiTexture]) -> None:
    """
    Calls Qt's 'void
    QRhiTextureRenderTargetDescription::setDepthTexture(QRhiTexture
    *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertargetdescription.html

    Parameters
    ----------

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiTextureRenderTargetDescription::setDepthTexture(QRhiTexture
    #      *texture)
    self.uglySide.call(
        'ritual_ZN34QRhiTextureRenderTargetDescription15setDepthTextureEP11'
        'QRhiTexture',
        self._addressOf(texture),
    )

  @overload(int)
  def setDepthLayer(self, depthLayer: int) -> None:
    """
    Calls Qt's 'void QRhiTextureRenderTargetDescription::setDepthLayer(int
    depthLayer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertargetdescription.html

    Parameters
    ----------

    depthLayer : int
      Passed on as it is.
    """
    #  void QRhiTextureRenderTargetDescription::setDepthLayer(int depthLayer)
    self.uglySide.call(
        'ritual_ZN34QRhiTextureRenderTargetDescription13setDepthLayerEi',
        depthLayer,
    )

  @overload(QRhiTexture)
  @overload(NoneType)
  def setDepthResolveTexture(self, tex: Optional[QRhiTexture]) -> None:
    """
    Calls Qt's 'void
    QRhiTextureRenderTargetDescription::setDepthResolveTexture(QRhiTexture
    *tex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertargetdescription.html

    Parameters
    ----------

    tex : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiTextureRenderTargetDescription::setDepthResolveTexture(
    #      QRhiTexture *tex)
    self.uglySide.call(
        'ritual_ZN34QRhiTextureRenderTargetDescription22setDepthResolveText'
        'ureEP11QRhiTexture',
        self._addressOf(tex),
    )

  @overload(QRhiShadingRateMap)
  @overload(NoneType)
  def setShadingRateMap(self, map: Optional[QRhiShadingRateMap]) -> None:
    """
    Calls Qt's 'void
    QRhiTextureRenderTargetDescription::setShadingRateMap(QRhiShadingRateMap
    *map)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertargetdescription.html

    Parameters
    ----------

    map : Optional[QRhiShadingRateMap]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiTextureRenderTargetDescription::setShadingRateMap(
    #      QRhiShadingRateMap *map)
    self.uglySide.call(
        'ritual_ZN34QRhiTextureRenderTargetDescription17setShadingRateMapEP'
        '18QRhiShadingRateMap',
        self._addressOf(map),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiTextureRenderTargetDescription:
    """
    Gives a new QRhiTextureRenderTargetDescription made by Qt's copy
    constructor: a C++ QRhiTextureRenderTargetDescription of its own, which
    Python owns, holding what this one holds.
    """
    return QRhiTextureRenderTargetDescription(self)

  def __deepcopy__(self, memo: dict) -> QRhiTextureRenderTargetDescription:
    """As '__copy__': C++ copies a QRhiTextureRenderTargetDescription whole."""
    return QRhiTextureRenderTargetDescription(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiTextureRenderTargetDescription::QRhiTextureRenderTargetDescription(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertargetdescription.html
    """
    #  QRhiTextureRenderTargetDescription::
    #      QRhiTextureRenderTargetDescription()
    self._noteCreation(
        QRhiTextureRenderTargetDescription, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN34QRhiTextureRenderTargetDescriptionC1Ev',
        ))

  @overload(QRhiColorAttachment)
  def __init__(self, colorAttachment: QRhiColorAttachment) -> None:
    """
    Notes what was given, for Qt's
    'QRhiTextureRenderTargetDescription::QRhiTextureRenderTargetDescription(
    const QRhiColorAttachment &colorAttachment)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertargetdescription.html

    Parameters
    ----------

    colorAttachment : QRhiColorAttachment
      Passed on as a value: Qt reads the C++ QRhiColorAttachment, which stays
      Python's own.
    """
    #  QRhiTextureRenderTargetDescription::
    #      QRhiTextureRenderTargetDescription(const QRhiColorAttachment
    #      &colorAttachment)
    self._noteCreation(
        QRhiTextureRenderTargetDescription, lambda: Rituals.callFrom(
            'QtGui',
            'ritual_ZN34QRhiTextureRenderTargetDescriptionC1ERK19QRhiColorA'
            'ttachment',
            self._valueOf(colorAttachment),
        ))

  @overload(QRhiColorAttachment, QRhiRenderBuffer)
  @overload(QRhiColorAttachment, NoneType)
  def __init__(
      self,
      colorAttachment: QRhiColorAttachment,
      depthStencilBuffer: Optional[QRhiRenderBuffer],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QRhiTextureRenderTargetDescription::QRhiTextureRenderTargetDescription(
    const QRhiColorAttachment &colorAttachment, QRhiRenderBuffer
    *depthStencilBuffer)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertargetdescription.html

    Parameters
    ----------

    colorAttachment : QRhiColorAttachment
      Passed on as a value: Qt reads the C++ QRhiColorAttachment, which stays
      Python's own.

    depthStencilBuffer : Optional[QRhiRenderBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QRhiTextureRenderTargetDescription::
    #      QRhiTextureRenderTargetDescription(const QRhiColorAttachment
    #      &colorAttachment, QRhiRenderBuffer *depthStencilBuffer)
    self._noteCreation(
        QRhiTextureRenderTargetDescription, lambda: Rituals.callFrom(
            'QtGui',
            'ritual_ZN34QRhiTextureRenderTargetDescriptionC1ERK19QRhiColorA'
            'ttachmentP16QRhiRenderBuffer',
            self._valueOf(colorAttachment),
            self._addressOf(depthStencilBuffer),
        ))

  @overload(QRhiColorAttachment, QRhiTexture)
  def __init__(
      self,
      colorAttachment: QRhiColorAttachment,
      depthTexture: Optional[QRhiTexture],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QRhiTextureRenderTargetDescription::QRhiTextureRenderTargetDescription(
    const QRhiColorAttachment &colorAttachment, QRhiTexture *depthTexture)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertargetdescription.html

    Parameters
    ----------

    colorAttachment : QRhiColorAttachment
      Passed on as a value: Qt reads the C++ QRhiColorAttachment, which stays
      Python's own.

    depthTexture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QRhiTextureRenderTargetDescription::
    #      QRhiTextureRenderTargetDescription(const QRhiColorAttachment
    #      &colorAttachment, QRhiTexture *depthTexture)
    self._noteCreation(
        QRhiTextureRenderTargetDescription, lambda: Rituals.callFrom(
            'QtGui',
            'ritual_ZN34QRhiTextureRenderTargetDescriptionC1ERK19QRhiColorA'
            'ttachmentP11QRhiTexture',
            self._valueOf(colorAttachment), self._addressOf(depthTexture),
        ))

  @overload(THIS)
  def __init__(self, other: QRhiTextureRenderTargetDescription) -> None:
    """
    Notes what was given, for Qt's
    'QRhiTextureRenderTargetDescription::QRhiTextureRenderTargetDescription(
    const QRhiTextureRenderTargetDescription &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertargetdescription.html

    Parameters
    ----------

    other : QRhiTextureRenderTargetDescription
      Passed on as a value: Qt reads the C++
      QRhiTextureRenderTargetDescription, which stays Python's own.
    """
    #  QRhiTextureRenderTargetDescription::
    #      QRhiTextureRenderTargetDescription(const
    #      QRhiTextureRenderTargetDescription &other)
    self._noteCreation(
        QRhiTextureRenderTargetDescription, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN34QRhiTextureRenderTargetDescriptionC1ERKS_',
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

  def setColorAttachments(self, list: Iterable[QRhiColorAttachment]) -> None:
    """
    Sets the color attachments of the description, as Qt's template 'void
    QRhiTextureRenderTargetDescription::setColorAttachments<InputIterator>(
    InputIterator first, InputIterator last)' and Qt's 'void
    QRhiTextureRenderTargetDescription::setColorAttachments(std::
    initializer_list<QRhiColorAttachment> list)': the pair of iterators and
    the list in braces of C++ are one iterable of Python, as
    'setColorAttachments([first, second])'. Written by hand: a ritual
    written by hand runs Qt's template over the objects, and Qt keeps a
    copy of each.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertargetdescription.html

    Parameters
    ----------

    list : Iterable[QRhiColorAttachment]
      A list, a tuple, a generator or any other iterable of Python, holding
      QRhiColorAttachment objects and nothing else. An empty one leaves
      the description without color attachments.

    Raises
    ------

    TypeException
      'list' is no iterable, or holds something that is no
      QRhiColorAttachment. Nothing reaches C++ then, and the description
      keeps what it had.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in from worktoy.
    from worktoy.waitaminute import TypeException
    from . import QRhiColorAttachment
    try:
      iterator = iter(list)
    except TypeError as typeError:
      raise TypeException('list', list, Iterable) from typeError
    items = [*iterator]
    for index, item in enumerate(items):
      if not isinstance(item, QRhiColorAttachment):
        raise TypeException(
            'list[%d]' % index, item, QRhiColorAttachment)
    #  The ritual takes the addresses of the objects, as an array, and
    #  their count. 'items' holds the objects until it has run.
    addresses = [self._valueOf(item) for item in items]
    array = (ctypes.c_void_p * len(items))(*addresses)
    self.uglySide.call(
        'ritual_cute_rhi_set_color_attachments',
        ctypes.addressof(array), len(items),
    )
