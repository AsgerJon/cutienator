"""
QSGSoftwareSpriteNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgsoftwarespritenode_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSGSoftwareSpriteNode to be private: it declares the class in a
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

  from ..QtCore import QPoint, QRectF, QSize, QSizeF
  from ..QtGui import QPainter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QPoint = WAIT['QPoint']
  QSize = WAIT['QSize']
  QSizeF = WAIT['QSizeF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGSoftwareSpriteNode(QSGSpriteNode):
  """
  The cute side of Qt's QSGSoftwareSpriteNode: a plain Python object standing
  in front of one C++ QSGSoftwareSpriteNode.

  It is built on the cute 'QSGSpriteNode', as Qt's QSGSoftwareSpriteNode is
  built on Qt's QSGSpriteNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGSoftwareSpriteNode that has a ritual and that
  Python can call so far, 12 names in all: 'setTexture', 'setTime',
  'setSourceA', 'setSourceB', 'setSpriteSize', 'setSheetSize', 'setSize',
  'setFiltering', 'update', 'paint', 'isOpaque', 'rect'. None can be made
  from Python: one comes out of a function of another class that gives one
  back. The data members of Qt's QSGSoftwareSpriteNode that Python can read
  are attributes, 7 in all: 'm_texture', 'm_time', 'm_sourceA', 'm_sourceB',
  'm_spriteSize', 'm_sheetSize', 'm_size'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGSoftwareSpriteNode::~QSGSoftwareSpriteNode()': the destructor:
    Python never removes a C++ QSGSoftwareSpriteNode.

  What has no ritual
  ------------------

  1 of the 14 functions Qt declares: 1 leans on 'QSGSoftwarePixmapTexture.

  What to expect
  --------------

  - The C++ QSGSoftwareSpriteNode is created at the first use, not by
    'QSGSoftwareSpriteNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGSoftwareSpriteNode.
  - Each name of Qt's QSGSoftwareSpriteNode that has no cute function yet,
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
  __qt_class__ = 'QSGSoftwareSpriteNode'

  #  A C++ QSGSoftwareSpriteNode Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGSoftwareSpriteNode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGSoftwareSpriteNode, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_texture = Field()
  m_time = Field()
  m_sourceA = Field()
  m_sourceB = Field()
  m_spriteSize = Field()
  m_sheetSize = Field()
  m_size = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.GET
  def _getM_texture(self) -> Optional[QSGSoftwarePixmapTexture]:
    """
    Reads Qt's data member 'QSGSoftwarePixmapTexture *
    QSGSoftwareSpriteNode::m_texture'.
    """
    #  reads the data member QSGSoftwarePixmapTexture *
    #      QSGSoftwareSpriteNode::m_texture
    address = self.uglySide.call(
        'ritual_get_21QSGSoftwareSpriteNode9m_texture',
    )
    from . import QSGSoftwarePixmapTexture
    return QSGSoftwarePixmapTexture._cuteAt(address)

  @m_time.GET
  def _getM_time(self) -> float:
    """
    Reads Qt's data member 'float QSGSoftwareSpriteNode::m_time'.
    """
    #  reads the data member float QSGSoftwareSpriteNode::m_time
    return self.uglySide.call('ritual_get_21QSGSoftwareSpriteNode6m_time')

  @m_sourceA.GET
  def _getM_sourceA(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QSGSoftwareSpriteNode::m_sourceA' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGSoftwareSpriteNode. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPoint QSGSoftwareSpriteNode::m_sourceA
    address = self.uglySide.call(
        'ritual_get_21QSGSoftwareSpriteNode9m_sourceA',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_sourceB.GET
  def _getM_sourceB(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QSGSoftwareSpriteNode::m_sourceB' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGSoftwareSpriteNode. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPoint QSGSoftwareSpriteNode::m_sourceB
    address = self.uglySide.call(
        'ritual_get_21QSGSoftwareSpriteNode9m_sourceB',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_spriteSize.GET
  def _getM_spriteSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QSGSoftwareSpriteNode::m_spriteSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGSoftwareSpriteNode. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSize QSGSoftwareSpriteNode::m_spriteSize
    address = self.uglySide.call(
        'ritual_get_21QSGSoftwareSpriteNode12m_spriteSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_sheetSize.GET
  def _getM_sheetSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QSGSoftwareSpriteNode::m_sheetSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGSoftwareSpriteNode. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSize QSGSoftwareSpriteNode::m_sheetSize
    address = self.uglySide.call(
        'ritual_get_21QSGSoftwareSpriteNode11m_sheetSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_size.GET
  def _getM_size(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF QSGSoftwareSpriteNode::m_size' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSGSoftwareSpriteNode. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSizeF QSGSoftwareSpriteNode::m_size
    address = self.uglySide.call('ritual_get_21QSGSoftwareSpriteNode6m_size')
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  def isOpaque(self) -> bool:
    """
    Calls Qt's 'bool QSGSoftwareSpriteNode::isOpaque() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarespritenode.html#isOpaque
    """
    #  bool QSGSoftwareSpriteNode::isOpaque() const
    return self.uglySide.call('ritual_ZNK21QSGSoftwareSpriteNode8isOpaqueEv')

  def rect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QSGSoftwareSpriteNode::rect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgsoftwarespritenode.html#rect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSGSoftwareSpriteNode::rect() const
    address = self.uglySide.call('ritual_ZNK21QSGSoftwareSpriteNode4rectEv')
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.SET
  def _setM_texture(self, value: QSGSoftwarePixmapTexture) -> None:
    """
    Writes Qt's data member 'QSGSoftwarePixmapTexture *
    QSGSoftwareSpriteNode::m_texture'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSGSoftwarePixmapTexture
    if not isinstance(value, (QSGSoftwarePixmapTexture, NoneType)):
      raise TypeException(
          'm_texture', value, QSGSoftwarePixmapTexture, NoneType)
    #  writes the data member QSGSoftwarePixmapTexture *
    #      QSGSoftwareSpriteNode::m_texture
    self.uglySide.call(
        'ritual_set_21QSGSoftwareSpriteNode9m_texture',
        self._addressOf(value),
    )

  @m_time.SET
  def _setM_time(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSGSoftwareSpriteNode::m_time'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_time', value, int, float)
    #  writes the data member float QSGSoftwareSpriteNode::m_time
    self.uglySide.call('ritual_set_21QSGSoftwareSpriteNode6m_time', value)

  @m_sourceA.SET
  def _setM_sourceA(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QSGSoftwareSpriteNode::m_sourceA'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_sourceA', value, QPoint)
    #  writes the data member QPoint QSGSoftwareSpriteNode::m_sourceA
    self.uglySide.call(
        'ritual_set_21QSGSoftwareSpriteNode9m_sourceA', self._valueOf(value),
    )

  @m_sourceB.SET
  def _setM_sourceB(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QSGSoftwareSpriteNode::m_sourceB'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_sourceB', value, QPoint)
    #  writes the data member QPoint QSGSoftwareSpriteNode::m_sourceB
    self.uglySide.call(
        'ritual_set_21QSGSoftwareSpriteNode9m_sourceB', self._valueOf(value),
    )

  @m_spriteSize.SET
  def _setM_spriteSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QSGSoftwareSpriteNode::m_spriteSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_spriteSize', value, QSize)
    #  writes the data member QSize QSGSoftwareSpriteNode::m_spriteSize
    self.uglySide.call(
        'ritual_set_21QSGSoftwareSpriteNode12m_spriteSize',
        self._valueOf(value),
    )

  @m_sheetSize.SET
  def _setM_sheetSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QSGSoftwareSpriteNode::m_sheetSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_sheetSize', value, QSize)
    #  writes the data member QSize QSGSoftwareSpriteNode::m_sheetSize
    self.uglySide.call(
        'ritual_set_21QSGSoftwareSpriteNode11m_sheetSize',
        self._valueOf(value),
    )

  @m_size.SET
  def _setM_size(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF QSGSoftwareSpriteNode::m_size'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('m_size', value, QSizeF)
    #  writes the data member QSizeF QSGSoftwareSpriteNode::m_size
    self.uglySide.call(
        'ritual_set_21QSGSoftwareSpriteNode6m_size', self._valueOf(value),
    )

  @overload(QSGTexture)
  @overload(NoneType)
  def setTexture(self, texture: Optional[QSGTexture]) -> None:
    """
    Calls Qt's 'void QSGSoftwareSpriteNode::setTexture(QSGTexture *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarespritenode.html#setTexture

    Parameters
    ----------

    texture : Optional[QSGTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGSoftwareSpriteNode::setTexture(QSGTexture *texture)
    self.uglySide.call(
        'ritual_ZN21QSGSoftwareSpriteNode10setTextureEP10QSGTexture',
        self._addressOf(texture),
    )

  @overload(float)
  def setTime(self, time: float) -> None:
    """
    Calls Qt's 'void QSGSoftwareSpriteNode::setTime(float time)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgsoftwarespritenode.html#setTime

    Parameters
    ----------

    time : float
      Passed on as it is.
    """
    #  void QSGSoftwareSpriteNode::setTime(float time)
    ritual = 'ritual_ZN21QSGSoftwareSpriteNode7setTimeEf'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSGSoftwareSpriteNode7setTimeEf'
    self.uglySide.call(ritual, time)

  @overload(QPoint)
  def setSourceA(self, source: QPoint) -> None:
    """
    Calls Qt's 'void QSGSoftwareSpriteNode::setSourceA(const QPoint
    &source)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarespritenode.html#setSourceA

    Parameters
    ----------

    source : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void QSGSoftwareSpriteNode::setSourceA(const QPoint &source)
    ritual = 'ritual_ZN21QSGSoftwareSpriteNode10setSourceAERK6QPoint'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSGSoftwareSpriteNode10setSourceAERK6QPoint'
    self.uglySide.call(ritual, self._valueOf(source))

  @overload(QPoint)
  def setSourceB(self, source: QPoint) -> None:
    """
    Calls Qt's 'void QSGSoftwareSpriteNode::setSourceB(const QPoint
    &source)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarespritenode.html#setSourceB

    Parameters
    ----------

    source : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void QSGSoftwareSpriteNode::setSourceB(const QPoint &source)
    ritual = 'ritual_ZN21QSGSoftwareSpriteNode10setSourceBERK6QPoint'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSGSoftwareSpriteNode10setSourceBERK6QPoint'
    self.uglySide.call(ritual, self._valueOf(source))

  @overload(QSize)
  def setSpriteSize(self, size: QSize) -> None:
    """
    Calls Qt's 'void QSGSoftwareSpriteNode::setSpriteSize(const QSize
    &size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarespritenode.html#setSpriteSize

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QSGSoftwareSpriteNode::setSpriteSize(const QSize &size)
    ritual = 'ritual_ZN21QSGSoftwareSpriteNode13setSpriteSizeERK5QSize'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSGSoftwareSpriteNode13setSpriteSizeERK5QSize'
    self.uglySide.call(ritual, self._valueOf(size))

  @overload(QSize)
  def setSheetSize(self, size: QSize) -> None:
    """
    Calls Qt's 'void QSGSoftwareSpriteNode::setSheetSize(const QSize &size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarespritenode.html#setSheetSize

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QSGSoftwareSpriteNode::setSheetSize(const QSize &size)
    ritual = 'ritual_ZN21QSGSoftwareSpriteNode12setSheetSizeERK5QSize'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSGSoftwareSpriteNode12setSheetSizeERK5QSize'
    self.uglySide.call(ritual, self._valueOf(size))

  @overload(QSizeF)
  def setSize(self, size: QSizeF) -> None:
    """
    Calls Qt's 'void QSGSoftwareSpriteNode::setSize(const QSizeF &size)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgsoftwarespritenode.html#setSize

    Parameters
    ----------

    size : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  void QSGSoftwareSpriteNode::setSize(const QSizeF &size)
    ritual = 'ritual_ZN21QSGSoftwareSpriteNode7setSizeERK6QSizeF'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSGSoftwareSpriteNode7setSizeERK6QSizeF'
    self.uglySide.call(ritual, self._valueOf(size))

  @overload(QSGTexture.Filtering)
  def setFiltering(self, filtering: QSGTexture.Filtering) -> None:
    """
    Calls Qt's 'void
    QSGSoftwareSpriteNode::setFiltering(QSGTexture::Filtering filtering)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarespritenode.html#setFiltering

    Parameters
    ----------

    filtering : QSGTexture.Filtering
      Passed on as its number.
    """
    #  void QSGSoftwareSpriteNode::setFiltering(QSGTexture::Filtering
    #      filtering)
    ritual = (
        'ritual_ZN21QSGSoftwareSpriteNode12setFilteringEN10QSGTexture9Filte'
        'ringE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QSGSoftwareSpriteNode12setFilteringEN10QSGTexture'
          '9FilteringE')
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
    Qt's 'QSGSoftwareSpriteNode::QSGSoftwareSpriteNode()': leans on
    'QSGSoftwarePixmapTexture::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSGSoftwareSpriteNode.__init__' has no cute function yet. Qt's "
        "'QSGSoftwareSpriteNode::QSGSoftwareSpriteNode()': leans on "
        "'QSGSoftwarePixmapTexture::staticMetaObject', which Qt's source "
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
    Calls Qt's 'void QSGSoftwareSpriteNode::update()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgsoftwarespritenode.html#update
    """
    #  void QSGSoftwareSpriteNode::update()
    ritual = 'ritual_ZN21QSGSoftwareSpriteNode6updateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSGSoftwareSpriteNode6updateEv'
    self.uglySide.call(ritual)

  @overload(QPainter)
  @overload(NoneType)
  def paint(self, painter: Optional[QPainter]) -> None:
    """
    Calls Qt's 'void QSGSoftwareSpriteNode::paint(QPainter *painter)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgsoftwarespritenode.html#paint

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGSoftwareSpriteNode::paint(QPainter *painter)
    self.uglySide.call(
        'ritual_ZN21QSGSoftwareSpriteNode5paintEP8QPainter',
        self._addressOf(painter),
    )
