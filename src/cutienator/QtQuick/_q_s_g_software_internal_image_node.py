"""
QSGSoftwareInternalImageNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgsoftwareinternalimagenode_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QSGSoftwareInternalImageNode to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QSGInternalImageNode, QSGTexture

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QRectF
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGSoftwareInternalImageNode(QSGInternalImageNode):
  """
  The cute side of Qt's QSGSoftwareInternalImageNode: a plain Python object
  standing in front of one C++ QSGSoftwareInternalImageNode.

  It is built on the cute 'QSGInternalImageNode', as Qt's
  QSGSoftwareInternalImageNode is built on Qt's QSGInternalImageNode, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QSGSoftwareInternalImageNode that has a ritual and
  that Python can call so far, 13 names in all: 'setTargetRect',
  'setInnerTargetRect', 'setInnerSourceRect', 'setSubSourceRect',
  'setTexture', 'setMirror', 'setMipmapFiltering', 'setFiltering',
  'setHorizontalWrapMode', 'setVerticalWrapMode', 'update', 'preprocess',
  'rect'. None can be made from Python: one comes out of a function of
  another class that gives one back. The data members of Qt's
  QSGSoftwareInternalImageNode that Python can read are attributes, 13 in
  all: 'm_targetRect', 'm_innerTargetRect', 'm_innerSourceRect',
  'm_subSourceRect', 'm_texture', 'm_cachedMirroredPixmap',
  'm_mirrorHorizontally', 'm_mirrorVertically', 'm_textureIsLayer',
  'm_smooth', 'm_tileHorizontal', 'm_tileVertical',
  'm_cachedMirroredPixmapIsDirty'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member QPointer<QSGTexture>
    QSGSoftwareInternalImageNode::m_texture': a data member of a type Python
    has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 17 functions Qt declares: 4 leans on 'QSGSoftwareLayer.

  What to expect
  --------------

  - The C++ QSGSoftwareInternalImageNode is created at the first use, not by
    'QSGSoftwareInternalImageNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGSoftwareInternalImageNode.
  - Each name of Qt's QSGSoftwareInternalImageNode that has no cute function
    yet, '__init__', 'paint', 'pixmap', 'updateCachedMirroredPixmap', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGSoftwareInternalImageNode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGSoftwareInternalImageNode, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_targetRect = Field()
  m_innerTargetRect = Field()
  m_innerSourceRect = Field()
  m_subSourceRect = Field()
  m_texture = Field()
  m_cachedMirroredPixmap = Field()
  m_mirrorHorizontally = Field()
  m_mirrorVertically = Field()
  m_textureIsLayer = Field()
  m_smooth = Field()
  m_tileHorizontal = Field()
  m_tileVertical = Field()
  m_cachedMirroredPixmapIsDirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_targetRect.GET
  def _getM_targetRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF
    QSGSoftwareInternalImageNode::m_targetRect' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGSoftwareInternalImageNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRectF
    #      QSGSoftwareInternalImageNode::m_targetRect
    address = self.uglySide.call(
        'ritual_get_28QSGSoftwareInternalImageNode12m_targetRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_innerTargetRect.GET
  def _getM_innerTargetRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF
    QSGSoftwareInternalImageNode::m_innerTargetRect' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGSoftwareInternalImageNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRectF
    #      QSGSoftwareInternalImageNode::m_innerTargetRect
    address = self.uglySide.call(
        'ritual_get_28QSGSoftwareInternalImageNode17m_innerTargetRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_innerSourceRect.GET
  def _getM_innerSourceRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF
    QSGSoftwareInternalImageNode::m_innerSourceRect' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGSoftwareInternalImageNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRectF
    #      QSGSoftwareInternalImageNode::m_innerSourceRect
    address = self.uglySide.call(
        'ritual_get_28QSGSoftwareInternalImageNode17m_innerSourceRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_subSourceRect.GET
  def _getM_subSourceRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF
    QSGSoftwareInternalImageNode::m_subSourceRect' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGSoftwareInternalImageNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRectF
    #      QSGSoftwareInternalImageNode::m_subSourceRect
    address = self.uglySide.call(
        'ritual_get_28QSGSoftwareInternalImageNode15m_subSourceRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_texture.GET
  def _getM_texture(self) -> Optional[QSGTexture]:
    """
    Reads Qt's data member 'QPointer<QSGTexture>
    QSGSoftwareInternalImageNode::m_texture'.
    """
    #  reads the data member QPointer<QSGTexture>
    #      QSGSoftwareInternalImageNode::m_texture
    address = self.uglySide.call(
        'ritual_get_28QSGSoftwareInternalImageNode9m_texture',
    )
    return QSGTexture._cuteAt(address)

  @m_cachedMirroredPixmap.GET
  def _getM_cachedMirroredPixmap(self) -> QPixmap:
    """
    Reads Qt's data member 'QPixmap
    QSGSoftwareInternalImageNode::m_cachedMirroredPixmap' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSGSoftwareInternalImageNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPixmap
    #      QSGSoftwareInternalImageNode::m_cachedMirroredPixmap
    address = self.uglySide.call(
        'ritual_get_28QSGSoftwareInternalImageNode22m_cachedMirroredPixmap',
    )
    from ..QtGui import QPixmap
    return QPixmap._cuteInside(address, self)

  @m_mirrorHorizontally.GET
  def _getM_mirrorHorizontally(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSGSoftwareInternalImageNode::m_mirrorHorizontally'.
    """
    #  reads the data member bool
    #      QSGSoftwareInternalImageNode::m_mirrorHorizontally
    return self.uglySide.call(
        'ritual_get_28QSGSoftwareInternalImageNode20m_mirrorHorizontally',
    )

  @m_mirrorVertically.GET
  def _getM_mirrorVertically(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSGSoftwareInternalImageNode::m_mirrorVertically'.
    """
    #  reads the data member bool
    #      QSGSoftwareInternalImageNode::m_mirrorVertically
    return self.uglySide.call(
        'ritual_get_28QSGSoftwareInternalImageNode18m_mirrorVertically',
    )

  @m_textureIsLayer.GET
  def _getM_textureIsLayer(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSGSoftwareInternalImageNode::m_textureIsLayer'.
    """
    #  reads the data member bool
    #      QSGSoftwareInternalImageNode::m_textureIsLayer
    return self.uglySide.call(
        'ritual_get_28QSGSoftwareInternalImageNode16m_textureIsLayer',
    )

  @m_smooth.GET
  def _getM_smooth(self) -> bool:
    """
    Reads Qt's data member 'bool QSGSoftwareInternalImageNode::m_smooth'.
    """
    #  reads the data member bool QSGSoftwareInternalImageNode::m_smooth
    return self.uglySide.call(
        'ritual_get_28QSGSoftwareInternalImageNode8m_smooth',
    )

  @m_tileHorizontal.GET
  def _getM_tileHorizontal(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSGSoftwareInternalImageNode::m_tileHorizontal'.
    """
    #  reads the data member bool
    #      QSGSoftwareInternalImageNode::m_tileHorizontal
    return self.uglySide.call(
        'ritual_get_28QSGSoftwareInternalImageNode16m_tileHorizontal',
    )

  @m_tileVertical.GET
  def _getM_tileVertical(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSGSoftwareInternalImageNode::m_tileVertical'.
    """
    #  reads the data member bool
    #      QSGSoftwareInternalImageNode::m_tileVertical
    return self.uglySide.call(
        'ritual_get_28QSGSoftwareInternalImageNode14m_tileVertical',
    )

  @m_cachedMirroredPixmapIsDirty.GET
  def _getM_cachedMirroredPixmapIsDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSGSoftwareInternalImageNode::m_cachedMirroredPixmapIsDirty'.
    """
    #  reads the data member bool
    #      QSGSoftwareInternalImageNode::m_cachedMirroredPixmapIsDirty
    return self.uglySide.call(
        'ritual_get_28QSGSoftwareInternalImageNode29m_cachedMirroredPixmapI'
        'sDirty',
    )

  def rect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QSGSoftwareInternalImageNode::rect() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalimagenode.html#rect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSGSoftwareInternalImageNode::rect() const
    address = self.uglySide.call(
        'ritual_ZNK28QSGSoftwareInternalImageNode4rectEv',
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_targetRect.SET
  def _setM_targetRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF
    QSGSoftwareInternalImageNode::m_targetRect'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_targetRect', value, QRectF)
    #  writes the data member QRectF
    #      QSGSoftwareInternalImageNode::m_targetRect
    self.uglySide.call(
        'ritual_set_28QSGSoftwareInternalImageNode12m_targetRect',
        self._valueOf(value),
    )

  @m_innerTargetRect.SET
  def _setM_innerTargetRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF
    QSGSoftwareInternalImageNode::m_innerTargetRect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_innerTargetRect', value, QRectF)
    #  writes the data member QRectF
    #      QSGSoftwareInternalImageNode::m_innerTargetRect
    self.uglySide.call(
        'ritual_set_28QSGSoftwareInternalImageNode17m_innerTargetRect',
        self._valueOf(value),
    )

  @m_innerSourceRect.SET
  def _setM_innerSourceRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF
    QSGSoftwareInternalImageNode::m_innerSourceRect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_innerSourceRect', value, QRectF)
    #  writes the data member QRectF
    #      QSGSoftwareInternalImageNode::m_innerSourceRect
    self.uglySide.call(
        'ritual_set_28QSGSoftwareInternalImageNode17m_innerSourceRect',
        self._valueOf(value),
    )

  @m_subSourceRect.SET
  def _setM_subSourceRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF
    QSGSoftwareInternalImageNode::m_subSourceRect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_subSourceRect', value, QRectF)
    #  writes the data member QRectF
    #      QSGSoftwareInternalImageNode::m_subSourceRect
    self.uglySide.call(
        'ritual_set_28QSGSoftwareInternalImageNode15m_subSourceRect',
        self._valueOf(value),
    )

  @m_cachedMirroredPixmap.SET
  def _setM_cachedMirroredPixmap(self, value: QPixmap) -> None:
    """
    Writes Qt's data member 'QPixmap
    QSGSoftwareInternalImageNode::m_cachedMirroredPixmap'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPixmap
    if not isinstance(value, QPixmap):
      raise TypeException('m_cachedMirroredPixmap', value, QPixmap)
    #  writes the data member QPixmap
    #      QSGSoftwareInternalImageNode::m_cachedMirroredPixmap
    self.uglySide.call(
        'ritual_set_28QSGSoftwareInternalImageNode22m_cachedMirroredPixmap',
        self._valueOf(value),
    )

  @m_mirrorHorizontally.SET
  def _setM_mirrorHorizontally(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGSoftwareInternalImageNode::m_mirrorHorizontally'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mirrorHorizontally', value, bool)
    #  writes the data member bool
    #      QSGSoftwareInternalImageNode::m_mirrorHorizontally
    self.uglySide.call(
        'ritual_set_28QSGSoftwareInternalImageNode20m_mirrorHorizontally',
        value,
    )

  @m_mirrorVertically.SET
  def _setM_mirrorVertically(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGSoftwareInternalImageNode::m_mirrorVertically'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mirrorVertically', value, bool)
    #  writes the data member bool
    #      QSGSoftwareInternalImageNode::m_mirrorVertically
    self.uglySide.call(
        'ritual_set_28QSGSoftwareInternalImageNode18m_mirrorVertically',
        value,
    )

  @m_textureIsLayer.SET
  def _setM_textureIsLayer(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGSoftwareInternalImageNode::m_textureIsLayer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_textureIsLayer', value, bool)
    #  writes the data member bool
    #      QSGSoftwareInternalImageNode::m_textureIsLayer
    self.uglySide.call(
        'ritual_set_28QSGSoftwareInternalImageNode16m_textureIsLayer', value,
    )

  @m_smooth.SET
  def _setM_smooth(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGSoftwareInternalImageNode::m_smooth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_smooth', value, bool)
    #  writes the data member bool QSGSoftwareInternalImageNode::m_smooth
    self.uglySide.call(
        'ritual_set_28QSGSoftwareInternalImageNode8m_smooth', value,
    )

  @m_tileHorizontal.SET
  def _setM_tileHorizontal(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGSoftwareInternalImageNode::m_tileHorizontal'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_tileHorizontal', value, bool)
    #  writes the data member bool
    #      QSGSoftwareInternalImageNode::m_tileHorizontal
    self.uglySide.call(
        'ritual_set_28QSGSoftwareInternalImageNode16m_tileHorizontal', value,
    )

  @m_tileVertical.SET
  def _setM_tileVertical(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGSoftwareInternalImageNode::m_tileVertical'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_tileVertical', value, bool)
    #  writes the data member bool
    #      QSGSoftwareInternalImageNode::m_tileVertical
    self.uglySide.call(
        'ritual_set_28QSGSoftwareInternalImageNode14m_tileVertical', value,
    )

  @m_cachedMirroredPixmapIsDirty.SET
  def _setM_cachedMirroredPixmapIsDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGSoftwareInternalImageNode::m_cachedMirroredPixmapIsDirty'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_cachedMirroredPixmapIsDirty', value, bool)
    #  writes the data member bool
    #      QSGSoftwareInternalImageNode::m_cachedMirroredPixmapIsDirty
    self.uglySide.call(
        'ritual_set_28QSGSoftwareInternalImageNode29m_cachedMirroredPixmapI'
        'sDirty',
        value,
    )

  @overload(QRectF)
  def setTargetRect(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QSGSoftwareInternalImageNode::setTargetRect(const QRectF
    &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalimagenode.html#setTargetRect

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QSGSoftwareInternalImageNode::setTargetRect(const QRectF &rect)
    ritual = (
        'ritual_ZN28QSGSoftwareInternalImageNode13setTargetRectERK6QRectF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QSGSoftwareInternalImageNode13setTargetRectERK6QR'
          'ectF')
    self.uglySide.call(ritual, self._valueOf(rect))

  @overload(QRectF)
  def setInnerTargetRect(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QSGSoftwareInternalImageNode::setInnerTargetRect(const
    QRectF &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalimagenode.html

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QSGSoftwareInternalImageNode::setInnerTargetRect(const QRectF
    #      &rect)
    ritual = (
        'ritual_ZN28QSGSoftwareInternalImageNode18setInnerTargetRectERK6QRe'
        'ctF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QSGSoftwareInternalImageNode18setInnerTargetRectE'
          'RK6QRectF')
    self.uglySide.call(ritual, self._valueOf(rect))

  @overload(QRectF)
  def setInnerSourceRect(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QSGSoftwareInternalImageNode::setInnerSourceRect(const
    QRectF &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalimagenode.html

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QSGSoftwareInternalImageNode::setInnerSourceRect(const QRectF
    #      &rect)
    ritual = (
        'ritual_ZN28QSGSoftwareInternalImageNode18setInnerSourceRectERK6QRe'
        'ctF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QSGSoftwareInternalImageNode18setInnerSourceRectE'
          'RK6QRectF')
    self.uglySide.call(ritual, self._valueOf(rect))

  @overload(QRectF)
  def setSubSourceRect(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QSGSoftwareInternalImageNode::setSubSourceRect(const
    QRectF &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalimagenode.html#setSubSourceRect

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QSGSoftwareInternalImageNode::setSubSourceRect(const QRectF
    #      &rect)
    ritual = (
        'ritual_ZN28QSGSoftwareInternalImageNode16setSubSourceRectERK6QRect'
        'F')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QSGSoftwareInternalImageNode16setSubSourceRectERK'
          '6QRectF')
    self.uglySide.call(ritual, self._valueOf(rect))

  @overload(QSGTexture)
  @overload(NoneType)
  def setTexture(self, texture: Optional[QSGTexture]) -> None:
    """
    Calls Qt's 'void QSGSoftwareInternalImageNode::setTexture(QSGTexture
    *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalimagenode.html#setTexture

    Parameters
    ----------

    texture : Optional[QSGTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGSoftwareInternalImageNode::setTexture(QSGTexture *texture)
    self.uglySide.call(
        'ritual_ZN28QSGSoftwareInternalImageNode10setTextureEP10QSGTexture',
        self._addressOf(texture),
    )

  @overload(bool, bool)
  def setMirror(
      self,
      mirrorHorizontally: bool,
      mirrorVertically: bool,
  ) -> None:
    """
    Calls Qt's 'void QSGSoftwareInternalImageNode::setMirror(bool
    mirrorHorizontally, bool mirrorVertically)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalimagenode.html#setMirror

    Parameters
    ----------

    mirrorHorizontally : bool
      Passed on as it is.

    mirrorVertically : bool
      Passed on as it is.
    """
    #  void QSGSoftwareInternalImageNode::setMirror(bool mirrorHorizontally,
    #      bool mirrorVertically)
    ritual = 'ritual_ZN28QSGSoftwareInternalImageNode9setMirrorEbb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN28QSGSoftwareInternalImageNode9setMirrorEbb'
    self.uglySide.call(ritual, mirrorHorizontally, mirrorVertically)

  @overload(QSGTexture.Filtering)
  def setMipmapFiltering(self, filtering: QSGTexture.Filtering) -> None:
    """
    Calls Qt's 'void
    QSGSoftwareInternalImageNode::setMipmapFiltering(QSGTexture::Filtering
    filtering)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalimagenode.html

    Parameters
    ----------

    filtering : QSGTexture.Filtering
      Passed on as its number.
    """
    #  void QSGSoftwareInternalImageNode::setMipmapFiltering(QSGTexture::
    #      Filtering filtering)
    ritual = (
        'ritual_ZN28QSGSoftwareInternalImageNode18setMipmapFilteringEN10QSG'
        'Texture9FilteringE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QSGSoftwareInternalImageNode18setMipmapFilteringE'
          'N10QSGTexture9FilteringE')
    self.uglySide.call(ritual, filtering.value)

  @overload(QSGTexture.Filtering)
  def setFiltering(self, filtering: QSGTexture.Filtering) -> None:
    """
    Calls Qt's 'void
    QSGSoftwareInternalImageNode::setFiltering(QSGTexture::Filtering
    filtering)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalimagenode.html#setFiltering

    Parameters
    ----------

    filtering : QSGTexture.Filtering
      Passed on as its number.
    """
    #  void QSGSoftwareInternalImageNode::setFiltering(QSGTexture::Filtering
    #      filtering)
    ritual = (
        'ritual_ZN28QSGSoftwareInternalImageNode12setFilteringEN10QSGTextur'
        'e9FilteringE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QSGSoftwareInternalImageNode12setFilteringEN10QSG'
          'Texture9FilteringE')
    self.uglySide.call(ritual, filtering.value)

  @overload(QSGTexture.WrapMode)
  def setHorizontalWrapMode(self, wrapMode: QSGTexture.WrapMode) -> None:
    """
    Calls Qt's 'void
    QSGSoftwareInternalImageNode::setHorizontalWrapMode(QSGTexture::WrapMode
    wrapMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalimagenode.html

    Parameters
    ----------

    wrapMode : QSGTexture.WrapMode
      Passed on as its number.
    """
    #  void QSGSoftwareInternalImageNode::setHorizontalWrapMode(QSGTexture::
    #      WrapMode wrapMode)
    ritual = (
        'ritual_ZN28QSGSoftwareInternalImageNode21setHorizontalWrapModeEN10'
        'QSGTexture8WrapModeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QSGSoftwareInternalImageNode21setHorizontalWrapMo'
          'deEN10QSGTexture8WrapModeE')
    self.uglySide.call(ritual, wrapMode.value)

  @overload(QSGTexture.WrapMode)
  def setVerticalWrapMode(self, wrapMode: QSGTexture.WrapMode) -> None:
    """
    Calls Qt's 'void
    QSGSoftwareInternalImageNode::setVerticalWrapMode(QSGTexture::WrapMode
    wrapMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalimagenode.html

    Parameters
    ----------

    wrapMode : QSGTexture.WrapMode
      Passed on as its number.
    """
    #  void QSGSoftwareInternalImageNode::setVerticalWrapMode(QSGTexture::
    #      WrapMode wrapMode)
    ritual = (
        'ritual_ZN28QSGSoftwareInternalImageNode19setVerticalWrapModeEN10QS'
        'GTexture8WrapModeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QSGSoftwareInternalImageNode19setVerticalWrapMode'
          'EN10QSGTexture8WrapModeE')
    self.uglySide.call(ritual, wrapMode.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QSGSoftwareInternalImageNode::QSGSoftwareInternalImageNode()':
    leans on 'QSGSoftwareLayer::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSGSoftwareInternalImageNode.__init__' has no cute function yet. "
        "Qt's "
        "'QSGSoftwareInternalImageNode::QSGSoftwareInternalImageNode()': "
        "leans on 'QSGSoftwareLayer::staticMetaObject', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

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

  def update(self) -> None:
    """
    Calls Qt's 'void QSGSoftwareInternalImageNode::update()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalimagenode.html#update
    """
    #  void QSGSoftwareInternalImageNode::update()
    self.uglySide.call('ritual_ZN28QSGSoftwareInternalImageNode6updateEv')

  def preprocess(self) -> None:
    """
    Calls Qt's 'void QSGSoftwareInternalImageNode::preprocess()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalimagenode.html#preprocess
    """
    #  void QSGSoftwareInternalImageNode::preprocess()
    ritual = 'ritual_ZN28QSGSoftwareInternalImageNode10preprocessEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN28QSGSoftwareInternalImageNode10preprocessEv'
    self.uglySide.call(ritual)

  @staticmethod
  def paint(*__, **_) -> Never:
    """
    Qt's 'void QSGSoftwareInternalImageNode::paint(QPainter *painter)': leans
    on 'QSGSoftwareLayer::staticMetaObject', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSGSoftwareInternalImageNode.paint' has no cute function yet. "
        "Qt's 'void QSGSoftwareInternalImageNode::paint(QPainter "
        "*painter)': leans on 'QSGSoftwareLayer::staticMetaObject', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def pixmap(*__, **_) -> Never:
    """
    Qt's 'const QPixmap &QSGSoftwareInternalImageNode::pixmap() const': leans
    on 'QSGSoftwareLayer::staticMetaObject', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSGSoftwareInternalImageNode.pixmap' has no cute function yet. "
        "Qt's 'const QPixmap &QSGSoftwareInternalImageNode::pixmap() "
        "const': leans on 'QSGSoftwareLayer::staticMetaObject', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def updateCachedMirroredPixmap(*__, **_) -> Never:
    """
    Qt's 'void QSGSoftwareInternalImageNode::updateCachedMirroredPixmap()':
    leans on 'QSGSoftwareLayer::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSGSoftwareInternalImageNode.updateCachedMirroredPixmap' has no "
        "cute function yet. Qt's 'void "
        "QSGSoftwareInternalImageNode::updateCachedMirroredPixmap()': leans "
        "on 'QSGSoftwareLayer::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")
