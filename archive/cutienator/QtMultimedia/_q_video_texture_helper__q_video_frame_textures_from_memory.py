"""
QVideoTextureHelper::QVideoFrameTexturesFromMemory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qvideoframetexturefromsource_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QVideoTextureHelper::QVideoFrameTexturesFromMemory to be private:
#  it declares the class in a header it calls private. cutienator does not
#  care. Qt hands objects of the class out all the same, and a class we are
#  handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QVideoTextureHelper

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QVideoFrame
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVideoFrame = WAIT['QVideoFrame']


class QVideoFrameTexturesFromMemory(QVideoTextureHelper.QVideoFrameTexturesFromRhiTextureArray):
  """
  The cute side of Qt's QVideoTextureHelper::QVideoFrameTexturesFromMemory: a
  plain Python object standing in front of one C++
  QVideoTextureHelper::QVideoFrameTexturesFromMemory.

  It is built on the cute
  'QVideoTextureHelper::QVideoFrameTexturesFromRhiTextureArray', as Qt's
  QVideoTextureHelper::QVideoFrameTexturesFromMemory is built on Qt's
  QVideoTextureHelper::QVideoFrameTexturesFromRhiTextureArray, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QVideoTextureHelper::QVideoFrameTexturesFromMemory
  that has a ritual and that Python can call so far, 2 names in all:
  'setMappedFrame', 'onFrameEndInvoked'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's
  QVideoTextureHelper::QVideoFrameTexturesFromMemory that Python can read are
  attributes, 1 in all: 'm_mappedFrame'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVideoTextureHelper::QVideoFrameTexturesFromMemory::
    ~QVideoFrameTexturesFromMemory()': the destructor: Python never removes a
    C++ QVideoTextureHelper::QVideoFrameTexturesFromMemory.

  What to expect
  --------------

  - The C++ QVideoTextureHelper::QVideoFrameTexturesFromMemory is created at
    the first use, not by
    'QVideoTextureHelper::QVideoFrameTexturesFromMemory(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    QVideoTextureHelper::QVideoFrameTexturesFromMemory.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVideoTextureHelper::QVideoFrameTexturesFromMemory'

  #  A C++ QVideoTextureHelper::QVideoFrameTexturesFromMemory Python makes is
  #  of a Cute++ class, in which Python can take functions over. This ritual
  #  hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QVideoTextureHelper_QVideoFrameTexturesFromMemory'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  QVideoTextureHelper::QVideoFrameTexturesFromMemory, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_mappedFrame = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mappedFrame.GET
  def _getM_mappedFrame(self) -> QVideoFrame:
    """
    Reads Qt's data member 'QVideoFrame
    QVideoTextureHelper::QVideoFrameTexturesFromMemory::m_mappedFrame' in
    place: what it gives stands for the member itself, and a change made
    through it changes this
    QVideoTextureHelper::QVideoFrameTexturesFromMemory. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVideoFrame
    #      QVideoTextureHelper::QVideoFrameTexturesFromMemory::m_mappedFrame
    address = self.uglySide.call(
        'ritual_get_19QVideoTextureHelper29QVideoFrameTexturesFromMemory13m'
        '_mappedFrame',
    )
    from . import QVideoFrame
    return QVideoFrame._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mappedFrame.SET
  def _setM_mappedFrame(self, value: QVideoFrame) -> None:
    """
    Writes Qt's data member 'QVideoFrame
    QVideoTextureHelper::QVideoFrameTexturesFromMemory::m_mappedFrame'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QVideoFrame
    if not isinstance(value, QVideoFrame):
      raise TypeException('m_mappedFrame', value, QVideoFrame)
    #  writes the data member QVideoFrame
    #      QVideoTextureHelper::QVideoFrameTexturesFromMemory::m_mappedFrame
    self.uglySide.call(
        'ritual_set_19QVideoTextureHelper29QVideoFrameTexturesFromMemory13m'
        '_mappedFrame',
        self._valueOf(value),
    )

  @overload(QVideoFrame)
  def setMappedFrame(self, mappedFrame: QVideoFrame) -> None:
    """
    Calls Qt's 'void
    QVideoTextureHelper::QVideoFrameTexturesFromMemory::setMappedFrame(
    QVideoFrame mappedFrame)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideotexturehelper-qvideoframetexturesfrommemory.html

    Parameters
    ----------

    mappedFrame : QVideoFrame
      Passed on as a value: Qt reads the C++ QVideoFrame, which stays
      Python's own.
    """
    #  void QVideoTextureHelper::QVideoFrameTexturesFromMemory::
    #      setMappedFrame(QVideoFrame mappedFrame)
    self.uglySide.call(
        'ritual_ZN19QVideoTextureHelper29QVideoFrameTexturesFromMemory14set'
        'MappedFrameE11QVideoFrame',
        self._valueOf(mappedFrame),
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
    'QVideoTextureHelper::QVideoFrameTexturesFromMemory::
    QVideoFrameTexturesFromMemory()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideotexturehelper-qvideoframetexturesfrommemory.html
    """
    #  QVideoTextureHelper::QVideoFrameTexturesFromMemory::
    #      QVideoFrameTexturesFromMemory()
    self._noteCreation(
        QVideoFrameTexturesFromMemory, lambda: Rituals.callFrom(
            'QtMultimedia',
            'ritual_ZN19QVideoTextureHelper29QVideoFrameTexturesFromMemoryC'
            '1Ev',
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

  def onFrameEndInvoked(self) -> None:
    """
    Calls Qt's 'void
    QVideoTextureHelper::QVideoFrameTexturesFromMemory::onFrameEndInvoked()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideotexturehelper-qvideoframetexturesfrommemory.html
    """
    #  void QVideoTextureHelper::QVideoFrameTexturesFromMemory::
    #      onFrameEndInvoked()
    ritual = (
        'ritual_ZN19QVideoTextureHelper29QVideoFrameTexturesFromMemory17onF'
        'rameEndInvokedEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QVideoTextureHelper29QVideoFrameTexturesFromMemor'
          'y17onFrameEndInvokedEv')
    self.uglySide.call(ritual)
