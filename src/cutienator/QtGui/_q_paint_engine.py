"""
QPaintEngine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qpaintengine.h, Qt 6.12.0. Changes made here are lost, save
#  '_cuteOf', written by hand on 2026-12-15, and 'drawLines', 'drawPoints',
#  'drawPolygon', 'drawRects', written by hand on 2026-12-18, and
#  '_needState', '_notBelowNone', written by hand on 2026-12-24, and
#  '__ugly_class__', written by hand on 2026-12-24, and 'painter', written by
#  hand on 2026-12-24, and '_needPainter', '_needDevice' and where they are
#  asked, written by hand on 2026-12-26, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import AbstractCute, CuteMixin, CuteFlags, CuteNum, MetaCute
from ..cute import WAIT
from ..occult import Rituals, SoughtUgly
from ..QtCore import Qt, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QLine, QLineF, QPoint, QPointF, QRect, QRectF, QSize
  from . import QImage, QPaintDevice, QPaintEngineState, QPainter
  from . import QPainterPath, QPixmap, QRegion, QTextItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QImage = WAIT['QImage']
  QLine = WAIT['QLine']
  QLineF = WAIT['QLineF']
  QPaintDevice = WAIT['QPaintDevice']
  QPaintEngineState = WAIT['QPaintEngineState']
  QPainterPath = WAIT['QPainterPath']
  QPixmap = WAIT['QPixmap']
  QPoint = WAIT['QPoint']
  QPointF = WAIT['QPointF']
  QRect = WAIT['QRect']
  QRectF = WAIT['QRectF']
  QRegion = WAIT['QRegion']
  QSize = WAIT['QSize']
  QTextItem = WAIT['QTextItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPaintEngine(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPaintEngine: a plain Python object standing in front
  of one C++ QPaintEngine.

  What exists
  -----------

  Every function of Qt's QPaintEngine that has a ritual and that Python can
  call so far, 33 names in all: 'isActive', 'setActive', 'begin', 'end',
  'updateState', 'drawRects', 'drawLines', 'drawEllipse', 'drawPath',
  'drawPoints', 'drawPolygon', 'drawPixmap', 'drawTextItem',
  'drawTiledPixmap', 'drawImage', 'setPaintDevice', 'paintDevice',
  'setSystemClip', 'systemClip', 'setSystemRect', 'systemRect',
  'coordinateOffset', 'type', 'fix_neg_rect', 'testDirty', 'setDirty',
  'clearDirty', 'hasFeature', 'painter', 'syncState', 'isExtended',
  'createPixmap', 'createPixmapFromImage'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QPaintEngine that Python can
  read are attributes, 5 in all: 'state', 'gccaps', 'active', 'selfDestruct',
  'extended'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPaintEngine::~QPaintEngine()': the destructor: Python never
    removes a C++ QPaintEngine.

  What has no ritual
  ------------------

  7 of the 47 functions Qt declares: 5 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QPaintEngine is created at the first use, not by
    'QPaintEngine(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPaintEngine.
  """

  #  The enums Qt writes inside QPaintEngine, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class DirtyFlag(CuteFlags):
    """
    The flags enum 'QPaintEngine::DirtyFlag' of Qt, with the 14 names Qt
    gives in it. Qt names the type of its combinations
    'QPaintEngine::DirtyFlags'.
    """

    DirtyPen = 0x1
    DirtyBrush = 0x2
    DirtyBrushOrigin = 0x4
    DirtyFont = 0x8
    DirtyBackground = 0x10
    DirtyBackgroundMode = 0x20
    DirtyTransform = 0x40
    DirtyClipRegion = 0x80
    DirtyClipPath = 0x100
    DirtyHints = 0x200
    DirtyCompositionMode = 0x400
    DirtyClipEnabled = 0x800
    DirtyOpacity = 0x1000
    AllDirty = 0xffff

  DirtyFlags = DirtyFlag

  class PaintEngineFeature(CuteFlags, number='unsigned int'):
    """
    The flags enum 'QPaintEngine::PaintEngineFeature' of Qt, with the 20
    names Qt gives in it. Qt names the type of its combinations
    'QPaintEngine::PaintEngineFeatures'.
    """

    PrimitiveTransform = 0x1
    PatternTransform = 0x2
    PixmapTransform = 0x4
    PatternBrush = 0x8
    LinearGradientFill = 0x10
    RadialGradientFill = 0x20
    ConicalGradientFill = 0x40
    AlphaBlend = 0x80
    PorterDuff = 0x100
    PainterPaths = 0x200
    Antialiasing = 0x400
    BrushStroke = 0x800
    ConstantOpacity = 0x1000
    MaskedBrush = 0x2000
    PerspectiveTransform = 0x4000
    BlendModes = 0x8000
    ObjectBoundingModeGradients = 0x10000
    RasterOpModes = 0x20000
    PaintOutsidePaintEvent = 0x20000000
    AllFeatures = 0xffffffff

  PaintEngineFeatures = PaintEngineFeature

  class PolygonDrawMode(CuteNum):
    """
    The enum 'QPaintEngine::PolygonDrawMode' of Qt, with the 4 names Qt gives
    in it.
    """

    OddEvenMode = Kee[int](0)
    WindingMode = Kee[int](1)
    ConvexMode = Kee[int](2)
    PolylineMode = Kee[int](3)

  class Type(CuteNum):
    """
    The enum 'QPaintEngine::Type' of Qt, with the 19 names Qt gives in it.
    """

    X11 = Kee[int](0)
    Windows = Kee[int](1)
    QuickDraw = Kee[int](2)
    CoreGraphics = Kee[int](3)
    MacPrinter = Kee[int](4)
    QWindowSystem = Kee[int](5)
    OpenGL = Kee[int](6)
    Picture = Kee[int](7)
    SVG = Kee[int](8)
    Raster = Kee[int](9)
    Direct3D = Kee[int](10)
    Pdf = Kee[int](11)
    OpenVG = Kee[int](12)
    OpenGL2 = Kee[int](13)
    PaintBuffer = Kee[int](14)
    Blitter = Kee[int](15)
    Direct2D = Kee[int](16)
    User = Kee[int](50)
    MaxUser = Kee[int](100)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPaintEngine'
  #  One Qt made goes with the device it is of, and nobody is told: it
  #  is looked for before each use (2026-12-24, the ledger's P269).
  __ugly_class__ = SoughtUgly

  #  A C++ QPaintEngine Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPaintEngine'

  #  The functions Qt calls itself that QPaintEngine is the first to declare.
  #  A class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'begin': (
          ('_ZN12QPaintEngine5beginEP12QPaintDevice',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtGui:QPaintDevice'),
           )),
      ),
      'end': (
          ('_ZN12QPaintEngine3endEv',
           ('bool', 'number', ''),
           ()),
      ),
      'updateState': (
          ('_ZN12QPaintEngine11updateStateERK17QPaintEngineState',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QPaintEngineState'),
           )),
      ),
      'drawRects': (
          ('_ZN12QPaintEngine9drawRectsEPK5QRecti',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QRect'),
               ('int', 'number', ''),
           )),
          ('_ZN12QPaintEngine9drawRectsEPK6QRectFi',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QRectF'),
               ('int', 'number', ''),
           )),
      ),
      'drawLines': (
          ('_ZN12QPaintEngine9drawLinesEPK5QLinei',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QLine'),
               ('int', 'number', ''),
           )),
          ('_ZN12QPaintEngine9drawLinesEPK6QLineFi',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QLineF'),
               ('int', 'number', ''),
           )),
      ),
      'drawEllipse': (
          ('_ZN12QPaintEngine11drawEllipseERK6QRectF',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QRectF'),
           )),
          ('_ZN12QPaintEngine11drawEllipseERK5QRect',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QRect'),
           )),
      ),
      'drawPath': (
          ('_ZN12QPaintEngine8drawPathERK12QPainterPath',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QPainterPath'),
           )),
      ),
      'drawPoints': (
          ('_ZN12QPaintEngine10drawPointsEPK7QPointFi',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QPointF'),
               ('int', 'number', ''),
           )),
          ('_ZN12QPaintEngine10drawPointsEPK6QPointi',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QPoint'),
               ('int', 'number', ''),
           )),
      ),
      'drawPolygon': (
          ('_ZN12QPaintEngine11drawPolygonEPK7QPointFiNS_15PolygonDrawModeE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QPointF'),
               ('int', 'number', ''),
               ('int', 'enum', 'QtGui:QPaintEngine.PolygonDrawMode'),
           )),
          ('_ZN12QPaintEngine11drawPolygonEPK6QPointiNS_15PolygonDrawModeE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QPoint'),
               ('int', 'number', ''),
               ('int', 'enum', 'QtGui:QPaintEngine.PolygonDrawMode'),
           )),
      ),
      'drawPixmap': (
          ('_ZN12QPaintEngine10drawPixmapERK6QRectFRK7QPixmapS2_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QRectF'),
               ('address', 'value', 'QtGui:QPixmap'),
               ('address', 'value', 'QtCore:QRectF'),
           )),
      ),
      'drawTextItem': (
          ('_ZN12QPaintEngine12drawTextItemERK7QPointFRK9QTextItem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QPointF'),
               ('address', 'value', 'QtGui:QTextItem'),
           )),
      ),
      'drawTiledPixmap': (
          ('_ZN12QPaintEngine15drawTiledPixmapERK6QRectFRK7QPixmapRK7QPoint'
           'F',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QRectF'),
               ('address', 'value', 'QtGui:QPixmap'),
               ('address', 'value', 'QtCore:QPointF'),
           )),
      ),
      'drawImage': (
          ('_ZN12QPaintEngine9drawImageERK6QRectFRK6QImageS2_6QFlagsIN2Qt19'
           'ImageConversionFlagEE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QRectF'),
               ('address', 'value', 'QtGui:QImage'),
               ('address', 'value', 'QtCore:QRectF'),
               ('int', 'flags', 'QtCore:Qt.ImageConversionFlag'),
           )),
      ),
      'coordinateOffset': (
          ('_ZNK12QPaintEngine16coordinateOffsetEv',
           ('address', 'value', 'QtCore:QPoint'),
           ()),
      ),
      'type': (
          ('_ZNK12QPaintEngine4typeEv',
           ('int', 'enum', 'QtGui:QPaintEngine.Type'),
           ()),
      ),
      'createPixmap': (
          ('_ZN12QPaintEngine12createPixmapE5QSize',
           ('address', 'value', 'QtGui:QPixmap'),
           (
               ('address', 'value', 'QtCore:QSize'),
           )),
      ),
      'createPixmapFromImage': (
          ('_ZN12QPaintEngine21createPixmapFromImageE6QImage6QFlagsIN2Qt19I'
           'mageConversionFlagEE',
           ('address', 'value', 'QtGui:QPixmap'),
           (
               ('address', 'value', 'QtGui:QImage'),
               ('int', 'flags', 'QtCore:Qt.ImageConversionFlag'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPaintEngine, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  state = Field()
  gccaps = Field()
  active = Field()
  selfDestruct = Field()
  extended = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @state.GET
  def _getState(self) -> Optional[QPaintEngineState]:
    """
    Reads Qt's data member 'QPaintEngineState * QPaintEngine::state'.
    """
    #  reads the data member QPaintEngineState * QPaintEngine::state
    address = self.uglySide.call('ritual_get_12QPaintEngine5state')
    from . import QPaintEngineState
    return QPaintEngineState._cuteAt(address)

  @gccaps.GET
  def _getGccaps(self) -> PaintEngineFeatures:
    """
    Reads Qt's data member 'QPaintEngine::PaintEngineFeatures
    QPaintEngine::gccaps'.
    """
    #  reads the data member PaintEngineFeatures QPaintEngine::gccaps
    return QPaintEngine.PaintEngineFeatures(self.uglySide.call(
        'ritual_get_12QPaintEngine6gccaps',
    ))

  @active.GET
  def _getActive(self) -> int:
    """
    Reads Qt's data member 'uint QPaintEngine::active'.
    """
    #  reads the data member uint QPaintEngine::active
    return self.uglySide.call('ritual_get_12QPaintEngine6active')

  @selfDestruct.GET
  def _getSelfDestruct(self) -> int:
    """
    Reads Qt's data member 'uint QPaintEngine::selfDestruct'.
    """
    #  reads the data member uint QPaintEngine::selfDestruct
    return self.uglySide.call('ritual_get_12QPaintEngine12selfDestruct')

  @extended.GET
  def _getExtended(self) -> int:
    """
    Reads Qt's data member 'uint QPaintEngine::extended'.
    """
    #  reads the data member uint QPaintEngine::extended
    return self.uglySide.call('ritual_get_12QPaintEngine8extended')

  def isActive(self) -> bool:
    """
    Calls Qt's 'bool QPaintEngine::isActive() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#isActive
    """
    #  bool QPaintEngine::isActive() const
    return self.uglySide.call('ritual_ZNK12QPaintEngine8isActiveEv')

  def paintDevice(self) -> Optional[QPaintDevice]:
    """
    Calls Qt's 'QPaintDevice *QPaintEngine::paintDevice() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#paintDevice

    Returns
    -------

    Optional[QPaintDevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPaintDevice *QPaintEngine::paintDevice() const
    address = self.uglySide.call('ritual_ZNK12QPaintEngine11paintDeviceEv')
    from . import QPaintDevice
    return QPaintDevice._cuteAt(address)

  def systemClip(self) -> QRegion:
    """
    Calls Qt's 'QRegion QPaintEngine::systemClip() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#systemClip

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QPaintEngine::systemClip() const
    address = self.uglySide.call('ritual_ZNK12QPaintEngine10systemClipEv')
    from . import QRegion
    return QRegion._cuteOwning(address)

  def systemRect(self) -> QRect:
    """
    Calls Qt's 'QRect QPaintEngine::systemRect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#systemRect

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QPaintEngine::systemRect() const
    address = self.uglySide.call('ritual_ZNK12QPaintEngine10systemRectEv')
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def coordinateOffset(self) -> QPoint:
    """
    Calls Qt's 'QPoint QPaintEngine::coordinateOffset() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#coordinateOffset

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QPaintEngine::coordinateOffset() const
    ritual = 'ritual_ZNK12QPaintEngine16coordinateOffsetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12QPaintEngine16coordinateOffsetEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  @AbstractCute
  def type(self) -> Type:
    """
    Qt's 'Type QPaintEngine::type() const', an abstract method: a class built
    on QPaintEngine writes it, and Qt calls what it wrote. No object is made
    of a class that leaves it unwritten; see 'AbstractCute'. Called on an
    eldritch object, one Qt made of a class of its own that writes the method
    in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#type

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QPaintEngine, as
      'super().type()': Qt has no 'type' of its own to run.
    """
    #  Type QPaintEngine::type() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QPaintEngine has no 'type' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return QPaintEngine.Type(self.uglySide.call(
        'ritual_ZNK12QPaintEngine4typeEv',
    ))

  @overload(PaintEngineFeatures)
  def hasFeature(self, feature: PaintEngineFeatures) -> bool:
    """
    Calls Qt's 'bool QPaintEngine::hasFeature(PaintEngineFeatures feature)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#hasFeature

    Parameters
    ----------

    feature : PaintEngineFeatures
      Passed on as its number.
    """
    #  bool QPaintEngine::hasFeature(PaintEngineFeatures feature) const
    return self.uglySide.call(
        'ritual_ZNK12QPaintEngine10hasFeatureE6QFlagsINS_18PaintEngineFeatu'
        'reEE',
        feature.value,
    )

  def painter(self) -> Optional[QPainter]:
    """
    Calls Qt's 'QPainter *QPaintEngine::painter() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#painter

    Returns
    -------

    Optional[QPainter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPainter *QPaintEngine::painter() const
    from . import QPainter
    return self._cuteOfOwn(QPainter, 'ritual_ZNK12QPaintEngine7painterEv')

  def isExtended(self) -> bool:
    """
    Calls Qt's 'bool QPaintEngine::isExtended() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#isExtended
    """
    #  bool QPaintEngine::isExtended() const
    return self.uglySide.call('ritual_ZNK12QPaintEngine10isExtendedEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @state.SET
  def _setState(self, value: QPaintEngineState) -> None:
    """
    Writes Qt's data member 'QPaintEngineState * QPaintEngine::state'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPaintEngineState
    if not isinstance(value, (QPaintEngineState, NoneType)):
      raise TypeException('state', value, QPaintEngineState, NoneType)
    #  writes the data member QPaintEngineState * QPaintEngine::state
    self.uglySide.call(
        'ritual_set_12QPaintEngine5state', self._addressOf(value),
    )

  @gccaps.SET
  def _setGccaps(self, value: PaintEngineFeatures) -> None:
    """
    Writes Qt's data member 'QPaintEngine::PaintEngineFeatures
    QPaintEngine::gccaps'. Anything but what the member holds is refused with
    'TypeException'.
    """
    if not isinstance(value, QPaintEngine.PaintEngineFeatures):
      raise TypeException('gccaps', value, QPaintEngine.PaintEngineFeatures)
    #  writes the data member PaintEngineFeatures QPaintEngine::gccaps
    self.uglySide.call('ritual_set_12QPaintEngine6gccaps', value.value)

  @active.SET
  def _setActive(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QPaintEngine::active'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('active', value, int)
    #  writes the data member uint QPaintEngine::active
    self.uglySide.call('ritual_set_12QPaintEngine6active', value)

  @selfDestruct.SET
  def _setSelfDestruct(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QPaintEngine::selfDestruct'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('selfDestruct', value, int)
    #  writes the data member uint QPaintEngine::selfDestruct
    self.uglySide.call('ritual_set_12QPaintEngine12selfDestruct', value)

  @extended.SET
  def _setExtended(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QPaintEngine::extended'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('extended', value, int)
    #  writes the data member uint QPaintEngine::extended
    self.uglySide.call('ritual_set_12QPaintEngine8extended', value)

  @overload(bool)
  def setActive(self, newState: bool) -> None:
    """
    Calls Qt's 'void QPaintEngine::setActive(bool newState)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#setActive

    Parameters
    ----------

    newState : bool
      Passed on as it is.
    """
    #  void QPaintEngine::setActive(bool newState)
    self.uglySide.call('ritual_ZN12QPaintEngine9setActiveEb', newState)

  @overload(QPaintDevice)
  @overload(NoneType)
  def setPaintDevice(self, device: Optional[QPaintDevice]) -> None:
    """
    Calls Qt's 'void QPaintEngine::setPaintDevice(QPaintDevice *device)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#setPaintDevice

    Parameters
    ----------

    device : Optional[QPaintDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPaintEngine::setPaintDevice(QPaintDevice *device)
    self.uglySide.call(
        'ritual_ZN12QPaintEngine14setPaintDeviceEP12QPaintDevice',
        self._addressOf(device, 'QPaintDevice'),
    )

  @overload(QRegion)
  def setSystemClip(self, baseClip: QRegion) -> None:
    """
    Calls Qt's 'void QPaintEngine::setSystemClip(const QRegion &baseClip)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#setSystemClip

    Parameters
    ----------

    baseClip : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  void QPaintEngine::setSystemClip(const QRegion &baseClip)
    self.uglySide.call(
        'ritual_ZN12QPaintEngine13setSystemClipERK7QRegion',
        self._valueOf(baseClip),
    )

  @overload(QRect)
  def setSystemRect(self, rect: QRect) -> None:
    """
    Calls Qt's 'void QPaintEngine::setSystemRect(const QRect &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#setSystemRect

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QPaintEngine::setSystemRect(const QRect &rect)
    self.uglySide.call(
        'ritual_ZN12QPaintEngine13setSystemRectERK5QRect',
        self._valueOf(rect),
    )

  def _needState(self) -> None:
    """Refuses a function that reads the state of the engine where it has
    none, which ended the program. Written by hand on 2026-12-24 (the
    ledger's P263)."""
    if self.uglySide.call('ritual_get_12QPaintEngine5state'):
      return
    infoSpec = """This QPaintEngine has no state: it has one while a QPainter
    paints with it, after 'painter.begin(...)'."""
    raise RuntimeError(' '.join(infoSpec.split()))

  def _needPainter(self) -> None:
    """Refuses a function of an engine of Qt's own that draws, or ends what
    was begun, while no QPainter paints with it: Qt draws on what is not
    there, which ended the program. Written by hand on 2026-12-26 (the
    ledger's P329)."""
    if self.uglySide.isOurs() or self.isActive():
      return
    infoSpec = """No QPainter paints with this QPaintEngine: it draws after
    'painter.begin(...)' of one on its device, and until 'painter.end()'."""
    raise RuntimeError(' '.join(infoSpec.split()))

  def _needDevice(self, device: Optional[QPaintDevice]) -> None:
    """Refuses a device that is of another engine: Qt takes it for one of the
    class the engine draws on, without a look. Written by hand on 2026-12-26
    (the ledger's P329)."""
    if device is not None and self._addressOf(
        device.paintEngine()) == self._addressOf(self):
      return
    infoSpec = """This QPaintEngine is of another device: it begins on the
    one whose 'paintEngine()' it is, as 'painter.begin(...)' has it do."""
    raise ValueError(' '.join(infoSpec.split()))

  @staticmethod
  def _notBelowNone(count: int, name: str) -> None:
    """Refuses a count below 0, which Qt counts down for ever. Written by
    hand on 2026-12-24 (the ledger's P263)."""
    if count < 0:
      raise ValueError("'%s' is %d, and cannot be below 0." % (name, count))

  @overload(DirtyFlags)
  def setDirty(self, df: DirtyFlags) -> None:
    """
    Calls Qt's 'void QPaintEngine::setDirty(DirtyFlags df)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#setDirty

    Parameters
    ----------

    df : DirtyFlags
      Passed on as its number.

    Raises
    ------

    RuntimeError
      The engine has no state, as while no QPainter paints with it.
    """
    self._needState()
    #  void QPaintEngine::setDirty(DirtyFlags df)
    self.uglySide.call(
        'ritual_ZN12QPaintEngine8setDirtyE6QFlagsINS_9DirtyFlagEE', df.value,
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
  @overload(PaintEngineFeatures)
  def __init__(
      self,
      features: PaintEngineFeatures = PaintEngineFeatures(),
  ) -> None:
    """
    Notes what was given, for Qt's
    'QPaintEngine::QPaintEngine(PaintEngineFeatures features)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#QPaintEngine

    Parameters
    ----------

    features : PaintEngineFeatures
      Passed on as its number. May be left out, as in Qt: it is then
      PaintEngineFeatures().
    """
    #  QPaintEngine::QPaintEngine(PaintEngineFeatures features)
    self._noteCreation(QPaintEngine, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN12QPaintEngineC1E6QFlagsINS_18PaintEngineFeatureEE',
        features.value,
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _cuteOf(
      cls, address: Optional[int], device: CuteMixin,
  ) -> Optional[QPaintEngine]:
    """
    Gives the cute object standing for the paint engine of a device that Qt
    removes with the device, as that of a QImage, a QPixmap or a QPicture.
    Written by hand on 2026-12-15: 'QPixmap(8, 8).paintEngine().type()' ended
    the program, as the pixmap was gone before 'type' was called.

    Parameters
    ----------

    address : Optional[int]
      What the ritual of 'paintEngine' gave back: an address, or None.

    device : CuteMixin
      The cute object it is the engine of.

    Returns
    -------

    Optional[QPaintEngine]
      The cute object, which holds the device from here on, or None.
    """
    engine = cls._cuteAt(address)
    if engine is None:
      return None
    if engine.__ugly_side__.isEmptied():
      #  One that is gone stood at this address before; see
      #  'QPlatformPixmap._letEngineGo'.
      engine = cls._cuteAnew(address)
    engine.__held_inside__ = device
    return engine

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

  @overload(QPaintDevice)
  @overload(NoneType)
  @AbstractCute
  def begin(self, pdev: Optional[QPaintDevice]) -> bool:
    """
    Qt's 'bool QPaintEngine::begin(QPaintDevice *pdev)', an abstract method:
    a class built on QPaintEngine writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#begin

    Parameters
    ----------

    pdev : Optional[QPaintDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QPaintEngine, as
      'super().begin(pdev)': Qt has no 'begin' of its own to run.
    """
    #  bool QPaintEngine::begin(QPaintDevice *pdev)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QPaintEngine has no 'begin' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self._needDevice(pdev)
    return self.uglySide.call(
        'ritual_ZN12QPaintEngine5beginEP12QPaintDevice',
        self._addressOf(pdev, 'QPaintDevice'),
    )

  @AbstractCute
  def end(self) -> bool:
    """
    Qt's 'bool QPaintEngine::end()', an abstract method: a class built on
    QPaintEngine writes it, and Qt calls what it wrote. No object is made of
    a class that leaves it unwritten; see 'AbstractCute'. Called on an
    eldritch object, one Qt made of a class of its own that writes the method
    in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#end

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QPaintEngine, as
      'super().end()': Qt has no 'end' of its own to run.
    """
    #  bool QPaintEngine::end()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QPaintEngine has no 'end' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self._needPainter()
    return self.uglySide.call('ritual_ZN12QPaintEngine3endEv')

  @overload(QPaintEngineState)
  @AbstractCute
  def updateState(self, state: QPaintEngineState) -> None:
    """
    Qt's 'void QPaintEngine::updateState(const QPaintEngineState &state)', an
    abstract method: a class built on QPaintEngine writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#updateState

    Parameters
    ----------

    state : QPaintEngineState
      Passed on as a value: Qt reads the C++ QPaintEngineState, which stays
      Python's own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QPaintEngine, as
      'super().updateState(state)': Qt has no 'updateState' of its own to
      run.
    """
    #  void QPaintEngine::updateState(const QPaintEngineState &state)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QPaintEngine has no 'updateState' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self._needPainter()
    self.uglySide.call(
        'ritual_ZN12QPaintEngine11updateStateERK17QPaintEngineState',
        self._valueOf(state),
    )

  @overload(QList[QRect])
  def drawRects(self, rects: QList[QRect]) -> None:
    """
    Calls Qt's 'void QPaintEngine::drawRects(const QList<QRect> &rects)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#drawRects

    Parameters
    ----------

    rects : QList[QRect]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QPaintEngine::drawRects(const QList<QRect> &rects)
    self._needPainter()
    self.uglySide.call(
        'ritual_listed_ZN12QPaintEngine9drawRectsEPK5QRecti',
        self._valueOf(rects),
    )

  @overload(QList[QRectF])
  def drawRects(self, rects: QList[QRectF]) -> None:
    """
    Calls Qt's 'void QPaintEngine::drawRects(const QList<QRectF> &rects)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#drawRects

    Parameters
    ----------

    rects : QList[QRectF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QPaintEngine::drawRects(const QList<QRectF> &rects)
    self._needPainter()
    self.uglySide.call(
        'ritual_listed_ZN12QPaintEngine9drawRectsEPK6QRectFi',
        self._valueOf(rects),
    )

  @overload(QRect, int)
  @overload(NoneType, int)
  def drawRects(self, rects: Optional[QRect], rectCount: int) -> None:
    """
    Calls Qt's 'void QPaintEngine::drawRects(const QRect *rects, int
    rectCount)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#drawRects

    Parameters
    ----------

    rects : Optional[QRect]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rectCount : int
      Passed on as it is.

    Raises
    ------

    ValueError
      'rectCount' is above 1 where 'rects' is one QRect a program made, or
      above 0 where it is None: Qt reads so many from there on. Or it is
      below 0: Qt counts it down to 0 and never gets there.
    """
    #  void QPaintEngine::drawRects(const QRect *rects, int rectCount)
    self._needPainter()
    self._notBelowNone(rectCount, 'rectCount')
    self._oneThere(rects, rectCount, 'QPaintEngine::drawRects')
    self.uglySide.call(
        'ritual_own_ZN12QPaintEngine9drawRectsEPK5QRecti',
        self._addressOf(rects), rectCount,
    )

  @overload(QRectF, int)
  def drawRects(self, rects: Optional[QRectF], rectCount: int) -> None:
    """
    Calls Qt's 'void QPaintEngine::drawRects(const QRectF *rects, int
    rectCount)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#drawRects

    Parameters
    ----------

    rects : Optional[QRectF]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rectCount : int
      Passed on as it is.

    Raises
    ------

    ValueError
      'rectCount' is above 1 where 'rects' is one QRectF a program made, or
      above 0 where it is None: Qt reads so many from there on. Or it is
      below 0: Qt counts it down to 0 and never gets there.
    """
    #  void QPaintEngine::drawRects(const QRectF *rects, int rectCount)
    self._needPainter()
    self._notBelowNone(rectCount, 'rectCount')
    self._oneThere(rects, rectCount, 'QPaintEngine::drawRects')
    self.uglySide.call(
        'ritual_own_ZN12QPaintEngine9drawRectsEPK6QRectFi',
        self._addressOf(rects), rectCount,
    )

  @overload(QList[QLine])
  def drawLines(self, lines: QList[QLine]) -> None:
    """
    Calls Qt's 'void QPaintEngine::drawLines(const QList<QLine> &lines)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#drawLines

    Parameters
    ----------

    lines : QList[QLine]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QPaintEngine::drawLines(const QList<QLine> &lines)
    self._needPainter()
    self.uglySide.call(
        'ritual_listed_ZN12QPaintEngine9drawLinesEPK5QLinei',
        self._valueOf(lines),
    )

  @overload(QList[QLineF])
  def drawLines(self, lines: QList[QLineF]) -> None:
    """
    Calls Qt's 'void QPaintEngine::drawLines(const QList<QLineF> &lines)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#drawLines

    Parameters
    ----------

    lines : QList[QLineF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QPaintEngine::drawLines(const QList<QLineF> &lines)
    self._needPainter()
    self.uglySide.call(
        'ritual_listed_ZN12QPaintEngine9drawLinesEPK6QLineFi',
        self._valueOf(lines),
    )

  @overload(QLine, int)
  @overload(NoneType, int)
  def drawLines(self, lines: Optional[QLine], lineCount: int) -> None:
    """
    Calls Qt's 'void QPaintEngine::drawLines(const QLine *lines, int
    lineCount)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#drawLines

    Parameters
    ----------

    lines : Optional[QLine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    lineCount : int
      Passed on as it is.

    Raises
    ------

    ValueError
      'lineCount' is above 1 where 'lines' is one QLine a program made, or
      above 0 where it is None: Qt reads so many from there on. Or it is
      below 0: Qt counts it down to 0 and never gets there.
    """
    #  void QPaintEngine::drawLines(const QLine *lines, int lineCount)
    self._needPainter()
    self._notBelowNone(lineCount, 'lineCount')
    self._oneThere(lines, lineCount, 'QPaintEngine::drawLines')
    self.uglySide.call(
        'ritual_own_ZN12QPaintEngine9drawLinesEPK5QLinei',
        self._addressOf(lines), lineCount,
    )

  @overload(QLineF, int)
  def drawLines(self, lines: Optional[QLineF], lineCount: int) -> None:
    """
    Calls Qt's 'void QPaintEngine::drawLines(const QLineF *lines, int
    lineCount)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#drawLines

    Parameters
    ----------

    lines : Optional[QLineF]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    lineCount : int
      Passed on as it is.

    Raises
    ------

    ValueError
      'lineCount' is above 1 where 'lines' is one QLineF a program made, or
      above 0 where it is None: Qt reads so many from there on. Or it is
      below 0: Qt counts it down to 0 and never gets there.
    """
    #  void QPaintEngine::drawLines(const QLineF *lines, int lineCount)
    self._needPainter()
    self._notBelowNone(lineCount, 'lineCount')
    self._oneThere(lines, lineCount, 'QPaintEngine::drawLines')
    self.uglySide.call(
        'ritual_own_ZN12QPaintEngine9drawLinesEPK6QLineFi',
        self._addressOf(lines), lineCount,
    )

  @overload(QRectF)
  def drawEllipse(self, r: QRectF) -> None:
    """
    Calls Qt's 'void QPaintEngine::drawEllipse(const QRectF &r)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#drawEllipse

    Parameters
    ----------

    r : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QPaintEngine::drawEllipse(const QRectF &r)
    self._needPainter()
    ritual = 'ritual_ZN12QPaintEngine11drawEllipseERK6QRectF'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QPaintEngine11drawEllipseERK6QRectF'
    self.uglySide.call(ritual, self._valueOf(r))

  @overload(QRect)
  def drawEllipse(self, r: QRect) -> None:
    """
    Calls Qt's 'void QPaintEngine::drawEllipse(const QRect &r)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#drawEllipse

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QPaintEngine::drawEllipse(const QRect &r)
    self._needPainter()
    ritual = 'ritual_ZN12QPaintEngine11drawEllipseERK5QRect'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QPaintEngine11drawEllipseERK5QRect'
    self.uglySide.call(ritual, self._valueOf(r))

  @overload(QPainterPath)
  def drawPath(self, path: QPainterPath) -> None:
    """
    Calls Qt's 'void QPaintEngine::drawPath(const QPainterPath &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#drawPath

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.
    """
    #  void QPaintEngine::drawPath(const QPainterPath &path)
    self._needPainter()
    ritual = 'ritual_ZN12QPaintEngine8drawPathERK12QPainterPath'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QPaintEngine8drawPathERK12QPainterPath'
    self.uglySide.call(ritual, self._valueOf(path))

  @overload(QList[QPointF])
  def drawPoints(self, points: QList[QPointF]) -> None:
    """
    Calls Qt's 'void QPaintEngine::drawPoints(const QList<QPointF> &points)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#drawPoints

    Parameters
    ----------

    points : QList[QPointF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QPaintEngine::drawPoints(const QList<QPointF> &points)
    self._needPainter()
    self.uglySide.call(
        'ritual_listed_ZN12QPaintEngine10drawPointsEPK7QPointFi',
        self._valueOf(points),
    )

  @overload(QList[QPoint])
  def drawPoints(self, points: QList[QPoint]) -> None:
    """
    Calls Qt's 'void QPaintEngine::drawPoints(const QList<QPoint> &points)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#drawPoints

    Parameters
    ----------

    points : QList[QPoint]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QPaintEngine::drawPoints(const QList<QPoint> &points)
    self._needPainter()
    self.uglySide.call(
        'ritual_listed_ZN12QPaintEngine10drawPointsEPK6QPointi',
        self._valueOf(points),
    )

  @overload(QPointF, int)
  @overload(NoneType, int)
  def drawPoints(self, points: Optional[QPointF], pointCount: int) -> None:
    """
    Calls Qt's 'void QPaintEngine::drawPoints(const QPointF *points, int
    pointCount)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#drawPoints

    Parameters
    ----------

    points : Optional[QPointF]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pointCount : int
      Passed on as it is.

    Raises
    ------

    ValueError
      'pointCount' is above 1 where 'points' is one QPointF a program made,
      or above 0 where it is None: Qt reads so many from there on.
    """
    #  void QPaintEngine::drawPoints(const QPointF *points, int pointCount)
    self._needPainter()
    self._notBelowNone(pointCount, 'pointCount')
    self._oneThere(points, pointCount, 'QPaintEngine::drawPoints')
    self.uglySide.call(
        'ritual_own_ZN12QPaintEngine10drawPointsEPK7QPointFi',
        self._addressOf(points), pointCount,
    )

  @overload(QPoint, int)
  def drawPoints(self, points: Optional[QPoint], pointCount: int) -> None:
    """
    Calls Qt's 'void QPaintEngine::drawPoints(const QPoint *points, int
    pointCount)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#drawPoints

    Parameters
    ----------

    points : Optional[QPoint]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pointCount : int
      Passed on as it is.

    Raises
    ------

    ValueError
      'pointCount' is above 1 where 'points' is one QPoint a program made, or
      above 0 where it is None: Qt reads so many from there on. Or it is
      below 0: Qt counts it down to 0 and never gets there.
    """
    #  void QPaintEngine::drawPoints(const QPoint *points, int pointCount)
    self._needPainter()
    self._notBelowNone(pointCount, 'pointCount')
    self._oneThere(points, pointCount, 'QPaintEngine::drawPoints')
    self.uglySide.call(
        'ritual_own_ZN12QPaintEngine10drawPointsEPK6QPointi',
        self._addressOf(points), pointCount,
    )

  @overload(QList[QPointF], PolygonDrawMode)
  def drawPolygon(
      self,
      points: QList[QPointF],
      mode: PolygonDrawMode,
  ) -> None:
    """
    Calls Qt's 'void QPaintEngine::drawPolygon(const QList<QPointF> &points,
    PolygonDrawMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#drawPolygon

    Parameters
    ----------

    points : QList[QPointF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    mode : PolygonDrawMode
      Passed on as its number.
    """
    #  void QPaintEngine::drawPolygon(const QList<QPointF> &points,
    #      PolygonDrawMode mode)
    self._needPainter()
    self.uglySide.call(
        'ritual_listed_ZN12QPaintEngine11drawPolygonEPK7QPointFiNS_15Polygo'
        'nDrawModeE',
        self._valueOf(points), mode.value,
    )

  @overload(QList[QPoint], PolygonDrawMode)
  def drawPolygon(
      self,
      points: QList[QPoint],
      mode: PolygonDrawMode,
  ) -> None:
    """
    Calls Qt's 'void QPaintEngine::drawPolygon(const QList<QPoint> &points,
    PolygonDrawMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#drawPolygon

    Parameters
    ----------

    points : QList[QPoint]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    mode : PolygonDrawMode
      Passed on as its number.
    """
    #  void QPaintEngine::drawPolygon(const QList<QPoint> &points,
    #      PolygonDrawMode mode)
    self._needPainter()
    self.uglySide.call(
        'ritual_listed_ZN12QPaintEngine11drawPolygonEPK6QPointiNS_15Polygon'
        'DrawModeE',
        self._valueOf(points), mode.value,
    )

  @overload(QPointF, int, PolygonDrawMode)
  @overload(NoneType, int, PolygonDrawMode)
  def drawPolygon(
      self,
      points: Optional[QPointF],
      pointCount: int,
      mode: PolygonDrawMode,
  ) -> None:
    """
    Calls Qt's 'void QPaintEngine::drawPolygon(const QPointF *points, int
    pointCount, PolygonDrawMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#drawPolygon

    Parameters
    ----------

    points : Optional[QPointF]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pointCount : int
      Passed on as it is.

    mode : PolygonDrawMode
      Passed on as its number.

    Raises
    ------

    ValueError
      'pointCount' is above 1 where 'points' is one QPointF a program made,
      or above 0 where it is None: Qt reads so many from there on.
    """
    #  void QPaintEngine::drawPolygon(const QPointF *points, int pointCount,
    #      PolygonDrawMode mode)
    self._needPainter()
    self._oneThere(points, pointCount, 'QPaintEngine::drawPolygon')
    self.uglySide.call(
        'ritual_own_ZN12QPaintEngine11drawPolygonEPK7QPointFiNS_15PolygonDr'
        'awModeE',
        self._addressOf(points), pointCount, mode.value,
    )

  @overload(QPoint, int, PolygonDrawMode)
  def drawPolygon(
      self,
      points: Optional[QPoint],
      pointCount: int,
      mode: PolygonDrawMode,
  ) -> None:
    """
    Calls Qt's 'void QPaintEngine::drawPolygon(const QPoint *points, int
    pointCount, PolygonDrawMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#drawPolygon

    Parameters
    ----------

    points : Optional[QPoint]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pointCount : int
      Passed on as it is.

    mode : PolygonDrawMode
      Passed on as its number.

    Raises
    ------

    ValueError
      'pointCount' is above 1 where 'points' is one QPoint a program made, or
      above 0 where it is None: Qt reads so many from there on. Or it is
      below 0: Qt counts it down to 0 and never gets there.
    """
    #  void QPaintEngine::drawPolygon(const QPoint *points, int pointCount,
    #      PolygonDrawMode mode)
    self._needPainter()
    self._oneThere(points, pointCount, 'QPaintEngine::drawPolygon')
    self.uglySide.call(
        'ritual_own_ZN12QPaintEngine11drawPolygonEPK6QPointiNS_15PolygonDra'
        'wModeE',
        self._addressOf(points), pointCount, mode.value,
    )

  @overload(QRectF, QPixmap, QRectF)
  @AbstractCute
  def drawPixmap(self, r: QRectF, pm: QPixmap, sr: QRectF) -> None:
    """
    Qt's 'void QPaintEngine::drawPixmap(const QRectF &r, const QPixmap &pm,
    const QRectF &sr)', an abstract method: a class built on QPaintEngine
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#drawPixmap

    Parameters
    ----------

    r : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    pm : QPixmap
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own.

    sr : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QPaintEngine, as
      'super().drawPixmap(r, pm, sr)': Qt has no 'drawPixmap' of its own to
      run.
    """
    #  void QPaintEngine::drawPixmap(const QRectF &r, const QPixmap &pm,
    #      const QRectF &sr)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QPaintEngine has no 'drawPixmap' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self._needPainter()
    self.uglySide.call(
        'ritual_ZN12QPaintEngine10drawPixmapERK6QRectFRK7QPixmapS2_',
        self._valueOf(r), self._valueOf(pm), self._valueOf(sr),
    )

  @overload(QPointF, QTextItem)
  def drawTextItem(self, p: QPointF, textItem: QTextItem) -> None:
    """
    Calls Qt's 'void QPaintEngine::drawTextItem(const QPointF &p, const
    QTextItem &textItem)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#drawTextItem

    Parameters
    ----------

    p : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    textItem : QTextItem
      Passed on as a value: Qt reads the C++ QTextItem, which stays Python's
      own.
    """
    #  void QPaintEngine::drawTextItem(const QPointF &p, const QTextItem
    #      &textItem)
    self._needPainter()
    ritual = 'ritual_ZN12QPaintEngine12drawTextItemERK7QPointFRK9QTextItem'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN12QPaintEngine12drawTextItemERK7QPointFRK9QTextItem')
    self.uglySide.call(ritual, self._valueOf(p), self._valueOf(textItem))

  @overload(QRectF, QPixmap, QPointF)
  def drawTiledPixmap(self, r: QRectF, pixmap: QPixmap, s: QPointF) -> None:
    """
    Calls Qt's 'void QPaintEngine::drawTiledPixmap(const QRectF &r, const
    QPixmap &pixmap, const QPointF &s)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#drawTiledPixmap

    Parameters
    ----------

    r : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    pixmap : QPixmap
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own.

    s : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QPaintEngine::drawTiledPixmap(const QRectF &r, const QPixmap
    #      &pixmap, const QPointF &s)
    self._needPainter()
    ritual = (
        'ritual_ZN12QPaintEngine15drawTiledPixmapERK6QRectFRK7QPixmapRK7QPo'
        'intF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN12QPaintEngine15drawTiledPixmapERK6QRectFRK7QPixmap'
          'RK7QPointF')
    self.uglySide.call(
        ritual, self._valueOf(r), self._valueOf(pixmap), self._valueOf(s),
    )

  @overload(QRectF, QImage, QRectF)
  @overload(QRectF, QImage, QRectF, Qt.ImageConversionFlags)
  def drawImage(
      self,
      r: QRectF,
      pm: QImage,
      sr: QRectF,
      flags: Qt.ImageConversionFlags = Qt.ImageConversionFlags.AutoColor,
  ) -> None:
    """
    Calls Qt's 'void QPaintEngine::drawImage(const QRectF &r, const QImage
    &pm, const QRectF &sr, Qt::ImageConversionFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#drawImage

    Parameters
    ----------

    r : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    pm : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    sr : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    flags : Qt.ImageConversionFlags
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ImageConversionFlags.AutoColor.
    """
    #  void QPaintEngine::drawImage(const QRectF &r, const QImage &pm, const
    #      QRectF &sr, Qt::ImageConversionFlags flags)
    self._needPainter()
    ritual = (
        'ritual_ZN12QPaintEngine9drawImageERK6QRectFRK6QImageS2_6QFlagsIN2Q'
        't19ImageConversionFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN12QPaintEngine9drawImageERK6QRectFRK6QImageS2_6QFla'
          'gsIN2Qt19ImageConversionFlagEE')
    self.uglySide.call(
        ritual,
        self._valueOf(r), self._valueOf(pm), self._valueOf(sr), flags.value,
    )

  def fix_neg_rect(self) -> Tuple[int, int, int, int]:
    """
    Calls Qt's 'void QPaintEngine::fix_neg_rect(int *x, int *y, int *w, int
    *h)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#fix_neg_rect

    Returns
    -------

    Tuple[int, int, int, int]
      What Qt left in 'x', 'y', 'w' and 'h', in that order.
    """
    #  void QPaintEngine::fix_neg_rect(int *x, int *y, int *w, int *h)
    x = ctypes.c_int()
    y = ctypes.c_int()
    w = ctypes.c_int()
    h = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN12QPaintEngine12fix_neg_rectEPiS0_S0_S0_',
        ctypes.addressof(x), ctypes.addressof(y), ctypes.addressof(w),
        ctypes.addressof(h),
    )
    return x.value, y.value, w.value, h.value

  @overload(DirtyFlags)
  def testDirty(self, df: DirtyFlags) -> bool:
    """
    Calls Qt's 'bool QPaintEngine::testDirty(DirtyFlags df)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#testDirty

    Parameters
    ----------

    df : DirtyFlags
      Passed on as its number.

    Raises
    ------

    RuntimeError
      The engine has no state, as while no QPainter paints with it.
    """
    self._needState()
    #  bool QPaintEngine::testDirty(DirtyFlags df)
    return self.uglySide.call(
        'ritual_ZN12QPaintEngine9testDirtyE6QFlagsINS_9DirtyFlagEE',
        df.value,
    )

  @overload(DirtyFlags)
  def clearDirty(self, df: DirtyFlags) -> None:
    """
    Calls Qt's 'void QPaintEngine::clearDirty(DirtyFlags df)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#clearDirty

    Parameters
    ----------

    df : DirtyFlags
      Passed on as its number.

    Raises
    ------

    RuntimeError
      The engine has no state, as while no QPainter paints with it.
    """
    self._needState()
    #  void QPaintEngine::clearDirty(DirtyFlags df)
    self.uglySide.call(
        'ritual_ZN12QPaintEngine10clearDirtyE6QFlagsINS_9DirtyFlagEE',
        df.value,
    )

  def syncState(self) -> None:
    """
    Calls Qt's 'void QPaintEngine::syncState()'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#syncState

    Raises
    ------

    RuntimeError
      The engine has no state, as while no QPainter paints with it.
    """
    self._needState()
    #  void QPaintEngine::syncState()
    self.uglySide.call('ritual_ZN12QPaintEngine9syncStateEv')

  @overload(QSize)
  def createPixmap(self, size: QSize) -> QPixmap:
    """
    Calls Qt's 'QPixmap QPaintEngine::createPixmap(QSize size)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengine.html#createPixmap

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    Returns
    -------

    QPixmap
      A new cute QPixmap around the copy Qt gave back. Python owns it.
    """
    #  QPixmap QPaintEngine::createPixmap(QSize size)
    ritual = 'ritual_ZN12QPaintEngine12createPixmapE5QSize'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QPaintEngine12createPixmapE5QSize'
    address = self.uglySide.call(ritual, self._valueOf(size))
    from . import QPixmap
    return QPixmap._cuteOwning(address)

  @overload(QImage)
  @overload(QImage, Qt.ImageConversionFlags)
  def createPixmapFromImage(
      self,
      image: QImage,
      flags: Qt.ImageConversionFlags = Qt.ImageConversionFlags.AutoColor,
  ) -> QPixmap:
    """
    Calls Qt's 'QPixmap QPaintEngine::createPixmapFromImage(QImage image,
    Qt::ImageConversionFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpaintengine.html#createPixmapFromImage

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    flags : Qt.ImageConversionFlags
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ImageConversionFlags.AutoColor.

    Returns
    -------

    QPixmap
      A new cute QPixmap around the copy Qt gave back. Python owns it.
    """
    #  QPixmap QPaintEngine::createPixmapFromImage(QImage image,
    #      Qt::ImageConversionFlags flags)
    ritual = (
        'ritual_ZN12QPaintEngine21createPixmapFromImageE6QImage6QFlagsIN2Qt'
        '19ImageConversionFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN12QPaintEngine21createPixmapFromImageE6QImage6QFlag'
          'sIN2Qt19ImageConversionFlagEE')
    address = self.uglySide.call(ritual, self._valueOf(image), flags.value)
    from . import QPixmap
    return QPixmap._cuteOwning(address)
