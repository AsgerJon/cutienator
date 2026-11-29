"""
QIconLoaderEngineEntry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qiconloader_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QIconLoaderEngineEntry to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QIcon

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QSize
  from . import QPixmap
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSize = WAIT['QSize']


class QIconLoaderEngineEntry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QIconLoaderEngineEntry: a plain Python object
  standing in front of one C++ QIconLoaderEngineEntry.

  What exists
  -----------

  Every function of Qt's QIconLoaderEngineEntry that has a ritual and that
  Python can call so far, 1 name in all: 'pixmap'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QIconLoaderEngineEntry that Python can read are attributes, 2 in all:
  'filename', 'dir'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QIconLoaderEngineEntry::~QIconLoaderEngineEntry()': the destructor:
    Python never removes a C++ QIconLoaderEngineEntry.

  What to expect
  --------------

  - The C++ QIconLoaderEngineEntry is created at the first use, not by
    'QIconLoaderEngineEntry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QIconLoaderEngineEntry.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QIconLoaderEngineEntry'

  #  A C++ QIconLoaderEngineEntry Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QIconLoaderEngineEntry'

  #  The functions Qt calls itself that QIconLoaderEngineEntry is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'pixmap': (
          ('_ZN22QIconLoaderEngineEntry6pixmapERK5QSizeN5QIcon4ModeENS3_5St'
           'ateEd',
           ('address', 'value', 'QtGui:QPixmap'),
           (
               ('address', 'value', 'QtCore:QSize'),
               ('int', 'enum', 'QtGui:QIcon.Mode'),
               ('int', 'enum', 'QtGui:QIcon.State'),
               ('double', 'number', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QIconLoaderEngineEntry, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  filename = Field()
  dir = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @filename.GET
  def _getFilename(self) -> str:
    """
    Reads Qt's data member 'QString QIconLoaderEngineEntry::filename'.
    """
    #  reads the data member QString QIconLoaderEngineEntry::filename
    return self.uglySide.call('ritual_get_22QIconLoaderEngineEntry8filename')

  @dir.GET
  def _getDir(self) -> QIconDirInfo:
    """
    Reads Qt's data member 'QIconDirInfo QIconLoaderEngineEntry::dir' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QIconLoaderEngineEntry. It keeps this object
    alive while it is held.
    """
    #  reads the data member QIconDirInfo QIconLoaderEngineEntry::dir
    address = self.uglySide.call('ritual_get_22QIconLoaderEngineEntry3dir')
    from . import QIconDirInfo
    return QIconDirInfo._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @filename.SET
  def _setFilename(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QIconLoaderEngineEntry::filename'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('filename', value, str)
    #  writes the data member QString QIconLoaderEngineEntry::filename
    self.uglySide.call('ritual_set_22QIconLoaderEngineEntry8filename', value)

  @dir.SET
  def _setDir(self, value: QIconDirInfo) -> None:
    """
    Writes Qt's data member 'QIconDirInfo QIconLoaderEngineEntry::dir'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QIconDirInfo
    if not isinstance(value, QIconDirInfo):
      raise TypeException('dir', value, QIconDirInfo)
    #  writes the data member QIconDirInfo QIconLoaderEngineEntry::dir
    self.uglySide.call(
        'ritual_set_22QIconLoaderEngineEntry3dir', self._valueOf(value),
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
    'QIconLoaderEngineEntry::QIconLoaderEngineEntry()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qiconloaderengineentry.html#QIconLoaderEngineEntry
    """
    #  QIconLoaderEngineEntry::QIconLoaderEngineEntry()
    self._noteCreation(QIconLoaderEngineEntry, lambda: Rituals.call(
        'ritual_ZN22QIconLoaderEngineEntryC1Ev',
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

  @overload(QSize, QIcon.Mode, QIcon.State, float)
  def pixmap(
      self,
      size: QSize,
      mode: QIcon.Mode,
      state: QIcon.State,
      scale: float,
  ) -> QPixmap:
    """
    Calls Qt's 'QPixmap QIconLoaderEngineEntry::pixmap(const QSize &size,
    QIcon::Mode mode, QIcon::State state, qreal scale)'.

    Qt's own words: https://doc.qt.io/qt-6/qiconloaderengineentry.html#pixmap

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    mode : QIcon.Mode
      Passed on as its number.

    state : QIcon.State
      Passed on as its number.

    scale : float
      Passed on as it is.

    Returns
    -------

    QPixmap
      A new cute QPixmap around the copy Qt gave back. Python owns it.
    """
    #  QPixmap QIconLoaderEngineEntry::pixmap(const QSize &size, QIcon::Mode
    #      mode, QIcon::State state, qreal scale)
    address = self.uglySide.call(
        'ritual_ZN22QIconLoaderEngineEntry6pixmapERK5QSizeN5QIcon4ModeENS3_'
        '5StateEd',
        self._valueOf(size), mode.value, state.value, scale,
    )
    from . import QPixmap
    return QPixmap._cuteOwning(address)
