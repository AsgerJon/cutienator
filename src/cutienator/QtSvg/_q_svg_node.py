"""
QSvgNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgnode_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QSvgNode to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList, QStringList
from . import QSvgStyleProperty

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QLatin1String, QRect, QRectF
  from ..QtGui import QImage, QPainter, QPainterPath
  from . import QSvgDocument, QSvgExtraStates, QSvgStaticStyle
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QImage = WAIT['QImage']
  QPainter = WAIT['QPainter']
  QPainterPath = WAIT['QPainterPath']
  QRect = WAIT['QRect']
  QRectF = WAIT['QRectF']
  QSvgDocument = WAIT['QSvgDocument']
  QSvgExtraStates = WAIT['QSvgExtraStates']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgNode(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSvgNode: a plain Python object standing in front of
  one C++ QSvgNode.

  What exists
  -----------

  Every function of Qt's QSvgNode that has a ritual and that Python can call
  so far, 66 names in all: 'draw', 'separateFillStroke', 'drawCommand',
  'fillThenStroke', 'drawIntoBuffer', 'applyMaskToBuffer', 'drawWithMask',
  'applyBufferToCanvas', 'parent', 'isDescendantOf', 'applyStyle',
  'applyStyleRecursive', 'revertStyle', 'revertStyleRecursive',
  'applyAnimatedStyle', 'revertAnimatedStyle', 'styleProperty', 'document',
  'type', 'typeName', 'internalFastBounds', 'internalBounds', 'bounds',
  'decoratedInternalBounds', 'decoratedBounds', 'setRequiredFeatures',
  'requiredFeatures', 'setRequiredExtensions', 'requiredExtensions',
  'setRequiredLanguages', 'requiredLanguages', 'setRequiredFormats',
  'requiredFormats', 'setRequiredFonts', 'requiredFonts', 'setVisible',
  'isVisible', 'setDisplayMode', 'displayMode', 'nodeId', 'setNodeId',
  'xmlClass', 'setXmlClass', 'maskId', 'setMaskId', 'hasMask', 'filterId',
  'setFilterId', 'hasFilter', 'markerStartId', 'setMarkerStartId',
  'hasMarkerStart', 'markerMidId', 'setMarkerMidId', 'hasMarkerMid',
  'markerEndId', 'setMarkerEndId', 'hasMarkerEnd', 'hasAnyMarker',
  'requiresGroupRendering', 'shouldDrawNode', 'style', 'filterRegion',
  'strokeWidth', 'initPainter', 'boundsOnStroke'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QSvgNode that Python can
  read are attributes, 17 in all: 'm_animatedStyle', 'm_parent',
  'm_requiredFeatures', 'm_requiredExtensions', 'm_requiredLanguages',
  'm_requiredFormats', 'm_requiredFonts', 'm_id', 'm_class', 'm_maskId',
  'm_filterId', 'm_markerStartId', 'm_markerMidId', 'm_markerEndId',
  'm_cachedBounds', 'm_displayMode', 'm_visible'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgNode::~QSvgNode()': the destructor: Python never removes a C++
    QSvgNode.

  What has no ritual
  ------------------

  3 of the 72 functions Qt declares: 2 forbidden; 1 the compiler refuses its
  ritual as it would be written here.

  What to expect
  --------------

  - The C++ QSvgNode is created at the first use, not by 'QSvgNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSvgNode.
  - Each name of Qt's QSvgNode that has no cute function yet,
    'appendStyleProperty', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QSvgNode, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class BoundsMode(CuteNum):
    """
    The enum 'QSvgNode::BoundsMode' of Qt, with the 2 names Qt gives in it.
    """

    Simplistic = Kee[int](0)
    IncludeMiterLimit = Kee[int](1)

  class DisplayMode(CuteNum):
    """
    The enum 'QSvgNode::DisplayMode' of Qt, with the 18 names Qt gives in it.
    """

    InlineMode = Kee[int](0)
    BlockMode = Kee[int](1)
    ListItemMode = Kee[int](2)
    RunInMode = Kee[int](3)
    CompactMode = Kee[int](4)
    MarkerMode = Kee[int](5)
    TableMode = Kee[int](6)
    InlineTableMode = Kee[int](7)
    TableRowGroupMode = Kee[int](8)
    TableHeaderGroupMode = Kee[int](9)
    TableFooterGroupMode = Kee[int](10)
    TableRowMode = Kee[int](11)
    TableColumnGroupMode = Kee[int](12)
    TableColumnMode = Kee[int](13)
    TableCellMode = Kee[int](14)
    TableCaptionMode = Kee[int](15)
    NoneMode = Kee[int](16)
    InheritMode = Kee[int](17)

  class Type(CuteNum):
    """The enum 'QSvgNode::Type' of Qt, with the 34 names Qt gives in it."""

    Doc = Kee[int](0)
    Group = Kee[int](1)
    Defs = Kee[int](2)
    Switch = Kee[int](3)
    AnimateColor = Kee[int](4)
    AnimateTransform = Kee[int](5)
    Circle = Kee[int](6)
    Ellipse = Kee[int](7)
    Image = Kee[int](8)
    Line = Kee[int](9)
    Path = Kee[int](10)
    Polygon = Kee[int](11)
    Polyline = Kee[int](12)
    Rect = Kee[int](13)
    Text = Kee[int](14)
    Textarea = Kee[int](15)
    Tspan = Kee[int](16)
    Use = Kee[int](17)
    Video = Kee[int](18)
    Mask = Kee[int](19)
    Symbol = Kee[int](20)
    Marker = Kee[int](21)
    Pattern = Kee[int](22)
    Filter = Kee[int](23)
    FeMerge = Kee[int](24)
    FeMergenode = Kee[int](25)
    FeColormatrix = Kee[int](26)
    FeGaussianblur = Kee[int](27)
    FeOffset = Kee[int](28)
    FeComposite = Kee[int](29)
    FeFlood = Kee[int](30)
    FeBlend = Kee[int](31)
    FeUnsupported = Kee[int](32)
    Font = Kee[int](33)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QPainter)
  @overload(NoneType)
  def strokeWidth(p: Optional[QPainter]) -> float:
    """
    Calls Qt's 'qreal QSvgNode::strokeWidth(QPainter *p)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#strokeWidth

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qreal QSvgNode::strokeWidth(QPainter *p)
    return Rituals.callFrom(
        'QtSvg', 'ritual_ZN8QSvgNode11strokeWidthEP8QPainter',
        CuteMixin._addressOf(p),
    )

  @staticmethod
  @overload(QPainter)
  @overload(NoneType)
  def initPainter(p: Optional[QPainter]) -> None:
    """
    Calls Qt's 'void QSvgNode::initPainter(QPainter *p)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#initPainter

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSvgNode::initPainter(QPainter *p)
    Rituals.callFrom(
        'QtSvg', 'ritual_ZN8QSvgNode11initPainterEP8QPainter',
        CuteMixin._addressOf(p),
    )

  @staticmethod
  @overload(QPainter, QPainterPath, float, BoundsMode)
  @overload(NoneType, QPainterPath, float, BoundsMode)
  def boundsOnStroke(
      p: Optional[QPainter],
      path: QPainterPath,
      width: float,
      mode: BoundsMode,
  ) -> QRectF:
    """
    Calls Qt's 'QRectF QSvgNode::boundsOnStroke(QPainter *p, const
    QPainterPath &path, qreal width, BoundsMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#boundsOnStroke

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    width : float
      Passed on as it is.

    mode : BoundsMode
      Passed on as its number.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSvgNode::boundsOnStroke(QPainter *p, const QPainterPath &path,
    #      qreal width, BoundsMode mode)
    address = Rituals.callFrom(
        'QtSvg',
        'ritual_ZN8QSvgNode14boundsOnStrokeEP8QPainterRK12QPainterPathdNS_1'
        '0BoundsModeE',
        CuteMixin._addressOf(p), CuteMixin._valueOf(path), width, mode.value,
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgNode'

  #  A C++ QSvgNode Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgNode'

  #  The functions Qt calls itself that QSvgNode is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'separateFillStroke': (
          ('_ZNK8QSvgNode18separateFillStrokeEPK8QPainterRK15QSvgExtraState'
           's',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtGui:QPainter'),
               ('address', 'value', 'QtSvg:QSvgExtraStates'),
           )),
      ),
      'drawCommand': (
          ('_ZN8QSvgNode11drawCommandEP8QPainterR15QSvgExtraStates',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPainter'),
               ('address', 'address', 'QtSvg:QSvgExtraStates'),
           )),
      ),
      'type': (
          ('_ZNK8QSvgNode4typeEv',
           ('int', 'enum', 'QtSvg:QSvgNode.Type'),
           ()),
      ),
      'internalFastBounds': (
          ('_ZNK8QSvgNode18internalFastBoundsEP8QPainterR15QSvgExtraStates',
           ('address', 'value', 'QtCore:QRectF'),
           (
               ('address', 'address', 'QtGui:QPainter'),
               ('address', 'address', 'QtSvg:QSvgExtraStates'),
           )),
      ),
      'internalBounds': (
          ('_ZNK8QSvgNode14internalBoundsEP8QPainterR15QSvgExtraStates',
           ('address', 'value', 'QtCore:QRectF'),
           (
               ('address', 'address', 'QtGui:QPainter'),
               ('address', 'address', 'QtSvg:QSvgExtraStates'),
           )),
      ),
      'decoratedInternalBounds': (
          ('_ZNK8QSvgNode23decoratedInternalBoundsEP8QPainterR15QSvgExtraSt'
           'ates',
           ('address', 'value', 'QtCore:QRectF'),
           (
               ('address', 'address', 'QtGui:QPainter'),
               ('address', 'address', 'QtSvg:QSvgExtraStates'),
           )),
      ),
      'decoratedBounds': (
          ('_ZNK8QSvgNode15decoratedBoundsEP8QPainterR15QSvgExtraStates',
           ('address', 'value', 'QtCore:QRectF'),
           (
               ('address', 'address', 'QtGui:QPainter'),
               ('address', 'address', 'QtSvg:QSvgExtraStates'),
           )),
      ),
      'requiresGroupRendering': (
          ('_ZNK8QSvgNode22requiresGroupRenderingEv',
           ('bool', 'number', ''),
           ()),
      ),
      'shouldDrawNode': (
          ('_ZNK8QSvgNode14shouldDrawNodeEP8QPainterR15QSvgExtraStates',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtGui:QPainter'),
               ('address', 'address', 'QtSvg:QSvgExtraStates'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgNode, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_animatedStyle = Field()
  m_parent = Field()
  m_requiredFeatures = Field()
  m_requiredExtensions = Field()
  m_requiredLanguages = Field()
  m_requiredFormats = Field()
  m_requiredFonts = Field()
  m_id = Field()
  m_class = Field()
  m_maskId = Field()
  m_filterId = Field()
  m_markerStartId = Field()
  m_markerMidId = Field()
  m_markerEndId = Field()
  m_cachedBounds = Field()
  m_displayMode = Field()
  m_visible = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_animatedStyle.GET
  def _getM_animatedStyle(self) -> QSvgAnimatedStyle:
    """
    Reads Qt's data member 'QSvgAnimatedStyle QSvgNode::m_animatedStyle' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSvgNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSvgAnimatedStyle QSvgNode::m_animatedStyle
    address = self.uglySide.call('ritual_get_8QSvgNode15m_animatedStyle')
    from . import QSvgAnimatedStyle
    return QSvgAnimatedStyle._cuteInside(address, self)

  @m_parent.GET
  def _getM_parent(self) -> Optional[QSvgNode]:
    """
    Reads Qt's data member 'QSvgNode * QSvgNode::m_parent'.
    """
    #  reads the data member QSvgNode * QSvgNode::m_parent
    address = self.uglySide.call('ritual_get_8QSvgNode8m_parent')
    return QSvgNode._cuteAt(address)

  @m_requiredFeatures.GET
  def _getM_requiredFeatures(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QSvgNode::m_requiredFeatures' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSvgNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QStringList QSvgNode::m_requiredFeatures
    address = self.uglySide.call('ritual_get_8QSvgNode18m_requiredFeatures')
    return QStringList._cuteInside(address, self)

  @m_requiredExtensions.GET
  def _getM_requiredExtensions(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QSvgNode::m_requiredExtensions' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSvgNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QStringList QSvgNode::m_requiredExtensions
    address = self.uglySide.call(
        'ritual_get_8QSvgNode20m_requiredExtensions',
    )
    return QStringList._cuteInside(address, self)

  @m_requiredLanguages.GET
  def _getM_requiredLanguages(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QSvgNode::m_requiredLanguages' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSvgNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QStringList QSvgNode::m_requiredLanguages
    address = self.uglySide.call('ritual_get_8QSvgNode19m_requiredLanguages')
    return QStringList._cuteInside(address, self)

  @m_requiredFormats.GET
  def _getM_requiredFormats(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QSvgNode::m_requiredFormats' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSvgNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QStringList QSvgNode::m_requiredFormats
    address = self.uglySide.call('ritual_get_8QSvgNode17m_requiredFormats')
    return QStringList._cuteInside(address, self)

  @m_requiredFonts.GET
  def _getM_requiredFonts(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QSvgNode::m_requiredFonts' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSvgNode. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList QSvgNode::m_requiredFonts
    address = self.uglySide.call('ritual_get_8QSvgNode15m_requiredFonts')
    return QStringList._cuteInside(address, self)

  @m_id.GET
  def _getM_id(self) -> str:
    """
    Reads Qt's data member 'QString QSvgNode::m_id'.
    """
    #  reads the data member QString QSvgNode::m_id
    return self.uglySide.call('ritual_get_8QSvgNode4m_id')

  @m_class.GET
  def _getM_class(self) -> str:
    """
    Reads Qt's data member 'QString QSvgNode::m_class'.
    """
    #  reads the data member QString QSvgNode::m_class
    return self.uglySide.call('ritual_get_8QSvgNode7m_class')

  @m_maskId.GET
  def _getM_maskId(self) -> str:
    """
    Reads Qt's data member 'QString QSvgNode::m_maskId'.
    """
    #  reads the data member QString QSvgNode::m_maskId
    return self.uglySide.call('ritual_get_8QSvgNode8m_maskId')

  @m_filterId.GET
  def _getM_filterId(self) -> str:
    """
    Reads Qt's data member 'QString QSvgNode::m_filterId'.
    """
    #  reads the data member QString QSvgNode::m_filterId
    return self.uglySide.call('ritual_get_8QSvgNode10m_filterId')

  @m_markerStartId.GET
  def _getM_markerStartId(self) -> str:
    """
    Reads Qt's data member 'QString QSvgNode::m_markerStartId'.
    """
    #  reads the data member QString QSvgNode::m_markerStartId
    return self.uglySide.call('ritual_get_8QSvgNode15m_markerStartId')

  @m_markerMidId.GET
  def _getM_markerMidId(self) -> str:
    """
    Reads Qt's data member 'QString QSvgNode::m_markerMidId'.
    """
    #  reads the data member QString QSvgNode::m_markerMidId
    return self.uglySide.call('ritual_get_8QSvgNode13m_markerMidId')

  @m_markerEndId.GET
  def _getM_markerEndId(self) -> str:
    """
    Reads Qt's data member 'QString QSvgNode::m_markerEndId'.
    """
    #  reads the data member QString QSvgNode::m_markerEndId
    return self.uglySide.call('ritual_get_8QSvgNode13m_markerEndId')

  @m_cachedBounds.GET
  def _getM_cachedBounds(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QSvgNode::m_cachedBounds' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSvgNode. It keeps this object alive while it is held.
    """
    #  reads the data member QRectF QSvgNode::m_cachedBounds
    address = self.uglySide.call('ritual_get_8QSvgNode14m_cachedBounds')
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_displayMode.GET
  def _getM_displayMode(self) -> DisplayMode:
    """
    Reads Qt's data member 'QSvgNode::DisplayMode QSvgNode::m_displayMode'.
    """
    #  reads the data member DisplayMode QSvgNode::m_displayMode
    return QSvgNode.DisplayMode(self.uglySide.call(
        'ritual_get_8QSvgNode13m_displayMode',
    ))

  @m_visible.GET
  def _getM_visible(self) -> bool:
    """
    Reads Qt's data member 'bool QSvgNode::m_visible'.
    """
    #  reads the data member bool QSvgNode::m_visible
    return self.uglySide.call('ritual_get_8QSvgNode9m_visible')

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def separateFillStroke(
      self,
      p: Optional[QPainter],
      s: QSvgExtraStates,
  ) -> bool:
    """
    Calls Qt's 'bool QSvgNode::separateFillStroke(const QPainter *a0, const
    QSvgExtraStates &a1) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#separateFillStroke

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    s : QSvgExtraStates
      Passed on as a value: Qt reads the C++ QSvgExtraStates, which stays
      Python's own.
    """
    #  bool QSvgNode::separateFillStroke(const QPainter *a0, const
    #      QSvgExtraStates &a1) const
    ritual = (
        'ritual_ZNK8QSvgNode18separateFillStrokeEPK8QPainterRK15QSvgExtraSt'
        'ates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK8QSvgNode18separateFillStrokeEPK8QPainterRK15QSvgE'
          'xtraStates')
    return self.uglySide.call(ritual, self._addressOf(p), self._valueOf(s))

  def parent(self) -> Optional[QSvgNode]:
    """
    Calls Qt's 'QSvgNode *QSvgNode::parent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#parent

    Returns
    -------

    Optional[QSvgNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSvgNode *QSvgNode::parent() const
    address = self.uglySide.call('ritual_ZNK8QSvgNode6parentEv')
    return QSvgNode._cuteAt(address)

  @overload(THIS)
  @overload(NoneType)
  def isDescendantOf(self, parent: Optional[QSvgNode]) -> bool:
    """
    Calls Qt's 'bool QSvgNode::isDescendantOf(const QSvgNode *parent) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#isDescendantOf

    Parameters
    ----------

    parent : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSvgNode::isDescendantOf(const QSvgNode *parent) const
    return self.uglySide.call(
        'ritual_ZNK8QSvgNode14isDescendantOfEPKS_', self._addressOf(parent),
    )

  @overload(QSvgStyleProperty.Type)
  def styleProperty(
      self,
      type: QSvgStyleProperty.Type,
  ) -> Optional[QSvgStyleProperty]:
    """
    Calls Qt's 'QSvgStyleProperty
    *QSvgNode::styleProperty(QSvgStyleProperty::Type type) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#styleProperty

    Parameters
    ----------

    type : QSvgStyleProperty.Type
      Passed on as its number.

    Returns
    -------

    Optional[QSvgStyleProperty]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSvgStyleProperty *QSvgNode::styleProperty(QSvgStyleProperty::Type
    #      type) const
    address = self.uglySide.call(
        'ritual_ZNK8QSvgNode13stylePropertyEN17QSvgStyleProperty4TypeE',
        type.value,
    )
    return QSvgStyleProperty._cuteAt(address)

  def document(self) -> Optional[QSvgDocument]:
    """
    Calls Qt's 'QSvgDocument *QSvgNode::document() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#document

    Returns
    -------

    Optional[QSvgDocument]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSvgDocument *QSvgNode::document() const
    address = self.uglySide.call('ritual_ZNK8QSvgNode8documentEv')
    from . import QSvgDocument
    return QSvgDocument._cuteAt(address)

  @abstract
  def type(self) -> Type:
    """
    Qt's 'Type QSvgNode::type() const', an abstract method: a class built on
    QSvgNode writes it, and Qt calls what it wrote. worktoy's '@abstract'
    makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#type

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """

  def typeName(self) -> QLatin1String:
    """
    Calls Qt's 'QLatin1StringView QSvgNode::typeName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#typeName

    Returns
    -------

    QLatin1String
      A new cute QLatin1String around the copy Qt gave back. Python owns it.
    """
    #  QLatin1StringView QSvgNode::typeName() const
    address = self.uglySide.call('ritual_ZNK8QSvgNode8typeNameEv')
    from ..QtCore import QLatin1String
    return QLatin1String._cuteOwning(address)

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def internalFastBounds(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> QRectF:
    """
    Calls Qt's 'QRectF QSvgNode::internalFastBounds(QPainter *p,
    QSvgExtraStates &states) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#internalFastBounds

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSvgNode::internalFastBounds(QPainter *p, QSvgExtraStates
    #      &states) const
    ritual = (
        'ritual_ZNK8QSvgNode18internalFastBoundsEP8QPainterR15QSvgExtraStat'
        'es')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK8QSvgNode18internalFastBoundsEP8QPainterR15QSvgExt'
          'raStates')
    address = self.uglySide.call(
        ritual, self._addressOf(p), self._addressOf(states),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def internalBounds(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> QRectF:
    """
    Calls Qt's 'QRectF QSvgNode::internalBounds(QPainter *p, QSvgExtraStates
    &states) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#internalBounds

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSvgNode::internalBounds(QPainter *p, QSvgExtraStates &states)
    #      const
    ritual = (
        'ritual_ZNK8QSvgNode14internalBoundsEP8QPainterR15QSvgExtraStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK8QSvgNode14internalBoundsEP8QPainterR15QSvgExtraSt'
          'ates')
    address = self.uglySide.call(
        ritual, self._addressOf(p), self._addressOf(states),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def bounds(self, p: Optional[QPainter], states: QSvgExtraStates) -> QRectF:
    """
    Calls Qt's 'QRectF QSvgNode::bounds(QPainter *p, QSvgExtraStates &states)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#bounds

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSvgNode::bounds(QPainter *p, QSvgExtraStates &states) const
    address = self.uglySide.call(
        'ritual_ZNK8QSvgNode6boundsEP8QPainterR15QSvgExtraStates',
        self._addressOf(p), self._addressOf(states),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(QSvgDocument)
  @overload(NoneType)
  def bounds(self, doc: Optional[QSvgDocument]) -> QRectF:
    """
    Calls Qt's 'QRectF QSvgNode::bounds(const QSvgDocument *doc) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#bounds

    Parameters
    ----------

    doc : Optional[QSvgDocument]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSvgNode::bounds(const QSvgDocument *doc) const
    address = self.uglySide.call(
        'ritual_ZNK8QSvgNode6boundsEPK12QSvgDocument', self._addressOf(doc),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def decoratedInternalBounds(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> QRectF:
    """
    Calls Qt's 'QRectF QSvgNode::decoratedInternalBounds(QPainter *p,
    QSvgExtraStates &states) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgnode.html#decoratedInternalBounds

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSvgNode::decoratedInternalBounds(QPainter *p, QSvgExtraStates
    #      &states) const
    ritual = (
        'ritual_ZNK8QSvgNode23decoratedInternalBoundsEP8QPainterR15QSvgExtr'
        'aStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK8QSvgNode23decoratedInternalBoundsEP8QPainterR15QS'
          'vgExtraStates')
    address = self.uglySide.call(
        ritual, self._addressOf(p), self._addressOf(states),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def decoratedBounds(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> QRectF:
    """
    Calls Qt's 'QRectF QSvgNode::decoratedBounds(QPainter *p, QSvgExtraStates
    &states) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#decoratedBounds

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSvgNode::decoratedBounds(QPainter *p, QSvgExtraStates &states)
    #      const
    ritual = (
        'ritual_ZNK8QSvgNode15decoratedBoundsEP8QPainterR15QSvgExtraStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK8QSvgNode15decoratedBoundsEP8QPainterR15QSvgExtraS'
          'tates')
    address = self.uglySide.call(
        ritual, self._addressOf(p), self._addressOf(states),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def requiredFeatures(self) -> QStringList:
    """
    Calls Qt's 'const QStringList &QSvgNode::requiredFeatures() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#requiredFeatures

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QStringList &QSvgNode::requiredFeatures() const
    address = self.uglySide.call('ritual_ZNK8QSvgNode16requiredFeaturesEv')
    return QStringList._cuteOwning(address)

  def requiredExtensions(self) -> QStringList:
    """
    Calls Qt's 'const QStringList &QSvgNode::requiredExtensions() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#requiredExtensions

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QStringList &QSvgNode::requiredExtensions() const
    address = self.uglySide.call('ritual_ZNK8QSvgNode18requiredExtensionsEv')
    return QStringList._cuteOwning(address)

  def requiredLanguages(self) -> QStringList:
    """
    Calls Qt's 'const QStringList &QSvgNode::requiredLanguages() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#requiredLanguages

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QStringList &QSvgNode::requiredLanguages() const
    address = self.uglySide.call('ritual_ZNK8QSvgNode17requiredLanguagesEv')
    return QStringList._cuteOwning(address)

  def requiredFormats(self) -> QStringList:
    """
    Calls Qt's 'const QStringList &QSvgNode::requiredFormats() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#requiredFormats

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QStringList &QSvgNode::requiredFormats() const
    address = self.uglySide.call('ritual_ZNK8QSvgNode15requiredFormatsEv')
    return QStringList._cuteOwning(address)

  def requiredFonts(self) -> QStringList:
    """
    Calls Qt's 'const QStringList &QSvgNode::requiredFonts() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#requiredFonts

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QStringList &QSvgNode::requiredFonts() const
    address = self.uglySide.call('ritual_ZNK8QSvgNode13requiredFontsEv')
    return QStringList._cuteOwning(address)

  def isVisible(self) -> bool:
    """
    Calls Qt's 'bool QSvgNode::isVisible() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#isVisible
    """
    #  bool QSvgNode::isVisible() const
    return self.uglySide.call('ritual_ZNK8QSvgNode9isVisibleEv')

  def displayMode(self) -> DisplayMode:
    """
    Calls Qt's 'DisplayMode QSvgNode::displayMode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#displayMode

    Returns
    -------

    DisplayMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'DisplayMode(number)'
      gives.
    """
    #  DisplayMode QSvgNode::displayMode() const
    return QSvgNode.DisplayMode(self.uglySide.call(
        'ritual_ZNK8QSvgNode11displayModeEv',
    ))

  def nodeId(self) -> str:
    """
    Calls Qt's 'QString QSvgNode::nodeId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#nodeId

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSvgNode::nodeId() const
    return self.uglySide.call('ritual_ZNK8QSvgNode6nodeIdEv')

  def xmlClass(self) -> str:
    """
    Calls Qt's 'QString QSvgNode::xmlClass() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#xmlClass

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSvgNode::xmlClass() const
    return self.uglySide.call('ritual_ZNK8QSvgNode8xmlClassEv')

  def maskId(self) -> str:
    """
    Calls Qt's 'QString QSvgNode::maskId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#maskId

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSvgNode::maskId() const
    return self.uglySide.call('ritual_ZNK8QSvgNode6maskIdEv')

  def hasMask(self) -> bool:
    """
    Calls Qt's 'bool QSvgNode::hasMask() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#hasMask
    """
    #  bool QSvgNode::hasMask() const
    return self.uglySide.call('ritual_ZNK8QSvgNode7hasMaskEv')

  def filterId(self) -> str:
    """
    Calls Qt's 'QString QSvgNode::filterId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#filterId

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSvgNode::filterId() const
    return self.uglySide.call('ritual_ZNK8QSvgNode8filterIdEv')

  def hasFilter(self) -> bool:
    """
    Calls Qt's 'bool QSvgNode::hasFilter() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#hasFilter
    """
    #  bool QSvgNode::hasFilter() const
    return self.uglySide.call('ritual_ZNK8QSvgNode9hasFilterEv')

  def markerStartId(self) -> str:
    """
    Calls Qt's 'QString QSvgNode::markerStartId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#markerStartId

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSvgNode::markerStartId() const
    return self.uglySide.call('ritual_ZNK8QSvgNode13markerStartIdEv')

  def hasMarkerStart(self) -> bool:
    """
    Calls Qt's 'bool QSvgNode::hasMarkerStart() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#hasMarkerStart
    """
    #  bool QSvgNode::hasMarkerStart() const
    return self.uglySide.call('ritual_ZNK8QSvgNode14hasMarkerStartEv')

  def markerMidId(self) -> str:
    """
    Calls Qt's 'QString QSvgNode::markerMidId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#markerMidId

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSvgNode::markerMidId() const
    return self.uglySide.call('ritual_ZNK8QSvgNode11markerMidIdEv')

  def hasMarkerMid(self) -> bool:
    """
    Calls Qt's 'bool QSvgNode::hasMarkerMid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#hasMarkerMid
    """
    #  bool QSvgNode::hasMarkerMid() const
    return self.uglySide.call('ritual_ZNK8QSvgNode12hasMarkerMidEv')

  def markerEndId(self) -> str:
    """
    Calls Qt's 'QString QSvgNode::markerEndId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#markerEndId

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSvgNode::markerEndId() const
    return self.uglySide.call('ritual_ZNK8QSvgNode11markerEndIdEv')

  def hasMarkerEnd(self) -> bool:
    """
    Calls Qt's 'bool QSvgNode::hasMarkerEnd() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#hasMarkerEnd
    """
    #  bool QSvgNode::hasMarkerEnd() const
    return self.uglySide.call('ritual_ZNK8QSvgNode12hasMarkerEndEv')

  def hasAnyMarker(self) -> bool:
    """
    Calls Qt's 'bool QSvgNode::hasAnyMarker() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#hasAnyMarker
    """
    #  bool QSvgNode::hasAnyMarker() const
    return self.uglySide.call('ritual_ZNK8QSvgNode12hasAnyMarkerEv')

  def requiresGroupRendering(self) -> bool:
    """
    Calls Qt's 'bool QSvgNode::requiresGroupRendering() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgnode.html#requiresGroupRendering
    """
    #  bool QSvgNode::requiresGroupRendering() const
    ritual = 'ritual_ZNK8QSvgNode22requiresGroupRenderingEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK8QSvgNode22requiresGroupRenderingEv'
    return self.uglySide.call(ritual)

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def shouldDrawNode(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> bool:
    """
    Calls Qt's 'bool QSvgNode::shouldDrawNode(QPainter *p, QSvgExtraStates
    &states) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#shouldDrawNode

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QSvgNode::shouldDrawNode(QPainter *p, QSvgExtraStates &states)
    #      const
    ritual = (
        'ritual_ZNK8QSvgNode14shouldDrawNodeEP8QPainterR15QSvgExtraStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK8QSvgNode14shouldDrawNodeEP8QPainterR15QSvgExtraSt'
          'ates')
    return self.uglySide.call(
        ritual, self._addressOf(p), self._addressOf(states),
    )

  def style(self) -> Optional[QSvgStaticStyle]:
    """
    Calls Qt's 'const QSvgStaticStyle &QSvgNode::style() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#style

    Returns
    -------

    Optional[QSvgStaticStyle]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  const QSvgStaticStyle &QSvgNode::style() const
    address = self.uglySide.call('ritual_ZNK8QSvgNode5styleEv')
    from . import QSvgStaticStyle
    return QSvgStaticStyle._cuteAt(address)

  @overload(QSvgDocument, QRectF)
  @overload(NoneType, QRectF)
  def filterRegion(
      self,
      doc: Optional[QSvgDocument],
      bounds: QRectF,
  ) -> QRectF:
    """
    Calls Qt's 'QRectF QSvgNode::filterRegion(const QSvgDocument *doc, QRectF
    bounds) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#filterRegion

    Parameters
    ----------

    doc : Optional[QSvgDocument]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    bounds : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSvgNode::filterRegion(const QSvgDocument *doc, QRectF bounds)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK8QSvgNode12filterRegionEPK12QSvgDocument6QRectF',
        self._addressOf(doc), self._valueOf(bounds),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_animatedStyle.SET
  def _setM_animatedStyle(self, value: QSvgAnimatedStyle) -> None:
    """
    Writes Qt's data member 'QSvgAnimatedStyle QSvgNode::m_animatedStyle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSvgAnimatedStyle
    if not isinstance(value, QSvgAnimatedStyle):
      raise TypeException('m_animatedStyle', value, QSvgAnimatedStyle)
    #  writes the data member QSvgAnimatedStyle QSvgNode::m_animatedStyle
    self.uglySide.call(
        'ritual_set_8QSvgNode15m_animatedStyle', self._valueOf(value),
    )

  @m_parent.SET
  def _setM_parent(self, value: QSvgNode) -> None:
    """
    Writes Qt's data member 'QSvgNode * QSvgNode::m_parent'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QSvgNode, NoneType)):
      raise TypeException('m_parent', value, QSvgNode, NoneType)
    #  writes the data member QSvgNode * QSvgNode::m_parent
    self.uglySide.call(
        'ritual_set_8QSvgNode8m_parent', self._addressOf(value),
    )

  @m_requiredFeatures.SET
  def _setM_requiredFeatures(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QSvgNode::m_requiredFeatures'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_requiredFeatures', value, QStringList)
    #  writes the data member QStringList QSvgNode::m_requiredFeatures
    self.uglySide.call(
        'ritual_set_8QSvgNode18m_requiredFeatures', self._valueOf(value),
    )

  @m_requiredExtensions.SET
  def _setM_requiredExtensions(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QSvgNode::m_requiredExtensions'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_requiredExtensions', value, QStringList)
    #  writes the data member QStringList QSvgNode::m_requiredExtensions
    self.uglySide.call(
        'ritual_set_8QSvgNode20m_requiredExtensions', self._valueOf(value),
    )

  @m_requiredLanguages.SET
  def _setM_requiredLanguages(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QSvgNode::m_requiredLanguages'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_requiredLanguages', value, QStringList)
    #  writes the data member QStringList QSvgNode::m_requiredLanguages
    self.uglySide.call(
        'ritual_set_8QSvgNode19m_requiredLanguages', self._valueOf(value),
    )

  @m_requiredFormats.SET
  def _setM_requiredFormats(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QSvgNode::m_requiredFormats'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_requiredFormats', value, QStringList)
    #  writes the data member QStringList QSvgNode::m_requiredFormats
    self.uglySide.call(
        'ritual_set_8QSvgNode17m_requiredFormats', self._valueOf(value),
    )

  @m_requiredFonts.SET
  def _setM_requiredFonts(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QSvgNode::m_requiredFonts'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_requiredFonts', value, QStringList)
    #  writes the data member QStringList QSvgNode::m_requiredFonts
    self.uglySide.call(
        'ritual_set_8QSvgNode15m_requiredFonts', self._valueOf(value),
    )

  @m_id.SET
  def _setM_id(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSvgNode::m_id'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_id', value, str)
    #  writes the data member QString QSvgNode::m_id
    self.uglySide.call('ritual_set_8QSvgNode4m_id', value)

  @m_class.SET
  def _setM_class(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSvgNode::m_class'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_class', value, str)
    #  writes the data member QString QSvgNode::m_class
    self.uglySide.call('ritual_set_8QSvgNode7m_class', value)

  @m_maskId.SET
  def _setM_maskId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSvgNode::m_maskId'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_maskId', value, str)
    #  writes the data member QString QSvgNode::m_maskId
    self.uglySide.call('ritual_set_8QSvgNode8m_maskId', value)

  @m_filterId.SET
  def _setM_filterId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSvgNode::m_filterId'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_filterId', value, str)
    #  writes the data member QString QSvgNode::m_filterId
    self.uglySide.call('ritual_set_8QSvgNode10m_filterId', value)

  @m_markerStartId.SET
  def _setM_markerStartId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSvgNode::m_markerStartId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_markerStartId', value, str)
    #  writes the data member QString QSvgNode::m_markerStartId
    self.uglySide.call('ritual_set_8QSvgNode15m_markerStartId', value)

  @m_markerMidId.SET
  def _setM_markerMidId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSvgNode::m_markerMidId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_markerMidId', value, str)
    #  writes the data member QString QSvgNode::m_markerMidId
    self.uglySide.call('ritual_set_8QSvgNode13m_markerMidId', value)

  @m_markerEndId.SET
  def _setM_markerEndId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSvgNode::m_markerEndId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_markerEndId', value, str)
    #  writes the data member QString QSvgNode::m_markerEndId
    self.uglySide.call('ritual_set_8QSvgNode13m_markerEndId', value)

  @m_cachedBounds.SET
  def _setM_cachedBounds(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QSvgNode::m_cachedBounds'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_cachedBounds', value, QRectF)
    #  writes the data member QRectF QSvgNode::m_cachedBounds
    self.uglySide.call(
        'ritual_set_8QSvgNode14m_cachedBounds', self._valueOf(value),
    )

  @m_displayMode.SET
  def _setM_displayMode(self, value: DisplayMode) -> None:
    """
    Writes Qt's data member 'QSvgNode::DisplayMode QSvgNode::m_displayMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSvgNode.DisplayMode):
      raise TypeException('m_displayMode', value, QSvgNode.DisplayMode)
    #  writes the data member DisplayMode QSvgNode::m_displayMode
    self.uglySide.call('ritual_set_8QSvgNode13m_displayMode', value.value)

  @m_visible.SET
  def _setM_visible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSvgNode::m_visible'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_visible', value, bool)
    #  writes the data member bool QSvgNode::m_visible
    self.uglySide.call('ritual_set_8QSvgNode9m_visible', value)

  @overload(QStringList)
  def setRequiredFeatures(self, lst: QStringList) -> None:
    """
    Calls Qt's 'void QSvgNode::setRequiredFeatures(const QStringList &lst)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#setRequiredFeatures

    Parameters
    ----------

    lst : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QSvgNode::setRequiredFeatures(const QStringList &lst)
    self.uglySide.call(
        'ritual_ZN8QSvgNode19setRequiredFeaturesERK5QListI7QStringE',
        self._valueOf(lst),
    )

  @overload(QStringList)
  def setRequiredExtensions(self, lst: QStringList) -> None:
    """
    Calls Qt's 'void QSvgNode::setRequiredExtensions(const QStringList
    &lst)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgnode.html#setRequiredExtensions

    Parameters
    ----------

    lst : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QSvgNode::setRequiredExtensions(const QStringList &lst)
    self.uglySide.call(
        'ritual_ZN8QSvgNode21setRequiredExtensionsERK5QListI7QStringE',
        self._valueOf(lst),
    )

  @overload(QStringList)
  def setRequiredLanguages(self, lst: QStringList) -> None:
    """
    Calls Qt's 'void QSvgNode::setRequiredLanguages(const QStringList &lst)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#setRequiredLanguages

    Parameters
    ----------

    lst : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QSvgNode::setRequiredLanguages(const QStringList &lst)
    self.uglySide.call(
        'ritual_ZN8QSvgNode20setRequiredLanguagesERK5QListI7QStringE',
        self._valueOf(lst),
    )

  @overload(QStringList)
  def setRequiredFormats(self, lst: QStringList) -> None:
    """
    Calls Qt's 'void QSvgNode::setRequiredFormats(const QStringList &lst)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#setRequiredFormats

    Parameters
    ----------

    lst : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QSvgNode::setRequiredFormats(const QStringList &lst)
    self.uglySide.call(
        'ritual_ZN8QSvgNode18setRequiredFormatsERK5QListI7QStringE',
        self._valueOf(lst),
    )

  @overload(QStringList)
  def setRequiredFonts(self, lst: QStringList) -> None:
    """
    Calls Qt's 'void QSvgNode::setRequiredFonts(const QStringList &lst)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#setRequiredFonts

    Parameters
    ----------

    lst : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QSvgNode::setRequiredFonts(const QStringList &lst)
    self.uglySide.call(
        'ritual_ZN8QSvgNode16setRequiredFontsERK5QListI7QStringE',
        self._valueOf(lst),
    )

  @overload(bool)
  def setVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void QSvgNode::setVisible(bool visible)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#setVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QSvgNode::setVisible(bool visible)
    self.uglySide.call('ritual_ZN8QSvgNode10setVisibleEb', visible)

  @overload(DisplayMode)
  def setDisplayMode(self, display: DisplayMode) -> None:
    """
    Calls Qt's 'void QSvgNode::setDisplayMode(DisplayMode display)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#setDisplayMode

    Parameters
    ----------

    display : DisplayMode
      Passed on as its number.
    """
    #  void QSvgNode::setDisplayMode(DisplayMode display)
    self.uglySide.call(
        'ritual_ZN8QSvgNode14setDisplayModeENS_11DisplayModeE',
        display.value,
    )

  @overload(str)
  def setNodeId(self, i: str) -> None:
    """
    Calls Qt's 'void QSvgNode::setNodeId(const QString &i)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#setNodeId

    Parameters
    ----------

    i : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QSvgNode::setNodeId(const QString &i)
    self.uglySide.call('ritual_ZN8QSvgNode9setNodeIdERK7QString', i)

  @overload(str)
  def setXmlClass(self, str: str) -> None:
    """
    Calls Qt's 'void QSvgNode::setXmlClass(const QString &str)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#setXmlClass

    Parameters
    ----------

    str : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QSvgNode::setXmlClass(const QString &str)
    self.uglySide.call('ritual_ZN8QSvgNode11setXmlClassERK7QString', str)

  @overload(str)
  def setMaskId(self, str: str) -> None:
    """
    Calls Qt's 'void QSvgNode::setMaskId(const QString &str)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#setMaskId

    Parameters
    ----------

    str : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QSvgNode::setMaskId(const QString &str)
    self.uglySide.call('ritual_ZN8QSvgNode9setMaskIdERK7QString', str)

  @overload(str)
  def setFilterId(self, str: str) -> None:
    """
    Calls Qt's 'void QSvgNode::setFilterId(const QString &str)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#setFilterId

    Parameters
    ----------

    str : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QSvgNode::setFilterId(const QString &str)
    self.uglySide.call('ritual_ZN8QSvgNode11setFilterIdERK7QString', str)

  @overload(str)
  def setMarkerStartId(self, str: str) -> None:
    """
    Calls Qt's 'void QSvgNode::setMarkerStartId(const QString &str)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#setMarkerStartId

    Parameters
    ----------

    str : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QSvgNode::setMarkerStartId(const QString &str)
    self.uglySide.call(
        'ritual_ZN8QSvgNode16setMarkerStartIdERK7QString', str,
    )

  @overload(str)
  def setMarkerMidId(self, str: str) -> None:
    """
    Calls Qt's 'void QSvgNode::setMarkerMidId(const QString &str)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#setMarkerMidId

    Parameters
    ----------

    str : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QSvgNode::setMarkerMidId(const QString &str)
    self.uglySide.call('ritual_ZN8QSvgNode14setMarkerMidIdERK7QString', str)

  @overload(str)
  def setMarkerEndId(self, str: str) -> None:
    """
    Calls Qt's 'void QSvgNode::setMarkerEndId(const QString &str)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#setMarkerEndId

    Parameters
    ----------

    str : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QSvgNode::setMarkerEndId(const QString &str)
    self.uglySide.call('ritual_ZN8QSvgNode14setMarkerEndIdERK7QString', str)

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
  @overload(THIS)
  @overload(NoneType)
  def __init__(self, parent: Optional[QSvgNode] = None) -> None:
    """
    Notes what was given, for Qt's 'QSvgNode::QSvgNode(QSvgNode *parent)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#QSvgNode

    Parameters
    ----------

    parent : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QSvgNode::QSvgNode(QSvgNode *parent)
    self._noteCreation(QSvgNode, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN8QSvgNodeC1EPS_', self._addressOf(parent),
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

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def draw(self, p: Optional[QPainter], states: QSvgExtraStates) -> None:
    """
    Calls Qt's 'void QSvgNode::draw(QPainter *p, QSvgExtraStates &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#draw

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgNode::draw(QPainter *p, QSvgExtraStates &states)
    self.uglySide.call(
        'ritual_ZN8QSvgNode4drawEP8QPainterR15QSvgExtraStates',
        self._addressOf(p), self._addressOf(states),
    )

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  @abstract
  def drawCommand(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> None:
    """
    Qt's 'void QSvgNode::drawCommand(QPainter *p, QSvgExtraStates &states)',
    an abstract method: a class built on QSvgNode writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#drawCommand

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def fillThenStroke(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> None:
    """
    Calls Qt's 'void QSvgNode::fillThenStroke(QPainter *p, QSvgExtraStates
    &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#fillThenStroke

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgNode::fillThenStroke(QPainter *p, QSvgExtraStates &states)
    self.uglySide.call(
        'ritual_ZN8QSvgNode14fillThenStrokeEP8QPainterR15QSvgExtraStates',
        self._addressOf(p), self._addressOf(states),
    )

  @overload(QPainter, QSvgExtraStates, QRect)
  @overload(NoneType, QSvgExtraStates, QRect)
  def drawIntoBuffer(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
      boundsRect: QRect,
  ) -> QImage:
    """
    Calls Qt's 'QImage QSvgNode::drawIntoBuffer(QPainter *p, QSvgExtraStates
    &states, const QRect &boundsRect)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#drawIntoBuffer

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    boundsRect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QSvgNode::drawIntoBuffer(QPainter *p, QSvgExtraStates &states,
    #      const QRect &boundsRect)
    address = self.uglySide.call(
        'ritual_ZN8QSvgNode14drawIntoBufferEP8QPainterR15QSvgExtraStatesRK5'
        'QRect',
        self._addressOf(p), self._addressOf(states),
        self._valueOf(boundsRect),
    )
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  @overload(QImage, QImage)
  @overload(NoneType, QImage)
  def applyMaskToBuffer(self, proxy: Optional[QImage], mask: QImage) -> None:
    """
    Calls Qt's 'void QSvgNode::applyMaskToBuffer(QImage *proxy, const QImage
    &mask) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#applyMaskToBuffer

    Parameters
    ----------

    proxy : Optional[QImage]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mask : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  void QSvgNode::applyMaskToBuffer(QImage *proxy, const QImage &mask)
    #      const
    self.uglySide.call(
        'ritual_ZNK8QSvgNode17applyMaskToBufferEP6QImageRKS0_',
        self._addressOf(proxy), self._valueOf(mask),
    )

  @overload(QPainter, QSvgExtraStates, QImage, QRect)
  @overload(NoneType, QSvgExtraStates, QImage, QRect)
  def drawWithMask(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
      mask: QImage,
      boundsRect: QRect,
  ) -> None:
    """
    Calls Qt's 'void QSvgNode::drawWithMask(QPainter *p, QSvgExtraStates
    &states, const QImage &mask, const QRect &boundsRect)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#drawWithMask

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    mask : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    boundsRect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QSvgNode::drawWithMask(QPainter *p, QSvgExtraStates &states,
    #      const QImage &mask, const QRect &boundsRect)
    self.uglySide.call(
        'ritual_ZN8QSvgNode12drawWithMaskEP8QPainterR15QSvgExtraStatesRK6QI'
        'mageRK5QRect',
        self._addressOf(p), self._addressOf(states), self._valueOf(mask),
        self._valueOf(boundsRect),
    )

  @overload(QPainter, QImage)
  @overload(NoneType, QImage)
  def applyBufferToCanvas(
      self,
      p: Optional[QPainter],
      proxy: QImage,
  ) -> None:
    """
    Calls Qt's 'void QSvgNode::applyBufferToCanvas(QPainter *p, const QImage
    &proxy) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#applyBufferToCanvas

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    proxy : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  void QSvgNode::applyBufferToCanvas(QPainter *p, const QImage &proxy)
    #      const
    self.uglySide.call(
        'ritual_ZNK8QSvgNode19applyBufferToCanvasEP8QPainterRK6QImage',
        self._addressOf(p), self._valueOf(proxy),
    )

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def applyStyle(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> None:
    """
    Calls Qt's 'void QSvgNode::applyStyle(QPainter *p, QSvgExtraStates
    &states) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#applyStyle

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgNode::applyStyle(QPainter *p, QSvgExtraStates &states) const
    self.uglySide.call(
        'ritual_ZNK8QSvgNode10applyStyleEP8QPainterR15QSvgExtraStates',
        self._addressOf(p), self._addressOf(states),
    )

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def applyStyleRecursive(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> None:
    """
    Calls Qt's 'void QSvgNode::applyStyleRecursive(QPainter *p,
    QSvgExtraStates &states) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#applyStyleRecursive

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgNode::applyStyleRecursive(QPainter *p, QSvgExtraStates
    #      &states) const
    self.uglySide.call(
        'ritual_ZNK8QSvgNode19applyStyleRecursiveEP8QPainterR15QSvgExtraSta'
        'tes',
        self._addressOf(p), self._addressOf(states),
    )

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def revertStyle(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> None:
    """
    Calls Qt's 'void QSvgNode::revertStyle(QPainter *p, QSvgExtraStates
    &states) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#revertStyle

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgNode::revertStyle(QPainter *p, QSvgExtraStates &states) const
    self.uglySide.call(
        'ritual_ZNK8QSvgNode11revertStyleEP8QPainterR15QSvgExtraStates',
        self._addressOf(p), self._addressOf(states),
    )

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def revertStyleRecursive(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> None:
    """
    Calls Qt's 'void QSvgNode::revertStyleRecursive(QPainter *p,
    QSvgExtraStates &states) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#revertStyleRecursive

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgNode::revertStyleRecursive(QPainter *p, QSvgExtraStates
    #      &states) const
    self.uglySide.call(
        'ritual_ZNK8QSvgNode20revertStyleRecursiveEP8QPainterR15QSvgExtraSt'
        'ates',
        self._addressOf(p), self._addressOf(states),
    )

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def applyAnimatedStyle(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> None:
    """
    Calls Qt's 'void QSvgNode::applyAnimatedStyle(QPainter *p,
    QSvgExtraStates &states) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#applyAnimatedStyle

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgNode::applyAnimatedStyle(QPainter *p, QSvgExtraStates
    #      &states) const
    self.uglySide.call(
        'ritual_ZNK8QSvgNode18applyAnimatedStyleEP8QPainterR15QSvgExtraStat'
        'es',
        self._addressOf(p), self._addressOf(states),
    )

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def revertAnimatedStyle(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> None:
    """
    Calls Qt's 'void QSvgNode::revertAnimatedStyle(QPainter *p,
    QSvgExtraStates &states) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgnode.html#revertAnimatedStyle

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgNode::revertAnimatedStyle(QPainter *p, QSvgExtraStates
    #      &states) const
    self.uglySide.call(
        'ritual_ZNK8QSvgNode19revertAnimatedStyleEP8QPainterR15QSvgExtraSta'
        'tes',
        self._addressOf(p), self._addressOf(states),
    )

  @staticmethod
  def appendStyleProperty(*__, **_) -> Never:
    """
    Qt's 'void QSvgNode::appendStyleProperty(QSvgStylePropertyPtr prop)': the
    compiler refuses its ritual as it would be written here: call to deleted
    constructor of 'QSvgStylePropertyPtr' (aka
    'std::unique_ptr<QSvgStyleProperty>').
    """
    raise NotImplementedError(
        "'QSvgNode.appendStyleProperty' has no cute function yet. Qt's "
        "'void QSvgNode::appendStyleProperty(QSvgStylePropertyPtr prop)': "
        "the compiler refuses its ritual as it would be written here: call "
        "to deleted constructor of 'QSvgStylePropertyPtr' (aka "
        "'std::unique_ptr<QSvgStyleProperty>').")


#  Qt's 'QList<QSvgNode *>': the list of QSvgNode, which 'QList[QSvgNode]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QSvgNode.
QList.createSpecialization(
    QSvgNode, 'address',
    make='ritual_list_make_QSvgNode_ptr',
    add='ritual_list_add_QSvgNode_ptr',
    size='ritual_list_size_QSvgNode_ptr',
    at='ritual_list_at_QSvgNode_ptr',
    drop='ritual_list_drop_QSvgNode_ptr',
)


#  Qt's 'QHash<QString, QSvgNode *>', which 'QHash[str, QSvgNode]' gives. It
#  is completed here, in the file of the class whose rituals it has.
QHash.createSpecialization(
    str, QSvgNode, 'address',
    make='ritual_map_make_QHash_QString_QSvgNode_ptr',
    put='ritual_map_put_QHash_QString_QSvgNode_ptr',
    size='ritual_map_size_QHash_QString_QSvgNode_ptr',
    key='ritual_map_key_QHash_QString_QSvgNode_ptr',
    value='ritual_map_value_QHash_QString_QSvgNode_ptr',
    has='ritual_map_has_QHash_QString_QSvgNode_ptr',
    get='ritual_map_get_QHash_QString_QSvgNode_ptr',
    drop='ritual_map_drop_QHash_QString_QSvgNode_ptr',
)
