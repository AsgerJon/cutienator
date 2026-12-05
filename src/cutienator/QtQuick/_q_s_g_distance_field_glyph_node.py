"""
QSGDistanceFieldGlyphNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgdistancefieldglyphnode_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSGDistanceFieldGlyphNode to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSet
from . import QQuickText, QSGDistanceFieldGlyphCache
from . import QSGDistanceFieldGlyphConsumer, QSGGlyphNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QPointF
  from ..QtGui import QColor, QGlyphRun
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QGlyphRun = WAIT['QGlyphRun']
  QPointF = WAIT['QPointF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGDistanceFieldGlyphNode(QSGGlyphNode, QSGDistanceFieldGlyphConsumer):
  """
  The cute side of Qt's QSGDistanceFieldGlyphNode: a plain Python object
  standing in front of one C++ QSGDistanceFieldGlyphNode.

  It is built on the cute 'QSGGlyphNode', as Qt's QSGDistanceFieldGlyphNode
  is built on Qt's QSGGlyphNode, and has everything that class has. It is
  built on the cute 'QSGDistanceFieldGlyphConsumer' as well, as Qt's
  QSGDistanceFieldGlyphNode is built on Qt's QSGDistanceFieldGlyphConsumer
  too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGDistanceFieldGlyphNode that has a ritual and that
  Python can call so far, 14 names in all: 'baseLine', 'setGlyphs',
  'setColor', 'setPreferredAntialiasingMode', 'setRenderTypeQuality',
  'setStyle', 'setStyleColor', 'update', 'preprocess', 'invalidateGlyphs',
  'recycle', 'cleanup', 'setGlyphNodeType', 'updateMaterial'. None can be
  made from Python: one comes out of a function of another class that gives
  one back. The data members of Qt's QSGDistanceFieldGlyphNode that Python
  can read are attributes, 18 in all: 'm_glyphNodeType', 'm_color',
  'm_baseLine', 'm_context', 'm_material', 'm_originalPosition',
  'm_position', 'm_glyphs', 'm_glyph_cache', 'm_style', 'm_styleColor',
  'm_antialiasingMode', 'm_boundingRect', 'm_texture', 'm_renderTypeQuality',
  'm_allGlyphIndexesLookup', 'm_dirtyGeometry', 'm_dirtyMaterial'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGDistanceFieldGlyphNode::~QSGDistanceFieldGlyphNode()': the
    destructor: Python never removes a C++ QSGDistanceFieldGlyphNode.

  What has no ritual
  ------------------

  2 of the 17 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'non-virtual thunk to QSGDistanceFieldGlyphNode.

  What to expect
  --------------

  - The C++ QSGDistanceFieldGlyphNode is created at the first use, not by
    'QSGDistanceFieldGlyphNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGDistanceFieldGlyphNode.
  - Each name of Qt's QSGDistanceFieldGlyphNode that has no cute function
    yet, '__init__', 'updateGeometry', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QSGDistanceFieldGlyphNode, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class DistanceFieldGlyphNodeType(CuteNum):
    """
    The enum 'QSGDistanceFieldGlyphNode::DistanceFieldGlyphNodeType' of Qt,
    with the 2 names Qt gives in it.
    """

    RootGlyphNode = Kee[int](0)
    SubGlyphNode = Kee[int](1)

  #  The classes Qt writes inside QSGDistanceFieldGlyphNode, each a class in
  #  here as in C++.

  class GlyphInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGDistanceFieldGlyphNode::GlyphInfo: a plain
    Python object standing in front of one C++
    QSGDistanceFieldGlyphNode::GlyphInfo.

    C++ hands a QSGDistanceFieldGlyphNode::GlyphInfo around as a copy, so
    every C++ QSGDistanceFieldGlyphNode::GlyphInfo behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QSGDistanceFieldGlyphNode::GlyphInfo yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSGDistanceFieldGlyphNode::GlyphInfo that Python can read are attributes,
    2 in all: 'indexes', 'positions'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGDistanceFieldGlyphNode::GlyphInfo::~GlyphInfo()': the
      destructor: Python removes its C++ QSGDistanceFieldGlyphNode::GlyphInfo
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSGDistanceFieldGlyphNode::GlyphInfo is created at the first
      use, not by 'QSGDistanceFieldGlyphNode::GlyphInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGDistanceFieldGlyphNode::GlyphInfo back gives a
      copy the ritual made for Python, in a new cute
      QSGDistanceFieldGlyphNode::GlyphInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGDistanceFieldGlyphNode::GlyphInfo'

    #  Qt's '~QSGDistanceFieldGlyphNode::GlyphInfo()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QSGDistanceFieldGlyphNode::GlyphInfo behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN25QSGDistanceFieldGlyphNode9GlyphInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGDistanceFieldGlyphNode::GlyphInfo, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    indexes = Field()
    positions = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @indexes.GET
    def _getIndexes(self) -> QList['quint32']:
      """
      Reads Qt's data member 'QList<quint32>
      QSGDistanceFieldGlyphNode::GlyphInfo::indexes' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSGDistanceFieldGlyphNode::GlyphInfo. It keeps this object alive while
      it is held.
      """
      #  reads the data member QList<quint32>
      #      QSGDistanceFieldGlyphNode::GlyphInfo::indexes
      address = self.uglySide.call(
          'ritual_get_25QSGDistanceFieldGlyphNode9GlyphInfo7indexes',
      )
      return QList['quint32']._cuteInside(address, self)

    @positions.GET
    def _getPositions(self) -> QList[QPointF]:
      """
      Reads Qt's data member 'QList<QPointF>
      QSGDistanceFieldGlyphNode::GlyphInfo::positions' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSGDistanceFieldGlyphNode::GlyphInfo. It keeps this object
      alive while it is held.
      """
      #  reads the data member QList<QPointF>
      #      QSGDistanceFieldGlyphNode::GlyphInfo::positions
      address = self.uglySide.call(
          'ritual_get_25QSGDistanceFieldGlyphNode9GlyphInfo9positions',
      )
      from ..QtCore import QPointF
      return QList[QPointF]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @indexes.SET
    def _setIndexes(self, value: QList['quint32']) -> None:
      """
      Writes Qt's data member 'QList<quint32>
      QSGDistanceFieldGlyphNode::GlyphInfo::indexes'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList['quint32'](value)
      if not isinstance(value, QList['quint32']):
        raise TypeException('indexes', value, QList['quint32'])
      #  writes the data member QList<quint32>
      #      QSGDistanceFieldGlyphNode::GlyphInfo::indexes
      self.uglySide.call(
          'ritual_set_25QSGDistanceFieldGlyphNode9GlyphInfo7indexes',
          self._valueOf(value),
      )

    @positions.SET
    def _setPositions(self, value: QList[QPointF]) -> None:
      """
      Writes Qt's data member 'QList<QPointF>
      QSGDistanceFieldGlyphNode::GlyphInfo::positions'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPointF
      if isinstance(value, (list, tuple)):
        value = QList[QPointF](value)
      if not isinstance(value, QList[QPointF]):
        raise TypeException('positions', value, QList[QPointF])
      #  writes the data member QList<QPointF>
      #      QSGDistanceFieldGlyphNode::GlyphInfo::positions
      self.uglySide.call(
          'ritual_set_25QSGDistanceFieldGlyphNode9GlyphInfo9positions',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> GlyphInfo:
      """
      Gives a new QSGDistanceFieldGlyphNode::GlyphInfo made by Qt's copy
      constructor: a C++ QSGDistanceFieldGlyphNode::GlyphInfo of its own,
      which Python owns, holding what this one holds.
      """
      return QSGDistanceFieldGlyphNode.GlyphInfo(self)

    def __deepcopy__(self, memo: dict) -> GlyphInfo:
      """As '__copy__': C++ copies a QSGDistanceFieldGlyphNode::GlyphInfo whole."""
      return QSGDistanceFieldGlyphNode.GlyphInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGDistanceFieldGlyphNode::GlyphInfo::GlyphInfo()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgdistancefieldglyphnode-glyphinfo.html
      """
      #  QSGDistanceFieldGlyphNode::GlyphInfo::GlyphInfo()
      self._noteCreation(
          QSGDistanceFieldGlyphNode.GlyphInfo, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN25QSGDistanceFieldGlyphNode9GlyphInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSGDistanceFieldGlyphNode.GlyphInfo) -> None:
      """
      Notes what was given, for Qt's
      'QSGDistanceFieldGlyphNode::GlyphInfo::GlyphInfo(const
      QSGDistanceFieldGlyphNode::GlyphInfo &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgdistancefieldglyphnode-glyphinfo.html

      Parameters
      ----------

      other : QSGDistanceFieldGlyphNode.GlyphInfo
        Passed on as a value: Qt reads the C++
        QSGDistanceFieldGlyphNode::GlyphInfo, which stays Python's own.
      """
      #  QSGDistanceFieldGlyphNode::GlyphInfo::GlyphInfo(const
      #      QSGDistanceFieldGlyphNode::GlyphInfo &other)
      self._noteCreation(
          QSGDistanceFieldGlyphNode.GlyphInfo, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN25QSGDistanceFieldGlyphNode9GlyphInfoC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGDistanceFieldGlyphNode'

  #  Qt's QSGDistanceFieldGlyphNode is built on more than one class. The part
  #  of a C++ QSGDistanceFieldGlyphNode that belongs to a class after the
  #  first begins somewhere inside the object, and the ritual named for that
  #  class gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QSGDistanceFieldGlyphConsumer':
          'ritual_cast_QSGDistanceFieldGlyphNode_QSGDistanceFieldGlyphConsumer',
  }

  #  A C++ QSGDistanceFieldGlyphNode Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGDistanceFieldGlyphNode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGDistanceFieldGlyphNode, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_glyphNodeType = Field()
  m_color = Field()
  m_baseLine = Field()
  m_context = Field()
  m_material = Field()
  m_originalPosition = Field()
  m_position = Field()
  m_glyphs = Field()
  m_glyph_cache = Field()
  m_style = Field()
  m_styleColor = Field()
  m_antialiasingMode = Field()
  m_boundingRect = Field()
  m_texture = Field()
  m_renderTypeQuality = Field()
  m_allGlyphIndexesLookup = Field()
  m_dirtyGeometry = Field()
  m_dirtyMaterial = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_glyphNodeType.GET
  def _getM_glyphNodeType(self) -> DistanceFieldGlyphNodeType:
    """
    Reads Qt's data member
    'QSGDistanceFieldGlyphNode::DistanceFieldGlyphNodeType
    QSGDistanceFieldGlyphNode::m_glyphNodeType'.
    """
    #  reads the data member DistanceFieldGlyphNodeType
    #      QSGDistanceFieldGlyphNode::m_glyphNodeType
    return QSGDistanceFieldGlyphNode.DistanceFieldGlyphNodeType(
        self.uglySide.call(
            'ritual_get_25QSGDistanceFieldGlyphNode15m_glyphNodeType',
        ))

  @m_color.GET
  def _getM_color(self) -> QColor:
    """
    Reads Qt's data member 'QColor QSGDistanceFieldGlyphNode::m_color' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGDistanceFieldGlyphNode. It keeps this object
    alive while it is held.
    """
    #  reads the data member QColor QSGDistanceFieldGlyphNode::m_color
    address = self.uglySide.call(
        'ritual_get_25QSGDistanceFieldGlyphNode7m_color',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_baseLine.GET
  def _getM_baseLine(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QSGDistanceFieldGlyphNode::m_baseLine' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGDistanceFieldGlyphNode. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QSGDistanceFieldGlyphNode::m_baseLine
    address = self.uglySide.call(
        'ritual_get_25QSGDistanceFieldGlyphNode10m_baseLine',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_context.GET
  def _getM_context(self) -> Optional[QSGRenderContext]:
    """
    Reads Qt's data member 'QSGRenderContext *
    QSGDistanceFieldGlyphNode::m_context'.
    """
    #  reads the data member QSGRenderContext *
    #      QSGDistanceFieldGlyphNode::m_context
    address = self.uglySide.call(
        'ritual_get_25QSGDistanceFieldGlyphNode9m_context',
    )
    from . import QSGRenderContext
    return QSGRenderContext._cuteAt(address)

  @m_material.GET
  def _getM_material(self) -> Optional[QSGDistanceFieldTextMaterial]:
    """
    Reads Qt's data member 'QSGDistanceFieldTextMaterial *
    QSGDistanceFieldGlyphNode::m_material'.
    """
    #  reads the data member QSGDistanceFieldTextMaterial *
    #      QSGDistanceFieldGlyphNode::m_material
    address = self.uglySide.call(
        'ritual_get_25QSGDistanceFieldGlyphNode10m_material',
    )
    from . import QSGDistanceFieldTextMaterial
    return QSGDistanceFieldTextMaterial._cuteAt(address)

  @m_originalPosition.GET
  def _getM_originalPosition(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF
    QSGDistanceFieldGlyphNode::m_originalPosition' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGDistanceFieldGlyphNode. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF
    #      QSGDistanceFieldGlyphNode::m_originalPosition
    address = self.uglySide.call(
        'ritual_get_25QSGDistanceFieldGlyphNode18m_originalPosition',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_position.GET
  def _getM_position(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QSGDistanceFieldGlyphNode::m_position' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGDistanceFieldGlyphNode. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QSGDistanceFieldGlyphNode::m_position
    address = self.uglySide.call(
        'ritual_get_25QSGDistanceFieldGlyphNode10m_position',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_glyphs.GET
  def _getM_glyphs(self) -> QGlyphRun:
    """
    Reads Qt's data member 'QGlyphRun QSGDistanceFieldGlyphNode::m_glyphs' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGDistanceFieldGlyphNode. It keeps this object
    alive while it is held.
    """
    #  reads the data member QGlyphRun QSGDistanceFieldGlyphNode::m_glyphs
    address = self.uglySide.call(
        'ritual_get_25QSGDistanceFieldGlyphNode8m_glyphs',
    )
    from ..QtGui import QGlyphRun
    return QGlyphRun._cuteInside(address, self)

  @m_glyph_cache.GET
  def _getM_glyph_cache(self) -> Optional[QSGDistanceFieldGlyphCache]:
    """
    Reads Qt's data member 'QSGDistanceFieldGlyphCache *
    QSGDistanceFieldGlyphNode::m_glyph_cache'.
    """
    #  reads the data member QSGDistanceFieldGlyphCache *
    #      QSGDistanceFieldGlyphNode::m_glyph_cache
    address = self.uglySide.call(
        'ritual_get_25QSGDistanceFieldGlyphNode13m_glyph_cache',
    )
    return QSGDistanceFieldGlyphCache._cuteAt(address)

  @m_style.GET
  def _getM_style(self) -> QQuickText.TextStyle:
    """
    Reads Qt's data member 'QQuickText::TextStyle
    QSGDistanceFieldGlyphNode::m_style'.
    """
    #  reads the data member QQuickText::TextStyle
    #      QSGDistanceFieldGlyphNode::m_style
    return QQuickText.TextStyle(self.uglySide.call(
        'ritual_get_25QSGDistanceFieldGlyphNode7m_style',
    ))

  @m_styleColor.GET
  def _getM_styleColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QSGDistanceFieldGlyphNode::m_styleColor'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSGDistanceFieldGlyphNode. It keeps this object
    alive while it is held.
    """
    #  reads the data member QColor QSGDistanceFieldGlyphNode::m_styleColor
    address = self.uglySide.call(
        'ritual_get_25QSGDistanceFieldGlyphNode12m_styleColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_antialiasingMode.GET
  def _getM_antialiasingMode(self) -> QSGGlyphNode.AntialiasingMode:
    """
    Reads Qt's data member 'QSGGlyphNode::AntialiasingMode
    QSGDistanceFieldGlyphNode::m_antialiasingMode'.
    """
    #  reads the data member AntialiasingMode
    #      QSGDistanceFieldGlyphNode::m_antialiasingMode
    return QSGGlyphNode.AntialiasingMode(self.uglySide.call(
        'ritual_get_25QSGDistanceFieldGlyphNode18m_antialiasingMode',
    ))

  @m_boundingRect.GET
  def _getM_boundingRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QSGDistanceFieldGlyphNode::m_boundingRect'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSGDistanceFieldGlyphNode. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRectF QSGDistanceFieldGlyphNode::m_boundingRect
    address = self.uglySide.call(
        'ritual_get_25QSGDistanceFieldGlyphNode14m_boundingRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_texture.GET
  def _getM_texture(self) -> Optional[QSGDistanceFieldGlyphCache.Texture]:
    """
    Reads Qt's data member 'const QSGDistanceFieldGlyphCache::Texture *
    QSGDistanceFieldGlyphNode::m_texture'.
    """
    #  reads the data member const QSGDistanceFieldGlyphCache::Texture *
    #      QSGDistanceFieldGlyphNode::m_texture
    address = self.uglySide.call(
        'ritual_get_25QSGDistanceFieldGlyphNode9m_texture',
    )
    return QSGDistanceFieldGlyphCache.Texture._cuteAt(address)

  @m_renderTypeQuality.GET
  def _getM_renderTypeQuality(self) -> int:
    """
    Reads Qt's data member 'int
    QSGDistanceFieldGlyphNode::m_renderTypeQuality'.
    """
    #  reads the data member int
    #      QSGDistanceFieldGlyphNode::m_renderTypeQuality
    return self.uglySide.call(
        'ritual_get_25QSGDistanceFieldGlyphNode19m_renderTypeQuality',
    )

  @m_allGlyphIndexesLookup.GET
  def _getM_allGlyphIndexesLookup(self) -> QSet['quint32']:
    """
    Reads Qt's data member 'QSet<quint32>
    QSGDistanceFieldGlyphNode::m_allGlyphIndexesLookup' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSGDistanceFieldGlyphNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSet<quint32>
    #      QSGDistanceFieldGlyphNode::m_allGlyphIndexesLookup
    address = self.uglySide.call(
        'ritual_get_25QSGDistanceFieldGlyphNode23m_allGlyphIndexesLookup',
    )
    return QSet['quint32']._cuteInside(address, self)

  @m_dirtyGeometry.GET
  def _getM_dirtyGeometry(self) -> int:
    """
    Reads Qt's data member 'uint QSGDistanceFieldGlyphNode::m_dirtyGeometry'.
    """
    #  reads the data member uint QSGDistanceFieldGlyphNode::m_dirtyGeometry
    return self.uglySide.call(
        'ritual_get_25QSGDistanceFieldGlyphNode15m_dirtyGeometry',
    )

  @m_dirtyMaterial.GET
  def _getM_dirtyMaterial(self) -> int:
    """
    Reads Qt's data member 'uint QSGDistanceFieldGlyphNode::m_dirtyMaterial'.
    """
    #  reads the data member uint QSGDistanceFieldGlyphNode::m_dirtyMaterial
    return self.uglySide.call(
        'ritual_get_25QSGDistanceFieldGlyphNode15m_dirtyMaterial',
    )

  def baseLine(self) -> QPointF:
    """
    Calls Qt's 'QPointF QSGDistanceFieldGlyphNode::baseLine() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphnode.html#baseLine

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QSGDistanceFieldGlyphNode::baseLine() const
    ritual = 'ritual_ZNK25QSGDistanceFieldGlyphNode8baseLineEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK25QSGDistanceFieldGlyphNode8baseLineEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_glyphNodeType.SET
  def _setM_glyphNodeType(self, value: DistanceFieldGlyphNodeType) -> None:
    """
    Writes Qt's data member
    'QSGDistanceFieldGlyphNode::DistanceFieldGlyphNodeType
    QSGDistanceFieldGlyphNode::m_glyphNodeType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSGDistanceFieldGlyphNode.DistanceFieldGlyphNodeType):
      raise TypeException(
          'm_glyphNodeType', value, QSGDistanceFieldGlyphNode.DistanceFieldGlyphNodeType)
    #  writes the data member DistanceFieldGlyphNodeType
    #      QSGDistanceFieldGlyphNode::m_glyphNodeType
    self.uglySide.call(
        'ritual_set_25QSGDistanceFieldGlyphNode15m_glyphNodeType',
        value.value,
    )

  @m_color.SET
  def _setM_color(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QSGDistanceFieldGlyphNode::m_color'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_color', value, QColor)
    #  writes the data member QColor QSGDistanceFieldGlyphNode::m_color
    self.uglySide.call(
        'ritual_set_25QSGDistanceFieldGlyphNode7m_color',
        self._valueOf(value),
    )

  @m_baseLine.SET
  def _setM_baseLine(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QSGDistanceFieldGlyphNode::m_baseLine'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_baseLine', value, QPointF)
    #  writes the data member QPointF QSGDistanceFieldGlyphNode::m_baseLine
    self.uglySide.call(
        'ritual_set_25QSGDistanceFieldGlyphNode10m_baseLine',
        self._valueOf(value, 'QPointF'),
    )

  @m_context.SET
  def _setM_context(self, value: QSGRenderContext) -> None:
    """
    Writes Qt's data member 'QSGRenderContext *
    QSGDistanceFieldGlyphNode::m_context'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSGRenderContext
    if not isinstance(value, (QSGRenderContext, NoneType)):
      raise TypeException('m_context', value, QSGRenderContext, NoneType)
    #  writes the data member QSGRenderContext *
    #      QSGDistanceFieldGlyphNode::m_context
    self.uglySide.call(
        'ritual_set_25QSGDistanceFieldGlyphNode9m_context',
        self._addressOf(value),
    )

  @m_material.SET
  def _setM_material(self, value: QSGDistanceFieldTextMaterial) -> None:
    """
    Writes Qt's data member 'QSGDistanceFieldTextMaterial *
    QSGDistanceFieldGlyphNode::m_material'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSGDistanceFieldTextMaterial
    if not isinstance(value, (QSGDistanceFieldTextMaterial, NoneType)):
      raise TypeException(
          'm_material', value, QSGDistanceFieldTextMaterial, NoneType)
    #  writes the data member QSGDistanceFieldTextMaterial *
    #      QSGDistanceFieldGlyphNode::m_material
    self.uglySide.call(
        'ritual_set_25QSGDistanceFieldGlyphNode10m_material',
        self._addressOf(value),
    )

  @m_originalPosition.SET
  def _setM_originalPosition(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QSGDistanceFieldGlyphNode::m_originalPosition'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_originalPosition', value, QPointF)
    #  writes the data member QPointF
    #      QSGDistanceFieldGlyphNode::m_originalPosition
    self.uglySide.call(
        'ritual_set_25QSGDistanceFieldGlyphNode18m_originalPosition',
        self._valueOf(value, 'QPointF'),
    )

  @m_position.SET
  def _setM_position(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QSGDistanceFieldGlyphNode::m_position'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_position', value, QPointF)
    #  writes the data member QPointF QSGDistanceFieldGlyphNode::m_position
    self.uglySide.call(
        'ritual_set_25QSGDistanceFieldGlyphNode10m_position',
        self._valueOf(value, 'QPointF'),
    )

  @m_glyphs.SET
  def _setM_glyphs(self, value: QGlyphRun) -> None:
    """
    Writes Qt's data member 'QGlyphRun QSGDistanceFieldGlyphNode::m_glyphs'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QGlyphRun
    if not isinstance(value, QGlyphRun):
      raise TypeException('m_glyphs', value, QGlyphRun)
    #  writes the data member QGlyphRun QSGDistanceFieldGlyphNode::m_glyphs
    self.uglySide.call(
        'ritual_set_25QSGDistanceFieldGlyphNode8m_glyphs',
        self._valueOf(value),
    )

  @m_glyph_cache.SET
  def _setM_glyph_cache(self, value: QSGDistanceFieldGlyphCache) -> None:
    """
    Writes Qt's data member 'QSGDistanceFieldGlyphCache *
    QSGDistanceFieldGlyphNode::m_glyph_cache'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QSGDistanceFieldGlyphCache, NoneType)):
      raise TypeException(
          'm_glyph_cache', value, QSGDistanceFieldGlyphCache, NoneType)
    #  writes the data member QSGDistanceFieldGlyphCache *
    #      QSGDistanceFieldGlyphNode::m_glyph_cache
    self.uglySide.call(
        'ritual_set_25QSGDistanceFieldGlyphNode13m_glyph_cache',
        self._addressOf(value),
    )

  @m_style.SET
  def _setM_style(self, value: QQuickText.TextStyle) -> None:
    """
    Writes Qt's data member 'QQuickText::TextStyle
    QSGDistanceFieldGlyphNode::m_style'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickText.TextStyle):
      raise TypeException('m_style', value, QQuickText.TextStyle)
    #  writes the data member QQuickText::TextStyle
    #      QSGDistanceFieldGlyphNode::m_style
    self.uglySide.call(
        'ritual_set_25QSGDistanceFieldGlyphNode7m_style', value.value,
    )

  @m_styleColor.SET
  def _setM_styleColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QSGDistanceFieldGlyphNode::m_styleColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_styleColor', value, QColor)
    #  writes the data member QColor QSGDistanceFieldGlyphNode::m_styleColor
    self.uglySide.call(
        'ritual_set_25QSGDistanceFieldGlyphNode12m_styleColor',
        self._valueOf(value),
    )

  @m_antialiasingMode.SET
  def _setM_antialiasingMode(
      self,
      value: QSGGlyphNode.AntialiasingMode,
  ) -> None:
    """
    Writes Qt's data member 'QSGGlyphNode::AntialiasingMode
    QSGDistanceFieldGlyphNode::m_antialiasingMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSGGlyphNode.AntialiasingMode):
      raise TypeException(
          'm_antialiasingMode', value, QSGGlyphNode.AntialiasingMode)
    #  writes the data member AntialiasingMode
    #      QSGDistanceFieldGlyphNode::m_antialiasingMode
    self.uglySide.call(
        'ritual_set_25QSGDistanceFieldGlyphNode18m_antialiasingMode',
        value.value,
    )

  @m_boundingRect.SET
  def _setM_boundingRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF
    QSGDistanceFieldGlyphNode::m_boundingRect'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_boundingRect', value, QRectF)
    #  writes the data member QRectF
    #      QSGDistanceFieldGlyphNode::m_boundingRect
    self.uglySide.call(
        'ritual_set_25QSGDistanceFieldGlyphNode14m_boundingRect',
        self._valueOf(value),
    )

  @m_texture.SET
  def _setM_texture(self, value: QSGDistanceFieldGlyphCache.Texture) -> None:
    """
    Writes Qt's data member 'const QSGDistanceFieldGlyphCache::Texture *
    QSGDistanceFieldGlyphNode::m_texture'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QSGDistanceFieldGlyphCache.Texture, NoneType)):
      raise TypeException(
          'm_texture', value, QSGDistanceFieldGlyphCache.Texture, NoneType)
    #  writes the data member const QSGDistanceFieldGlyphCache::Texture *
    #      QSGDistanceFieldGlyphNode::m_texture
    self.uglySide.call(
        'ritual_set_25QSGDistanceFieldGlyphNode9m_texture',
        self._addressOf(value),
    )

  @m_renderTypeQuality.SET
  def _setM_renderTypeQuality(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSGDistanceFieldGlyphNode::m_renderTypeQuality'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_renderTypeQuality', value, int)
    #  writes the data member int
    #      QSGDistanceFieldGlyphNode::m_renderTypeQuality
    self.uglySide.call(
        'ritual_set_25QSGDistanceFieldGlyphNode19m_renderTypeQuality', value,
    )

  @m_allGlyphIndexesLookup.SET
  def _setM_allGlyphIndexesLookup(self, value: QSet['quint32']) -> None:
    """
    Writes Qt's data member 'QSet<quint32>
    QSGDistanceFieldGlyphNode::m_allGlyphIndexesLookup'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet['quint32'](value)
    if not isinstance(value, QSet['quint32']):
      raise TypeException('m_allGlyphIndexesLookup', value, QSet['quint32'])
    #  writes the data member QSet<quint32>
    #      QSGDistanceFieldGlyphNode::m_allGlyphIndexesLookup
    self.uglySide.call(
        'ritual_set_25QSGDistanceFieldGlyphNode23m_allGlyphIndexesLookup',
        self._valueOf(value),
    )

  @m_dirtyGeometry.SET
  def _setM_dirtyGeometry(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGDistanceFieldGlyphNode::m_dirtyGeometry'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_dirtyGeometry', value, int)
    #  writes the data member uint QSGDistanceFieldGlyphNode::m_dirtyGeometry
    self.uglySide.call(
        'ritual_set_25QSGDistanceFieldGlyphNode15m_dirtyGeometry', value,
    )

  @m_dirtyMaterial.SET
  def _setM_dirtyMaterial(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGDistanceFieldGlyphNode::m_dirtyMaterial'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_dirtyMaterial', value, int)
    #  writes the data member uint QSGDistanceFieldGlyphNode::m_dirtyMaterial
    self.uglySide.call(
        'ritual_set_25QSGDistanceFieldGlyphNode15m_dirtyMaterial', value,
    )

  @overload(QPointF, QGlyphRun)
  def setGlyphs(self, position: QPointF, glyphs: QGlyphRun) -> None:
    """
    Calls Qt's 'void QSGDistanceFieldGlyphNode::setGlyphs(const QPointF
    &position, const QGlyphRun &glyphs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphnode.html#setGlyphs

    Parameters
    ----------

    position : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    glyphs : QGlyphRun
      Passed on as a value: Qt reads the C++ QGlyphRun, which stays Python's
      own.
    """
    #  void QSGDistanceFieldGlyphNode::setGlyphs(const QPointF &position,
    #      const QGlyphRun &glyphs)
    ritual = (
        'ritual_ZN25QSGDistanceFieldGlyphNode9setGlyphsERK7QPointFRK9QGlyph'
        'Run')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QSGDistanceFieldGlyphNode9setGlyphsERK7QPointFRK9'
          'QGlyphRun')
    self.uglySide.call(
        ritual, self._valueOf(position, 'QPointF'), self._valueOf(glyphs),
    )

  @overload(QColor)
  def setColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QSGDistanceFieldGlyphNode::setColor(const QColor
    &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphnode.html#setColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QSGDistanceFieldGlyphNode::setColor(const QColor &color)
    ritual = 'ritual_ZN25QSGDistanceFieldGlyphNode8setColorERK6QColor'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN25QSGDistanceFieldGlyphNode8setColorERK6QColor'
    self.uglySide.call(ritual, self._valueOf(color))

  @overload(QSGGlyphNode.AntialiasingMode)
  def setPreferredAntialiasingMode(
      self,
      mode: QSGGlyphNode.AntialiasingMode,
  ) -> None:
    """
    Calls Qt's 'void
    QSGDistanceFieldGlyphNode::setPreferredAntialiasingMode(AntialiasingMode
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphnode.html

    Parameters
    ----------

    mode : QSGGlyphNode.AntialiasingMode
      Passed on as its number.
    """
    #  void QSGDistanceFieldGlyphNode::setPreferredAntialiasingMode(
    #      AntialiasingMode mode)
    ritual = (
        'ritual_ZN25QSGDistanceFieldGlyphNode28setPreferredAntialiasingMode'
        'EN12QSGGlyphNode16AntialiasingModeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QSGDistanceFieldGlyphNode28setPreferredAntialiasi'
          'ngModeEN12QSGGlyphNode16AntialiasingModeE')
    self.uglySide.call(ritual, mode.value)

  @overload(int)
  def setRenderTypeQuality(self, renderTypeQuality: int) -> None:
    """
    Calls Qt's 'void QSGDistanceFieldGlyphNode::setRenderTypeQuality(int
    renderTypeQuality)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphnode.html

    Parameters
    ----------

    renderTypeQuality : int
      Passed on as it is.
    """
    #  void QSGDistanceFieldGlyphNode::setRenderTypeQuality(int
    #      renderTypeQuality)
    ritual = 'ritual_ZN25QSGDistanceFieldGlyphNode20setRenderTypeQualityEi'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QSGDistanceFieldGlyphNode20setRenderTypeQualityEi')
    self.uglySide.call(ritual, renderTypeQuality)

  @overload(QQuickText.TextStyle)
  def setStyle(self, style: QQuickText.TextStyle) -> None:
    """
    Calls Qt's 'void
    QSGDistanceFieldGlyphNode::setStyle(QQuickText::TextStyle style)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphnode.html#setStyle

    Parameters
    ----------

    style : QQuickText.TextStyle
      Passed on as its number.
    """
    #  void QSGDistanceFieldGlyphNode::setStyle(QQuickText::TextStyle style)
    ritual = (
        'ritual_ZN25QSGDistanceFieldGlyphNode8setStyleEN10QQuickText9TextSt'
        'yleE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QSGDistanceFieldGlyphNode8setStyleEN10QQuickText9'
          'TextStyleE')
    self.uglySide.call(ritual, style.value)

  @overload(QColor)
  def setStyleColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QSGDistanceFieldGlyphNode::setStyleColor(const QColor
    &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphnode.html#setStyleColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QSGDistanceFieldGlyphNode::setStyleColor(const QColor &color)
    ritual = 'ritual_ZN25QSGDistanceFieldGlyphNode13setStyleColorERK6QColor'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QSGDistanceFieldGlyphNode13setStyleColorERK6QColo'
          'r')
    self.uglySide.call(ritual, self._valueOf(color))

  @overload(DistanceFieldGlyphNodeType)
  def setGlyphNodeType(self, type: DistanceFieldGlyphNodeType) -> None:
    """
    Calls Qt's 'void
    QSGDistanceFieldGlyphNode::setGlyphNodeType(DistanceFieldGlyphNodeType
    type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphnode.html#setGlyphNodeType

    Parameters
    ----------

    type : DistanceFieldGlyphNodeType
      Passed on as its number.
    """
    #  void QSGDistanceFieldGlyphNode::setGlyphNodeType(
    #      DistanceFieldGlyphNodeType type)
    self.uglySide.call(
        'ritual_ZN25QSGDistanceFieldGlyphNode16setGlyphNodeTypeENS_26Distan'
        'ceFieldGlyphNodeTypeE',
        type.value,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's
    'QSGDistanceFieldGlyphNode::QSGDistanceFieldGlyphNode(QSGRenderContext
    *context)': leans on 'non-virtual thunk to
    QSGDistanceFieldGlyphNode::invalidateGlyphs(QList<unsigned int> const&)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QSGDistanceFieldGlyphNode.__init__' has no cute function yet. "
        "Qt's "
        "'QSGDistanceFieldGlyphNode::QSGDistanceFieldGlyphNode(QSGRenderCont"
        "ext *context)': leans on 'non-virtual thunk to "
        "QSGDistanceFieldGlyphNode::invalidateGlyphs(QList<unsigned int> "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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
    Calls Qt's 'void QSGDistanceFieldGlyphNode::update()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphnode.html#update
    """
    #  void QSGDistanceFieldGlyphNode::update()
    ritual = 'ritual_ZN25QSGDistanceFieldGlyphNode6updateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN25QSGDistanceFieldGlyphNode6updateEv'
    self.uglySide.call(ritual)

  def preprocess(self) -> None:
    """
    Calls Qt's 'void QSGDistanceFieldGlyphNode::preprocess()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphnode.html#preprocess
    """
    #  void QSGDistanceFieldGlyphNode::preprocess()
    self.uglySide.call('ritual_ZN25QSGDistanceFieldGlyphNode10preprocessEv')

  @overload(QList['quint32'])
  def invalidateGlyphs(self, glyphs: QList['quint32']) -> None:
    """
    Calls Qt's 'void QSGDistanceFieldGlyphNode::invalidateGlyphs(const
    QList<quint32> &glyphs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphnode.html#invalidateGlyphs

    Parameters
    ----------

    glyphs : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QSGDistanceFieldGlyphNode::invalidateGlyphs(const QList<quint32>
    #      &glyphs)
    ritual = (
        'ritual_ZN25QSGDistanceFieldGlyphNode16invalidateGlyphsERK5QListIjE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QSGDistanceFieldGlyphNode16invalidateGlyphsERK5QL'
          'istIjE')
    self.uglySide.call(ritual, self._valueOf(glyphs))

  def recycle(self) -> None:
    """
    Calls Qt's 'void QSGDistanceFieldGlyphNode::recycle()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphnode.html#recycle
    """
    #  void QSGDistanceFieldGlyphNode::recycle()
    ritual = 'ritual_ZN25QSGDistanceFieldGlyphNode7recycleEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN25QSGDistanceFieldGlyphNode7recycleEv'
    self.uglySide.call(ritual)

  def cleanup(self) -> None:
    """
    Calls Qt's 'void QSGDistanceFieldGlyphNode::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphnode.html#cleanup
    """
    #  void QSGDistanceFieldGlyphNode::cleanup()
    self.uglySide.call('ritual_ZN25QSGDistanceFieldGlyphNode7cleanupEv')

  def updateMaterial(self) -> None:
    """
    Calls Qt's 'void QSGDistanceFieldGlyphNode::updateMaterial()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldglyphnode.html#updateMaterial
    """
    #  void QSGDistanceFieldGlyphNode::updateMaterial()
    self.uglySide.call(
        'ritual_ZN25QSGDistanceFieldGlyphNode14updateMaterialEv',
    )

  @staticmethod
  def updateGeometry(*__, **_) -> Never:
    """
    Qt's 'void QSGDistanceFieldGlyphNode::updateGeometry()': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: use of undeclared identifier 's_totalAllocation'.
    """
    raise NotImplementedError(
        "'QSGDistanceFieldGlyphNode.updateGeometry' has no cute function "
        "yet. Qt's 'void QSGDistanceFieldGlyphNode::updateGeometry()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'s_totalAllocation'.")
