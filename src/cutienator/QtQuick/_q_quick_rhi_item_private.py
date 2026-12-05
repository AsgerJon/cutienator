"""
QQuickRhiItemPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickrhiitem_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickRhiItemPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtGui import QRhiTexture
from . import QQuickItemPrivate, QQuickRhiItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickRhiItemPrivate(QQuickItemPrivate):
  """
  The cute side of Qt's QQuickRhiItemPrivate: a plain Python object standing
  in front of one C++ QQuickRhiItemPrivate.

  It is built on the cute 'QQuickItemPrivate', as Qt's QQuickRhiItemPrivate
  is built on Qt's QQuickItemPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickRhiItemPrivate that has a ritual and that
  Python can call so far, 2 names in all: 'q_func', 'get'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickRhiItemPrivate that Python can read are attributes, 10 in all:
  'node', 'itemTextureFormat', 'rhiTextureFormat', 'samples',
  'autoRenderTarget', 'mirrorVertically', 'blend', 'fixedTextureWidth',
  'fixedTextureHeight', 'effectiveTextureSize'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickRhiItem *QQuickRhiItemPrivate::q_func() const': takes
    in Python what 'QQuickRhiItem *QQuickRhiItemPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQuickRhiItemPrivate is created at the first use, not by
    'QQuickRhiItemPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickRhiItemPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickRhiItem)
  @overload(NoneType)
  def get(item: Optional[QQuickRhiItem]) -> Optional[QQuickRhiItemPrivate]:
    """
    Calls Qt's 'QQuickRhiItemPrivate *QQuickRhiItemPrivate::get(QQuickRhiItem
    *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickrhiitemprivate.html#get

    Parameters
    ----------

    item : Optional[QQuickRhiItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickRhiItemPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickRhiItemPrivate *QQuickRhiItemPrivate::get(QQuickRhiItem *item)
    address = Rituals.callFrom(
        'QtQuick', 'ritual_ZN20QQuickRhiItemPrivate3getEP13QQuickRhiItem',
        CuteMixin._addressOf(item),
    )
    return QQuickRhiItemPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickRhiItemPrivate'

  #  A C++ QQuickRhiItemPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickRhiItemPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickRhiItemPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  node = Field()
  itemTextureFormat = Field()
  rhiTextureFormat = Field()
  samples = Field()
  autoRenderTarget = Field()
  mirrorVertically = Field()
  blend = Field()
  fixedTextureWidth = Field()
  fixedTextureHeight = Field()
  effectiveTextureSize = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @node.GET
  def _getNode(self) -> Optional[QQuickRhiItemNode]:
    """
    Reads Qt's data member 'QQuickRhiItemNode * QQuickRhiItemPrivate::node'.
    """
    #  reads the data member QQuickRhiItemNode * QQuickRhiItemPrivate::node
    address = self.uglySide.call('ritual_get_20QQuickRhiItemPrivate4node')
    from . import QQuickRhiItemNode
    return QQuickRhiItemNode._cuteAt(address)

  @itemTextureFormat.GET
  def _getItemTextureFormat(self) -> QQuickRhiItem.TextureFormat:
    """
    Reads Qt's data member 'QQuickRhiItem::TextureFormat
    QQuickRhiItemPrivate::itemTextureFormat'.
    """
    #  reads the data member QQuickRhiItem::TextureFormat
    #      QQuickRhiItemPrivate::itemTextureFormat
    return QQuickRhiItem.TextureFormat(self.uglySide.call(
        'ritual_get_20QQuickRhiItemPrivate17itemTextureFormat',
    ))

  @rhiTextureFormat.GET
  def _getRhiTextureFormat(self) -> QRhiTexture.Format:
    """
    Reads Qt's data member 'QRhiTexture::Format
    QQuickRhiItemPrivate::rhiTextureFormat'.
    """
    #  reads the data member QRhiTexture::Format
    #      QQuickRhiItemPrivate::rhiTextureFormat
    return QRhiTexture.Format(self.uglySide.call(
        'ritual_get_20QQuickRhiItemPrivate16rhiTextureFormat',
    ))

  @samples.GET
  def _getSamples(self) -> int:
    """
    Reads Qt's data member 'int QQuickRhiItemPrivate::samples'.
    """
    #  reads the data member int QQuickRhiItemPrivate::samples
    return self.uglySide.call('ritual_get_20QQuickRhiItemPrivate7samples')

  @autoRenderTarget.GET
  def _getAutoRenderTarget(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickRhiItemPrivate::autoRenderTarget'.
    """
    #  reads the data member bool QQuickRhiItemPrivate::autoRenderTarget
    return self.uglySide.call(
        'ritual_get_20QQuickRhiItemPrivate16autoRenderTarget',
    )

  @mirrorVertically.GET
  def _getMirrorVertically(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickRhiItemPrivate::mirrorVertically'.
    """
    #  reads the data member bool QQuickRhiItemPrivate::mirrorVertically
    return self.uglySide.call(
        'ritual_get_20QQuickRhiItemPrivate16mirrorVertically',
    )

  @blend.GET
  def _getBlend(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickRhiItemPrivate::blend'.
    """
    #  reads the data member bool QQuickRhiItemPrivate::blend
    return self.uglySide.call('ritual_get_20QQuickRhiItemPrivate5blend')

  @fixedTextureWidth.GET
  def _getFixedTextureWidth(self) -> int:
    """
    Reads Qt's data member 'int QQuickRhiItemPrivate::fixedTextureWidth'.
    """
    #  reads the data member int QQuickRhiItemPrivate::fixedTextureWidth
    return self.uglySide.call(
        'ritual_get_20QQuickRhiItemPrivate17fixedTextureWidth',
    )

  @fixedTextureHeight.GET
  def _getFixedTextureHeight(self) -> int:
    """
    Reads Qt's data member 'int QQuickRhiItemPrivate::fixedTextureHeight'.
    """
    #  reads the data member int QQuickRhiItemPrivate::fixedTextureHeight
    return self.uglySide.call(
        'ritual_get_20QQuickRhiItemPrivate18fixedTextureHeight',
    )

  @effectiveTextureSize.GET
  def _getEffectiveTextureSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QQuickRhiItemPrivate::effectiveTextureSize'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickRhiItemPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSize QQuickRhiItemPrivate::effectiveTextureSize
    address = self.uglySide.call(
        'ritual_get_20QQuickRhiItemPrivate20effectiveTextureSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @node.SET
  def _setNode(self, value: QQuickRhiItemNode) -> None:
    """
    Writes Qt's data member 'QQuickRhiItemNode * QQuickRhiItemPrivate::node'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickRhiItemNode
    if not isinstance(value, (QQuickRhiItemNode, NoneType)):
      raise TypeException('node', value, QQuickRhiItemNode, NoneType)
    #  writes the data member QQuickRhiItemNode * QQuickRhiItemPrivate::node
    self.uglySide.call(
        'ritual_set_20QQuickRhiItemPrivate4node', self._addressOf(value),
    )

  @itemTextureFormat.SET
  def _setItemTextureFormat(
      self,
      value: QQuickRhiItem.TextureFormat,
  ) -> None:
    """
    Writes Qt's data member 'QQuickRhiItem::TextureFormat
    QQuickRhiItemPrivate::itemTextureFormat'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickRhiItem.TextureFormat):
      raise TypeException(
          'itemTextureFormat', value, QQuickRhiItem.TextureFormat)
    #  writes the data member QQuickRhiItem::TextureFormat
    #      QQuickRhiItemPrivate::itemTextureFormat
    self.uglySide.call(
        'ritual_set_20QQuickRhiItemPrivate17itemTextureFormat', value.value,
    )

  @rhiTextureFormat.SET
  def _setRhiTextureFormat(self, value: QRhiTexture.Format) -> None:
    """
    Writes Qt's data member 'QRhiTexture::Format
    QQuickRhiItemPrivate::rhiTextureFormat'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiTexture.Format):
      raise TypeException('rhiTextureFormat', value, QRhiTexture.Format)
    #  writes the data member QRhiTexture::Format
    #      QQuickRhiItemPrivate::rhiTextureFormat
    self.uglySide.call(
        'ritual_set_20QQuickRhiItemPrivate16rhiTextureFormat', value.value,
    )

  @samples.SET
  def _setSamples(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickRhiItemPrivate::samples'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('samples', value, int)
    #  writes the data member int QQuickRhiItemPrivate::samples
    self.uglySide.call('ritual_set_20QQuickRhiItemPrivate7samples', value)

  @autoRenderTarget.SET
  def _setAutoRenderTarget(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickRhiItemPrivate::autoRenderTarget'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('autoRenderTarget', value, bool)
    #  writes the data member bool QQuickRhiItemPrivate::autoRenderTarget
    self.uglySide.call(
        'ritual_set_20QQuickRhiItemPrivate16autoRenderTarget', value,
    )

  @mirrorVertically.SET
  def _setMirrorVertically(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickRhiItemPrivate::mirrorVertically'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('mirrorVertically', value, bool)
    #  writes the data member bool QQuickRhiItemPrivate::mirrorVertically
    self.uglySide.call(
        'ritual_set_20QQuickRhiItemPrivate16mirrorVertically', value,
    )

  @blend.SET
  def _setBlend(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickRhiItemPrivate::blend'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('blend', value, bool)
    #  writes the data member bool QQuickRhiItemPrivate::blend
    self.uglySide.call('ritual_set_20QQuickRhiItemPrivate5blend', value)

  @fixedTextureWidth.SET
  def _setFixedTextureWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickRhiItemPrivate::fixedTextureWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fixedTextureWidth', value, int)
    #  writes the data member int QQuickRhiItemPrivate::fixedTextureWidth
    self.uglySide.call(
        'ritual_set_20QQuickRhiItemPrivate17fixedTextureWidth', value,
    )

  @fixedTextureHeight.SET
  def _setFixedTextureHeight(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickRhiItemPrivate::fixedTextureHeight'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fixedTextureHeight', value, int)
    #  writes the data member int QQuickRhiItemPrivate::fixedTextureHeight
    self.uglySide.call(
        'ritual_set_20QQuickRhiItemPrivate18fixedTextureHeight', value,
    )

  @effectiveTextureSize.SET
  def _setEffectiveTextureSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    QQuickRhiItemPrivate::effectiveTextureSize'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('effectiveTextureSize', value, QSize)
    #  writes the data member QSize
    #      QQuickRhiItemPrivate::effectiveTextureSize
    self.uglySide.call(
        'ritual_set_20QQuickRhiItemPrivate20effectiveTextureSize',
        self._valueOf(value),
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
    'QQuickRhiItemPrivate::QQuickRhiItemPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrhiitemprivate.html#QQuickRhiItemPrivate
    """
    #  QQuickRhiItemPrivate::QQuickRhiItemPrivate()
    self._noteCreation(QQuickRhiItemPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN20QQuickRhiItemPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickRhiItem]:
    """
    Calls Qt's 'QQuickRhiItem *QQuickRhiItemPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickrhiitemprivate.html#q_func

    Returns
    -------

    Optional[QQuickRhiItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickRhiItem *QQuickRhiItemPrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QQuickRhiItemPrivate6q_funcEv')
    return QQuickRhiItem._cuteAt(address)
