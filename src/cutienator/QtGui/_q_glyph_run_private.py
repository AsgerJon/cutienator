"""
QGlyphRunPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qglyphrun_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QGlyphRunPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import QList, QSharedData
from . import QGlyphRun

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGlyphRunPrivate(QSharedData):
  """
  The cute side of Qt's QGlyphRunPrivate: a plain Python object standing in
  front of one C++ QGlyphRunPrivate.

  It is built on the cute 'QSharedData', as Qt's QGlyphRunPrivate is built on
  Qt's QSharedData, and has everything that class has.

  C++ hands a QGlyphRunPrivate around as a copy, so every C++
  QGlyphRunPrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGlyphRunPrivate that has a ritual and that Python
  can call so far, 1 name in all: 'get'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QGlyphRunPrivate that Python
  can read are attributes, 13 in all: 'glyphIndexes', 'glyphPositions',
  'stringIndexes', 'rawFont', 'boundingRect', 'sourceString', 'flags',
  'glyphIndexData', 'glyphIndexDataSize', 'glyphPositionData',
  'glyphPositionDataSize', 'textRangeStart', 'textRangeEnd'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGlyphRunPrivate::~QGlyphRunPrivate()': the destructor: Python
    removes its C++ QGlyphRunPrivate by it, and has no other use for it.
  - Qt's 'writes the data member const quint32 *
    QGlyphRunPrivate::glyphIndexData': a data member of a type Python has no
    way to hand over yet.

  What to expect
  --------------

  - The C++ QGlyphRunPrivate is created at the first use, not by
    'QGlyphRunPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGlyphRunPrivate back gives a copy the ritual made
    for Python, in a new cute QGlyphRunPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QGlyphRun)
  def get(glyphRun: QGlyphRun) -> Optional[QGlyphRunPrivate]:
    """
    Calls Qt's 'QGlyphRunPrivate *QGlyphRunPrivate::get(const QGlyphRun
    &glyphRun)'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrunprivate.html#get

    Parameters
    ----------

    glyphRun : QGlyphRun
      Passed on as a value: Qt reads the C++ QGlyphRun, which stays Python's
      own.

    Returns
    -------

    Optional[QGlyphRunPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGlyphRunPrivate *QGlyphRunPrivate::get(const QGlyphRun &glyphRun)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN16QGlyphRunPrivate3getERK9QGlyphRun',
        CuteMixin._valueOf(glyphRun),
    )
    return QGlyphRunPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGlyphRunPrivate'

  #  Qt's '~QGlyphRunPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QGlyphRunPrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QGlyphRunPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGlyphRunPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  glyphIndexes = Field()
  glyphPositions = Field()
  stringIndexes = Field()
  rawFont = Field()
  boundingRect = Field()
  sourceString = Field()
  flags = Field()
  glyphIndexData = Field()
  glyphIndexDataSize = Field()
  glyphPositionData = Field()
  glyphPositionDataSize = Field()
  textRangeStart = Field()
  textRangeEnd = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @glyphIndexes.GET
  def _getGlyphIndexes(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QList<quint32> QGlyphRunPrivate::glyphIndexes' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGlyphRunPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<quint32> QGlyphRunPrivate::glyphIndexes
    address = self.uglySide.call(
        'ritual_get_16QGlyphRunPrivate12glyphIndexes',
    )
    return QList['quint32']._cuteInside(address, self)

  @glyphPositions.GET
  def _getGlyphPositions(self) -> QList[QPointF]:
    """
    Reads Qt's data member 'QList<QPointF> QGlyphRunPrivate::glyphPositions'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGlyphRunPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QPointF> QGlyphRunPrivate::glyphPositions
    address = self.uglySide.call(
        'ritual_get_16QGlyphRunPrivate14glyphPositions',
    )
    from ..QtCore import QPointF
    return QList[QPointF]._cuteInside(address, self)

  @stringIndexes.GET
  def _getStringIndexes(self) -> QList['qint64']:
    """
    Reads Qt's data member 'QList<qsizetype> QGlyphRunPrivate::stringIndexes'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGlyphRunPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<qsizetype> QGlyphRunPrivate::stringIndexes
    address = self.uglySide.call(
        'ritual_get_16QGlyphRunPrivate13stringIndexes',
    )
    return QList['qint64']._cuteInside(address, self)

  @rawFont.GET
  def _getRawFont(self) -> QRawFont:
    """
    Reads Qt's data member 'QRawFont QGlyphRunPrivate::rawFont' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QGlyphRunPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRawFont QGlyphRunPrivate::rawFont
    address = self.uglySide.call('ritual_get_16QGlyphRunPrivate7rawFont')
    from . import QRawFont
    return QRawFont._cuteInside(address, self)

  @boundingRect.GET
  def _getBoundingRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QGlyphRunPrivate::boundingRect' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QGlyphRunPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRectF QGlyphRunPrivate::boundingRect
    address = self.uglySide.call(
        'ritual_get_16QGlyphRunPrivate12boundingRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @sourceString.GET
  def _getSourceString(self) -> str:
    """
    Reads Qt's data member 'QString QGlyphRunPrivate::sourceString'.
    """
    #  reads the data member QString QGlyphRunPrivate::sourceString
    return self.uglySide.call('ritual_get_16QGlyphRunPrivate12sourceString')

  @flags.GET
  def _getFlags(self) -> QGlyphRun.GlyphRunFlags:
    """
    Reads Qt's data member 'QGlyphRun::GlyphRunFlags
    QGlyphRunPrivate::flags'.
    """
    #  reads the data member QGlyphRun::GlyphRunFlags QGlyphRunPrivate::flags
    return QGlyphRun.GlyphRunFlags(self.uglySide.call(
        'ritual_get_16QGlyphRunPrivate5flags',
    ))

  @glyphIndexData.GET
  def _getGlyphIndexData(self) -> Optional[int]:
    """
    Reads Qt's data member 'const quint32 *
    QGlyphRunPrivate::glyphIndexData'.
    """
    #  reads the data member const quint32 * QGlyphRunPrivate::glyphIndexData
    return self.uglySide.call(
        'ritual_get_16QGlyphRunPrivate14glyphIndexData',
    )

  @glyphIndexDataSize.GET
  def _getGlyphIndexDataSize(self) -> int:
    """
    Reads Qt's data member 'int QGlyphRunPrivate::glyphIndexDataSize'.
    """
    #  reads the data member int QGlyphRunPrivate::glyphIndexDataSize
    return self.uglySide.call(
        'ritual_get_16QGlyphRunPrivate18glyphIndexDataSize',
    )

  @glyphPositionData.GET
  def _getGlyphPositionData(self) -> Optional[QPointF]:
    """
    Reads Qt's data member 'const QPointF *
    QGlyphRunPrivate::glyphPositionData'.
    """
    #  reads the data member const QPointF *
    #      QGlyphRunPrivate::glyphPositionData
    address = self.uglySide.call(
        'ritual_get_16QGlyphRunPrivate17glyphPositionData',
    )
    from ..QtCore import QPointF
    return QPointF._cuteAt(address)

  @glyphPositionDataSize.GET
  def _getGlyphPositionDataSize(self) -> int:
    """
    Reads Qt's data member 'int QGlyphRunPrivate::glyphPositionDataSize'.
    """
    #  reads the data member int QGlyphRunPrivate::glyphPositionDataSize
    return self.uglySide.call(
        'ritual_get_16QGlyphRunPrivate21glyphPositionDataSize',
    )

  @textRangeStart.GET
  def _getTextRangeStart(self) -> int:
    """
    Reads Qt's data member 'int QGlyphRunPrivate::textRangeStart'.
    """
    #  reads the data member int QGlyphRunPrivate::textRangeStart
    return self.uglySide.call(
        'ritual_get_16QGlyphRunPrivate14textRangeStart',
    )

  @textRangeEnd.GET
  def _getTextRangeEnd(self) -> int:
    """
    Reads Qt's data member 'int QGlyphRunPrivate::textRangeEnd'.
    """
    #  reads the data member int QGlyphRunPrivate::textRangeEnd
    return self.uglySide.call('ritual_get_16QGlyphRunPrivate12textRangeEnd')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @glyphIndexes.SET
  def _setGlyphIndexes(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QList<quint32> QGlyphRunPrivate::glyphIndexes'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('glyphIndexes', value, QList['quint32'])
    #  writes the data member QList<quint32> QGlyphRunPrivate::glyphIndexes
    self.uglySide.call(
        'ritual_set_16QGlyphRunPrivate12glyphIndexes', self._valueOf(value),
    )

  @glyphPositions.SET
  def _setGlyphPositions(self, value: QList[QPointF]) -> None:
    """
    Writes Qt's data member 'QList<QPointF>
    QGlyphRunPrivate::glyphPositions'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if isinstance(value, (list, tuple)):
      value = QList[QPointF](value)
    if not isinstance(value, QList[QPointF]):
      raise TypeException('glyphPositions', value, QList[QPointF])
    #  writes the data member QList<QPointF> QGlyphRunPrivate::glyphPositions
    self.uglySide.call(
        'ritual_set_16QGlyphRunPrivate14glyphPositions',
        self._valueOf(value),
    )

  @stringIndexes.SET
  def _setStringIndexes(self, value: QList['qint64']) -> None:
    """
    Writes Qt's data member 'QList<qsizetype>
    QGlyphRunPrivate::stringIndexes'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['qint64'](value)
    if not isinstance(value, QList['qint64']):
      raise TypeException('stringIndexes', value, QList['qint64'])
    #  writes the data member QList<qsizetype>
    #      QGlyphRunPrivate::stringIndexes
    self.uglySide.call(
        'ritual_set_16QGlyphRunPrivate13stringIndexes', self._valueOf(value),
    )

  @rawFont.SET
  def _setRawFont(self, value: QRawFont) -> None:
    """
    Writes Qt's data member 'QRawFont QGlyphRunPrivate::rawFont'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QRawFont
    if not isinstance(value, QRawFont):
      raise TypeException('rawFont', value, QRawFont)
    #  writes the data member QRawFont QGlyphRunPrivate::rawFont
    self.uglySide.call(
        'ritual_set_16QGlyphRunPrivate7rawFont', self._valueOf(value),
    )

  @boundingRect.SET
  def _setBoundingRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QGlyphRunPrivate::boundingRect'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('boundingRect', value, QRectF)
    #  writes the data member QRectF QGlyphRunPrivate::boundingRect
    self.uglySide.call(
        'ritual_set_16QGlyphRunPrivate12boundingRect', self._valueOf(value),
    )

  @sourceString.SET
  def _setSourceString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QGlyphRunPrivate::sourceString'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('sourceString', value, str)
    #  writes the data member QString QGlyphRunPrivate::sourceString
    self.uglySide.call('ritual_set_16QGlyphRunPrivate12sourceString', value)

  @flags.SET
  def _setFlags(self, value: QGlyphRun.GlyphRunFlags) -> None:
    """
    Writes Qt's data member 'QGlyphRun::GlyphRunFlags
    QGlyphRunPrivate::flags'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QGlyphRun.GlyphRunFlags):
      raise TypeException('flags', value, QGlyphRun.GlyphRunFlags)
    #  writes the data member QGlyphRun::GlyphRunFlags
    #      QGlyphRunPrivate::flags
    self.uglySide.call('ritual_set_16QGlyphRunPrivate5flags', value.value)

  @glyphIndexDataSize.SET
  def _setGlyphIndexDataSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGlyphRunPrivate::glyphIndexDataSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('glyphIndexDataSize', value, int)
    #  writes the data member int QGlyphRunPrivate::glyphIndexDataSize
    self.uglySide.call(
        'ritual_set_16QGlyphRunPrivate18glyphIndexDataSize', value,
    )

  @glyphPositionData.SET
  def _setGlyphPositionData(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'const QPointF *
    QGlyphRunPrivate::glyphPositionData'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, (QPointF, NoneType)):
      raise TypeException('glyphPositionData', value, QPointF, NoneType)
    #  writes the data member const QPointF *
    #      QGlyphRunPrivate::glyphPositionData
    self.uglySide.call(
        'ritual_set_16QGlyphRunPrivate17glyphPositionData',
        self._addressOf(value, 'QPointF'),
    )

  @glyphPositionDataSize.SET
  def _setGlyphPositionDataSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGlyphRunPrivate::glyphPositionDataSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('glyphPositionDataSize', value, int)
    #  writes the data member int QGlyphRunPrivate::glyphPositionDataSize
    self.uglySide.call(
        'ritual_set_16QGlyphRunPrivate21glyphPositionDataSize', value,
    )

  @textRangeStart.SET
  def _setTextRangeStart(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGlyphRunPrivate::textRangeStart'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('textRangeStart', value, int)
    #  writes the data member int QGlyphRunPrivate::textRangeStart
    self.uglySide.call(
        'ritual_set_16QGlyphRunPrivate14textRangeStart', value,
    )

  @textRangeEnd.SET
  def _setTextRangeEnd(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGlyphRunPrivate::textRangeEnd'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('textRangeEnd', value, int)
    #  writes the data member int QGlyphRunPrivate::textRangeEnd
    self.uglySide.call('ritual_set_16QGlyphRunPrivate12textRangeEnd', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGlyphRunPrivate:
    """
    Gives a new QGlyphRunPrivate made by Qt's copy constructor: a C++
    QGlyphRunPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QGlyphRunPrivate(self)

  def __deepcopy__(self, memo: dict) -> QGlyphRunPrivate:
    """As '__copy__': C++ copies a QGlyphRunPrivate whole."""
    return QGlyphRunPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QGlyphRunPrivate::QGlyphRunPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qglyphrunprivate.html#QGlyphRunPrivate
    """
    #  QGlyphRunPrivate::QGlyphRunPrivate()
    self._noteCreation(QGlyphRunPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QGlyphRunPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGlyphRunPrivate) -> None:
    """
    Notes what was given, for Qt's 'QGlyphRunPrivate::QGlyphRunPrivate(const
    QGlyphRunPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qglyphrunprivate.html#QGlyphRunPrivate

    Parameters
    ----------

    other : QGlyphRunPrivate
      Passed on as a value: Qt reads the C++ QGlyphRunPrivate, which stays
      Python's own.
    """
    #  QGlyphRunPrivate::QGlyphRunPrivate(const QGlyphRunPrivate &other)
    self._noteCreation(QGlyphRunPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QGlyphRunPrivateC1ERKS_', self._valueOf(other),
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
