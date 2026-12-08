"""
QSSGRhiDrawCallDataKey binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRhiDrawCallDataKey to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QSSGRhiDrawCallDataKey(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRhiDrawCallDataKey: a plain Python object
  standing in front of one C++ QSSGRhiDrawCallDataKey.

  C++ hands a QSSGRhiDrawCallDataKey around as a copy, so every C++
  QSSGRhiDrawCallDataKey behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGRhiDrawCallDataKey yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QSSGRhiDrawCallDataKey
  that Python can read are attributes, 4 in all: 'cid', 'model', 'entry',
  'entryIdx'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRhiDrawCallDataKey::~QSSGRhiDrawCallDataKey()': the destructor:
    Python removes its C++ QSSGRhiDrawCallDataKey by it, and has no other use
    for it.
  - Qt's 'writes the data member const void * QSSGRhiDrawCallDataKey::cid': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member const void * QSSGRhiDrawCallDataKey::model':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member const void * QSSGRhiDrawCallDataKey::entry':
    a data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QSSGRhiDrawCallDataKey is created at the first use, not by
    'QSSGRhiDrawCallDataKey(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRhiDrawCallDataKey back gives a copy the ritual
    made for Python, in a new cute QSSGRhiDrawCallDataKey.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRhiDrawCallDataKey'

  #  Qt's '~QSSGRhiDrawCallDataKey()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGRhiDrawCallDataKey behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QSSGRhiDrawCallDataKeyD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRhiDrawCallDataKey, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  cid = Field()
  model = Field()
  entry = Field()
  entryIdx = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cid.GET
  def _getCid(self) -> Optional[int]:
    """
    Reads Qt's data member 'const void * QSSGRhiDrawCallDataKey::cid'.
    """
    #  reads the data member const void * QSSGRhiDrawCallDataKey::cid
    return self.uglySide.call('ritual_get_22QSSGRhiDrawCallDataKey3cid')

  @model.GET
  def _getModel(self) -> Optional[int]:
    """
    Reads Qt's data member 'const void * QSSGRhiDrawCallDataKey::model'.
    """
    #  reads the data member const void * QSSGRhiDrawCallDataKey::model
    return self.uglySide.call('ritual_get_22QSSGRhiDrawCallDataKey5model')

  @entry.GET
  def _getEntry(self) -> Optional[int]:
    """
    Reads Qt's data member 'const void * QSSGRhiDrawCallDataKey::entry'.
    """
    #  reads the data member const void * QSSGRhiDrawCallDataKey::entry
    return self.uglySide.call('ritual_get_22QSSGRhiDrawCallDataKey5entry')

  @entryIdx.GET
  def _getEntryIdx(self) -> int:
    """
    Reads Qt's data member 'quintptr QSSGRhiDrawCallDataKey::entryIdx'.
    """
    #  reads the data member quintptr QSSGRhiDrawCallDataKey::entryIdx
    return self.uglySide.call('ritual_get_22QSSGRhiDrawCallDataKey8entryIdx')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @entryIdx.SET
  def _setEntryIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'quintptr QSSGRhiDrawCallDataKey::entryIdx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('entryIdx', value, int)
    #  writes the data member quintptr QSSGRhiDrawCallDataKey::entryIdx
    self.uglySide.call('ritual_set_22QSSGRhiDrawCallDataKey8entryIdx', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRhiDrawCallDataKey:
    """
    Gives a new QSSGRhiDrawCallDataKey made by Qt's copy constructor: a C++
    QSSGRhiDrawCallDataKey of its own, which Python owns, holding what this
    one holds.
    """
    return QSSGRhiDrawCallDataKey(self)

  def __deepcopy__(self, memo: dict) -> QSSGRhiDrawCallDataKey:
    """As '__copy__': C++ copies a QSSGRhiDrawCallDataKey whole."""
    return QSSGRhiDrawCallDataKey(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiDrawCallDataKey::QSSGRhiDrawCallDataKey()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhidrawcalldatakey.html#QSSGRhiDrawCallDataKey
    """
    #  QSSGRhiDrawCallDataKey::QSSGRhiDrawCallDataKey()
    self._noteCreation(QSSGRhiDrawCallDataKey, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN22QSSGRhiDrawCallDataKeyC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGRhiDrawCallDataKey) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiDrawCallDataKey::QSSGRhiDrawCallDataKey(const
    QSSGRhiDrawCallDataKey &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhidrawcalldatakey.html#QSSGRhiDrawCallDataKey

    Parameters
    ----------

    other : QSSGRhiDrawCallDataKey
      Passed on as a value: Qt reads the C++ QSSGRhiDrawCallDataKey, which
      stays Python's own.
    """
    #  QSSGRhiDrawCallDataKey::QSSGRhiDrawCallDataKey(const
    #      QSSGRhiDrawCallDataKey &other)
    self._noteCreation(QSSGRhiDrawCallDataKey, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN22QSSGRhiDrawCallDataKeyC1ERKS_',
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
