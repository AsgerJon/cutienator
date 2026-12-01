"""
QSGDefaultSpriteNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgdefaultspritenode_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSGDefaultSpriteNode to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QSGSpriteNode, QSGTexture

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QPoint, QSize, QSizeF
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPoint = WAIT['QPoint']
  QSize = WAIT['QSize']
  QSizeF = WAIT['QSizeF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGDefaultSpriteNode(QSGSpriteNode):
  """
  The cute side of Qt's QSGDefaultSpriteNode: a plain Python object standing
  in front of one C++ QSGDefaultSpriteNode.

  It is built on the cute 'QSGSpriteNode', as Qt's QSGDefaultSpriteNode is
  built on Qt's QSGSpriteNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGDefaultSpriteNode that has a ritual and that
  Python can call so far, 10 names in all: 'setTexture', 'setTime',
  'setSourceA', 'setSourceB', 'setSpriteSize', 'setSheetSize', 'setSize',
  'setFiltering', 'update', 'updateGeometry'. None can be made from Python:
  one comes out of a function of another class that gives one back. The data
  members of Qt's QSGDefaultSpriteNode that Python can read are attributes, 8
  in all: 'm_material', 'm_geometry', 'm_geometryDirty', 'm_sourceA',
  'm_sourceB', 'm_spriteSize', 'm_sheetSize', 'm_size'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member QQuickSpriteMaterial *
    QSGDefaultSpriteNode::m_material': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  1 of the 11 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QSGDefaultSpriteNode is created at the first use, not by
    'QSGDefaultSpriteNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGDefaultSpriteNode.
  - Each name of Qt's QSGDefaultSpriteNode that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGDefaultSpriteNode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGDefaultSpriteNode, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_material = Field()
  m_geometry = Field()
  m_geometryDirty = Field()
  m_sourceA = Field()
  m_sourceB = Field()
  m_spriteSize = Field()
  m_sheetSize = Field()
  m_size = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_material.GET
  def _getM_material(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQuickSpriteMaterial *
    QSGDefaultSpriteNode::m_material'.
    """
    #  reads the data member QQuickSpriteMaterial *
    #      QSGDefaultSpriteNode::m_material
    return self.uglySide.call(
        'ritual_get_20QSGDefaultSpriteNode10m_material',
    )

  @m_geometry.GET
  def _getM_geometry(self) -> Optional[QSGGeometry]:
    """
    Reads Qt's data member 'QSGGeometry * QSGDefaultSpriteNode::m_geometry'.
    """
    #  reads the data member QSGGeometry * QSGDefaultSpriteNode::m_geometry
    address = self.uglySide.call(
        'ritual_get_20QSGDefaultSpriteNode10m_geometry',
    )
    from . import QSGGeometry
    return QSGGeometry._cuteAt(address)

  @m_geometryDirty.GET
  def _getM_geometryDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QSGDefaultSpriteNode::m_geometryDirty'.
    """
    #  reads the data member bool QSGDefaultSpriteNode::m_geometryDirty
    return self.uglySide.call(
        'ritual_get_20QSGDefaultSpriteNode15m_geometryDirty',
    )

  @m_sourceA.GET
  def _getM_sourceA(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QSGDefaultSpriteNode::m_sourceA' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSGDefaultSpriteNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPoint QSGDefaultSpriteNode::m_sourceA
    address = self.uglySide.call(
        'ritual_get_20QSGDefaultSpriteNode9m_sourceA',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_sourceB.GET
  def _getM_sourceB(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QSGDefaultSpriteNode::m_sourceB' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSGDefaultSpriteNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPoint QSGDefaultSpriteNode::m_sourceB
    address = self.uglySide.call(
        'ritual_get_20QSGDefaultSpriteNode9m_sourceB',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_spriteSize.GET
  def _getM_spriteSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QSGDefaultSpriteNode::m_spriteSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGDefaultSpriteNode. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSize QSGDefaultSpriteNode::m_spriteSize
    address = self.uglySide.call(
        'ritual_get_20QSGDefaultSpriteNode12m_spriteSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_sheetSize.GET
  def _getM_sheetSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QSGDefaultSpriteNode::m_sheetSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGDefaultSpriteNode. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSize QSGDefaultSpriteNode::m_sheetSize
    address = self.uglySide.call(
        'ritual_get_20QSGDefaultSpriteNode11m_sheetSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_size.GET
  def _getM_size(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF QSGDefaultSpriteNode::m_size' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSGDefaultSpriteNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSizeF QSGDefaultSpriteNode::m_size
    address = self.uglySide.call('ritual_get_20QSGDefaultSpriteNode6m_size')
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_geometry.SET
  def _setM_geometry(self, value: QSGGeometry) -> None:
    """
    Writes Qt's data member 'QSGGeometry * QSGDefaultSpriteNode::m_geometry'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSGGeometry
    if not isinstance(value, (QSGGeometry, NoneType)):
      raise TypeException('m_geometry', value, QSGGeometry, NoneType)
    #  writes the data member QSGGeometry * QSGDefaultSpriteNode::m_geometry
    self.uglySide.call(
        'ritual_set_20QSGDefaultSpriteNode10m_geometry',
        self._addressOf(value),
    )

  @m_geometryDirty.SET
  def _setM_geometryDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGDefaultSpriteNode::m_geometryDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_geometryDirty', value, bool)
    #  writes the data member bool QSGDefaultSpriteNode::m_geometryDirty
    self.uglySide.call(
        'ritual_set_20QSGDefaultSpriteNode15m_geometryDirty', value,
    )

  @m_sourceA.SET
  def _setM_sourceA(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QSGDefaultSpriteNode::m_sourceA'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_sourceA', value, QPoint)
    #  writes the data member QPoint QSGDefaultSpriteNode::m_sourceA
    self.uglySide.call(
        'ritual_set_20QSGDefaultSpriteNode9m_sourceA', self._valueOf(value),
    )

  @m_sourceB.SET
  def _setM_sourceB(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QSGDefaultSpriteNode::m_sourceB'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_sourceB', value, QPoint)
    #  writes the data member QPoint QSGDefaultSpriteNode::m_sourceB
    self.uglySide.call(
        'ritual_set_20QSGDefaultSpriteNode9m_sourceB', self._valueOf(value),
    )

  @m_spriteSize.SET
  def _setM_spriteSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QSGDefaultSpriteNode::m_spriteSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_spriteSize', value, QSize)
    #  writes the data member QSize QSGDefaultSpriteNode::m_spriteSize
    self.uglySide.call(
        'ritual_set_20QSGDefaultSpriteNode12m_spriteSize',
        self._valueOf(value),
    )

  @m_sheetSize.SET
  def _setM_sheetSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QSGDefaultSpriteNode::m_sheetSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_sheetSize', value, QSize)
    #  writes the data member QSize QSGDefaultSpriteNode::m_sheetSize
    self.uglySide.call(
        'ritual_set_20QSGDefaultSpriteNode11m_sheetSize',
        self._valueOf(value),
    )

  @m_size.SET
  def _setM_size(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF QSGDefaultSpriteNode::m_size'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('m_size', value, QSizeF)
    #  writes the data member QSizeF QSGDefaultSpriteNode::m_size
    self.uglySide.call(
        'ritual_set_20QSGDefaultSpriteNode6m_size', self._valueOf(value),
    )

  @overload(QSGTexture)
  @overload(NoneType)
  def setTexture(self, texture: Optional[QSGTexture]) -> None:
    """
    Calls Qt's 'void QSGDefaultSpriteNode::setTexture(QSGTexture *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultspritenode.html#setTexture

    Parameters
    ----------

    texture : Optional[QSGTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGDefaultSpriteNode::setTexture(QSGTexture *texture)
    ritual = 'ritual_ZN20QSGDefaultSpriteNode10setTextureEP10QSGTexture'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QSGDefaultSpriteNode10setTextureEP10QSGTexture')
    self.uglySide.call(ritual, self._addressOf(texture))

  @overload(float)
  def setTime(self, time: float) -> None:
    """
    Calls Qt's 'void QSGDefaultSpriteNode::setTime(float time)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgdefaultspritenode.html#setTime

    Parameters
    ----------

    time : float
      Passed on as it is.
    """
    #  void QSGDefaultSpriteNode::setTime(float time)
    ritual = 'ritual_ZN20QSGDefaultSpriteNode7setTimeEf'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QSGDefaultSpriteNode7setTimeEf'
    self.uglySide.call(ritual, time)

  @overload(QPoint)
  def setSourceA(self, source: QPoint) -> None:
    """
    Calls Qt's 'void QSGDefaultSpriteNode::setSourceA(const QPoint &source)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultspritenode.html#setSourceA

    Parameters
    ----------

    source : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void QSGDefaultSpriteNode::setSourceA(const QPoint &source)
    ritual = 'ritual_ZN20QSGDefaultSpriteNode10setSourceAERK6QPoint'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QSGDefaultSpriteNode10setSourceAERK6QPoint'
    self.uglySide.call(ritual, self._valueOf(source))

  @overload(QPoint)
  def setSourceB(self, source: QPoint) -> None:
    """
    Calls Qt's 'void QSGDefaultSpriteNode::setSourceB(const QPoint &source)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultspritenode.html#setSourceB

    Parameters
    ----------

    source : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void QSGDefaultSpriteNode::setSourceB(const QPoint &source)
    ritual = 'ritual_ZN20QSGDefaultSpriteNode10setSourceBERK6QPoint'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QSGDefaultSpriteNode10setSourceBERK6QPoint'
    self.uglySide.call(ritual, self._valueOf(source))

  @overload(QSize)
  def setSpriteSize(self, size: QSize) -> None:
    """
    Calls Qt's 'void QSGDefaultSpriteNode::setSpriteSize(const QSize &size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultspritenode.html#setSpriteSize

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QSGDefaultSpriteNode::setSpriteSize(const QSize &size)
    ritual = 'ritual_ZN20QSGDefaultSpriteNode13setSpriteSizeERK5QSize'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QSGDefaultSpriteNode13setSpriteSizeERK5QSize'
    self.uglySide.call(ritual, self._valueOf(size))

  @overload(QSize)
  def setSheetSize(self, size: QSize) -> None:
    """
    Calls Qt's 'void QSGDefaultSpriteNode::setSheetSize(const QSize &size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultspritenode.html#setSheetSize

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QSGDefaultSpriteNode::setSheetSize(const QSize &size)
    ritual = 'ritual_ZN20QSGDefaultSpriteNode12setSheetSizeERK5QSize'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QSGDefaultSpriteNode12setSheetSizeERK5QSize'
    self.uglySide.call(ritual, self._valueOf(size))

  @overload(QSizeF)
  def setSize(self, size: QSizeF) -> None:
    """
    Calls Qt's 'void QSGDefaultSpriteNode::setSize(const QSizeF &size)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgdefaultspritenode.html#setSize

    Parameters
    ----------

    size : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  void QSGDefaultSpriteNode::setSize(const QSizeF &size)
    ritual = 'ritual_ZN20QSGDefaultSpriteNode7setSizeERK6QSizeF'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QSGDefaultSpriteNode7setSizeERK6QSizeF'
    self.uglySide.call(ritual, self._valueOf(size))

  @overload(QSGTexture.Filtering)
  def setFiltering(self, filtering: QSGTexture.Filtering) -> None:
    """
    Calls Qt's 'void QSGDefaultSpriteNode::setFiltering(QSGTexture::Filtering
    filtering)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultspritenode.html#setFiltering

    Parameters
    ----------

    filtering : QSGTexture.Filtering
      Passed on as its number.
    """
    #  void QSGDefaultSpriteNode::setFiltering(QSGTexture::Filtering
    #      filtering)
    ritual = (
        'ritual_ZN20QSGDefaultSpriteNode12setFilteringEN10QSGTexture9Filter'
        'ingE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QSGDefaultSpriteNode12setFilteringEN10QSGTexture9'
          'FilteringE')
    self.uglySide.call(ritual, filtering.value)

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
    Qt's 'QSGDefaultSpriteNode::QSGDefaultSpriteNode()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'Sprite_AttributeSet'.
    """
    raise NotImplementedError(
        "'QSGDefaultSpriteNode.__init__' has no cute function yet. Qt's "
        "'QSGDefaultSpriteNode::QSGDefaultSpriteNode()': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'Sprite_AttributeSet'.")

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
    Calls Qt's 'void QSGDefaultSpriteNode::update()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgdefaultspritenode.html#update
    """
    #  void QSGDefaultSpriteNode::update()
    ritual = 'ritual_ZN20QSGDefaultSpriteNode6updateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QSGDefaultSpriteNode6updateEv'
    self.uglySide.call(ritual)

  def updateGeometry(self) -> None:
    """
    Calls Qt's 'void QSGDefaultSpriteNode::updateGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultspritenode.html#updateGeometry
    """
    #  void QSGDefaultSpriteNode::updateGeometry()
    self.uglySide.call('ritual_ZN20QSGDefaultSpriteNode14updateGeometryEv')
