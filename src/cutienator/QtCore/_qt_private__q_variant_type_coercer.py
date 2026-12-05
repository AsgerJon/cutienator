"""
QtPrivate::QVariantTypeCoercer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qvariant.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QMetaType, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaType = WAIT['QMetaType']
  QVariant = WAIT['QVariant']


class QVariantTypeCoercer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::QVariantTypeCoercer: a plain Python object
  standing in front of one C++ QtPrivate::QVariantTypeCoercer.

  C++ hands a QtPrivate::QVariantTypeCoercer around as a copy, so every C++
  QtPrivate::QVariantTypeCoercer behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QtPrivate::QVariantTypeCoercer that has a ritual and
  that Python can call so far, 2 names in all: 'convert', 'coerce'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QtPrivate::QVariantTypeCoercer that Python can read are attributes, 1 in
  all: 'converted'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::QVariantTypeCoercer::~QVariantTypeCoercer()': the
    destructor: Python removes its C++ QtPrivate::QVariantTypeCoercer by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QtPrivate::QVariantTypeCoercer is created at the first use, not
    by 'QtPrivate::QVariantTypeCoercer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::QVariantTypeCoercer back gives a copy the
    ritual made for Python, in a new cute QtPrivate::QVariantTypeCoercer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::QVariantTypeCoercer'

  #  Qt's '~QtPrivate::QVariantTypeCoercer()'. Naming it makes this a value
  #  class: Python owns every C++ QtPrivate::QVariantTypeCoercer behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate19QVariantTypeCoercerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::QVariantTypeCoercer, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  converted = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @converted.GET
  def _getConverted(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant
    QtPrivate::QVariantTypeCoercer::converted' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QtPrivate::QVariantTypeCoercer. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVariant
    #      QtPrivate::QVariantTypeCoercer::converted
    address = self.uglySide.call(
        'ritual_get_9QtPrivate19QVariantTypeCoercer9converted',
    )
    from . import QVariant
    return QVariant._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @converted.SET
  def _setConverted(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    QtPrivate::QVariantTypeCoercer::converted'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('converted', value, QVariant)
    #  writes the data member QVariant
    #      QtPrivate::QVariantTypeCoercer::converted
    self.uglySide.call(
        'ritual_set_9QtPrivate19QVariantTypeCoercer9converted',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QVariantTypeCoercer:
    """
    Gives a new QtPrivate::QVariantTypeCoercer made by Qt's copy constructor:
    a C++ QtPrivate::QVariantTypeCoercer of its own, which Python owns,
    holding what this one holds.
    """
    return QVariantTypeCoercer(self)

  def __deepcopy__(self, memo: dict) -> QVariantTypeCoercer:
    """As '__copy__': C++ copies a QtPrivate::QVariantTypeCoercer whole."""
    return QVariantTypeCoercer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QVariantTypeCoercer::QVariantTypeCoercer()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qvarianttypecoercer.html
    """
    #  QtPrivate::QVariantTypeCoercer::QVariantTypeCoercer()
    self._noteCreation(QVariantTypeCoercer, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate19QVariantTypeCoercerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QVariantTypeCoercer) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QVariantTypeCoercer::QVariantTypeCoercer(const
    QtPrivate::QVariantTypeCoercer &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qvarianttypecoercer.html

    Parameters
    ----------

    other : QVariantTypeCoercer
      Passed on as a value: Qt reads the C++ QtPrivate::QVariantTypeCoercer,
      which stays Python's own.
    """
    #  QtPrivate::QVariantTypeCoercer::QVariantTypeCoercer(const
    #      QtPrivate::QVariantTypeCoercer &other)
    self._noteCreation(QVariantTypeCoercer, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate19QVariantTypeCoercerC1ERKS0_',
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

  @overload(QVariant, QMetaType)
  def convert(self, value: QVariant, type: QMetaType) -> Optional[int]:
    """
    Calls Qt's 'const void *QtPrivate::QVariantTypeCoercer::convert(const
    QVariant &value, const QMetaType &type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qvarianttypecoercer.html#convert

    Parameters
    ----------

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    type : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const void *', as a number; None when Qt
      gave back no address.
    """
    #  const void *QtPrivate::QVariantTypeCoercer::convert(const QVariant
    #      &value, const QMetaType &type)
    return self.uglySide.call(
        'ritual_ZN9QtPrivate19QVariantTypeCoercer7convertERK8QVariantRK9QMe'
        'taType',
        self._valueOf(value), self._valueOf(type),
    )

  @overload(QVariant, QMetaType)
  def coerce(self, value: QVariant, type: QMetaType) -> Optional[int]:
    """
    Calls Qt's 'const void *QtPrivate::QVariantTypeCoercer::coerce(const
    QVariant &value, const QMetaType &type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qvarianttypecoercer.html#coerce

    Parameters
    ----------

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    type : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const void *', as a number; None when Qt
      gave back no address.
    """
    #  const void *QtPrivate::QVariantTypeCoercer::coerce(const QVariant
    #      &value, const QMetaType &type)
    return self.uglySide.call(
        'ritual_ZN9QtPrivate19QVariantTypeCoercer6coerceERK8QVariantRK9QMet'
        'aType',
        self._valueOf(value), self._valueOf(type),
    )
