"""
QQuickTextNodeEngine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquicktextnodeengine_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickTextNodeEngine to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from ..QtGui import QTextCharFormat, QTextFrameFormat

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QPointF, QRectF
  from ..QtGui import QBrush, QColor, QGlyphRun, QImage, QTextBlock
  from ..QtGui import QTextDocument, QTextFrame, QTextLayout, QTextLine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBrush = WAIT['QBrush']
  QColor = WAIT['QColor']
  QGlyphRun = WAIT['QGlyphRun']
  QImage = WAIT['QImage']
  QPointF = WAIT['QPointF']
  QRectF = WAIT['QRectF']
  QTextBlock = WAIT['QTextBlock']
  QTextDocument = WAIT['QTextDocument']
  QTextFrame = WAIT['QTextFrame']
  QTextLayout = WAIT['QTextLayout']
  QTextLine = WAIT['QTextLine']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickTextNodeEngine(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickTextNodeEngine: a plain Python object standing
  in front of one C++ QQuickTextNodeEngine.

  C++ hands a QQuickTextNodeEngine around as a copy, so every C++
  QQuickTextNodeEngine behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickTextNodeEngine that has a ritual and that
  Python can call so far, 20 names in all: 'hasContents', 'addTextBlock',
  'currentLine', 'setCurrentLine', 'setCurrentTextDirection', 'addBorder',
  'addFrameDecorations', 'addImage', 'addTextObject', 'addSelectedGlyphs',
  'addUnselectedGlyphs', 'addGlyphsInRange', 'setSelectionColor',
  'setSelectedTextColor', 'setTextColor', 'setAnchorColor', 'setPosition',
  'setDevicePixelRatio', 'processCurrentLine', 'mergeFormats'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQuickTextNodeEngine that Python can read are attributes, 16 in all:
  'm_selectionColor', 'm_textColor', 'm_backgroundColor',
  'm_decorationColor', 'm_selectedTextColor', 'm_anchorColor', 'm_position',
  'm_underlineStyle', 'm_currentLine', 'm_currentTextDirection',
  'm_selectionRects', 'm_lines', 'm_processedNodes', 'm_devicePixelRatio',
  'm_hasSelection', 'm_hasContents'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'int QQuickTextNodeEngine::addText(const QTextBlock &block, const
    QTextCharFormat &charFormat, const QColor &textColor, const
    QVarLengthArray<QTextLayout::FormatRange> &colorChanges, int textPos, int
    fragmentEnd, int selectionStart, int selectionEnd)': names
    'QVarLengthArray<QTextLayout::FormatRange>', which has no cute class yet.
  - Qt's 'void QQuickTextNodeEngine::addGlyphsForRanges(const
    QVarLengthArray<QTextLayout::FormatRange> &ranges, int start, int end,
    int selectionStart, int selectionEnd)': names
    'QVarLengthArray<QTextLayout::FormatRange>', which has no cute class yet.
  - Qt's 'void QQuickTextNodeEngine::addTextDecorations(QSpan<const
    TextDecoration> textDecorations, qreal offset, qreal thickness)': takes a
    type Python has no way to hand over yet.
  - Qt's 'QQuickTextNodeEngine::~QQuickTextNodeEngine()': the destructor:
    Python removes its C++ QQuickTextNodeEngine by it, and has no other use
    for it.

  What has no ritual
  ------------------

  2 of the 28 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QQuickTextNodeEngine.

  What to expect
  --------------

  - The C++ QQuickTextNodeEngine is created at the first use, not by
    'QQuickTextNodeEngine(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickTextNodeEngine back gives a copy the ritual
    made for Python, in a new cute QQuickTextNodeEngine.
  - Each name of Qt's QQuickTextNodeEngine that has no cute function yet,
    'addGlyphsForRanges', 'addText', 'addTextDecorations', 'addToSceneGraph',
    'mergeProcessedNodes', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQuickTextNodeEngine, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Decoration(CuteFlags):
    """
    The flags enum 'QQuickTextNodeEngine::Decoration' of Qt, with the 5 names
    Qt gives in it. Qt names the type of its combinations
    'QQuickTextNodeEngine::Decorations'.
    """

    NoDecoration = 0x0
    Underline = 0x1
    Overline = 0x2
    StrikeOut = 0x4
    Background = 0x8

  Decorations = Decoration

  class SelectionState(CuteNum):
    """
    The enum 'QQuickTextNodeEngine::SelectionState' of Qt, with the 2 names
    Qt gives in it.
    """

    Unselected = Kee[int](0)
    Selected = Kee[int](1)

  #  The classes Qt writes inside QQuickTextNodeEngine, each a class in here
  #  as in C++.

  class BinaryTreeNode(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickTextNodeEngine::BinaryTreeNode: a plain
    Python object standing in front of one C++
    QQuickTextNodeEngine::BinaryTreeNode.

    C++ hands a QQuickTextNodeEngine::BinaryTreeNode around as a copy, so
    every C++ QQuickTextNodeEngine::BinaryTreeNode behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QQuickTextNodeEngine::BinaryTreeNode that has a
    ritual and that Python can call so far, 1 name in all: 'insert'. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickTextNodeEngine::BinaryTreeNode that Python can read are attributes,
    12 in all: 'glyphRun', 'boundingRect', 'clipNode', 'underlineStyle',
    'color', 'backgroundColor', 'decorationColor', 'position', 'image',
    'ascent', 'leftChildIndex', 'rightChildIndex'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickTextNodeEngine::BinaryTreeNode::BinaryTreeNode(const QRectF
      &brect, const QImage &i, SelectionState selState, qreal a)': names the
      enum 'QQuickTextNodeEngine::SelectionState', whose class cannot be
      named here.
    - Qt's 'QQuickTextNodeEngine::BinaryTreeNode::BinaryTreeNode(const
      QGlyphRun &g, SelectionState selState, const QRectF &brect, const
      Decorations &decs, QTextCharFormat::UnderlineStyle us, const QColor &c,
      const QColor &bc, const QColor &dc, const QPointF &pos, qreal a)':
      names the enum 'QQuickTextNodeEngine::SelectionState', whose class
      cannot be named here.
    - Qt's 'void QQuickTextNodeEngine::BinaryTreeNode::insert(
      QVarLengthArray<BinaryTreeNode, 16> *binaryTree, const QRectF &rect,
      const QImage &image, qreal ascent, SelectionState selectionState)':
      names the enum 'QQuickTextNodeEngine::SelectionState', whose class
      cannot be named here.
    - Qt's 'void QQuickTextNodeEngine::BinaryTreeNode::insert(
      QVarLengthArray<BinaryTreeNode, 16> *binaryTree, const QGlyphRun
      &glyphRun, SelectionState selectionState, Decorations decorations,
      QTextCharFormat::UnderlineStyle underlineStyle, const QColor
      &textColor, const QColor &backgroundColor, const QColor
      &underlineColor, const QPointF &position)': names the enum
      'QQuickTextNodeEngine::SelectionState', whose class cannot be named
      here.
    - Qt's 'void QQuickTextNodeEngine::BinaryTreeNode::inOrder(const
      QVarLengthArray<BinaryTreeNode, 16> &binaryTree, QVarLengthArray<int>
      *sortedIndexes, int currentIndex)': names
      'QVarLengthArray<QQuickTextNodeEngine::BinaryTreeNode, 16>', which has
      no cute class yet.
    - Qt's 'QQuickTextNodeEngine::BinaryTreeNode::~BinaryTreeNode()': the
      destructor: Python removes its C++ QQuickTextNodeEngine::BinaryTreeNode
      by it, and has no other use for it.
    - Qt's 'reads the data member SelectionState
      QQuickTextNodeEngine::BinaryTreeNode::selectionState': gives the enum
      'QQuickTextNodeEngine::SelectionState', whose class cannot be named
      here.
    - Qt's 'reads the data member Decorations
      QQuickTextNodeEngine::BinaryTreeNode::decorations': gives the enum
      'QQuickTextNodeEngine::Decoration', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QQuickTextNodeEngine::BinaryTreeNode is created at the first
      use, not by 'QQuickTextNodeEngine::BinaryTreeNode(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickTextNodeEngine::BinaryTreeNode back gives a
      copy the ritual made for Python, in a new cute
      QQuickTextNodeEngine::BinaryTreeNode.
    - Each name of Qt's QQuickTextNodeEngine::BinaryTreeNode that has no cute
      function yet, 'inOrder', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(int, THIS)
    @overload(NoneType, THIS)
    def insert(
        binaryTree: Optional[int],
        binaryTreeNode: QQuickTextNodeEngine.BinaryTreeNode,
    ) -> None:
      """
      Calls Qt's 'void QQuickTextNodeEngine::BinaryTreeNode::insert(
      QVarLengthArray<BinaryTreeNode, 16> *binaryTree, const BinaryTreeNode
      &binaryTreeNode)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktextnodeengine-binarytreenode.html#insert

      Parameters
      ----------

      binaryTree : Optional[int]
        The address of a
        'QVarLengthArray<QQuickTextNodeEngine::BinaryTreeNode, 16>', which no
        cute class stands for, as a number: an int, passed on as it is. None
        is passed on as no address.

      binaryTreeNode : QQuickTextNodeEngine.BinaryTreeNode
        Passed on as a value: Qt reads the C++
        QQuickTextNodeEngine::BinaryTreeNode, which stays Python's own.
      """
      #  void QQuickTextNodeEngine::BinaryTreeNode::insert(
      #      QVarLengthArray<BinaryTreeNode, 16> *binaryTree, const
      #      BinaryTreeNode &binaryTreeNode)
      Rituals.callFrom(
          'QtQuick',
          'ritual_ZN20QQuickTextNodeEngine14BinaryTreeNode6insertEP15QVarLe'
          'ngthArrayIS0_Lx16EERKS0_',
          binaryTree, CuteMixin._valueOf(binaryTreeNode),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickTextNodeEngine::BinaryTreeNode'

    #  Qt's '~QQuickTextNodeEngine::BinaryTreeNode()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QQuickTextNodeEngine::BinaryTreeNode behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN20QQuickTextNodeEngine14BinaryTreeNodeD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickTextNodeEngine::BinaryTreeNode, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    glyphRun = Field()
    boundingRect = Field()
    clipNode = Field()
    underlineStyle = Field()
    color = Field()
    backgroundColor = Field()
    decorationColor = Field()
    position = Field()
    image = Field()
    ascent = Field()
    leftChildIndex = Field()
    rightChildIndex = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @glyphRun.GET
    def _getGlyphRun(self) -> QGlyphRun:
      """
      Reads Qt's data member 'QGlyphRun
      QQuickTextNodeEngine::BinaryTreeNode::glyphRun' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickTextNodeEngine::BinaryTreeNode. It keeps this object alive while
      it is held.
      """
      #  reads the data member QGlyphRun
      #      QQuickTextNodeEngine::BinaryTreeNode::glyphRun
      address = self.uglySide.call(
          'ritual_get_20QQuickTextNodeEngine14BinaryTreeNode8glyphRun',
      )
      from ..QtGui import QGlyphRun
      return QGlyphRun._cuteInside(address, self)

    @boundingRect.GET
    def _getBoundingRect(self) -> QRectF:
      """
      Reads Qt's data member 'QRectF
      QQuickTextNodeEngine::BinaryTreeNode::boundingRect' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQuickTextNodeEngine::BinaryTreeNode. It keeps this object
      alive while it is held.
      """
      #  reads the data member QRectF
      #      QQuickTextNodeEngine::BinaryTreeNode::boundingRect
      address = self.uglySide.call(
          'ritual_get_20QQuickTextNodeEngine14BinaryTreeNode12boundingRect',
      )
      from ..QtCore import QRectF
      return QRectF._cuteInside(address, self)

    @clipNode.GET
    def _getClipNode(self) -> Optional[QQuickDefaultClipNode]:
      """
      Reads Qt's data member 'QQuickDefaultClipNode *
      QQuickTextNodeEngine::BinaryTreeNode::clipNode'.
      """
      #  reads the data member QQuickDefaultClipNode *
      #      QQuickTextNodeEngine::BinaryTreeNode::clipNode
      address = self.uglySide.call(
          'ritual_get_20QQuickTextNodeEngine14BinaryTreeNode8clipNode',
      )
      from . import QQuickDefaultClipNode
      return QQuickDefaultClipNode._cuteAt(address)

    @underlineStyle.GET
    def _getUnderlineStyle(self) -> QTextCharFormat.UnderlineStyle:
      """
      Reads Qt's data member 'QTextCharFormat::UnderlineStyle
      QQuickTextNodeEngine::BinaryTreeNode::underlineStyle'.
      """
      #  reads the data member QTextCharFormat::UnderlineStyle
      #      QQuickTextNodeEngine::BinaryTreeNode::underlineStyle
      return QTextCharFormat.UnderlineStyle(self.uglySide.call(
          'ritual_get_20QQuickTextNodeEngine14BinaryTreeNode14underlineStyl'
          'e',
      ))

    @color.GET
    def _getColor(self) -> QColor:
      """
      Reads Qt's data member 'QColor
      QQuickTextNodeEngine::BinaryTreeNode::color' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickTextNodeEngine::BinaryTreeNode. It keeps this object alive while
      it is held.
      """
      #  reads the data member QColor
      #      QQuickTextNodeEngine::BinaryTreeNode::color
      address = self.uglySide.call(
          'ritual_get_20QQuickTextNodeEngine14BinaryTreeNode5color',
      )
      from ..QtGui import QColor
      return QColor._cuteInside(address, self)

    @backgroundColor.GET
    def _getBackgroundColor(self) -> QColor:
      """
      Reads Qt's data member 'QColor
      QQuickTextNodeEngine::BinaryTreeNode::backgroundColor' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QQuickTextNodeEngine::BinaryTreeNode. It keeps this object
      alive while it is held.
      """
      #  reads the data member QColor
      #      QQuickTextNodeEngine::BinaryTreeNode::backgroundColor
      address = self.uglySide.call(
          'ritual_get_20QQuickTextNodeEngine14BinaryTreeNode15backgroundCol'
          'or',
      )
      from ..QtGui import QColor
      return QColor._cuteInside(address, self)

    @decorationColor.GET
    def _getDecorationColor(self) -> QColor:
      """
      Reads Qt's data member 'QColor
      QQuickTextNodeEngine::BinaryTreeNode::decorationColor' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QQuickTextNodeEngine::BinaryTreeNode. It keeps this object
      alive while it is held.
      """
      #  reads the data member QColor
      #      QQuickTextNodeEngine::BinaryTreeNode::decorationColor
      address = self.uglySide.call(
          'ritual_get_20QQuickTextNodeEngine14BinaryTreeNode15decorationCol'
          'or',
      )
      from ..QtGui import QColor
      return QColor._cuteInside(address, self)

    @position.GET
    def _getPosition(self) -> QPointF:
      """
      Reads Qt's data member 'QPointF
      QQuickTextNodeEngine::BinaryTreeNode::position' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickTextNodeEngine::BinaryTreeNode. It keeps this object alive while
      it is held.
      """
      #  reads the data member QPointF
      #      QQuickTextNodeEngine::BinaryTreeNode::position
      address = self.uglySide.call(
          'ritual_get_20QQuickTextNodeEngine14BinaryTreeNode8position',
      )
      from ..QtCore import QPointF
      return QPointF._cuteInside(address, self)

    @image.GET
    def _getImage(self) -> QImage:
      """
      Reads Qt's data member 'QImage
      QQuickTextNodeEngine::BinaryTreeNode::image' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickTextNodeEngine::BinaryTreeNode. It keeps this object alive while
      it is held.
      """
      #  reads the data member QImage
      #      QQuickTextNodeEngine::BinaryTreeNode::image
      address = self.uglySide.call(
          'ritual_get_20QQuickTextNodeEngine14BinaryTreeNode5image',
      )
      from ..QtGui import QImage
      return QImage._cuteInside(address, self)

    @ascent.GET
    def _getAscent(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickTextNodeEngine::BinaryTreeNode::ascent'.
      """
      #  reads the data member qreal
      #      QQuickTextNodeEngine::BinaryTreeNode::ascent
      return self.uglySide.call(
          'ritual_get_20QQuickTextNodeEngine14BinaryTreeNode6ascent',
      )

    @leftChildIndex.GET
    def _getLeftChildIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QQuickTextNodeEngine::BinaryTreeNode::leftChildIndex'.
      """
      #  reads the data member int
      #      QQuickTextNodeEngine::BinaryTreeNode::leftChildIndex
      return self.uglySide.call(
          'ritual_get_20QQuickTextNodeEngine14BinaryTreeNode14leftChildInde'
          'x',
      )

    @rightChildIndex.GET
    def _getRightChildIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QQuickTextNodeEngine::BinaryTreeNode::rightChildIndex'.
      """
      #  reads the data member int
      #      QQuickTextNodeEngine::BinaryTreeNode::rightChildIndex
      return self.uglySide.call(
          'ritual_get_20QQuickTextNodeEngine14BinaryTreeNode15rightChildInd'
          'ex',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @glyphRun.SET
    def _setGlyphRun(self, value: QGlyphRun) -> None:
      """
      Writes Qt's data member 'QGlyphRun
      QQuickTextNodeEngine::BinaryTreeNode::glyphRun'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QGlyphRun
      if not isinstance(value, QGlyphRun):
        raise TypeException('glyphRun', value, QGlyphRun)
      #  writes the data member QGlyphRun
      #      QQuickTextNodeEngine::BinaryTreeNode::glyphRun
      self.uglySide.call(
          'ritual_set_20QQuickTextNodeEngine14BinaryTreeNode8glyphRun',
          self._valueOf(value),
      )

    @boundingRect.SET
    def _setBoundingRect(self, value: QRectF) -> None:
      """
      Writes Qt's data member 'QRectF
      QQuickTextNodeEngine::BinaryTreeNode::boundingRect'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRectF
      if not isinstance(value, QRectF):
        raise TypeException('boundingRect', value, QRectF)
      #  writes the data member QRectF
      #      QQuickTextNodeEngine::BinaryTreeNode::boundingRect
      self.uglySide.call(
          'ritual_set_20QQuickTextNodeEngine14BinaryTreeNode12boundingRect',
          self._valueOf(value),
      )

    @clipNode.SET
    def _setClipNode(self, value: QQuickDefaultClipNode) -> None:
      """
      Writes Qt's data member 'QQuickDefaultClipNode *
      QQuickTextNodeEngine::BinaryTreeNode::clipNode'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QQuickDefaultClipNode
      if not isinstance(value, (QQuickDefaultClipNode, NoneType)):
        raise TypeException(
            'clipNode', value, QQuickDefaultClipNode, NoneType)
      #  writes the data member QQuickDefaultClipNode *
      #      QQuickTextNodeEngine::BinaryTreeNode::clipNode
      self.uglySide.call(
          'ritual_set_20QQuickTextNodeEngine14BinaryTreeNode8clipNode',
          self._addressOf(value),
      )

    @underlineStyle.SET
    def _setUnderlineStyle(
        self,
        value: QTextCharFormat.UnderlineStyle,
    ) -> None:
      """
      Writes Qt's data member 'QTextCharFormat::UnderlineStyle
      QQuickTextNodeEngine::BinaryTreeNode::underlineStyle'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QTextCharFormat.UnderlineStyle):
        raise TypeException(
            'underlineStyle', value, QTextCharFormat.UnderlineStyle)
      #  writes the data member QTextCharFormat::UnderlineStyle
      #      QQuickTextNodeEngine::BinaryTreeNode::underlineStyle
      self.uglySide.call(
          'ritual_set_20QQuickTextNodeEngine14BinaryTreeNode14underlineStyl'
          'e',
          value.value,
      )

    @color.SET
    def _setColor(self, value: QColor) -> None:
      """
      Writes Qt's data member 'QColor
      QQuickTextNodeEngine::BinaryTreeNode::color'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QColor
      if not isinstance(value, QColor):
        raise TypeException('color', value, QColor)
      #  writes the data member QColor
      #      QQuickTextNodeEngine::BinaryTreeNode::color
      self.uglySide.call(
          'ritual_set_20QQuickTextNodeEngine14BinaryTreeNode5color',
          self._valueOf(value),
      )

    @backgroundColor.SET
    def _setBackgroundColor(self, value: QColor) -> None:
      """
      Writes Qt's data member 'QColor
      QQuickTextNodeEngine::BinaryTreeNode::backgroundColor'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QColor
      if not isinstance(value, QColor):
        raise TypeException('backgroundColor', value, QColor)
      #  writes the data member QColor
      #      QQuickTextNodeEngine::BinaryTreeNode::backgroundColor
      self.uglySide.call(
          'ritual_set_20QQuickTextNodeEngine14BinaryTreeNode15backgroundCol'
          'or',
          self._valueOf(value),
      )

    @decorationColor.SET
    def _setDecorationColor(self, value: QColor) -> None:
      """
      Writes Qt's data member 'QColor
      QQuickTextNodeEngine::BinaryTreeNode::decorationColor'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QColor
      if not isinstance(value, QColor):
        raise TypeException('decorationColor', value, QColor)
      #  writes the data member QColor
      #      QQuickTextNodeEngine::BinaryTreeNode::decorationColor
      self.uglySide.call(
          'ritual_set_20QQuickTextNodeEngine14BinaryTreeNode15decorationCol'
          'or',
          self._valueOf(value),
      )

    @position.SET
    def _setPosition(self, value: QPointF) -> None:
      """
      Writes Qt's data member 'QPointF
      QQuickTextNodeEngine::BinaryTreeNode::position'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPointF
      if not isinstance(value, QPointF):
        raise TypeException('position', value, QPointF)
      #  writes the data member QPointF
      #      QQuickTextNodeEngine::BinaryTreeNode::position
      self.uglySide.call(
          'ritual_set_20QQuickTextNodeEngine14BinaryTreeNode8position',
          self._valueOf(value, 'QPointF'),
      )

    @image.SET
    def _setImage(self, value: QImage) -> None:
      """
      Writes Qt's data member 'QImage
      QQuickTextNodeEngine::BinaryTreeNode::image'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QImage
      if not isinstance(value, QImage):
        raise TypeException('image', value, QImage)
      #  writes the data member QImage
      #      QQuickTextNodeEngine::BinaryTreeNode::image
      self.uglySide.call(
          'ritual_set_20QQuickTextNodeEngine14BinaryTreeNode5image',
          self._valueOf(value),
      )

    @ascent.SET
    def _setAscent(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickTextNodeEngine::BinaryTreeNode::ascent'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('ascent', value, int, float)
      #  writes the data member qreal
      #      QQuickTextNodeEngine::BinaryTreeNode::ascent
      self.uglySide.call(
          'ritual_set_20QQuickTextNodeEngine14BinaryTreeNode6ascent', value,
      )

    @leftChildIndex.SET
    def _setLeftChildIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickTextNodeEngine::BinaryTreeNode::leftChildIndex'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('leftChildIndex', value, int)
      #  writes the data member int
      #      QQuickTextNodeEngine::BinaryTreeNode::leftChildIndex
      self.uglySide.call(
          'ritual_set_20QQuickTextNodeEngine14BinaryTreeNode14leftChildInde'
          'x',
          value,
      )

    @rightChildIndex.SET
    def _setRightChildIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickTextNodeEngine::BinaryTreeNode::rightChildIndex'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('rightChildIndex', value, int)
      #  writes the data member int
      #      QQuickTextNodeEngine::BinaryTreeNode::rightChildIndex
      self.uglySide.call(
          'ritual_set_20QQuickTextNodeEngine14BinaryTreeNode15rightChildInd'
          'ex',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> BinaryTreeNode:
      """
      Gives a new QQuickTextNodeEngine::BinaryTreeNode made by Qt's copy
      constructor: a C++ QQuickTextNodeEngine::BinaryTreeNode of its own,
      which Python owns, holding what this one holds.
      """
      return QQuickTextNodeEngine.BinaryTreeNode(self)

    def __deepcopy__(self, memo: dict) -> BinaryTreeNode:
      """As '__copy__': C++ copies a QQuickTextNodeEngine::BinaryTreeNode whole."""
      return QQuickTextNodeEngine.BinaryTreeNode(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickTextNodeEngine::BinaryTreeNode::BinaryTreeNode()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktextnodeengine-binarytreenode.html
      """
      #  QQuickTextNodeEngine::BinaryTreeNode::BinaryTreeNode()
      self._noteCreation(
          QQuickTextNodeEngine.BinaryTreeNode, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN20QQuickTextNodeEngine14BinaryTreeNodeC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickTextNodeEngine.BinaryTreeNode) -> None:
      """
      Notes what was given, for Qt's
      'QQuickTextNodeEngine::BinaryTreeNode::BinaryTreeNode(const
      QQuickTextNodeEngine::BinaryTreeNode &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktextnodeengine-binarytreenode.html

      Parameters
      ----------

      other : QQuickTextNodeEngine.BinaryTreeNode
        Passed on as a value: Qt reads the C++
        QQuickTextNodeEngine::BinaryTreeNode, which stays Python's own.
      """
      #  QQuickTextNodeEngine::BinaryTreeNode::BinaryTreeNode(const
      #      QQuickTextNodeEngine::BinaryTreeNode &other)
      self._noteCreation(
          QQuickTextNodeEngine.BinaryTreeNode, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN20QQuickTextNodeEngine14BinaryTreeNodeC1ERKS0_',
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

    @staticmethod
    def inOrder(*__, **_) -> Never:
      """
      Qt's 'void QQuickTextNodeEngine::BinaryTreeNode::inOrder(const
      QVarLengthArray<BinaryTreeNode, 16> &binaryTree, QVarLengthArray<int>
      *sortedIndexes, int currentIndex)': names
      'QVarLengthArray<QQuickTextNodeEngine::BinaryTreeNode, 16>', which has
      no cute class yet.
      """
      raise NotImplementedError(
          "'QQuickTextNodeEngine.BinaryTreeNode.inOrder' has no cute "
          "function yet. Qt's 'void "
          "QQuickTextNodeEngine::BinaryTreeNode::inOrder(const "
          "QVarLengthArray<BinaryTreeNode, 16> &binaryTree, "
          "QVarLengthArray<int> *sortedIndexes, int currentIndex)': names "
          "'QVarLengthArray<QQuickTextNodeEngine::BinaryTreeNode, 16>', "
          "which has no cute class yet.")

  #  Qt's 'QList<QQuickTextNodeEngine::BinaryTreeNode>': the list of
  #  QQuickTextNodeEngine::BinaryTreeNode, which 'QList[BinaryTreeNode]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QQuickTextNodeEngine::BinaryTreeNode.
  QList.createSpecialization(
      BinaryTreeNode, 'value',
      make='ritual_list_make_QQuickTextNodeEngine__BinaryTreeNode',
      add='ritual_list_add_QQuickTextNodeEngine__BinaryTreeNode',
      size='ritual_list_size_QQuickTextNodeEngine__BinaryTreeNode',
      at='ritual_list_at_QQuickTextNodeEngine__BinaryTreeNode',
      drop='ritual_list_drop_QQuickTextNodeEngine__BinaryTreeNode',
  )

  class BinaryTreeNodeKey(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickTextNodeEngine::BinaryTreeNodeKey: a plain
    Python object standing in front of one C++
    QQuickTextNodeEngine::BinaryTreeNodeKey.

    C++ hands a QQuickTextNodeEngine::BinaryTreeNodeKey around as a copy, so
    every C++ QQuickTextNodeEngine::BinaryTreeNodeKey behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QQuickTextNodeEngine::BinaryTreeNodeKey that has a
    ritual and that Python can call so far, 1 name in all: '__eq__'. It can
    be made from Python, in 1 way; see '__init__'. The data members of Qt's
    QQuickTextNodeEngine::BinaryTreeNodeKey that Python can read are
    attributes, 4 in all: 'fontEngine', 'clipNode', 'color',
    'selectionState'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickTextNodeEngine::BinaryTreeNodeKey::BinaryTreeNodeKey(
      BinaryTreeNode *node)': names 'QQuickTextNodeEngine::BinaryTreeNode',
      which stands beside this class inside 'QQuickTextNodeEngine' and cannot
      be named from here.
    - Qt's 'QQuickTextNodeEngine::BinaryTreeNodeKey::~BinaryTreeNodeKey()':
      the destructor: Python removes its C++
      QQuickTextNodeEngine::BinaryTreeNodeKey by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QQuickTextNodeEngine::BinaryTreeNodeKey is created at the first
      use, not by 'QQuickTextNodeEngine::BinaryTreeNodeKey(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickTextNodeEngine::BinaryTreeNodeKey back gives
      a copy the ritual made for Python, in a new cute
      QQuickTextNodeEngine::BinaryTreeNodeKey.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickTextNodeEngine::BinaryTreeNodeKey'

    #  Qt's '~QQuickTextNodeEngine::BinaryTreeNodeKey()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQuickTextNodeEngine::BinaryTreeNodeKey behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN20QQuickTextNodeEngine17BinaryTreeNodeKeyD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickTextNodeEngine::BinaryTreeNodeKey, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    fontEngine = Field()
    clipNode = Field()
    color = Field()
    selectionState = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @fontEngine.GET
    def _getFontEngine(self) -> Optional[QFontEngine]:
      """
      Reads Qt's data member 'QFontEngine *
      QQuickTextNodeEngine::BinaryTreeNodeKey::fontEngine'.
      """
      #  reads the data member QFontEngine *
      #      QQuickTextNodeEngine::BinaryTreeNodeKey::fontEngine
      address = self.uglySide.call(
          'ritual_get_20QQuickTextNodeEngine17BinaryTreeNodeKey10fontEngine',
      )
      from ..QtGui import QFontEngine
      return QFontEngine._cuteAt(address)

    @clipNode.GET
    def _getClipNode(self) -> Optional[QQuickDefaultClipNode]:
      """
      Reads Qt's data member 'QQuickDefaultClipNode *
      QQuickTextNodeEngine::BinaryTreeNodeKey::clipNode'.
      """
      #  reads the data member QQuickDefaultClipNode *
      #      QQuickTextNodeEngine::BinaryTreeNodeKey::clipNode
      address = self.uglySide.call(
          'ritual_get_20QQuickTextNodeEngine17BinaryTreeNodeKey8clipNode',
      )
      from . import QQuickDefaultClipNode
      return QQuickDefaultClipNode._cuteAt(address)

    @color.GET
    def _getColor(self) -> int:
      """
      Reads Qt's data member 'QRgb
      QQuickTextNodeEngine::BinaryTreeNodeKey::color'.
      """
      #  reads the data member QRgb
      #      QQuickTextNodeEngine::BinaryTreeNodeKey::color
      return self.uglySide.call(
          'ritual_get_20QQuickTextNodeEngine17BinaryTreeNodeKey5color',
      )

    @selectionState.GET
    def _getSelectionState(self) -> int:
      """
      Reads Qt's data member 'int
      QQuickTextNodeEngine::BinaryTreeNodeKey::selectionState'.
      """
      #  reads the data member int
      #      QQuickTextNodeEngine::BinaryTreeNodeKey::selectionState
      return self.uglySide.call(
          'ritual_get_20QQuickTextNodeEngine17BinaryTreeNodeKey14selectionS'
          'tate',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @fontEngine.SET
    def _setFontEngine(self, value: QFontEngine) -> None:
      """
      Writes Qt's data member 'QFontEngine *
      QQuickTextNodeEngine::BinaryTreeNodeKey::fontEngine'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QFontEngine
      if not isinstance(value, (QFontEngine, NoneType)):
        raise TypeException('fontEngine', value, QFontEngine, NoneType)
      #  writes the data member QFontEngine *
      #      QQuickTextNodeEngine::BinaryTreeNodeKey::fontEngine
      self.uglySide.call(
          'ritual_set_20QQuickTextNodeEngine17BinaryTreeNodeKey10fontEngine',
          self._addressOf(value),
      )

    @clipNode.SET
    def _setClipNode(self, value: QQuickDefaultClipNode) -> None:
      """
      Writes Qt's data member 'QQuickDefaultClipNode *
      QQuickTextNodeEngine::BinaryTreeNodeKey::clipNode'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QQuickDefaultClipNode
      if not isinstance(value, (QQuickDefaultClipNode, NoneType)):
        raise TypeException(
            'clipNode', value, QQuickDefaultClipNode, NoneType)
      #  writes the data member QQuickDefaultClipNode *
      #      QQuickTextNodeEngine::BinaryTreeNodeKey::clipNode
      self.uglySide.call(
          'ritual_set_20QQuickTextNodeEngine17BinaryTreeNodeKey8clipNode',
          self._addressOf(value),
      )

    @color.SET
    def _setColor(self, value: int) -> None:
      """
      Writes Qt's data member 'QRgb
      QQuickTextNodeEngine::BinaryTreeNodeKey::color'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('color', value, int)
      #  writes the data member QRgb
      #      QQuickTextNodeEngine::BinaryTreeNodeKey::color
      self.uglySide.call(
          'ritual_set_20QQuickTextNodeEngine17BinaryTreeNodeKey5color',
          value,
      )

    @selectionState.SET
    def _setSelectionState(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickTextNodeEngine::BinaryTreeNodeKey::selectionState'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('selectionState', value, int)
      #  writes the data member int
      #      QQuickTextNodeEngine::BinaryTreeNodeKey::selectionState
      self.uglySide.call(
          'ritual_set_20QQuickTextNodeEngine17BinaryTreeNodeKey14selectionS'
          'tate',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> BinaryTreeNodeKey:
      """
      Gives a new QQuickTextNodeEngine::BinaryTreeNodeKey made by Qt's copy
      constructor: a C++ QQuickTextNodeEngine::BinaryTreeNodeKey of its own,
      which Python owns, holding what this one holds.
      """
      return QQuickTextNodeEngine.BinaryTreeNodeKey(self)

    def __deepcopy__(self, memo: dict) -> BinaryTreeNodeKey:
      """As '__copy__': C++ copies a QQuickTextNodeEngine::BinaryTreeNodeKey whole."""
      return QQuickTextNodeEngine.BinaryTreeNodeKey(self)

    @overload(THIS)
    def __eq__(
        self,
        otherKey: QQuickTextNodeEngine.BinaryTreeNodeKey,
    ) -> bool:
      """
      Calls Qt's 'bool
      QQuickTextNodeEngine::BinaryTreeNodeKey::operator==(const
      BinaryTreeNodeKey &otherKey) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktextnodeengine-binarytreenodekey.html

      Parameters
      ----------

      otherKey : QQuickTextNodeEngine.BinaryTreeNodeKey
        Passed on as a value: Qt reads the C++
        QQuickTextNodeEngine::BinaryTreeNodeKey, which stays Python's own.
      """
      #  bool QQuickTextNodeEngine::BinaryTreeNodeKey::operator==(const
      #      BinaryTreeNodeKey &otherKey) const
      return self.uglySide.call(
          'ritual_ZNK20QQuickTextNodeEngine17BinaryTreeNodeKeyeqERKS0_',
          self._valueOf(otherKey),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(
        self,
        other: QQuickTextNodeEngine.BinaryTreeNodeKey,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuickTextNodeEngine::BinaryTreeNodeKey::BinaryTreeNodeKey(const
      QQuickTextNodeEngine::BinaryTreeNodeKey &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktextnodeengine-binarytreenodekey.html

      Parameters
      ----------

      other : QQuickTextNodeEngine.BinaryTreeNodeKey
        Passed on as a value: Qt reads the C++
        QQuickTextNodeEngine::BinaryTreeNodeKey, which stays Python's own.
      """
      #  QQuickTextNodeEngine::BinaryTreeNodeKey::BinaryTreeNodeKey(const
      #      QQuickTextNodeEngine::BinaryTreeNodeKey &other)
      self._noteCreation(
          QQuickTextNodeEngine.BinaryTreeNodeKey, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN20QQuickTextNodeEngine17BinaryTreeNodeKeyC1ERKS0_',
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

  class TextDecoration(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickTextNodeEngine::TextDecoration: a plain
    Python object standing in front of one C++
    QQuickTextNodeEngine::TextDecoration.

    C++ hands a QQuickTextNodeEngine::TextDecoration around as a copy, so
    every C++ QQuickTextNodeEngine::TextDecoration behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuickTextNodeEngine::TextDecoration yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickTextNodeEngine::TextDecoration that Python can read are attributes,
    3 in all: 'underlineStyle', 'rect', 'color'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickTextNodeEngine::TextDecoration::TextDecoration(const
      SelectionState &s, const QRectF &r, const QColor &c,
      QTextCharFormat::UnderlineStyle us)': names
      'QQuickTextNodeEngine::SelectionState', which has no cute class yet.
    - Qt's 'QQuickTextNodeEngine::TextDecoration::~TextDecoration()': the
      destructor: Python removes its C++ QQuickTextNodeEngine::TextDecoration
      by it, and has no other use for it.
    - Qt's 'reads the data member SelectionState
      QQuickTextNodeEngine::TextDecoration::selectionState': gives the enum
      'QQuickTextNodeEngine::SelectionState', whose class cannot be named
      here.

    What to expect
    --------------

    - The C++ QQuickTextNodeEngine::TextDecoration is created at the first
      use, not by 'QQuickTextNodeEngine::TextDecoration(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickTextNodeEngine::TextDecoration back gives a
      copy the ritual made for Python, in a new cute
      QQuickTextNodeEngine::TextDecoration.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickTextNodeEngine::TextDecoration'

    #  Qt's '~QQuickTextNodeEngine::TextDecoration()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QQuickTextNodeEngine::TextDecoration behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN20QQuickTextNodeEngine14TextDecorationD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickTextNodeEngine::TextDecoration, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    underlineStyle = Field()
    rect = Field()
    color = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @underlineStyle.GET
    def _getUnderlineStyle(self) -> QTextCharFormat.UnderlineStyle:
      """
      Reads Qt's data member 'QTextCharFormat::UnderlineStyle
      QQuickTextNodeEngine::TextDecoration::underlineStyle'.
      """
      #  reads the data member QTextCharFormat::UnderlineStyle
      #      QQuickTextNodeEngine::TextDecoration::underlineStyle
      return QTextCharFormat.UnderlineStyle(self.uglySide.call(
          'ritual_get_20QQuickTextNodeEngine14TextDecoration14underlineStyl'
          'e',
      ))

    @rect.GET
    def _getRect(self) -> QRectF:
      """
      Reads Qt's data member 'QRectF
      QQuickTextNodeEngine::TextDecoration::rect' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickTextNodeEngine::TextDecoration. It keeps this object alive while
      it is held.
      """
      #  reads the data member QRectF
      #      QQuickTextNodeEngine::TextDecoration::rect
      address = self.uglySide.call(
          'ritual_get_20QQuickTextNodeEngine14TextDecoration4rect',
      )
      from ..QtCore import QRectF
      return QRectF._cuteInside(address, self)

    @color.GET
    def _getColor(self) -> QColor:
      """
      Reads Qt's data member 'QColor
      QQuickTextNodeEngine::TextDecoration::color' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickTextNodeEngine::TextDecoration. It keeps this object alive while
      it is held.
      """
      #  reads the data member QColor
      #      QQuickTextNodeEngine::TextDecoration::color
      address = self.uglySide.call(
          'ritual_get_20QQuickTextNodeEngine14TextDecoration5color',
      )
      from ..QtGui import QColor
      return QColor._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @underlineStyle.SET
    def _setUnderlineStyle(
        self,
        value: QTextCharFormat.UnderlineStyle,
    ) -> None:
      """
      Writes Qt's data member 'QTextCharFormat::UnderlineStyle
      QQuickTextNodeEngine::TextDecoration::underlineStyle'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QTextCharFormat.UnderlineStyle):
        raise TypeException(
            'underlineStyle', value, QTextCharFormat.UnderlineStyle)
      #  writes the data member QTextCharFormat::UnderlineStyle
      #      QQuickTextNodeEngine::TextDecoration::underlineStyle
      self.uglySide.call(
          'ritual_set_20QQuickTextNodeEngine14TextDecoration14underlineStyl'
          'e',
          value.value,
      )

    @rect.SET
    def _setRect(self, value: QRectF) -> None:
      """
      Writes Qt's data member 'QRectF
      QQuickTextNodeEngine::TextDecoration::rect'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRectF
      if not isinstance(value, QRectF):
        raise TypeException('rect', value, QRectF)
      #  writes the data member QRectF
      #      QQuickTextNodeEngine::TextDecoration::rect
      self.uglySide.call(
          'ritual_set_20QQuickTextNodeEngine14TextDecoration4rect',
          self._valueOf(value),
      )

    @color.SET
    def _setColor(self, value: QColor) -> None:
      """
      Writes Qt's data member 'QColor
      QQuickTextNodeEngine::TextDecoration::color'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QColor
      if not isinstance(value, QColor):
        raise TypeException('color', value, QColor)
      #  writes the data member QColor
      #      QQuickTextNodeEngine::TextDecoration::color
      self.uglySide.call(
          'ritual_set_20QQuickTextNodeEngine14TextDecoration5color',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TextDecoration:
      """
      Gives a new QQuickTextNodeEngine::TextDecoration made by Qt's copy
      constructor: a C++ QQuickTextNodeEngine::TextDecoration of its own,
      which Python owns, holding what this one holds.
      """
      return QQuickTextNodeEngine.TextDecoration(self)

    def __deepcopy__(self, memo: dict) -> TextDecoration:
      """As '__copy__': C++ copies a QQuickTextNodeEngine::TextDecoration whole."""
      return QQuickTextNodeEngine.TextDecoration(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickTextNodeEngine::TextDecoration::TextDecoration()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktextnodeengine-textdecoration.html
      """
      #  QQuickTextNodeEngine::TextDecoration::TextDecoration()
      self._noteCreation(
          QQuickTextNodeEngine.TextDecoration, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN20QQuickTextNodeEngine14TextDecorationC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickTextNodeEngine.TextDecoration) -> None:
      """
      Notes what was given, for Qt's
      'QQuickTextNodeEngine::TextDecoration::TextDecoration(const
      QQuickTextNodeEngine::TextDecoration &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktextnodeengine-textdecoration.html

      Parameters
      ----------

      other : QQuickTextNodeEngine.TextDecoration
        Passed on as a value: Qt reads the C++
        QQuickTextNodeEngine::TextDecoration, which stays Python's own.
      """
      #  QQuickTextNodeEngine::TextDecoration::TextDecoration(const
      #      QQuickTextNodeEngine::TextDecoration &other)
      self._noteCreation(
          QQuickTextNodeEngine.TextDecoration, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN20QQuickTextNodeEngine14TextDecorationC1ERKS0_',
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

  #  Qt's 'QList<QQuickTextNodeEngine::TextDecoration>': the list of
  #  QQuickTextNodeEngine::TextDecoration, which 'QList[TextDecoration]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QQuickTextNodeEngine::TextDecoration.
  QList.createSpecialization(
      TextDecoration, 'value',
      make='ritual_list_make_QQuickTextNodeEngine__TextDecoration',
      add='ritual_list_add_QQuickTextNodeEngine__TextDecoration',
      size='ritual_list_size_QQuickTextNodeEngine__TextDecoration',
      at='ritual_list_at_QQuickTextNodeEngine__TextDecoration',
      drop='ritual_list_drop_QQuickTextNodeEngine__TextDecoration',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickTextNodeEngine'

  #  Qt's '~QQuickTextNodeEngine()'. Naming it makes this a value class:
  #  Python owns every C++ QQuickTextNodeEngine behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QQuickTextNodeEngineD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickTextNodeEngine, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_selectionColor = Field()
  m_textColor = Field()
  m_backgroundColor = Field()
  m_decorationColor = Field()
  m_selectedTextColor = Field()
  m_anchorColor = Field()
  m_position = Field()
  m_underlineStyle = Field()
  m_currentLine = Field()
  m_currentTextDirection = Field()
  m_selectionRects = Field()
  m_lines = Field()
  m_processedNodes = Field()
  m_devicePixelRatio = Field()
  m_hasSelection = Field()
  m_hasContents = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_selectionColor.GET
  def _getM_selectionColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickTextNodeEngine::m_selectionColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickTextNodeEngine. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QQuickTextNodeEngine::m_selectionColor
    address = self.uglySide.call(
        'ritual_get_20QQuickTextNodeEngine16m_selectionColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_textColor.GET
  def _getM_textColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickTextNodeEngine::m_textColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickTextNodeEngine. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QQuickTextNodeEngine::m_textColor
    address = self.uglySide.call(
        'ritual_get_20QQuickTextNodeEngine11m_textColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_backgroundColor.GET
  def _getM_backgroundColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickTextNodeEngine::m_backgroundColor'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickTextNodeEngine. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QQuickTextNodeEngine::m_backgroundColor
    address = self.uglySide.call(
        'ritual_get_20QQuickTextNodeEngine17m_backgroundColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_decorationColor.GET
  def _getM_decorationColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickTextNodeEngine::m_decorationColor'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickTextNodeEngine. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QQuickTextNodeEngine::m_decorationColor
    address = self.uglySide.call(
        'ritual_get_20QQuickTextNodeEngine17m_decorationColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_selectedTextColor.GET
  def _getM_selectedTextColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickTextNodeEngine::m_selectedTextColor'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickTextNodeEngine. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QQuickTextNodeEngine::m_selectedTextColor
    address = self.uglySide.call(
        'ritual_get_20QQuickTextNodeEngine19m_selectedTextColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_anchorColor.GET
  def _getM_anchorColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickTextNodeEngine::m_anchorColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickTextNodeEngine. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QQuickTextNodeEngine::m_anchorColor
    address = self.uglySide.call(
        'ritual_get_20QQuickTextNodeEngine13m_anchorColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_position.GET
  def _getM_position(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickTextNodeEngine::m_position' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickTextNodeEngine. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QQuickTextNodeEngine::m_position
    address = self.uglySide.call(
        'ritual_get_20QQuickTextNodeEngine10m_position',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_underlineStyle.GET
  def _getM_underlineStyle(self) -> QTextCharFormat.UnderlineStyle:
    """
    Reads Qt's data member 'QTextCharFormat::UnderlineStyle
    QQuickTextNodeEngine::m_underlineStyle'.
    """
    #  reads the data member QTextCharFormat::UnderlineStyle
    #      QQuickTextNodeEngine::m_underlineStyle
    return QTextCharFormat.UnderlineStyle(self.uglySide.call(
        'ritual_get_20QQuickTextNodeEngine16m_underlineStyle',
    ))

  @m_currentLine.GET
  def _getM_currentLine(self) -> QTextLine:
    """
    Reads Qt's data member 'QTextLine QQuickTextNodeEngine::m_currentLine' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickTextNodeEngine. It keeps this object alive
    while it is held.
    """
    #  reads the data member QTextLine QQuickTextNodeEngine::m_currentLine
    address = self.uglySide.call(
        'ritual_get_20QQuickTextNodeEngine13m_currentLine',
    )
    from ..QtGui import QTextLine
    return QTextLine._cuteInside(address, self)

  @m_currentTextDirection.GET
  def _getM_currentTextDirection(self) -> Qt.LayoutDirection:
    """
    Reads Qt's data member 'Qt::LayoutDirection
    QQuickTextNodeEngine::m_currentTextDirection'.
    """
    #  reads the data member Qt::LayoutDirection
    #      QQuickTextNodeEngine::m_currentTextDirection
    return Qt.LayoutDirection(self.uglySide.call(
        'ritual_get_20QQuickTextNodeEngine22m_currentTextDirection',
    ))

  @m_selectionRects.GET
  def _getM_selectionRects(self) -> QList[QRectF]:
    """
    Reads Qt's data member 'QList<QRectF>
    QQuickTextNodeEngine::m_selectionRects' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickTextNodeEngine. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QRectF>
    #      QQuickTextNodeEngine::m_selectionRects
    address = self.uglySide.call(
        'ritual_get_20QQuickTextNodeEngine16m_selectionRects',
    )
    from ..QtCore import QRectF
    return QList[QRectF]._cuteInside(address, self)

  @m_lines.GET
  def _getM_lines(self) -> QList[TextDecoration]:
    """
    Reads Qt's data member 'QList<QQuickTextNodeEngine::TextDecoration>
    QQuickTextNodeEngine::m_lines' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickTextNodeEngine. It keeps this object alive while it is held.
    """
    #  reads the data member QList<TextDecoration>
    #      QQuickTextNodeEngine::m_lines
    address = self.uglySide.call('ritual_get_20QQuickTextNodeEngine7m_lines')
    return QList[QQuickTextNodeEngine.TextDecoration]._cuteInside(address, self)

  @m_processedNodes.GET
  def _getM_processedNodes(self) -> QList[BinaryTreeNode]:
    """
    Reads Qt's data member 'QList<QQuickTextNodeEngine::BinaryTreeNode>
    QQuickTextNodeEngine::m_processedNodes' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickTextNodeEngine. It keeps this object alive while it is held.
    """
    #  reads the data member QList<BinaryTreeNode>
    #      QQuickTextNodeEngine::m_processedNodes
    address = self.uglySide.call(
        'ritual_get_20QQuickTextNodeEngine16m_processedNodes',
    )
    return QList[QQuickTextNodeEngine.BinaryTreeNode]._cuteInside(address, self)

  @m_devicePixelRatio.GET
  def _getM_devicePixelRatio(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickTextNodeEngine::m_devicePixelRatio'.
    """
    #  reads the data member qreal QQuickTextNodeEngine::m_devicePixelRatio
    return self.uglySide.call(
        'ritual_get_20QQuickTextNodeEngine18m_devicePixelRatio',
    )

  @m_hasSelection.GET
  def _getM_hasSelection(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextNodeEngine::m_hasSelection'.
    """
    #  reads the data member bool QQuickTextNodeEngine::m_hasSelection
    return self.uglySide.call(
        'ritual_get_20QQuickTextNodeEngine14m_hasSelection',
    )

  @m_hasContents.GET
  def _getM_hasContents(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextNodeEngine::m_hasContents'.
    """
    #  reads the data member bool QQuickTextNodeEngine::m_hasContents
    return self.uglySide.call(
        'ritual_get_20QQuickTextNodeEngine13m_hasContents',
    )

  def hasContents(self) -> bool:
    """
    Calls Qt's 'bool QQuickTextNodeEngine::hasContents() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextnodeengine.html#hasContents
    """
    #  bool QQuickTextNodeEngine::hasContents() const
    return self.uglySide.call(
        'ritual_ZNK20QQuickTextNodeEngine11hasContentsEv',
    )

  def currentLine(self) -> QTextLine:
    """
    Calls Qt's 'QTextLine QQuickTextNodeEngine::currentLine() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextnodeengine.html#currentLine

    Returns
    -------

    QTextLine
      A new cute QTextLine around the copy Qt gave back. Python owns it.
    """
    #  QTextLine QQuickTextNodeEngine::currentLine() const
    address = self.uglySide.call(
        'ritual_ZNK20QQuickTextNodeEngine11currentLineEv',
    )
    from ..QtGui import QTextLine
    return QTextLine._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_selectionColor.SET
  def _setM_selectionColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QQuickTextNodeEngine::m_selectionColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_selectionColor', value, QColor)
    #  writes the data member QColor QQuickTextNodeEngine::m_selectionColor
    self.uglySide.call(
        'ritual_set_20QQuickTextNodeEngine16m_selectionColor',
        self._valueOf(value),
    )

  @m_textColor.SET
  def _setM_textColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QQuickTextNodeEngine::m_textColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_textColor', value, QColor)
    #  writes the data member QColor QQuickTextNodeEngine::m_textColor
    self.uglySide.call(
        'ritual_set_20QQuickTextNodeEngine11m_textColor',
        self._valueOf(value),
    )

  @m_backgroundColor.SET
  def _setM_backgroundColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QQuickTextNodeEngine::m_backgroundColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_backgroundColor', value, QColor)
    #  writes the data member QColor QQuickTextNodeEngine::m_backgroundColor
    self.uglySide.call(
        'ritual_set_20QQuickTextNodeEngine17m_backgroundColor',
        self._valueOf(value),
    )

  @m_decorationColor.SET
  def _setM_decorationColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QQuickTextNodeEngine::m_decorationColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_decorationColor', value, QColor)
    #  writes the data member QColor QQuickTextNodeEngine::m_decorationColor
    self.uglySide.call(
        'ritual_set_20QQuickTextNodeEngine17m_decorationColor',
        self._valueOf(value),
    )

  @m_selectedTextColor.SET
  def _setM_selectedTextColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QQuickTextNodeEngine::m_selectedTextColor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_selectedTextColor', value, QColor)
    #  writes the data member QColor
    #      QQuickTextNodeEngine::m_selectedTextColor
    self.uglySide.call(
        'ritual_set_20QQuickTextNodeEngine19m_selectedTextColor',
        self._valueOf(value),
    )

  @m_anchorColor.SET
  def _setM_anchorColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QQuickTextNodeEngine::m_anchorColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_anchorColor', value, QColor)
    #  writes the data member QColor QQuickTextNodeEngine::m_anchorColor
    self.uglySide.call(
        'ritual_set_20QQuickTextNodeEngine13m_anchorColor',
        self._valueOf(value),
    )

  @m_position.SET
  def _setM_position(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickTextNodeEngine::m_position'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_position', value, QPointF)
    #  writes the data member QPointF QQuickTextNodeEngine::m_position
    self.uglySide.call(
        'ritual_set_20QQuickTextNodeEngine10m_position',
        self._valueOf(value, 'QPointF'),
    )

  @m_underlineStyle.SET
  def _setM_underlineStyle(
      self,
      value: QTextCharFormat.UnderlineStyle,
  ) -> None:
    """
    Writes Qt's data member 'QTextCharFormat::UnderlineStyle
    QQuickTextNodeEngine::m_underlineStyle'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QTextCharFormat.UnderlineStyle):
      raise TypeException(
          'm_underlineStyle', value, QTextCharFormat.UnderlineStyle)
    #  writes the data member QTextCharFormat::UnderlineStyle
    #      QQuickTextNodeEngine::m_underlineStyle
    self.uglySide.call(
        'ritual_set_20QQuickTextNodeEngine16m_underlineStyle', value.value,
    )

  @m_currentLine.SET
  def _setM_currentLine(self, value: QTextLine) -> None:
    """
    Writes Qt's data member 'QTextLine QQuickTextNodeEngine::m_currentLine'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QTextLine
    if not isinstance(value, QTextLine):
      raise TypeException('m_currentLine', value, QTextLine)
    #  writes the data member QTextLine QQuickTextNodeEngine::m_currentLine
    self.uglySide.call(
        'ritual_set_20QQuickTextNodeEngine13m_currentLine',
        self._valueOf(value),
    )

  @m_currentTextDirection.SET
  def _setM_currentTextDirection(self, value: Qt.LayoutDirection) -> None:
    """
    Writes Qt's data member 'Qt::LayoutDirection
    QQuickTextNodeEngine::m_currentTextDirection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.LayoutDirection):
      raise TypeException(
          'm_currentTextDirection', value, Qt.LayoutDirection)
    #  writes the data member Qt::LayoutDirection
    #      QQuickTextNodeEngine::m_currentTextDirection
    self.uglySide.call(
        'ritual_set_20QQuickTextNodeEngine22m_currentTextDirection',
        value.value,
    )

  @m_selectionRects.SET
  def _setM_selectionRects(self, value: QList[QRectF]) -> None:
    """
    Writes Qt's data member 'QList<QRectF>
    QQuickTextNodeEngine::m_selectionRects'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if isinstance(value, (list, tuple)):
      value = QList[QRectF](value)
    if not isinstance(value, QList[QRectF]):
      raise TypeException('m_selectionRects', value, QList[QRectF])
    #  writes the data member QList<QRectF>
    #      QQuickTextNodeEngine::m_selectionRects
    self.uglySide.call(
        'ritual_set_20QQuickTextNodeEngine16m_selectionRects',
        self._valueOf(value),
    )

  @m_lines.SET
  def _setM_lines(self, value: QList[TextDecoration]) -> None:
    """
    Writes Qt's data member 'QList<QQuickTextNodeEngine::TextDecoration>
    QQuickTextNodeEngine::m_lines'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickTextNodeEngine.TextDecoration](value)
    if not isinstance(value, QList[QQuickTextNodeEngine.TextDecoration]):
      raise TypeException(
          'm_lines', value, QList[QQuickTextNodeEngine.TextDecoration])
    #  writes the data member QList<TextDecoration>
    #      QQuickTextNodeEngine::m_lines
    self.uglySide.call(
        'ritual_set_20QQuickTextNodeEngine7m_lines', self._valueOf(value),
    )

  @m_processedNodes.SET
  def _setM_processedNodes(self, value: QList[BinaryTreeNode]) -> None:
    """
    Writes Qt's data member 'QList<QQuickTextNodeEngine::BinaryTreeNode>
    QQuickTextNodeEngine::m_processedNodes'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickTextNodeEngine.BinaryTreeNode](value)
    if not isinstance(value, QList[QQuickTextNodeEngine.BinaryTreeNode]):
      raise TypeException(
          'm_processedNodes', value, QList[QQuickTextNodeEngine.BinaryTreeNode])
    #  writes the data member QList<BinaryTreeNode>
    #      QQuickTextNodeEngine::m_processedNodes
    self.uglySide.call(
        'ritual_set_20QQuickTextNodeEngine16m_processedNodes',
        self._valueOf(value),
    )

  @m_devicePixelRatio.SET
  def _setM_devicePixelRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickTextNodeEngine::m_devicePixelRatio'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_devicePixelRatio', value, int, float)
    #  writes the data member qreal QQuickTextNodeEngine::m_devicePixelRatio
    self.uglySide.call(
        'ritual_set_20QQuickTextNodeEngine18m_devicePixelRatio', value,
    )

  @m_hasSelection.SET
  def _setM_hasSelection(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextNodeEngine::m_hasSelection'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasSelection', value, bool)
    #  writes the data member bool QQuickTextNodeEngine::m_hasSelection
    self.uglySide.call(
        'ritual_set_20QQuickTextNodeEngine14m_hasSelection', value,
    )

  @m_hasContents.SET
  def _setM_hasContents(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextNodeEngine::m_hasContents'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasContents', value, bool)
    #  writes the data member bool QQuickTextNodeEngine::m_hasContents
    self.uglySide.call(
        'ritual_set_20QQuickTextNodeEngine13m_hasContents', value,
    )

  @overload(QTextLine)
  def setCurrentLine(self, currentLine: QTextLine) -> None:
    """
    Calls Qt's 'void QQuickTextNodeEngine::setCurrentLine(const QTextLine
    &currentLine)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextnodeengine.html#setCurrentLine

    Parameters
    ----------

    currentLine : QTextLine
      Passed on as a value: Qt reads the C++ QTextLine, which stays Python's
      own.
    """
    #  void QQuickTextNodeEngine::setCurrentLine(const QTextLine
    #      &currentLine)
    self.uglySide.call(
        'ritual_ZN20QQuickTextNodeEngine14setCurrentLineERK9QTextLine',
        self._valueOf(currentLine),
    )

  @overload(Qt.LayoutDirection)
  def setCurrentTextDirection(
      self,
      textDirection: Qt.LayoutDirection,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickTextNodeEngine::setCurrentTextDirection(Qt::LayoutDirection
    textDirection)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextnodeengine.html#setCurrentTextDirection

    Parameters
    ----------

    textDirection : Qt.LayoutDirection
      Passed on as its number.
    """
    #  void QQuickTextNodeEngine::setCurrentTextDirection(Qt::LayoutDirection
    #      textDirection)
    self.uglySide.call(
        'ritual_ZN20QQuickTextNodeEngine23setCurrentTextDirectionEN2Qt15Lay'
        'outDirectionE',
        textDirection.value,
    )

  @overload(QColor)
  def setSelectionColor(self, selectionColor: QColor) -> None:
    """
    Calls Qt's 'void QQuickTextNodeEngine::setSelectionColor(const QColor
    &selectionColor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextnodeengine.html#setSelectionColor

    Parameters
    ----------

    selectionColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuickTextNodeEngine::setSelectionColor(const QColor
    #      &selectionColor)
    self.uglySide.call(
        'ritual_ZN20QQuickTextNodeEngine17setSelectionColorERK6QColor',
        self._valueOf(selectionColor),
    )

  @overload(QColor)
  def setSelectedTextColor(self, selectedTextColor: QColor) -> None:
    """
    Calls Qt's 'void QQuickTextNodeEngine::setSelectedTextColor(const QColor
    &selectedTextColor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextnodeengine.html#setSelectedTextColor

    Parameters
    ----------

    selectedTextColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuickTextNodeEngine::setSelectedTextColor(const QColor
    #      &selectedTextColor)
    self.uglySide.call(
        'ritual_ZN20QQuickTextNodeEngine20setSelectedTextColorERK6QColor',
        self._valueOf(selectedTextColor),
    )

  @overload(QColor)
  def setTextColor(self, textColor: QColor) -> None:
    """
    Calls Qt's 'void QQuickTextNodeEngine::setTextColor(const QColor
    &textColor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextnodeengine.html#setTextColor

    Parameters
    ----------

    textColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuickTextNodeEngine::setTextColor(const QColor &textColor)
    self.uglySide.call(
        'ritual_ZN20QQuickTextNodeEngine12setTextColorERK6QColor',
        self._valueOf(textColor),
    )

  @overload(QColor)
  def setAnchorColor(self, anchorColor: QColor) -> None:
    """
    Calls Qt's 'void QQuickTextNodeEngine::setAnchorColor(const QColor
    &anchorColor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextnodeengine.html#setAnchorColor

    Parameters
    ----------

    anchorColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuickTextNodeEngine::setAnchorColor(const QColor &anchorColor)
    self.uglySide.call(
        'ritual_ZN20QQuickTextNodeEngine14setAnchorColorERK6QColor',
        self._valueOf(anchorColor),
    )

  @overload(QPointF)
  def setPosition(self, position: QPointF) -> None:
    """
    Calls Qt's 'void QQuickTextNodeEngine::setPosition(const QPointF
    &position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextnodeengine.html#setPosition

    Parameters
    ----------

    position : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QQuickTextNodeEngine::setPosition(const QPointF &position)
    self.uglySide.call(
        'ritual_ZN20QQuickTextNodeEngine11setPositionERK7QPointF',
        self._valueOf(position, 'QPointF'),
    )

  @overload(float)
  def setDevicePixelRatio(self, dpr: float) -> None:
    """
    Calls Qt's 'void QQuickTextNodeEngine::setDevicePixelRatio(qreal dpr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextnodeengine.html#setDevicePixelRatio

    Parameters
    ----------

    dpr : float
      Passed on as it is.
    """
    #  void QQuickTextNodeEngine::setDevicePixelRatio(qreal dpr)
    self.uglySide.call(
        'ritual_ZN20QQuickTextNodeEngine19setDevicePixelRatioEd', dpr,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickTextNodeEngine:
    """
    Gives a new QQuickTextNodeEngine made by Qt's copy constructor: a C++
    QQuickTextNodeEngine of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickTextNodeEngine(self)

  def __deepcopy__(self, memo: dict) -> QQuickTextNodeEngine:
    """As '__copy__': C++ copies a QQuickTextNodeEngine whole."""
    return QQuickTextNodeEngine(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickTextNodeEngine::QQuickTextNodeEngine()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextnodeengine.html#QQuickTextNodeEngine
    """
    #  QQuickTextNodeEngine::QQuickTextNodeEngine()
    self._noteCreation(QQuickTextNodeEngine, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN20QQuickTextNodeEngineC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickTextNodeEngine) -> None:
    """
    Notes what was given, for Qt's
    'QQuickTextNodeEngine::QQuickTextNodeEngine(const QQuickTextNodeEngine
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextnodeengine.html#QQuickTextNodeEngine

    Parameters
    ----------

    other : QQuickTextNodeEngine
      Passed on as a value: Qt reads the C++ QQuickTextNodeEngine, which
      stays Python's own.
    """
    #  QQuickTextNodeEngine::QQuickTextNodeEngine(const QQuickTextNodeEngine
    #      &other)
    self._noteCreation(QQuickTextNodeEngine, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN20QQuickTextNodeEngineC1ERKS_',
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

  @overload(QTextDocument, QTextBlock, QPointF, QColor, QColor, int, int)
  @overload(NoneType, QTextBlock, QPointF, QColor, QColor, int, int)
  @overload(
      QTextDocument, QTextBlock, QPointF, QColor, QColor, int, int, QRectF,
  )
  @overload(NoneType, QTextBlock, QPointF, QColor, QColor, int, int, QRectF)
  def addTextBlock(
      self,
      textDocument: Optional[QTextDocument],
      block: QTextBlock,
      position: QPointF,
      textColor: QColor,
      anchorColor: QColor,
      selectionStart: int,
      selectionEnd: int,
      viewport: Optional[QRectF] = None,
  ) -> None:
    """
    Calls Qt's 'void QQuickTextNodeEngine::addTextBlock(QTextDocument *a0,
    const QTextBlock &a1, const QPointF &position, const QColor &textColor,
    const QColor &anchorColor, int selectionStart, int selectionEnd, const
    QRectF &viewport)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextnodeengine.html#addTextBlock

    Parameters
    ----------

    textDocument : Optional[QTextDocument]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    block : QTextBlock
      Passed on as a value: Qt reads the C++ QTextBlock, which stays Python's
      own.

    position : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    textColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    anchorColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    selectionStart : int
      Passed on as it is.

    selectionEnd : int
      Passed on as it is.

    viewport : Optional[QRectF]
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own. May be left out, as in Qt: a new 'QRectF()' is then passed on.
    """
    #  void QQuickTextNodeEngine::addTextBlock(QTextDocument *a0, const
    #      QTextBlock &a1, const QPointF &position, const QColor &textColor,
    #      const QColor &anchorColor, int selectionStart, int selectionEnd,
    #      const QRectF &viewport)
    if viewport is None:
      from ..QtCore import QRectF
      viewport = QRectF()
    self.uglySide.call(
        'ritual_ZN20QQuickTextNodeEngine12addTextBlockEP13QTextDocumentRK10'
        'QTextBlockRK7QPointFRK6QColorSA_iiRK6QRectF',
        self._addressOf(textDocument), self._valueOf(block),
        self._valueOf(position, 'QPointF'), self._valueOf(textColor),
        self._valueOf(anchorColor), selectionStart, selectionEnd,
        self._valueOf(viewport),
    )

  @overload(QRectF, float, QTextFrameFormat.BorderStyle, QBrush)
  def addBorder(
      self,
      rect: QRectF,
      border: float,
      borderStyle: QTextFrameFormat.BorderStyle,
      borderBrush: QBrush,
  ) -> None:
    """
    Calls Qt's 'void QQuickTextNodeEngine::addBorder(const QRectF &rect,
    qreal border, QTextFrameFormat::BorderStyle borderStyle, const QBrush
    &borderBrush)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextnodeengine.html#addBorder

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    border : float
      Passed on as it is.

    borderStyle : QTextFrameFormat.BorderStyle
      Passed on as its number.

    borderBrush : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.
    """
    #  void QQuickTextNodeEngine::addBorder(const QRectF &rect, qreal border,
    #      QTextFrameFormat::BorderStyle borderStyle, const QBrush
    #      &borderBrush)
    self.uglySide.call(
        'ritual_ZN20QQuickTextNodeEngine9addBorderERK6QRectFdN16QTextFrameF'
        'ormat11BorderStyleERK6QBrush',
        self._valueOf(rect), border, borderStyle.value,
        self._valueOf(borderBrush),
    )

  @overload(QTextDocument, QTextFrame)
  @overload(QTextDocument, NoneType)
  @overload(NoneType, QTextFrame)
  @overload(NoneType, NoneType)
  def addFrameDecorations(
      self,
      document: Optional[QTextDocument],
      frame: Optional[QTextFrame],
  ) -> None:
    """
    Calls Qt's 'void QQuickTextNodeEngine::addFrameDecorations(QTextDocument
    *document, QTextFrame *frame)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextnodeengine.html#addFrameDecorations

    Parameters
    ----------

    document : Optional[QTextDocument]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    frame : Optional[QTextFrame]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickTextNodeEngine::addFrameDecorations(QTextDocument
    #      *document, QTextFrame *frame)
    self.uglySide.call(
        'ritual_ZN20QQuickTextNodeEngine19addFrameDecorationsEP13QTextDocum'
        'entP10QTextFrame',
        self._addressOf(document), self._addressOf(frame),
    )

  @overload(QRectF, QImage, float, SelectionState, QTextFrameFormat.Position)
  def addImage(
      self,
      rect: QRectF,
      image: QImage,
      ascent: float,
      selectionState: SelectionState,
      layoutPosition: QTextFrameFormat.Position,
  ) -> None:
    """
    Calls Qt's 'void QQuickTextNodeEngine::addImage(const QRectF &rect, const
    QImage &image, qreal ascent, SelectionState selectionState,
    QTextFrameFormat::Position layoutPosition)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextnodeengine.html#addImage

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    ascent : float
      Passed on as it is.

    selectionState : SelectionState
      Passed on as its number.

    layoutPosition : QTextFrameFormat.Position
      Passed on as its number.
    """
    #  void QQuickTextNodeEngine::addImage(const QRectF &rect, const QImage
    #      &image, qreal ascent, SelectionState selectionState,
    #      QTextFrameFormat::Position layoutPosition)
    self.uglySide.call(
        'ritual_ZN20QQuickTextNodeEngine8addImageERK6QRectFRK6QImagedNS_14S'
        'electionStateEN16QTextFrameFormat8PositionE',
        self._valueOf(rect), self._valueOf(image), ascent,
        selectionState.value, layoutPosition.value,
    )

  @overload(
      QTextBlock, QPointF, QTextCharFormat, SelectionState, QTextDocument,
      int,
  )
  @overload(
      QTextBlock, QPointF, QTextCharFormat, SelectionState, NoneType, int,
  )
  @overload(
      QTextBlock, QPointF, QTextCharFormat, SelectionState, QTextDocument,
      int, QTextFrameFormat.Position,
  )
  @overload(
      QTextBlock, QPointF, QTextCharFormat, SelectionState, NoneType, int,
      QTextFrameFormat.Position,
  )
  def addTextObject(
      self,
      block: QTextBlock,
      position: QPointF,
      format: QTextCharFormat,
      selectionState: SelectionState,
      textDocument: Optional[QTextDocument],
      pos: int,
      layoutPosition: QTextFrameFormat.Position = (
          QTextFrameFormat.Position.InFlow),
  ) -> None:
    """
    Calls Qt's 'void QQuickTextNodeEngine::addTextObject(const QTextBlock
    &block, const QPointF &position, const QTextCharFormat &format,
    SelectionState selectionState, QTextDocument *textDocument, int pos,
    QTextFrameFormat::Position layoutPosition)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextnodeengine.html#addTextObject

    Parameters
    ----------

    block : QTextBlock
      Passed on as a value: Qt reads the C++ QTextBlock, which stays Python's
      own.

    position : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    format : QTextCharFormat
      Passed on as a value: Qt reads the C++ QTextCharFormat, which stays
      Python's own.

    selectionState : SelectionState
      Passed on as its number.

    textDocument : Optional[QTextDocument]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pos : int
      Passed on as it is.

    layoutPosition : QTextFrameFormat.Position
      Passed on as its number. May be left out, as in Qt: it is then
      QTextFrameFormat.Position.InFlow.
    """
    #  void QQuickTextNodeEngine::addTextObject(const QTextBlock &block,
    #      const QPointF &position, const QTextCharFormat &format,
    #      SelectionState selectionState, QTextDocument *textDocument, int
    #      pos, QTextFrameFormat::Position layoutPosition)
    self.uglySide.call(
        'ritual_ZN20QQuickTextNodeEngine13addTextObjectERK10QTextBlockRK7QP'
        'ointFRK15QTextCharFormatNS_14SelectionStateEP13QTextDocumentiN16QT'
        'extFrameFormat8PositionE',
        self._valueOf(block), self._valueOf(position, 'QPointF'),
        self._valueOf(format), selectionState.value,
        self._addressOf(textDocument), pos, layoutPosition.value,
    )

  @overload(QGlyphRun)
  def addSelectedGlyphs(self, glyphRun: QGlyphRun) -> None:
    """
    Calls Qt's 'void QQuickTextNodeEngine::addSelectedGlyphs(const QGlyphRun
    &glyphRun)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextnodeengine.html#addSelectedGlyphs

    Parameters
    ----------

    glyphRun : QGlyphRun
      Passed on as a value: Qt reads the C++ QGlyphRun, which stays Python's
      own.
    """
    #  void QQuickTextNodeEngine::addSelectedGlyphs(const QGlyphRun
    #      &glyphRun)
    self.uglySide.call(
        'ritual_ZN20QQuickTextNodeEngine17addSelectedGlyphsERK9QGlyphRun',
        self._valueOf(glyphRun),
    )

  @overload(QGlyphRun)
  def addUnselectedGlyphs(self, glyphRun: QGlyphRun) -> None:
    """
    Calls Qt's 'void QQuickTextNodeEngine::addUnselectedGlyphs(const
    QGlyphRun &glyphRun)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextnodeengine.html#addUnselectedGlyphs

    Parameters
    ----------

    glyphRun : QGlyphRun
      Passed on as a value: Qt reads the C++ QGlyphRun, which stays Python's
      own.
    """
    #  void QQuickTextNodeEngine::addUnselectedGlyphs(const QGlyphRun
    #      &glyphRun)
    self.uglySide.call(
        'ritual_ZN20QQuickTextNodeEngine19addUnselectedGlyphsERK9QGlyphRun',
        self._valueOf(glyphRun),
    )

  @overload(
      int, int, QTextCharFormat.UnderlineStyle, QColor, QColor, QColor, int,
      int,
  )
  def addGlyphsInRange(
      self,
      rangeStart: int,
      rangeEnd: int,
      underlineStyle: QTextCharFormat.UnderlineStyle,
      color: QColor,
      backgroundColor: QColor,
      underlineColor: QColor,
      selectionStart: int,
      selectionEnd: int,
  ) -> None:
    """
    Calls Qt's 'void QQuickTextNodeEngine::addGlyphsInRange(int rangeStart,
    int rangeEnd, QTextCharFormat::UnderlineStyle underlineStyle, const
    QColor &color, const QColor &backgroundColor, const QColor
    &underlineColor, int selectionStart, int selectionEnd)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextnodeengine.html#addGlyphsInRange

    Parameters
    ----------

    rangeStart : int
      Passed on as it is.

    rangeEnd : int
      Passed on as it is.

    underlineStyle : QTextCharFormat.UnderlineStyle
      Passed on as its number.

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    backgroundColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    underlineColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    selectionStart : int
      Passed on as it is.

    selectionEnd : int
      Passed on as it is.
    """
    #  void QQuickTextNodeEngine::addGlyphsInRange(int rangeStart, int
    #      rangeEnd, QTextCharFormat::UnderlineStyle underlineStyle, const
    #      QColor &color, const QColor &backgroundColor, const QColor
    #      &underlineColor, int selectionStart, int selectionEnd)
    self.uglySide.call(
        'ritual_ZN20QQuickTextNodeEngine16addGlyphsInRangeEiiN15QTextCharFo'
        'rmat14UnderlineStyleERK6QColorS4_S4_ii',
        rangeStart, rangeEnd, underlineStyle.value, self._valueOf(color),
        self._valueOf(backgroundColor), self._valueOf(underlineColor),
        selectionStart, selectionEnd,
    )

  def processCurrentLine(self) -> None:
    """
    Calls Qt's 'void QQuickTextNodeEngine::processCurrentLine()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextnodeengine.html#processCurrentLine
    """
    #  void QQuickTextNodeEngine::processCurrentLine()
    self.uglySide.call(
        'ritual_ZN20QQuickTextNodeEngine18processCurrentLineEv',
    )

  @overload(QTextLayout, int)
  @overload(QTextLayout, NoneType)
  @overload(NoneType, int)
  @overload(NoneType, NoneType)
  def mergeFormats(
      self,
      textLayout: Optional[QTextLayout],
      mergedFormats: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QQuickTextNodeEngine::mergeFormats(QTextLayout
    *textLayout, QVarLengthArray<QTextLayout::FormatRange> *mergedFormats)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextnodeengine.html#mergeFormats

    Parameters
    ----------

    textLayout : Optional[QTextLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mergedFormats : Optional[int]
      The address of a 'QVarLengthArray<QTextLayout::FormatRange>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QQuickTextNodeEngine::mergeFormats(QTextLayout *textLayout,
    #      QVarLengthArray<QTextLayout::FormatRange> *mergedFormats)
    self.uglySide.call(
        'ritual_ZN20QQuickTextNodeEngine12mergeFormatsEP11QTextLayoutP15QVa'
        'rLengthArrayINS0_11FormatRangeELx256EE',
        self._addressOf(textLayout), mergedFormats,
    )

  @staticmethod
  def addGlyphsForRanges(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextNodeEngine::addGlyphsForRanges(const
    QVarLengthArray<QTextLayout::FormatRange> &ranges, int start, int end,
    int selectionStart, int selectionEnd)': names
    'QVarLengthArray<QTextLayout::FormatRange>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQuickTextNodeEngine.addGlyphsForRanges' has no cute function "
        "yet. Qt's 'void QQuickTextNodeEngine::addGlyphsForRanges(const "
        "QVarLengthArray<QTextLayout::FormatRange> &ranges, int start, int "
        "end, int selectionStart, int selectionEnd)': names "
        "'QVarLengthArray<QTextLayout::FormatRange>', which has no cute "
        "class yet.")

  @staticmethod
  def addText(*__, **_) -> Never:
    """
    Qt's 'int QQuickTextNodeEngine::addText(const QTextBlock &block, const
    QTextCharFormat &charFormat, const QColor &textColor, const
    QVarLengthArray<QTextLayout::FormatRange> &colorChanges, int textPos, int
    fragmentEnd, int selectionStart, int selectionEnd)': names
    'QVarLengthArray<QTextLayout::FormatRange>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQuickTextNodeEngine.addText' has no cute function yet. Qt's 'int "
        "QQuickTextNodeEngine::addText(const QTextBlock &block, const "
        "QTextCharFormat &charFormat, const QColor &textColor, const "
        "QVarLengthArray<QTextLayout::FormatRange> &colorChanges, int "
        "textPos, int fragmentEnd, int selectionStart, int selectionEnd)': "
        "names 'QVarLengthArray<QTextLayout::FormatRange>', which has no "
        "cute class yet.")

  @staticmethod
  def addTextDecorations(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextNodeEngine::addTextDecorations(QSpan<const
    TextDecoration> textDecorations, qreal offset, qreal thickness)': takes a
    type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QQuickTextNodeEngine.addTextDecorations' has no cute function "
        "yet. Qt's 'void "
        "QQuickTextNodeEngine::addTextDecorations(QSpan<const "
        "TextDecoration> textDecorations, qreal offset, qreal thickness)': "
        "takes a type Python has no way to hand over yet.")

  @staticmethod
  def addToSceneGraph(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextNodeEngine::addToSceneGraph(QSGInternalTextNode
    *parent, QSGInternalTextNode::RecycleBin *recycleBin,
    QQuickText::TextStyle style, const QColor &styleColor)': leans on
    'QQuickTextNodeEngine::mergeProcessedNodes(
    QVarLengthArray<QQuickTextNodeEngine::BinaryTreeNode*, 8ll>*,
    QVarLengthArray<QQuickTextNodeEngine::BinaryTreeNode*, 8ll>*)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTextNodeEngine.addToSceneGraph' has no cute function yet. "
        "Qt's 'void "
        "QQuickTextNodeEngine::addToSceneGraph(QSGInternalTextNode *parent, "
        "QSGInternalTextNode::RecycleBin *recycleBin, QQuickText::TextStyle "
        "style, const QColor &styleColor)': leans on "
        "'QQuickTextNodeEngine::mergeProcessedNodes(QVarLengthArray<QQuickTe"
        "xtNodeEngine::BinaryTreeNode*, 8ll>*, "
        "QVarLengthArray<QQuickTextNodeEngine::BinaryTreeNode*, 8ll>*)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def mergeProcessedNodes(*__, **_) -> Never:
    """
    Qt's 'void
    QQuickTextNodeEngine::mergeProcessedNodes(QVarLengthArray<BinaryTreeNode
    *, 8> *regularNodes, QVarLengthArray<BinaryTreeNode *, 8> *imageNodes)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: static assertion failed due to requirement
    'QtPrivate::type_dependent_false<QQuickTextNodeEngine::
    BinaryTreeNodeKey>()': The key type must have a qHash overload or a
    std::hash specialization.
    """
    raise NotImplementedError(
        "'QQuickTextNodeEngine.mergeProcessedNodes' has no cute function "
        "yet. Qt's 'void "
        "QQuickTextNodeEngine::mergeProcessedNodes(QVarLengthArray<BinaryTre"
        "eNode *, 8> *regularNodes, QVarLengthArray<BinaryTreeNode *, 8> "
        "*imageNodes)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: static assertion "
        "failed due to requirement "
        "'QtPrivate::type_dependent_false<QQuickTextNodeEngine::BinaryTreeNo"
        "deKey>()': The key type must have a qHash overload or a std::hash "
        "specialization.")
