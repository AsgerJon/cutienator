"""
QQuickPaintedItemPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickpainteditem_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickPaintedItemPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QQuickItemPrivate, QQuickPaintedItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickPaintedItemPrivate(QQuickItemPrivate):
  """
  The cute side of Qt's QQuickPaintedItemPrivate: a plain Python object
  standing in front of one C++ QQuickPaintedItemPrivate.

  It is built on the cute 'QQuickItemPrivate', as Qt's
  QQuickPaintedItemPrivate is built on Qt's QQuickItemPrivate, and has
  everything that class has.

  What exists
  -----------

  No function of Qt's QQuickPaintedItemPrivate yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickPaintedItemPrivate that Python can read are attributes, 11 in all:
  'contentsSize', 'contentsScale', 'fillColor', 'renderTarget',
  'performanceHints', 'textureSize', 'dirtyRect', 'opaquePainting', 'mipmap',
  'textureProvider', 'node'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member QQuickPaintedItemTextureProvider *
    QQuickPaintedItemPrivate::textureProvider': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQuickPaintedItemPrivate is created at the first use, not by
    'QQuickPaintedItemPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickPaintedItemPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPaintedItemPrivate'

  #  A C++ QQuickPaintedItemPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickPaintedItemPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickPaintedItemPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  contentsSize = Field()
  contentsScale = Field()
  fillColor = Field()
  renderTarget = Field()
  performanceHints = Field()
  textureSize = Field()
  dirtyRect = Field()
  opaquePainting = Field()
  mipmap = Field()
  textureProvider = Field()
  node = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @contentsSize.GET
  def _getContentsSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QQuickPaintedItemPrivate::contentsSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickPaintedItemPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSize QQuickPaintedItemPrivate::contentsSize
    address = self.uglySide.call(
        'ritual_get_24QQuickPaintedItemPrivate12contentsSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @contentsScale.GET
  def _getContentsScale(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPaintedItemPrivate::contentsScale'.
    """
    #  reads the data member qreal QQuickPaintedItemPrivate::contentsScale
    return self.uglySide.call(
        'ritual_get_24QQuickPaintedItemPrivate13contentsScale',
    )

  @fillColor.GET
  def _getFillColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickPaintedItemPrivate::fillColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickPaintedItemPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QColor QQuickPaintedItemPrivate::fillColor
    address = self.uglySide.call(
        'ritual_get_24QQuickPaintedItemPrivate9fillColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @renderTarget.GET
  def _getRenderTarget(self) -> QQuickPaintedItem.RenderTarget:
    """
    Reads Qt's data member 'QQuickPaintedItem::RenderTarget
    QQuickPaintedItemPrivate::renderTarget'.
    """
    #  reads the data member QQuickPaintedItem::RenderTarget
    #      QQuickPaintedItemPrivate::renderTarget
    return QQuickPaintedItem.RenderTarget(self.uglySide.call(
        'ritual_get_24QQuickPaintedItemPrivate12renderTarget',
    ))

  @performanceHints.GET
  def _getPerformanceHints(self) -> QQuickPaintedItem.PerformanceHints:
    """
    Reads Qt's data member 'QQuickPaintedItem::PerformanceHints
    QQuickPaintedItemPrivate::performanceHints'.
    """
    #  reads the data member QQuickPaintedItem::PerformanceHints
    #      QQuickPaintedItemPrivate::performanceHints
    return QQuickPaintedItem.PerformanceHints(self.uglySide.call(
        'ritual_get_24QQuickPaintedItemPrivate16performanceHints',
    ))

  @textureSize.GET
  def _getTextureSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QQuickPaintedItemPrivate::textureSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickPaintedItemPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSize QQuickPaintedItemPrivate::textureSize
    address = self.uglySide.call(
        'ritual_get_24QQuickPaintedItemPrivate11textureSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @dirtyRect.GET
  def _getDirtyRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QQuickPaintedItemPrivate::dirtyRect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickPaintedItemPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRect QQuickPaintedItemPrivate::dirtyRect
    address = self.uglySide.call(
        'ritual_get_24QQuickPaintedItemPrivate9dirtyRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @opaquePainting.GET
  def _getOpaquePainting(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPaintedItemPrivate::opaquePainting'.
    """
    #  reads the data member bool QQuickPaintedItemPrivate::opaquePainting
    return self.uglySide.call(
        'ritual_get_24QQuickPaintedItemPrivate14opaquePainting',
    )

  @mipmap.GET
  def _getMipmap(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPaintedItemPrivate::mipmap'.
    """
    #  reads the data member bool QQuickPaintedItemPrivate::mipmap
    return self.uglySide.call('ritual_get_24QQuickPaintedItemPrivate6mipmap')

  @textureProvider.GET
  def _getTextureProvider(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQuickPaintedItemTextureProvider *
    QQuickPaintedItemPrivate::textureProvider'.
    """
    #  reads the data member QQuickPaintedItemTextureProvider *
    #      QQuickPaintedItemPrivate::textureProvider
    return self.uglySide.call(
        'ritual_get_24QQuickPaintedItemPrivate15textureProvider',
    )

  @node.GET
  def _getNode(self) -> Optional[QSGPainterNode]:
    """
    Reads Qt's data member 'QSGPainterNode * QQuickPaintedItemPrivate::node'.
    """
    #  reads the data member QSGPainterNode * QQuickPaintedItemPrivate::node
    address = self.uglySide.call(
        'ritual_get_24QQuickPaintedItemPrivate4node',
    )
    from . import QSGPainterNode
    return QSGPainterNode._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @contentsSize.SET
  def _setContentsSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QQuickPaintedItemPrivate::contentsSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('contentsSize', value, QSize)
    #  writes the data member QSize QQuickPaintedItemPrivate::contentsSize
    self.uglySide.call(
        'ritual_set_24QQuickPaintedItemPrivate12contentsSize',
        self._valueOf(value),
    )

  @contentsScale.SET
  def _setContentsScale(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPaintedItemPrivate::contentsScale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('contentsScale', value, int, float)
    #  writes the data member qreal QQuickPaintedItemPrivate::contentsScale
    self.uglySide.call(
        'ritual_set_24QQuickPaintedItemPrivate13contentsScale', value,
    )

  @fillColor.SET
  def _setFillColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QQuickPaintedItemPrivate::fillColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('fillColor', value, QColor)
    #  writes the data member QColor QQuickPaintedItemPrivate::fillColor
    self.uglySide.call(
        'ritual_set_24QQuickPaintedItemPrivate9fillColor',
        self._valueOf(value),
    )

  @renderTarget.SET
  def _setRenderTarget(self, value: QQuickPaintedItem.RenderTarget) -> None:
    """
    Writes Qt's data member 'QQuickPaintedItem::RenderTarget
    QQuickPaintedItemPrivate::renderTarget'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickPaintedItem.RenderTarget):
      raise TypeException(
          'renderTarget', value, QQuickPaintedItem.RenderTarget)
    #  writes the data member QQuickPaintedItem::RenderTarget
    #      QQuickPaintedItemPrivate::renderTarget
    self.uglySide.call(
        'ritual_set_24QQuickPaintedItemPrivate12renderTarget', value.value,
    )

  @performanceHints.SET
  def _setPerformanceHints(
      self,
      value: QQuickPaintedItem.PerformanceHints,
  ) -> None:
    """
    Writes Qt's data member 'QQuickPaintedItem::PerformanceHints
    QQuickPaintedItemPrivate::performanceHints'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickPaintedItem.PerformanceHints):
      raise TypeException(
          'performanceHints', value, QQuickPaintedItem.PerformanceHints)
    #  writes the data member QQuickPaintedItem::PerformanceHints
    #      QQuickPaintedItemPrivate::performanceHints
    self.uglySide.call(
        'ritual_set_24QQuickPaintedItemPrivate16performanceHints',
        value.value,
    )

  @textureSize.SET
  def _setTextureSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QQuickPaintedItemPrivate::textureSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('textureSize', value, QSize)
    #  writes the data member QSize QQuickPaintedItemPrivate::textureSize
    self.uglySide.call(
        'ritual_set_24QQuickPaintedItemPrivate11textureSize',
        self._valueOf(value),
    )

  @dirtyRect.SET
  def _setDirtyRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QQuickPaintedItemPrivate::dirtyRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('dirtyRect', value, QRect)
    #  writes the data member QRect QQuickPaintedItemPrivate::dirtyRect
    self.uglySide.call(
        'ritual_set_24QQuickPaintedItemPrivate9dirtyRect',
        self._valueOf(value),
    )

  @opaquePainting.SET
  def _setOpaquePainting(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPaintedItemPrivate::opaquePainting'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('opaquePainting', value, bool)
    #  writes the data member bool QQuickPaintedItemPrivate::opaquePainting
    self.uglySide.call(
        'ritual_set_24QQuickPaintedItemPrivate14opaquePainting', value,
    )

  @mipmap.SET
  def _setMipmap(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPaintedItemPrivate::mipmap'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('mipmap', value, bool)
    #  writes the data member bool QQuickPaintedItemPrivate::mipmap
    self.uglySide.call('ritual_set_24QQuickPaintedItemPrivate6mipmap', value)

  @node.SET
  def _setNode(self, value: QSGPainterNode) -> None:
    """
    Writes Qt's data member 'QSGPainterNode *
    QQuickPaintedItemPrivate::node'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSGPainterNode
    if not isinstance(value, (QSGPainterNode, NoneType)):
      raise TypeException('node', value, QSGPainterNode, NoneType)
    #  writes the data member QSGPainterNode * QQuickPaintedItemPrivate::node
    self.uglySide.call(
        'ritual_set_24QQuickPaintedItemPrivate4node', self._addressOf(value),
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
    'QQuickPaintedItemPrivate::QQuickPaintedItemPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpainteditemprivate.html
    """
    #  QQuickPaintedItemPrivate::QQuickPaintedItemPrivate()
    self._noteCreation(QQuickPaintedItemPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN24QQuickPaintedItemPrivateC1Ev',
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
