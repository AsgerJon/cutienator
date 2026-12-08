"""
QV4::CompiledData::ResolvedTypeReferenceMap binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::CompiledData::ResolvedTypeReferenceMap to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QCryptographicHash
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCryptographicHash = WAIT['QCryptographicHash']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ResolvedTypeReferenceMap(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::CompiledData::ResolvedTypeReferenceMap: a plain
  Python object standing in front of one C++
  QV4::CompiledData::ResolvedTypeReferenceMap.

  C++ hands a QV4::CompiledData::ResolvedTypeReferenceMap around as a copy,
  so every C++ QV4::CompiledData::ResolvedTypeReferenceMap behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QV4::CompiledData::ResolvedTypeReferenceMap that has
  a ritual and that Python can call so far, 1 name in all: 'addToHash'. It
  can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QV4::CompiledData::ResolvedTypeReferenceMap::~ResolvedTypeReferenceMap(
    )': the destructor: Python removes its C++
    QV4::CompiledData::ResolvedTypeReferenceMap by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QV4::CompiledData::ResolvedTypeReferenceMap is created at the
    first use, not by 'QV4::CompiledData::ResolvedTypeReferenceMap(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::CompiledData::ResolvedTypeReferenceMap back
    gives a copy the ritual made for Python, in a new cute
    QV4::CompiledData::ResolvedTypeReferenceMap.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::CompiledData::ResolvedTypeReferenceMap'

  #  Qt's '~QV4::CompiledData::ResolvedTypeReferenceMap()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QV4::CompiledData::ResolvedTypeReferenceMap behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN3QV412CompiledData24ResolvedTypeReferenceMapD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QCryptographicHash, int)
  @overload(QCryptographicHash, NoneType)
  @overload(NoneType, int)
  @overload(NoneType, NoneType)
  def addToHash(
      self,
      hash: Optional[QCryptographicHash],
      checksums: Optional[int],
  ) -> bool:
    """
    Calls Qt's 'bool
    QV4::CompiledData::ResolvedTypeReferenceMap::addToHash(QCryptographicHash
    *hash, QHash<quintptr, QByteArray> *checksums) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-resolvedtypereferencemap.html

    Parameters
    ----------

    hash : Optional[QCryptographicHash]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    checksums : Optional[int]
      The address of a 'QHash<quintptr, QByteArray>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  bool QV4::CompiledData::ResolvedTypeReferenceMap::addToHash(
    #      QCryptographicHash *hash, QHash<quintptr, QByteArray> *checksums)
    #      const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData24ResolvedTypeReferenceMap9addToHashEP'
        '18QCryptographicHashP5QHashIy10QByteArrayE',
        self._addressOf(hash), checksums,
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

  def __copy__(self) -> ResolvedTypeReferenceMap:
    """
    Gives a new QV4::CompiledData::ResolvedTypeReferenceMap made by Qt's copy
    constructor: a C++ QV4::CompiledData::ResolvedTypeReferenceMap of its
    own, which Python owns, holding what this one holds.
    """
    return ResolvedTypeReferenceMap(self)

  def __deepcopy__(self, memo: dict) -> ResolvedTypeReferenceMap:
    """As '__copy__': C++ copies a QV4::CompiledData::ResolvedTypeReferenceMap whole."""
    return ResolvedTypeReferenceMap(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::CompiledData::ResolvedTypeReferenceMap::ResolvedTypeReferenceMap(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-resolvedtypereferencemap.html
    """
    #  QV4::CompiledData::ResolvedTypeReferenceMap::
    #      ResolvedTypeReferenceMap()
    self._noteCreation(ResolvedTypeReferenceMap, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV412CompiledData24ResolvedTypeReferenceMapC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ResolvedTypeReferenceMap) -> None:
    """
    Notes what was given, for Qt's
    'QV4::CompiledData::ResolvedTypeReferenceMap::ResolvedTypeReferenceMap(
    const QV4::CompiledData::ResolvedTypeReferenceMap &other)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-resolvedtypereferencemap.html

    Parameters
    ----------

    other : ResolvedTypeReferenceMap
      Passed on as a value: Qt reads the C++
      QV4::CompiledData::ResolvedTypeReferenceMap, which stays Python's own.
    """
    #  QV4::CompiledData::ResolvedTypeReferenceMap::
    #      ResolvedTypeReferenceMap(const
    #      QV4::CompiledData::ResolvedTypeReferenceMap &other)
    self._noteCreation(ResolvedTypeReferenceMap, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV412CompiledData24ResolvedTypeReferenceMapC1ERKS1_',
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
