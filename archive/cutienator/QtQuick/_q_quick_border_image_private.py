"""
QQuickBorderImagePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickborderimage_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickBorderImagePrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QQuickBorderImage, QQuickImageBasePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRectF, QSize, QSizeF
  from . import QQuickScaleGrid
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickScaleGrid = WAIT['QQuickScaleGrid']
  QRectF = WAIT['QRectF']
  QSize = WAIT['QSize']
  QSizeF = WAIT['QSizeF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickBorderImagePrivate(QQuickImageBasePrivate):
  """
  The cute side of Qt's QQuickBorderImagePrivate: a plain Python object
  standing in front of one C++ QQuickBorderImagePrivate.

  It is built on the cute 'QQuickImageBasePrivate', as Qt's
  QQuickBorderImagePrivate is built on Qt's QQuickImageBasePrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickBorderImagePrivate that has a ritual and that
  Python can call so far, 3 names in all: 'q_func', 'getScaleGrid',
  'calculateRects'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QQuickBorderImagePrivate that Python can read are
  attributes, 6 in all: 'sciurl', 'border', 'horizontalTileMode',
  'verticalTileMode', 'pixmapChanged', 'sciReply'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickBorderImage *QQuickBorderImagePrivate::q_func() const':
    takes in Python what 'QQuickBorderImage
    *QQuickBorderImagePrivate::q_func()' takes.
  - Qt's 'QQuickBorderImagePrivate::~QQuickBorderImagePrivate()': the
    destructor: Python never removes a C++ QQuickBorderImagePrivate.

  What to expect
  --------------

  - The C++ QQuickBorderImagePrivate is created at the first use, not by
    'QQuickBorderImagePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickBorderImagePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(
      QQuickScaleGrid, QSize, QSizeF, int, int, float, QRectF, QRectF,
      QRectF, QRectF,
  )
  @overload(
      QQuickScaleGrid, QSize, QSizeF, int, int, float, QRectF, QRectF,
      QRectF, NoneType,
  )
  @overload(
      QQuickScaleGrid, QSize, QSizeF, int, int, float, QRectF, QRectF,
      NoneType, QRectF,
  )
  @overload(
      QQuickScaleGrid, QSize, QSizeF, int, int, float, QRectF, QRectF,
      NoneType, NoneType,
  )
  @overload(
      QQuickScaleGrid, QSize, QSizeF, int, int, float, QRectF, NoneType,
      QRectF, QRectF,
  )
  @overload(
      QQuickScaleGrid, QSize, QSizeF, int, int, float, QRectF, NoneType,
      QRectF, NoneType,
  )
  @overload(
      QQuickScaleGrid, QSize, QSizeF, int, int, float, QRectF, NoneType,
      NoneType, QRectF,
  )
  @overload(
      QQuickScaleGrid, QSize, QSizeF, int, int, float, QRectF, NoneType,
      NoneType, NoneType,
  )
  @overload(
      QQuickScaleGrid, QSize, QSizeF, int, int, float, NoneType, QRectF,
      QRectF, QRectF,
  )
  @overload(
      QQuickScaleGrid, QSize, QSizeF, int, int, float, NoneType, QRectF,
      QRectF, NoneType,
  )
  @overload(
      QQuickScaleGrid, QSize, QSizeF, int, int, float, NoneType, QRectF,
      NoneType, QRectF,
  )
  @overload(
      QQuickScaleGrid, QSize, QSizeF, int, int, float, NoneType, QRectF,
      NoneType, NoneType,
  )
  @overload(
      QQuickScaleGrid, QSize, QSizeF, int, int, float, NoneType, NoneType,
      QRectF, QRectF,
  )
  @overload(
      QQuickScaleGrid, QSize, QSizeF, int, int, float, NoneType, NoneType,
      QRectF, NoneType,
  )
  @overload(
      QQuickScaleGrid, QSize, QSizeF, int, int, float, NoneType, NoneType,
      NoneType, QRectF,
  )
  @overload(
      QQuickScaleGrid, QSize, QSizeF, int, int, float, NoneType, NoneType,
      NoneType, NoneType,
  )
  @overload(
      NoneType, QSize, QSizeF, int, int, float, QRectF, QRectF, QRectF,
      QRectF,
  )
  @overload(
      NoneType, QSize, QSizeF, int, int, float, QRectF, QRectF, QRectF,
      NoneType,
  )
  @overload(
      NoneType, QSize, QSizeF, int, int, float, QRectF, QRectF, NoneType,
      QRectF,
  )
  @overload(
      NoneType, QSize, QSizeF, int, int, float, QRectF, QRectF, NoneType,
      NoneType,
  )
  @overload(
      NoneType, QSize, QSizeF, int, int, float, QRectF, NoneType, QRectF,
      QRectF,
  )
  @overload(
      NoneType, QSize, QSizeF, int, int, float, QRectF, NoneType, QRectF,
      NoneType,
  )
  @overload(
      NoneType, QSize, QSizeF, int, int, float, QRectF, NoneType, NoneType,
      QRectF,
  )
  @overload(
      NoneType, QSize, QSizeF, int, int, float, QRectF, NoneType, NoneType,
      NoneType,
  )
  @overload(
      NoneType, QSize, QSizeF, int, int, float, NoneType, QRectF, QRectF,
      QRectF,
  )
  @overload(
      NoneType, QSize, QSizeF, int, int, float, NoneType, QRectF, QRectF,
      NoneType,
  )
  @overload(
      NoneType, QSize, QSizeF, int, int, float, NoneType, QRectF, NoneType,
      QRectF,
  )
  @overload(
      NoneType, QSize, QSizeF, int, int, float, NoneType, QRectF, NoneType,
      NoneType,
  )
  @overload(
      NoneType, QSize, QSizeF, int, int, float, NoneType, NoneType, QRectF,
      QRectF,
  )
  @overload(
      NoneType, QSize, QSizeF, int, int, float, NoneType, NoneType, QRectF,
      NoneType,
  )
  @overload(
      NoneType, QSize, QSizeF, int, int, float, NoneType, NoneType, NoneType,
      QRectF,
  )
  @overload(
      NoneType, QSize, QSizeF, int, int, float, NoneType, NoneType, NoneType,
      NoneType,
  )
  def calculateRects(
      border: Optional[QQuickScaleGrid],
      sourceSize: QSize,
      targetSize: QSizeF,
      horizontalTileMode: int,
      verticalTileMode: int,
      devicePixelRatio: float,
      targetRect: Optional[QRectF],
      innerTargetRect: Optional[QRectF],
      innerSourceRect: Optional[QRectF],
      subSourceRect: Optional[QRectF],
  ) -> None:
    """
    Calls Qt's 'void QQuickBorderImagePrivate::calculateRects(const
    QQuickScaleGrid *border, const QSize &sourceSize, const QSizeF
    &targetSize, int horizontalTileMode, int verticalTileMode, qreal
    devicePixelRatio, QRectF *targetRect, QRectF *innerTargetRect, QRectF
    *innerSourceRect, QRectF *subSourceRect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickborderimageprivate.html#calculateRects

    Parameters
    ----------

    border : Optional[QQuickScaleGrid]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    sourceSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    targetSize : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.

    horizontalTileMode : int
      Passed on as it is.

    verticalTileMode : int
      Passed on as it is.

    devicePixelRatio : float
      Passed on as it is.

    targetRect : Optional[QRectF]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    innerTargetRect : Optional[QRectF]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    innerSourceRect : Optional[QRectF]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    subSourceRect : Optional[QRectF]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickBorderImagePrivate::calculateRects(const QQuickScaleGrid
    #      *border, const QSize &sourceSize, const QSizeF &targetSize, int
    #      horizontalTileMode, int verticalTileMode, qreal devicePixelRatio,
    #      QRectF *targetRect, QRectF *innerTargetRect, QRectF
    #      *innerSourceRect, QRectF *subSourceRect)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN24QQuickBorderImagePrivate14calculateRectsEPK15QQuickScal'
        'eGridRK5QSizeRK6QSizeFiidP6QRectFSA_SA_SA_',
        CuteMixin._addressOf(border), CuteMixin._valueOf(sourceSize),
        CuteMixin._valueOf(targetSize), horizontalTileMode, verticalTileMode,
        devicePixelRatio, CuteMixin._addressOf(targetRect),
        CuteMixin._addressOf(innerTargetRect),
        CuteMixin._addressOf(innerSourceRect),
        CuteMixin._addressOf(subSourceRect),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickBorderImagePrivate'

  #  A C++ QQuickBorderImagePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickBorderImagePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickBorderImagePrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  sciurl = Field()
  border = Field()
  horizontalTileMode = Field()
  verticalTileMode = Field()
  pixmapChanged = Field()
  sciReply = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sciurl.GET
  def _getSciurl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQuickBorderImagePrivate::sciurl' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickBorderImagePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QUrl QQuickBorderImagePrivate::sciurl
    address = self.uglySide.call(
        'ritual_get_24QQuickBorderImagePrivate6sciurl',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @border.GET
  def _getBorder(self) -> Optional[QQuickScaleGrid]:
    """
    Reads Qt's data member 'QQuickScaleGrid *
    QQuickBorderImagePrivate::border'.
    """
    #  reads the data member QQuickScaleGrid *
    #      QQuickBorderImagePrivate::border
    address = self.uglySide.call(
        'ritual_get_24QQuickBorderImagePrivate6border',
    )
    from . import QQuickScaleGrid
    return QQuickScaleGrid._cuteAt(address)

  @horizontalTileMode.GET
  def _getHorizontalTileMode(self) -> QQuickBorderImage.TileMode:
    """
    Reads Qt's data member 'QQuickBorderImage::TileMode
    QQuickBorderImagePrivate::horizontalTileMode'.
    """
    #  reads the data member QQuickBorderImage::TileMode
    #      QQuickBorderImagePrivate::horizontalTileMode
    return QQuickBorderImage.TileMode(self.uglySide.call(
        'ritual_get_24QQuickBorderImagePrivate18horizontalTileMode',
    ))

  @verticalTileMode.GET
  def _getVerticalTileMode(self) -> QQuickBorderImage.TileMode:
    """
    Reads Qt's data member 'QQuickBorderImage::TileMode
    QQuickBorderImagePrivate::verticalTileMode'.
    """
    #  reads the data member QQuickBorderImage::TileMode
    #      QQuickBorderImagePrivate::verticalTileMode
    return QQuickBorderImage.TileMode(self.uglySide.call(
        'ritual_get_24QQuickBorderImagePrivate16verticalTileMode',
    ))

  @pixmapChanged.GET
  def _getPixmapChanged(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickBorderImagePrivate::pixmapChanged'.
    """
    #  reads the data member bool QQuickBorderImagePrivate::pixmapChanged
    return self.uglySide.call(
        'ritual_get_24QQuickBorderImagePrivate13pixmapChanged',
    )

  @sciReply.GET
  def _getSciReply(self) -> Optional[QNetworkReply]:
    """
    Reads Qt's data member 'QNetworkReply *
    QQuickBorderImagePrivate::sciReply'.
    """
    #  reads the data member QNetworkReply *
    #      QQuickBorderImagePrivate::sciReply
    address = self.uglySide.call(
        'ritual_get_24QQuickBorderImagePrivate8sciReply',
    )
    from ..QtNetwork import QNetworkReply
    return QNetworkReply._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sciurl.SET
  def _setSciurl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQuickBorderImagePrivate::sciurl'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('sciurl', value, QUrl)
    #  writes the data member QUrl QQuickBorderImagePrivate::sciurl
    self.uglySide.call(
        'ritual_set_24QQuickBorderImagePrivate6sciurl', self._valueOf(value),
    )

  @border.SET
  def _setBorder(self, value: QQuickScaleGrid) -> None:
    """
    Writes Qt's data member 'QQuickScaleGrid *
    QQuickBorderImagePrivate::border'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickScaleGrid
    if not isinstance(value, (QQuickScaleGrid, NoneType)):
      raise TypeException('border', value, QQuickScaleGrid, NoneType)
    #  writes the data member QQuickScaleGrid *
    #      QQuickBorderImagePrivate::border
    self.uglySide.call(
        'ritual_set_24QQuickBorderImagePrivate6border',
        self._addressOf(value),
    )

  @horizontalTileMode.SET
  def _setHorizontalTileMode(
      self,
      value: QQuickBorderImage.TileMode,
  ) -> None:
    """
    Writes Qt's data member 'QQuickBorderImage::TileMode
    QQuickBorderImagePrivate::horizontalTileMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickBorderImage.TileMode):
      raise TypeException(
          'horizontalTileMode', value, QQuickBorderImage.TileMode)
    #  writes the data member QQuickBorderImage::TileMode
    #      QQuickBorderImagePrivate::horizontalTileMode
    self.uglySide.call(
        'ritual_set_24QQuickBorderImagePrivate18horizontalTileMode',
        value.value,
    )

  @verticalTileMode.SET
  def _setVerticalTileMode(self, value: QQuickBorderImage.TileMode) -> None:
    """
    Writes Qt's data member 'QQuickBorderImage::TileMode
    QQuickBorderImagePrivate::verticalTileMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickBorderImage.TileMode):
      raise TypeException(
          'verticalTileMode', value, QQuickBorderImage.TileMode)
    #  writes the data member QQuickBorderImage::TileMode
    #      QQuickBorderImagePrivate::verticalTileMode
    self.uglySide.call(
        'ritual_set_24QQuickBorderImagePrivate16verticalTileMode',
        value.value,
    )

  @pixmapChanged.SET
  def _setPixmapChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickBorderImagePrivate::pixmapChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('pixmapChanged', value, bool)
    #  writes the data member bool QQuickBorderImagePrivate::pixmapChanged
    self.uglySide.call(
        'ritual_set_24QQuickBorderImagePrivate13pixmapChanged', value,
    )

  @sciReply.SET
  def _setSciReply(self, value: QNetworkReply) -> None:
    """
    Writes Qt's data member 'QNetworkReply *
    QQuickBorderImagePrivate::sciReply'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtNetwork import QNetworkReply
    if not isinstance(value, (QNetworkReply, NoneType)):
      raise TypeException('sciReply', value, QNetworkReply, NoneType)
    #  writes the data member QNetworkReply *
    #      QQuickBorderImagePrivate::sciReply
    self.uglySide.call(
        'ritual_set_24QQuickBorderImagePrivate8sciReply',
        self._addressOf(value),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickBorderImagePrivate::QQuickBorderImagePrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickborderimageprivate.html
    """
    #  QQuickBorderImagePrivate::QQuickBorderImagePrivate()
    self._noteCreation(QQuickBorderImagePrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN24QQuickBorderImagePrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickBorderImage]:
    """
    Calls Qt's 'QQuickBorderImage *QQuickBorderImagePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickborderimageprivate.html#q_func

    Returns
    -------

    Optional[QQuickBorderImage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickBorderImage *QQuickBorderImagePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN24QQuickBorderImagePrivate6q_funcEv',
    )
    return QQuickBorderImage._cuteAt(address)

  def getScaleGrid(self) -> Optional[QQuickScaleGrid]:
    """
    Calls Qt's 'QQuickScaleGrid *QQuickBorderImagePrivate::getScaleGrid()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickborderimageprivate.html#getScaleGrid

    Returns
    -------

    Optional[QQuickScaleGrid]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickScaleGrid *QQuickBorderImagePrivate::getScaleGrid()
    address = self.uglySide.call(
        'ritual_ZN24QQuickBorderImagePrivate12getScaleGridEv',
    )
    from . import QQuickScaleGrid
    return QQuickScaleGrid._cuteAt(address)
