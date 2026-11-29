"""
QPicturePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpicture_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QPicturePrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QPicturePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPicturePrivate: a plain Python object standing in
  front of one C++ QPicturePrivate.

  C++ hands a QPicturePrivate around as a copy, so every C++ QPicturePrivate
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QPicturePrivate yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QPicturePrivate that Python
  can read are attributes, 13 in all: 'ref', 'pictbData', 'trecs',
  'formatOk', 'formatMajor', 'formatMinor', 'brect', 'override_rect',
  'in_memory_only', 'image_list', 'pixmap_list', 'brush_list', 'pen_list';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPicturePrivate::~QPicturePrivate()': the destructor: Python
    removes its C++ QPicturePrivate by it, and has no other use for it.

  What has no ritual
  ------------------

  4 of the 7 functions Qt declares: 2 written with the class 'QPicture',
  which declares it as well and stands first in it; 1 Qt's library has no
  name for it, and its code in Qt's source does not compile apart from its
  file; 1 leans on 'qt_mfhdr_tag', which Qt's source does not mark for use
  from outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QPicturePrivate is created at the first use, not by
    'QPicturePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPicturePrivate back gives a copy the ritual made for
    Python, in a new cute QPicturePrivate.
  - Each name of Qt's QPicturePrivate that has no cute function yet,
    'checkFormat', 'resetFormat', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QPicturePrivate, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class PaintCommand(CuteNum):
    """
    The enum 'QPicturePrivate::PaintCommand' of Qt, with the 59 names Qt
    gives in it.
    """

    PdcNOP = Kee[int](0)
    PdcDrawPoint = Kee[int](1)
    PdcDrawFirst = Kee[int](1)
    PdcMoveTo = Kee[int](2)
    PdcLineTo = Kee[int](3)
    PdcDrawLine = Kee[int](4)
    PdcDrawRect = Kee[int](5)
    PdcDrawRoundRect = Kee[int](6)
    PdcDrawEllipse = Kee[int](7)
    PdcDrawArc = Kee[int](8)
    PdcDrawPie = Kee[int](9)
    PdcDrawChord = Kee[int](10)
    PdcDrawLineSegments = Kee[int](11)
    PdcDrawPolyline = Kee[int](12)
    PdcDrawPolygon = Kee[int](13)
    PdcDrawCubicBezier = Kee[int](14)
    PdcDrawText = Kee[int](15)
    PdcDrawTextFormatted = Kee[int](16)
    PdcDrawPixmap = Kee[int](17)
    PdcDrawImage = Kee[int](18)
    PdcDrawText2 = Kee[int](19)
    PdcDrawText2Formatted = Kee[int](20)
    PdcDrawTextItem = Kee[int](21)
    PdcDrawLast = Kee[int](21)
    PdcDrawPoints = Kee[int](22)
    PdcDrawWinFocusRect = Kee[int](23)
    PdcDrawTiledPixmap = Kee[int](24)
    PdcDrawPath = Kee[int](25)
    PdcBegin = Kee[int](30)
    PdcEnd = Kee[int](31)
    PdcSave = Kee[int](32)
    PdcRestore = Kee[int](33)
    PdcSetdev = Kee[int](34)
    PdcSetBkColor = Kee[int](40)
    PdcSetBkMode = Kee[int](41)
    PdcSetROP = Kee[int](42)
    PdcSetBrushOrigin = Kee[int](43)
    PdcSetFont = Kee[int](45)
    PdcSetPen = Kee[int](46)
    PdcSetBrush = Kee[int](47)
    PdcSetTabStops = Kee[int](48)
    PdcSetTabArray = Kee[int](49)
    PdcSetUnit = Kee[int](50)
    PdcSetVXform = Kee[int](51)
    PdcSetWindow = Kee[int](52)
    PdcSetViewport = Kee[int](53)
    PdcSetWXform = Kee[int](54)
    PdcSetWMatrix = Kee[int](55)
    PdcSaveWMatrix = Kee[int](56)
    PdcRestoreWMatrix = Kee[int](57)
    PdcSetClip = Kee[int](60)
    PdcSetClipRegion = Kee[int](61)
    PdcSetClipPath = Kee[int](62)
    PdcSetRenderHint = Kee[int](63)
    PdcSetCompositionMode = Kee[int](64)
    PdcSetClipEnabled = Kee[int](65)
    PdcSetOpacity = Kee[int](66)
    PdcReservedStart = Kee[int](0)
    PdcReservedStop = Kee[int](199)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPicturePrivate'

  #  Qt's '~QPicturePrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QPicturePrivate behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QPicturePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPicturePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  ref = Field()
  pictbData = Field()
  trecs = Field()
  formatOk = Field()
  formatMajor = Field()
  formatMinor = Field()
  brect = Field()
  override_rect = Field()
  in_memory_only = Field()
  image_list = Field()
  pixmap_list = Field()
  brush_list = Field()
  pen_list = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.GET
  def _getRef(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QPicturePrivate::ref' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QPicturePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QAtomicInt QPicturePrivate::ref
    address = self.uglySide.call('ritual_get_15QPicturePrivate3ref')
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @pictbData.GET
  def _getPictbData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QPicturePrivate::pictbData' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPicturePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QPicturePrivate::pictbData
    address = self.uglySide.call('ritual_get_15QPicturePrivate9pictbData')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @trecs.GET
  def _getTrecs(self) -> int:
    """
    Reads Qt's data member 'int QPicturePrivate::trecs'.
    """
    #  reads the data member int QPicturePrivate::trecs
    return self.uglySide.call('ritual_get_15QPicturePrivate5trecs')

  @formatOk.GET
  def _getFormatOk(self) -> bool:
    """
    Reads Qt's data member 'bool QPicturePrivate::formatOk'.
    """
    #  reads the data member bool QPicturePrivate::formatOk
    return self.uglySide.call('ritual_get_15QPicturePrivate8formatOk')

  @formatMajor.GET
  def _getFormatMajor(self) -> int:
    """
    Reads Qt's data member 'int QPicturePrivate::formatMajor'.
    """
    #  reads the data member int QPicturePrivate::formatMajor
    return self.uglySide.call('ritual_get_15QPicturePrivate11formatMajor')

  @formatMinor.GET
  def _getFormatMinor(self) -> int:
    """
    Reads Qt's data member 'int QPicturePrivate::formatMinor'.
    """
    #  reads the data member int QPicturePrivate::formatMinor
    return self.uglySide.call('ritual_get_15QPicturePrivate11formatMinor')

  @brect.GET
  def _getBrect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QPicturePrivate::brect' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QPicturePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QRect QPicturePrivate::brect
    address = self.uglySide.call('ritual_get_15QPicturePrivate5brect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @override_rect.GET
  def _getOverride_rect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QPicturePrivate::override_rect' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPicturePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRect QPicturePrivate::override_rect
    address = self.uglySide.call(
        'ritual_get_15QPicturePrivate13override_rect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @in_memory_only.GET
  def _getIn_memory_only(self) -> bool:
    """
    Reads Qt's data member 'bool QPicturePrivate::in_memory_only'.
    """
    #  reads the data member bool QPicturePrivate::in_memory_only
    return self.uglySide.call('ritual_get_15QPicturePrivate14in_memory_only')

  @image_list.GET
  def _getImage_list(self) -> QList[QImage]:
    """
    Reads Qt's data member 'QList<QImage> QPicturePrivate::image_list' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPicturePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QImage> QPicturePrivate::image_list
    address = self.uglySide.call('ritual_get_15QPicturePrivate10image_list')
    from . import QImage
    return QList[QImage]._cuteInside(address, self)

  @pixmap_list.GET
  def _getPixmap_list(self) -> QList[QPixmap]:
    """
    Reads Qt's data member 'QList<QPixmap> QPicturePrivate::pixmap_list' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPicturePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QPixmap> QPicturePrivate::pixmap_list
    address = self.uglySide.call('ritual_get_15QPicturePrivate11pixmap_list')
    from . import QPixmap
    return QList[QPixmap]._cuteInside(address, self)

  @brush_list.GET
  def _getBrush_list(self) -> QList[QBrush]:
    """
    Reads Qt's data member 'QList<QBrush> QPicturePrivate::brush_list' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPicturePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QBrush> QPicturePrivate::brush_list
    address = self.uglySide.call('ritual_get_15QPicturePrivate10brush_list')
    from . import QBrush
    return QList[QBrush]._cuteInside(address, self)

  @pen_list.GET
  def _getPen_list(self) -> QList[QPen]:
    """
    Reads Qt's data member 'QList<QPen> QPicturePrivate::pen_list' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPicturePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QPen> QPicturePrivate::pen_list
    address = self.uglySide.call('ritual_get_15QPicturePrivate8pen_list')
    from . import QPen
    return QList[QPen]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.SET
  def _setRef(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QPicturePrivate::ref'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('ref', value, QAtomicInt)
    #  writes the data member QAtomicInt QPicturePrivate::ref
    self.uglySide.call(
        'ritual_set_15QPicturePrivate3ref', self._valueOf(value),
    )

  @pictbData.SET
  def _setPictbData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QPicturePrivate::pictbData'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('pictbData', value, QByteArray)
    #  writes the data member QByteArray QPicturePrivate::pictbData
    self.uglySide.call(
        'ritual_set_15QPicturePrivate9pictbData', self._valueOf(value),
    )

  @trecs.SET
  def _setTrecs(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPicturePrivate::trecs'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('trecs', value, int)
    #  writes the data member int QPicturePrivate::trecs
    self.uglySide.call('ritual_set_15QPicturePrivate5trecs', value)

  @formatOk.SET
  def _setFormatOk(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPicturePrivate::formatOk'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('formatOk', value, bool)
    #  writes the data member bool QPicturePrivate::formatOk
    self.uglySide.call('ritual_set_15QPicturePrivate8formatOk', value)

  @formatMajor.SET
  def _setFormatMajor(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPicturePrivate::formatMajor'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('formatMajor', value, int)
    #  writes the data member int QPicturePrivate::formatMajor
    self.uglySide.call('ritual_set_15QPicturePrivate11formatMajor', value)

  @formatMinor.SET
  def _setFormatMinor(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPicturePrivate::formatMinor'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('formatMinor', value, int)
    #  writes the data member int QPicturePrivate::formatMinor
    self.uglySide.call('ritual_set_15QPicturePrivate11formatMinor', value)

  @brect.SET
  def _setBrect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QPicturePrivate::brect'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('brect', value, QRect)
    #  writes the data member QRect QPicturePrivate::brect
    self.uglySide.call(
        'ritual_set_15QPicturePrivate5brect', self._valueOf(value),
    )

  @override_rect.SET
  def _setOverride_rect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QPicturePrivate::override_rect'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('override_rect', value, QRect)
    #  writes the data member QRect QPicturePrivate::override_rect
    self.uglySide.call(
        'ritual_set_15QPicturePrivate13override_rect', self._valueOf(value),
    )

  @in_memory_only.SET
  def _setIn_memory_only(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPicturePrivate::in_memory_only'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('in_memory_only', value, bool)
    #  writes the data member bool QPicturePrivate::in_memory_only
    self.uglySide.call('ritual_set_15QPicturePrivate14in_memory_only', value)

  @image_list.SET
  def _setImage_list(self, value: QList[QImage]) -> None:
    """
    Writes Qt's data member 'QList<QImage> QPicturePrivate::image_list'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QImage
    if isinstance(value, (list, tuple)):
      value = QList[QImage](value)
    if not isinstance(value, QList[QImage]):
      raise TypeException('image_list', value, QList[QImage])
    #  writes the data member QList<QImage> QPicturePrivate::image_list
    self.uglySide.call(
        'ritual_set_15QPicturePrivate10image_list', self._valueOf(value),
    )

  @pixmap_list.SET
  def _setPixmap_list(self, value: QList[QPixmap]) -> None:
    """
    Writes Qt's data member 'QList<QPixmap> QPicturePrivate::pixmap_list'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPixmap
    if isinstance(value, (list, tuple)):
      value = QList[QPixmap](value)
    if not isinstance(value, QList[QPixmap]):
      raise TypeException('pixmap_list', value, QList[QPixmap])
    #  writes the data member QList<QPixmap> QPicturePrivate::pixmap_list
    self.uglySide.call(
        'ritual_set_15QPicturePrivate11pixmap_list', self._valueOf(value),
    )

  @brush_list.SET
  def _setBrush_list(self, value: QList[QBrush]) -> None:
    """
    Writes Qt's data member 'QList<QBrush> QPicturePrivate::brush_list'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QBrush
    if isinstance(value, (list, tuple)):
      value = QList[QBrush](value)
    if not isinstance(value, QList[QBrush]):
      raise TypeException('brush_list', value, QList[QBrush])
    #  writes the data member QList<QBrush> QPicturePrivate::brush_list
    self.uglySide.call(
        'ritual_set_15QPicturePrivate10brush_list', self._valueOf(value),
    )

  @pen_list.SET
  def _setPen_list(self, value: QList[QPen]) -> None:
    """
    Writes Qt's data member 'QList<QPen> QPicturePrivate::pen_list'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QPen
    if isinstance(value, (list, tuple)):
      value = QList[QPen](value)
    if not isinstance(value, QList[QPen]):
      raise TypeException('pen_list', value, QList[QPen])
    #  writes the data member QList<QPen> QPicturePrivate::pen_list
    self.uglySide.call(
        'ritual_set_15QPicturePrivate8pen_list', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPicturePrivate:
    """
    Gives a new QPicturePrivate made by Qt's copy constructor: a C++
    QPicturePrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QPicturePrivate(self)

  def __deepcopy__(self, memo: dict) -> QPicturePrivate:
    """As '__copy__': C++ copies a QPicturePrivate whole."""
    return QPicturePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QPicturePrivate::QPicturePrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpictureprivate.html#QPicturePrivate
    """
    #  QPicturePrivate::QPicturePrivate()
    self._noteCreation(QPicturePrivate, lambda: Rituals.call(
        'ritual_ZN15QPicturePrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPicturePrivate) -> None:
    """
    Notes what was given, for Qt's 'QPicturePrivate::QPicturePrivate(const
    QPicturePrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpictureprivate.html#QPicturePrivate

    Parameters
    ----------

    other : QPicturePrivate
      Passed on as a value: Qt reads the C++ QPicturePrivate, which stays
      Python's own.
    """
    #  QPicturePrivate::QPicturePrivate(const QPicturePrivate &other)
    self._noteCreation(QPicturePrivate, lambda: Rituals.call(
        'ritual_ZN15QPicturePrivateC1ERKS_', self._valueOf(other),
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

  @staticmethod
  def checkFormat(*__, **_) -> Never:
    """
    Qt's 'bool QPicturePrivate::checkFormat()': leans on 'qt_mfhdr_tag',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QPicturePrivate.checkFormat' has no cute function yet. Qt's 'bool "
        "QPicturePrivate::checkFormat()': leans on 'qt_mfhdr_tag', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def resetFormat(*__, **_) -> Never:
    """
    Qt's 'void QPicturePrivate::resetFormat()': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file: use
    of undeclared identifier 'mfhdr_maj'.
    """
    raise NotImplementedError(
        "'QPicturePrivate.resetFormat' has no cute function yet. Qt's 'void "
        "QPicturePrivate::resetFormat()': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "use of undeclared identifier 'mfhdr_maj'.")
