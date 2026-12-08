"""
QV4::CompiledData::TypeReferenceMap binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::CompiledData::TypeReferenceMap to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class TypeReferenceMap(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::CompiledData::TypeReferenceMap: a plain Python
  object standing in front of one C++ QV4::CompiledData::TypeReferenceMap.

  C++ hands a QV4::CompiledData::TypeReferenceMap around as a copy, so every
  C++ QV4::CompiledData::TypeReferenceMap behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QV4::CompiledData::TypeReferenceMap that has a
  ritual and that Python can call so far, 1 name in all: 'add'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::CompiledData::TypeReferenceMap::~TypeReferenceMap()': the
    destructor: Python removes its C++ QV4::CompiledData::TypeReferenceMap by
    it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 6 functions Qt declares: 2 a template.

  What to expect
  --------------

  - The C++ QV4::CompiledData::TypeReferenceMap is created at the first use,
    not by 'QV4::CompiledData::TypeReferenceMap(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::CompiledData::TypeReferenceMap back gives a copy
    the ritual made for Python, in a new cute
    QV4::CompiledData::TypeReferenceMap.
  - Each name of Qt's QV4::CompiledData::TypeReferenceMap that has no cute
    function yet, 'collectFromObject', 'collectFromObjects', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::CompiledData::TypeReferenceMap'

  #  Qt's '~QV4::CompiledData::TypeReferenceMap()'. Naming it makes this a
  #  value class: Python owns every C++ QV4::CompiledData::TypeReferenceMap
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV412CompiledData16TypeReferenceMapD1Ev'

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

  def __copy__(self) -> TypeReferenceMap:
    """
    Gives a new QV4::CompiledData::TypeReferenceMap made by Qt's copy
    constructor: a C++ QV4::CompiledData::TypeReferenceMap of its own, which
    Python owns, holding what this one holds.
    """
    return TypeReferenceMap(self)

  def __deepcopy__(self, memo: dict) -> TypeReferenceMap:
    """As '__copy__': C++ copies a QV4::CompiledData::TypeReferenceMap whole."""
    return TypeReferenceMap(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::CompiledData::TypeReferenceMap::TypeReferenceMap()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-typereferencemap.html
    """
    #  QV4::CompiledData::TypeReferenceMap::TypeReferenceMap()
    self._noteCreation(TypeReferenceMap, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV412CompiledData16TypeReferenceMapC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: TypeReferenceMap) -> None:
    """
    Notes what was given, for Qt's
    'QV4::CompiledData::TypeReferenceMap::TypeReferenceMap(const
    QV4::CompiledData::TypeReferenceMap &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-typereferencemap.html

    Parameters
    ----------

    other : TypeReferenceMap
      Passed on as a value: Qt reads the C++
      QV4::CompiledData::TypeReferenceMap, which stays Python's own.
    """
    #  QV4::CompiledData::TypeReferenceMap::TypeReferenceMap(const
    #      QV4::CompiledData::TypeReferenceMap &other)
    self._noteCreation(TypeReferenceMap, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV412CompiledData16TypeReferenceMapC1ERKS1_',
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

  @overload(int, WAIT['QV4.CompiledData.Location'])
  def add(
      self,
      nameIndex: int,
      loc: QV4.CompiledData.Location,
  ) -> Optional[QV4.CompiledData.TypeReference]:
    """
    Calls Qt's 'TypeReference &QV4::CompiledData::TypeReferenceMap::add(int
    nameIndex, const Location &loc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-typereferencemap.html#add

    Parameters
    ----------

    nameIndex : int
      Passed on as it is.

    loc : QV4.CompiledData.Location
      Passed on as a value: Qt reads the C++ QV4::CompiledData::Location,
      which stays Python's own.

    Returns
    -------

    Optional[QV4.CompiledData.TypeReference]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  TypeReference &QV4::CompiledData::TypeReferenceMap::add(int nameIndex,
    #      const Location &loc)
    address = self.uglySide.call(
        'ritual_ZN3QV412CompiledData16TypeReferenceMap3addEiRKNS0_8Location'
        'E',
        nameIndex, self._valueOf(loc),
    )
    return QV4.CompiledData.TypeReference._cuteAt(address)

  @staticmethod
  def collectFromObject(*__, **_) -> Never:
    """
    Qt's 'QV4::CompiledData::TypeReferenceMap::collectFromObject': a
    template: a pattern and no single function.
    """
    raise NotImplementedError(
        "'QV4.CompiledData.TypeReferenceMap.collectFromObject' has no cute "
        "function yet. Qt's "
        "'QV4::CompiledData::TypeReferenceMap::collectFromObject': a "
        "template: a pattern and no single function.")

  @staticmethod
  def collectFromObjects(*__, **_) -> Never:
    """
    Qt's 'QV4::CompiledData::TypeReferenceMap::collectFromObjects': a
    template: a pattern and no single function.
    """
    raise NotImplementedError(
        "'QV4.CompiledData.TypeReferenceMap.collectFromObjects' has no cute "
        "function yet. Qt's "
        "'QV4::CompiledData::TypeReferenceMap::collectFromObjects': a "
        "template: a pattern and no single function.")
