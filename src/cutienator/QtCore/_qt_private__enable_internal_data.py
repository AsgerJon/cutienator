"""
QtPrivate::EnableInternalData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qsharedpointer_impl.h, Qt 6.12.0. Changes made here are lost, save
#  'internalData', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QObject
  from typing import Any, Never, Optional


class EnableInternalData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::EnableInternalData: a plain Python object
  standing in front of one C++ QtPrivate::EnableInternalData.

  C++ hands a QtPrivate::EnableInternalData around as a copy, so every C++
  QtPrivate::EnableInternalData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QtPrivate::EnableInternalData that has a ritual and
  that Python can call so far, 1 name in all: 'internalData'. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::EnableInternalData::~EnableInternalData()': the
    destructor: Python removes its C++ QtPrivate::EnableInternalData by it,
    and has no other use for it.

  What has no ritual
  ------------------

  None of the 4 functions Qt declares: its 1 template, 'internalData', has a
  ritual written by hand, for a weak pointer to a QObject.

  What to expect
  --------------

  - The C++ QtPrivate::EnableInternalData is created at the first use, not by
    'QtPrivate::EnableInternalData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::EnableInternalData back gives a copy the
    ritual made for Python, in a new cute QtPrivate::EnableInternalData.
  - Qt's template taking the type from the argument, 'internalData', is
    written by hand: the type is that of the object given, which stands for
    the weak pointer to it, so 'internalData(timer)' is
    'internalData<QTimer>(pointer)'. It is called for a QObject, by the one
    instance of the template the ritual file has, that of QObject.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::EnableInternalData'

  #  Qt's '~QtPrivate::EnableInternalData()'. Naming it makes this a value
  #  class: Python owns every C++ QtPrivate::EnableInternalData behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate18EnableInternalDataD1Ev'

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

  def __copy__(self) -> EnableInternalData:
    """
    Gives a new QtPrivate::EnableInternalData made by Qt's copy constructor:
    a C++ QtPrivate::EnableInternalData of its own, which Python owns,
    holding what this one holds.
    """
    return EnableInternalData(self)

  def __deepcopy__(self, memo: dict) -> EnableInternalData:
    """As '__copy__': C++ copies a QtPrivate::EnableInternalData whole."""
    return EnableInternalData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::EnableInternalData::EnableInternalData()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-enableinternaldata.html
    """
    #  QtPrivate::EnableInternalData::EnableInternalData()
    self._noteCreation(EnableInternalData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate18EnableInternalDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: EnableInternalData) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::EnableInternalData::EnableInternalData(const
    QtPrivate::EnableInternalData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-enableinternaldata.html

    Parameters
    ----------

    other : EnableInternalData
      Passed on as a value: Qt reads the C++ QtPrivate::EnableInternalData,
      which stays Python's own.
    """
    #  QtPrivate::EnableInternalData::EnableInternalData(const
    #      QtPrivate::EnableInternalData &other)
    self._noteCreation(EnableInternalData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate18EnableInternalDataC1ERKS0_',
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

  @staticmethod
  @overload(WAIT['QObject'])
  @overload(type(None))
  @overload(CuteMixin)
  def internalData(p: Optional[Any]) -> Optional[QObject]:
    """
    Gives the object a weak pointer of C++ points at, or None where that
    object is gone, as Qt's template 'T
    *QtPrivate::EnableInternalData::internalData<T>(const QWeakPointer<T>
    &p)' does, without making a shared pointer of it first. Written by
    hand: a template is no single function the generator can call.

    Python has no weak pointer of C++: the cute object is the pointer, as
    it is for every smart pointer of C++, and as a weak pointer does, it
    stays when Qt removes the C++ object. So the type is that of the
    object given, as C++ takes it from the pointer: 'internalData(timer)'
    is 'internalData<QTimer>(pointer)', and gives 'timer' until Qt has
    removed the QTimer, and None from then on.

    For an object Qt has not removed, a 'QWeakPointer<QObject>' to it is
    made as Qt's QPointer makes its own, handed to Qt's 'internalData' of
    QObject, which is the one instance the ritual file has, and removed
    again. For one Qt has removed, the QPointer that Qt watches it by
    says so, and no pointer is made of an address that holds nothing.

    Qt's own words: https://doc.qt.io/qt-6/qweakpointer.html

    Parameters
    ----------

    p : Optional[Any]
      The object, a QObject, standing for the weak pointer to it. None is
      a pointer to nothing, and gives None.

    Returns
    -------

    Optional[QObject]
      The same cute object, or None where Qt has removed its C++ object.

    Raises
    ------

    NotImplementedError
      The object is no QObject and a shared pointer of C++ holds it, as a
      QFileDialogOptions Qt gave: C++ has a weak pointer to it, and no
      ritual has Qt's template for its class yet.

    TypeException
      The object is no QObject and no shared pointer of C++ holds it, so
      C++ has no weak pointer to it.
    """
    from worktoy.waitaminute import TypeException
    from . import QObject
    if p is not None and not isinstance(p, QObject):
      if p.__smart_holds__:
        infoSpec = """'QtPrivate.EnableInternalData.internalData' has no
        ritual for a weak pointer to a '%s' yet: the ritual file has Qt's
        template for QObject alone."""
        info = infoSpec % type(p).__name__
        raise NotImplementedError(' '.join(info.split()))
      raise TypeException('p', p, QObject, type(None))
    address = None
    if p is not None:
      if p.uglySide.isGone():
        return None
      address = p._addressAs('QObject')
    weak = Rituals.callFrom('QtCore', 'ritual_cute_weak_pointer_of', address)
    try:
      #  static QObject
      #      *QtPrivate::EnableInternalData::internalData<QObject>(const
      #      QWeakPointer<QObject> &p)
      found = Rituals.callFrom(
          'QtCore',
          'ritual_ZN9QtPrivate18EnableInternalData12internalDataI7QObjectEEP'
          'T_RK12QWeakPointerIS3_E',
          weak,
      )
    finally:
      Rituals.callFrom('QtCore', 'ritual_cute_weak_pointer_drop', weak)
    return QObject._cuteAt(found)
