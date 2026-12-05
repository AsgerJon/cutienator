"""
QWindowCapturePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qwindowcapture_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QWindowCapturePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QWindowCapture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWindowCapture = WAIT['QWindowCapture']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWindowCapturePrivate(QObjectPrivate):
  """
  The cute side of Qt's QWindowCapturePrivate: a plain Python object standing
  in front of one C++ QWindowCapturePrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QWindowCapturePrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWindowCapturePrivate that has a ritual and that
  Python can call so far, 3 names in all: 'get', 'setIgnoreCursor',
  'setIgnoreDropShadow'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QWindowCapturePrivate that Python can read are attributes, 1 in all:
  'captureSession'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 the compiler refuses code it writes
  itself for the class, where the file stands, and names no line of the
  ritual.

  What to expect
  --------------

  - The C++ QWindowCapturePrivate is created at the first use, not by
    'QWindowCapturePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWindowCapturePrivate.
  - Each name of Qt's QWindowCapturePrivate that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QWindowCapture)
  def get(capture: QWindowCapture) -> Optional[QWindowCapturePrivate]:
    """
    Calls Qt's 'QWindowCapturePrivate
    *QWindowCapturePrivate::get(QWindowCapture &capture)'.

    Qt's own words: https://doc.qt.io/qt-6/qwindowcaptureprivate.html#get

    Parameters
    ----------

    capture : QWindowCapture
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QWindowCapturePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWindowCapturePrivate *QWindowCapturePrivate::get(QWindowCapture
    #      &capture)
    address = Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN21QWindowCapturePrivate3getER14QWindowCapture',
        CuteMixin._addressOf(capture),
    )
    return QWindowCapturePrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWindowCapturePrivate'

  #  A C++ QWindowCapturePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWindowCapturePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWindowCapturePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  captureSession = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @captureSession.GET
  def _getCaptureSession(self) -> Optional[QMediaCaptureSession]:
    """
    Reads Qt's data member 'QMediaCaptureSession *
    QWindowCapturePrivate::captureSession'.
    """
    #  reads the data member QMediaCaptureSession *
    #      QWindowCapturePrivate::captureSession
    address = self.uglySide.call(
        'ritual_get_21QWindowCapturePrivate14captureSession',
    )
    from . import QMediaCaptureSession
    return QMediaCaptureSession._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @captureSession.SET
  def _setCaptureSession(self, value: QMediaCaptureSession) -> None:
    """
    Writes Qt's data member 'QMediaCaptureSession *
    QWindowCapturePrivate::captureSession'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QMediaCaptureSession
    if not isinstance(value, (QMediaCaptureSession, NoneType)):
      raise TypeException(
          'captureSession', value, QMediaCaptureSession, NoneType)
    #  writes the data member QMediaCaptureSession *
    #      QWindowCapturePrivate::captureSession
    self.uglySide.call(
        'ritual_set_21QWindowCapturePrivate14captureSession',
        self._addressOf(value),
    )

  @overload(bool)
  def setIgnoreCursor(self, ignore: bool) -> None:
    """
    Calls Qt's 'void QWindowCapturePrivate::setIgnoreCursor(bool a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowcaptureprivate.html#setIgnoreCursor

    Parameters
    ----------

    ignore : bool
      Passed on as it is.
    """
    #  void QWindowCapturePrivate::setIgnoreCursor(bool a0)
    self.uglySide.call(
        'ritual_ZN21QWindowCapturePrivate15setIgnoreCursorEb', ignore,
    )

  @overload(bool)
  def setIgnoreDropShadow(self, ignore: bool) -> None:
    """
    Calls Qt's 'void QWindowCapturePrivate::setIgnoreDropShadow(bool a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowcaptureprivate.html#setIgnoreDropShadow

    Parameters
    ----------

    ignore : bool
      Passed on as it is.
    """
    #  void QWindowCapturePrivate::setIgnoreDropShadow(bool a0)
    self.uglySide.call(
        'ritual_ZN21QWindowCapturePrivate19setIgnoreDropShadowEb', ignore,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QWindowCapturePrivate::QWindowCapturePrivate()': the compiler
    refuses code it writes itself for the class, where the file stands, and
    names no line of the ritual: invalid application of 'sizeof' to an
    incomplete type 'QPlatformSurfaceCapture'.
    """
    raise NotImplementedError(
        "'QWindowCapturePrivate.__init__' has no cute function yet. Qt's "
        "'QWindowCapturePrivate::QWindowCapturePrivate()': the compiler "
        "refuses code it writes itself for the class, where the file "
        "stands, and names no line of the ritual: invalid application of "
        "'sizeof' to an incomplete type 'QPlatformSurfaceCapture'.")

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
