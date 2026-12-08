"""
QCanvasImagePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcanvasimage_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QCanvasImagePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QSharedData

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QCanvasImage
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCanvasImage = WAIT['QCanvasImage']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCanvasImagePrivate(QSharedData):
  """
  The cute side of Qt's QCanvasImagePrivate: a plain Python object standing
  in front of one C++ QCanvasImagePrivate.

  It is built on the cute 'QSharedData', as Qt's QCanvasImagePrivate is built
  on Qt's QSharedData, and has everything that class has.

  C++ hands a QCanvasImagePrivate around as a copy, so every C++
  QCanvasImagePrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCanvasImagePrivate that has a ritual and that
  Python can call so far, 1 name in all: 'get'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QCanvasImagePrivate
  that Python can read are attributes, 7 in all: 'id', 'width', 'height',
  'devicePixelRatio', 'type', 'sizeInBytes', 'tintColor'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QCanvasImagePrivate *QCanvasImagePrivate::get(const
    QCanvasImage *image)': takes in Python what 'QCanvasImagePrivate
    *QCanvasImagePrivate::get(QCanvasImage *image)' takes.
  - Qt's 'QCanvasImagePrivate::~QCanvasImagePrivate()': the destructor:
    Python removes its C++ QCanvasImagePrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QCanvasImagePrivate is created at the first use, not by
    'QCanvasImagePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCanvasImagePrivate back gives a copy the ritual made
    for Python, in a new cute QCanvasImagePrivate.
  """

  #  The enums Qt writes inside QCanvasImagePrivate, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class DataType(CuteNum, scoped=True):
    """
    The enum 'QCanvasImagePrivate::DataType' of Qt, with the 4 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Unknown = Kee[int](0)
    GradientTextureFromImage = Kee[int](1)
    TextureFromImage = Kee[int](2)
    ImportedTexture = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QCanvasImage)
  @overload(NoneType)
  def get(image: Optional[QCanvasImage]) -> Optional[QCanvasImagePrivate]:
    """
    Calls Qt's 'QCanvasImagePrivate *QCanvasImagePrivate::get(QCanvasImage
    *image)'.

    Qt's own words: https://doc.qt.io/qt-6/qcanvasimageprivate.html#get

    Parameters
    ----------

    image : Optional[QCanvasImage]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QCanvasImagePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCanvasImagePrivate *QCanvasImagePrivate::get(QCanvasImage *image)
    address = Rituals.callFrom(
        'QtCanvasPainter',
        'ritual_ZN19QCanvasImagePrivate3getEP12QCanvasImage',
        CuteMixin._addressOf(image),
    )
    return QCanvasImagePrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCanvasImagePrivate'

  #  Qt's '~QCanvasImagePrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QCanvasImagePrivate behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QCanvasImagePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCanvasImagePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  id = Field()
  width = Field()
  height = Field()
  devicePixelRatio = Field()
  type = Field()
  sizeInBytes = Field()
  tintColor = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.GET
  def _getId(self) -> int:
    """
    Reads Qt's data member 'int QCanvasImagePrivate::id'.
    """
    #  reads the data member int QCanvasImagePrivate::id
    return self.uglySide.call('ritual_get_19QCanvasImagePrivate2id')

  @width.GET
  def _getWidth(self) -> int:
    """
    Reads Qt's data member 'int QCanvasImagePrivate::width'.
    """
    #  reads the data member int QCanvasImagePrivate::width
    return self.uglySide.call('ritual_get_19QCanvasImagePrivate5width')

  @height.GET
  def _getHeight(self) -> int:
    """
    Reads Qt's data member 'int QCanvasImagePrivate::height'.
    """
    #  reads the data member int QCanvasImagePrivate::height
    return self.uglySide.call('ritual_get_19QCanvasImagePrivate6height')

  @devicePixelRatio.GET
  def _getDevicePixelRatio(self) -> float:
    """
    Reads Qt's data member 'qreal QCanvasImagePrivate::devicePixelRatio'.
    """
    #  reads the data member qreal QCanvasImagePrivate::devicePixelRatio
    return self.uglySide.call(
        'ritual_get_19QCanvasImagePrivate16devicePixelRatio',
    )

  @type.GET
  def _getType(self) -> DataType:
    """
    Reads Qt's data member 'QCanvasImagePrivate::DataType
    QCanvasImagePrivate::type'.
    """
    #  reads the data member DataType QCanvasImagePrivate::type
    return QCanvasImagePrivate.DataType(self.uglySide.call(
        'ritual_get_19QCanvasImagePrivate4type',
    ))

  @sizeInBytes.GET
  def _getSizeInBytes(self) -> int:
    """
    Reads Qt's data member 'qsizetype QCanvasImagePrivate::sizeInBytes'.
    """
    #  reads the data member qsizetype QCanvasImagePrivate::sizeInBytes
    return self.uglySide.call(
        'ritual_get_19QCanvasImagePrivate11sizeInBytes',
    )

  @tintColor.GET
  def _getTintColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QCanvasImagePrivate::tintColor' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QCanvasImagePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor QCanvasImagePrivate::tintColor
    address = self.uglySide.call(
        'ritual_get_19QCanvasImagePrivate9tintColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.SET
  def _setId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCanvasImagePrivate::id'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('id', value, int)
    #  writes the data member int QCanvasImagePrivate::id
    self.uglySide.call('ritual_set_19QCanvasImagePrivate2id', value)

  @width.SET
  def _setWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCanvasImagePrivate::width'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('width', value, int)
    #  writes the data member int QCanvasImagePrivate::width
    self.uglySide.call('ritual_set_19QCanvasImagePrivate5width', value)

  @height.SET
  def _setHeight(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCanvasImagePrivate::height'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('height', value, int)
    #  writes the data member int QCanvasImagePrivate::height
    self.uglySide.call('ritual_set_19QCanvasImagePrivate6height', value)

  @devicePixelRatio.SET
  def _setDevicePixelRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCanvasImagePrivate::devicePixelRatio'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('devicePixelRatio', value, int, float)
    #  writes the data member qreal QCanvasImagePrivate::devicePixelRatio
    self.uglySide.call(
        'ritual_set_19QCanvasImagePrivate16devicePixelRatio', value,
    )

  @type.SET
  def _setType(self, value: DataType) -> None:
    """
    Writes Qt's data member 'QCanvasImagePrivate::DataType
    QCanvasImagePrivate::type'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QCanvasImagePrivate.DataType):
      raise TypeException('type', value, QCanvasImagePrivate.DataType)
    #  writes the data member DataType QCanvasImagePrivate::type
    self.uglySide.call('ritual_set_19QCanvasImagePrivate4type', value.value)

  @sizeInBytes.SET
  def _setSizeInBytes(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QCanvasImagePrivate::sizeInBytes'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sizeInBytes', value, int)
    #  writes the data member qsizetype QCanvasImagePrivate::sizeInBytes
    self.uglySide.call(
        'ritual_set_19QCanvasImagePrivate11sizeInBytes', value,
    )

  @tintColor.SET
  def _setTintColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QCanvasImagePrivate::tintColor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('tintColor', value, QColor)
    #  writes the data member QColor QCanvasImagePrivate::tintColor
    self.uglySide.call(
        'ritual_set_19QCanvasImagePrivate9tintColor', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCanvasImagePrivate:
    """
    Gives a new QCanvasImagePrivate made by Qt's copy constructor: a C++
    QCanvasImagePrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QCanvasImagePrivate(self)

  def __deepcopy__(self, memo: dict) -> QCanvasImagePrivate:
    """As '__copy__': C++ copies a QCanvasImagePrivate whole."""
    return QCanvasImagePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCanvasImagePrivate::QCanvasImagePrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasimageprivate.html#QCanvasImagePrivate
    """
    #  QCanvasImagePrivate::QCanvasImagePrivate()
    self._noteCreation(QCanvasImagePrivate, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN19QCanvasImagePrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCanvasImagePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QCanvasImagePrivate::QCanvasImagePrivate(const QCanvasImagePrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasimageprivate.html#QCanvasImagePrivate

    Parameters
    ----------

    other : QCanvasImagePrivate
      Passed on as a value: Qt reads the C++ QCanvasImagePrivate, which stays
      Python's own.
    """
    #  QCanvasImagePrivate::QCanvasImagePrivate(const QCanvasImagePrivate
    #      &other)
    self._noteCreation(QCanvasImagePrivate, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN19QCanvasImagePrivateC1ERKS_',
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
