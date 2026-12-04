"""
QPixmapStylePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qpixmapstyle_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QPixmapStylePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QCommonStylePrivate, QPixmapStyle

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QSize
  from ..QtGui import QPixmap
  from . import QPixmapStyleDescriptor
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPixmap = WAIT['QPixmap']
  QPixmapStyleDescriptor = WAIT['QPixmapStyleDescriptor']
  QSize = WAIT['QSize']


class QPixmapStylePrivate(QCommonStylePrivate):
  """
  The cute side of Qt's QPixmapStylePrivate: a plain Python object standing
  in front of one C++ QPixmapStylePrivate.

  It is built on the cute 'QCommonStylePrivate', as Qt's QPixmapStylePrivate
  is built on Qt's QCommonStylePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QPixmapStylePrivate that has a ritual and that
  Python can call so far, 4 names in all: 'q_func', 'scale',
  'getCachedPixmap', 'computeSize'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QPixmapStyle *QPixmapStylePrivate::q_func() const': takes in
    Python what 'QPixmapStyle *QPixmapStylePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QPixmapStylePrivate is created at the first use, not by
    'QPixmapStylePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPixmapStylePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int, int, QPixmap, QPixmapStyleDescriptor)
  def scale(
      w: int,
      h: int,
      pixmap: QPixmap,
      desc: QPixmapStyleDescriptor,
  ) -> QPixmap:
    """
    Calls Qt's 'QPixmap QPixmapStylePrivate::scale(int w, int h, const
    QPixmap &pixmap, const QPixmapStyleDescriptor &desc)'.

    Qt's own words: https://doc.qt.io/qt-6/qpixmapstyleprivate.html#scale

    Parameters
    ----------

    w : int
      Passed on as it is.

    h : int
      Passed on as it is.

    pixmap : QPixmap
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own.

    desc : QPixmapStyleDescriptor
      Passed on as a value: Qt reads the C++ QPixmapStyleDescriptor, which
      stays Python's own.

    Returns
    -------

    QPixmap
      A new cute QPixmap around the copy Qt gave back. Python owns it.
    """
    #  QPixmap QPixmapStylePrivate::scale(int w, int h, const QPixmap
    #      &pixmap, const QPixmapStyleDescriptor &desc)
    address = Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN19QPixmapStylePrivate5scaleEiiRK7QPixmapRK22QPixmapStyleD'
        'escriptor', w, h, CuteMixin._valueOf(pixmap),
        CuteMixin._valueOf(desc))
    from ..QtGui import QPixmap
    return QPixmap._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPixmapStylePrivate'

  #  A C++ QPixmapStylePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPixmapStylePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QPixmapStyle.ControlDescriptor, QPixmapStyleDescriptor, QSize)
  def getCachedPixmap(
      self,
      control: QPixmapStyle.ControlDescriptor,
      desc: QPixmapStyleDescriptor,
      size: QSize,
  ) -> QPixmap:
    """
    Calls Qt's 'QPixmap
    QPixmapStylePrivate::getCachedPixmap(QPixmapStyle::ControlDescriptor
    control, const QPixmapStyleDescriptor &desc, const QSize &size) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpixmapstyleprivate.html#getCachedPixmap

    Parameters
    ----------

    control : QPixmapStyle.ControlDescriptor
      Passed on as its number.

    desc : QPixmapStyleDescriptor
      Passed on as a value: Qt reads the C++ QPixmapStyleDescriptor, which
      stays Python's own.

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    Returns
    -------

    QPixmap
      A new cute QPixmap around the copy Qt gave back. Python owns it.
    """
    #  QPixmap QPixmapStylePrivate::getCachedPixmap(QPixmapStyle::
    #      ControlDescriptor control, const QPixmapStyleDescriptor &desc,
    #      const QSize &size) const
    address = self.uglySide.call(
        'ritual_ZNK19QPixmapStylePrivate15getCachedPixmapEN12QPixmapStyle17'
        'ControlDescriptorERK22QPixmapStyleDescriptorRK5QSize',
        control.value, self._valueOf(desc), self._valueOf(size),
    )
    from ..QtGui import QPixmap
    return QPixmap._cuteOwning(address)

  @overload(QPixmapStyleDescriptor, int, int)
  def computeSize(
      self,
      desc: QPixmapStyleDescriptor,
      width: int,
      height: int,
  ) -> QSize:
    """
    Calls Qt's 'QSize QPixmapStylePrivate::computeSize(const
    QPixmapStyleDescriptor &desc, int width, int height) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpixmapstyleprivate.html#computeSize

    Parameters
    ----------

    desc : QPixmapStyleDescriptor
      Passed on as a value: Qt reads the C++ QPixmapStyleDescriptor, which
      stays Python's own.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QPixmapStylePrivate::computeSize(const QPixmapStyleDescriptor
    #      &desc, int width, int height) const
    address = self.uglySide.call(
        'ritual_ZNK19QPixmapStylePrivate11computeSizeERK22QPixmapStyleDescr'
        'iptorii',
        self._valueOf(desc), width, height,
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    'QPixmapStylePrivate::QPixmapStylePrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpixmapstyleprivate.html#QPixmapStylePrivate
    """
    #  QPixmapStylePrivate::QPixmapStylePrivate()
    self._noteCreation(QPixmapStylePrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN19QPixmapStylePrivateC1Ev'))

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

  def q_func(self) -> Optional[QPixmapStyle]:
    """
    Calls Qt's 'QPixmapStyle *QPixmapStylePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qpixmapstyleprivate.html#q_func

    Returns
    -------

    Optional[QPixmapStyle]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPixmapStyle *QPixmapStylePrivate::q_func()
    address = self.uglySide.call('ritual_ZN19QPixmapStylePrivate6q_funcEv')
    return QPixmapStyle._cuteAt(address)
