"""
QCanvasGradientBrushPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcanvasgradient_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QCanvasGradientBrushPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QCanvasBrush, QCanvasBrushPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QCanvasGradient, QCanvasPainter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCanvasGradient = WAIT['QCanvasGradient']
  QCanvasPainter = WAIT['QCanvasPainter']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCanvasGradientBrushPrivate(QCanvasBrushPrivate):
  """
  The cute side of Qt's QCanvasGradientBrushPrivate: a plain Python object
  standing in front of one C++ QCanvasGradientBrushPrivate.

  It is built on the cute 'QCanvasBrushPrivate', as Qt's
  QCanvasGradientBrushPrivate is built on Qt's QCanvasBrushPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QCanvasGradientBrushPrivate that has a ritual and
  that Python can call so far, 4 names in all: 'equals',
  'generateGradientKey', 'updateGradientTexture', 'get'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QCanvasGradientBrushPrivate that Python can read are attributes, 7 in all:
  'gradientStops', 'data', 'imageId', 'imageY', 'paint', 'dirty',
  'textureId'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCanvasGradientBrushPrivate
    *QCanvasGradientBrushPrivate::get(QCanvasGradient &gradient)': takes in
    Python what 'const QCanvasGradientBrushPrivate
    *QCanvasGradientBrushPrivate::get(const QCanvasGradient &gradient)'
    takes.

  What has no ritual
  ------------------

  1 of the 7 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QCanvasGradientBrushPrivate is created at the first use, not by
    'QCanvasGradientBrushPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCanvasGradientBrushPrivate.
  """

  #  The enums Qt writes inside QCanvasGradientBrushPrivate, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class DirtyFlag(CuteFlags, scoped=True):
    """
    The flags enum 'QCanvasGradientBrushPrivate::DirtyFlag' of Qt, with the 3
    names Qt gives in it. Qt names the type of its combinations
    'QCanvasGradientBrushPrivate::DirtyFlags'. C++ keeps these names inside
    the enum, so the class that holds the enum does not have them.
    """

    Stops = 0x1
    Values = 0x2
    All = 0xff

  DirtyFlags = DirtyFlag

  #  The classes Qt writes inside QCanvasGradientBrushPrivate, each a class
  #  in here as in C++.

  class QCanvasGradientData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QCanvasGradientBrushPrivate::QCanvasGradientData: a
    plain Python object standing in front of one C++
    QCanvasGradientBrushPrivate::QCanvasGradientData.

    C++ hands a QCanvasGradientBrushPrivate::QCanvasGradientData around as a
    copy, so every C++ QCanvasGradientBrushPrivate::QCanvasGradientData
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QCanvasGradientBrushPrivate::QCanvasGradientData yet.
    It can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QCanvasGradientBrushPrivate::QCanvasGradientData::
      ~QCanvasGradientData()': the destructor: Python removes its C++
      QCanvasGradientBrushPrivate::QCanvasGradientData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QCanvasGradientBrushPrivate::QCanvasGradientData is created at
      the first use, not by
      'QCanvasGradientBrushPrivate::QCanvasGradientData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCanvasGradientBrushPrivate::QCanvasGradientData
      back gives a copy the ritual made for Python, in a new cute
      QCanvasGradientBrushPrivate::QCanvasGradientData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCanvasGradientBrushPrivate::QCanvasGradientData'

    #  Qt's '~QCanvasGradientBrushPrivate::QCanvasGradientData()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QCanvasGradientBrushPrivate::QCanvasGradientData behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN27QCanvasGradientBrushPrivate19QCanvasGradientDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> QCanvasGradientData:
      """
      Gives a new QCanvasGradientBrushPrivate::QCanvasGradientData made by
      Qt's copy constructor: a C++
      QCanvasGradientBrushPrivate::QCanvasGradientData of its own, which
      Python owns, holding what this one holds.
      """
      return QCanvasGradientBrushPrivate.QCanvasGradientData(self)

    def __deepcopy__(self, memo: dict) -> QCanvasGradientData:
      """As '__copy__': C++ copies a QCanvasGradientBrushPrivate::QCanvasGradientData whole."""
      return QCanvasGradientBrushPrivate.QCanvasGradientData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QCanvasGradientBrushPrivate::QCanvasGradientData::QCanvasGradientData(
      )', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcanvasgradientbrushprivate-qcanvasgradientdata.html
      """
      #  QCanvasGradientBrushPrivate::QCanvasGradientData::
      #      QCanvasGradientData()
      self._noteCreation(
          QCanvasGradientBrushPrivate.QCanvasGradientData,
          lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN27QCanvasGradientBrushPrivate19QCanvasGradientDataC'
              '1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QCanvasGradientBrushPrivate.QCanvasGradientData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QCanvasGradientBrushPrivate::QCanvasGradientData::QCanvasGradientData(
      const QCanvasGradientBrushPrivate::QCanvasGradientData &other)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcanvasgradientbrushprivate-qcanvasgradientdata.html

      Parameters
      ----------

      other : QCanvasGradientBrushPrivate.QCanvasGradientData
        Passed on as a value: Qt reads the C++
        QCanvasGradientBrushPrivate::QCanvasGradientData, which stays
        Python's own.
      """
      #  QCanvasGradientBrushPrivate::QCanvasGradientData::
      #      QCanvasGradientData(const
      #      QCanvasGradientBrushPrivate::QCanvasGradientData &other)
      self._noteCreation(
          QCanvasGradientBrushPrivate.QCanvasGradientData,
          lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN27QCanvasGradientBrushPrivate19QCanvasGradientDataC'
              '1ERKS0_',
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

  @staticmethod
  @overload(QCanvasGradient)
  def get(
      gradient: QCanvasGradient,
  ) -> Optional[QCanvasGradientBrushPrivate]:
    """
    Calls Qt's 'const QCanvasGradientBrushPrivate
    *QCanvasGradientBrushPrivate::get(const QCanvasGradient &gradient)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasgradientbrushprivate.html#get

    Parameters
    ----------

    gradient : QCanvasGradient
      Passed on as a value: Qt reads the C++ QCanvasGradient, which stays
      Python's own.

    Returns
    -------

    Optional[QCanvasGradientBrushPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QCanvasGradientBrushPrivate
    #      *QCanvasGradientBrushPrivate::get(const QCanvasGradient &gradient)
    address = Rituals.callFrom(
        'QtCanvasPainter',
        'ritual_ZN27QCanvasGradientBrushPrivate3getERK15QCanvasGradient',
        CuteMixin._valueOf(gradient),
    )
    return QCanvasGradientBrushPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCanvasGradientBrushPrivate'

  #  What C++ makes a QCanvasGradientBrushPrivate of, unasked, where a
  #  QCanvasGradientBrushPrivate is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QCanvasGradientBrushPrivate is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QCanvasBrush.BrushType',)

  #  A C++ QCanvasGradientBrushPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCanvasGradientBrushPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCanvasGradientBrushPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  gradientStops = Field()
  data = Field()
  imageId = Field()
  imageY = Field()
  paint = Field()
  dirty = Field()
  textureId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @gradientStops.GET
  def _getGradientStops(self) -> QList[QCanvasGradientStop]:
    """
    Reads Qt's data member 'QCanvasGradientStops
    QCanvasGradientBrushPrivate::gradientStops' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QCanvasGradientBrushPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QCanvasGradientStops
    #      QCanvasGradientBrushPrivate::gradientStops
    address = self.uglySide.call(
        'ritual_get_27QCanvasGradientBrushPrivate13gradientStops',
    )
    from . import QCanvasGradientStop
    return QList[QCanvasGradientStop]._cuteInside(address, self)

  @data.GET
  def _getData(self) -> QCanvasGradientData:
    """
    Reads Qt's data member 'QCanvasGradientBrushPrivate::QCanvasGradientData
    QCanvasGradientBrushPrivate::data' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QCanvasGradientBrushPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QCanvasGradientData
    #      QCanvasGradientBrushPrivate::data
    address = self.uglySide.call(
        'ritual_get_27QCanvasGradientBrushPrivate4data',
    )
    return QCanvasGradientBrushPrivate.QCanvasGradientData._cuteInside(address, self)

  @imageId.GET
  def _getImageId(self) -> int:
    """
    Reads Qt's data member 'int QCanvasGradientBrushPrivate::imageId'.
    """
    #  reads the data member int QCanvasGradientBrushPrivate::imageId
    return self.uglySide.call(
        'ritual_get_27QCanvasGradientBrushPrivate7imageId',
    )

  @imageY.GET
  def _getImageY(self) -> float:
    """
    Reads Qt's data member 'qreal QCanvasGradientBrushPrivate::imageY'.
    """
    #  reads the data member qreal QCanvasGradientBrushPrivate::imageY
    return self.uglySide.call(
        'ritual_get_27QCanvasGradientBrushPrivate6imageY',
    )

  @paint.GET
  def _getPaint(self) -> QCPaint:
    """
    Reads Qt's data member 'QCPaint QCanvasGradientBrushPrivate::paint' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCanvasGradientBrushPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QCPaint QCanvasGradientBrushPrivate::paint
    address = self.uglySide.call(
        'ritual_get_27QCanvasGradientBrushPrivate5paint',
    )
    from . import QCPaint
    return QCPaint._cuteInside(address, self)

  @dirty.GET
  def _getDirty(self) -> DirtyFlags:
    """
    Reads Qt's data member 'QCanvasGradientBrushPrivate::DirtyFlags
    QCanvasGradientBrushPrivate::dirty'.
    """
    #  reads the data member DirtyFlags QCanvasGradientBrushPrivate::dirty
    return QCanvasGradientBrushPrivate.DirtyFlags(self.uglySide.call(
        'ritual_get_27QCanvasGradientBrushPrivate5dirty',
    ))

  @textureId.GET
  def _getTextureId(self) -> int:
    """
    Reads Qt's data member 'int QCanvasGradientBrushPrivate::textureId'.
    """
    #  reads the data member int QCanvasGradientBrushPrivate::textureId
    return self.uglySide.call(
        'ritual_get_27QCanvasGradientBrushPrivate9textureId',
    )

  @overload(QCanvasBrushPrivate)
  def equals(self, other: QCanvasBrushPrivate) -> bool:
    """
    Calls Qt's 'bool QCanvasGradientBrushPrivate::equals(const
    QCanvasBrushPrivate &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasgradientbrushprivate.html#equals

    Parameters
    ----------

    other : QCanvasBrushPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QCanvasGradientBrushPrivate::equals(const QCanvasBrushPrivate
    #      &other) const
    ritual = (
        'ritual_ZNK27QCanvasGradientBrushPrivate6equalsERK19QCanvasBrushPri'
        'vate')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK27QCanvasGradientBrushPrivate6equalsERK19QCanvasBr'
          'ushPrivate')
    return self.uglySide.call(ritual, self._addressOf(other))

  def generateGradientKey(self) -> int:
    """
    Calls Qt's 'qint64 QCanvasGradientBrushPrivate::generateGradientKey()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasgradientbrushprivate.html
    """
    #  qint64 QCanvasGradientBrushPrivate::generateGradientKey() const
    return self.uglySide.call(
        'ritual_ZNK27QCanvasGradientBrushPrivate19generateGradientKeyEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @gradientStops.SET
  def _setGradientStops(self, value: QList[QCanvasGradientStop]) -> None:
    """
    Writes Qt's data member 'QCanvasGradientStops
    QCanvasGradientBrushPrivate::gradientStops'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QCanvasGradientStop
    if isinstance(value, (list, tuple)):
      value = QList[QCanvasGradientStop](value)
    if not isinstance(value, QList[QCanvasGradientStop]):
      raise TypeException('gradientStops', value, QList[QCanvasGradientStop])
    #  writes the data member QCanvasGradientStops
    #      QCanvasGradientBrushPrivate::gradientStops
    self.uglySide.call(
        'ritual_set_27QCanvasGradientBrushPrivate13gradientStops',
        self._valueOf(value),
    )

  @data.SET
  def _setData(self, value: QCanvasGradientData) -> None:
    """
    Writes Qt's data member 'QCanvasGradientBrushPrivate::QCanvasGradientData
    QCanvasGradientBrushPrivate::data'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QCanvasGradientBrushPrivate.QCanvasGradientData):
      raise TypeException(
          'data', value, QCanvasGradientBrushPrivate.QCanvasGradientData)
    #  writes the data member QCanvasGradientData
    #      QCanvasGradientBrushPrivate::data
    self.uglySide.call(
        'ritual_set_27QCanvasGradientBrushPrivate4data',
        self._valueOf(value),
    )

  @imageId.SET
  def _setImageId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCanvasGradientBrushPrivate::imageId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('imageId', value, int)
    #  writes the data member int QCanvasGradientBrushPrivate::imageId
    self.uglySide.call(
        'ritual_set_27QCanvasGradientBrushPrivate7imageId', value,
    )

  @imageY.SET
  def _setImageY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCanvasGradientBrushPrivate::imageY'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('imageY', value, int, float)
    #  writes the data member qreal QCanvasGradientBrushPrivate::imageY
    self.uglySide.call(
        'ritual_set_27QCanvasGradientBrushPrivate6imageY', value,
    )

  @paint.SET
  def _setPaint(self, value: QCPaint) -> None:
    """
    Writes Qt's data member 'QCPaint QCanvasGradientBrushPrivate::paint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QCPaint
    if not isinstance(value, QCPaint):
      raise TypeException('paint', value, QCPaint)
    #  writes the data member QCPaint QCanvasGradientBrushPrivate::paint
    self.uglySide.call(
        'ritual_set_27QCanvasGradientBrushPrivate5paint',
        self._valueOf(value),
    )

  @dirty.SET
  def _setDirty(self, value: DirtyFlags) -> None:
    """
    Writes Qt's data member 'QCanvasGradientBrushPrivate::DirtyFlags
    QCanvasGradientBrushPrivate::dirty'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QCanvasGradientBrushPrivate.DirtyFlags):
      raise TypeException(
          'dirty', value, QCanvasGradientBrushPrivate.DirtyFlags)
    #  writes the data member DirtyFlags QCanvasGradientBrushPrivate::dirty
    self.uglySide.call(
        'ritual_set_27QCanvasGradientBrushPrivate5dirty', value.value,
    )

  @textureId.SET
  def _setTextureId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCanvasGradientBrushPrivate::textureId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('textureId', value, int)
    #  writes the data member int QCanvasGradientBrushPrivate::textureId
    self.uglySide.call(
        'ritual_set_27QCanvasGradientBrushPrivate9textureId', value,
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

  @overload(QCanvasBrush.BrushType)
  def __init__(self, type: QCanvasBrush.BrushType) -> None:
    """
    Notes what was given, for Qt's
    'QCanvasGradientBrushPrivate::QCanvasGradientBrushPrivate(QCanvasBrush::
    BrushType type)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasgradientbrushprivate.html

    Parameters
    ----------

    type : QCanvasBrush.BrushType
      Passed on as its number.
    """
    #  QCanvasGradientBrushPrivate::QCanvasGradientBrushPrivate(
    #      QCanvasBrush::BrushType type)
    self._noteCreation(QCanvasGradientBrushPrivate, lambda: Rituals.callFrom(
        'QtCanvasPainter',
        'ritual_ZN27QCanvasGradientBrushPrivateC1EN12QCanvasBrush9BrushType'
        'E',
        type.value,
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

  @overload(QCanvasPainter)
  @overload(NoneType)
  def updateGradientTexture(self, painter: Optional[QCanvasPainter]) -> None:
    """
    Calls Qt's 'void
    QCanvasGradientBrushPrivate::updateGradientTexture(QCanvasPainter
    *painter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasgradientbrushprivate.html

    Parameters
    ----------

    painter : Optional[QCanvasPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCanvasGradientBrushPrivate::updateGradientTexture(QCanvasPainter
    #      *painter)
    self.uglySide.call(
        'ritual_ZN27QCanvasGradientBrushPrivate21updateGradientTextureEP14Q'
        'CanvasPainter',
        self._addressOf(painter),
    )
