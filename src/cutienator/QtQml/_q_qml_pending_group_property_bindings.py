"""
QQmlPendingGroupPropertyBindings binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlpropertycachecreator_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlPendingGroupPropertyBindings to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQmlPropertyCacheVector
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlPropertyCacheVector = WAIT['QQmlPropertyCacheVector']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlPendingGroupPropertyBindings(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPendingGroupPropertyBindings: a plain Python
  object standing in front of one C++ QQmlPendingGroupPropertyBindings.

  C++ hands a QQmlPendingGroupPropertyBindings around as a copy, so every C++
  QQmlPendingGroupPropertyBindings behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQmlPendingGroupPropertyBindings that has a ritual
  and that Python can call so far, 1 name in all:
  'resolveMissingPropertyCaches'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QQmlPendingGroupPropertyBindings::~QQmlPendingGroupPropertyBindings()':
    the destructor: Python removes its C++ QQmlPendingGroupPropertyBindings
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQmlPendingGroupPropertyBindings is created at the first use, not
    by 'QQmlPendingGroupPropertyBindings(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPendingGroupPropertyBindings back gives a copy
    the ritual made for Python, in a new cute
    QQmlPendingGroupPropertyBindings.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPendingGroupPropertyBindings'

  #  Qt's '~QQmlPendingGroupPropertyBindings()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlPendingGroupPropertyBindings behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QQmlPendingGroupPropertyBindingsD1Ev'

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

  def __copy__(self) -> QQmlPendingGroupPropertyBindings:
    """
    Gives a new QQmlPendingGroupPropertyBindings made by Qt's copy
    constructor: a C++ QQmlPendingGroupPropertyBindings of its own, which
    Python owns, holding what this one holds.
    """
    return QQmlPendingGroupPropertyBindings(self)

  def __deepcopy__(self, memo: dict) -> QQmlPendingGroupPropertyBindings:
    """As '__copy__': C++ copies a QQmlPendingGroupPropertyBindings whole."""
    return QQmlPendingGroupPropertyBindings(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPendingGroupPropertyBindings::QQmlPendingGroupPropertyBindings()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpendinggrouppropertybindings.html
    """
    #  QQmlPendingGroupPropertyBindings::QQmlPendingGroupPropertyBindings()
    self._noteCreation(
        QQmlPendingGroupPropertyBindings, lambda: Rituals.callFrom(
            'QtQml', 'ritual_ZN32QQmlPendingGroupPropertyBindingsC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QQmlPendingGroupPropertyBindings) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPendingGroupPropertyBindings::QQmlPendingGroupPropertyBindings(const
    QQmlPendingGroupPropertyBindings &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpendinggrouppropertybindings.html

    Parameters
    ----------

    other : QQmlPendingGroupPropertyBindings
      Passed on as a value: Qt reads the C++
      QQmlPendingGroupPropertyBindings, which stays Python's own.
    """
    #  QQmlPendingGroupPropertyBindings::
    #      QQmlPendingGroupPropertyBindings(const
    #      QQmlPendingGroupPropertyBindings &other)
    self._noteCreation(
        QQmlPendingGroupPropertyBindings, lambda: Rituals.callFrom(
            'QtQml', 'ritual_ZN32QQmlPendingGroupPropertyBindingsC1ERKS_',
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

  @overload(QQmlPropertyCacheVector)
  @overload(NoneType)
  def resolveMissingPropertyCaches(
      self,
      propertyCaches: Optional[QQmlPropertyCacheVector],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlPendingGroupPropertyBindings::resolveMissingPropertyCaches(
    QQmlPropertyCacheVector *propertyCaches) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpendinggrouppropertybindings.html

    Parameters
    ----------

    propertyCaches : Optional[QQmlPropertyCacheVector]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlPendingGroupPropertyBindings::resolveMissingPropertyCaches(
    #      QQmlPropertyCacheVector *propertyCaches) const
    self.uglySide.call(
        'ritual_ZNK32QQmlPendingGroupPropertyBindings28resolveMissingProper'
        'tyCachesEP23QQmlPropertyCacheVector',
        self._addressOf(propertyCaches),
    )
