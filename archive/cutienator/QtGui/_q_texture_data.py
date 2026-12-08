"""
QTextureData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qdrawhelper_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QTextureData to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from . import QImage

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QTextureData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextureData: a plain Python object standing in front
  of one C++ QTextureData.

  C++ hands a QTextureData around as a copy, so every C++ QTextureData behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextureData that has a ritual and that Python can
  call so far, 1 name in all: 'scanLine'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QTextureData that Python can
  read are attributes, 13 in all: 'imageData', 'width', 'height', 'x1', 'y1',
  'x2', 'y2', 'bytesPerLine', 'format', 'colorTable', 'hasAlpha', 'type',
  'const_alpha'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextureData::~QTextureData()': the destructor: Python removes its
    C++ QTextureData by it, and has no other use for it.
  - Qt's 'writes the data member const uchar * QTextureData::imageData': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member const QList<QRgb> *
    QTextureData::colorTable': a data member of a type Python has no way to
    hand over yet.

  What to expect
  --------------

  - The C++ QTextureData is created at the first use, not by
    'QTextureData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextureData back gives a copy the ritual made for
    Python, in a new cute QTextureData.
  """

  #  The enums Qt writes inside QTextureData, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum):
    """
    The enum 'QTextureData::Type' of Qt, with the 3 names Qt gives in it.
    """

    Plain = Kee[int](0)
    Tiled = Kee[int](1)
    Pattern = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextureData'

  #  Qt's '~QTextureData()'. Naming it makes this a value class: Python owns
  #  every C++ QTextureData behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QTextureDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTextureData, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  imageData = Field()
  width = Field()
  height = Field()
  x1 = Field()
  y1 = Field()
  x2 = Field()
  y2 = Field()
  bytesPerLine = Field()
  format = Field()
  colorTable = Field()
  hasAlpha = Field()
  type = Field()
  const_alpha = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @imageData.GET
  def _getImageData(self) -> Optional[int]:
    """
    Reads Qt's data member 'const uchar * QTextureData::imageData'.
    """
    #  reads the data member const uchar * QTextureData::imageData
    return self.uglySide.call('ritual_get_12QTextureData9imageData')

  @width.GET
  def _getWidth(self) -> int:
    """
    Reads Qt's data member 'int QTextureData::width'.
    """
    #  reads the data member int QTextureData::width
    return self.uglySide.call('ritual_get_12QTextureData5width')

  @height.GET
  def _getHeight(self) -> int:
    """
    Reads Qt's data member 'int QTextureData::height'.
    """
    #  reads the data member int QTextureData::height
    return self.uglySide.call('ritual_get_12QTextureData6height')

  @x1.GET
  def _getX1(self) -> int:
    """
    Reads Qt's data member 'int QTextureData::x1'.
    """
    #  reads the data member int QTextureData::x1
    return self.uglySide.call('ritual_get_12QTextureData2x1')

  @y1.GET
  def _getY1(self) -> int:
    """
    Reads Qt's data member 'int QTextureData::y1'.
    """
    #  reads the data member int QTextureData::y1
    return self.uglySide.call('ritual_get_12QTextureData2y1')

  @x2.GET
  def _getX2(self) -> int:
    """
    Reads Qt's data member 'int QTextureData::x2'.
    """
    #  reads the data member int QTextureData::x2
    return self.uglySide.call('ritual_get_12QTextureData2x2')

  @y2.GET
  def _getY2(self) -> int:
    """
    Reads Qt's data member 'int QTextureData::y2'.
    """
    #  reads the data member int QTextureData::y2
    return self.uglySide.call('ritual_get_12QTextureData2y2')

  @bytesPerLine.GET
  def _getBytesPerLine(self) -> int:
    """
    Reads Qt's data member 'qsizetype QTextureData::bytesPerLine'.
    """
    #  reads the data member qsizetype QTextureData::bytesPerLine
    return self.uglySide.call('ritual_get_12QTextureData12bytesPerLine')

  @format.GET
  def _getFormat(self) -> QImage.Format:
    """
    Reads Qt's data member 'QImage::Format QTextureData::format'.
    """
    #  reads the data member QImage::Format QTextureData::format
    return QImage.Format(self.uglySide.call(
        'ritual_get_12QTextureData6format',
    ))

  @colorTable.GET
  def _getColorTable(self) -> Optional[int]:
    """
    Reads Qt's data member 'const QList<QRgb> * QTextureData::colorTable'.
    """
    #  reads the data member const QList<QRgb> * QTextureData::colorTable
    return self.uglySide.call('ritual_get_12QTextureData10colorTable')

  @hasAlpha.GET
  def _getHasAlpha(self) -> bool:
    """
    Reads Qt's data member 'bool QTextureData::hasAlpha'.
    """
    #  reads the data member bool QTextureData::hasAlpha
    return self.uglySide.call('ritual_get_12QTextureData8hasAlpha')

  @type.GET
  def _getType(self) -> Type:
    """
    Reads Qt's data member 'QTextureData::Type QTextureData::type'.
    """
    #  reads the data member Type QTextureData::type
    return QTextureData.Type(self.uglySide.call(
        'ritual_get_12QTextureData4type',
    ))

  @const_alpha.GET
  def _getConst_alpha(self) -> int:
    """
    Reads Qt's data member 'int QTextureData::const_alpha'.
    """
    #  reads the data member int QTextureData::const_alpha
    return self.uglySide.call('ritual_get_12QTextureData11const_alpha')

  @overload(int)
  def scanLine(self, y: int) -> Optional[int]:
    """
    Calls Qt's 'const uchar *QTextureData::scanLine(int y) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexturedata.html#scanLine

    Parameters
    ----------

    y : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const uchar *', as a number; None when Qt
      gave back no address.
    """
    #  const uchar *QTextureData::scanLine(int y) const
    return self.uglySide.call('ritual_ZNK12QTextureData8scanLineEi', y)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @width.SET
  def _setWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextureData::width'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('width', value, int)
    #  writes the data member int QTextureData::width
    self.uglySide.call('ritual_set_12QTextureData5width', value)

  @height.SET
  def _setHeight(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextureData::height'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('height', value, int)
    #  writes the data member int QTextureData::height
    self.uglySide.call('ritual_set_12QTextureData6height', value)

  @x1.SET
  def _setX1(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextureData::x1'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('x1', value, int)
    #  writes the data member int QTextureData::x1
    self.uglySide.call('ritual_set_12QTextureData2x1', value)

  @y1.SET
  def _setY1(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextureData::y1'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('y1', value, int)
    #  writes the data member int QTextureData::y1
    self.uglySide.call('ritual_set_12QTextureData2y1', value)

  @x2.SET
  def _setX2(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextureData::x2'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('x2', value, int)
    #  writes the data member int QTextureData::x2
    self.uglySide.call('ritual_set_12QTextureData2x2', value)

  @y2.SET
  def _setY2(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextureData::y2'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('y2', value, int)
    #  writes the data member int QTextureData::y2
    self.uglySide.call('ritual_set_12QTextureData2y2', value)

  @bytesPerLine.SET
  def _setBytesPerLine(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QTextureData::bytesPerLine'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bytesPerLine', value, int)
    #  writes the data member qsizetype QTextureData::bytesPerLine
    self.uglySide.call('ritual_set_12QTextureData12bytesPerLine', value)

  @format.SET
  def _setFormat(self, value: QImage.Format) -> None:
    """
    Writes Qt's data member 'QImage::Format QTextureData::format'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QImage.Format):
      raise TypeException('format', value, QImage.Format)
    #  writes the data member QImage::Format QTextureData::format
    self.uglySide.call('ritual_set_12QTextureData6format', value.value)

  @hasAlpha.SET
  def _setHasAlpha(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTextureData::hasAlpha'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasAlpha', value, bool)
    #  writes the data member bool QTextureData::hasAlpha
    self.uglySide.call('ritual_set_12QTextureData8hasAlpha', value)

  @type.SET
  def _setType(self, value: Type) -> None:
    """
    Writes Qt's data member 'QTextureData::Type QTextureData::type'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QTextureData.Type):
      raise TypeException('type', value, QTextureData.Type)
    #  writes the data member Type QTextureData::type
    self.uglySide.call('ritual_set_12QTextureData4type', value.value)

  @const_alpha.SET
  def _setConst_alpha(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextureData::const_alpha'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('const_alpha', value, int)
    #  writes the data member int QTextureData::const_alpha
    self.uglySide.call('ritual_set_12QTextureData11const_alpha', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextureData:
    """
    Gives a new QTextureData made by Qt's copy constructor: a C++
    QTextureData of its own, which Python owns, holding what this one holds.
    """
    return QTextureData(self)

  def __deepcopy__(self, memo: dict) -> QTextureData:
    """As '__copy__': C++ copies a QTextureData whole."""
    return QTextureData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QTextureData::QTextureData()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtexturedata.html#QTextureData
    """
    #  QTextureData::QTextureData()
    self._noteCreation(QTextureData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QTextureDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTextureData) -> None:
    """
    Notes what was given, for Qt's 'QTextureData::QTextureData(const
    QTextureData &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtexturedata.html#QTextureData

    Parameters
    ----------

    other : QTextureData
      Passed on as a value: Qt reads the C++ QTextureData, which stays
      Python's own.
    """
    #  QTextureData::QTextureData(const QTextureData &other)
    self._noteCreation(QTextureData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QTextureDataC1ERKS_', self._valueOf(other),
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
