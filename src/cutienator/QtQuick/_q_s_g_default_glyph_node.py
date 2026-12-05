"""
QSGDefaultGlyphNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgdefaultglyphnode_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGDefaultGlyphNode to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QQuickText, QSGGlyphNode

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


class QSGDefaultGlyphNode(QSGGlyphNode):
  """
  The cute side of Qt's QSGDefaultGlyphNode: a plain Python object standing
  in front of one C++ QSGDefaultGlyphNode.

  It is built on the cute 'QSGGlyphNode', as Qt's QSGDefaultGlyphNode is
  built on Qt's QSGGlyphNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGDefaultGlyphNode that has a ritual and that
  Python can call so far, 11 names in all: 'setGlyphs', 'setColor',
  'setStyle', 'setStyleColor', 'baseLine', 'update', 'preprocess',
  'setPreferredAntialiasingMode', 'recycle', 'cleanup', 'setGlyphNodeType'.
  None can be made from Python: one comes out of a function of another class
  that gives one back. The data members of Qt's QSGDefaultGlyphNode that
  Python can read are attributes, 12 in all: 'm_context', 'm_glyphNodeType',
  'm_nodesToDelete', 'm_dirtyGeometry', 'm_recycled',
  'm_preferredAntialiasingMode', 'm_glyphs', 'm_position', 'm_color',
  'm_style', 'm_styleColor', 'm_baseLine'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGDefaultGlyphNode::~QSGDefaultGlyphNode()': the destructor:
    Python never removes a C++ QSGDefaultGlyphNode.

  What has no ritual
  ------------------

  2 of the 14 functions Qt declares: 2 leans on 'QSGTextMaskMaterial.

  What to expect
  --------------

  - The C++ QSGDefaultGlyphNode is created at the first use, not by
    'QSGDefaultGlyphNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGDefaultGlyphNode.
  - Each name of Qt's QSGDefaultGlyphNode that has no cute function yet,
    '__init__', 'updateGeometry', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QSGDefaultGlyphNode, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class DefaultGlyphNodeType(CuteNum):
    """
    The enum 'QSGDefaultGlyphNode::DefaultGlyphNodeType' of Qt, with the 2
    names Qt gives in it.
    """

    RootGlyphNode = Kee[int](0)
    SubGlyphNode = Kee[int](1)

  #  The classes Qt writes inside QSGDefaultGlyphNode, each a class in here
  #  as in C++.

  class GlyphInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGDefaultGlyphNode::GlyphInfo: a plain Python
    object standing in front of one C++ QSGDefaultGlyphNode::GlyphInfo.

    C++ hands a QSGDefaultGlyphNode::GlyphInfo around as a copy, so every C++
    QSGDefaultGlyphNode::GlyphInfo behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QSGDefaultGlyphNode::GlyphInfo yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSGDefaultGlyphNode::GlyphInfo that Python can read are attributes, 2 in
    all: 'indexes', 'positions'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGDefaultGlyphNode::GlyphInfo::~GlyphInfo()': the destructor:
      Python removes its C++ QSGDefaultGlyphNode::GlyphInfo by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QSGDefaultGlyphNode::GlyphInfo is created at the first use, not
      by 'QSGDefaultGlyphNode::GlyphInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGDefaultGlyphNode::GlyphInfo back gives a copy
      the ritual made for Python, in a new cute
      QSGDefaultGlyphNode::GlyphInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGDefaultGlyphNode::GlyphInfo'

    #  Qt's '~QSGDefaultGlyphNode::GlyphInfo()'. Naming it makes this a value
    #  class: Python owns every C++ QSGDefaultGlyphNode::GlyphInfo behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QSGDefaultGlyphNode9GlyphInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGDefaultGlyphNode::GlyphInfo, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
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
      QSGDefaultGlyphNode::GlyphInfo::indexes' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QSGDefaultGlyphNode::GlyphInfo. It keeps this object alive while it is
      held.
      """
      #  reads the data member QList<quint32>
      #      QSGDefaultGlyphNode::GlyphInfo::indexes
      address = self.uglySide.call(
          'ritual_get_19QSGDefaultGlyphNode9GlyphInfo7indexes',
      )
      return QList['quint32']._cuteInside(address, self)

    @positions.GET
    def _getPositions(self) -> QList[QPointF]:
      """
      Reads Qt's data member 'QList<QPointF>
      QSGDefaultGlyphNode::GlyphInfo::positions' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSGDefaultGlyphNode::GlyphInfo. It keeps this object alive while it is
      held.
      """
      #  reads the data member QList<QPointF>
      #      QSGDefaultGlyphNode::GlyphInfo::positions
      address = self.uglySide.call(
          'ritual_get_19QSGDefaultGlyphNode9GlyphInfo9positions',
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
      QSGDefaultGlyphNode::GlyphInfo::indexes'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList['quint32'](value)
      if not isinstance(value, QList['quint32']):
        raise TypeException('indexes', value, QList['quint32'])
      #  writes the data member QList<quint32>
      #      QSGDefaultGlyphNode::GlyphInfo::indexes
      self.uglySide.call(
          'ritual_set_19QSGDefaultGlyphNode9GlyphInfo7indexes',
          self._valueOf(value),
      )

    @positions.SET
    def _setPositions(self, value: QList[QPointF]) -> None:
      """
      Writes Qt's data member 'QList<QPointF>
      QSGDefaultGlyphNode::GlyphInfo::positions'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPointF
      if isinstance(value, (list, tuple)):
        value = QList[QPointF](value)
      if not isinstance(value, QList[QPointF]):
        raise TypeException('positions', value, QList[QPointF])
      #  writes the data member QList<QPointF>
      #      QSGDefaultGlyphNode::GlyphInfo::positions
      self.uglySide.call(
          'ritual_set_19QSGDefaultGlyphNode9GlyphInfo9positions',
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
      Gives a new QSGDefaultGlyphNode::GlyphInfo made by Qt's copy
      constructor: a C++ QSGDefaultGlyphNode::GlyphInfo of its own, which
      Python owns, holding what this one holds.
      """
      return QSGDefaultGlyphNode.GlyphInfo(self)

    def __deepcopy__(self, memo: dict) -> GlyphInfo:
      """As '__copy__': C++ copies a QSGDefaultGlyphNode::GlyphInfo whole."""
      return QSGDefaultGlyphNode.GlyphInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGDefaultGlyphNode::GlyphInfo::GlyphInfo()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgdefaultglyphnode-glyphinfo.html#GlyphInfo
      """
      #  QSGDefaultGlyphNode::GlyphInfo::GlyphInfo()
      self._noteCreation(
          QSGDefaultGlyphNode.GlyphInfo, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN19QSGDefaultGlyphNode9GlyphInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSGDefaultGlyphNode.GlyphInfo) -> None:
      """
      Notes what was given, for Qt's
      'QSGDefaultGlyphNode::GlyphInfo::GlyphInfo(const
      QSGDefaultGlyphNode::GlyphInfo &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgdefaultglyphnode-glyphinfo.html#GlyphInfo

      Parameters
      ----------

      other : QSGDefaultGlyphNode.GlyphInfo
        Passed on as a value: Qt reads the C++
        QSGDefaultGlyphNode::GlyphInfo, which stays Python's own.
      """
      #  QSGDefaultGlyphNode::GlyphInfo::GlyphInfo(const
      #      QSGDefaultGlyphNode::GlyphInfo &other)
      self._noteCreation(
          QSGDefaultGlyphNode.GlyphInfo, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN19QSGDefaultGlyphNode9GlyphInfoC1ERKS0_',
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
  __qt_class__ = 'QSGDefaultGlyphNode'

  #  A C++ QSGDefaultGlyphNode Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGDefaultGlyphNode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGDefaultGlyphNode, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_context = Field()
  m_glyphNodeType = Field()
  m_nodesToDelete = Field()
  m_dirtyGeometry = Field()
  m_recycled = Field()
  m_preferredAntialiasingMode = Field()
  m_glyphs = Field()
  m_position = Field()
  m_color = Field()
  m_style = Field()
  m_styleColor = Field()
  m_baseLine = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_context.GET
  def _getM_context(self) -> Optional[QSGRenderContext]:
    """
    Reads Qt's data member 'QSGRenderContext *
    QSGDefaultGlyphNode::m_context'.
    """
    #  reads the data member QSGRenderContext *
    #      QSGDefaultGlyphNode::m_context
    address = self.uglySide.call(
        'ritual_get_19QSGDefaultGlyphNode9m_context',
    )
    from . import QSGRenderContext
    return QSGRenderContext._cuteAt(address)

  @m_glyphNodeType.GET
  def _getM_glyphNodeType(self) -> DefaultGlyphNodeType:
    """
    Reads Qt's data member 'QSGDefaultGlyphNode::DefaultGlyphNodeType
    QSGDefaultGlyphNode::m_glyphNodeType'.
    """
    #  reads the data member DefaultGlyphNodeType
    #      QSGDefaultGlyphNode::m_glyphNodeType
    return QSGDefaultGlyphNode.DefaultGlyphNodeType(self.uglySide.call(
        'ritual_get_19QSGDefaultGlyphNode15m_glyphNodeType',
    ))

  @m_nodesToDelete.GET
  def _getM_nodesToDelete(self) -> QList[QSGNode]:
    """
    Reads Qt's data member 'QList<QSGNode *>
    QSGDefaultGlyphNode::m_nodesToDelete' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSGDefaultGlyphNode. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QSGNode *>
    #      QSGDefaultGlyphNode::m_nodesToDelete
    address = self.uglySide.call(
        'ritual_get_19QSGDefaultGlyphNode15m_nodesToDelete',
    )
    return QList[QSGNode]._cuteInside(address, self)

  @m_dirtyGeometry.GET
  def _getM_dirtyGeometry(self) -> int:
    """
    Reads Qt's data member 'uint QSGDefaultGlyphNode::m_dirtyGeometry'.
    """
    #  reads the data member uint QSGDefaultGlyphNode::m_dirtyGeometry
    return self.uglySide.call(
        'ritual_get_19QSGDefaultGlyphNode15m_dirtyGeometry',
    )

  @m_recycled.GET
  def _getM_recycled(self) -> int:
    """
    Reads Qt's data member 'uint QSGDefaultGlyphNode::m_recycled'.
    """
    #  reads the data member uint QSGDefaultGlyphNode::m_recycled
    return self.uglySide.call('ritual_get_19QSGDefaultGlyphNode10m_recycled')

  @m_preferredAntialiasingMode.GET
  def _getM_preferredAntialiasingMode(self) -> QSGGlyphNode.AntialiasingMode:
    """
    Reads Qt's data member 'QSGGlyphNode::AntialiasingMode
    QSGDefaultGlyphNode::m_preferredAntialiasingMode'.
    """
    #  reads the data member AntialiasingMode
    #      QSGDefaultGlyphNode::m_preferredAntialiasingMode
    return QSGGlyphNode.AntialiasingMode(self.uglySide.call(
        'ritual_get_19QSGDefaultGlyphNode27m_preferredAntialiasingMode',
    ))

  @m_glyphs.GET
  def _getM_glyphs(self) -> QGlyphRun:
    """
    Reads Qt's data member 'QGlyphRun QSGDefaultGlyphNode::m_glyphs' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGDefaultGlyphNode. It keeps this object alive
    while it is held.
    """
    #  reads the data member QGlyphRun QSGDefaultGlyphNode::m_glyphs
    address = self.uglySide.call('ritual_get_19QSGDefaultGlyphNode8m_glyphs')
    from ..QtGui import QGlyphRun
    return QGlyphRun._cuteInside(address, self)

  @m_position.GET
  def _getM_position(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QSGDefaultGlyphNode::m_position' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGDefaultGlyphNode. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QSGDefaultGlyphNode::m_position
    address = self.uglySide.call(
        'ritual_get_19QSGDefaultGlyphNode10m_position',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_color.GET
  def _getM_color(self) -> QColor:
    """
    Reads Qt's data member 'QColor QSGDefaultGlyphNode::m_color' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSGDefaultGlyphNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor QSGDefaultGlyphNode::m_color
    address = self.uglySide.call('ritual_get_19QSGDefaultGlyphNode7m_color')
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_style.GET
  def _getM_style(self) -> QQuickText.TextStyle:
    """
    Reads Qt's data member 'QQuickText::TextStyle
    QSGDefaultGlyphNode::m_style'.
    """
    #  reads the data member QQuickText::TextStyle
    #      QSGDefaultGlyphNode::m_style
    return QQuickText.TextStyle(self.uglySide.call(
        'ritual_get_19QSGDefaultGlyphNode7m_style',
    ))

  @m_styleColor.GET
  def _getM_styleColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QSGDefaultGlyphNode::m_styleColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGDefaultGlyphNode. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QSGDefaultGlyphNode::m_styleColor
    address = self.uglySide.call(
        'ritual_get_19QSGDefaultGlyphNode12m_styleColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_baseLine.GET
  def _getM_baseLine(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QSGDefaultGlyphNode::m_baseLine' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGDefaultGlyphNode. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QSGDefaultGlyphNode::m_baseLine
    address = self.uglySide.call(
        'ritual_get_19QSGDefaultGlyphNode10m_baseLine',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  def baseLine(self) -> QPointF:
    """
    Calls Qt's 'QPointF QSGDefaultGlyphNode::baseLine() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgdefaultglyphnode.html#baseLine

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QSGDefaultGlyphNode::baseLine() const
    ritual = 'ritual_ZNK19QSGDefaultGlyphNode8baseLineEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QSGDefaultGlyphNode8baseLineEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_context.SET
  def _setM_context(self, value: QSGRenderContext) -> None:
    """
    Writes Qt's data member 'QSGRenderContext *
    QSGDefaultGlyphNode::m_context'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSGRenderContext
    if not isinstance(value, (QSGRenderContext, NoneType)):
      raise TypeException('m_context', value, QSGRenderContext, NoneType)
    #  writes the data member QSGRenderContext *
    #      QSGDefaultGlyphNode::m_context
    self.uglySide.call(
        'ritual_set_19QSGDefaultGlyphNode9m_context', self._addressOf(value),
    )

  @m_glyphNodeType.SET
  def _setM_glyphNodeType(self, value: DefaultGlyphNodeType) -> None:
    """
    Writes Qt's data member 'QSGDefaultGlyphNode::DefaultGlyphNodeType
    QSGDefaultGlyphNode::m_glyphNodeType'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSGDefaultGlyphNode.DefaultGlyphNodeType):
      raise TypeException(
          'm_glyphNodeType', value, QSGDefaultGlyphNode.DefaultGlyphNodeType)
    #  writes the data member DefaultGlyphNodeType
    #      QSGDefaultGlyphNode::m_glyphNodeType
    self.uglySide.call(
        'ritual_set_19QSGDefaultGlyphNode15m_glyphNodeType', value.value,
    )

  @m_nodesToDelete.SET
  def _setM_nodesToDelete(self, value: QList[QSGNode]) -> None:
    """
    Writes Qt's data member 'QList<QSGNode *>
    QSGDefaultGlyphNode::m_nodesToDelete'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSGNode](value)
    if not isinstance(value, QList[QSGNode]):
      raise TypeException('m_nodesToDelete', value, QList[QSGNode])
    #  writes the data member QList<QSGNode *>
    #      QSGDefaultGlyphNode::m_nodesToDelete
    self.uglySide.call(
        'ritual_set_19QSGDefaultGlyphNode15m_nodesToDelete',
        self._valueOf(value),
    )

  @m_dirtyGeometry.SET
  def _setM_dirtyGeometry(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGDefaultGlyphNode::m_dirtyGeometry'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_dirtyGeometry', value, int)
    #  writes the data member uint QSGDefaultGlyphNode::m_dirtyGeometry
    self.uglySide.call(
        'ritual_set_19QSGDefaultGlyphNode15m_dirtyGeometry', value,
    )

  @m_recycled.SET
  def _setM_recycled(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGDefaultGlyphNode::m_recycled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_recycled', value, int)
    #  writes the data member uint QSGDefaultGlyphNode::m_recycled
    self.uglySide.call('ritual_set_19QSGDefaultGlyphNode10m_recycled', value)

  @m_preferredAntialiasingMode.SET
  def _setM_preferredAntialiasingMode(
      self,
      value: QSGGlyphNode.AntialiasingMode,
  ) -> None:
    """
    Writes Qt's data member 'QSGGlyphNode::AntialiasingMode
    QSGDefaultGlyphNode::m_preferredAntialiasingMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSGGlyphNode.AntialiasingMode):
      raise TypeException(
          'm_preferredAntialiasingMode', value, QSGGlyphNode.AntialiasingMode)
    #  writes the data member AntialiasingMode
    #      QSGDefaultGlyphNode::m_preferredAntialiasingMode
    self.uglySide.call(
        'ritual_set_19QSGDefaultGlyphNode27m_preferredAntialiasingMode',
        value.value,
    )

  @m_glyphs.SET
  def _setM_glyphs(self, value: QGlyphRun) -> None:
    """
    Writes Qt's data member 'QGlyphRun QSGDefaultGlyphNode::m_glyphs'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QGlyphRun
    if not isinstance(value, QGlyphRun):
      raise TypeException('m_glyphs', value, QGlyphRun)
    #  writes the data member QGlyphRun QSGDefaultGlyphNode::m_glyphs
    self.uglySide.call(
        'ritual_set_19QSGDefaultGlyphNode8m_glyphs', self._valueOf(value),
    )

  @m_position.SET
  def _setM_position(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QSGDefaultGlyphNode::m_position'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_position', value, QPointF)
    #  writes the data member QPointF QSGDefaultGlyphNode::m_position
    self.uglySide.call(
        'ritual_set_19QSGDefaultGlyphNode10m_position',
        self._valueOf(value, 'QPointF'),
    )

  @m_color.SET
  def _setM_color(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QSGDefaultGlyphNode::m_color'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_color', value, QColor)
    #  writes the data member QColor QSGDefaultGlyphNode::m_color
    self.uglySide.call(
        'ritual_set_19QSGDefaultGlyphNode7m_color', self._valueOf(value),
    )

  @m_style.SET
  def _setM_style(self, value: QQuickText.TextStyle) -> None:
    """
    Writes Qt's data member 'QQuickText::TextStyle
    QSGDefaultGlyphNode::m_style'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickText.TextStyle):
      raise TypeException('m_style', value, QQuickText.TextStyle)
    #  writes the data member QQuickText::TextStyle
    #      QSGDefaultGlyphNode::m_style
    self.uglySide.call(
        'ritual_set_19QSGDefaultGlyphNode7m_style', value.value,
    )

  @m_styleColor.SET
  def _setM_styleColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QSGDefaultGlyphNode::m_styleColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_styleColor', value, QColor)
    #  writes the data member QColor QSGDefaultGlyphNode::m_styleColor
    self.uglySide.call(
        'ritual_set_19QSGDefaultGlyphNode12m_styleColor',
        self._valueOf(value),
    )

  @m_baseLine.SET
  def _setM_baseLine(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QSGDefaultGlyphNode::m_baseLine'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_baseLine', value, QPointF)
    #  writes the data member QPointF QSGDefaultGlyphNode::m_baseLine
    self.uglySide.call(
        'ritual_set_19QSGDefaultGlyphNode10m_baseLine',
        self._valueOf(value, 'QPointF'),
    )

  @overload(QPointF, QGlyphRun)
  def setGlyphs(self, position: QPointF, glyphs: QGlyphRun) -> None:
    """
    Calls Qt's 'void QSGDefaultGlyphNode::setGlyphs(const QPointF &position,
    const QGlyphRun &glyphs)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgdefaultglyphnode.html#setGlyphs

    Parameters
    ----------

    position : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    glyphs : QGlyphRun
      Passed on as a value: Qt reads the C++ QGlyphRun, which stays Python's
      own.
    """
    #  void QSGDefaultGlyphNode::setGlyphs(const QPointF &position, const
    #      QGlyphRun &glyphs)
    ritual = (
        'ritual_ZN19QSGDefaultGlyphNode9setGlyphsERK7QPointFRK9QGlyphRun')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QSGDefaultGlyphNode9setGlyphsERK7QPointFRK9QGlyph'
          'Run')
    self.uglySide.call(
        ritual, self._valueOf(position, 'QPointF'), self._valueOf(glyphs),
    )

  @overload(QColor)
  def setColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QSGDefaultGlyphNode::setColor(const QColor &color)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgdefaultglyphnode.html#setColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QSGDefaultGlyphNode::setColor(const QColor &color)
    ritual = 'ritual_ZN19QSGDefaultGlyphNode8setColorERK6QColor'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QSGDefaultGlyphNode8setColorERK6QColor'
    self.uglySide.call(ritual, self._valueOf(color))

  @overload(QQuickText.TextStyle)
  def setStyle(self, style: QQuickText.TextStyle) -> None:
    """
    Calls Qt's 'void QSGDefaultGlyphNode::setStyle(QQuickText::TextStyle
    a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgdefaultglyphnode.html#setStyle

    Parameters
    ----------

    style : QQuickText.TextStyle
      Passed on as its number.
    """
    #  void QSGDefaultGlyphNode::setStyle(QQuickText::TextStyle a0)
    ritual = (
        'ritual_ZN19QSGDefaultGlyphNode8setStyleEN10QQuickText9TextStyleE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QSGDefaultGlyphNode8setStyleEN10QQuickText9TextSt'
          'yleE')
    self.uglySide.call(ritual, style.value)

  @overload(QColor)
  def setStyleColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QSGDefaultGlyphNode::setStyleColor(const QColor &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultglyphnode.html#setStyleColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QSGDefaultGlyphNode::setStyleColor(const QColor &a0)
    ritual = 'ritual_ZN19QSGDefaultGlyphNode13setStyleColorERK6QColor'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QSGDefaultGlyphNode13setStyleColorERK6QColor'
    self.uglySide.call(ritual, self._valueOf(color))

  @overload(QSGGlyphNode.AntialiasingMode)
  def setPreferredAntialiasingMode(
      self,
      mode: QSGGlyphNode.AntialiasingMode,
  ) -> None:
    """
    Calls Qt's 'void
    QSGDefaultGlyphNode::setPreferredAntialiasingMode(AntialiasingMode a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultglyphnode.html

    Parameters
    ----------

    mode : QSGGlyphNode.AntialiasingMode
      Passed on as its number.
    """
    #  void
    #      QSGDefaultGlyphNode::setPreferredAntialiasingMode(AntialiasingMode
    #      a0)
    ritual = (
        'ritual_ZN19QSGDefaultGlyphNode28setPreferredAntialiasingModeEN12QS'
        'GGlyphNode16AntialiasingModeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QSGDefaultGlyphNode28setPreferredAntialiasingMode'
          'EN12QSGGlyphNode16AntialiasingModeE')
    self.uglySide.call(ritual, mode.value)

  @overload(DefaultGlyphNodeType)
  def setGlyphNodeType(self, type: DefaultGlyphNodeType) -> None:
    """
    Calls Qt's 'void
    QSGDefaultGlyphNode::setGlyphNodeType(DefaultGlyphNodeType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultglyphnode.html#setGlyphNodeType

    Parameters
    ----------

    type : DefaultGlyphNodeType
      Passed on as its number.
    """
    #  void QSGDefaultGlyphNode::setGlyphNodeType(DefaultGlyphNodeType type)
    self.uglySide.call(
        'ritual_ZN19QSGDefaultGlyphNode16setGlyphNodeTypeENS_20DefaultGlyph'
        'NodeTypeE',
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
    Qt's 'QSGDefaultGlyphNode::QSGDefaultGlyphNode(QSGRenderContext
    *context)': leans on
    'QSGTextMaskMaterial::createShader(QSGRendererInterface::RenderMode)
    const', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSGDefaultGlyphNode.__init__' has no cute function yet. Qt's "
        "'QSGDefaultGlyphNode::QSGDefaultGlyphNode(QSGRenderContext "
        "*context)': leans on "
        "'QSGTextMaskMaterial::createShader(QSGRendererInterface::RenderMode"
        ") const', which Qt's source does not mark for use from outside Qt "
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
    Calls Qt's 'void QSGDefaultGlyphNode::update()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgdefaultglyphnode.html#update
    """
    #  void QSGDefaultGlyphNode::update()
    self.uglySide.call('ritual_ZN19QSGDefaultGlyphNode6updateEv')

  def preprocess(self) -> None:
    """
    Calls Qt's 'void QSGDefaultGlyphNode::preprocess()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultglyphnode.html#preprocess
    """
    #  void QSGDefaultGlyphNode::preprocess()
    self.uglySide.call('ritual_ZN19QSGDefaultGlyphNode10preprocessEv')

  def recycle(self) -> None:
    """
    Calls Qt's 'void QSGDefaultGlyphNode::recycle()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgdefaultglyphnode.html#recycle
    """
    #  void QSGDefaultGlyphNode::recycle()
    ritual = 'ritual_ZN19QSGDefaultGlyphNode7recycleEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QSGDefaultGlyphNode7recycleEv'
    self.uglySide.call(ritual)

  def cleanup(self) -> None:
    """
    Calls Qt's 'void QSGDefaultGlyphNode::cleanup()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgdefaultglyphnode.html#cleanup
    """
    #  void QSGDefaultGlyphNode::cleanup()
    self.uglySide.call('ritual_ZN19QSGDefaultGlyphNode7cleanupEv')

  @staticmethod
  def updateGeometry(*__, **_) -> Never:
    """
    Qt's 'void QSGDefaultGlyphNode::updateGeometry()': leans on
    'QSGTextMaskMaterial::createShader(QSGRendererInterface::RenderMode)
    const', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSGDefaultGlyphNode.updateGeometry' has no cute function yet. "
        "Qt's 'void QSGDefaultGlyphNode::updateGeometry()': leans on "
        "'QSGTextMaskMaterial::createShader(QSGRendererInterface::RenderMode"
        ") const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")
