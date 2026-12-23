"""
QRhiTextureUploadDescription binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiTextureUploadDescription in
#  'rhi/qrhi.h', a folder of headers ClassGenerator writes no class file for.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QRhiTextureUploadEntry

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List


class QRhiTextureUploadDescription(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiTextureUploadDescription: all a program
  uploads into one texture at once, a QRhiTextureUploadEntry for each
  layer and level that gets pixels.
  'QRhiResourceUpdateBatch.uploadTexture' takes one.

  A program makes one, as in C++: 'QRhiTextureUploadDescription(entry)',
  or of a list of entries. C++ hands one around as a copy, so every C++
  object behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  'setEntries', 'entryAt' and 'entryCount'. It can be made from Python,
  in 4 ways; see '__init__'.

  What to expect
  --------------

  - 'setEntries' and '__init__' take a list of Python, where C++ takes
    a list in braces or two iterators. The description keeps a copy of
    each element.
  - 'entryAt' gives a copy, where C++ gives the address of the element
    inside the description.
  - Qt has no '==' for the class: two cute objects are equal when they
    are the same object.

  What is left out, and why
  -------------------------

  - Qt's 'cbeginEntries' and 'cendEntries': iterators of C++;
    'entryCount' and 'entryAt' stand for them.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _arrayOf(entries: List[Any]) -> Any:
    """Gives an array of 'ctypes' of the addresses of the C++ objects
    behind a list of cute entries, which the caller keeps by a name
    until its ritual has run. Raises TypeException for an element that
    is no QRhiTextureUploadEntry."""
    addresses = []
    for item in entries:
      if not isinstance(item, QRhiTextureUploadEntry):
        raise TypeException('entry', item, QRhiTextureUploadEntry)
      addresses.append(CuteMixin._valueOf(item, 'QRhiTextureUploadEntry'))
    return (ctypes.c_void_p * len(addresses))(*addresses)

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

  #  The destructor the compiler writes for the class. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_upload_description_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #


  def entryCount(self) -> int:
    """Calls Qt's 'qsizetype QRhiTextureUploadDescription::entryCount()
    const'."""
    #  qsizetype QRhiTextureUploadDescription::entryCount() const
    return self.uglySide.call(
        'ritual_cute_rhi_upload_description_entry_count')


  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #


  @overload(list)
  def setEntries(self, list: List[QRhiTextureUploadEntry]) -> None:
    """
    Calls Qt's 'void QRhiTextureUploadDescription::setEntries(
    InputIterator first, InputIterator last)': the entries given take
    the place of those the description had.

    Parameters
    ----------

    list : List[QRhiTextureUploadEntry]
      A list of Python. The description keeps a copy of each element,
      which stays Python's own.

    Raises
    ------

    TypeException
      An element is no QRhiTextureUploadEntry. Nothing reaches C++ then.
    """
    #  template<typename InputIterator> void
    #      QRhiTextureUploadDescription::setEntries(InputIterator first,
    #      InputIterator last)
    held = self._arrayOf(list)
    self.uglySide.call(
        'ritual_cute_rhi_upload_description_set_entries',
        ctypes.addressof(held), len(held))


  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiTextureUploadDescription:
    """
    Gives a new QRhiTextureUploadDescription made by C++'s copy constructor:
    a C++ object of its own, which Python owns, holding what this one holds.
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
    'QRhiTextureUploadDescription::QRhiTextureUploadDescription()',
    which is called at the first use: no entries.
    """
    #  QRhiTextureUploadDescription::QRhiTextureUploadDescription()
    self._noteCreation(
        QRhiTextureUploadDescription, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_upload_description_new'))

  @overload(QRhiTextureUploadEntry)
  def __init__(self, entry: QRhiTextureUploadEntry) -> None:
    """
    Calls Qt's 'QRhiTextureUploadDescription::
    QRhiTextureUploadDescription(const QRhiTextureUploadEntry &entry)'
    at once: a description of the one entry.

    Parameters
    ----------

    entry : QRhiTextureUploadEntry
      Passed on as a value: Qt copies the C++ object, which stays
      Python's own.
    """
    #  QRhiTextureUploadDescription::QRhiTextureUploadDescription(const
    #      QRhiTextureUploadEntry &entry)
    self._noteCreation(
        QRhiTextureUploadDescription, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_upload_description_new_of_entry',
            self._valueOf(entry)))
    self._getUglySide()

  @overload(list)
  def __init__(self, list: List[QRhiTextureUploadEntry]) -> None:
    """
    Stands for Qt's 'QRhiTextureUploadDescription::
    QRhiTextureUploadDescription(std::initializer_list<
    QRhiTextureUploadEntry> list)', the form C++ takes a list in braces
    by: an empty description is made at once and handed the entries, as
    'setEntries' does.

    Parameters
    ----------

    list : List[QRhiTextureUploadEntry]
      A list of Python. The description keeps a copy of each element,
      which stays Python's own.

    Raises
    ------

    TypeException
      An element is no QRhiTextureUploadEntry. Nothing reaches C++ then.
    """
    #  QRhiTextureUploadDescription::QRhiTextureUploadDescription(
    #      std::initializer_list<QRhiTextureUploadEntry> list)
    held = self._arrayOf(list)
    self._noteCreation(
        QRhiTextureUploadDescription, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_upload_description_new'))
    self.uglySide.call(
        'ritual_cute_rhi_upload_description_set_entries',
        ctypes.addressof(held), len(held))

  @overload(THIS)
  def __init__(self, other: QRhiTextureUploadDescription) -> None:
    """
    Calls C++'s copy constructor of QRhiTextureUploadDescription at once, as
    C++ does: it reads what it is handed as it is now.

    Parameters
    ----------

    other : QRhiTextureUploadDescription
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiTextureUploadDescription::QRhiTextureUploadDescription(const
    #      QRhiTextureUploadDescription &other)
    self._noteCreation(
        QRhiTextureUploadDescription, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_upload_description_copy',
            self._valueOf(other),
        ))
    self._getUglySide()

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

  @overload(int)
  def entryAt(self, index: int) -> QRhiTextureUploadEntry:
    """
    Calls Qt's 'const QRhiTextureUploadEntry
    *QRhiTextureUploadDescription::entryAt(qsizetype index) const'.

    Returns
    -------

    QRhiTextureUploadEntry
      A new cute QRhiTextureUploadEntry around a copy of the entry at
      'index'. Python owns it; changing it changes nothing in the
      description.

    Raises
    ------

    IndexError
      The description has no entry at 'index'.
    """
    #  const QRhiTextureUploadEntry
    #      *QRhiTextureUploadDescription::entryAt(qsizetype index) const
    if not 0 <= index < self.entryCount():
      infoSpec = """QRhiTextureUploadDescription.entryAt: no entry at %d,
      the description has %d."""
      info = infoSpec % (index, self.entryCount())
      raise IndexError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_cute_rhi_upload_description_entry_at', index)
    return QRhiTextureUploadEntry._cuteOwning(address)
