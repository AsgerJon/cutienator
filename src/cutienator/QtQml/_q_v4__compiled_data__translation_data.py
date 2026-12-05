"""
QV4::CompiledData::TranslationData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::CompiledData::TranslationData to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class TranslationData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::CompiledData::TranslationData: a plain Python
  object standing in front of one C++ QV4::CompiledData::TranslationData.

  C++ hands a QV4::CompiledData::TranslationData around as a copy, so every
  C++ QV4::CompiledData::TranslationData behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QV4::CompiledData::TranslationData yet. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::CompiledData::TranslationData::~TranslationData()': the
    destructor: Python removes its C++ QV4::CompiledData::TranslationData by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::CompiledData::TranslationData is created at the first use,
    not by 'QV4::CompiledData::TranslationData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::CompiledData::TranslationData back gives a copy
    the ritual made for Python, in a new cute
    QV4::CompiledData::TranslationData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::CompiledData::TranslationData'

  #  Qt's '~QV4::CompiledData::TranslationData()'. Naming it makes this a
  #  value class: Python owns every C++ QV4::CompiledData::TranslationData
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV412CompiledData15TranslationDataD1Ev'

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

  def __copy__(self) -> TranslationData:
    """
    Gives a new QV4::CompiledData::TranslationData made by Qt's copy
    constructor: a C++ QV4::CompiledData::TranslationData of its own, which
    Python owns, holding what this one holds.
    """
    return TranslationData(self)

  def __deepcopy__(self, memo: dict) -> TranslationData:
    """As '__copy__': C++ copies a QV4::CompiledData::TranslationData whole."""
    return TranslationData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::CompiledData::TranslationData::TranslationData()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-translationdata.html
    """
    #  QV4::CompiledData::TranslationData::TranslationData()
    self._noteCreation(TranslationData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV412CompiledData15TranslationDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: TranslationData) -> None:
    """
    Notes what was given, for Qt's
    'QV4::CompiledData::TranslationData::TranslationData(const
    QV4::CompiledData::TranslationData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-translationdata.html

    Parameters
    ----------

    other : TranslationData
      Passed on as a value: Qt reads the C++
      QV4::CompiledData::TranslationData, which stays Python's own.
    """
    #  QV4::CompiledData::TranslationData::TranslationData(const
    #      QV4::CompiledData::TranslationData &other)
    self._noteCreation(TranslationData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV412CompiledData15TranslationDataC1ERKS1_',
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


#  Qt's 'QList<QV4::CompiledData::TranslationData>': the list of
#  QV4::CompiledData::TranslationData, which 'QList[TranslationData]' gives.
#  It is made here, so that there is one as soon as there can be a
#  QV4::CompiledData::TranslationData.
QList.createSpecialization(
    TranslationData, 'value',
    make='ritual_list_make_QV4__CompiledData__TranslationData',
    add='ritual_list_add_QV4__CompiledData__TranslationData',
    size='ritual_list_size_QV4__CompiledData__TranslationData',
    at='ritual_list_at_QV4__CompiledData__TranslationData',
    drop='ritual_list_drop_QV4__CompiledData__TranslationData',
)
