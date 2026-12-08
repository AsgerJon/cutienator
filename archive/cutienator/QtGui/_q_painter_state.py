"""
QPainterState binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpainter_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QPainterState to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import Qt, QList
from . import QPaintEngineState, QPainter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPainterState(QPaintEngineState):
  """
  The cute side of Qt's QPainterState: a plain Python object standing in
  front of one C++ QPainterState.

  It is built on the cute 'QPaintEngineState', as Qt's QPainterState is built
  on Qt's QPaintEngineState, and has everything that class has.

  C++ hands a QPainterState around as a copy, so every C++ QPainterState
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPainterState that has a ritual and that Python can
  call so far, 1 name in all: 'init'. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QPainterState that Python can read
  are attributes, 32 in all: 'brushOrigin', 'font', 'deviceFont', 'pen',
  'brush', 'bgBrush', 'clipRegion', 'clipPath', 'clipOperation',
  'renderHints', 'clipInfo', 'worldMatrix', 'matrix', 'redirectionMatrix',
  'wx', 'wy', 'ww', 'wh', 'vx', 'vy', 'vw', 'vh', 'opacity', 'WxF', 'VxF',
  'clipEnabled', 'bgMode', 'painter', 'layoutDirection', 'composition_mode',
  'emulationSpecifier', 'changeFlags'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPainterState::~QPainterState()': the destructor: Python removes
    its C++ QPainterState by it, and has no other use for it.
  - Qt's 'QPainterState::QPainterState(const QPainterState &other)': takes in
    Python what 'QPainterState::QPainterState(const QPainterState *s)' takes.

  What to expect
  --------------

  - The C++ QPainterState is created at the first use, not by
    'QPainterState(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPainterState back gives a copy the ritual made for
    Python, in a new cute QPainterState.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPainterState'

  #  Qt's '~QPainterState()'. Naming it makes this a value class: Python owns
  #  every C++ QPainterState behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QPainterStateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPainterState, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  brushOrigin = Field()
  font = Field()
  deviceFont = Field()
  pen = Field()
  brush = Field()
  bgBrush = Field()
  clipRegion = Field()
  clipPath = Field()
  clipOperation = Field()
  renderHints = Field()
  clipInfo = Field()
  worldMatrix = Field()
  matrix = Field()
  redirectionMatrix = Field()
  wx = Field()
  wy = Field()
  ww = Field()
  wh = Field()
  vx = Field()
  vy = Field()
  vw = Field()
  vh = Field()
  opacity = Field()
  WxF = Field()
  VxF = Field()
  clipEnabled = Field()
  bgMode = Field()
  painter = Field()
  layoutDirection = Field()
  composition_mode = Field()
  emulationSpecifier = Field()
  changeFlags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @brushOrigin.GET
  def _getBrushOrigin(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QPainterState::brushOrigin' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPainterState. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF QPainterState::brushOrigin
    address = self.uglySide.call('ritual_get_13QPainterState11brushOrigin')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @font.GET
  def _getFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QPainterState::font' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QPainterState. It keeps this object alive while it is held.
    """
    #  reads the data member QFont QPainterState::font
    address = self.uglySide.call('ritual_get_13QPainterState4font')
    from . import QFont
    return QFont._cuteInside(address, self)

  @deviceFont.GET
  def _getDeviceFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QPainterState::deviceFont' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QPainterState. It keeps this object alive while it is held.
    """
    #  reads the data member QFont QPainterState::deviceFont
    address = self.uglySide.call('ritual_get_13QPainterState10deviceFont')
    from . import QFont
    return QFont._cuteInside(address, self)

  @pen.GET
  def _getPen(self) -> QPen:
    """
    Reads Qt's data member 'QPen QPainterState::pen' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QPainterState. It keeps this object alive while it is held.
    """
    #  reads the data member QPen QPainterState::pen
    address = self.uglySide.call('ritual_get_13QPainterState3pen')
    from . import QPen
    return QPen._cuteInside(address, self)

  @brush.GET
  def _getBrush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QPainterState::brush' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QPainterState. It keeps this object alive while it is held.
    """
    #  reads the data member QBrush QPainterState::brush
    address = self.uglySide.call('ritual_get_13QPainterState5brush')
    from . import QBrush
    return QBrush._cuteInside(address, self)

  @bgBrush.GET
  def _getBgBrush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QPainterState::bgBrush' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QPainterState. It keeps this object alive while it is held.
    """
    #  reads the data member QBrush QPainterState::bgBrush
    address = self.uglySide.call('ritual_get_13QPainterState7bgBrush')
    from . import QBrush
    return QBrush._cuteInside(address, self)

  @clipRegion.GET
  def _getClipRegion(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion QPainterState::clipRegion' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QPainterState. It keeps this object alive while it is held.
    """
    #  reads the data member QRegion QPainterState::clipRegion
    address = self.uglySide.call('ritual_get_13QPainterState10clipRegion')
    from . import QRegion
    return QRegion._cuteInside(address, self)

  @clipPath.GET
  def _getClipPath(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath QPainterState::clipPath' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPainterState. It keeps this object alive while it is held.
    """
    #  reads the data member QPainterPath QPainterState::clipPath
    address = self.uglySide.call('ritual_get_13QPainterState8clipPath')
    from . import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @clipOperation.GET
  def _getClipOperation(self) -> Qt.ClipOperation:
    """
    Reads Qt's data member 'Qt::ClipOperation QPainterState::clipOperation'.
    """
    #  reads the data member Qt::ClipOperation QPainterState::clipOperation
    return Qt.ClipOperation(self.uglySide.call(
        'ritual_get_13QPainterState13clipOperation',
    ))

  @renderHints.GET
  def _getRenderHints(self) -> QPainter.RenderHints:
    """
    Reads Qt's data member 'QPainter::RenderHints
    QPainterState::renderHints'.
    """
    #  reads the data member QPainter::RenderHints QPainterState::renderHints
    return QPainter.RenderHints(self.uglySide.call(
        'ritual_get_13QPainterState11renderHints',
    ))

  @clipInfo.GET
  def _getClipInfo(self) -> QList[QPainterClipInfo]:
    """
    Reads Qt's data member 'QList<QPainterClipInfo> QPainterState::clipInfo'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QPainterState. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QPainterClipInfo> QPainterState::clipInfo
    address = self.uglySide.call('ritual_get_13QPainterState8clipInfo')
    from . import QPainterClipInfo
    return QList[QPainterClipInfo]._cuteInside(address, self)

  @worldMatrix.GET
  def _getWorldMatrix(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform QPainterState::worldMatrix' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPainterState. It keeps this object alive while it is held.
    """
    #  reads the data member QTransform QPainterState::worldMatrix
    address = self.uglySide.call('ritual_get_13QPainterState11worldMatrix')
    from . import QTransform
    return QTransform._cuteInside(address, self)

  @matrix.GET
  def _getMatrix(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform QPainterState::matrix' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QPainterState. It keeps this object alive while it is held.
    """
    #  reads the data member QTransform QPainterState::matrix
    address = self.uglySide.call('ritual_get_13QPainterState6matrix')
    from . import QTransform
    return QTransform._cuteInside(address, self)

  @redirectionMatrix.GET
  def _getRedirectionMatrix(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform QPainterState::redirectionMatrix' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPainterState. It keeps this object alive while
    it is held.
    """
    #  reads the data member QTransform QPainterState::redirectionMatrix
    address = self.uglySide.call(
        'ritual_get_13QPainterState17redirectionMatrix',
    )
    from . import QTransform
    return QTransform._cuteInside(address, self)

  @wx.GET
  def _getWx(self) -> int:
    """
    Reads Qt's data member 'int QPainterState::wx'.
    """
    #  reads the data member int QPainterState::wx
    return self.uglySide.call('ritual_get_13QPainterState2wx')

  @wy.GET
  def _getWy(self) -> int:
    """
    Reads Qt's data member 'int QPainterState::wy'.
    """
    #  reads the data member int QPainterState::wy
    return self.uglySide.call('ritual_get_13QPainterState2wy')

  @ww.GET
  def _getWw(self) -> int:
    """
    Reads Qt's data member 'int QPainterState::ww'.
    """
    #  reads the data member int QPainterState::ww
    return self.uglySide.call('ritual_get_13QPainterState2ww')

  @wh.GET
  def _getWh(self) -> int:
    """
    Reads Qt's data member 'int QPainterState::wh'.
    """
    #  reads the data member int QPainterState::wh
    return self.uglySide.call('ritual_get_13QPainterState2wh')

  @vx.GET
  def _getVx(self) -> int:
    """
    Reads Qt's data member 'int QPainterState::vx'.
    """
    #  reads the data member int QPainterState::vx
    return self.uglySide.call('ritual_get_13QPainterState2vx')

  @vy.GET
  def _getVy(self) -> int:
    """
    Reads Qt's data member 'int QPainterState::vy'.
    """
    #  reads the data member int QPainterState::vy
    return self.uglySide.call('ritual_get_13QPainterState2vy')

  @vw.GET
  def _getVw(self) -> int:
    """
    Reads Qt's data member 'int QPainterState::vw'.
    """
    #  reads the data member int QPainterState::vw
    return self.uglySide.call('ritual_get_13QPainterState2vw')

  @vh.GET
  def _getVh(self) -> int:
    """
    Reads Qt's data member 'int QPainterState::vh'.
    """
    #  reads the data member int QPainterState::vh
    return self.uglySide.call('ritual_get_13QPainterState2vh')

  @opacity.GET
  def _getOpacity(self) -> float:
    """
    Reads Qt's data member 'qreal QPainterState::opacity'.
    """
    #  reads the data member qreal QPainterState::opacity
    return self.uglySide.call('ritual_get_13QPainterState7opacity')

  @WxF.GET
  def _getWxF(self) -> int:
    """
    Reads Qt's data member 'uint QPainterState::WxF'.
    """
    #  reads the data member uint QPainterState::WxF
    return self.uglySide.call('ritual_get_13QPainterState3WxF')

  @VxF.GET
  def _getVxF(self) -> int:
    """
    Reads Qt's data member 'uint QPainterState::VxF'.
    """
    #  reads the data member uint QPainterState::VxF
    return self.uglySide.call('ritual_get_13QPainterState3VxF')

  @clipEnabled.GET
  def _getClipEnabled(self) -> int:
    """
    Reads Qt's data member 'uint QPainterState::clipEnabled'.
    """
    #  reads the data member uint QPainterState::clipEnabled
    return self.uglySide.call('ritual_get_13QPainterState11clipEnabled')

  @bgMode.GET
  def _getBgMode(self) -> Qt.BGMode:
    """
    Reads Qt's data member 'Qt::BGMode QPainterState::bgMode'.
    """
    #  reads the data member Qt::BGMode QPainterState::bgMode
    return Qt.BGMode(self.uglySide.call('ritual_get_13QPainterState6bgMode'))

  @painter.GET
  def _getPainter(self) -> Optional[QPainter]:
    """
    Reads Qt's data member 'QPainter * QPainterState::painter'.
    """
    #  reads the data member QPainter * QPainterState::painter
    address = self.uglySide.call('ritual_get_13QPainterState7painter')
    return QPainter._cuteAt(address)

  @layoutDirection.GET
  def _getLayoutDirection(self) -> Qt.LayoutDirection:
    """
    Reads Qt's data member 'Qt::LayoutDirection
    QPainterState::layoutDirection'.
    """
    #  reads the data member Qt::LayoutDirection
    #      QPainterState::layoutDirection
    return Qt.LayoutDirection(self.uglySide.call(
        'ritual_get_13QPainterState15layoutDirection',
    ))

  @composition_mode.GET
  def _getComposition_mode(self) -> QPainter.CompositionMode:
    """
    Reads Qt's data member 'QPainter::CompositionMode
    QPainterState::composition_mode'.
    """
    #  reads the data member QPainter::CompositionMode
    #      QPainterState::composition_mode
    return QPainter.CompositionMode(self.uglySide.call(
        'ritual_get_13QPainterState16composition_mode',
    ))

  @emulationSpecifier.GET
  def _getEmulationSpecifier(self) -> int:
    """
    Reads Qt's data member 'uint QPainterState::emulationSpecifier'.
    """
    #  reads the data member uint QPainterState::emulationSpecifier
    return self.uglySide.call(
        'ritual_get_13QPainterState18emulationSpecifier',
    )

  @changeFlags.GET
  def _getChangeFlags(self) -> int:
    """
    Reads Qt's data member 'uint QPainterState::changeFlags'.
    """
    #  reads the data member uint QPainterState::changeFlags
    return self.uglySide.call('ritual_get_13QPainterState11changeFlags')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @brushOrigin.SET
  def _setBrushOrigin(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QPainterState::brushOrigin'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('brushOrigin', value, QPointF)
    #  writes the data member QPointF QPainterState::brushOrigin
    self.uglySide.call(
        'ritual_set_13QPainterState11brushOrigin',
        self._valueOf(value, 'QPointF'),
    )

  @font.SET
  def _setFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QPainterState::font'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QFont
    if not isinstance(value, QFont):
      raise TypeException('font', value, QFont)
    #  writes the data member QFont QPainterState::font
    self.uglySide.call(
        'ritual_set_13QPainterState4font', self._valueOf(value),
    )

  @deviceFont.SET
  def _setDeviceFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QPainterState::deviceFont'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QFont
    if not isinstance(value, QFont):
      raise TypeException('deviceFont', value, QFont)
    #  writes the data member QFont QPainterState::deviceFont
    self.uglySide.call(
        'ritual_set_13QPainterState10deviceFont', self._valueOf(value),
    )

  @pen.SET
  def _setPen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen QPainterState::pen'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QPen
    if not isinstance(value, QPen):
      raise TypeException('pen', value, QPen)
    #  writes the data member QPen QPainterState::pen
    self.uglySide.call(
        'ritual_set_13QPainterState3pen', self._valueOf(value),
    )

  @brush.SET
  def _setBrush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QPainterState::brush'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('brush', value, QBrush)
    #  writes the data member QBrush QPainterState::brush
    self.uglySide.call(
        'ritual_set_13QPainterState5brush', self._valueOf(value),
    )

  @bgBrush.SET
  def _setBgBrush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QPainterState::bgBrush'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('bgBrush', value, QBrush)
    #  writes the data member QBrush QPainterState::bgBrush
    self.uglySide.call(
        'ritual_set_13QPainterState7bgBrush', self._valueOf(value),
    )

  @clipRegion.SET
  def _setClipRegion(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion QPainterState::clipRegion'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('clipRegion', value, QRegion)
    #  writes the data member QRegion QPainterState::clipRegion
    self.uglySide.call(
        'ritual_set_13QPainterState10clipRegion', self._valueOf(value),
    )

  @clipPath.SET
  def _setClipPath(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath QPainterState::clipPath'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('clipPath', value, QPainterPath)
    #  writes the data member QPainterPath QPainterState::clipPath
    self.uglySide.call(
        'ritual_set_13QPainterState8clipPath', self._valueOf(value),
    )

  @clipOperation.SET
  def _setClipOperation(self, value: Qt.ClipOperation) -> None:
    """
    Writes Qt's data member 'Qt::ClipOperation QPainterState::clipOperation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.ClipOperation):
      raise TypeException('clipOperation', value, Qt.ClipOperation)
    #  writes the data member Qt::ClipOperation QPainterState::clipOperation
    self.uglySide.call(
        'ritual_set_13QPainterState13clipOperation', value.value,
    )

  @renderHints.SET
  def _setRenderHints(self, value: QPainter.RenderHints) -> None:
    """
    Writes Qt's data member 'QPainter::RenderHints
    QPainterState::renderHints'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QPainter.RenderHints):
      raise TypeException('renderHints', value, QPainter.RenderHints)
    #  writes the data member QPainter::RenderHints
    #      QPainterState::renderHints
    self.uglySide.call(
        'ritual_set_13QPainterState11renderHints', value.value,
    )

  @clipInfo.SET
  def _setClipInfo(self, value: QList[QPainterClipInfo]) -> None:
    """
    Writes Qt's data member 'QList<QPainterClipInfo>
    QPainterState::clipInfo'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QPainterClipInfo
    if isinstance(value, (list, tuple)):
      value = QList[QPainterClipInfo](value)
    if not isinstance(value, QList[QPainterClipInfo]):
      raise TypeException('clipInfo', value, QList[QPainterClipInfo])
    #  writes the data member QList<QPainterClipInfo> QPainterState::clipInfo
    self.uglySide.call(
        'ritual_set_13QPainterState8clipInfo', self._valueOf(value),
    )

  @worldMatrix.SET
  def _setWorldMatrix(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform QPainterState::worldMatrix'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('worldMatrix', value, QTransform)
    #  writes the data member QTransform QPainterState::worldMatrix
    self.uglySide.call(
        'ritual_set_13QPainterState11worldMatrix', self._valueOf(value),
    )

  @matrix.SET
  def _setMatrix(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform QPainterState::matrix'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('matrix', value, QTransform)
    #  writes the data member QTransform QPainterState::matrix
    self.uglySide.call(
        'ritual_set_13QPainterState6matrix', self._valueOf(value),
    )

  @redirectionMatrix.SET
  def _setRedirectionMatrix(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform QPainterState::redirectionMatrix'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('redirectionMatrix', value, QTransform)
    #  writes the data member QTransform QPainterState::redirectionMatrix
    self.uglySide.call(
        'ritual_set_13QPainterState17redirectionMatrix',
        self._valueOf(value),
    )

  @wx.SET
  def _setWx(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPainterState::wx'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('wx', value, int)
    #  writes the data member int QPainterState::wx
    self.uglySide.call('ritual_set_13QPainterState2wx', value)

  @wy.SET
  def _setWy(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPainterState::wy'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('wy', value, int)
    #  writes the data member int QPainterState::wy
    self.uglySide.call('ritual_set_13QPainterState2wy', value)

  @ww.SET
  def _setWw(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPainterState::ww'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ww', value, int)
    #  writes the data member int QPainterState::ww
    self.uglySide.call('ritual_set_13QPainterState2ww', value)

  @wh.SET
  def _setWh(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPainterState::wh'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('wh', value, int)
    #  writes the data member int QPainterState::wh
    self.uglySide.call('ritual_set_13QPainterState2wh', value)

  @vx.SET
  def _setVx(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPainterState::vx'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('vx', value, int)
    #  writes the data member int QPainterState::vx
    self.uglySide.call('ritual_set_13QPainterState2vx', value)

  @vy.SET
  def _setVy(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPainterState::vy'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('vy', value, int)
    #  writes the data member int QPainterState::vy
    self.uglySide.call('ritual_set_13QPainterState2vy', value)

  @vw.SET
  def _setVw(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPainterState::vw'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('vw', value, int)
    #  writes the data member int QPainterState::vw
    self.uglySide.call('ritual_set_13QPainterState2vw', value)

  @vh.SET
  def _setVh(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPainterState::vh'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('vh', value, int)
    #  writes the data member int QPainterState::vh
    self.uglySide.call('ritual_set_13QPainterState2vh', value)

  @opacity.SET
  def _setOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPainterState::opacity'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('opacity', value, int, float)
    #  writes the data member qreal QPainterState::opacity
    self.uglySide.call('ritual_set_13QPainterState7opacity', value)

  @WxF.SET
  def _setWxF(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QPainterState::WxF'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('WxF', value, int)
    #  writes the data member uint QPainterState::WxF
    self.uglySide.call('ritual_set_13QPainterState3WxF', value)

  @VxF.SET
  def _setVxF(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QPainterState::VxF'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('VxF', value, int)
    #  writes the data member uint QPainterState::VxF
    self.uglySide.call('ritual_set_13QPainterState3VxF', value)

  @clipEnabled.SET
  def _setClipEnabled(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QPainterState::clipEnabled'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('clipEnabled', value, int)
    #  writes the data member uint QPainterState::clipEnabled
    self.uglySide.call('ritual_set_13QPainterState11clipEnabled', value)

  @bgMode.SET
  def _setBgMode(self, value: Qt.BGMode) -> None:
    """
    Writes Qt's data member 'Qt::BGMode QPainterState::bgMode'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.BGMode):
      raise TypeException('bgMode', value, Qt.BGMode)
    #  writes the data member Qt::BGMode QPainterState::bgMode
    self.uglySide.call('ritual_set_13QPainterState6bgMode', value.value)

  @painter.SET
  def _setPainter(self, value: QPainter) -> None:
    """
    Writes Qt's data member 'QPainter * QPainterState::painter'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QPainter, NoneType)):
      raise TypeException('painter', value, QPainter, NoneType)
    #  writes the data member QPainter * QPainterState::painter
    self.uglySide.call(
        'ritual_set_13QPainterState7painter', self._addressOf(value),
    )

  @layoutDirection.SET
  def _setLayoutDirection(self, value: Qt.LayoutDirection) -> None:
    """
    Writes Qt's data member 'Qt::LayoutDirection
    QPainterState::layoutDirection'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.LayoutDirection):
      raise TypeException('layoutDirection', value, Qt.LayoutDirection)
    #  writes the data member Qt::LayoutDirection
    #      QPainterState::layoutDirection
    self.uglySide.call(
        'ritual_set_13QPainterState15layoutDirection', value.value,
    )

  @composition_mode.SET
  def _setComposition_mode(self, value: QPainter.CompositionMode) -> None:
    """
    Writes Qt's data member 'QPainter::CompositionMode
    QPainterState::composition_mode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QPainter.CompositionMode):
      raise TypeException(
          'composition_mode', value, QPainter.CompositionMode)
    #  writes the data member QPainter::CompositionMode
    #      QPainterState::composition_mode
    self.uglySide.call(
        'ritual_set_13QPainterState16composition_mode', value.value,
    )

  @emulationSpecifier.SET
  def _setEmulationSpecifier(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QPainterState::emulationSpecifier'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('emulationSpecifier', value, int)
    #  writes the data member uint QPainterState::emulationSpecifier
    self.uglySide.call(
        'ritual_set_13QPainterState18emulationSpecifier', value,
    )

  @changeFlags.SET
  def _setChangeFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QPainterState::changeFlags'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('changeFlags', value, int)
    #  writes the data member uint QPainterState::changeFlags
    self.uglySide.call('ritual_set_13QPainterState11changeFlags', value)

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
    Notes what was given, for Qt's 'QPainterState::QPainterState()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpainterstate.html#QPainterState
    """
    #  QPainterState::QPainterState()
    self._noteCreation(QPainterState, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN13QPainterStateC1Ev',
    ))

  @overload(THIS)
  @overload(NoneType)
  def __init__(self, s: Optional[QPainterState]) -> None:
    """
    Notes what was given, for Qt's 'QPainterState::QPainterState(const
    QPainterState *s)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpainterstate.html#QPainterState

    Parameters
    ----------

    s : Optional[QPainterState]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QPainterState::QPainterState(const QPainterState *s)
    self._noteCreation(QPainterState, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN13QPainterStateC1EPKS_', self._addressOf(s),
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

  @overload(QPainter)
  @overload(NoneType)
  def init(self, p: Optional[QPainter]) -> None:
    """
    Calls Qt's 'void QPainterState::init(QPainter *p)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterstate.html#init

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPainterState::init(QPainter *p)
    self.uglySide.call(
        'ritual_ZN13QPainterState4initEP8QPainter', self._addressOf(p),
    )
