"""
QAlphaPaintEnginePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPrintSupport/6.12.0/QtPrintSupport/private/qpaintengine_alpha_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QAlphaPaintEnginePrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtGui import QPaintEngine, QPaintEnginePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QRectF
  from ..QtGui import QPainter, QPainterPath
  from . import QAlphaPaintEngine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QPainterPath = WAIT['QPainterPath']
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAlphaPaintEnginePrivate(QPaintEnginePrivate):
  """
  The cute side of Qt's QAlphaPaintEnginePrivate: a plain Python object
  standing in front of one C++ QAlphaPaintEnginePrivate.

  It is built on the cute 'QPaintEnginePrivate', as Qt's
  QAlphaPaintEnginePrivate is built on Qt's QPaintEnginePrivate, and has
  everything that class has.

  C++ hands a QAlphaPaintEnginePrivate around as a copy, so every C++
  QAlphaPaintEnginePrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QAlphaPaintEnginePrivate that has a ritual and that
  Python can call so far, 8 names in all: 'q_func', 'addAlphaRect',
  'addDirtyRect', 'canSeeTroughBackground', 'addPenWidth', 'drawAlphaImage',
  'fullyContained', 'resetState'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QAlphaPaintEnginePrivate that Python
  can read are attributes, 22 in all: 'm_pass', 'm_pic', 'm_picengine',
  'm_picpainter', 'm_savedcaps', 'm_pdev', 'm_alphargn', 'm_cliprgn',
  'm_cachedDirtyRgn', 'm_numberOfCachedRects', 'm_dirtyRects', 'm_hasalpha',
  'm_alphaPen', 'm_alphaBrush', 'm_alphaOpacity', 'm_advancedPen',
  'm_advancedBrush', 'm_complexTransform', 'm_emulateProjectiveTransforms',
  'm_continueCall', 'm_transform', 'm_pen'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAlphaPaintEngine *QAlphaPaintEnginePrivate::q_func() const':
    takes in Python what 'QAlphaPaintEngine
    *QAlphaPaintEnginePrivate::q_func()' takes.
  - Qt's 'QAlphaPaintEnginePrivate::~QAlphaPaintEnginePrivate()': the
    destructor: Python removes its C++ QAlphaPaintEnginePrivate by it, and
    has no other use for it.

  What has no ritual
  ------------------

  1 of the 13 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QAlphaPaintEnginePrivate is created at the first use, not by
    'QAlphaPaintEnginePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QAlphaPaintEnginePrivate back gives a copy the ritual
    made for Python, in a new cute QAlphaPaintEnginePrivate.
  - Each name of Qt's QAlphaPaintEnginePrivate that has no cute function yet,
    'toRect', holds a function that raises 'NotImplementedError', and its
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
  __qt_class__ = 'QAlphaPaintEnginePrivate'

  #  A C++ QAlphaPaintEnginePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAlphaPaintEnginePrivate'

  #  Qt's '~QAlphaPaintEnginePrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QAlphaPaintEnginePrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QAlphaPaintEnginePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAlphaPaintEnginePrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_pass = Field()
  m_pic = Field()
  m_picengine = Field()
  m_picpainter = Field()
  m_savedcaps = Field()
  m_pdev = Field()
  m_alphargn = Field()
  m_cliprgn = Field()
  m_cachedDirtyRgn = Field()
  m_numberOfCachedRects = Field()
  m_dirtyRects = Field()
  m_hasalpha = Field()
  m_alphaPen = Field()
  m_alphaBrush = Field()
  m_alphaOpacity = Field()
  m_advancedPen = Field()
  m_advancedBrush = Field()
  m_complexTransform = Field()
  m_emulateProjectiveTransforms = Field()
  m_continueCall = Field()
  m_transform = Field()
  m_pen = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pass.GET
  def _getM_pass(self) -> int:
    """
    Reads Qt's data member 'int QAlphaPaintEnginePrivate::m_pass'.
    """
    #  reads the data member int QAlphaPaintEnginePrivate::m_pass
    return self.uglySide.call('ritual_get_24QAlphaPaintEnginePrivate6m_pass')

  @m_pic.GET
  def _getM_pic(self) -> Optional[QPicture]:
    """
    Reads Qt's data member 'QPicture * QAlphaPaintEnginePrivate::m_pic'.
    """
    #  reads the data member QPicture * QAlphaPaintEnginePrivate::m_pic
    address = self.uglySide.call(
        'ritual_get_24QAlphaPaintEnginePrivate5m_pic',
    )
    from ..QtGui import QPicture
    return QPicture._cuteAt(address)

  @m_picengine.GET
  def _getM_picengine(self) -> Optional[QPaintEngine]:
    """
    Reads Qt's data member 'QPaintEngine *
    QAlphaPaintEnginePrivate::m_picengine'.
    """
    #  reads the data member QPaintEngine *
    #      QAlphaPaintEnginePrivate::m_picengine
    address = self.uglySide.call(
        'ritual_get_24QAlphaPaintEnginePrivate11m_picengine',
    )
    return QPaintEngine._cuteAt(address)

  @m_picpainter.GET
  def _getM_picpainter(self) -> Optional[QPainter]:
    """
    Reads Qt's data member 'QPainter *
    QAlphaPaintEnginePrivate::m_picpainter'.
    """
    #  reads the data member QPainter *
    #      QAlphaPaintEnginePrivate::m_picpainter
    address = self.uglySide.call(
        'ritual_get_24QAlphaPaintEnginePrivate12m_picpainter',
    )
    from ..QtGui import QPainter
    return QPainter._cuteAt(address)

  @m_savedcaps.GET
  def _getM_savedcaps(self) -> QPaintEngine.PaintEngineFeatures:
    """
    Reads Qt's data member 'QPaintEngine::PaintEngineFeatures
    QAlphaPaintEnginePrivate::m_savedcaps'.
    """
    #  reads the data member QPaintEngine::PaintEngineFeatures
    #      QAlphaPaintEnginePrivate::m_savedcaps
    return QPaintEngine.PaintEngineFeatures(self.uglySide.call(
        'ritual_get_24QAlphaPaintEnginePrivate11m_savedcaps',
    ))

  @m_pdev.GET
  def _getM_pdev(self) -> Optional[QPaintDevice]:
    """
    Reads Qt's data member 'QPaintDevice * QAlphaPaintEnginePrivate::m_pdev'.
    """
    #  reads the data member QPaintDevice * QAlphaPaintEnginePrivate::m_pdev
    address = self.uglySide.call(
        'ritual_get_24QAlphaPaintEnginePrivate6m_pdev',
    )
    from ..QtGui import QPaintDevice
    return QPaintDevice._cuteAt(address)

  @m_alphargn.GET
  def _getM_alphargn(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion QAlphaPaintEnginePrivate::m_alphargn' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAlphaPaintEnginePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRegion QAlphaPaintEnginePrivate::m_alphargn
    address = self.uglySide.call(
        'ritual_get_24QAlphaPaintEnginePrivate10m_alphargn',
    )
    from ..QtGui import QRegion
    return QRegion._cuteInside(address, self)

  @m_cliprgn.GET
  def _getM_cliprgn(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion QAlphaPaintEnginePrivate::m_cliprgn' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAlphaPaintEnginePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRegion QAlphaPaintEnginePrivate::m_cliprgn
    address = self.uglySide.call(
        'ritual_get_24QAlphaPaintEnginePrivate9m_cliprgn',
    )
    from ..QtGui import QRegion
    return QRegion._cuteInside(address, self)

  @m_cachedDirtyRgn.GET
  def _getM_cachedDirtyRgn(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion
    QAlphaPaintEnginePrivate::m_cachedDirtyRgn' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QAlphaPaintEnginePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QRegion
    #      QAlphaPaintEnginePrivate::m_cachedDirtyRgn
    address = self.uglySide.call(
        'ritual_get_24QAlphaPaintEnginePrivate16m_cachedDirtyRgn',
    )
    from ..QtGui import QRegion
    return QRegion._cuteInside(address, self)

  @m_numberOfCachedRects.GET
  def _getM_numberOfCachedRects(self) -> int:
    """
    Reads Qt's data member 'int
    QAlphaPaintEnginePrivate::m_numberOfCachedRects'.
    """
    #  reads the data member int
    #      QAlphaPaintEnginePrivate::m_numberOfCachedRects
    return self.uglySide.call(
        'ritual_get_24QAlphaPaintEnginePrivate21m_numberOfCachedRects',
    )

  @m_dirtyRects.GET
  def _getM_dirtyRects(self) -> QList[QRect]:
    """
    Reads Qt's data member 'QList<QRect>
    QAlphaPaintEnginePrivate::m_dirtyRects' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QAlphaPaintEnginePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QRect>
    #      QAlphaPaintEnginePrivate::m_dirtyRects
    address = self.uglySide.call(
        'ritual_get_24QAlphaPaintEnginePrivate12m_dirtyRects',
    )
    from ..QtCore import QRect
    return QList[QRect]._cuteInside(address, self)

  @m_hasalpha.GET
  def _getM_hasalpha(self) -> bool:
    """
    Reads Qt's data member 'bool QAlphaPaintEnginePrivate::m_hasalpha'.
    """
    #  reads the data member bool QAlphaPaintEnginePrivate::m_hasalpha
    return self.uglySide.call(
        'ritual_get_24QAlphaPaintEnginePrivate10m_hasalpha',
    )

  @m_alphaPen.GET
  def _getM_alphaPen(self) -> bool:
    """
    Reads Qt's data member 'bool QAlphaPaintEnginePrivate::m_alphaPen'.
    """
    #  reads the data member bool QAlphaPaintEnginePrivate::m_alphaPen
    return self.uglySide.call(
        'ritual_get_24QAlphaPaintEnginePrivate10m_alphaPen',
    )

  @m_alphaBrush.GET
  def _getM_alphaBrush(self) -> bool:
    """
    Reads Qt's data member 'bool QAlphaPaintEnginePrivate::m_alphaBrush'.
    """
    #  reads the data member bool QAlphaPaintEnginePrivate::m_alphaBrush
    return self.uglySide.call(
        'ritual_get_24QAlphaPaintEnginePrivate12m_alphaBrush',
    )

  @m_alphaOpacity.GET
  def _getM_alphaOpacity(self) -> bool:
    """
    Reads Qt's data member 'bool QAlphaPaintEnginePrivate::m_alphaOpacity'.
    """
    #  reads the data member bool QAlphaPaintEnginePrivate::m_alphaOpacity
    return self.uglySide.call(
        'ritual_get_24QAlphaPaintEnginePrivate14m_alphaOpacity',
    )

  @m_advancedPen.GET
  def _getM_advancedPen(self) -> bool:
    """
    Reads Qt's data member 'bool QAlphaPaintEnginePrivate::m_advancedPen'.
    """
    #  reads the data member bool QAlphaPaintEnginePrivate::m_advancedPen
    return self.uglySide.call(
        'ritual_get_24QAlphaPaintEnginePrivate13m_advancedPen',
    )

  @m_advancedBrush.GET
  def _getM_advancedBrush(self) -> bool:
    """
    Reads Qt's data member 'bool QAlphaPaintEnginePrivate::m_advancedBrush'.
    """
    #  reads the data member bool QAlphaPaintEnginePrivate::m_advancedBrush
    return self.uglySide.call(
        'ritual_get_24QAlphaPaintEnginePrivate15m_advancedBrush',
    )

  @m_complexTransform.GET
  def _getM_complexTransform(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAlphaPaintEnginePrivate::m_complexTransform'.
    """
    #  reads the data member bool
    #      QAlphaPaintEnginePrivate::m_complexTransform
    return self.uglySide.call(
        'ritual_get_24QAlphaPaintEnginePrivate18m_complexTransform',
    )

  @m_emulateProjectiveTransforms.GET
  def _getM_emulateProjectiveTransforms(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAlphaPaintEnginePrivate::m_emulateProjectiveTransforms'.
    """
    #  reads the data member bool
    #      QAlphaPaintEnginePrivate::m_emulateProjectiveTransforms
    return self.uglySide.call(
        'ritual_get_24QAlphaPaintEnginePrivate29m_emulateProjectiveTransfor'
        'ms',
    )

  @m_continueCall.GET
  def _getM_continueCall(self) -> bool:
    """
    Reads Qt's data member 'bool QAlphaPaintEnginePrivate::m_continueCall'.
    """
    #  reads the data member bool QAlphaPaintEnginePrivate::m_continueCall
    return self.uglySide.call(
        'ritual_get_24QAlphaPaintEnginePrivate14m_continueCall',
    )

  @m_transform.GET
  def _getM_transform(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform QAlphaPaintEnginePrivate::m_transform'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QAlphaPaintEnginePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QTransform QAlphaPaintEnginePrivate::m_transform
    address = self.uglySide.call(
        'ritual_get_24QAlphaPaintEnginePrivate11m_transform',
    )
    from ..QtGui import QTransform
    return QTransform._cuteInside(address, self)

  @m_pen.GET
  def _getM_pen(self) -> QPen:
    """
    Reads Qt's data member 'QPen QAlphaPaintEnginePrivate::m_pen' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QAlphaPaintEnginePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QPen QAlphaPaintEnginePrivate::m_pen
    address = self.uglySide.call(
        'ritual_get_24QAlphaPaintEnginePrivate5m_pen',
    )
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @overload(bool, QRectF)
  def canSeeTroughBackground(
      self,
      somethingInRectHasAlpha: bool,
      rect: QRectF,
  ) -> bool:
    """
    Calls Qt's 'bool QAlphaPaintEnginePrivate::canSeeTroughBackground(bool
    somethingInRectHasAlpha, const QRectF &rect) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qalphapaintengineprivate.html

    Parameters
    ----------

    somethingInRectHasAlpha : bool
      Passed on as it is.

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  bool QAlphaPaintEnginePrivate::canSeeTroughBackground(bool
    #      somethingInRectHasAlpha, const QRectF &rect) const
    return self.uglySide.call(
        'ritual_ZNK24QAlphaPaintEnginePrivate22canSeeTroughBackgroundEbRK6Q'
        'RectF',
        somethingInRectHasAlpha, self._valueOf(rect),
    )

  @overload(QRectF)
  def fullyContained(self, rect: QRectF) -> bool:
    """
    Calls Qt's 'bool QAlphaPaintEnginePrivate::fullyContained(const QRectF
    &rect) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qalphapaintengineprivate.html#fullyContained

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  bool QAlphaPaintEnginePrivate::fullyContained(const QRectF &rect)
    #      const
    return self.uglySide.call(
        'ritual_ZNK24QAlphaPaintEnginePrivate14fullyContainedERK6QRectF',
        self._valueOf(rect),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pass.SET
  def _setM_pass(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAlphaPaintEnginePrivate::m_pass'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_pass', value, int)
    #  writes the data member int QAlphaPaintEnginePrivate::m_pass
    self.uglySide.call('ritual_set_24QAlphaPaintEnginePrivate6m_pass', value)

  @m_pic.SET
  def _setM_pic(self, value: QPicture) -> None:
    """
    Writes Qt's data member 'QPicture * QAlphaPaintEnginePrivate::m_pic'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPicture
    if not isinstance(value, (QPicture, NoneType)):
      raise TypeException('m_pic', value, QPicture, NoneType)
    #  writes the data member QPicture * QAlphaPaintEnginePrivate::m_pic
    self.uglySide.call(
        'ritual_set_24QAlphaPaintEnginePrivate5m_pic',
        self._addressOf(value),
    )

  @m_picengine.SET
  def _setM_picengine(self, value: QPaintEngine) -> None:
    """
    Writes Qt's data member 'QPaintEngine *
    QAlphaPaintEnginePrivate::m_picengine'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QPaintEngine, NoneType)):
      raise TypeException('m_picengine', value, QPaintEngine, NoneType)
    #  writes the data member QPaintEngine *
    #      QAlphaPaintEnginePrivate::m_picengine
    self.uglySide.call(
        'ritual_set_24QAlphaPaintEnginePrivate11m_picengine',
        self._addressOf(value),
    )

  @m_picpainter.SET
  def _setM_picpainter(self, value: QPainter) -> None:
    """
    Writes Qt's data member 'QPainter *
    QAlphaPaintEnginePrivate::m_picpainter'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QPainter
    if not isinstance(value, (QPainter, NoneType)):
      raise TypeException('m_picpainter', value, QPainter, NoneType)
    #  writes the data member QPainter *
    #      QAlphaPaintEnginePrivate::m_picpainter
    self.uglySide.call(
        'ritual_set_24QAlphaPaintEnginePrivate12m_picpainter',
        self._addressOf(value),
    )

  @m_savedcaps.SET
  def _setM_savedcaps(self, value: QPaintEngine.PaintEngineFeatures) -> None:
    """
    Writes Qt's data member 'QPaintEngine::PaintEngineFeatures
    QAlphaPaintEnginePrivate::m_savedcaps'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QPaintEngine.PaintEngineFeatures):
      raise TypeException(
          'm_savedcaps', value, QPaintEngine.PaintEngineFeatures)
    #  writes the data member QPaintEngine::PaintEngineFeatures
    #      QAlphaPaintEnginePrivate::m_savedcaps
    self.uglySide.call(
        'ritual_set_24QAlphaPaintEnginePrivate11m_savedcaps', value.value,
    )

  @m_pdev.SET
  def _setM_pdev(self, value: QPaintDevice) -> None:
    """
    Writes Qt's data member 'QPaintDevice *
    QAlphaPaintEnginePrivate::m_pdev'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QPaintDevice
    if not isinstance(value, (QPaintDevice, NoneType)):
      raise TypeException('m_pdev', value, QPaintDevice, NoneType)
    #  writes the data member QPaintDevice * QAlphaPaintEnginePrivate::m_pdev
    self.uglySide.call(
        'ritual_set_24QAlphaPaintEnginePrivate6m_pdev',
        self._addressOf(value, 'QPaintDevice'),
    )

  @m_alphargn.SET
  def _setM_alphargn(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion QAlphaPaintEnginePrivate::m_alphargn'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('m_alphargn', value, QRegion)
    #  writes the data member QRegion QAlphaPaintEnginePrivate::m_alphargn
    self.uglySide.call(
        'ritual_set_24QAlphaPaintEnginePrivate10m_alphargn',
        self._valueOf(value),
    )

  @m_cliprgn.SET
  def _setM_cliprgn(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion QAlphaPaintEnginePrivate::m_cliprgn'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('m_cliprgn', value, QRegion)
    #  writes the data member QRegion QAlphaPaintEnginePrivate::m_cliprgn
    self.uglySide.call(
        'ritual_set_24QAlphaPaintEnginePrivate9m_cliprgn',
        self._valueOf(value),
    )

  @m_cachedDirtyRgn.SET
  def _setM_cachedDirtyRgn(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion
    QAlphaPaintEnginePrivate::m_cachedDirtyRgn'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('m_cachedDirtyRgn', value, QRegion)
    #  writes the data member QRegion
    #      QAlphaPaintEnginePrivate::m_cachedDirtyRgn
    self.uglySide.call(
        'ritual_set_24QAlphaPaintEnginePrivate16m_cachedDirtyRgn',
        self._valueOf(value),
    )

  @m_numberOfCachedRects.SET
  def _setM_numberOfCachedRects(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QAlphaPaintEnginePrivate::m_numberOfCachedRects'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_numberOfCachedRects', value, int)
    #  writes the data member int
    #      QAlphaPaintEnginePrivate::m_numberOfCachedRects
    self.uglySide.call(
        'ritual_set_24QAlphaPaintEnginePrivate21m_numberOfCachedRects',
        value,
    )

  @m_dirtyRects.SET
  def _setM_dirtyRects(self, value: QList[QRect]) -> None:
    """
    Writes Qt's data member 'QList<QRect>
    QAlphaPaintEnginePrivate::m_dirtyRects'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if isinstance(value, (list, tuple)):
      value = QList[QRect](value)
    if not isinstance(value, QList[QRect]):
      raise TypeException('m_dirtyRects', value, QList[QRect])
    #  writes the data member QList<QRect>
    #      QAlphaPaintEnginePrivate::m_dirtyRects
    self.uglySide.call(
        'ritual_set_24QAlphaPaintEnginePrivate12m_dirtyRects',
        self._valueOf(value),
    )

  @m_hasalpha.SET
  def _setM_hasalpha(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAlphaPaintEnginePrivate::m_hasalpha'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasalpha', value, bool)
    #  writes the data member bool QAlphaPaintEnginePrivate::m_hasalpha
    self.uglySide.call(
        'ritual_set_24QAlphaPaintEnginePrivate10m_hasalpha', value,
    )

  @m_alphaPen.SET
  def _setM_alphaPen(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAlphaPaintEnginePrivate::m_alphaPen'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_alphaPen', value, bool)
    #  writes the data member bool QAlphaPaintEnginePrivate::m_alphaPen
    self.uglySide.call(
        'ritual_set_24QAlphaPaintEnginePrivate10m_alphaPen', value,
    )

  @m_alphaBrush.SET
  def _setM_alphaBrush(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAlphaPaintEnginePrivate::m_alphaBrush'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_alphaBrush', value, bool)
    #  writes the data member bool QAlphaPaintEnginePrivate::m_alphaBrush
    self.uglySide.call(
        'ritual_set_24QAlphaPaintEnginePrivate12m_alphaBrush', value,
    )

  @m_alphaOpacity.SET
  def _setM_alphaOpacity(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAlphaPaintEnginePrivate::m_alphaOpacity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_alphaOpacity', value, bool)
    #  writes the data member bool QAlphaPaintEnginePrivate::m_alphaOpacity
    self.uglySide.call(
        'ritual_set_24QAlphaPaintEnginePrivate14m_alphaOpacity', value,
    )

  @m_advancedPen.SET
  def _setM_advancedPen(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAlphaPaintEnginePrivate::m_advancedPen'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_advancedPen', value, bool)
    #  writes the data member bool QAlphaPaintEnginePrivate::m_advancedPen
    self.uglySide.call(
        'ritual_set_24QAlphaPaintEnginePrivate13m_advancedPen', value,
    )

  @m_advancedBrush.SET
  def _setM_advancedBrush(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAlphaPaintEnginePrivate::m_advancedBrush'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_advancedBrush', value, bool)
    #  writes the data member bool QAlphaPaintEnginePrivate::m_advancedBrush
    self.uglySide.call(
        'ritual_set_24QAlphaPaintEnginePrivate15m_advancedBrush', value,
    )

  @m_complexTransform.SET
  def _setM_complexTransform(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAlphaPaintEnginePrivate::m_complexTransform'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_complexTransform', value, bool)
    #  writes the data member bool
    #      QAlphaPaintEnginePrivate::m_complexTransform
    self.uglySide.call(
        'ritual_set_24QAlphaPaintEnginePrivate18m_complexTransform', value,
    )

  @m_emulateProjectiveTransforms.SET
  def _setM_emulateProjectiveTransforms(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAlphaPaintEnginePrivate::m_emulateProjectiveTransforms'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_emulateProjectiveTransforms', value, bool)
    #  writes the data member bool
    #      QAlphaPaintEnginePrivate::m_emulateProjectiveTransforms
    self.uglySide.call(
        'ritual_set_24QAlphaPaintEnginePrivate29m_emulateProjectiveTransfor'
        'ms',
        value,
    )

  @m_continueCall.SET
  def _setM_continueCall(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAlphaPaintEnginePrivate::m_continueCall'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_continueCall', value, bool)
    #  writes the data member bool QAlphaPaintEnginePrivate::m_continueCall
    self.uglySide.call(
        'ritual_set_24QAlphaPaintEnginePrivate14m_continueCall', value,
    )

  @m_transform.SET
  def _setM_transform(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform
    QAlphaPaintEnginePrivate::m_transform'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('m_transform', value, QTransform)
    #  writes the data member QTransform
    #      QAlphaPaintEnginePrivate::m_transform
    self.uglySide.call(
        'ritual_set_24QAlphaPaintEnginePrivate11m_transform',
        self._valueOf(value),
    )

  @m_pen.SET
  def _setM_pen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen QAlphaPaintEnginePrivate::m_pen'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_pen', value, QPen)
    #  writes the data member QPen QAlphaPaintEnginePrivate::m_pen
    self.uglySide.call(
        'ritual_set_24QAlphaPaintEnginePrivate5m_pen', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAlphaPaintEnginePrivate:
    """
    Gives a new QAlphaPaintEnginePrivate made by Qt's copy constructor: a C++
    QAlphaPaintEnginePrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QAlphaPaintEnginePrivate(self)

  def __deepcopy__(self, memo: dict) -> QAlphaPaintEnginePrivate:
    """As '__copy__': C++ copies a QAlphaPaintEnginePrivate whole."""
    return QAlphaPaintEnginePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QAlphaPaintEnginePrivate::QAlphaPaintEnginePrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qalphapaintengineprivate.html
    """
    #  QAlphaPaintEnginePrivate::QAlphaPaintEnginePrivate()
    self._noteCreation(QAlphaPaintEnginePrivate, lambda: Rituals.callFrom(
        'QtPrintSupport', 'ritual_ZN24QAlphaPaintEnginePrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QAlphaPaintEnginePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QAlphaPaintEnginePrivate::QAlphaPaintEnginePrivate(const
    QAlphaPaintEnginePrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qalphapaintengineprivate.html

    Parameters
    ----------

    other : QAlphaPaintEnginePrivate
      Passed on as a value: Qt reads the C++ QAlphaPaintEnginePrivate, which
      stays Python's own.
    """
    #  QAlphaPaintEnginePrivate::QAlphaPaintEnginePrivate(const
    #      QAlphaPaintEnginePrivate &other)
    self._noteCreation(QAlphaPaintEnginePrivate, lambda: Rituals.callFrom(
        'QtPrintSupport', 'ritual_ZN24QAlphaPaintEnginePrivateC1ERKS_',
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

  def q_func(self) -> Optional[QAlphaPaintEngine]:
    """
    Calls Qt's 'QAlphaPaintEngine *QAlphaPaintEnginePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qalphapaintengineprivate.html#q_func

    Returns
    -------

    Optional[QAlphaPaintEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAlphaPaintEngine *QAlphaPaintEnginePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN24QAlphaPaintEnginePrivate6q_funcEv',
    )
    from . import QAlphaPaintEngine
    return QAlphaPaintEngine._cuteAt(address)

  @overload(QRectF)
  def addAlphaRect(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QAlphaPaintEnginePrivate::addAlphaRect(const QRectF
    &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qalphapaintengineprivate.html#addAlphaRect

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QAlphaPaintEnginePrivate::addAlphaRect(const QRectF &rect)
    self.uglySide.call(
        'ritual_ZN24QAlphaPaintEnginePrivate12addAlphaRectERK6QRectF',
        self._valueOf(rect),
    )

  @overload(QRectF)
  def addDirtyRect(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QAlphaPaintEnginePrivate::addDirtyRect(const QRectF
    &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qalphapaintengineprivate.html#addDirtyRect

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QAlphaPaintEnginePrivate::addDirtyRect(const QRectF &rect)
    self.uglySide.call(
        'ritual_ZN24QAlphaPaintEnginePrivate12addDirtyRectERK6QRectF',
        self._valueOf(rect),
    )

  @overload(QPainterPath)
  def addPenWidth(self, path: QPainterPath) -> QRectF:
    """
    Calls Qt's 'QRectF QAlphaPaintEnginePrivate::addPenWidth(const
    QPainterPath &path)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qalphapaintengineprivate.html#addPenWidth

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QAlphaPaintEnginePrivate::addPenWidth(const QPainterPath &path)
    address = self.uglySide.call(
        'ritual_ZN24QAlphaPaintEnginePrivate11addPenWidthERK12QPainterPath',
        self._valueOf(path),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(QRectF)
  def drawAlphaImage(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QAlphaPaintEnginePrivate::drawAlphaImage(const QRectF
    &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qalphapaintengineprivate.html#drawAlphaImage

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QAlphaPaintEnginePrivate::drawAlphaImage(const QRectF &rect)
    self.uglySide.call(
        'ritual_ZN24QAlphaPaintEnginePrivate14drawAlphaImageERK6QRectF',
        self._valueOf(rect),
    )

  @overload(QPainter)
  @overload(NoneType)
  def resetState(self, p: Optional[QPainter]) -> None:
    """
    Calls Qt's 'void QAlphaPaintEnginePrivate::resetState(QPainter *p)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qalphapaintengineprivate.html#resetState

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAlphaPaintEnginePrivate::resetState(QPainter *p)
    self.uglySide.call(
        'ritual_ZN24QAlphaPaintEnginePrivate10resetStateEP8QPainter',
        self._addressOf(p),
    )

  @staticmethod
  def toRect(*__, **_) -> Never:
    """
    Qt's 'QRect QAlphaPaintEnginePrivate::toRect(const QRectF &rect) const':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QAlphaPaintEnginePrivate.toRect' has no cute function yet. Qt's "
        "'QRect QAlphaPaintEnginePrivate::toRect(const QRectF &rect) "
        "const': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
