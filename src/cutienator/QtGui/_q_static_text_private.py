"""
QStaticTextPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qstatictext_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QStaticTextPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QPointF
  from . import QColor, QPainter, QStaticText
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QPainter = WAIT['QPainter']
  QPointF = WAIT['QPointF']
  QStaticText = WAIT['QStaticText']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QStaticTextPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QStaticTextPrivate: a plain Python object standing in
  front of one C++ QStaticTextPrivate.

  C++ hands a QStaticTextPrivate around as a copy, so every C++
  QStaticTextPrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QStaticTextPrivate that has a ritual and that Python
  can call so far, 3 names in all: 'paintText', 'invalidate', 'get'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QStaticTextPrivate that Python can read are attributes, 15 in all: 'ref',
  'text', 'font', 'textWidth', 'actualSize', 'position', 'matrix', 'items',
  'itemCount', 'positionPool', 'textOption', 'needsRelayout',
  'useBackendOptimizations', 'textFormat', 'untransformedCoordinates'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStaticTextPrivate::~QStaticTextPrivate()': the destructor: Python
    removes its C++ QStaticTextPrivate by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 7 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QStaticTextPrivate is created at the first use, not by
    'QStaticTextPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStaticTextPrivate back gives a copy the ritual made
    for Python, in a new cute QStaticTextPrivate.
  - Each name of Qt's QStaticTextPrivate that has no cute function yet,
    'init', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QStaticText)
  @overload(NoneType)
  def get(q: Optional[QStaticText]) -> Optional[QStaticTextPrivate]:
    """
    Calls Qt's 'QStaticTextPrivate *QStaticTextPrivate::get(const QStaticText
    *q)'.

    Qt's own words: https://doc.qt.io/qt-6/qstatictextprivate.html#get

    Parameters
    ----------

    q : Optional[QStaticText]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QStaticTextPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QStaticTextPrivate *QStaticTextPrivate::get(const QStaticText *q)
    address = Rituals.call(
        'ritual_ZN18QStaticTextPrivate3getEPK11QStaticText',
        CuteMixin._addressOf(q),
    )
    return QStaticTextPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStaticTextPrivate'

  #  Qt's '~QStaticTextPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QStaticTextPrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QStaticTextPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStaticTextPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  ref = Field()
  text = Field()
  font = Field()
  textWidth = Field()
  actualSize = Field()
  position = Field()
  matrix = Field()
  items = Field()
  itemCount = Field()
  positionPool = Field()
  textOption = Field()
  needsRelayout = Field()
  useBackendOptimizations = Field()
  textFormat = Field()
  untransformedCoordinates = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.GET
  def _getRef(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QStaticTextPrivate::ref' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QStaticTextPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QAtomicInt QStaticTextPrivate::ref
    address = self.uglySide.call('ritual_get_18QStaticTextPrivate3ref')
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QStaticTextPrivate::text'.
    """
    #  reads the data member QString QStaticTextPrivate::text
    return self.uglySide.call('ritual_get_18QStaticTextPrivate4text')

  @font.GET
  def _getFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QStaticTextPrivate::font' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QStaticTextPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QFont QStaticTextPrivate::font
    address = self.uglySide.call('ritual_get_18QStaticTextPrivate4font')
    from . import QFont
    return QFont._cuteInside(address, self)

  @textWidth.GET
  def _getTextWidth(self) -> float:
    """
    Reads Qt's data member 'qreal QStaticTextPrivate::textWidth'.
    """
    #  reads the data member qreal QStaticTextPrivate::textWidth
    return self.uglySide.call('ritual_get_18QStaticTextPrivate9textWidth')

  @actualSize.GET
  def _getActualSize(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF QStaticTextPrivate::actualSize' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QStaticTextPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSizeF QStaticTextPrivate::actualSize
    address = self.uglySide.call(
        'ritual_get_18QStaticTextPrivate10actualSize',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  @position.GET
  def _getPosition(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QStaticTextPrivate::position' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QStaticTextPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF QStaticTextPrivate::position
    address = self.uglySide.call('ritual_get_18QStaticTextPrivate8position')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @matrix.GET
  def _getMatrix(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform QStaticTextPrivate::matrix' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QStaticTextPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QTransform QStaticTextPrivate::matrix
    address = self.uglySide.call('ritual_get_18QStaticTextPrivate6matrix')
    from . import QTransform
    return QTransform._cuteInside(address, self)

  @items.GET
  def _getItems(self) -> Optional[QStaticTextItem]:
    """
    Reads Qt's data member 'QStaticTextItem * QStaticTextPrivate::items'.
    """
    #  reads the data member QStaticTextItem * QStaticTextPrivate::items
    address = self.uglySide.call('ritual_get_18QStaticTextPrivate5items')
    from . import QStaticTextItem
    return QStaticTextItem._cuteAt(address)

  @itemCount.GET
  def _getItemCount(self) -> int:
    """
    Reads Qt's data member 'int QStaticTextPrivate::itemCount'.
    """
    #  reads the data member int QStaticTextPrivate::itemCount
    return self.uglySide.call('ritual_get_18QStaticTextPrivate9itemCount')

  @positionPool.GET
  def _getPositionPool(self) -> Optional[QFixedPoint]:
    """
    Reads Qt's data member 'QFixedPoint * QStaticTextPrivate::positionPool'.
    """
    #  reads the data member QFixedPoint * QStaticTextPrivate::positionPool
    address = self.uglySide.call(
        'ritual_get_18QStaticTextPrivate12positionPool',
    )
    from . import QFixedPoint
    return QFixedPoint._cuteAt(address)

  @textOption.GET
  def _getTextOption(self) -> QTextOption:
    """
    Reads Qt's data member 'QTextOption QStaticTextPrivate::textOption' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QStaticTextPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QTextOption QStaticTextPrivate::textOption
    address = self.uglySide.call(
        'ritual_get_18QStaticTextPrivate10textOption',
    )
    from . import QTextOption
    return QTextOption._cuteInside(address, self)

  @needsRelayout.GET
  def _getNeedsRelayout(self) -> int:
    """
    Reads Qt's data member 'unsigned char QStaticTextPrivate::needsRelayout'.
    """
    #  reads the data member unsigned char QStaticTextPrivate::needsRelayout
    return self.uglySide.call(
        'ritual_get_18QStaticTextPrivate13needsRelayout',
    )

  @useBackendOptimizations.GET
  def _getUseBackendOptimizations(self) -> int:
    """
    Reads Qt's data member 'unsigned char
    QStaticTextPrivate::useBackendOptimizations'.
    """
    #  reads the data member unsigned char
    #      QStaticTextPrivate::useBackendOptimizations
    return self.uglySide.call(
        'ritual_get_18QStaticTextPrivate23useBackendOptimizations',
    )

  @textFormat.GET
  def _getTextFormat(self) -> int:
    """
    Reads Qt's data member 'unsigned char QStaticTextPrivate::textFormat'.
    """
    #  reads the data member unsigned char QStaticTextPrivate::textFormat
    return self.uglySide.call('ritual_get_18QStaticTextPrivate10textFormat')

  @untransformedCoordinates.GET
  def _getUntransformedCoordinates(self) -> int:
    """
    Reads Qt's data member 'unsigned char
    QStaticTextPrivate::untransformedCoordinates'.
    """
    #  reads the data member unsigned char
    #      QStaticTextPrivate::untransformedCoordinates
    return self.uglySide.call(
        'ritual_get_18QStaticTextPrivate24untransformedCoordinates',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.SET
  def _setRef(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QStaticTextPrivate::ref'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('ref', value, QAtomicInt)
    #  writes the data member QAtomicInt QStaticTextPrivate::ref
    self.uglySide.call(
        'ritual_set_18QStaticTextPrivate3ref', self._valueOf(value),
    )

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QStaticTextPrivate::text'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QStaticTextPrivate::text
    self.uglySide.call('ritual_set_18QStaticTextPrivate4text', value)

  @font.SET
  def _setFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QStaticTextPrivate::font'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QFont
    if not isinstance(value, QFont):
      raise TypeException('font', value, QFont)
    #  writes the data member QFont QStaticTextPrivate::font
    self.uglySide.call(
        'ritual_set_18QStaticTextPrivate4font', self._valueOf(value),
    )

  @textWidth.SET
  def _setTextWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QStaticTextPrivate::textWidth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('textWidth', value, int, float)
    #  writes the data member qreal QStaticTextPrivate::textWidth
    self.uglySide.call('ritual_set_18QStaticTextPrivate9textWidth', value)

  @actualSize.SET
  def _setActualSize(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF QStaticTextPrivate::actualSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('actualSize', value, QSizeF)
    #  writes the data member QSizeF QStaticTextPrivate::actualSize
    self.uglySide.call(
        'ritual_set_18QStaticTextPrivate10actualSize', self._valueOf(value),
    )

  @position.SET
  def _setPosition(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QStaticTextPrivate::position'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('position', value, QPointF)
    #  writes the data member QPointF QStaticTextPrivate::position
    self.uglySide.call(
        'ritual_set_18QStaticTextPrivate8position',
        self._valueOf(value, 'QPointF'),
    )

  @matrix.SET
  def _setMatrix(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform QStaticTextPrivate::matrix'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('matrix', value, QTransform)
    #  writes the data member QTransform QStaticTextPrivate::matrix
    self.uglySide.call(
        'ritual_set_18QStaticTextPrivate6matrix', self._valueOf(value),
    )

  @items.SET
  def _setItems(self, value: QStaticTextItem) -> None:
    """
    Writes Qt's data member 'QStaticTextItem * QStaticTextPrivate::items'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QStaticTextItem
    if not isinstance(value, (QStaticTextItem, NoneType)):
      raise TypeException('items', value, QStaticTextItem, NoneType)
    #  writes the data member QStaticTextItem * QStaticTextPrivate::items
    self.uglySide.call(
        'ritual_set_18QStaticTextPrivate5items', self._addressOf(value),
    )

  @itemCount.SET
  def _setItemCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStaticTextPrivate::itemCount'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('itemCount', value, int)
    #  writes the data member int QStaticTextPrivate::itemCount
    self.uglySide.call('ritual_set_18QStaticTextPrivate9itemCount', value)

  @positionPool.SET
  def _setPositionPool(self, value: QFixedPoint) -> None:
    """
    Writes Qt's data member 'QFixedPoint * QStaticTextPrivate::positionPool'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QFixedPoint
    if not isinstance(value, (QFixedPoint, NoneType)):
      raise TypeException('positionPool', value, QFixedPoint, NoneType)
    #  writes the data member QFixedPoint * QStaticTextPrivate::positionPool
    self.uglySide.call(
        'ritual_set_18QStaticTextPrivate12positionPool',
        self._addressOf(value),
    )

  @textOption.SET
  def _setTextOption(self, value: QTextOption) -> None:
    """
    Writes Qt's data member 'QTextOption QStaticTextPrivate::textOption'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QTextOption
    if not isinstance(value, QTextOption):
      raise TypeException('textOption', value, QTextOption)
    #  writes the data member QTextOption QStaticTextPrivate::textOption
    self.uglySide.call(
        'ritual_set_18QStaticTextPrivate10textOption', self._valueOf(value),
    )

  @needsRelayout.SET
  def _setNeedsRelayout(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned char
    QStaticTextPrivate::needsRelayout'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('needsRelayout', value, int)
    #  writes the data member unsigned char QStaticTextPrivate::needsRelayout
    self.uglySide.call(
        'ritual_set_18QStaticTextPrivate13needsRelayout', value,
    )

  @useBackendOptimizations.SET
  def _setUseBackendOptimizations(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned char
    QStaticTextPrivate::useBackendOptimizations'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('useBackendOptimizations', value, int)
    #  writes the data member unsigned char
    #      QStaticTextPrivate::useBackendOptimizations
    self.uglySide.call(
        'ritual_set_18QStaticTextPrivate23useBackendOptimizations', value,
    )

  @textFormat.SET
  def _setTextFormat(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned char QStaticTextPrivate::textFormat'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('textFormat', value, int)
    #  writes the data member unsigned char QStaticTextPrivate::textFormat
    self.uglySide.call('ritual_set_18QStaticTextPrivate10textFormat', value)

  @untransformedCoordinates.SET
  def _setUntransformedCoordinates(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned char
    QStaticTextPrivate::untransformedCoordinates'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('untransformedCoordinates', value, int)
    #  writes the data member unsigned char
    #      QStaticTextPrivate::untransformedCoordinates
    self.uglySide.call(
        'ritual_set_18QStaticTextPrivate24untransformedCoordinates', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStaticTextPrivate:
    """
    Gives a new QStaticTextPrivate made by Qt's copy constructor: a C++
    QStaticTextPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QStaticTextPrivate(self)

  def __deepcopy__(self, memo: dict) -> QStaticTextPrivate:
    """As '__copy__': C++ copies a QStaticTextPrivate whole."""
    return QStaticTextPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QStaticTextPrivate::QStaticTextPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstatictextprivate.html#QStaticTextPrivate
    """
    #  QStaticTextPrivate::QStaticTextPrivate()
    self._noteCreation(QStaticTextPrivate, lambda: Rituals.call(
        'ritual_ZN18QStaticTextPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStaticTextPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QStaticTextPrivate::QStaticTextPrivate(const QStaticTextPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstatictextprivate.html#QStaticTextPrivate

    Parameters
    ----------

    other : QStaticTextPrivate
      Passed on as a value: Qt reads the C++ QStaticTextPrivate, which stays
      Python's own.
    """
    #  QStaticTextPrivate::QStaticTextPrivate(const QStaticTextPrivate
    #      &other)
    self._noteCreation(QStaticTextPrivate, lambda: Rituals.call(
        'ritual_ZN18QStaticTextPrivateC1ERKS_', self._valueOf(other),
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

  @overload(QPointF, QPainter, QColor)
  @overload(QPointF, NoneType, QColor)
  def paintText(
      self,
      pos: QPointF,
      p: Optional[QPainter],
      pen: QColor,
  ) -> None:
    """
    Calls Qt's 'void QStaticTextPrivate::paintText(const QPointF &pos,
    QPainter *p, const QColor &pen)'.

    Qt's own words: https://doc.qt.io/qt-6/qstatictextprivate.html#paintText

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pen : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QStaticTextPrivate::paintText(const QPointF &pos, QPainter *p,
    #      const QColor &pen)
    self.uglySide.call(
        'ritual_ZN18QStaticTextPrivate9paintTextERK7QPointFP8QPainterRK6QCo'
        'lor',
        self._valueOf(pos, 'QPointF'), self._addressOf(p),
        self._valueOf(pen),
    )

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QStaticTextPrivate::invalidate()'.

    Qt's own words: https://doc.qt.io/qt-6/qstatictextprivate.html#invalidate
    """
    #  void QStaticTextPrivate::invalidate()
    self.uglySide.call('ritual_ZN18QStaticTextPrivate10invalidateEv')

  @staticmethod
  def init(*__, **_) -> Never:
    """
    Qt's 'void QStaticTextPrivate::init()': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: unknown
    type name 'DrawTextItemDevice'; did you mean 'DrawTextItemRecorder'?.
    """
    raise NotImplementedError(
        "'QStaticTextPrivate.init' has no cute function yet. Qt's 'void "
        "QStaticTextPrivate::init()': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: "
        "unknown type name 'DrawTextItemDevice'; did you mean "
        "'DrawTextItemRecorder'?.")
