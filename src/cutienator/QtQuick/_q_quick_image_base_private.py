"""
QQuickImageBasePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickimagebase_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickImageBasePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from . import QQuickImageBase, QQuickImplicitSizeItemPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickImageBasePrivate(QQuickImplicitSizeItemPrivate):
  """
  The cute side of Qt's QQuickImageBasePrivate: a plain Python object
  standing in front of one C++ QQuickImageBasePrivate.

  It is built on the cute 'QQuickImplicitSizeItemPrivate', as Qt's
  QQuickImageBasePrivate is built on Qt's QQuickImplicitSizeItemPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickImageBasePrivate that has a ritual and that
  Python can call so far, 5 names in all: 'q_func', 'get',
  'updateDevicePixelRatio', 'setStatus', 'setProgress'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickImageBasePrivate that Python can read are attributes, 19 in all:
  'url', 'pendingPix', 'currentPix', 'sourcesize', 'oldSourceSize',
  'sourceClipRect', 'providerOptions', 'colorSpace', 'currentFrame',
  'frameCount', 'progress', 'devicePixelRatio', 'status', 'async_', 'cache',
  'mirrorHorizontally', 'mirrorVertically', 'oldAutoTransform',
  'retainWhileLoading'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickImageBase *QQuickImageBasePrivate::q_func() const':
    takes in Python what 'QQuickImageBase *QQuickImageBasePrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ QQuickImageBasePrivate is created at the first use, not by
    'QQuickImageBasePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickImageBasePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickImageBase)
  @overload(NoneType)
  def get(
      image: Optional[QQuickImageBase],
  ) -> Optional[QQuickImageBasePrivate]:
    """
    Calls Qt's 'QQuickImageBasePrivate
    *QQuickImageBasePrivate::get(QQuickImageBase *image)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickimagebaseprivate.html#get

    Parameters
    ----------

    image : Optional[QQuickImageBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickImageBasePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickImageBasePrivate *QQuickImageBasePrivate::get(QQuickImageBase
    #      *image)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN22QQuickImageBasePrivate3getEP15QQuickImageBase',
        CuteMixin._addressOf(image),
    )
    return QQuickImageBasePrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickImageBasePrivate'

  #  A C++ QQuickImageBasePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickImageBasePrivate'

  #  The functions Qt calls itself that QQuickImageBasePrivate is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'updateDevicePixelRatio': (
          ('_ZN22QQuickImageBasePrivate22updateDevicePixelRatioEd',
           ('bool', 'number', ''),
           (
               ('double', 'number', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickImageBasePrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  url = Field()
  pendingPix = Field()
  currentPix = Field()
  sourcesize = Field()
  oldSourceSize = Field()
  sourceClipRect = Field()
  providerOptions = Field()
  colorSpace = Field()
  currentFrame = Field()
  frameCount = Field()
  progress = Field()
  devicePixelRatio = Field()
  status = Field()
  async_ = Field()
  cache = Field()
  mirrorHorizontally = Field()
  mirrorVertically = Field()
  oldAutoTransform = Field()
  retainWhileLoading = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @url.GET
  def _getUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQuickImageBasePrivate::url' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQuickImageBasePrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QUrl QQuickImageBasePrivate::url
    address = self.uglySide.call('ritual_get_22QQuickImageBasePrivate3url')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @pendingPix.GET
  def _getPendingPix(self) -> Optional[QQuickPixmap]:
    """
    Reads Qt's data member 'QQuickPixmap *
    QQuickImageBasePrivate::pendingPix'.
    """
    #  reads the data member QQuickPixmap *
    #      QQuickImageBasePrivate::pendingPix
    address = self.uglySide.call(
        'ritual_get_22QQuickImageBasePrivate10pendingPix',
    )
    from . import QQuickPixmap
    return QQuickPixmap._cuteAt(address)

  @currentPix.GET
  def _getCurrentPix(self) -> Optional[QQuickPixmap]:
    """
    Reads Qt's data member 'QQuickPixmap *
    QQuickImageBasePrivate::currentPix'.
    """
    #  reads the data member QQuickPixmap *
    #      QQuickImageBasePrivate::currentPix
    address = self.uglySide.call(
        'ritual_get_22QQuickImageBasePrivate10currentPix',
    )
    from . import QQuickPixmap
    return QQuickPixmap._cuteAt(address)

  @sourcesize.GET
  def _getSourcesize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QQuickImageBasePrivate::sourcesize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickImageBasePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSize QQuickImageBasePrivate::sourcesize
    address = self.uglySide.call(
        'ritual_get_22QQuickImageBasePrivate10sourcesize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @oldSourceSize.GET
  def _getOldSourceSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QQuickImageBasePrivate::oldSourceSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickImageBasePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSize QQuickImageBasePrivate::oldSourceSize
    address = self.uglySide.call(
        'ritual_get_22QQuickImageBasePrivate13oldSourceSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @sourceClipRect.GET
  def _getSourceClipRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QQuickImageBasePrivate::sourceClipRect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickImageBasePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRectF QQuickImageBasePrivate::sourceClipRect
    address = self.uglySide.call(
        'ritual_get_22QQuickImageBasePrivate14sourceClipRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @providerOptions.GET
  def _getProviderOptions(self) -> QQuickImageProviderOptions:
    """
    Reads Qt's data member 'QQuickImageProviderOptions
    QQuickImageBasePrivate::providerOptions' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickImageBasePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QQuickImageProviderOptions
    #      QQuickImageBasePrivate::providerOptions
    address = self.uglySide.call(
        'ritual_get_22QQuickImageBasePrivate15providerOptions',
    )
    from . import QQuickImageProviderOptions
    return QQuickImageProviderOptions._cuteInside(address, self)

  @colorSpace.GET
  def _getColorSpace(self) -> QColorSpace:
    """
    Reads Qt's data member 'QColorSpace QQuickImageBasePrivate::colorSpace'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickImageBasePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QColorSpace QQuickImageBasePrivate::colorSpace
    address = self.uglySide.call(
        'ritual_get_22QQuickImageBasePrivate10colorSpace',
    )
    from ..QtGui import QColorSpace
    return QColorSpace._cuteInside(address, self)

  @currentFrame.GET
  def _getCurrentFrame(self) -> int:
    """
    Reads Qt's data member 'int QQuickImageBasePrivate::currentFrame'.
    """
    #  reads the data member int QQuickImageBasePrivate::currentFrame
    return self.uglySide.call(
        'ritual_get_22QQuickImageBasePrivate12currentFrame',
    )

  @frameCount.GET
  def _getFrameCount(self) -> int:
    """
    Reads Qt's data member 'int QQuickImageBasePrivate::frameCount'.
    """
    #  reads the data member int QQuickImageBasePrivate::frameCount
    return self.uglySide.call(
        'ritual_get_22QQuickImageBasePrivate10frameCount',
    )

  @progress.GET
  def _getProgress(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickImageBasePrivate::progress'.
    """
    #  reads the data member qreal QQuickImageBasePrivate::progress
    return self.uglySide.call('ritual_get_22QQuickImageBasePrivate8progress')

  @devicePixelRatio.GET
  def _getDevicePixelRatio(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickImageBasePrivate::devicePixelRatio'.
    """
    #  reads the data member qreal QQuickImageBasePrivate::devicePixelRatio
    return self.uglySide.call(
        'ritual_get_22QQuickImageBasePrivate16devicePixelRatio',
    )

  @status.GET
  def _getStatus(self) -> QQuickImageBase.Status:
    """
    Reads Qt's data member 'QQuickImageBase::Status
    QQuickImageBasePrivate::status'.
    """
    #  reads the data member QQuickImageBase::Status
    #      QQuickImageBasePrivate::status
    return QQuickImageBase.Status(self.uglySide.call(
        'ritual_get_22QQuickImageBasePrivate6status',
    ))

  @async_.GET
  def _getAsync_(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickImageBasePrivate::async'.
    """
    #  reads the data member bool QQuickImageBasePrivate::async
    return self.uglySide.call('ritual_get_22QQuickImageBasePrivate5async')

  @cache.GET
  def _getCache(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickImageBasePrivate::cache'.
    """
    #  reads the data member bool QQuickImageBasePrivate::cache
    return self.uglySide.call('ritual_get_22QQuickImageBasePrivate5cache')

  @mirrorHorizontally.GET
  def _getMirrorHorizontally(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickImageBasePrivate::mirrorHorizontally'.
    """
    #  reads the data member bool QQuickImageBasePrivate::mirrorHorizontally
    return self.uglySide.call(
        'ritual_get_22QQuickImageBasePrivate18mirrorHorizontally',
    )

  @mirrorVertically.GET
  def _getMirrorVertically(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickImageBasePrivate::mirrorVertically'.
    """
    #  reads the data member bool QQuickImageBasePrivate::mirrorVertically
    return self.uglySide.call(
        'ritual_get_22QQuickImageBasePrivate16mirrorVertically',
    )

  @oldAutoTransform.GET
  def _getOldAutoTransform(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickImageBasePrivate::oldAutoTransform'.
    """
    #  reads the data member bool QQuickImageBasePrivate::oldAutoTransform
    return self.uglySide.call(
        'ritual_get_22QQuickImageBasePrivate16oldAutoTransform',
    )

  @retainWhileLoading.GET
  def _getRetainWhileLoading(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickImageBasePrivate::retainWhileLoading'.
    """
    #  reads the data member bool QQuickImageBasePrivate::retainWhileLoading
    return self.uglySide.call(
        'ritual_get_22QQuickImageBasePrivate18retainWhileLoading',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @url.SET
  def _setUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQuickImageBasePrivate::url'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('url', value, QUrl)
    #  writes the data member QUrl QQuickImageBasePrivate::url
    self.uglySide.call(
        'ritual_set_22QQuickImageBasePrivate3url', self._valueOf(value),
    )

  @pendingPix.SET
  def _setPendingPix(self, value: QQuickPixmap) -> None:
    """
    Writes Qt's data member 'QQuickPixmap *
    QQuickImageBasePrivate::pendingPix'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickPixmap
    if not isinstance(value, (QQuickPixmap, NoneType)):
      raise TypeException('pendingPix', value, QQuickPixmap, NoneType)
    #  writes the data member QQuickPixmap *
    #      QQuickImageBasePrivate::pendingPix
    self.uglySide.call(
        'ritual_set_22QQuickImageBasePrivate10pendingPix',
        self._addressOf(value),
    )

  @currentPix.SET
  def _setCurrentPix(self, value: QQuickPixmap) -> None:
    """
    Writes Qt's data member 'QQuickPixmap *
    QQuickImageBasePrivate::currentPix'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickPixmap
    if not isinstance(value, (QQuickPixmap, NoneType)):
      raise TypeException('currentPix', value, QQuickPixmap, NoneType)
    #  writes the data member QQuickPixmap *
    #      QQuickImageBasePrivate::currentPix
    self.uglySide.call(
        'ritual_set_22QQuickImageBasePrivate10currentPix',
        self._addressOf(value),
    )

  @sourcesize.SET
  def _setSourcesize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QQuickImageBasePrivate::sourcesize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('sourcesize', value, QSize)
    #  writes the data member QSize QQuickImageBasePrivate::sourcesize
    self.uglySide.call(
        'ritual_set_22QQuickImageBasePrivate10sourcesize',
        self._valueOf(value),
    )

  @oldSourceSize.SET
  def _setOldSourceSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QQuickImageBasePrivate::oldSourceSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('oldSourceSize', value, QSize)
    #  writes the data member QSize QQuickImageBasePrivate::oldSourceSize
    self.uglySide.call(
        'ritual_set_22QQuickImageBasePrivate13oldSourceSize',
        self._valueOf(value),
    )

  @sourceClipRect.SET
  def _setSourceClipRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QQuickImageBasePrivate::sourceClipRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('sourceClipRect', value, QRectF)
    #  writes the data member QRectF QQuickImageBasePrivate::sourceClipRect
    self.uglySide.call(
        'ritual_set_22QQuickImageBasePrivate14sourceClipRect',
        self._valueOf(value),
    )

  @providerOptions.SET
  def _setProviderOptions(self, value: QQuickImageProviderOptions) -> None:
    """
    Writes Qt's data member 'QQuickImageProviderOptions
    QQuickImageBasePrivate::providerOptions'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickImageProviderOptions
    if not isinstance(value, QQuickImageProviderOptions):
      raise TypeException(
          'providerOptions', value, QQuickImageProviderOptions)
    #  writes the data member QQuickImageProviderOptions
    #      QQuickImageBasePrivate::providerOptions
    self.uglySide.call(
        'ritual_set_22QQuickImageBasePrivate15providerOptions',
        self._valueOf(value),
    )

  @colorSpace.SET
  def _setColorSpace(self, value: QColorSpace) -> None:
    """
    Writes Qt's data member 'QColorSpace QQuickImageBasePrivate::colorSpace'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColorSpace
    if not isinstance(value, QColorSpace):
      raise TypeException('colorSpace', value, QColorSpace)
    #  writes the data member QColorSpace QQuickImageBasePrivate::colorSpace
    self.uglySide.call(
        'ritual_set_22QQuickImageBasePrivate10colorSpace',
        self._valueOf(value),
    )

  @currentFrame.SET
  def _setCurrentFrame(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickImageBasePrivate::currentFrame'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentFrame', value, int)
    #  writes the data member int QQuickImageBasePrivate::currentFrame
    self.uglySide.call(
        'ritual_set_22QQuickImageBasePrivate12currentFrame', value,
    )

  @frameCount.SET
  def _setFrameCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickImageBasePrivate::frameCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('frameCount', value, int)
    #  writes the data member int QQuickImageBasePrivate::frameCount
    self.uglySide.call(
        'ritual_set_22QQuickImageBasePrivate10frameCount', value,
    )

  @progress.SET
  def _setProgress(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickImageBasePrivate::progress'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('progress', value, int, float)
    #  writes the data member qreal QQuickImageBasePrivate::progress
    self.uglySide.call('ritual_set_22QQuickImageBasePrivate8progress', value)

  @devicePixelRatio.SET
  def _setDevicePixelRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickImageBasePrivate::devicePixelRatio'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('devicePixelRatio', value, int, float)
    #  writes the data member qreal QQuickImageBasePrivate::devicePixelRatio
    self.uglySide.call(
        'ritual_set_22QQuickImageBasePrivate16devicePixelRatio', value,
    )

  @status.SET
  def _setStatus(self, value: QQuickImageBase.Status) -> None:
    """
    Writes Qt's data member 'QQuickImageBase::Status
    QQuickImageBasePrivate::status'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickImageBase.Status):
      raise TypeException('status', value, QQuickImageBase.Status)
    #  writes the data member QQuickImageBase::Status
    #      QQuickImageBasePrivate::status
    self.uglySide.call(
        'ritual_set_22QQuickImageBasePrivate6status', value.value,
    )

  @async_.SET
  def _setAsync_(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickImageBasePrivate::async'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('async_', value, bool)
    #  writes the data member bool QQuickImageBasePrivate::async
    self.uglySide.call('ritual_set_22QQuickImageBasePrivate5async', value)

  @cache.SET
  def _setCache(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickImageBasePrivate::cache'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cache', value, bool)
    #  writes the data member bool QQuickImageBasePrivate::cache
    self.uglySide.call('ritual_set_22QQuickImageBasePrivate5cache', value)

  @mirrorHorizontally.SET
  def _setMirrorHorizontally(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickImageBasePrivate::mirrorHorizontally'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('mirrorHorizontally', value, bool)
    #  writes the data member bool QQuickImageBasePrivate::mirrorHorizontally
    self.uglySide.call(
        'ritual_set_22QQuickImageBasePrivate18mirrorHorizontally', value,
    )

  @mirrorVertically.SET
  def _setMirrorVertically(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickImageBasePrivate::mirrorVertically'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('mirrorVertically', value, bool)
    #  writes the data member bool QQuickImageBasePrivate::mirrorVertically
    self.uglySide.call(
        'ritual_set_22QQuickImageBasePrivate16mirrorVertically', value,
    )

  @oldAutoTransform.SET
  def _setOldAutoTransform(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickImageBasePrivate::oldAutoTransform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('oldAutoTransform', value, bool)
    #  writes the data member bool QQuickImageBasePrivate::oldAutoTransform
    self.uglySide.call(
        'ritual_set_22QQuickImageBasePrivate16oldAutoTransform', value,
    )

  @retainWhileLoading.SET
  def _setRetainWhileLoading(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickImageBasePrivate::retainWhileLoading'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('retainWhileLoading', value, bool)
    #  writes the data member bool QQuickImageBasePrivate::retainWhileLoading
    self.uglySide.call(
        'ritual_set_22QQuickImageBasePrivate18retainWhileLoading', value,
    )

  @overload(QQuickImageBase.Status)
  def setStatus(self, value: QQuickImageBase.Status) -> None:
    """
    Calls Qt's 'void
    QQuickImageBasePrivate::setStatus(QQuickImageBase::Status value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimagebaseprivate.html#setStatus

    Parameters
    ----------

    value : QQuickImageBase.Status
      Passed on as its number.
    """
    #  void QQuickImageBasePrivate::setStatus(QQuickImageBase::Status value)
    self.uglySide.call(
        'ritual_ZN22QQuickImageBasePrivate9setStatusEN15QQuickImageBase6Sta'
        'tusE',
        value.value,
    )

  @overload(float)
  def setProgress(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickImageBasePrivate::setProgress(qreal value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimagebaseprivate.html#setProgress

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQuickImageBasePrivate::setProgress(qreal value)
    self.uglySide.call(
        'ritual_ZN22QQuickImageBasePrivate11setProgressEd', value,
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
    'QQuickImageBasePrivate::QQuickImageBasePrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimagebaseprivate.html#QQuickImageBasePrivate
    """
    #  QQuickImageBasePrivate::QQuickImageBasePrivate()
    self._noteCreation(QQuickImageBasePrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN22QQuickImageBasePrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickImageBase]:
    """
    Calls Qt's 'QQuickImageBase *QQuickImageBasePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickimagebaseprivate.html#q_func

    Returns
    -------

    Optional[QQuickImageBase]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickImageBase *QQuickImageBasePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QQuickImageBasePrivate6q_funcEv',
    )
    return QQuickImageBase._cuteAt(address)

  @overload(float)
  def updateDevicePixelRatio(self, targetDevicePixelRatio: float) -> bool:
    """
    Calls Qt's 'bool QQuickImageBasePrivate::updateDevicePixelRatio(qreal
    targetDevicePixelRatio)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickimagebaseprivate.html#updateDevicePixelRatio

    Parameters
    ----------

    targetDevicePixelRatio : float
      Passed on as it is.
    """
    #  bool QQuickImageBasePrivate::updateDevicePixelRatio(qreal
    #      targetDevicePixelRatio)
    ritual = 'ritual_ZN22QQuickImageBasePrivate22updateDevicePixelRatioEd'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickImageBasePrivate22updateDevicePixelRatioEd')
    return self.uglySide.call(ritual, targetDevicePixelRatio)
