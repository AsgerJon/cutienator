"""
QPlatformCursorImage binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/qpa/qplatformcursor.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPoint
  from . import QImage
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QImage = WAIT['QImage']


class QPlatformCursorImage(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPlatformCursorImage: a plain Python object standing
  in front of one C++ QPlatformCursorImage.

  C++ hands a QPlatformCursorImage around as a copy, so every C++
  QPlatformCursorImage behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPlatformCursorImage that has a ritual and that
  Python can call so far, 4 names in all: 'image', 'hotspot', 'set',
  'createSystemCursor'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QPlatformCursorImage that Python can
  read are attributes, 2 in all: 'cursorImage', 'hot'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPlatformCursorImage::~QPlatformCursorImage()': the destructor:
    Python removes its C++ QPlatformCursorImage by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QPlatformCursorImage is created at the first use, not by
    'QPlatformCursorImage(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPlatformCursorImage back gives a copy the ritual
    made for Python, in a new cute QPlatformCursorImage.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int)
  def createSystemCursor(id: int) -> None:
    """
    Calls Qt's 'void QPlatformCursorImage::createSystemCursor(int id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformcursorimage.html#createSystemCursor

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  void QPlatformCursorImage::createSystemCursor(int id)
    Rituals.callFrom(
        'QtGui', 'ritual_ZN20QPlatformCursorImage18createSystemCursorEi', id,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformCursorImage'

  #  Qt's '~QPlatformCursorImage()'. Naming it makes this a value class:
  #  Python owns every C++ QPlatformCursorImage behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QPlatformCursorImageD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlatformCursorImage, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  cursorImage = Field()
  hot = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cursorImage.GET
  def _getCursorImage(self) -> QImage:
    """
    Reads Qt's data member 'QImage QPlatformCursorImage::cursorImage' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPlatformCursorImage. It keeps this object alive
    while it is held.
    """
    #  reads the data member QImage QPlatformCursorImage::cursorImage
    address = self.uglySide.call(
        'ritual_get_20QPlatformCursorImage11cursorImage',
    )
    from . import QImage
    return QImage._cuteInside(address, self)

  @hot.GET
  def _getHot(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QPlatformCursorImage::hot' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QPlatformCursorImage. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPoint QPlatformCursorImage::hot
    address = self.uglySide.call('ritual_get_20QPlatformCursorImage3hot')
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  def hotspot(self) -> QPoint:
    """
    Calls Qt's 'QPoint QPlatformCursorImage::hotspot() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformcursorimage.html#hotspot

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QPlatformCursorImage::hotspot() const
    address = self.uglySide.call(
        'ritual_ZNK20QPlatformCursorImage7hotspotEv',
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cursorImage.SET
  def _setCursorImage(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage QPlatformCursorImage::cursorImage'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QImage
    if not isinstance(value, QImage):
      raise TypeException('cursorImage', value, QImage)
    #  writes the data member QImage QPlatformCursorImage::cursorImage
    self.uglySide.call(
        'ritual_set_20QPlatformCursorImage11cursorImage',
        self._valueOf(value),
    )

  @hot.SET
  def _setHot(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QPlatformCursorImage::hot'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('hot', value, QPoint)
    #  writes the data member QPoint QPlatformCursorImage::hot
    self.uglySide.call(
        'ritual_set_20QPlatformCursorImage3hot', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPlatformCursorImage:
    """
    Gives a new QPlatformCursorImage made by Qt's copy constructor: a C++
    QPlatformCursorImage of its own, which Python owns, holding what this one
    holds.
    """
    return QPlatformCursorImage(self)

  def __deepcopy__(self, memo: dict) -> QPlatformCursorImage:
    """As '__copy__': C++ copies a QPlatformCursorImage whole."""
    return QPlatformCursorImage(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QPlatformCursorImage) -> None:
    """
    Notes what was given, for Qt's
    'QPlatformCursorImage::QPlatformCursorImage(const QPlatformCursorImage
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformcursorimage.html#QPlatformCursorImage

    Parameters
    ----------

    other : QPlatformCursorImage
      Passed on as a value: Qt reads the C++ QPlatformCursorImage, which
      stays Python's own.
    """
    #  QPlatformCursorImage::QPlatformCursorImage(const QPlatformCursorImage
    #      &other)
    self._noteCreation(QPlatformCursorImage, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN20QPlatformCursorImageC1ERKS_',
        self._valueOf(other),
    ))

  @overload(object, object, int, int, int, int)
  def __init__(
      self,
      data: object,
      mask: object,
      width: int,
      height: int,
      hotX: int,
      hotY: int,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QPlatformCursorImage::QPlatformCursorImage(const uchar *data, const
    uchar *mask, int width, int height, int hotX, int hotY)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformcursorimage.html#QPlatformCursorImage

    Parameters
    ----------

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    mask : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    hotX : int
      Passed on as it is.

    hotY : int
      Passed on as it is.
    """
    #  QPlatformCursorImage::QPlatformCursorImage(const uchar *data, const
    #      uchar *mask, int width, int height, int hotX, int hotY)
    data = self._memoryOf(data, ctypes.c_ubyte, False)
    mask = self._memoryOf(mask, ctypes.c_ubyte, False)
    self._noteCreation(QPlatformCursorImage, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN20QPlatformCursorImageC1EPKhS1_iiii',
        data[0], mask[0], width, height, hotX, hotY,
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

  def image(self) -> Optional[QImage]:
    """
    Calls Qt's 'QImage *QPlatformCursorImage::image()'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformcursorimage.html#image

    Returns
    -------

    Optional[QImage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QImage *QPlatformCursorImage::image()
    address = self.uglySide.call('ritual_ZN20QPlatformCursorImage5imageEv')
    from . import QImage
    return QImage._cuteAt(address)

  @overload(QImage, int, int)
  def set(self, image: QImage, hx: int, hy: int) -> None:
    """
    Calls Qt's 'void QPlatformCursorImage::set(const QImage &image, int hx,
    int hy)'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformcursorimage.html#set

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    hx : int
      Passed on as it is.

    hy : int
      Passed on as it is.
    """
    #  void QPlatformCursorImage::set(const QImage &image, int hx, int hy)
    self.uglySide.call(
        'ritual_ZN20QPlatformCursorImage3setERK6QImageii',
        self._valueOf(image), hx, hy,
    )

  @overload(Qt.CursorShape)
  def set(self, id: Qt.CursorShape) -> None:
    """
    Calls Qt's 'void QPlatformCursorImage::set(Qt::CursorShape a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformcursorimage.html#set

    Parameters
    ----------

    id : Qt.CursorShape
      Passed on as its number.
    """
    #  void QPlatformCursorImage::set(Qt::CursorShape a0)
    self.uglySide.call(
        'ritual_ZN20QPlatformCursorImage3setEN2Qt11CursorShapeE', id.value,
    )

  @overload(object, object, int, int, int, int)
  def set(
      self,
      data: object,
      mask: object,
      width: int,
      height: int,
      hotX: int,
      hotY: int,
  ) -> None:
    """
    Calls Qt's 'void QPlatformCursorImage::set(const uchar *data, const uchar
    *mask, int width, int height, int hotX, int hotY)'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformcursorimage.html#set

    Parameters
    ----------

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    mask : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    hotX : int
      Passed on as it is.

    hotY : int
      Passed on as it is.
    """
    #  void QPlatformCursorImage::set(const uchar *data, const uchar *mask,
    #      int width, int height, int hotX, int hotY)
    data = self._memoryOf(data, ctypes.c_ubyte, False)
    mask = self._memoryOf(mask, ctypes.c_ubyte, False)
    self.uglySide.call(
        'ritual_ZN20QPlatformCursorImage3setEPKhS1_iiii',
        data[0], mask[0], width, height, hotX, hotY,
    )
