"""
QScopedValueRollback binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-19, from Qt's QtCore/qscopedvaluerollback.h,
#  Qt 6.12.0, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional


class QScopedValueRollback(CuteMixin, metaclass=MetaCute):
  """
  Qt's class template QScopedValueRollback: while one lives, a variable
  of C++ holds what it was given, and as it goes the variable gets back
  what it held before, as at the end of a block of C++. C++ writes
  'QScopedValueRollback<bool>' for the one of a 'bool', and so does
  cutienator, 'QScopedValueRollback[bool]'.

  Qt hands out one specialization alone, 'QScopedValueRollback<bool>',
  which 'QRangeModelImplBase.blockDataChangedDispatch()' gives: its
  variable is one of Qt's, inside a QRangeModel, so a program makes none
  ('EldritchError'), and 'QScopedValueRollback[int]' is refused with
  'TypeError'. It is used as a block of Python:

    impl = QRangeModelImplBase.getImplementation(model)
    with impl.blockDataChangedDispatch():
      ...

  What exists
  -----------

  - 'commit', Qt's 'void QScopedValueRollback::commit()': the variable
    keeps what it holds now, when the block ends.
  - '__enter__' and '__exit__', for 'with': the block ends the C++ object,
    as the end of a block of C++ does.

  What to expect
  --------------

  - Python owns the C++ object, and removes it at the end of its 'with'
    block, or when the cute object goes, whichever comes first: the
    variable gets back what it held before then, as in C++. After the
    block each use raises RuntimeError.
  - It holds the QRangeModel its variable is in, so Python never removes
    that first. Once Qt has removed it, as its parent went or after
    'deleteLater', nothing is written there any more: each use raises
    RuntimeError, and the C++ object is left in memory, a few bytes,
    where C++ would write into memory that is no model's any more.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for: a class template, whose
  #  specializations are made by '__class_getitem__'.
  __qt_class__ = 'QScopedValueRollback'

  #  Qt hands one out; a program makes none, as its variable is Qt's.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables
  #  The specializations made, by the type of their variable: Qt hands out
  #  that of 'bool' alone.
  __rollback_classes__ = None  # type: Optional[Dict[type, type]]

  #  The type of the variable of a specialization; None in the class
  #  template itself.
  __value_type__ = None  # type: Optional[type]

  #  The ritual of Qt's 'commit' of a specialization.
  __commit_ritual__ = None  # type: Optional[str]

  #  The QRangeModel the variable is in, held as long as this is.
  __rolled_in__ = None  # type: Any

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

  def __class_getitem__(cls, valueType: Any) -> type:
    """
    Gives the specialization of the type of its variable:
    'QScopedValueRollback[bool]', as C++ writes
    'QScopedValueRollback<bool>'.

    Parameters
    ----------

    valueType : Any
      The type of the variable: 'bool', the one Qt hands out.

    Returns
    -------

    type
      The cute class of the specialization, made once.

    Raises
    ------

    TypeError
      The class subscripted is a specialization already, or the type is
      not 'bool': Qt hands out no other specialization, so no ritual
      reaches one.
    """
    if cls is not QScopedValueRollback:
      infoSpec = """'%s' is one specialization of QScopedValueRollback
      already."""
      raise TypeError(' '.join((infoSpec % cls.__name__).split()))
    if valueType is not bool:
      infoSpec = """Qt hands out QScopedValueRollback<bool> alone, which
      'QRangeModelImplBase.blockDataChangedDispatch()' gives, so
      'QScopedValueRollback[%s]' has nothing to stand for: write
      'QScopedValueRollback[bool]'."""
      named = getattr(valueType, '__name__', repr(valueType))
      raise TypeError(' '.join((infoSpec % named).split()))
    made = QScopedValueRollback.__rollback_classes__
    if made is None:
      made = QScopedValueRollback.__rollback_classes__ = {}
    if bool not in made:
      space = dict(
          __module__=cls.__module__,
          __qualname__='QScopedValueRollback[bool]',
          __qt_class__='QScopedValueRollback<bool>',
          __value_type__=bool,
          __commit_ritual__='ritual_cute_rollback_bool_commit',
          __delete_ritual__=(
              'ritual_drop_QRangeModelImplBase__QScopedValueRollback_bool'),
      )
      made[bool] = type(cls)('QScopedValueRollback[bool]', (cls,), space)
    return made[bool]

  def __enter__(self) -> QScopedValueRollback:
    """
    Begins a 'with' block: gives this object. Qt's variable holds what it
    was given since the object was made.

    Raises
    ------

    RuntimeError
      The block of this object ended before, or Qt has removed the
      QRangeModel its variable is in.
    """
    _ = self.uglySide.getAddress()
    return self

  def __exit__(self, *_: Any) -> None:
    """
    Ends the 'with' block: removes the C++ object now, by Qt's
    destructor, which gives the variable back what it held before, as the
    end of a block of C++ does. An exception of the block goes on. Once
    Qt has removed the QRangeModel the variable is in, nothing is written
    there: the C++ object is left in memory. Nothing when the block ended
    before.
    """
    ugly = self.__ugly_side__
    if ugly is None or ugly.isEmptied():
      return
    model = self.__rolled_in__
    if model is None or not model.__ugly_side__.isGone():
      address = ugly.getAddress()
      ugly.disown()
      Rituals.callFrom('QtCore', type(self).__delete_ritual__, address)
    ugly.setEmptied(
        "its 'with' block ended, and Qt's variable got back what it held")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _cuteRolling(cls, address: int, model: Any) -> Any:
    """
    Gives the cute object of what a ritual gave: a
    'QScopedValueRollback<bool>' made with 'new', whose variable is
    inside 'model'. Python owns it; it holds 'model', and reads it until
    Qt removes it, from when it is neither used nor removed; see
    'Ugly.readFrom'.

    Parameters
    ----------

    address : int
      What the ritual gave.

    model : Any
      The QRangeModel the variable is in.
    """
    rollback = cls._cuteOwning(address)
    rollback.__rolled_in__ = model
    rollback.__ugly_side__.readFrom(model.__ugly_side__)
    return rollback

  def _getUglySide(self, **kwargs) -> Any:
    """
    Gives the Ugly, as 'CuteMixin._getUglySide', which every call asks
    for, once the QRangeModel the variable is in is there still.

    Raises
    ------

    RuntimeError
      Qt has removed that QRangeModel, or the 'with' block of this
      object ended.
    """
    model = self.__rolled_in__
    if model is not None and model.__ugly_side__.isGone():
      infoSpec = """Qt has removed the QRangeModel whose variable this
      rolled back, as its parent went or after 'deleteLater': nothing is
      written there any more."""
      raise RuntimeError(' '.join(infoSpec.split()))
    return super()._getUglySide(**kwargs)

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

  def commit(self) -> None:
    """
    Calls Qt's 'void QScopedValueRollback::commit()': the variable keeps
    what it holds now when the C++ object goes, in the place of what it
    held when the object was made.

    Qt's own words:
    https://doc.qt.io/qt-6/qscopedvaluerollback.html#commit

    Raises
    ------

    RuntimeError
      The 'with' block of this object ended, or Qt has removed the
      QRangeModel its variable is in.
    """
    #  void QScopedValueRollback::commit()
    self.uglySide.call(type(self).__commit_ritual__)
