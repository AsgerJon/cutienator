"""
QRhiColorAttachment binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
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

  from . import QRhiRenderBuffer, QRhiTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiRenderBuffer = WAIT['QRhiRenderBuffer']
  QRhiTexture = WAIT['QRhiTexture']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRhiColorAttachment(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiColorAttachment: a plain Python object standing
  in front of one C++ QRhiColorAttachment.

  C++ hands a QRhiColorAttachment around as a copy, so every C++
  QRhiColorAttachment behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QRhiColorAttachment that has a ritual and that
  Python can call so far, 16 names in all: 'texture', 'setTexture',
  'renderBuffer', 'setRenderBuffer', 'layer', 'setLayer', 'level',
  'setLevel', 'resolveTexture', 'setResolveTexture', 'resolveLayer',
  'setResolveLayer', 'resolveLevel', 'setResolveLevel', 'multiViewCount',
  'setMultiViewCount'. It can be made from Python, in 4 ways; see '__init__'.
  The data members of Qt's QRhiColorAttachment that Python can read are
  attributes, 8 in all: 'm_texture', 'm_renderBuffer', 'm_layer', 'm_level',
  'm_resolveTexture', 'm_resolveLayer', 'm_resolveLevel', 'm_multiViewCount';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiColorAttachment::~QRhiColorAttachment()': the destructor:
    Python removes its C++ QRhiColorAttachment by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QRhiColorAttachment is created at the first use, not by
    'QRhiColorAttachment(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiColorAttachment back gives a copy the ritual made
    for Python, in a new cute QRhiColorAttachment.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiColorAttachment'

  #  What C++ makes a QRhiColorAttachment of, unasked, where a
  #  QRhiColorAttachment is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QRhiColorAttachment is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QRhiTexture', 'QRhiRenderBuffer',)

  #  Qt's '~QRhiColorAttachment()'. Naming it makes this a value class:
  #  Python owns every C++ QRhiColorAttachment behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QRhiColorAttachmentD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiColorAttachment, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_texture = Field()
  m_renderBuffer = Field()
  m_layer = Field()
  m_level = Field()
  m_resolveTexture = Field()
  m_resolveLayer = Field()
  m_resolveLevel = Field()
  m_multiViewCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.GET
  def _getM_texture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture * QRhiColorAttachment::m_texture'.
    """
    #  reads the data member QRhiTexture * QRhiColorAttachment::m_texture
    address = self.uglySide.call(
        'ritual_get_19QRhiColorAttachment9m_texture',
    )
    from . import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_renderBuffer.GET
  def _getM_renderBuffer(self) -> Optional[QRhiRenderBuffer]:
    """
    Reads Qt's data member 'QRhiRenderBuffer *
    QRhiColorAttachment::m_renderBuffer'.
    """
    #  reads the data member QRhiRenderBuffer *
    #      QRhiColorAttachment::m_renderBuffer
    address = self.uglySide.call(
        'ritual_get_19QRhiColorAttachment14m_renderBuffer',
    )
    from . import QRhiRenderBuffer
    return QRhiRenderBuffer._cuteAt(address)

  @m_layer.GET
  def _getM_layer(self) -> int:
    """
    Reads Qt's data member 'int QRhiColorAttachment::m_layer'.
    """
    #  reads the data member int QRhiColorAttachment::m_layer
    return self.uglySide.call('ritual_get_19QRhiColorAttachment7m_layer')

  @m_level.GET
  def _getM_level(self) -> int:
    """
    Reads Qt's data member 'int QRhiColorAttachment::m_level'.
    """
    #  reads the data member int QRhiColorAttachment::m_level
    return self.uglySide.call('ritual_get_19QRhiColorAttachment7m_level')

  @m_resolveTexture.GET
  def _getM_resolveTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QRhiColorAttachment::m_resolveTexture'.
    """
    #  reads the data member QRhiTexture *
    #      QRhiColorAttachment::m_resolveTexture
    address = self.uglySide.call(
        'ritual_get_19QRhiColorAttachment16m_resolveTexture',
    )
    from . import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_resolveLayer.GET
  def _getM_resolveLayer(self) -> int:
    """
    Reads Qt's data member 'int QRhiColorAttachment::m_resolveLayer'.
    """
    #  reads the data member int QRhiColorAttachment::m_resolveLayer
    return self.uglySide.call(
        'ritual_get_19QRhiColorAttachment14m_resolveLayer',
    )

  @m_resolveLevel.GET
  def _getM_resolveLevel(self) -> int:
    """
    Reads Qt's data member 'int QRhiColorAttachment::m_resolveLevel'.
    """
    #  reads the data member int QRhiColorAttachment::m_resolveLevel
    return self.uglySide.call(
        'ritual_get_19QRhiColorAttachment14m_resolveLevel',
    )

  @m_multiViewCount.GET
  def _getM_multiViewCount(self) -> int:
    """
    Reads Qt's data member 'int QRhiColorAttachment::m_multiViewCount'.
    """
    #  reads the data member int QRhiColorAttachment::m_multiViewCount
    return self.uglySide.call(
        'ritual_get_19QRhiColorAttachment16m_multiViewCount',
    )

  def texture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QRhiColorAttachment::texture() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhicolorattachment.html#texture

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QRhiColorAttachment::texture() const
    address = self.uglySide.call('ritual_ZNK19QRhiColorAttachment7textureEv')
    from . import QRhiTexture
    return QRhiTexture._cuteAt(address)

  def renderBuffer(self) -> Optional[QRhiRenderBuffer]:
    """
    Calls Qt's 'QRhiRenderBuffer *QRhiColorAttachment::renderBuffer() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhicolorattachment.html#renderBuffer

    Returns
    -------

    Optional[QRhiRenderBuffer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiRenderBuffer *QRhiColorAttachment::renderBuffer() const
    address = self.uglySide.call(
        'ritual_ZNK19QRhiColorAttachment12renderBufferEv',
    )
    from . import QRhiRenderBuffer
    return QRhiRenderBuffer._cuteAt(address)

  def layer(self) -> int:
    """
    Calls Qt's 'int QRhiColorAttachment::layer() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhicolorattachment.html#layer
    """
    #  int QRhiColorAttachment::layer() const
    return self.uglySide.call('ritual_ZNK19QRhiColorAttachment5layerEv')

  def level(self) -> int:
    """
    Calls Qt's 'int QRhiColorAttachment::level() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhicolorattachment.html#level
    """
    #  int QRhiColorAttachment::level() const
    return self.uglySide.call('ritual_ZNK19QRhiColorAttachment5levelEv')

  def resolveTexture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QRhiColorAttachment::resolveTexture() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhicolorattachment.html#resolveTexture

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QRhiColorAttachment::resolveTexture() const
    address = self.uglySide.call(
        'ritual_ZNK19QRhiColorAttachment14resolveTextureEv',
    )
    from . import QRhiTexture
    return QRhiTexture._cuteAt(address)

  def resolveLayer(self) -> int:
    """
    Calls Qt's 'int QRhiColorAttachment::resolveLayer() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhicolorattachment.html#resolveLayer
    """
    #  int QRhiColorAttachment::resolveLayer() const
    return self.uglySide.call(
        'ritual_ZNK19QRhiColorAttachment12resolveLayerEv',
    )

  def resolveLevel(self) -> int:
    """
    Calls Qt's 'int QRhiColorAttachment::resolveLevel() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhicolorattachment.html#resolveLevel
    """
    #  int QRhiColorAttachment::resolveLevel() const
    return self.uglySide.call(
        'ritual_ZNK19QRhiColorAttachment12resolveLevelEv',
    )

  def multiViewCount(self) -> int:
    """
    Calls Qt's 'int QRhiColorAttachment::multiViewCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhicolorattachment.html#multiViewCount
    """
    #  int QRhiColorAttachment::multiViewCount() const
    return self.uglySide.call(
        'ritual_ZNK19QRhiColorAttachment14multiViewCountEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.SET
  def _setM_texture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture * QRhiColorAttachment::m_texture'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_texture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture * QRhiColorAttachment::m_texture
    self.uglySide.call(
        'ritual_set_19QRhiColorAttachment9m_texture', self._addressOf(value),
    )

  @m_renderBuffer.SET
  def _setM_renderBuffer(self, value: QRhiRenderBuffer) -> None:
    """
    Writes Qt's data member 'QRhiRenderBuffer *
    QRhiColorAttachment::m_renderBuffer'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QRhiRenderBuffer
    if not isinstance(value, (QRhiRenderBuffer, NoneType)):
      raise TypeException(
          'm_renderBuffer', value, QRhiRenderBuffer, NoneType)
    #  writes the data member QRhiRenderBuffer *
    #      QRhiColorAttachment::m_renderBuffer
    self.uglySide.call(
        'ritual_set_19QRhiColorAttachment14m_renderBuffer',
        self._addressOf(value),
    )

  @m_layer.SET
  def _setM_layer(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRhiColorAttachment::m_layer'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_layer', value, int)
    #  writes the data member int QRhiColorAttachment::m_layer
    self.uglySide.call('ritual_set_19QRhiColorAttachment7m_layer', value)

  @m_level.SET
  def _setM_level(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRhiColorAttachment::m_level'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_level', value, int)
    #  writes the data member int QRhiColorAttachment::m_level
    self.uglySide.call('ritual_set_19QRhiColorAttachment7m_level', value)

  @m_resolveTexture.SET
  def _setM_resolveTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QRhiColorAttachment::m_resolveTexture'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_resolveTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QRhiColorAttachment::m_resolveTexture
    self.uglySide.call(
        'ritual_set_19QRhiColorAttachment16m_resolveTexture',
        self._addressOf(value),
    )

  @m_resolveLayer.SET
  def _setM_resolveLayer(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRhiColorAttachment::m_resolveLayer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_resolveLayer', value, int)
    #  writes the data member int QRhiColorAttachment::m_resolveLayer
    self.uglySide.call(
        'ritual_set_19QRhiColorAttachment14m_resolveLayer', value,
    )

  @m_resolveLevel.SET
  def _setM_resolveLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRhiColorAttachment::m_resolveLevel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_resolveLevel', value, int)
    #  writes the data member int QRhiColorAttachment::m_resolveLevel
    self.uglySide.call(
        'ritual_set_19QRhiColorAttachment14m_resolveLevel', value,
    )

  @m_multiViewCount.SET
  def _setM_multiViewCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRhiColorAttachment::m_multiViewCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_multiViewCount', value, int)
    #  writes the data member int QRhiColorAttachment::m_multiViewCount
    self.uglySide.call(
        'ritual_set_19QRhiColorAttachment16m_multiViewCount', value,
    )

  @overload(QRhiTexture)
  @overload(NoneType)
  def setTexture(self, tex: Optional[QRhiTexture]) -> None:
    """
    Calls Qt's 'void QRhiColorAttachment::setTexture(QRhiTexture *tex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhicolorattachment.html#setTexture

    Parameters
    ----------

    tex : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiColorAttachment::setTexture(QRhiTexture *tex)
    self.uglySide.call(
        'ritual_ZN19QRhiColorAttachment10setTextureEP11QRhiTexture',
        self._addressOf(tex),
    )

  @overload(QRhiRenderBuffer)
  @overload(NoneType)
  def setRenderBuffer(self, rb: Optional[QRhiRenderBuffer]) -> None:
    """
    Calls Qt's 'void QRhiColorAttachment::setRenderBuffer(QRhiRenderBuffer
    *rb)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhicolorattachment.html#setRenderBuffer

    Parameters
    ----------

    rb : Optional[QRhiRenderBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiColorAttachment::setRenderBuffer(QRhiRenderBuffer *rb)
    self.uglySide.call(
        'ritual_ZN19QRhiColorAttachment15setRenderBufferEP16QRhiRenderBuffe'
        'r',
        self._addressOf(rb),
    )

  @overload(int)
  def setLayer(self, layer: int) -> None:
    """
    Calls Qt's 'void QRhiColorAttachment::setLayer(int layer)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhicolorattachment.html#setLayer

    Parameters
    ----------

    layer : int
      Passed on as it is.
    """
    #  void QRhiColorAttachment::setLayer(int layer)
    self.uglySide.call('ritual_ZN19QRhiColorAttachment8setLayerEi', layer)

  @overload(int)
  def setLevel(self, level: int) -> None:
    """
    Calls Qt's 'void QRhiColorAttachment::setLevel(int level)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhicolorattachment.html#setLevel

    Parameters
    ----------

    level : int
      Passed on as it is.
    """
    #  void QRhiColorAttachment::setLevel(int level)
    self.uglySide.call('ritual_ZN19QRhiColorAttachment8setLevelEi', level)

  @overload(QRhiTexture)
  @overload(NoneType)
  def setResolveTexture(self, tex: Optional[QRhiTexture]) -> None:
    """
    Calls Qt's 'void QRhiColorAttachment::setResolveTexture(QRhiTexture
    *tex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhicolorattachment.html#setResolveTexture

    Parameters
    ----------

    tex : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiColorAttachment::setResolveTexture(QRhiTexture *tex)
    self.uglySide.call(
        'ritual_ZN19QRhiColorAttachment17setResolveTextureEP11QRhiTexture',
        self._addressOf(tex),
    )

  @overload(int)
  def setResolveLayer(self, layer: int) -> None:
    """
    Calls Qt's 'void QRhiColorAttachment::setResolveLayer(int layer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhicolorattachment.html#setResolveLayer

    Parameters
    ----------

    layer : int
      Passed on as it is.
    """
    #  void QRhiColorAttachment::setResolveLayer(int layer)
    self.uglySide.call(
        'ritual_ZN19QRhiColorAttachment15setResolveLayerEi', layer,
    )

  @overload(int)
  def setResolveLevel(self, level: int) -> None:
    """
    Calls Qt's 'void QRhiColorAttachment::setResolveLevel(int level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhicolorattachment.html#setResolveLevel

    Parameters
    ----------

    level : int
      Passed on as it is.
    """
    #  void QRhiColorAttachment::setResolveLevel(int level)
    self.uglySide.call(
        'ritual_ZN19QRhiColorAttachment15setResolveLevelEi', level,
    )

  @overload(int)
  def setMultiViewCount(self, count: int) -> None:
    """
    Calls Qt's 'void QRhiColorAttachment::setMultiViewCount(int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhicolorattachment.html#setMultiViewCount

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void QRhiColorAttachment::setMultiViewCount(int count)
    self.uglySide.call(
        'ritual_ZN19QRhiColorAttachment17setMultiViewCountEi', count,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiColorAttachment:
    """
    Gives a new QRhiColorAttachment made by Qt's copy constructor: a C++
    QRhiColorAttachment of its own, which Python owns, holding what this one
    holds.
    """
    return QRhiColorAttachment(self)

  def __deepcopy__(self, memo: dict) -> QRhiColorAttachment:
    """As '__copy__': C++ copies a QRhiColorAttachment whole."""
    return QRhiColorAttachment(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiColorAttachment::QRhiColorAttachment()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhicolorattachment.html#QRhiColorAttachment
    """
    #  QRhiColorAttachment::QRhiColorAttachment()
    self._noteCreation(QRhiColorAttachment, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QRhiColorAttachmentC1Ev',
    ))

  @overload(QRhiTexture)
  @overload(NoneType)
  def __init__(self, texture: Optional[QRhiTexture]) -> None:
    """
    Notes what was given, for Qt's
    'QRhiColorAttachment::QRhiColorAttachment(QRhiTexture *texture)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhicolorattachment.html#QRhiColorAttachment

    Parameters
    ----------

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QRhiColorAttachment::QRhiColorAttachment(QRhiTexture *texture)
    self._noteCreation(QRhiColorAttachment, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QRhiColorAttachmentC1EP11QRhiTexture',
        self._addressOf(texture),
    ))

  @overload(QRhiRenderBuffer)
  def __init__(self, renderBuffer: Optional[QRhiRenderBuffer]) -> None:
    """
    Notes what was given, for Qt's
    'QRhiColorAttachment::QRhiColorAttachment(QRhiRenderBuffer
    *renderBuffer)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhicolorattachment.html#QRhiColorAttachment

    Parameters
    ----------

    renderBuffer : Optional[QRhiRenderBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QRhiColorAttachment::QRhiColorAttachment(QRhiRenderBuffer
    #      *renderBuffer)
    self._noteCreation(QRhiColorAttachment, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QRhiColorAttachmentC1EP16QRhiRenderBuffer',
        self._addressOf(renderBuffer),
    ))

  @overload(THIS)
  def __init__(self, other: QRhiColorAttachment) -> None:
    """
    Notes what was given, for Qt's
    'QRhiColorAttachment::QRhiColorAttachment(const QRhiColorAttachment
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhicolorattachment.html#QRhiColorAttachment

    Parameters
    ----------

    other : QRhiColorAttachment
      Passed on as a value: Qt reads the C++ QRhiColorAttachment, which stays
      Python's own.
    """
    #  QRhiColorAttachment::QRhiColorAttachment(const QRhiColorAttachment
    #      &other)
    self._noteCreation(QRhiColorAttachment, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QRhiColorAttachmentC1ERKS_',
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
