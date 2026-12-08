"""
QPixmapIconEngineEntry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qicon_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QPixmapIconEngineEntry to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QIcon

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QSize
  from . import QImage, QPixmap
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QImage = WAIT['QImage']
  QPixmap = WAIT['QPixmap']
  QSize = WAIT['QSize']


class QPixmapIconEngineEntry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPixmapIconEngineEntry: a plain Python object
  standing in front of one C++ QPixmapIconEngineEntry.

  C++ hands a QPixmapIconEngineEntry around as a copy, so every C++
  QPixmapIconEngineEntry behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QPixmapIconEngineEntry yet. It can be made from Python,
  in 5 ways; see '__init__'. The data members of Qt's QPixmapIconEngineEntry
  that Python can read are attributes, 5 in all: 'pixmap', 'fileName',
  'size', 'mode', 'state'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPixmapIconEngineEntry::~QPixmapIconEngineEntry()': the destructor:
    Python removes its C++ QPixmapIconEngineEntry by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QPixmapIconEngineEntry is created at the first use, not by
    'QPixmapIconEngineEntry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPixmapIconEngineEntry back gives a copy the ritual
    made for Python, in a new cute QPixmapIconEngineEntry.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPixmapIconEngineEntry'

  #  Qt's '~QPixmapIconEngineEntry()'. Naming it makes this a value class:
  #  Python owns every C++ QPixmapIconEngineEntry behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QPixmapIconEngineEntryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPixmapIconEngineEntry, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  pixmap = Field()
  fileName = Field()
  size = Field()
  mode = Field()
  state = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pixmap.GET
  def _getPixmap(self) -> QPixmap:
    """
    Reads Qt's data member 'QPixmap QPixmapIconEngineEntry::pixmap' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPixmapIconEngineEntry. It keeps this object alive while it
    is held.
    """
    #  reads the data member QPixmap QPixmapIconEngineEntry::pixmap
    address = self.uglySide.call(
        'ritual_get_22QPixmapIconEngineEntry6pixmap',
    )
    from . import QPixmap
    return QPixmap._cuteInside(address, self)

  @fileName.GET
  def _getFileName(self) -> str:
    """
    Reads Qt's data member 'QString QPixmapIconEngineEntry::fileName'.
    """
    #  reads the data member QString QPixmapIconEngineEntry::fileName
    return self.uglySide.call('ritual_get_22QPixmapIconEngineEntry8fileName')

  @size.GET
  def _getSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QPixmapIconEngineEntry::size' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPixmapIconEngineEntry. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSize QPixmapIconEngineEntry::size
    address = self.uglySide.call('ritual_get_22QPixmapIconEngineEntry4size')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @mode.GET
  def _getMode(self) -> QIcon.Mode:
    """
    Reads Qt's data member 'QIcon::Mode QPixmapIconEngineEntry::mode'.
    """
    #  reads the data member QIcon::Mode QPixmapIconEngineEntry::mode
    return QIcon.Mode(self.uglySide.call(
        'ritual_get_22QPixmapIconEngineEntry4mode',
    ))

  @state.GET
  def _getState(self) -> QIcon.State:
    """
    Reads Qt's data member 'QIcon::State QPixmapIconEngineEntry::state'.
    """
    #  reads the data member QIcon::State QPixmapIconEngineEntry::state
    return QIcon.State(self.uglySide.call(
        'ritual_get_22QPixmapIconEngineEntry5state',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pixmap.SET
  def _setPixmap(self, value: QPixmap) -> None:
    """
    Writes Qt's data member 'QPixmap QPixmapIconEngineEntry::pixmap'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPixmap
    if not isinstance(value, QPixmap):
      raise TypeException('pixmap', value, QPixmap)
    #  writes the data member QPixmap QPixmapIconEngineEntry::pixmap
    self.uglySide.call(
        'ritual_set_22QPixmapIconEngineEntry6pixmap', self._valueOf(value),
    )

  @fileName.SET
  def _setFileName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPixmapIconEngineEntry::fileName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('fileName', value, str)
    #  writes the data member QString QPixmapIconEngineEntry::fileName
    self.uglySide.call('ritual_set_22QPixmapIconEngineEntry8fileName', value)

  @size.SET
  def _setSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QPixmapIconEngineEntry::size'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('size', value, QSize)
    #  writes the data member QSize QPixmapIconEngineEntry::size
    self.uglySide.call(
        'ritual_set_22QPixmapIconEngineEntry4size', self._valueOf(value),
    )

  @mode.SET
  def _setMode(self, value: QIcon.Mode) -> None:
    """
    Writes Qt's data member 'QIcon::Mode QPixmapIconEngineEntry::mode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QIcon.Mode):
      raise TypeException('mode', value, QIcon.Mode)
    #  writes the data member QIcon::Mode QPixmapIconEngineEntry::mode
    self.uglySide.call(
        'ritual_set_22QPixmapIconEngineEntry4mode', value.value,
    )

  @state.SET
  def _setState(self, value: QIcon.State) -> None:
    """
    Writes Qt's data member 'QIcon::State QPixmapIconEngineEntry::state'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QIcon.State):
      raise TypeException('state', value, QIcon.State)
    #  writes the data member QIcon::State QPixmapIconEngineEntry::state
    self.uglySide.call(
        'ritual_set_22QPixmapIconEngineEntry5state', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPixmapIconEngineEntry:
    """
    Gives a new QPixmapIconEngineEntry made by Qt's copy constructor: a C++
    QPixmapIconEngineEntry of its own, which Python owns, holding what this
    one holds.
    """
    return QPixmapIconEngineEntry(self)

  def __deepcopy__(self, memo: dict) -> QPixmapIconEngineEntry:
    """As '__copy__': C++ copies a QPixmapIconEngineEntry whole."""
    return QPixmapIconEngineEntry(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPixmapIconEngineEntry::QPixmapIconEngineEntry()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpixmapiconengineentry.html#QPixmapIconEngineEntry
    """
    #  QPixmapIconEngineEntry::QPixmapIconEngineEntry()
    self._noteCreation(QPixmapIconEngineEntry, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN22QPixmapIconEngineEntryC1Ev',
    ))

  @overload(QPixmap, QIcon.Mode, QIcon.State)
  def __init__(self, pm: QPixmap, m: QIcon.Mode, s: QIcon.State) -> None:
    """
    Notes what was given, for Qt's
    'QPixmapIconEngineEntry::QPixmapIconEngineEntry(const QPixmap &pm,
    QIcon::Mode m, QIcon::State s)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpixmapiconengineentry.html#QPixmapIconEngineEntry

    Parameters
    ----------

    pm : QPixmap
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own.

    m : QIcon.Mode
      Passed on as its number.

    s : QIcon.State
      Passed on as its number.
    """
    #  QPixmapIconEngineEntry::QPixmapIconEngineEntry(const QPixmap &pm,
    #      QIcon::Mode m, QIcon::State s)
    self._noteCreation(QPixmapIconEngineEntry, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QPixmapIconEngineEntryC1ERK7QPixmapN5QIcon4ModeENS3_5St'
        'ateE',
        self._valueOf(pm), m.value, s.value,
    ))

  @overload(str, QSize, QIcon.Mode, QIcon.State)
  def __init__(
      self,
      file: str,
      sz: QSize,
      m: QIcon.Mode,
      s: QIcon.State,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QPixmapIconEngineEntry::QPixmapIconEngineEntry(const QString &file,
    const QSize &sz, QIcon::Mode m, QIcon::State s)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpixmapiconengineentry.html#QPixmapIconEngineEntry

    Parameters
    ----------

    file : str
      Passed on as it is: a QString is made of it for the call.

    sz : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    m : QIcon.Mode
      Passed on as its number.

    s : QIcon.State
      Passed on as its number.
    """
    #  QPixmapIconEngineEntry::QPixmapIconEngineEntry(const QString &file,
    #      const QSize &sz, QIcon::Mode m, QIcon::State s)
    self._noteCreation(QPixmapIconEngineEntry, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QPixmapIconEngineEntryC1ERK7QStringRK5QSizeN5QIcon4Mode'
        'ENS6_5StateE',
        file, self._valueOf(sz), m.value, s.value,
    ))

  @overload(str, QImage, QIcon.Mode, QIcon.State)
  def __init__(
      self,
      file: str,
      image: QImage,
      m: QIcon.Mode,
      s: QIcon.State,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QPixmapIconEngineEntry::QPixmapIconEngineEntry(const QString &file,
    const QImage &image, QIcon::Mode m, QIcon::State s)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpixmapiconengineentry.html#QPixmapIconEngineEntry

    Parameters
    ----------

    file : str
      Passed on as it is: a QString is made of it for the call.

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    m : QIcon.Mode
      Passed on as its number.

    s : QIcon.State
      Passed on as its number.
    """
    #  QPixmapIconEngineEntry::QPixmapIconEngineEntry(const QString &file,
    #      const QImage &image, QIcon::Mode m, QIcon::State s)
    self._noteCreation(QPixmapIconEngineEntry, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QPixmapIconEngineEntryC1ERK7QStringRK6QImageN5QIcon4Mod'
        'eENS6_5StateE',
        file, self._valueOf(image), m.value, s.value,
    ))

  @overload(THIS)
  def __init__(self, other: QPixmapIconEngineEntry) -> None:
    """
    Notes what was given, for Qt's
    'QPixmapIconEngineEntry::QPixmapIconEngineEntry(const
    QPixmapIconEngineEntry &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpixmapiconengineentry.html#QPixmapIconEngineEntry

    Parameters
    ----------

    other : QPixmapIconEngineEntry
      Passed on as a value: Qt reads the C++ QPixmapIconEngineEntry, which
      stays Python's own.
    """
    #  QPixmapIconEngineEntry::QPixmapIconEngineEntry(const
    #      QPixmapIconEngineEntry &other)
    self._noteCreation(QPixmapIconEngineEntry, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN22QPixmapIconEngineEntryC1ERKS_',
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


#  Qt's 'QList<QPixmapIconEngineEntry>': the list of QPixmapIconEngineEntry,
#  which 'QList[QPixmapIconEngineEntry]' gives. It is made here, so that
#  there is one as soon as there can be a QPixmapIconEngineEntry.
QList.createSpecialization(
    QPixmapIconEngineEntry, 'value',
    make='ritual_list_make_QPixmapIconEngineEntry',
    add='ritual_list_add_QPixmapIconEngineEntry',
    size='ritual_list_size_QPixmapIconEngineEntry',
    at='ritual_list_at_QPixmapIconEngineEntry',
    drop='ritual_list_drop_QPixmapIconEngineEntry',
)
