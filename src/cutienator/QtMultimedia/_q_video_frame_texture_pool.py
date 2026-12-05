"""
QVideoFrameTexturePool binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qvideoframetexturepool_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QVideoFrameTexturePool to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QRhi, QRhiResourceUpdateBatch
  from . import QVideoFrame, QVideoFrameTextures
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhi = WAIT['QRhi']
  QRhiResourceUpdateBatch = WAIT['QRhiResourceUpdateBatch']
  QVideoFrame = WAIT['QVideoFrame']


class QVideoFrameTexturePool(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QVideoFrameTexturePool: a plain Python object
  standing in front of one C++ QVideoFrameTexturePool.

  What exists
  -----------

  Every function of Qt's QVideoFrameTexturePool that has a ritual and that
  Python can call so far, 6 names in all: 'texturesDirty', 'currentFrame',
  'setCurrentFrame', 'updateTextures', 'onFrameEndInvoked', 'clearTextures'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QVideoFrameTexturePool that Python can read are attributes, 3 in all:
  'm_currentFrame', 'm_texturesDirty', 'm_currentSlot'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member std::optional<int>
    QVideoFrameTexturePool::m_currentSlot': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ QVideoFrameTexturePool is created at the first use, not by
    'QVideoFrameTexturePool(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QVideoFrameTexturePool.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVideoFrameTexturePool'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVideoFrameTexturePool, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_currentFrame = Field()
  m_texturesDirty = Field()
  m_currentSlot = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_currentFrame.GET
  def _getM_currentFrame(self) -> QVideoFrame:
    """
    Reads Qt's data member 'QVideoFrame
    QVideoFrameTexturePool::m_currentFrame' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QVideoFrameTexturePool. It keeps this object alive while it is held.
    """
    #  reads the data member QVideoFrame
    #      QVideoFrameTexturePool::m_currentFrame
    address = self.uglySide.call(
        'ritual_get_22QVideoFrameTexturePool14m_currentFrame',
    )
    from . import QVideoFrame
    return QVideoFrame._cuteInside(address, self)

  @m_texturesDirty.GET
  def _getM_texturesDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QVideoFrameTexturePool::m_texturesDirty'.
    """
    #  reads the data member bool QVideoFrameTexturePool::m_texturesDirty
    return self.uglySide.call(
        'ritual_get_22QVideoFrameTexturePool15m_texturesDirty',
    )

  @m_currentSlot.GET
  def _getM_currentSlot(self) -> Optional[int]:
    """
    Reads Qt's data member 'std::optional<int>
    QVideoFrameTexturePool::m_currentSlot'.
    """
    #  reads the data member std::optional<int>
    #      QVideoFrameTexturePool::m_currentSlot
    address = self.uglySide.call(
        'ritual_get_22QVideoFrameTexturePool13m_currentSlot',
    )
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return found

  def texturesDirty(self) -> bool:
    """
    Calls Qt's 'bool QVideoFrameTexturePool::texturesDirty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideoframetexturepool.html#texturesDirty
    """
    #  bool QVideoFrameTexturePool::texturesDirty() const
    return self.uglySide.call(
        'ritual_ZNK22QVideoFrameTexturePool13texturesDirtyEv',
    )

  def currentFrame(self) -> QVideoFrame:
    """
    Calls Qt's 'const QVideoFrame &QVideoFrameTexturePool::currentFrame()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideoframetexturepool.html#currentFrame

    Returns
    -------

    QVideoFrame
      A new cute QVideoFrame around the copy Qt gave back. Python owns it.
    """
    #  const QVideoFrame &QVideoFrameTexturePool::currentFrame() const
    address = self.uglySide.call(
        'ritual_ZNK22QVideoFrameTexturePool12currentFrameEv',
    )
    from . import QVideoFrame
    return QVideoFrame._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_currentFrame.SET
  def _setM_currentFrame(self, value: QVideoFrame) -> None:
    """
    Writes Qt's data member 'QVideoFrame
    QVideoFrameTexturePool::m_currentFrame'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QVideoFrame
    if not isinstance(value, QVideoFrame):
      raise TypeException('m_currentFrame', value, QVideoFrame)
    #  writes the data member QVideoFrame
    #      QVideoFrameTexturePool::m_currentFrame
    self.uglySide.call(
        'ritual_set_22QVideoFrameTexturePool14m_currentFrame',
        self._valueOf(value),
    )

  @m_texturesDirty.SET
  def _setM_texturesDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QVideoFrameTexturePool::m_texturesDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_texturesDirty', value, bool)
    #  writes the data member bool QVideoFrameTexturePool::m_texturesDirty
    self.uglySide.call(
        'ritual_set_22QVideoFrameTexturePool15m_texturesDirty', value,
    )

  @overload(QVideoFrame)
  def setCurrentFrame(self, frame: QVideoFrame) -> None:
    """
    Calls Qt's 'void QVideoFrameTexturePool::setCurrentFrame(QVideoFrame
    frame)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideoframetexturepool.html#setCurrentFrame

    Parameters
    ----------

    frame : QVideoFrame
      Passed on as a value: Qt reads the C++ QVideoFrame, which stays
      Python's own.
    """
    #  void QVideoFrameTexturePool::setCurrentFrame(QVideoFrame frame)
    self.uglySide.call(
        'ritual_ZN22QVideoFrameTexturePool15setCurrentFrameE11QVideoFrame',
        self._valueOf(frame),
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
    'QVideoFrameTexturePool::QVideoFrameTexturePool()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideoframetexturepool.html#QVideoFrameTexturePool
    """
    #  QVideoFrameTexturePool::QVideoFrameTexturePool()
    self._noteCreation(QVideoFrameTexturePool, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN22QVideoFrameTexturePoolC1Ev',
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

  @overload(QRhi, QRhiResourceUpdateBatch)
  def updateTextures(
      self,
      rhi: QRhi,
      rub: QRhiResourceUpdateBatch,
  ) -> Optional[QVideoFrameTextures]:
    """
    Calls Qt's 'QVideoFrameTextures
    *QVideoFrameTexturePool::updateTextures(QRhi &rhi,
    QRhiResourceUpdateBatch &rub)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideoframetexturepool.html#updateTextures

    Parameters
    ----------

    rhi : QRhi
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    rub : QRhiResourceUpdateBatch
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QVideoFrameTextures]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QVideoFrameTextures *QVideoFrameTexturePool::updateTextures(QRhi &rhi,
    #      QRhiResourceUpdateBatch &rub)
    address = self.uglySide.call(
        'ritual_ZN22QVideoFrameTexturePool14updateTexturesER4QRhiR23QRhiRes'
        'ourceUpdateBatch',
        self._addressOf(rhi), self._addressOf(rub),
    )
    from . import QVideoFrameTextures
    return QVideoFrameTextures._cuteAt(address)

  def onFrameEndInvoked(self) -> None:
    """
    Calls Qt's 'void QVideoFrameTexturePool::onFrameEndInvoked()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideoframetexturepool.html#onFrameEndInvoked
    """
    #  void QVideoFrameTexturePool::onFrameEndInvoked()
    self.uglySide.call(
        'ritual_ZN22QVideoFrameTexturePool17onFrameEndInvokedEv',
    )

  def clearTextures(self) -> None:
    """
    Calls Qt's 'void QVideoFrameTexturePool::clearTextures()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideoframetexturepool.html#clearTextures
    """
    #  void QVideoFrameTexturePool::clearTextures()
    self.uglySide.call('ritual_ZN22QVideoFrameTexturePool13clearTexturesEv')
