"""
PixmapEntry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qiconloader_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means PixmapEntry to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QIcon, QIconLoaderEngineEntry

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QSize
  from . import QPixmap
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSize = WAIT['QSize']


class PixmapEntry(QIconLoaderEngineEntry):
  """
  The cute side of Qt's PixmapEntry: a plain Python object standing in front
  of one C++ PixmapEntry.

  It is built on the cute 'QIconLoaderEngineEntry', as Qt's PixmapEntry is
  built on Qt's QIconLoaderEngineEntry, and has everything that class has.

  C++ hands a PixmapEntry around as a copy, so every C++ PixmapEntry behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's PixmapEntry that has a ritual and that Python can
  call so far, 1 name in all: 'pixmap'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's PixmapEntry that Python can
  read are attributes, 1 in all: 'basePixmap'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'PixmapEntry::~PixmapEntry()': the destructor: Python removes its
    C++ PixmapEntry by it, and has no other use for it.

  What to expect
  --------------

  - The C++ PixmapEntry is created at the first use, not by
    'PixmapEntry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a PixmapEntry back gives a copy the ritual made for
    Python, in a new cute PixmapEntry.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'PixmapEntry'

  #  Qt's '~PixmapEntry()'. Naming it makes this a value class: Python owns
  #  every C++ PixmapEntry behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11PixmapEntryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's PixmapEntry, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  basePixmap = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @basePixmap.GET
  def _getBasePixmap(self) -> QPixmap:
    """
    Reads Qt's data member 'QPixmap PixmapEntry::basePixmap' in place: what
    it gives stands for the member itself, and a change made through it
    changes this PixmapEntry. It keeps this object alive while it is held.
    """
    #  reads the data member QPixmap PixmapEntry::basePixmap
    address = self.uglySide.call('ritual_get_11PixmapEntry10basePixmap')
    from . import QPixmap
    return QPixmap._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @basePixmap.SET
  def _setBasePixmap(self, value: QPixmap) -> None:
    """
    Writes Qt's data member 'QPixmap PixmapEntry::basePixmap'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QPixmap
    if not isinstance(value, QPixmap):
      raise TypeException('basePixmap', value, QPixmap)
    #  writes the data member QPixmap PixmapEntry::basePixmap
    self.uglySide.call(
        'ritual_set_11PixmapEntry10basePixmap', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> PixmapEntry:
    """
    Gives a new PixmapEntry made by Qt's copy constructor: a C++ PixmapEntry
    of its own, which Python owns, holding what this one holds.
    """
    return PixmapEntry(self)

  def __deepcopy__(self, memo: dict) -> PixmapEntry:
    """As '__copy__': C++ copies a PixmapEntry whole."""
    return PixmapEntry(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'PixmapEntry::PixmapEntry()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/pixmapentry.html#PixmapEntry
    """
    #  PixmapEntry::PixmapEntry()
    self._noteCreation(PixmapEntry, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11PixmapEntryC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: PixmapEntry) -> None:
    """
    Notes what was given, for Qt's 'PixmapEntry::PixmapEntry(const
    PixmapEntry &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/pixmapentry.html#PixmapEntry

    Parameters
    ----------

    other : PixmapEntry
      Passed on as a value: Qt reads the C++ PixmapEntry, which stays
      Python's own.
    """
    #  PixmapEntry::PixmapEntry(const PixmapEntry &other)
    self._noteCreation(PixmapEntry, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11PixmapEntryC1ERKS_', self._valueOf(other),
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
    Calls Qt's 'QPixmap PixmapEntry::pixmap(const QSize &size, QIcon::Mode
    mode, QIcon::State state, qreal scale)'.

    Qt's own words: https://doc.qt.io/qt-6/pixmapentry.html#pixmap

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
    #  QPixmap PixmapEntry::pixmap(const QSize &size, QIcon::Mode mode,
    #      QIcon::State state, qreal scale)
    address = self.uglySide.call(
        'ritual_ZN11PixmapEntry6pixmapERK5QSizeN5QIcon4ModeENS3_5StateEd',
        self._valueOf(size), mode.value, state.value, scale,
    )
    from . import QPixmap
    return QPixmap._cuteOwning(address)
