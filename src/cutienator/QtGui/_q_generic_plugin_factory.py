"""
QGenericPluginFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qgenericpluginfactory.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject


class QGenericPluginFactory(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGenericPluginFactory: a plain Python object standing
  in front of one C++ QGenericPluginFactory.

  C++ hands a QGenericPluginFactory around as a copy, so every C++
  QGenericPluginFactory behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGenericPluginFactory that has a ritual and that
  Python can call so far, 2 names in all: 'keys', 'create'. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGenericPluginFactory::~QGenericPluginFactory()': the destructor:
    Python removes its C++ QGenericPluginFactory by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QGenericPluginFactory is created by 'QGenericPluginFactory(...)'
    at once where it is handed a cute object, a list, a map or memory, which
    Qt reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGenericPluginFactory back gives a copy the ritual
    made for Python, in a new cute QGenericPluginFactory.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def keys() -> QStringList:
    """
    Calls Qt's 'QStringList QGenericPluginFactory::keys()'.

    Qt's own words: https://doc.qt.io/qt-6/qgenericpluginfactory.html#keys

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QGenericPluginFactory::keys()
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN21QGenericPluginFactory4keysEv',
    )
    return QStringList._cuteOwning(address)

  @staticmethod
  @overload(str, str)
  def create(key: str, specification: str) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QGenericPluginFactory::create(const QString &a0,
    const QString &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qgenericpluginfactory.html#create

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    specification : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QGenericPluginFactory::create(const QString &a0, const
    #      QString &a1)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN21QGenericPluginFactory6createERK7QStringS2_',
        key, specification,
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGenericPluginFactory'

  #  Qt's '~QGenericPluginFactory()'. Naming it makes this a value class:
  #  Python owns every C++ QGenericPluginFactory behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QGenericPluginFactoryD1Ev'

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

  def __copy__(self) -> QGenericPluginFactory:
    """
    Gives a new QGenericPluginFactory made by Qt's copy constructor: a C++
    QGenericPluginFactory of its own, which Python owns, holding what this
    one holds.
    """
    return QGenericPluginFactory(self)

  def __deepcopy__(self, memo: dict) -> QGenericPluginFactory:
    """As '__copy__': C++ copies a QGenericPluginFactory whole."""
    return QGenericPluginFactory(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGenericPluginFactory::QGenericPluginFactory()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgenericpluginfactory.html#QGenericPluginFactory
    """
    #  QGenericPluginFactory::QGenericPluginFactory()
    self._noteCreation(QGenericPluginFactory, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QGenericPluginFactoryC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGenericPluginFactory) -> None:
    """
    Calls Qt's 'QGenericPluginFactory::QGenericPluginFactory(const
    QGenericPluginFactory &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qgenericpluginfactory.html#QGenericPluginFactory

    Parameters
    ----------

    other : QGenericPluginFactory
      Passed on as a value: Qt reads the C++ QGenericPluginFactory, which
      stays Python's own.
    """
    #  QGenericPluginFactory::QGenericPluginFactory(const
    #      QGenericPluginFactory &other)
    self._noteCreation(QGenericPluginFactory, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QGenericPluginFactoryC1ERKS_',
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
