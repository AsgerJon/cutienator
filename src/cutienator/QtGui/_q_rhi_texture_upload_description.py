"""
QRhiTextureUploadDescription binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost,
#  save 'setEntries', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from collections.abc import Iterable
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QRhiTextureUploadEntry
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiTextureUploadEntry = WAIT['QRhiTextureUploadEntry']


class QRhiTextureUploadDescription(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiTextureUploadDescription: a plain Python object
  standing in front of one C++ QRhiTextureUploadDescription.

  C++ hands a QRhiTextureUploadDescription around as a copy, so every C++
  QRhiTextureUploadDescription behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QRhiTextureUploadDescription that has a ritual and
  that Python can call so far, 5 names in all: 'setEntries', 'cbeginEntries',
  'cendEntries', 'entryAt', 'entryCount'. It can be made from Python, in 3
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiTextureUploadDescription::QRhiTextureUploadDescription(std::
    initializer_list<QRhiTextureUploadEntry> list)': takes a type Python has
    no way to hand over yet.
  - Qt's 'void QRhiTextureUploadDescription::setEntries(std::
    initializer_list<QRhiTextureUploadEntry> list)': its ritual is not
    called: 'setEntries' takes one iterable of Python for this form too, by
    the ritual written by hand.
  - Qt's 'QRhiTextureUploadDescription::~QRhiTextureUploadDescription()': the
    destructor: Python removes its C++ QRhiTextureUploadDescription by it,
    and has no other use for it.

  What has no ritual
  ------------------

  None of the 11 functions Qt declares: its 1 template, 'setEntries', has a
  ritual written by hand.

  What to expect
  --------------

  - The C++ QRhiTextureUploadDescription is created at the first use, not by
    'QRhiTextureUploadDescription(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiTextureUploadDescription back gives a copy the
    ritual made for Python, in a new cute QRhiTextureUploadDescription.
  - Qt's template taking a pair of iterators, 'setEntries', is written by
    hand: the pair is one iterable of Python, as 'setEntries(first, last)'
    is 'setEntries([a, b])', and the list in braces of C++ is called the
    same way. What is no iterable, or holds anything but objects of the
    class Qt takes, is refused with 'TypeException' and never reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiTextureUploadDescription'

  #  What C++ makes a QRhiTextureUploadDescription of, unasked, where a
  #  QRhiTextureUploadDescription is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QRhiTextureUploadDescription is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QRhiTextureUploadEntry',)

  #  Qt's '~QRhiTextureUploadDescription()'. Naming it makes this a value
  #  class: Python owns every C++ QRhiTextureUploadDescription behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QRhiTextureUploadDescriptionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def cbeginEntries(self) -> Optional[QRhiTextureUploadEntry]:
    """
    Calls Qt's 'const QRhiTextureUploadEntry
    *QRhiTextureUploadDescription::cbeginEntries() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitextureuploaddescription.html#cbeginEntries

    Returns
    -------

    Optional[QRhiTextureUploadEntry]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiTextureUploadEntry
    #      *QRhiTextureUploadDescription::cbeginEntries() const
    address = self.uglySide.call(
        'ritual_ZNK28QRhiTextureUploadDescription13cbeginEntriesEv',
    )
    from . import QRhiTextureUploadEntry
    return QRhiTextureUploadEntry._cuteAt(address)

  def cendEntries(self) -> Optional[QRhiTextureUploadEntry]:
    """
    Calls Qt's 'const QRhiTextureUploadEntry
    *QRhiTextureUploadDescription::cendEntries() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitextureuploaddescription.html#cendEntries

    Returns
    -------

    Optional[QRhiTextureUploadEntry]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiTextureUploadEntry
    #      *QRhiTextureUploadDescription::cendEntries() const
    address = self.uglySide.call(
        'ritual_ZNK28QRhiTextureUploadDescription11cendEntriesEv',
    )
    from . import QRhiTextureUploadEntry
    return QRhiTextureUploadEntry._cuteAt(address)

  @overload(int)
  def entryAt(self, index: int) -> Optional[QRhiTextureUploadEntry]:
    """
    Calls Qt's 'const QRhiTextureUploadEntry
    *QRhiTextureUploadDescription::entryAt(qsizetype index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitextureuploaddescription.html#entryAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QRhiTextureUploadEntry]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiTextureUploadEntry
    #      *QRhiTextureUploadDescription::entryAt(qsizetype index) const
    address = self.uglySide.call(
        'ritual_ZNK28QRhiTextureUploadDescription7entryAtEx', index,
    )
    from . import QRhiTextureUploadEntry
    return QRhiTextureUploadEntry._cuteAt(address)

  def entryCount(self) -> int:
    """
    Calls Qt's 'qsizetype QRhiTextureUploadDescription::entryCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitextureuploaddescription.html#entryCount
    """
    #  qsizetype QRhiTextureUploadDescription::entryCount() const
    return self.uglySide.call(
        'ritual_ZNK28QRhiTextureUploadDescription10entryCountEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiTextureUploadDescription:
    """
    Gives a new QRhiTextureUploadDescription made by Qt's copy constructor: a
    C++ QRhiTextureUploadDescription of its own, which Python owns, holding
    what this one holds.
    """
    return QRhiTextureUploadDescription(self)

  def __deepcopy__(self, memo: dict) -> QRhiTextureUploadDescription:
    """As '__copy__': C++ copies a QRhiTextureUploadDescription whole."""
    return QRhiTextureUploadDescription(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiTextureUploadDescription::QRhiTextureUploadDescription()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitextureuploaddescription.html
    """
    #  QRhiTextureUploadDescription::QRhiTextureUploadDescription()
    self._noteCreation(
        QRhiTextureUploadDescription, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN28QRhiTextureUploadDescriptionC1Ev',
        ))

  @overload(QRhiTextureUploadEntry)
  def __init__(self, entry: QRhiTextureUploadEntry) -> None:
    """
    Notes what was given, for Qt's
    'QRhiTextureUploadDescription::QRhiTextureUploadDescription(const
    QRhiTextureUploadEntry &entry)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitextureuploaddescription.html

    Parameters
    ----------

    entry : QRhiTextureUploadEntry
      Passed on as a value: Qt reads the C++ QRhiTextureUploadEntry, which
      stays Python's own.
    """
    #  QRhiTextureUploadDescription::QRhiTextureUploadDescription(const
    #      QRhiTextureUploadEntry &entry)
    self._noteCreation(
        QRhiTextureUploadDescription, lambda: Rituals.callFrom(
            'QtGui',
            'ritual_ZN28QRhiTextureUploadDescriptionC1ERK22QRhiTextureUploa'
            'dEntry',
            self._valueOf(entry),
        ))

  @overload(THIS)
  def __init__(self, other: QRhiTextureUploadDescription) -> None:
    """
    Notes what was given, for Qt's
    'QRhiTextureUploadDescription::QRhiTextureUploadDescription(const
    QRhiTextureUploadDescription &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitextureuploaddescription.html

    Parameters
    ----------

    other : QRhiTextureUploadDescription
      Passed on as a value: Qt reads the C++ QRhiTextureUploadDescription,
      which stays Python's own.
    """
    #  QRhiTextureUploadDescription::QRhiTextureUploadDescription(const
    #      QRhiTextureUploadDescription &other)
    self._noteCreation(
        QRhiTextureUploadDescription, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN28QRhiTextureUploadDescriptionC1ERKS_',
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

  def setEntries(self, list: Iterable[QRhiTextureUploadEntry]) -> None:
    """
    Sets the entries of the description, as Qt's template 'void
    QRhiTextureUploadDescription::setEntries<InputIterator>(InputIterator
    first, InputIterator last)' and Qt's 'void
    QRhiTextureUploadDescription::setEntries(std::
    initializer_list<QRhiTextureUploadEntry> list)': the pair of iterators
    and the list in braces of C++ are one iterable of Python, as
    'setEntries([first, second])'. Written by hand: a ritual written by
    hand runs Qt's template over the objects, and Qt keeps a copy of each.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitextureuploaddescription.html#setEntries

    Parameters
    ----------

    list : Iterable[QRhiTextureUploadEntry]
      A list, a tuple, a generator or any other iterable of Python, holding
      QRhiTextureUploadEntry objects and nothing else. An empty one leaves
      the description without entries.

    Raises
    ------

    TypeException
      'list' is no iterable, or holds something that is no
      QRhiTextureUploadEntry. Nothing reaches C++ then, and the description
      keeps what it had.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in from worktoy.
    from worktoy.waitaminute import TypeException
    from . import QRhiTextureUploadEntry
    try:
      iterator = iter(list)
    except TypeError as typeError:
      raise TypeException('list', list, Iterable) from typeError
    items = [*iterator]
    for index, item in enumerate(items):
      if not isinstance(item, QRhiTextureUploadEntry):
        raise TypeException(
            'list[%d]' % index, item, QRhiTextureUploadEntry)
    #  The ritual takes the addresses of the objects, as an array, and
    #  their count. 'items' holds the objects until it has run.
    addresses = [self._valueOf(item) for item in items]
    array = (ctypes.c_void_p * len(items))(*addresses)
    self.uglySide.call(
        'ritual_cute_rhi_set_upload_entries',
        ctypes.addressof(array), len(items),
    )
