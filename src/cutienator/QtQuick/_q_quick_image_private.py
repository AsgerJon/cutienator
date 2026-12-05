"""
QQuickImagePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickimage_p_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickImagePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QQuickImage, QQuickImageBasePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QImage
  from . import QQuickPixmap
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QImage = WAIT['QImage']
  QQuickPixmap = WAIT['QQuickPixmap']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickImagePrivate(QQuickImageBasePrivate):
  """
  The cute side of Qt's QQuickImagePrivate: a plain Python object standing in
  front of one C++ QQuickImagePrivate.

  It is built on the cute 'QQuickImageBasePrivate', as Qt's
  QQuickImagePrivate is built on Qt's QQuickImageBasePrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickImagePrivate that has a ritual and that Python
  can call so far, 3 names in all: 'q_func', 'setImage', 'setPixmap'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickImagePrivate that Python can read are attributes, 8 in all:
  'pixmapChanged', 'mipmap', 'hAlign', 'vAlign', 'fillMode', 'paintedWidth',
  'paintedHeight', 'provider'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickImage *QQuickImagePrivate::q_func() const': takes in
    Python what 'QQuickImage *QQuickImagePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQuickImagePrivate is created at the first use, not by
    'QQuickImagePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickImagePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickImagePrivate'

  #  A C++ QQuickImagePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickImagePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickImagePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  pixmapChanged = Field()
  mipmap = Field()
  hAlign = Field()
  vAlign = Field()
  fillMode = Field()
  paintedWidth = Field()
  paintedHeight = Field()
  provider = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pixmapChanged.GET
  def _getPixmapChanged(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickImagePrivate::pixmapChanged'.
    """
    #  reads the data member bool QQuickImagePrivate::pixmapChanged
    return self.uglySide.call(
        'ritual_get_18QQuickImagePrivate13pixmapChanged',
    )

  @mipmap.GET
  def _getMipmap(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickImagePrivate::mipmap'.
    """
    #  reads the data member bool QQuickImagePrivate::mipmap
    return self.uglySide.call('ritual_get_18QQuickImagePrivate6mipmap')

  @hAlign.GET
  def _getHAlign(self) -> QQuickImage.HAlignment:
    """
    Reads Qt's data member 'QQuickImage::HAlignment
    QQuickImagePrivate::hAlign'.
    """
    #  reads the data member QQuickImage::HAlignment
    #      QQuickImagePrivate::hAlign
    return QQuickImage.HAlignment(self.uglySide.call(
        'ritual_get_18QQuickImagePrivate6hAlign',
    ))

  @vAlign.GET
  def _getVAlign(self) -> QQuickImage.VAlignment:
    """
    Reads Qt's data member 'QQuickImage::VAlignment
    QQuickImagePrivate::vAlign'.
    """
    #  reads the data member QQuickImage::VAlignment
    #      QQuickImagePrivate::vAlign
    return QQuickImage.VAlignment(self.uglySide.call(
        'ritual_get_18QQuickImagePrivate6vAlign',
    ))

  @fillMode.GET
  def _getFillMode(self) -> QQuickImage.FillMode:
    """
    Reads Qt's data member 'QQuickImage::FillMode
    QQuickImagePrivate::fillMode'.
    """
    #  reads the data member QQuickImage::FillMode
    #      QQuickImagePrivate::fillMode
    return QQuickImage.FillMode(self.uglySide.call(
        'ritual_get_18QQuickImagePrivate8fillMode',
    ))

  @paintedWidth.GET
  def _getPaintedWidth(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickImagePrivate::paintedWidth'.
    """
    #  reads the data member qreal QQuickImagePrivate::paintedWidth
    return self.uglySide.call(
        'ritual_get_18QQuickImagePrivate12paintedWidth',
    )

  @paintedHeight.GET
  def _getPaintedHeight(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickImagePrivate::paintedHeight'.
    """
    #  reads the data member qreal QQuickImagePrivate::paintedHeight
    return self.uglySide.call(
        'ritual_get_18QQuickImagePrivate13paintedHeight',
    )

  @provider.GET
  def _getProvider(self) -> Optional[QQuickImageTextureProvider]:
    """
    Reads Qt's data member 'QQuickImageTextureProvider *
    QQuickImagePrivate::provider'.
    """
    #  reads the data member QQuickImageTextureProvider *
    #      QQuickImagePrivate::provider
    address = self.uglySide.call('ritual_get_18QQuickImagePrivate8provider')
    from . import QQuickImageTextureProvider
    return QQuickImageTextureProvider._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pixmapChanged.SET
  def _setPixmapChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickImagePrivate::pixmapChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('pixmapChanged', value, bool)
    #  writes the data member bool QQuickImagePrivate::pixmapChanged
    self.uglySide.call(
        'ritual_set_18QQuickImagePrivate13pixmapChanged', value,
    )

  @mipmap.SET
  def _setMipmap(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickImagePrivate::mipmap'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('mipmap', value, bool)
    #  writes the data member bool QQuickImagePrivate::mipmap
    self.uglySide.call('ritual_set_18QQuickImagePrivate6mipmap', value)

  @hAlign.SET
  def _setHAlign(self, value: QQuickImage.HAlignment) -> None:
    """
    Writes Qt's data member 'QQuickImage::HAlignment
    QQuickImagePrivate::hAlign'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickImage.HAlignment):
      raise TypeException('hAlign', value, QQuickImage.HAlignment)
    #  writes the data member QQuickImage::HAlignment
    #      QQuickImagePrivate::hAlign
    self.uglySide.call('ritual_set_18QQuickImagePrivate6hAlign', value.value)

  @vAlign.SET
  def _setVAlign(self, value: QQuickImage.VAlignment) -> None:
    """
    Writes Qt's data member 'QQuickImage::VAlignment
    QQuickImagePrivate::vAlign'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickImage.VAlignment):
      raise TypeException('vAlign', value, QQuickImage.VAlignment)
    #  writes the data member QQuickImage::VAlignment
    #      QQuickImagePrivate::vAlign
    self.uglySide.call('ritual_set_18QQuickImagePrivate6vAlign', value.value)

  @fillMode.SET
  def _setFillMode(self, value: QQuickImage.FillMode) -> None:
    """
    Writes Qt's data member 'QQuickImage::FillMode
    QQuickImagePrivate::fillMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickImage.FillMode):
      raise TypeException('fillMode', value, QQuickImage.FillMode)
    #  writes the data member QQuickImage::FillMode
    #      QQuickImagePrivate::fillMode
    self.uglySide.call(
        'ritual_set_18QQuickImagePrivate8fillMode', value.value,
    )

  @paintedWidth.SET
  def _setPaintedWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickImagePrivate::paintedWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('paintedWidth', value, int, float)
    #  writes the data member qreal QQuickImagePrivate::paintedWidth
    self.uglySide.call(
        'ritual_set_18QQuickImagePrivate12paintedWidth', value,
    )

  @paintedHeight.SET
  def _setPaintedHeight(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickImagePrivate::paintedHeight'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('paintedHeight', value, int, float)
    #  writes the data member qreal QQuickImagePrivate::paintedHeight
    self.uglySide.call(
        'ritual_set_18QQuickImagePrivate13paintedHeight', value,
    )

  @provider.SET
  def _setProvider(self, value: QQuickImageTextureProvider) -> None:
    """
    Writes Qt's data member 'QQuickImageTextureProvider *
    QQuickImagePrivate::provider'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickImageTextureProvider
    if not isinstance(value, (QQuickImageTextureProvider, NoneType)):
      raise TypeException(
          'provider', value, QQuickImageTextureProvider, NoneType)
    #  writes the data member QQuickImageTextureProvider *
    #      QQuickImagePrivate::provider
    self.uglySide.call(
        'ritual_set_18QQuickImagePrivate8provider', self._addressOf(value),
    )

  @overload(QImage)
  def setImage(self, img: QImage) -> None:
    """
    Calls Qt's 'void QQuickImagePrivate::setImage(const QImage &img)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickimageprivate.html#setImage

    Parameters
    ----------

    img : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  void QQuickImagePrivate::setImage(const QImage &img)
    self.uglySide.call(
        'ritual_ZN18QQuickImagePrivate8setImageERK6QImage',
        self._valueOf(img),
    )

  @overload(QQuickPixmap)
  def setPixmap(self, pixmap: QQuickPixmap) -> None:
    """
    Calls Qt's 'void QQuickImagePrivate::setPixmap(const QQuickPixmap
    &pixmap)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickimageprivate.html#setPixmap

    Parameters
    ----------

    pixmap : QQuickPixmap
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQuickImagePrivate::setPixmap(const QQuickPixmap &pixmap)
    self.uglySide.call(
        'ritual_ZN18QQuickImagePrivate9setPixmapERK12QQuickPixmap',
        self._addressOf(pixmap),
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
    'QQuickImagePrivate::QQuickImagePrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimageprivate.html#QQuickImagePrivate
    """
    #  QQuickImagePrivate::QQuickImagePrivate()
    self._noteCreation(QQuickImagePrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN18QQuickImagePrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickImage]:
    """
    Calls Qt's 'QQuickImage *QQuickImagePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickimageprivate.html#q_func

    Returns
    -------

    Optional[QQuickImage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickImage *QQuickImagePrivate::q_func()
    address = self.uglySide.call('ritual_ZN18QQuickImagePrivate6q_funcEv')
    return QQuickImage._cuteAt(address)
