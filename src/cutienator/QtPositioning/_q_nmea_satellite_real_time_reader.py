"""
QNmeaSatelliteRealTimeReader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPositioning/6.12.0/QtPositioning/private/qnmeasatelliteinfosource_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QNmeaSatelliteRealTimeReader to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QNmeaSatelliteReader

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QNmeaSatelliteInfoSourcePrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QNmeaSatelliteInfoSourcePrivate = WAIT['QNmeaSatelliteInfoSourcePrivate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QNmeaSatelliteRealTimeReader(QNmeaSatelliteReader):
  """
  The cute side of Qt's QNmeaSatelliteRealTimeReader: a plain Python object
  standing in front of one C++ QNmeaSatelliteRealTimeReader.

  It is built on the cute 'QNmeaSatelliteReader', as Qt's
  QNmeaSatelliteRealTimeReader is built on Qt's QNmeaSatelliteReader, and has
  everything that class has.

  C++ hands a QNmeaSatelliteRealTimeReader around as a copy, so every C++
  QNmeaSatelliteRealTimeReader behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QNmeaSatelliteRealTimeReader that has a ritual and
  that Python can call so far, 1 name in all: 'readAvailableData'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNmeaSatelliteRealTimeReader::~QNmeaSatelliteRealTimeReader()': the
    destructor: Python removes its C++ QNmeaSatelliteRealTimeReader by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QNmeaSatelliteRealTimeReader is created at the first use, not by
    'QNmeaSatelliteRealTimeReader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QNmeaSatelliteRealTimeReader back gives a copy the
    ritual made for Python, in a new cute QNmeaSatelliteRealTimeReader.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNmeaSatelliteRealTimeReader'

  #  What C++ makes a QNmeaSatelliteRealTimeReader of, unasked, where a
  #  QNmeaSatelliteRealTimeReader is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QNmeaSatelliteRealTimeReader is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QNmeaSatelliteInfoSourcePrivate',)

  #  A C++ QNmeaSatelliteRealTimeReader Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNmeaSatelliteRealTimeReader'

  #  Qt's '~QNmeaSatelliteRealTimeReader()'. Naming it makes this a value
  #  class: Python owns every C++ QNmeaSatelliteRealTimeReader behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QNmeaSatelliteRealTimeReaderD1Ev'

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

  def __copy__(self) -> QNmeaSatelliteRealTimeReader:
    """
    Gives a new QNmeaSatelliteRealTimeReader made by Qt's copy constructor: a
    C++ QNmeaSatelliteRealTimeReader of its own, which Python owns, holding
    what this one holds.
    """
    return QNmeaSatelliteRealTimeReader(self)

  def __deepcopy__(self, memo: dict) -> QNmeaSatelliteRealTimeReader:
    """As '__copy__': C++ copies a QNmeaSatelliteRealTimeReader whole."""
    return QNmeaSatelliteRealTimeReader(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QNmeaSatelliteInfoSourcePrivate)
  @overload(NoneType)
  def __init__(
      self,
      sourcePrivate: Optional[QNmeaSatelliteInfoSourcePrivate],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QNmeaSatelliteRealTimeReader::QNmeaSatelliteRealTimeReader(
    QNmeaSatelliteInfoSourcePrivate *sourcePrivate)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliterealtimereader.html

    Parameters
    ----------

    sourcePrivate : Optional[QNmeaSatelliteInfoSourcePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QNmeaSatelliteRealTimeReader::QNmeaSatelliteRealTimeReader(
    #      QNmeaSatelliteInfoSourcePrivate *sourcePrivate)
    self._noteCreation(
        QNmeaSatelliteRealTimeReader, lambda: Rituals.callFrom(
            'QtPositioning',
            'ritual_ZN28QNmeaSatelliteRealTimeReaderC1EP31QNmeaSatelliteInf'
            'oSourcePrivate',
            self._addressOf(sourcePrivate),
        ))

  @overload(THIS)
  def __init__(self, other: QNmeaSatelliteRealTimeReader) -> None:
    """
    Notes what was given, for Qt's
    'QNmeaSatelliteRealTimeReader::QNmeaSatelliteRealTimeReader(const
    QNmeaSatelliteRealTimeReader &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliterealtimereader.html

    Parameters
    ----------

    other : QNmeaSatelliteRealTimeReader
      Passed on as a value: Qt reads the C++ QNmeaSatelliteRealTimeReader,
      which stays Python's own.
    """
    #  QNmeaSatelliteRealTimeReader::QNmeaSatelliteRealTimeReader(const
    #      QNmeaSatelliteRealTimeReader &other)
    self._noteCreation(
        QNmeaSatelliteRealTimeReader, lambda: Rituals.callFrom(
            'QtPositioning',
            'ritual_ZN28QNmeaSatelliteRealTimeReaderC1ERKS_',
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

  def readAvailableData(self) -> None:
    """
    Calls Qt's 'void QNmeaSatelliteRealTimeReader::readAvailableData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliterealtimereader.html
    """
    #  void QNmeaSatelliteRealTimeReader::readAvailableData()
    ritual = 'ritual_ZN28QNmeaSatelliteRealTimeReader17readAvailableDataEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QNmeaSatelliteRealTimeReader17readAvailableDataEv')
    self.uglySide.call(ritual)
