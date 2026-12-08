"""
QOpenGL2PaintEngineEx binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/6.12.0/QtOpenGL/private/qopenglpaintengine_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QOpenGL2PaintEngineEx to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from ..QtGui import QPaintEngine, QPaintEngineEx, QPainter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QPointF, QRectF, QSize
  from ..QtGui import QBrush, QFontEngine, QImage, QPaintDevice
  from ..QtGui import QPainterState, QPen, QPixmap, QStaticTextItem
  from ..QtGui import QTextItem, QTransform, QVectorPath
  from . import QOpenGL2PaintEngineExPrivate, QOpenGL2PaintEngineState
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBrush = WAIT['QBrush']
  QFontEngine = WAIT['QFontEngine']
  QImage = WAIT['QImage']
  QPaintDevice = WAIT['QPaintDevice']
  QPainterState = WAIT['QPainterState']
  QPen = WAIT['QPen']
  QPixmap = WAIT['QPixmap']
  QPointF = WAIT['QPointF']
  QRectF = WAIT['QRectF']
  QSize = WAIT['QSize']
  QStaticTextItem = WAIT['QStaticTextItem']
  QTextItem = WAIT['QTextItem']
  QTransform = WAIT['QTransform']
  QVectorPath = WAIT['QVectorPath']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpenGL2PaintEngineEx(QPaintEngineEx):
  """
  The cute side of Qt's QOpenGL2PaintEngineEx: a plain Python object standing
  in front of one C++ QOpenGL2PaintEngineEx.

  It is built on the cute 'QPaintEngineEx', as Qt's QOpenGL2PaintEngineEx is
  built on Qt's QPaintEngineEx, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QOpenGL2PaintEngineEx that has a ritual and that
  Python can call so far, 31 names in all: 'd_func', 'begin', 'ensureActive',
  'end', 'clipEnabledChanged', 'penChanged', 'brushChanged',
  'brushOriginChanged', 'opacityChanged', 'compositionModeChanged',
  'renderHintsChanged', 'transformChanged', 'drawPixmap',
  'drawPixmapFragments', 'drawImage', 'drawTextItem', 'fill', 'stroke',
  'clip', 'drawStaticTextItem', 'drawTexture', 'type', 'setState',
  'createState', 'state', 'beginNativePainting', 'endNativePainting',
  'invalidateState', 'isNativePaintingActive',
  'requiresPretransformedGlyphPositions', 'shouldDrawCachedGlyphs'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QOpenGL2PaintEngineExPrivate *QOpenGL2PaintEngineEx::d_func()
    const': takes in Python what 'QOpenGL2PaintEngineExPrivate
    *QOpenGL2PaintEngineEx::d_func()' takes.
  - Qt's 'QOpenGL2PaintEngineEx::~QOpenGL2PaintEngineEx()': the destructor:
    Python never removes a C++ QOpenGL2PaintEngineEx.
  - Qt's 'const QOpenGL2PaintEngineState *QOpenGL2PaintEngineEx::state()
    const': takes in Python what 'QOpenGL2PaintEngineState
    *QOpenGL2PaintEngineEx::state()' takes.

  What has no ritual
  ------------------

  5 of the 40 functions Qt declares: 4 forbidden; 1 cannot be called and
  cannot be called through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QOpenGL2PaintEngineEx is created at the first use, not by
    'QOpenGL2PaintEngineEx(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOpenGL2PaintEngineEx.
  - Each name of Qt's QOpenGL2PaintEngineEx that has no cute function yet,
    'setRenderTextActive', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGL2PaintEngineEx'

  #  A C++ QOpenGL2PaintEngineEx Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QOpenGL2PaintEngineEx'

  #  The functions Qt calls itself that QOpenGL2PaintEngineEx is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'drawPixmapFragments': (
          ('_ZN21QOpenGL2PaintEngineEx19drawPixmapFragmentsEPKN8QPainter14P'
           'ixmapFragmentEiRK7QPixmap6QFlagsINS0_18PixmapFragmentHintEE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPainter.PixmapFragment'),
               ('int', 'number', ''),
               ('address', 'value', 'QtGui:QPixmap'),
               ('int', 'flags', 'QtGui:QPainter.PixmapFragmentHint'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def type(self) -> QPaintEngine.Type:
    """
    Calls Qt's 'Type QOpenGL2PaintEngineEx::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopengl2paintengineex.html#type

    Returns
    -------

    QPaintEngine.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QPaintEngine.Type(number)' gives.
    """
    #  Type QOpenGL2PaintEngineEx::type() const
    ritual = 'ritual_ZNK21QOpenGL2PaintEngineEx4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK21QOpenGL2PaintEngineEx4typeEv'
    return QPaintEngine.Type(self.uglySide.call(ritual))

  @overload(QPainterState)
  @overload(NoneType)
  def createState(
      self,
      orig: Optional[QPainterState],
  ) -> Optional[QPainterState]:
    """
    Calls Qt's 'QPainterState
    *QOpenGL2PaintEngineEx::createState(QPainterState *orig) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineex.html#createState

    Parameters
    ----------

    orig : Optional[QPainterState]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QPainterState]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPainterState *QOpenGL2PaintEngineEx::createState(QPainterState *orig)
    #      const
    ritual = (
        'ritual_ZNK21QOpenGL2PaintEngineEx11createStateEP13QPainterState')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK21QOpenGL2PaintEngineEx11createStateEP13QPainterSt'
          'ate')
    address = self.uglySide.call(ritual, self._addressOf(orig))
    from ..QtGui import QPainterState
    return QPainterState._cuteAt(address)

  def isNativePaintingActive(self) -> bool:
    """
    Calls Qt's 'bool QOpenGL2PaintEngineEx::isNativePaintingActive() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineex.html#isNativePaintingActive
    """
    #  bool QOpenGL2PaintEngineEx::isNativePaintingActive() const
    return self.uglySide.call(
        'ritual_ZNK21QOpenGL2PaintEngineEx22isNativePaintingActiveEv',
    )

  @overload(QFontEngine, QTransform)
  @overload(NoneType, QTransform)
  def requiresPretransformedGlyphPositions(
      self,
      a0: Optional[QFontEngine],
      a1: QTransform,
  ) -> bool:
    """
    Calls Qt's 'bool
    QOpenGL2PaintEngineEx::requiresPretransformedGlyphPositions(QFontEngine
    *a0, const QTransform &a1) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineex.html

    Parameters
    ----------

    a0 : Optional[QFontEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a1 : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  bool QOpenGL2PaintEngineEx::requiresPretransformedGlyphPositions(
    #      QFontEngine *a0, const QTransform &a1) const
    ritual = (
        'ritual_ZNK21QOpenGL2PaintEngineEx36requiresPretransformedGlyphPosi'
        'tionsEP11QFontEngineRK10QTransform')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK21QOpenGL2PaintEngineEx36requiresPretransformedGly'
          'phPositionsEP11QFontEngineRK10QTransform')
    return self.uglySide.call(ritual, self._addressOf(a0), self._valueOf(a1))

  @overload(QFontEngine, QTransform)
  @overload(NoneType, QTransform)
  def shouldDrawCachedGlyphs(
      self,
      fontEngine: Optional[QFontEngine],
      t: QTransform,
  ) -> bool:
    """
    Calls Qt's 'bool
    QOpenGL2PaintEngineEx::shouldDrawCachedGlyphs(QFontEngine *a0, const
    QTransform &a1) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineex.html#shouldDrawCachedGlyphs

    Parameters
    ----------

    fontEngine : Optional[QFontEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    t : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  bool QOpenGL2PaintEngineEx::shouldDrawCachedGlyphs(QFontEngine *a0,
    #      const QTransform &a1) const
    ritual = (
        'ritual_ZNK21QOpenGL2PaintEngineEx22shouldDrawCachedGlyphsEP11QFont'
        'EngineRK10QTransform')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK21QOpenGL2PaintEngineEx22shouldDrawCachedGlyphsEP1'
          '1QFontEngineRK10QTransform')
    return self.uglySide.call(
        ritual, self._addressOf(fontEngine), self._valueOf(t),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QPainterState)
  @overload(NoneType)
  def setState(self, s: Optional[QPainterState]) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineEx::setState(QPainterState *s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineex.html#setState

    Parameters
    ----------

    s : Optional[QPainterState]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QOpenGL2PaintEngineEx::setState(QPainterState *s)
    ritual = 'ritual_ZN21QOpenGL2PaintEngineEx8setStateEP13QPainterState'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QOpenGL2PaintEngineEx8setStateEP13QPainterState')
    self.uglySide.call(ritual, self._addressOf(s))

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
    'QOpenGL2PaintEngineEx::QOpenGL2PaintEngineEx()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineex.html#QOpenGL2PaintEngineEx
    """
    #  QOpenGL2PaintEngineEx::QOpenGL2PaintEngineEx()
    self._noteCreation(QOpenGL2PaintEngineEx, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN21QOpenGL2PaintEngineExC1Ev',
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

  def d_func(self) -> Optional[QOpenGL2PaintEngineExPrivate]:
    """
    Calls Qt's 'QOpenGL2PaintEngineExPrivate
    *QOpenGL2PaintEngineEx::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qopengl2paintengineex.html#d_func

    Returns
    -------

    Optional[QOpenGL2PaintEngineExPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGL2PaintEngineExPrivate *QOpenGL2PaintEngineEx::d_func()
    address = self.uglySide.call('ritual_ZN21QOpenGL2PaintEngineEx6d_funcEv')
    from . import QOpenGL2PaintEngineExPrivate
    return QOpenGL2PaintEngineExPrivate._cuteAt(address)

  @overload(QPaintDevice)
  @overload(NoneType)
  def begin(self, device: Optional[QPaintDevice]) -> bool:
    """
    Calls Qt's 'bool QOpenGL2PaintEngineEx::begin(QPaintDevice *device)'.

    Qt's own words: https://doc.qt.io/qt-6/qopengl2paintengineex.html#begin

    Parameters
    ----------

    device : Optional[QPaintDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QOpenGL2PaintEngineEx::begin(QPaintDevice *device)
    ritual = 'ritual_ZN21QOpenGL2PaintEngineEx5beginEP12QPaintDevice'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QOpenGL2PaintEngineEx5beginEP12QPaintDevice'
    return self.uglySide.call(
        ritual, self._addressOf(device, 'QPaintDevice'),
    )

  def ensureActive(self) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineEx::ensureActive()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineex.html#ensureActive
    """
    #  void QOpenGL2PaintEngineEx::ensureActive()
    self.uglySide.call('ritual_ZN21QOpenGL2PaintEngineEx12ensureActiveEv')

  def end(self) -> bool:
    """
    Calls Qt's 'bool QOpenGL2PaintEngineEx::end()'.

    Qt's own words: https://doc.qt.io/qt-6/qopengl2paintengineex.html#end
    """
    #  bool QOpenGL2PaintEngineEx::end()
    ritual = 'ritual_ZN21QOpenGL2PaintEngineEx3endEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QOpenGL2PaintEngineEx3endEv'
    return self.uglySide.call(ritual)

  def clipEnabledChanged(self) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineEx::clipEnabledChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineex.html#clipEnabledChanged
    """
    #  void QOpenGL2PaintEngineEx::clipEnabledChanged()
    ritual = 'ritual_ZN21QOpenGL2PaintEngineEx18clipEnabledChangedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QOpenGL2PaintEngineEx18clipEnabledChangedEv'
    self.uglySide.call(ritual)

  def penChanged(self) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineEx::penChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineex.html#penChanged
    """
    #  void QOpenGL2PaintEngineEx::penChanged()
    ritual = 'ritual_ZN21QOpenGL2PaintEngineEx10penChangedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QOpenGL2PaintEngineEx10penChangedEv'
    self.uglySide.call(ritual)

  def brushChanged(self) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineEx::brushChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineex.html#brushChanged
    """
    #  void QOpenGL2PaintEngineEx::brushChanged()
    ritual = 'ritual_ZN21QOpenGL2PaintEngineEx12brushChangedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QOpenGL2PaintEngineEx12brushChangedEv'
    self.uglySide.call(ritual)

  def brushOriginChanged(self) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineEx::brushOriginChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineex.html#brushOriginChanged
    """
    #  void QOpenGL2PaintEngineEx::brushOriginChanged()
    ritual = 'ritual_ZN21QOpenGL2PaintEngineEx18brushOriginChangedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QOpenGL2PaintEngineEx18brushOriginChangedEv'
    self.uglySide.call(ritual)

  def opacityChanged(self) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineEx::opacityChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineex.html#opacityChanged
    """
    #  void QOpenGL2PaintEngineEx::opacityChanged()
    ritual = 'ritual_ZN21QOpenGL2PaintEngineEx14opacityChangedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QOpenGL2PaintEngineEx14opacityChangedEv'
    self.uglySide.call(ritual)

  def compositionModeChanged(self) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineEx::compositionModeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineex.html#compositionModeChanged
    """
    #  void QOpenGL2PaintEngineEx::compositionModeChanged()
    ritual = 'ritual_ZN21QOpenGL2PaintEngineEx22compositionModeChangedEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QOpenGL2PaintEngineEx22compositionModeChangedEv')
    self.uglySide.call(ritual)

  def renderHintsChanged(self) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineEx::renderHintsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineex.html#renderHintsChanged
    """
    #  void QOpenGL2PaintEngineEx::renderHintsChanged()
    ritual = 'ritual_ZN21QOpenGL2PaintEngineEx18renderHintsChangedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QOpenGL2PaintEngineEx18renderHintsChangedEv'
    self.uglySide.call(ritual)

  def transformChanged(self) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineEx::transformChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineex.html#transformChanged
    """
    #  void QOpenGL2PaintEngineEx::transformChanged()
    ritual = 'ritual_ZN21QOpenGL2PaintEngineEx16transformChangedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QOpenGL2PaintEngineEx16transformChangedEv'
    self.uglySide.call(ritual)

  @overload(QRectF, QPixmap, QRectF)
  def drawPixmap(self, r: QRectF, pm: QPixmap, sr: QRectF) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineEx::drawPixmap(const QRectF &r, const
    QPixmap &pm, const QRectF &sr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineex.html#drawPixmap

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
    """
    #  void QOpenGL2PaintEngineEx::drawPixmap(const QRectF &r, const QPixmap
    #      &pm, const QRectF &sr)
    ritual = (
        'ritual_ZN21QOpenGL2PaintEngineEx10drawPixmapERK6QRectFRK7QPixmapS2'
        '_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QOpenGL2PaintEngineEx10drawPixmapERK6QRectFRK7QPi'
          'xmapS2_')
    self.uglySide.call(
        ritual, self._valueOf(r), self._valueOf(pm), self._valueOf(sr),
    )

  @overload(
      QList[QPainter.PixmapFragment], QPixmap, QPainter.PixmapFragmentHints,
  )
  def drawPixmapFragments(
      self,
      fragments: QList[QPainter.PixmapFragment],
      pixmap: QPixmap,
      hints: QPainter.PixmapFragmentHints,
  ) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineEx::drawPixmapFragments(const
    QList<QPainter::PixmapFragment> &fragments, const QPixmap &pixmap,
    QPainter::PixmapFragmentHints hints)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineex.html#drawPixmapFragments

    Parameters
    ----------

    fragments : QList[QPainter.PixmapFragment]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    pixmap : QPixmap
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own.

    hints : QPainter.PixmapFragmentHints
      Passed on as its number.
    """
    #  void QOpenGL2PaintEngineEx::drawPixmapFragments(const
    #      QList<QPainter::PixmapFragment> &fragments, const QPixmap &pixmap,
    #      QPainter::PixmapFragmentHints hints)
    self.uglySide.call(
        'ritual_listed_ZN21QOpenGL2PaintEngineEx19drawPixmapFragmentsEPKN8Q'
        'Painter14PixmapFragmentEiRK7QPixmap6QFlagsINS0_18PixmapFragmentHin'
        'tEE',
        self._valueOf(fragments), self._valueOf(pixmap), hints.value,
    )

  @overload(
      QPainter.PixmapFragment, int, QPixmap, QPainter.PixmapFragmentHints,
  )
  @overload(NoneType, int, QPixmap, QPainter.PixmapFragmentHints)
  def drawPixmapFragments(
      self,
      fragments: Optional[QPainter.PixmapFragment],
      fragmentCount: int,
      pixmap: QPixmap,
      hints: QPainter.PixmapFragmentHints,
  ) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineEx::drawPixmapFragments(const
    QPainter::PixmapFragment *fragments, int fragmentCount, const QPixmap
    &pixmap, QPainter::PixmapFragmentHints hints)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineex.html#drawPixmapFragments

    Parameters
    ----------

    fragments : Optional[QPainter.PixmapFragment]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    fragmentCount : int
      Passed on as it is.

    pixmap : QPixmap
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own.

    hints : QPainter.PixmapFragmentHints
      Passed on as its number.
    """
    #  void QOpenGL2PaintEngineEx::drawPixmapFragments(const
    #      QPainter::PixmapFragment *fragments, int fragmentCount, const
    #      QPixmap &pixmap, QPainter::PixmapFragmentHints hints)
    self.uglySide.call(
        'ritual_own_ZN21QOpenGL2PaintEngineEx19drawPixmapFragmentsEPKN8QPai'
        'nter14PixmapFragmentEiRK7QPixmap6QFlagsINS0_18PixmapFragmentHintEE',
        self._addressOf(fragments), fragmentCount, self._valueOf(pixmap),
        hints.value,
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
    Calls Qt's 'void QOpenGL2PaintEngineEx::drawImage(const QRectF &r, const
    QImage &pm, const QRectF &sr, Qt::ImageConversionFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineex.html#drawImage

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
    #  void QOpenGL2PaintEngineEx::drawImage(const QRectF &r, const QImage
    #      &pm, const QRectF &sr, Qt::ImageConversionFlags flags)
    ritual = (
        'ritual_ZN21QOpenGL2PaintEngineEx9drawImageERK6QRectFRK6QImageS2_6Q'
        'FlagsIN2Qt19ImageConversionFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QOpenGL2PaintEngineEx9drawImageERK6QRectFRK6QImag'
          'eS2_6QFlagsIN2Qt19ImageConversionFlagEE')
    self.uglySide.call(
        ritual,
        self._valueOf(r), self._valueOf(pm), self._valueOf(sr), flags.value,
    )

  @overload(QPointF, QTextItem)
  def drawTextItem(self, p: QPointF, textItem: QTextItem) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineEx::drawTextItem(const QPointF &p,
    const QTextItem &textItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineex.html#drawTextItem

    Parameters
    ----------

    p : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    textItem : QTextItem
      Passed on as a value: Qt reads the C++ QTextItem, which stays Python's
      own.
    """
    #  void QOpenGL2PaintEngineEx::drawTextItem(const QPointF &p, const
    #      QTextItem &textItem)
    ritual = (
        'ritual_ZN21QOpenGL2PaintEngineEx12drawTextItemERK7QPointFRK9QTextI'
        'tem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QOpenGL2PaintEngineEx12drawTextItemERK7QPointFRK9'
          'QTextItem')
    self.uglySide.call(
        ritual, self._valueOf(p, 'QPointF'), self._valueOf(textItem),
    )

  @overload(QVectorPath, QBrush)
  def fill(self, path: QVectorPath, brush: QBrush) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineEx::fill(const QVectorPath &path,
    const QBrush &brush)'.

    Qt's own words: https://doc.qt.io/qt-6/qopengl2paintengineex.html#fill

    Parameters
    ----------

    path : QVectorPath
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    brush : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.
    """
    #  void QOpenGL2PaintEngineEx::fill(const QVectorPath &path, const QBrush
    #      &brush)
    ritual = 'ritual_ZN21QOpenGL2PaintEngineEx4fillERK11QVectorPathRK6QBrush'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QOpenGL2PaintEngineEx4fillERK11QVectorPathRK6QBru'
          'sh')
    self.uglySide.call(ritual, self._addressOf(path), self._valueOf(brush))

  @overload(QVectorPath, QPen)
  def stroke(self, path: QVectorPath, pen: QPen) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineEx::stroke(const QVectorPath &path,
    const QPen &pen)'.

    Qt's own words: https://doc.qt.io/qt-6/qopengl2paintengineex.html#stroke

    Parameters
    ----------

    path : QVectorPath
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    pen : QPen
      Passed on as a value: Qt reads the C++ QPen, which stays Python's own.
    """
    #  void QOpenGL2PaintEngineEx::stroke(const QVectorPath &path, const QPen
    #      &pen)
    ritual = 'ritual_ZN21QOpenGL2PaintEngineEx6strokeERK11QVectorPathRK4QPen'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QOpenGL2PaintEngineEx6strokeERK11QVectorPathRK4QP'
          'en')
    self.uglySide.call(ritual, self._addressOf(path), self._valueOf(pen))

  @overload(QVectorPath, Qt.ClipOperation)
  def clip(self, path: QVectorPath, op: Qt.ClipOperation) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineEx::clip(const QVectorPath &path,
    Qt::ClipOperation op)'.

    Qt's own words: https://doc.qt.io/qt-6/qopengl2paintengineex.html#clip

    Parameters
    ----------

    path : QVectorPath
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    op : Qt.ClipOperation
      Passed on as its number.
    """
    #  void QOpenGL2PaintEngineEx::clip(const QVectorPath &path,
    #      Qt::ClipOperation op)
    ritual = (
        'ritual_ZN21QOpenGL2PaintEngineEx4clipERK11QVectorPathN2Qt13ClipOpe'
        'rationE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QOpenGL2PaintEngineEx4clipERK11QVectorPathN2Qt13C'
          'lipOperationE')
    self.uglySide.call(ritual, self._addressOf(path), op.value)

  @overload(QStaticTextItem)
  @overload(NoneType)
  def drawStaticTextItem(self, textItem: Optional[QStaticTextItem]) -> None:
    """
    Calls Qt's 'void
    QOpenGL2PaintEngineEx::drawStaticTextItem(QStaticTextItem *textItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineex.html#drawStaticTextItem

    Parameters
    ----------

    textItem : Optional[QStaticTextItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QOpenGL2PaintEngineEx::drawStaticTextItem(QStaticTextItem
    #      *textItem)
    ritual = (
        'ritual_ZN21QOpenGL2PaintEngineEx18drawStaticTextItemEP15QStaticTex'
        'tItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QOpenGL2PaintEngineEx18drawStaticTextItemEP15QSta'
          'ticTextItem')
    self.uglySide.call(ritual, self._addressOf(textItem))

  @overload(QRectF, int, QSize, QRectF)
  def drawTexture(
      self,
      r: QRectF,
      textureId: int,
      size: QSize,
      sr: QRectF,
  ) -> bool:
    """
    Calls Qt's 'bool QOpenGL2PaintEngineEx::drawTexture(const QRectF &r,
    GLuint textureId, const QSize &size, const QRectF &sr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineex.html#drawTexture

    Parameters
    ----------

    r : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    textureId : int
      Passed on as it is.

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    sr : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  bool QOpenGL2PaintEngineEx::drawTexture(const QRectF &r, GLuint
    #      textureId, const QSize &size, const QRectF &sr)
    return self.uglySide.call(
        'ritual_ZN21QOpenGL2PaintEngineEx11drawTextureERK6QRectFjRK5QSizeS2'
        '_',
        self._valueOf(r), textureId, self._valueOf(size), self._valueOf(sr),
    )

  def state(self) -> Optional[QOpenGL2PaintEngineState]:
    """
    Calls Qt's 'QOpenGL2PaintEngineState *QOpenGL2PaintEngineEx::state()'.

    Qt's own words: https://doc.qt.io/qt-6/qopengl2paintengineex.html#state

    Returns
    -------

    Optional[QOpenGL2PaintEngineState]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGL2PaintEngineState *QOpenGL2PaintEngineEx::state()
    address = self.uglySide.call('ritual_ZN21QOpenGL2PaintEngineEx5stateEv')
    from . import QOpenGL2PaintEngineState
    return QOpenGL2PaintEngineState._cuteAt(address)

  def beginNativePainting(self) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineEx::beginNativePainting()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineex.html#beginNativePainting
    """
    #  void QOpenGL2PaintEngineEx::beginNativePainting()
    ritual = 'ritual_ZN21QOpenGL2PaintEngineEx19beginNativePaintingEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QOpenGL2PaintEngineEx19beginNativePaintingEv'
    self.uglySide.call(ritual)

  def endNativePainting(self) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineEx::endNativePainting()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineex.html#endNativePainting
    """
    #  void QOpenGL2PaintEngineEx::endNativePainting()
    ritual = 'ritual_ZN21QOpenGL2PaintEngineEx17endNativePaintingEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QOpenGL2PaintEngineEx17endNativePaintingEv'
    self.uglySide.call(ritual)

  def invalidateState(self) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineEx::invalidateState()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineex.html#invalidateState
    """
    #  void QOpenGL2PaintEngineEx::invalidateState()
    self.uglySide.call('ritual_ZN21QOpenGL2PaintEngineEx15invalidateStateEv')

  @staticmethod
  def setRenderTextActive(*__, **_) -> Never:
    """
    Qt's 'void QOpenGL2PaintEngineEx::setRenderTextActive(bool a0)': cannot
    be called and cannot be called through the meta-object and cannot be
    copied: no header file has its code, Qt's source does not mark it or its
    class for use from outside Qt or writes it 'inline' or nowhere, and it is
    no signal, slot or invokable function giving back nothing, of a class
    built on QObject, and Qt's source has no code for it that could be told
    from the rest.
    """
    raise NotImplementedError(
        "'QOpenGL2PaintEngineEx.setRenderTextActive' has no cute function "
        "yet. Qt's 'void QOpenGL2PaintEngineEx::setRenderTextActive(bool "
        "a0)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
