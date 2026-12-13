"""
QStyleFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qstylefactory.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QStyle


class QStyleFactory(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QStyleFactory: a plain Python object standing in
  front of one C++ QStyleFactory.

  C++ hands a QStyleFactory around as a copy, so every C++ QStyleFactory
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QStyleFactory that has a ritual and that Python can
  call so far, 2 names in all: 'keys', 'create'. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleFactory::~QStyleFactory()': the destructor: Python removes
    its C++ QStyleFactory by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QStyleFactory is created by 'QStyleFactory(...)' at once where it
    is handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStyleFactory back gives a copy the ritual made for
    Python, in a new cute QStyleFactory.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def keys() -> QStringList:
    """
    Calls Qt's 'QStringList QStyleFactory::keys()'.

    Qt's own words: https://doc.qt.io/qt-6/qstylefactory.html#keys

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QStyleFactory::keys()
    address = Rituals.callFrom(
        'QtWidgets', 'ritual_ZN13QStyleFactory4keysEv',
    )
    return QStringList._cuteOwning(address)

  @staticmethod
  @overload(str)
  def create(key: str) -> Optional[QStyle]:
    """
    Calls Qt's 'QStyle *QStyleFactory::create(const QString &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qstylefactory.html#create

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QStyle]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QStyle *QStyleFactory::create(const QString &a0)
    address = Rituals.callFrom(
        'QtWidgets', 'ritual_ZN13QStyleFactory6createERK7QString', key,
    )
    from . import QStyle
    return QStyle._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStyleFactory'

  #  Qt's '~QStyleFactory()'. Naming it makes this a value class: Python owns
  #  every C++ QStyleFactory behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QStyleFactoryD1Ev'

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

  def __copy__(self) -> QStyleFactory:
    """
    Gives a new QStyleFactory made by Qt's copy constructor: a C++
    QStyleFactory of its own, which Python owns, holding what this one holds.
    """
    return QStyleFactory(self)

  def __deepcopy__(self, memo: dict) -> QStyleFactory:
    """As '__copy__': C++ copies a QStyleFactory whole."""
    return QStyleFactory(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QStyleFactory::QStyleFactory()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qstylefactory.html#QStyleFactory
    """
    #  QStyleFactory::QStyleFactory()
    self._noteCreation(QStyleFactory, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN13QStyleFactoryC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleFactory) -> None:
    """
    Calls Qt's 'QStyleFactory::QStyleFactory(const QStyleFactory &other)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qstylefactory.html#QStyleFactory

    Parameters
    ----------

    other : QStyleFactory
      Passed on as a value: Qt reads the C++ QStyleFactory, which stays
      Python's own.
    """
    #  QStyleFactory::QStyleFactory(const QStyleFactory &other)
    self._noteCreation(QStyleFactory, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN13QStyleFactoryC1ERKS_', self._valueOf(other),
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
