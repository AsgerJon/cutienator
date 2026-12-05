"""
QVideoFrameTexturesHandles binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qhwvideobuffer_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QVideoFrameTexturesHandles to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtGui import QRhi
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhi = WAIT['QRhi']


class QVideoFrameTexturesHandles(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QVideoFrameTexturesHandles: a plain Python object
  standing in front of one C++ QVideoFrameTexturesHandles.

  C++ hands a QVideoFrameTexturesHandles around as a copy, so every C++
  QVideoFrameTexturesHandles behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QVideoFrameTexturesHandles that has a ritual and
  that Python can call so far, 1 name in all: 'textureHandle'. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVideoFrameTexturesHandles::~QVideoFrameTexturesHandles()': the
    destructor: Python removes its C++ QVideoFrameTexturesHandles by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QVideoFrameTexturesHandles is created at the first use, not by
    'QVideoFrameTexturesHandles(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QVideoFrameTexturesHandles back gives a copy the
    ritual made for Python, in a new cute QVideoFrameTexturesHandles.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVideoFrameTexturesHandles'

  #  A C++ QVideoFrameTexturesHandles Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QVideoFrameTexturesHandles'

  #  The functions Qt calls itself that QVideoFrameTexturesHandles is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'textureHandle': (
          ('_ZN26QVideoFrameTexturesHandles13textureHandleER4QRhii',
           ('unsigned long long', 'number', ''),
           (
               ('address', 'address', 'QtGui:QRhi'),
               ('int', 'number', ''),
           )),
      ),
  }

  #  Qt's '~QVideoFrameTexturesHandles()'. Naming it makes this a value
  #  class: Python owns every C++ QVideoFrameTexturesHandles behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QVideoFrameTexturesHandlesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QVideoFrameTexturesHandles:
    """
    Gives a new QVideoFrameTexturesHandles made by Qt's copy constructor: a
    C++ QVideoFrameTexturesHandles of its own, which Python owns, holding
    what this one holds.
    """
    return QVideoFrameTexturesHandles(self)

  def __deepcopy__(self, memo: dict) -> QVideoFrameTexturesHandles:
    """As '__copy__': C++ copies a QVideoFrameTexturesHandles whole."""
    return QVideoFrameTexturesHandles(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QVideoFrameTexturesHandles::QVideoFrameTexturesHandles()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideoframetextureshandles.html
    """
    #  QVideoFrameTexturesHandles::QVideoFrameTexturesHandles()
    self._noteCreation(QVideoFrameTexturesHandles, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN26QVideoFrameTexturesHandlesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QVideoFrameTexturesHandles) -> None:
    """
    Notes what was given, for Qt's
    'QVideoFrameTexturesHandles::QVideoFrameTexturesHandles(const
    QVideoFrameTexturesHandles &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideoframetextureshandles.html

    Parameters
    ----------

    other : QVideoFrameTexturesHandles
      Passed on as a value: Qt reads the C++ QVideoFrameTexturesHandles,
      which stays Python's own.
    """
    #  QVideoFrameTexturesHandles::QVideoFrameTexturesHandles(const
    #      QVideoFrameTexturesHandles &other)
    self._noteCreation(QVideoFrameTexturesHandles, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN26QVideoFrameTexturesHandlesC1ERKS_',
        self._valueOf(other, 'QVideoFrameTexturesHandles'),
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

  @overload(QRhi, int)
  def textureHandle(self, a0: QRhi, a1: int) -> int:
    """
    Calls Qt's 'quint64 QVideoFrameTexturesHandles::textureHandle(QRhi &a0,
    int a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideoframetextureshandles.html#textureHandle

    Parameters
    ----------

    a0 : QRhi
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    a1 : int
      Passed on as it is.
    """
    #  quint64 QVideoFrameTexturesHandles::textureHandle(QRhi &a0, int a1)
    ritual = 'ritual_ZN26QVideoFrameTexturesHandles13textureHandleER4QRhii'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QVideoFrameTexturesHandles13textureHandleER4QRhii')
    return self._callAs(
        'QVideoFrameTexturesHandles', ritual, self._addressOf(a0), a1,
    )
